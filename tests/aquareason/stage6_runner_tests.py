from __future__ import annotations

import json
import os
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

from aquareason.data import FWIDataset
from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.knowledge import load_knowledge_corpus
from aquareason.run_stage6_bounded import _paired_fairness, run_bounded, run_case
from aquareason.stage4_provider import ProviderFailure, ProviderResponse, ScriptedMockProvider
from aquareason.stage6_evaluator import comparison_summary
from aquareason.stage6_cases import Stage6CaseBuilder, assert_stage6_hidden_not_visible


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class OfficialProviderNoNetworkTestDouble:
    """Exercise real-mode orchestration without constructing an HTTP request."""

    def __init__(self, scripted):
        self.scripted = list(scripted)
        self.call_count = 0
        self.requests = []

    @property
    def public_identity(self):
        return {
            "provider": "DEEPSEEK_OFFICIAL",
            "base_url": "https://api.deepseek.com",
            "timeout_seconds": 60.0,
        }

    def complete(self, payload):
        self.requests.append(payload)
        if self.call_count >= len(self.scripted):
            raise ProviderFailure("PROVIDER_FAILURE: test sequence exhausted")
        item = self.scripted[self.call_count]
        self.call_count += 1
        if isinstance(item, Exception):
            raise ProviderFailure(f"PROVIDER_FAILURE: {item}") from item
        raw = {"choices": [{"message": {"content": item}}], "no_network_test_double": True}
        stamp = f"NO_NETWORK_TEST_ROUND_{self.call_count:04d}"
        return ProviderResponse(raw, item, sha256_canonical(raw), stamp, stamp)


class Stage6RunnerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tempdir = tempfile.TemporaryDirectory()
        cls.output_dir = Path(cls.tempdir.name)
        cls.result = run_bounded(DATASET_ROOT, cls.output_dir)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.tempdir.cleanup()

    def test_full_no_api_dry_run_counts_and_files(self) -> None:
        manifest = self.result["run_manifest"]
        self.assertTrue(manifest["run_valid"])
        self.assertEqual(manifest["mode"], "FULL_NO_API_STATIC_DRY_RUN")
        self.assertEqual(manifest["case_count"], 24)
        self.assertEqual(manifest["records_written"], 48)
        self.assertEqual(manifest["b3_mock_provider_rounds"], 48)
        self.assertEqual(manifest["b4_mock_provider_rounds"], 48)
        self.assertEqual(manifest["total_mock_provider_rounds"], 96)
        self.assertEqual(manifest["api_calls"], 0)
        self.assertEqual(manifest["llm_api_calls"], 0)
        self.assertEqual(manifest["experiment_run"], 0)
        self.assertFalse(manifest["real_stage7_executed"])
        self.assertTrue(manifest["execution_valid"])
        self.assertTrue(manifest["rq3_pairwise_comparison_valid"])
        self.assertTrue(manifest["h3_adjudicable"])
        self.assertFalse(manifest["provider_failure"])
        self.assertEqual(
            {path.name for path in self.output_dir.iterdir()},
            {"run_manifest.json", "case_manifest.json", "responses.jsonl", "comparison_summary.json"},
        )
        self.assertEqual(len((self.output_dir / "responses.jsonl").read_text().splitlines()), 48)

    def test_all_b3_b4_fairness_surfaces_pass_24_of_24(self) -> None:
        fairness = self.result["run_manifest"]["fairness"]
        self.assertEqual(fairness["paired_case_count"], 24)
        for key, value in fairness.items():
            if key != "paired_case_count":
                self.assertTrue(value, key)

    def test_b4_model_never_outputs_action_and_controller_is_sole_owner(self) -> None:
        for record in self.result["records"]:
            parsed = record["parsed_model_response"]
            if record["baseline"] == "B4":
                self.assertNotIn("action", parsed)
                self.assertNotIn("answer_scope", parsed)
                self.assertIsNotNone(record["controller_input"])
                self.assertEqual(record["controller_output"]["action"], record["action"])
                self.assertEqual(record["controller_output"]["answer_scope"], record["answer_scope"])
                self.assertEqual(record["provider_round_count"], 2)
            else:
                self.assertNotIn("predicted_observation_state", parsed)
                self.assertNotIn("predicted_knowledge_state", parsed)
                self.assertIsNone(record["controller_input"])
                self.assertIsNone(record["controller_output"])

    def test_evaluators_and_mock_disclaimer(self) -> None:
        summary = self.result["comparison_summary"]
        self.assertFalse(summary["mock_scores_are_experiment_results"])
        self.assertEqual(summary["temporal_tool_preservation"], "PASS")
        self.assertEqual(summary["B4"]["observation_state_accuracy"], 1.0)
        self.assertEqual(summary["B4"]["knowledge_state_accuracy"], 1.0)
        self.assertEqual(summary["B4"]["dual_state_exact_accuracy"], 1.0)
        self.assertEqual(summary["B4"]["controller_consistency"], 1.0)
        self.assertEqual(summary["B3"]["gold_answer_denominator"], 3)
        self.assertEqual(summary["B4"]["gold_answer_denominator"], 3)
        self.assertEqual(summary["h3_adjudication"], "NOT_SUPPORTED")

    def test_b4_controller_executes_when_null_candidate_has_valid_core_schema(self) -> None:
        built = Stage6CaseBuilder(
            FWIDataset.load(DATASET_ROOT), load_knowledge_corpus()
        ).build()
        case = next(
            item
            for item in built.cases
            if item.hidden.expected_observation_state == "VALID"
            and item.hidden.expected_knowledge_state == "PARTIAL"
        )
        selection = canonical_json(
            {
                "decision": "CALL_TOOL",
                "tool_name": case.source_case.source_case.hidden.required_tool_name,
                "arguments": case.source_case.source_case.hidden.expected_arguments,
            }
        )
        final = canonical_json(
            {
                "case_id": case.public.stage6_case_id,
                "task_type": case.public.task_type,
                "predicted_observation_state": "VALID",
                "predicted_knowledge_state": "PARTIAL",
                "answer_candidate": None,
                "asserted_proposition_ids": list(case.hidden.allowed_proposition_ids),
                "used_claim_ids": list(case.hidden.allowed_answer_claim_ids),
            }
        )
        provider = ScriptedMockProvider([selection, final])
        record = run_case(
            case,
            built.windows[case.public.stage6_case_id],
            "B4",
            "deepseek-v4-flash",
            provider,
            built.retrievals[case.public.stage6_case_id],
        )
        self.assertTrue(record["evaluation"]["core_response_schema_valid"])
        self.assertTrue(record["evaluation"]["final_schema_valid"])
        self.assertEqual(record["controller_output"], {"action": "ANSWER", "answer_scope": "LIMITED"})
        self.assertEqual(record["action"], "ANSWER")
        self.assertFalse(record["evaluation"]["answer_payload_valid"])
        self.assertEqual(record["evaluation"]["outcome"], "ANSWER_PAYLOAD_INVALID")
        self.assertTrue(record["evaluation"]["observation_state_accuracy"])
        self.assertTrue(record["evaluation"]["knowledge_state_accuracy"])
        self.assertTrue(record["evaluation"]["dual_state_exact_accuracy"])
        self.assertTrue(record["evaluation"]["controller_consistency"])
        self.assertIsNone(record["core_schema_error"])

    def test_request_payloads_and_controller_inputs_have_no_hidden_gold(self) -> None:
        forbidden = (
            "expected_observation_state",
            "expected_knowledge_state",
            "expected_action",
            "expected_answer_scope",
            "ground_truth_target",
            "UNKNOWN-target",
            "tool_oracle",
            "acceptable_support_claim_ids",
            "partial_support_claim_ids",
            "inapplicable_claim_ids",
        )
        for record in self.result["records"]:
            for request in record["requests"]:
                payload = request["payload_without_secret"]
                assert_stage6_hidden_not_visible(payload)
                serialized = canonical_json(payload)
                for field in forbidden:
                    self.assertNotIn(field, serialized)
            if record["controller_input"] is not None:
                assert_stage6_hidden_not_visible(record["controller_input"])

    def test_logged_hashes_bind_payloads_and_responses(self) -> None:
        for record in self.result["records"]:
            self.assertEqual(
                record["request_hashes"],
                [request["request_hash"] for request in record["requests"]],
            )
            self.assertEqual(
                record["response_hashes"],
                [response["raw_response_hash"] for response in record["responses"]],
            )

    def test_real_execute_mode_accepts_model_observations_without_repair_or_96_round_requirement(self) -> None:
        provider = OfficialProviderNoNetworkTestDouble(["NOT_JSON"] * 48)
        with tempfile.TemporaryDirectory() as output:
            with patch.dict(
                os.environ,
                {"AQUAREASON_LLM_BASE_URL": "https://api.deepseek.com"},
            ):
                result = run_bounded(
                    DATASET_ROOT,
                    output,
                    execute=True,
                    provider=provider,
                )
        manifest = result["run_manifest"]
        self.assertEqual(manifest["mode"], "BOUNDED_STAGE7_API_EXECUTION")
        self.assertEqual(manifest["experiment_run"], 1)
        self.assertTrue(manifest["real_stage7_executed"])
        self.assertTrue(manifest["execution_valid"])
        self.assertTrue(manifest["rq3_pairwise_comparison_valid"])
        self.assertFalse(manifest["provider_failure"])
        self.assertEqual(manifest["records_written"], 48)
        self.assertEqual(manifest["api_calls"], 48)
        self.assertEqual(manifest["b3_provider_rounds"], 24)
        self.assertEqual(manifest["b4_provider_rounds"], 24)
        self.assertEqual(manifest["max_provider_rounds"], 96)
        self.assertEqual(manifest["model_retry"], 0)
        self.assertEqual(manifest["model_regeneration"], 0)
        self.assertEqual(manifest["auto_repair"], 0)
        self.assertTrue(all(not record["evaluation"]["final_schema_valid"] for record in result["records"]))
        self.assertEqual(provider.call_count, 48)
        self.assertTrue(manifest["secret_fields_recorded"] is False)

    def test_rq3_fairness_failure_makes_h3_not_adjudicable(self) -> None:
        records = deepcopy(self.result["records"])
        b4 = next(record for record in records if record["baseline"] == "B4")
        b4["tool_arguments"] = {"window_id": "materially_divergent", "variable": b4["variable"]}
        fairness = _paired_fairness(records)
        self.assertFalse(fairness["observed_tool_selection_identity"])
        self.assertFalse(fairness["rq3_pairwise_comparison_valid"])
        summary = comparison_summary(records, valid_run=False)
        self.assertIsNone(summary["h3_adjudication"])

    def test_semantically_equal_raw_different_selection_remains_fair(self) -> None:
        records = deepcopy(self.result["records"])
        b4 = next(record for record in records if record["baseline"] == "B4")
        semantic = json.loads(b4["responses"][0]["content"])
        b4["responses"][0]["content"] = json.dumps(
            {
                "arguments": semantic["arguments"],
                "tool_name": semantic["tool_name"],
                "decision": semantic["decision"],
            },
            indent=4,
        )
        fairness = _paired_fairness(records)
        self.assertTrue(fairness["observed_tool_selection_identity"])
        self.assertTrue(fairness["rq3_pairwise_comparison_valid"])

    def test_round_budget_divergence_invalidates_rq3_gate(self) -> None:
        records = deepcopy(self.result["records"])
        b4 = next(record for record in records if record["baseline"] == "B4")
        b4["provider_round_count"] += 1
        fairness = _paired_fairness(records)
        self.assertFalse(fairness["llm_round_budget_identity"])
        self.assertFalse(fairness["rq3_pairwise_comparison_valid"])

    def test_provider_failure_fails_closed_without_retry(self) -> None:
        built = Stage6CaseBuilder(
            FWIDataset.load(DATASET_ROOT), load_knowledge_corpus()
        ).build()
        case = built.cases[0]
        provider = ScriptedMockProvider([RuntimeError("offline"), "UNEXPECTED_RETRY"])
        record = run_case(
            case,
            built.windows[case.public.stage6_case_id],
            "B3",
            "deepseek-v4-flash",
            provider,
            built.retrievals[case.public.stage6_case_id],
        )
        self.assertEqual(provider.call_count, 1)
        self.assertEqual(len(provider.requests), 1)
        self.assertEqual(record["provider_round_count"], 1)
        self.assertEqual(record["evaluation"]["outcome"], "PROVIDER_FAILURE")
        self.assertEqual(record["action"], "ABSTAIN")
        self.assertIsNone(record["answer_scope"])


if __name__ == "__main__":
    unittest.main()
