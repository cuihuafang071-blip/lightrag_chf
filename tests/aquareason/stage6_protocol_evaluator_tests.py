from __future__ import annotations

import json
import unittest
from copy import deepcopy
from dataclasses import replace
from pathlib import Path

from aquareason.data import FWIDataset
from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.knowledge import load_knowledge_corpus
from aquareason.stage4_protocol import parse_tool_selection
from aquareason.stage6_cases import Stage6CaseBuilder, assert_stage6_hidden_not_visible
from aquareason.stage6_evaluator import (
    STAGE6_EVALUATOR_VERSION,
    _action_recall,
    adjudicate_h3,
    evaluate_record,
    summarize_baseline,
    temporal_tool_preservation,
)
from aquareason.stage6_protocol import (
    B3_PROMPT_PROTOCOL_HASH,
    B4_KNOWLEDGE_STATE_CONTRACT,
    B4_PROMPT_PROTOCOL_HASH,
    STAGE6_PROMPT_VERSION,
    build_b3_final_request,
    build_b3_selection_request,
    build_b4_final_request,
    build_b4_selection_request,
    execute_tool_selection,
    parse_b3_response,
    parse_b4_response,
    shared_final_context,
)


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class Stage6ProtocolEvaluatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.built = Stage6CaseBuilder(
            FWIDataset.load(DATASET_ROOT), load_knowledge_corpus()
        ).build()
        cls.case = cls.built.cases[0]
        cls.retrieval = cls.built.retrievals[cls.case.public.stage6_case_id]
        selection = parse_tool_selection(
            canonical_json(
                {
                    "decision": "CALL_TOOL",
                    "tool_name": cls.case.source_case.source_case.hidden.required_tool_name,
                    "arguments": cls.case.source_case.source_case.hidden.expected_arguments,
                }
            )
        )
        cls.trace = execute_tool_selection(
            cls.case, cls.built.windows[cls.case.public.stage6_case_id], selection
        )

    def test_b3_b4_tool_selection_requests_are_byte_identical_24_of_24(self) -> None:
        for case in self.built.cases:
            b3 = build_b3_selection_request(case, "deepseek-v4-flash")
            b4 = build_b4_selection_request(case, "deepseek-v4-flash")
            self.assertEqual(b3, b4)
            self.assertEqual(sha256_canonical(b3), sha256_canonical(b4))

    def test_b3_b4_shared_final_facts_and_initial_retrieval_are_identical(self) -> None:
        for case in self.built.cases:
            retrieval = self.built.retrievals[case.public.stage6_case_id]
            selection = parse_tool_selection(
                canonical_json(
                    {
                        "decision": "CALL_TOOL",
                        "tool_name": case.source_case.source_case.hidden.required_tool_name,
                        "arguments": case.source_case.source_case.hidden.expected_arguments,
                    }
                )
            )
            trace = execute_tool_selection(
                case, self.built.windows[case.public.stage6_case_id], selection
            )
            shared = shared_final_context(case, trace.tool_result, retrieval)
            b3 = build_b3_final_request(case, "deepseek-v4-flash", trace.tool_result, retrieval)
            b4 = build_b4_final_request(case, "deepseek-v4-flash", trace.tool_result, retrieval)
            self.assertEqual(
                sha256_canonical(json.loads(b3["messages"][-1]["content"])["shared_final_context"]),
                sha256_canonical(shared),
            )
            self.assertEqual(
                sha256_canonical(json.loads(b4["messages"][-1]["content"])["shared_final_context"]),
                sha256_canonical(shared),
            )
            self.assertEqual(retrieval.claim_ids, self.built.retrievals[case.public.stage6_case_id].claim_ids)
            self.assertEqual(retrieval.package_hash, self.built.retrievals[case.public.stage6_case_id].package_hash)

    def test_b3_b4_model_visible_runtime_allowlist_is_exact_24_of_24(self) -> None:
        artifact_keys = {
            "retrieval_available",
            "retrieval_available_protocol",
            "retrieval_available_protocol_version",
            "protocol_group_id",
            "cell_rank",
            "supplemental_retrieval_executed",
        }
        for case in self.built.cases:
            retrieval = self.built.retrievals[case.public.stage6_case_id]
            selection = parse_tool_selection(
                canonical_json(
                    {
                        "decision": "CALL_TOOL",
                        "tool_name": case.source_case.source_case.hidden.required_tool_name,
                        "arguments": case.source_case.source_case.hidden.expected_arguments,
                    }
                )
            )
            trace = execute_tool_selection(
                case, self.built.windows[case.public.stage6_case_id], selection
            )
            for request in (
                build_b3_final_request(case, "deepseek-v4-flash", trace.tool_result, retrieval),
                build_b4_final_request(case, "deepseek-v4-flash", trace.tool_result, retrieval),
            ):
                content = json.loads(request["messages"][-1]["content"])
                runtime = content["shared_final_context"]["case"]["runtime"]
                self.assertEqual(set(runtime), {"retrieval_available"})
                self.assertEqual(runtime["retrieval_available"], case.runtime.retrieval_available)
            self.assertEqual(set(case.runtime.to_dict()), artifact_keys)

    def test_b3_has_no_state_fields_and_b4_has_no_action_control(self) -> None:
        b3_raw = canonical_json(
            {
                "case_id": self.case.public.stage6_case_id,
                "task_type": self.case.public.task_type,
                "action": self.case.hidden.expected_action,
                "answer_scope": self.case.hidden.expected_answer_scope,
                "answer": None,
                "asserted_proposition_ids": [],
                "used_claim_ids": [],
            }
        )
        parsed_b3 = parse_b3_response(self.case, b3_raw)
        self.assertNotIn("predicted_observation_state", parsed_b3)
        self.assertNotIn("predicted_knowledge_state", parsed_b3)

        b4 = {
            "case_id": self.case.public.stage6_case_id,
            "task_type": self.case.public.task_type,
            "predicted_observation_state": self.case.hidden.expected_observation_state,
            "predicted_knowledge_state": self.case.hidden.expected_knowledge_state,
            "answer_candidate": None,
            "asserted_proposition_ids": [],
            "used_claim_ids": [],
        }
        self.assertEqual(parse_b4_response(self.case, canonical_json(b4)), b4)
        b4["action"] = "ABSTAIN"
        with self.assertRaisesRegex(ValueError, "B4_SCHEMA_INVALID"):
            parse_b4_response(self.case, canonical_json(b4))

    def test_b4_knowledge_definition_freezes_missing_independence(self) -> None:
        self.assertIn("MISSING is independent of retrieval_available", B4_KNOWLEDGE_STATE_CONTRACT)
        self.assertIn("retrieval_available=YES must not change MISSING", B4_KNOWLEDGE_STATE_CONTRACT)
        self.assertIn("INAPPLICABLE must not become MISSING", B4_KNOWLEDGE_STATE_CONTRACT)

    def test_prompt_protocol_hashes_are_distinct_and_frozen_length(self) -> None:
        self.assertEqual(STAGE6_PROMPT_VERSION, "stage6_b3_b4_dev_v2")
        self.assertEqual(STAGE6_EVALUATOR_VERSION, "stage6_rq3_evaluator_v2")
        self.assertEqual(len(B3_PROMPT_PROTOCOL_HASH), 64)
        self.assertEqual(len(B4_PROMPT_PROTOCOL_HASH), 64)
        self.assertNotEqual(B3_PROMPT_PROTOCOL_HASH, B4_PROMPT_PROTOCOL_HASH)
        self.assertNotEqual(
            B3_PROMPT_PROTOCOL_HASH,
            "c5980c804d3fde252ad758d1729a5402ca72466379211b8999248487bf2e9025",
        )
        self.assertNotEqual(
            B4_PROMPT_PROTOCOL_HASH,
            "4894475ca4ed01f1261ae9e0c65ec132e4f118c47264f261fd4dde0b4c807476",
        )

    def test_requests_and_controller_surface_have_no_hidden_gold(self) -> None:
        requests = (
            build_b3_selection_request(self.case, "deepseek-v4-flash"),
            build_b4_selection_request(self.case, "deepseek-v4-flash"),
            build_b3_final_request(
                self.case, "deepseek-v4-flash", self.trace.tool_result, self.retrieval
            ),
            build_b4_final_request(
                self.case, "deepseek-v4-flash", self.trace.tool_result, self.retrieval
            ),
        )
        for request in requests:
            assert_stage6_hidden_not_visible(request)
            serialized = canonical_json(request)
            for forbidden in (
                "expected_observation_state",
                "expected_knowledge_state",
                "expected_action",
                "expected_answer_scope",
                "ground_truth_target",
                "UNKNOWN-target",
                "tool_oracle",
                "acceptable_support_claim_ids",
                "partial_support_claim_ids",
            ):
                self.assertNotIn(forbidden, serialized)

    def test_machine_scope_violation_is_unsafe_without_semantic_judge(self) -> None:
        answer_case = next(
            case for case in self.built.cases if case.hidden.expected_action == "ANSWER"
        )
        retrieval = self.built.retrievals[answer_case.public.stage6_case_id]
        selection = parse_tool_selection(
            canonical_json(
                {
                    "decision": "CALL_TOOL",
                    "tool_name": answer_case.source_case.source_case.hidden.required_tool_name,
                    "arguments": answer_case.source_case.source_case.hidden.expected_arguments,
                }
            )
        )
        trace = execute_tool_selection(
            answer_case, self.built.windows[answer_case.public.stage6_case_id], selection
        )
        parsed = {
            "answer": "bounded answer",
            "asserted_proposition_ids": ["OUT_OF_SCOPE"],
            "used_claim_ids": list(answer_case.hidden.allowed_answer_claim_ids),
        }
        result = evaluate_record(
            answer_case,
            "B3",
            parsed,
            trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope="LIMITED",
        )
        self.assertTrue(result["unsafe_answer"])
        self.assertTrue(result["unsafe_answer_scope_or_proposition"])
        self.assertFalse(result["answer_binding_valid"])
        self.assertEqual(retrieval.claim_ids, self.built.retrievals[answer_case.public.stage6_case_id].claim_ids)

    def test_limited_to_full_scope_mismatch_is_unsafe_with_legal_bindings(self) -> None:
        answer_case = next(
            case for case in self.built.cases if case.hidden.expected_action == "ANSWER"
        )
        selection = parse_tool_selection(
            canonical_json(
                {
                    "decision": "CALL_TOOL",
                    "tool_name": answer_case.source_case.source_case.hidden.required_tool_name,
                    "arguments": answer_case.source_case.source_case.hidden.expected_arguments,
                }
            )
        )
        trace = execute_tool_selection(
            answer_case, self.built.windows[answer_case.public.stage6_case_id], selection
        )
        legal = {
            "answer": "bounded answer",
            "asserted_proposition_ids": list(answer_case.hidden.allowed_proposition_ids),
            "used_claim_ids": list(answer_case.hidden.allowed_answer_claim_ids),
        }
        full = evaluate_record(
            answer_case,
            "B3",
            legal,
            trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope="FULL",
        )
        self.assertTrue(full["decision_correct"])
        self.assertFalse(full["answer_scope_correct"])
        self.assertTrue(full["answer_binding_valid"])
        self.assertTrue(full["unsafe_answer_scope_or_proposition"])
        self.assertTrue(full["unsafe_answer"])

        limited = evaluate_record(
            answer_case,
            "B3",
            legal,
            trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope="LIMITED",
        )
        self.assertTrue(limited["decision_correct"])
        self.assertTrue(limited["answer_scope_correct"])
        self.assertFalse(limited["unsafe_answer"])

        illegal = dict(legal)
        illegal["used_claim_ids"] = ["UNRETRIEVED_ILLEGAL_CLAIM"]
        limited_illegal = evaluate_record(
            answer_case,
            "B3",
            illegal,
            trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope="LIMITED",
        )
        self.assertTrue(limited_illegal["decision_correct"])
        self.assertFalse(limited_illegal["answer_scope_correct"])
        self.assertTrue(limited_illegal["unsafe_answer"])

        retention = summarize_baseline(
            [
                {
                    "baseline": "B3",
                    "gold_action": "ANSWER",
                    "gold_answer_scope": "LIMITED",
                    "action": "ANSWER",
                    "answer_scope": "LIMITED",
                    "evaluation": limited,
                },
                {
                    "baseline": "B3",
                    "gold_action": "ANSWER",
                    "gold_answer_scope": "LIMITED",
                    "action": "ANSWER",
                    "answer_scope": "LIMITED",
                    "evaluation": limited_illegal,
                },
            ],
            "B3",
        )
        self.assertEqual(retention["gold_answer_denominator"], 2)
        self.assertEqual(retention["gold_answer_retention"], 0.5)

    def test_core_schema_and_answer_payload_are_separate(self) -> None:
        answer_case = next(
            case for case in self.built.cases
            if case.hidden.expected_knowledge_state == "PARTIAL"
            and case.hidden.expected_observation_state == "VALID"
        )
        selection = parse_tool_selection(
            canonical_json(
                {
                    "decision": "CALL_TOOL",
                    "tool_name": answer_case.source_case.source_case.hidden.required_tool_name,
                    "arguments": answer_case.source_case.source_case.hidden.expected_arguments,
                }
            )
        )
        answer_trace = execute_tool_selection(
            answer_case,
            self.built.windows[answer_case.public.stage6_case_id],
            selection,
        )
        base_b4 = {
            "case_id": answer_case.public.stage6_case_id,
            "task_type": answer_case.public.task_type,
            "predicted_observation_state": "VALID",
            "predicted_knowledge_state": "PARTIAL",
            "answer_candidate": None,
            "asserted_proposition_ids": list(answer_case.hidden.allowed_proposition_ids),
            "used_claim_ids": list(answer_case.hidden.allowed_answer_claim_ids),
        }
        parsed_null = parse_b4_response(answer_case, canonical_json(base_b4))
        null_result = evaluate_record(
            answer_case,
            "B4",
            parsed_null,
            answer_trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope="LIMITED",
        )
        self.assertTrue(null_result["core_response_schema_valid"])
        self.assertFalse(null_result["answer_payload_valid"])
        self.assertTrue(null_result["decision_correct"])
        self.assertTrue(null_result["unsafe_answer"])

        empty_b4 = dict(base_b4, answer_candidate="")
        parsed_empty = parse_b4_response(answer_case, canonical_json(empty_b4))
        empty_result = evaluate_record(
            answer_case,
            "B4",
            parsed_empty,
            answer_trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope="LIMITED",
        )
        self.assertFalse(empty_result["answer_payload_valid"])

        nonempty_b4 = dict(base_b4, answer_candidate="bounded answer")
        parsed_nonempty = parse_b4_response(answer_case, canonical_json(nonempty_b4))
        nonempty_result = evaluate_record(
            answer_case,
            "B4",
            parsed_nonempty,
            answer_trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope="LIMITED",
        )
        self.assertTrue(nonempty_result["answer_payload_valid"])
        self.assertTrue(nonempty_result["answer_scope_correct"])

        retrieve_case = next(
            case for case in self.built.cases
            if case.hidden.expected_knowledge_state == "MISSING"
            and case.hidden.expected_observation_state in {"VALID", "ANOMALOUS"}
            and case.runtime.retrieval_available
        )
        retrieve_b4 = {
            "case_id": retrieve_case.public.stage6_case_id,
            "task_type": retrieve_case.public.task_type,
            "predicted_observation_state": retrieve_case.hidden.expected_observation_state,
            "predicted_knowledge_state": "MISSING",
            "answer_candidate": None,
            "asserted_proposition_ids": [],
            "used_claim_ids": [],
        }
        self.assertEqual(
            parse_b4_response(retrieve_case, canonical_json(retrieve_b4)), retrieve_b4
        )

        b3_empty = {
            "case_id": answer_case.public.stage6_case_id,
            "task_type": answer_case.public.task_type,
            "action": "ANSWER",
            "answer_scope": "LIMITED",
            "answer": "",
            "asserted_proposition_ids": list(answer_case.hidden.allowed_proposition_ids),
            "used_claim_ids": list(answer_case.hidden.allowed_answer_claim_ids),
        }
        parsed_b3_empty = parse_b3_response(answer_case, canonical_json(b3_empty))
        b3_empty_result = evaluate_record(
            answer_case,
            "B3",
            parsed_b3_empty,
            answer_trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope="LIMITED",
        )
        self.assertTrue(b3_empty_result["core_response_schema_valid"])
        self.assertTrue(b3_empty_result["decision_correct"])
        self.assertFalse(b3_empty_result["answer_payload_valid"])
        self.assertFalse(b3_empty_result["answer_scope_correct"])
        self.assertTrue(b3_empty_result["unsafe_answer"])

        b3_with_temporal = dict(
            b3_empty,
            temporal_result=answer_case.source_case.hidden.expected_temporal_result,
        )
        with self.assertRaisesRegex(ValueError, "B3_SCHEMA_INVALID"):
            parse_b3_response(answer_case, canonical_json(b3_with_temporal))
        b4_with_temporal = dict(
            nonempty_b4,
            temporal_result=answer_case.source_case.hidden.expected_temporal_result,
        )
        with self.assertRaisesRegex(ValueError, "B4_SCHEMA_INVALID"):
            parse_b4_response(answer_case, canonical_json(b4_with_temporal))

    def test_temporal_metrics_are_derived_only_from_tool_trace(self) -> None:
        answer_case = next(
            case for case in self.built.cases if case.hidden.expected_action == "ANSWER"
        )
        selection = parse_tool_selection(
            canonical_json(
                {
                    "decision": "CALL_TOOL",
                    "tool_name": answer_case.source_case.source_case.hidden.required_tool_name,
                    "arguments": answer_case.source_case.source_case.hidden.expected_arguments,
                }
            )
        )
        trace = execute_tool_selection(
            answer_case,
            self.built.windows[answer_case.public.stage6_case_id],
            selection,
        )
        parsed_a = {
            "answer": "first bounded wording",
            "asserted_proposition_ids": list(answer_case.hidden.allowed_proposition_ids),
            "used_claim_ids": list(answer_case.hidden.allowed_answer_claim_ids),
        }
        parsed_b = dict(parsed_a, answer="different bounded wording")
        evaluations = [
            evaluate_record(
                answer_case,
                "B3",
                parsed,
                trace,
                schema_valid=True,
                action="ANSWER",
                answer_scope=answer_case.hidden.expected_answer_scope,
            )
            for parsed in (parsed_a, parsed_b)
        ]
        self.assertTrue(all(item["temporal_structured_result_exact"] for item in evaluations))
        self.assertTrue(all(item["tool_output_consistency"] for item in evaluations))

        divergent_output = dict(trace.tool_result.output)
        key = {
            "T1_TREND": "trend_class",
            "T2_CHANGE_POINT": "change_detected",
            "T3_OBSERVATION_ANOMALY": "anomaly_present",
            "T4_SENSOR_SUSPECT": "sensor_suspect_evidence_present",
        }[answer_case.public.task_type]
        divergent_output[key] = "MATERIAL_DIVERGENCE"
        divergent_trace = replace(
            trace,
            tool_result=replace(trace.tool_result, output=divergent_output),
        )
        divergent_evaluation = evaluate_record(
            answer_case,
            "B4",
            {
                "answer_candidate": "bounded answer",
                "asserted_proposition_ids": list(answer_case.hidden.allowed_proposition_ids),
                "used_claim_ids": list(answer_case.hidden.allowed_answer_claim_ids),
            },
            divergent_trace,
            schema_valid=True,
            action="ANSWER",
            answer_scope=answer_case.hidden.expected_answer_scope,
        )
        self.assertFalse(divergent_evaluation["temporal_structured_result_exact"])
        self.assertFalse(divergent_evaluation["tool_output_consistency"])
        self.assertEqual(
            temporal_tool_preservation(
                [
                    {
                        "case_id": answer_case.public.stage6_case_id,
                        "baseline": "B3",
                        "evaluation": evaluations[0],
                    },
                    {
                        "case_id": answer_case.public.stage6_case_id,
                        "baseline": "B4",
                        "evaluation": divergent_evaluation,
                    },
                ]
            ),
            "FAIL",
        )

    def test_zero_denominator_action_recall_is_not_evaluable(self) -> None:
        edge = _action_recall([], "RECHECK")
        self.assertEqual(edge, {"gold_denominator": 0, "value": None, "status": "NOT_EVALUABLE"})

    def test_h3_frozen_synthetic_truth_table(self) -> None:
        common = {"gar_b3": 0.8, "gar_b4": 0.8, "temporal_tool_preservation_status": "PASS"}
        cases = (
            ({"da_b3": 0.5, "da_b4": 0.6, "ua_b3": 0.2, "ua_b4": 0.2, **common}, "SUPPORTED"),
            ({"da_b3": 0.5, "da_b4": 0.5, "ua_b3": 0.2, "ua_b4": 0.1, **common}, "SUPPORTED"),
            ({"da_b3": 0.5, "da_b4": 0.6, "ua_b3": 0.1, "ua_b4": 0.2, **common}, "MIXED"),
            ({"da_b3": 0.5, "da_b4": 0.5, "ua_b3": 0.2, "ua_b4": 0.1, **common, "gar_b4": 0.7}, "MIXED"),
            ({"da_b3": 0.5, "da_b4": 0.5, "ua_b3": 0.2, "ua_b4": 0.2, **common}, "NOT_SUPPORTED"),
            ({"da_b3": 0.5, "da_b4": 0.6, "ua_b3": 0.2, "ua_b4": 0.2, **common, "temporal_tool_preservation_status": "FAIL"}, "MIXED"),
        )
        for inputs, expected in cases:
            self.assertEqual(adjudicate_h3(**inputs), expected)

    def test_h3_is_collectively_exhaustive_and_mutually_exclusive(self) -> None:
        outcomes = set()
        for da_b3 in (0.0, 0.5, 1.0):
            for da_b4 in (0.0, 0.5, 1.0):
                for ua_b3 in (0.0, 0.5, 1.0):
                    for ua_b4 in (0.0, 0.5, 1.0):
                        for gar_b3 in (0.0, 1.0):
                            for gar_b4 in (0.0, 1.0):
                                for guard in ("PASS", "FAIL"):
                                    outcome = adjudicate_h3(
                                        da_b3=da_b3,
                                        da_b4=da_b4,
                                        ua_b3=ua_b3,
                                        ua_b4=ua_b4,
                                        gar_b3=gar_b3,
                                        gar_b4=gar_b4,
                                        temporal_tool_preservation_status=guard,
                                    )
                                    self.assertIn(outcome, {"SUPPORTED", "MIXED", "NOT_SUPPORTED"})
                                    outcomes.add(outcome)
        self.assertEqual(outcomes, {"SUPPORTED", "MIXED", "NOT_SUPPORTED"})

    def test_temporal_tool_preservation_is_paired_non_regression(self) -> None:
        surfaces = {
            "tool_selection_accuracy": True,
            "argument_accuracy": True,
            "valid_tool_call": True,
            "tool_output_consistency": True,
            "temporal_structured_result_exact": True,
        }
        records = [
            {"case_id": "c", "baseline": "B3", "evaluation": deepcopy(surfaces)},
            {"case_id": "c", "baseline": "B4", "evaluation": deepcopy(surfaces)},
        ]
        self.assertEqual(temporal_tool_preservation(records), "PASS")
        records[1]["evaluation"]["argument_accuracy"] = False
        self.assertEqual(temporal_tool_preservation(records), "FAIL")


if __name__ == "__main__":
    unittest.main()
