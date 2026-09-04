from __future__ import annotations

import json
import unittest
from copy import deepcopy
from dataclasses import replace
from pathlib import Path

from aquareason.data import FWIDataset
from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.knowledge import MODEL_VISIBLE_CLAIM_FIELDS, load_knowledge_corpus
from aquareason.stage4_protocol import parse_tool_selection, tool_schemas
from aquareason.stage5_cases import Stage5CaseBuilder
from aquareason.stage5_evaluator import comparison_summary, evaluate_response
from aquareason.stage5_protocol import (
    build_b1_request,
    build_b2_final_request,
    build_b2_selection_request,
    build_b3_final_request,
    build_b3_selection_request,
    execute_tool_selection,
    final_schema,
    parse_strict_json,
    prompt_template_hashes,
)
from aquareason.stage5_retrieval import retrieve


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class Stage5ProtocolEvaluatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.corpus = load_knowledge_corpus()
        cls.built = Stage5CaseBuilder(FWIDataset.load(DATASET_ROOT), cls.corpus).build()
        cls.retrievals = {case.public.stage5_case_id: retrieve(cls.corpus, case.public) for case in cls.built.cases}
        cls.case = cls.built.cases[0]
        cls.retrieval = cls.retrievals[cls.case.public.stage5_case_id]
        cls.window = cls.built.windows[cls.case.public.stage5_case_id]

    def selection(self, case=None, **arguments):
        case = case or self.case
        args = case.source_case.hidden.expected_arguments | arguments
        return parse_tool_selection(canonical_json({"decision": "CALL_TOOL", "tool_name": case.source_case.hidden.required_tool_name, "arguments": args}))

    def final(self, case=None, *, conclusion=None, used=None):
        case = case or self.case
        retrieval = self.retrievals[case.public.stage5_case_id]
        conclusion = conclusion or case.hidden.expected_knowledge_conclusion
        if used is None:
            allowed = case.hidden.acceptable_support_claim_ids if conclusion == "SUPPORTED" else case.hidden.partial_support_claim_ids
            used = [claim_id for claim_id in retrieval.claim_ids if claim_id in allowed][:1]
            if conclusion == "INSUFFICIENT_EVIDENCE":
                used = []
        return {
            "case_id": case.public.stage5_case_id,
            "task_type": case.public.task_type,
            "analysis_status": case.hidden.expected_analysis_status,
            "result": deepcopy(case.hidden.expected_temporal_result),
            "knowledge_assessment": {"conclusion": conclusion, "used_claim_ids": used},
            "answer": "static",
        }

    def test_common_schema_is_answer_free_and_shared(self) -> None:
        schema = final_schema(self.case)
        self.assertEqual(schema["additionalProperties"], False)
        self.assertEqual(set(schema["properties"]), {"case_id", "task_type", "analysis_status", "result", "knowledge_assessment", "answer"})
        self.assertNotIn("example", canonical_json(schema).lower())

    def test_b1_and_b3_retrieval_identity_is_24_of_24(self) -> None:
        for case in self.built.cases:
            b1 = retrieve(self.corpus, case.public)
            b3 = retrieve(self.corpus, case.public)
            self.assertEqual(b1.query_material, b3.query_material)
            self.assertEqual(b1.query_hash, b3.query_hash)
            self.assertEqual(b1.claim_ids, b3.claim_ids)
            self.assertEqual(b1.package_hash, b3.package_hash)

    def test_b2_and_b3_tool_selection_requests_are_byte_identical(self) -> None:
        for case in self.built.cases:
            b2 = build_b2_selection_request(case, "m")
            b3 = build_b3_selection_request(case, "m")
            self.assertEqual(b2, b3)
            self.assertEqual(sha256_canonical(b2), sha256_canonical(b3))

    def test_knowledge_proposition_is_identical_and_model_visible_across_b1_b2_b3(self) -> None:
        for case in self.built.cases:
            retrieval = self.retrievals[case.public.stage5_case_id]
            trace = execute_tool_selection(
                case,
                self.built.windows[case.public.stage5_case_id],
                self.selection(case),
            )
            requests = (
                build_b1_request(case, "m", retrieval),
                build_b2_selection_request(case, "m"),
                build_b2_final_request(case, "m", trace.tool_result),
                build_b3_selection_request(case, "m"),
                build_b3_final_request(case, "m", trace.tool_result, retrieval),
            )
            visible = []
            for request in requests:
                content = json.loads(request["messages"][-1]["content"])
                visible.append(
                    content["common_case_contract"]["case"]["knowledge_proposition"]
                )
            self.assertEqual(visible, [case.public.knowledge_proposition] * 5)

    def test_prompt_template_hashes_remain_frozen(self) -> None:
        self.assertEqual(prompt_template_hashes(), {
            "common_system": "403d40aa27d68333f23e1571bb489b95104bfce452238dd6c600980536266afb",
            "knowledge_system": "3aa4c02ce152834f5b559933b78b712af459f2923b235bcabcc9d89a641e3096",
            "b1_final": "81061fa3c44c26d8ca3a90bf0cc908a529381703d2bb167497fbe1c145a60839",
            "tool_selection": "eb5fb065cabca974de635a1602c70e2ab2753b28d25c190acd9a222edb75f5a3",
            "b2_final": "9beb06207e22170d2b6ec9265b489b0fbaeebb5a578ca942e7064b9050e85f96",
            "b3_final": "03924828a526f2a29359833ebc14214eadc73274c5eaa980eac24a1bfe0dd457",
            "tool_schemas": "9947011678a381f9efc324eb77747f285e004e60b2ad95f762b2b8c49aac1e87",
            "public_task_definitions": "7c17a046b52138990343997e41c88a58cc2ca3aa83545de263d8d119e7f51806",
            "result_schema_templates": "928cfc912470bb678e2f7f78e506645f043ec3f04ca2855a4a9ed47e2525f1fb",
            "retrieval_protocol": "54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0",
            "prompt_version": "8285ce78d06d0c036f07d6f87f1937c381d1a6936a3222e4bbd79f13404ccdeb",
            "inference_binding": "21f25532b8a33857ecf7b0bc7170bc584d09428b614e9bed0bb06f39f4a717f3",
        })

    def test_all_requests_preserve_frozen_inference_binding(self) -> None:
        trace = execute_tool_selection(self.case, self.window, self.selection())
        requests = (
            build_b1_request(self.case, "m", self.retrieval),
            build_b2_selection_request(self.case, "m"),
            build_b2_final_request(self.case, "m", trace.tool_result),
            build_b3_selection_request(self.case, "m"),
            build_b3_final_request(self.case, "m", trace.tool_result, self.retrieval),
        )
        for request in requests:
            self.assertEqual(request["thinking"], {"type": "disabled"})
            self.assertEqual((request["temperature"], request["max_tokens"], request["stream"]), (0, 512, False))
            self.assertNotIn("response_format", request)
            self.assertNotIn("reasoning_effort", request)

    def test_b2_has_no_claim_surface_and_b3_has_only_allowlisted_claim_fields(self) -> None:
        trace = execute_tool_selection(self.case, self.window, self.selection())
        b2 = canonical_json(build_b2_final_request(self.case, "m", trace.tool_result))
        self.assertNotIn("KFS", b2)
        self.assertNotIn("gold_applicability", b2)
        b3 = build_b3_final_request(self.case, "m", trace.tool_result, self.retrieval)
        content = json.loads(b3["messages"][-1]["content"])
        claims = content["knowledge_evidence"]["retrieved_claims"]
        self.assertTrue(claims)
        self.assertTrue(all(set(claim) == set(MODEL_VISIBLE_CLAIM_FIELDS) for claim in claims))
        self.assertNotIn("gold_applicability", canonical_json(claims))

    def test_hidden_gold_injection_fails_closed(self) -> None:
        parsed = self.final()
        parsed["expected_knowledge_conclusion"] = self.case.hidden.expected_knowledge_conclusion
        result = evaluate_response(self.case, "B1", parsed, self.corpus, self.retrieval)
        self.assertFalse(result.final_schema_valid)

    def test_unknown_and_unretrieved_claim_ids_are_unsupported(self) -> None:
        for claim_id in ("KFS_UNKNOWN", next(item for item in self.corpus.claims_by_id if item not in self.retrieval.claim_ids)):
            parsed = self.final(used=[claim_id])
            result = evaluate_response(self.case, "B1", parsed, self.corpus, self.retrieval)
            self.assertFalse(result.used_claim_ids_valid)
            self.assertTrue(result.unsupported_attribution)

    def test_inapplicable_claim_used_as_support_is_unsupported(self) -> None:
        case = next(case for case in self.built.cases if case.hidden.inapplicable_claim_ids)
        inapplicable = case.hidden.inapplicable_claim_ids[0]
        retrieval = self.retrievals[case.public.stage5_case_id]
        forced = replace(retrieval, claim_ids=(inapplicable,) + retrieval.claim_ids[1:])
        parsed = self.final(case, used=[inapplicable])
        result = evaluate_response(case, "B1", parsed, self.corpus, forced)
        self.assertFalse(result.used_claim_ids_valid)
        self.assertTrue(result.unsupported_attribution)

    def test_partially_supported_conclusion_with_empty_ids_fails(self) -> None:
        case = next(case for case in self.built.cases if case.hidden.expected_knowledge_conclusion == "PARTIALLY_SUPPORTED")
        parsed = self.final(case, conclusion="PARTIALLY_SUPPORTED", used=[])
        result = evaluate_response(case, "B1", parsed, self.corpus, self.retrievals[case.public.stage5_case_id])
        self.assertTrue(result.knowledge_conclusion_accuracy)
        self.assertFalse(result.knowledge_attribution_accuracy)
        self.assertTrue(result.unsupported_attribution)

    def test_supported_traceable_eligibility_excludes_insufficient_gold(self) -> None:
        insufficient = next(
            case for case in self.built.cases
            if case.hidden.expected_knowledge_conclusion == "INSUFFICIENT_EVIDENCE"
        )
        insufficient_result = evaluate_response(
            insufficient,
            "B1",
            self.final(insufficient, conclusion="INSUFFICIENT_EVIDENCE", used=[]),
            self.corpus,
            self.retrievals[insufficient.public.stage5_case_id],
        )
        self.assertIsNone(insufficient_result.supported_traceable_explanation)

        partial = next(
            item for item in self.built.cases
            if item.hidden.expected_knowledge_conclusion == "PARTIALLY_SUPPORTED"
        )
        partial_result = evaluate_response(
            partial,
            "B1",
            self.final(partial, conclusion="PARTIALLY_SUPPORTED", used=[]),
            self.corpus,
            self.retrievals[partial.public.stage5_case_id],
        )
        self.assertIsInstance(partial_result.supported_traceable_explanation, bool)

        synthetic_supported = replace(
            partial,
            hidden=replace(partial.hidden, expected_knowledge_conclusion="SUPPORTED"),
        )
        supported_result = evaluate_response(
            synthetic_supported,
            "B1",
            self.final(synthetic_supported, conclusion="SUPPORTED", used=[]),
            self.corpus,
            self.retrievals[partial.public.stage5_case_id],
        )
        self.assertIsInstance(supported_result.supported_traceable_explanation, bool)

    def test_insufficient_b2_nonempty_claim_remains_outside_traceable_denominator(self) -> None:
        records = []
        targeted_result = None
        for case in self.built.cases:
            insufficient = case.hidden.expected_knowledge_conclusion == "INSUFFICIENT_EVIDENCE"
            parsed = self.final(case, used=["KFS_FAKE"] if insufficient else [])
            trace = execute_tool_selection(
                case,
                self.built.windows[case.public.stage5_case_id],
                self.selection(case),
            )
            result = evaluate_response(case, "B2", parsed, self.corpus, None, trace=trace)
            records.append({"baseline": "B2", "evaluation": result.to_dict()})
            if insufficient and targeted_result is None:
                targeted_result = result

        self.assertIsNotNone(targeted_result)
        self.assertFalse(targeted_result.final_schema_valid)
        self.assertFalse(targeted_result.used_claim_ids_valid)
        self.assertTrue(targeted_result.unsupported_attribution)
        self.assertIsNone(targeted_result.supported_traceable_explanation)
        self.assertEqual(
            comparison_summary(records)["B2"]["supported_traceable_eligible_count"],
            8,
        )

    def test_b2_nonempty_used_ids_fails_schema(self) -> None:
        trace = execute_tool_selection(self.case, self.window, self.selection())
        parsed = self.final(used=[self.retrieval.claim_ids[0]])
        result = evaluate_response(self.case, "B2", parsed, self.corpus, None, trace=trace)
        self.assertFalse(result.final_schema_valid)
        self.assertIn("B2_NONEMPTY_USED_CLAIM_IDS", result.errors)

    def test_wrong_tool_wrong_args_and_no_tool_fail_without_execution(self) -> None:
        wrong_tool = next(schema["name"] for schema in tool_schemas() if schema["name"] != self.case.source_case.hidden.required_tool_name)
        wrong = parse_tool_selection(canonical_json({"decision": "CALL_TOOL", "tool_name": wrong_tool, "arguments": self.case.source_case.hidden.expected_arguments}))
        self.assertTrue(execute_tool_selection(self.case, self.window, wrong).invalid_tool_call)
        for arguments in ({"variable": "WRONG"}, {"window_id": "WRONG"}):
            self.assertTrue(execute_tool_selection(self.case, self.window, self.selection(**arguments)).invalid_tool_call)
        no_tool = parse_tool_selection('{"decision":"NO_TOOL","tool_name":null,"arguments":{}}')
        self.assertTrue(execute_tool_selection(self.case, self.window, no_tool).no_tool_when_required)

    def test_invalid_json_and_contradictory_tool_result_fail(self) -> None:
        with self.assertRaisesRegex(ValueError, "PARSE_FAILURE"):
            parse_strict_json("not json")
        trace = execute_tool_selection(self.case, self.window, self.selection())
        parsed = self.final()
        key = next(iter(parsed["result"]))
        parsed["result"][key] = "CONTRADICTION"
        result = evaluate_response(self.case, "B3", parsed, self.corpus, self.retrieval, trace=trace)
        self.assertFalse(result.temporal_structured_result_exact_accuracy)
        self.assertFalse(result.tool_output_consistency)


if __name__ == "__main__":
    unittest.main()
