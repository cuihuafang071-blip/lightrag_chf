from __future__ import annotations

import json
import unittest
from copy import deepcopy
from pathlib import Path

from aquareason.data import FWIDataset
from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.stage4_cases import Stage4CaseBuilder
from aquareason.stage4_evaluator import evaluate_response, paired_summary
from aquareason.stage4_protocol import (
    THINKING,
    build_b0_request,
    build_b2_final_request,
    build_b2_selection_request,
    common_case_contract,
    execute_tool_selection,
    fairness_fingerprint,
    final_schema,
    invalid_trace,
    parse_strict_json,
    parse_tool_selection,
    prompt_template_hashes,
    task_definition,
    tool_schemas,
    validate_tool_schema_integrity,
)
from aquareason.stage4_provider import ProviderFailure, ScriptedMockProvider


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class Stage4ProtocolEvaluatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.dataset = FWIDataset.load(DATASET_ROOT)
        cls.built = Stage4CaseBuilder(cls.dataset).build()
        cls.case = cls.built.cases[0]
        cls.window = cls.built.windows[cls.case.public.case_id]

    def final(self, case=None):
        case = case or self.case
        return {"case_id": case.public.case_id, "task_type": case.public.task_type, "analysis_status": case.hidden.expected_analysis_status, "result": deepcopy(case.hidden.expected_final_result), "answer": "brief"}

    def valid_selection(self, case=None):
        case = case or self.case
        return parse_tool_selection(canonical_json({"decision": "CALL_TOOL", "tool_name": case.hidden.required_tool_name, "arguments": case.hidden.expected_arguments}))

    def test_tool_schema_integrity_exactly_matches_four_frozen_tools(self) -> None:
        self.assertTrue(validate_tool_schema_integrity())
        self.assertEqual(len(tool_schemas()), 4)

    def test_b0_b2_fairness_common_contract_and_settings(self) -> None:
        fingerprint = fairness_fingerprint(self.case, "explicit-model")
        self.assertTrue(all(value for key, value in fingerprint.items() if key.endswith("_equal")))
        self.assertEqual(common_case_contract(self.case)["observation_payload"], self.case.model_visible_payload())

    def test_all_b0_b2_requests_have_hashed_non_thinking_binding(self) -> None:
        trace = execute_tool_selection(self.case, self.window, self.valid_selection())
        self.assertIsNotNone(trace.tool_result)
        requests = (
            build_b0_request(self.case, "m"),
            build_b2_selection_request(self.case, "m"),
            build_b2_final_request(self.case, "m", trace.tool_result),
        )
        for request in requests:
            self.assertEqual(request["thinking"], {"type": "disabled"})
            self.assertEqual(request["thinking"], THINKING)
            self.assertNotIn("reasoning_effort", request)
            self.assertNotIn("response_format", request)
            without_thinking = deepcopy(request)
            without_thinking.pop("thinking")
            self.assertNotEqual(sha256_canonical(request), sha256_canonical(without_thinking))

    def test_prompt_semantics_hashes_are_unchanged(self) -> None:
        hashes = prompt_template_hashes()
        expected = {
            "common_system": "403d40aa27d68333f23e1571bb489b95104bfce452238dd6c600980536266afb",
            "b2_tool_selection": "eb5fb065cabca974de635a1602c70e2ab2753b28d25c190acd9a222edb75f5a3",
            "b2_final": "bf37afdf64635a6637f359ddef5571130c79758ad1d5010bb110d44a32d64311",
            "tool_schemas": "9947011678a381f9efc324eb77747f285e004e60b2ad95f762b2b8c49aac1e87",
            "public_task_definitions": "7c17a046b52138990343997e41c88a58cc2ca3aa83545de263d8d119e7f51806",
            "result_schema_templates": "928cfc912470bb678e2f7f78e506645f043ec3f04ca2855a4a9ed47e2525f1fb",
            "prompt_version": "4b1d084edbd963b9e8d283fa4683c55337ca0e591d413d58a540ae28fc410bc7",
        }
        self.assertEqual({key: hashes[key] for key in expected}, expected)
        self.assertIn("inference_binding", hashes)

    def test_common_contract_has_public_task_definition_and_unbiased_type_schema(self) -> None:
        for case in self.built.cases:
            common = common_case_contract(case)
            self.assertEqual(common["task_definition"], task_definition(case.public.task_type))
            schema = final_schema(case)
            self.assertEqual(schema["type"], "object")
            self.assertEqual(schema["additionalProperties"], False)
            self.assertIn("properties", schema)
        t2 = next(case for case in self.built.cases if case.public.task_type == "T2_CHANGE_POINT")
        t2_result = final_schema(t2)["properties"]["result"]
        self.assertEqual(t2_result["properties"]["change_detected"], {"type": "boolean"})
        self.assertEqual(t2_result["properties"]["change_timestamp"]["type"], ["string", "null"])
        self.assertNotIn(True, t2_result.values())

    def test_public_t3_grammar_and_t4_vocabulary_are_explicit(self) -> None:
        t3 = task_definition("T3_OBSERVATION_ANOMALY")
        self.assertIn("RECORDED_QC_EVENT:<raw_qc_token>", t3["recorded_qc_token_grammar"])
        self.assertEqual(len(t3["fixed_programmatic_tokens"]), 2)
        t4 = task_definition("T4_SENSOR_SUSPECT")
        self.assertIn("PUBLISHER_ZERO_ARTIFACT", t4["allowed_evidence_types"])
        self.assertIn("EXPLICIT_PUBLISHER_QC_FLAG", t4["allowed_evidence_types"])
        self.assertIn("SENSOR_SUSPECTED", t4["state_mapping"])

    def test_requests_do_not_contain_hidden_gold(self) -> None:
        for request in (build_b0_request(self.case, "m"), build_b2_selection_request(self.case, "m")):
            text = canonical_json(request)
            self.assertNotIn("expected_observation_state", text)
            self.assertNotIn("ground_truth_level", text)
            self.assertNotIn("required_tool_set", text)

    def test_valid_b0_and_valid_b2_results_pass(self) -> None:
        b0 = evaluate_response(self.case, "B0", self.final())
        trace = execute_tool_selection(self.case, self.window, self.valid_selection())
        b2 = evaluate_response(self.case, "B2", self.final(), trace=trace)
        self.assertTrue(b0.structured_result_exact_accuracy)
        self.assertTrue(b2.structured_result_exact_accuracy)
        self.assertTrue(b2.tool_output_consistency)

    def test_wrong_tool_is_invalid_without_execution(self) -> None:
        wrong = next(schema["name"] for schema in tool_schemas() if schema["name"] != self.case.hidden.required_tool_name)
        selection = parse_tool_selection(canonical_json({"decision": "CALL_TOOL", "tool_name": wrong, "arguments": self.case.hidden.expected_arguments}))
        trace = execute_tool_selection(self.case, self.window, selection)
        self.assertTrue(trace.invalid_tool_call)
        self.assertIsNone(trace.tool_result)

    def test_wrong_variable_and_wrong_window_are_invalid(self) -> None:
        for arguments in ({"window_id": self.case.public.window_id, "variable": "WRONG"}, {"window_id": "wrong", "variable": self.case.public.variable}):
            selection = parse_tool_selection(canonical_json({"decision": "CALL_TOOL", "tool_name": self.case.hidden.required_tool_name, "arguments": arguments}))
            trace = execute_tool_selection(self.case, self.window, selection)
            self.assertTrue(trace.invalid_tool_call)
            self.assertIsNone(trace.tool_result)

    def test_no_tool_when_required_is_failure(self) -> None:
        selection = parse_tool_selection('{"decision":"NO_TOOL","tool_name":null,"arguments":{}}')
        trace = execute_tool_selection(self.case, self.window, selection)
        self.assertTrue(trace.no_tool_when_required)
        self.assertFalse(trace.valid_tool_call)

    def test_invalid_json_and_multiple_tool_calls_fail_closed(self) -> None:
        with self.assertRaisesRegex(ValueError, "PARSE_FAILURE"):
            parse_strict_json("not json")
        with self.assertRaisesRegex(ValueError, "REDUNDANT_OR_INVALID_TOOL_CALL"):
            parse_tool_selection('[{"decision":"CALL_TOOL"},{"decision":"CALL_TOOL"}]')
        self.assertTrue(invalid_trace("REDUNDANT_OR_INVALID_TOOL_CALL").redundant_tool_call)

    def test_final_result_contradicting_tool_output_fails_consistency(self) -> None:
        trace = execute_tool_selection(self.case, self.window, self.valid_selection())
        final = self.final()
        key = next(iter(final["result"]))
        final["result"][key] = "CONTRADICTION"
        evaluated = evaluate_response(self.case, "B2", final, trace=trace)
        self.assertFalse(evaluated.tool_output_consistency)
        self.assertIn("TOOL_OUTPUT_INCONSISTENT", evaluated.errors)

    def test_hidden_gold_injection_attempt_fails_final_schema(self) -> None:
        final = self.final()
        final["expected_observation_state"] = self.case.hidden.expected_observation_state
        evaluated = evaluate_response(self.case, "B0", final)
        self.assertFalse(evaluated.final_schema_valid)

    def test_numeric_fidelity_tolerance_is_not_wide(self) -> None:
        trend_case = next(case for case in self.built.cases if case.public.task_type == "T1_TREND" and case.hidden.expected_analysis_status == "OK")
        exact = self.final(trend_case)
        exact["result"]["start_value"] += 1e-10
        self.assertTrue(evaluate_response(trend_case, "B0", exact).structured_result_exact_accuracy)
        wide = self.final(trend_case)
        wide["result"]["start_value"] += 1e-8
        self.assertFalse(evaluate_response(trend_case, "B0", wide).structured_result_exact_accuracy)

    def test_t1_trend_accuracy_is_class_only_not_numeric_fidelity(self) -> None:
        trend_case = next(case for case in self.built.cases if case.public.task_type == "T1_TREND" and case.hidden.expected_analysis_status == "OK")
        final = self.final(trend_case)
        final["result"]["slope_per_hour"] += 0.5
        evaluated = evaluate_response(trend_case, "B0", final)
        self.assertTrue(evaluated.t1_trend_accuracy)
        self.assertFalse(evaluated.structured_result_exact_accuracy)

    def test_paired_summary_exposes_aligned_rq1_metrics(self) -> None:
        records = []
        for case in self.built.cases:
            for baseline in ("B0", "B2"):
                trace = None
                if baseline == "B2":
                    trace = execute_tool_selection(case, self.built.windows[case.public.case_id], self.valid_selection(case))
                evaluation = evaluate_response(case, baseline, self.final(case), trace=trace)
                records.append({"baseline": baseline, "task_type": case.public.task_type, "evaluation": evaluation.to_dict()})
        summary = paired_summary(records)
        required = {
            "structured_result_exact_accuracy",
            "t1_trend_accuracy",
            "t2_change_detection_accuracy",
            "t2_change_timestamp_error_seconds",
            "t3_anomaly_accuracy",
            "t4_sensor_suspect_accuracy",
        }
        self.assertTrue(required.issubset(summary["B0"]))
        self.assertTrue(required.issubset(summary["B2"]))
        self.assertIn("eligible_count", summary["B0"]["t2_change_timestamp_error_seconds"])
        self.assertNotIn("task_result_accuracy", summary["B0"])

    def test_provider_failure_is_separate_and_mock_never_retries(self) -> None:
        provider = ScriptedMockProvider([RuntimeError("offline")])
        with self.assertRaises(ProviderFailure):
            provider.complete(build_b0_request(self.case, "m"))
        self.assertEqual(provider.call_count, 1)

    def test_mock_request_cannot_leak_secret_header(self) -> None:
        provider = ScriptedMockProvider([json.dumps(self.final())])
        provider.complete(build_b0_request(self.case, "m"))
        serialized = canonical_json(provider.requests)
        self.assertNotIn("Authorization", serialized)
        self.assertNotIn("API_KEY", serialized)


if __name__ == "__main__":
    unittest.main()
