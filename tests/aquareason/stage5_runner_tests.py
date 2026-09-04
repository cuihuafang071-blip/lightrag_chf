from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.run_stage5_bounded import run_bounded
from aquareason.stage4_protocol import STAGE4_BASE_URL_CANDIDATE, STAGE4_MODEL_CANDIDATE
from aquareason.stage4_provider import ProviderFailure, ScriptedMockProvider


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class FailingNoNetworkExecutionProvider:
    """Exercise execute=True manifest semantics without making a network call."""

    def __init__(self) -> None:
        self.call_count = 0

    @property
    def public_identity(self):
        return {"provider": "NO_NETWORK_CONTRACT_STUB", "base_url": STAGE4_BASE_URL_CANDIDATE}

    def complete(self, payload):
        self.call_count += 1
        raise ProviderFailure("PROVIDER_FAILURE: intentional no-network contract stub")


class Stage5RunnerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.output_dir = Path(cls.temp_dir.name) / "static"
        cls.result = run_bounded(DATASET_ROOT, cls.output_dir, execute=False)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temp_dir.cleanup()

    def test_full_no_api_run_has_24_cases_72_records_120_rounds(self) -> None:
        manifest = self.result["run_manifest"]
        self.assertEqual(manifest["case_count"], 24)
        self.assertEqual(manifest["records_written"], 72)
        self.assertEqual(manifest["b1_provider_rounds"], 24)
        self.assertEqual(manifest["b2_provider_rounds"], 48)
        self.assertEqual(manifest["b3_provider_rounds"], 48)
        self.assertEqual(manifest["total_mock_provider_rounds"], 120)
        self.assertEqual(manifest["api_calls"], 0)
        self.assertFalse(manifest["llm_api_executed"])
        self.assertEqual(manifest["experiment_run"], 0)

    def test_four_minimal_artifacts_are_written(self) -> None:
        expected = {"run_manifest.json", "case_manifest.json", "responses.jsonl", "comparison_summary.json"}
        self.assertEqual({path.name for path in self.output_dir.iterdir()}, expected)
        self.assertEqual(len((self.output_dir / "responses.jsonl").read_text(encoding="utf-8").splitlines()), 72)

    def test_b1_b3_retrieval_and_b2_b3_tool_identity_pass(self) -> None:
        manifest = self.result["run_manifest"]
        self.assertTrue(manifest["b1_b3_retrieval_identity"])
        self.assertTrue(manifest["b2_b3_tool_identity"])
        by_case = {}
        for record in self.result["records"]:
            by_case.setdefault(record["case_id"], {})[record["baseline"]] = record
        self.assertEqual(len(by_case), 24)
        for records in by_case.values():
            self.assertEqual(records["B1"]["retrieved_claim_ids"], records["B3"]["retrieved_claim_ids"])
            self.assertEqual(records["B2"]["requests"][0], records["B3"]["requests"][0])

    def test_temporal_mock_path_and_tool_consistency_pass(self) -> None:
        for record in self.result["records"]:
            self.assertTrue(record["evaluation"]["final_schema_valid"])
            self.assertTrue(record["evaluation"]["temporal_structured_result_exact_accuracy"])
            if record["baseline"] in {"B2", "B3"}:
                self.assertTrue(record["evaluation"]["valid_tool_call"])
                self.assertTrue(record["evaluation"]["tool_output_consistency"])

    def test_static_traceable_eligible_count_and_secondary_conclusion_diagnostic(self) -> None:
        summary = self.result["comparison_summary"]
        self.assertEqual(summary["primary_rq2_metrics"], [
            "knowledge_attribution_accuracy",
            "supported_traceable_explanation_rate",
            "unsupported_attribution_rate",
        ])
        self.assertTrue(summary["secondary_knowledge_diagnostic"]["not_primary_rq2_metric"])
        for baseline in ("B1", "B2", "B3"):
            self.assertEqual(summary[baseline]["supported_traceable_eligible_count"], 8)
        self.assertEqual(summary["B2"]["knowledge_conclusion_accuracy"], 1.0)
        self.assertNotEqual(
            summary["B2"]["knowledge_conclusion_accuracy"],
            summary["B2"]["knowledge_attribution_accuracy"],
        )

    def test_logged_request_hashes_match_frozen_semantic_payload(self) -> None:
        for record in self.result["records"]:
            for request in record["requests"]:
                payload = request["payload_without_secret"]
                self.assertEqual(request["request_hash"], sha256_canonical(payload))
                self.assertEqual(payload["thinking"], {"type": "disabled"})
                self.assertEqual((payload["temperature"], payload["max_tokens"], payload["stream"]), (0, 512, False))

    def test_public_runtime_hidden_separation_and_secret_absence(self) -> None:
        serialized = "\n".join(path.read_text(encoding="utf-8") for path in self.output_dir.iterdir())
        for forbidden in ("gold_applicability_basis", "acceptable_support_claim_ids", "partial_support_claim_ids", "inapplicable_claim_ids", "Authorization", "AQUAREASON_LLM_API_KEY"):
            self.assertNotIn(forbidden, serialized)
        self.assertFalse(self.result["run_manifest"]["secret_fields_recorded"])

    def test_execute_mismatch_fails_before_network(self) -> None:
        with tempfile.TemporaryDirectory() as output:
            with patch.dict(os.environ, {"AQUAREASON_LLM_BASE_URL": "https://example.invalid"}):
                with self.assertRaisesRegex(ValueError, "STAGE4_PROVIDER_BINDING_MISMATCH"):
                    run_bounded(DATASET_ROOT, output, model=STAGE4_MODEL_CANDIDATE, execute=True)

    def test_static_provider_failure_does_not_retry_or_call_network(self) -> None:
        provider = ScriptedMockProvider([RuntimeError("offline"), "UNEXPECTED_B2", "UNEXPECTED_B3"])
        with tempfile.TemporaryDirectory() as output:
            result = run_bounded(DATASET_ROOT, output, execute=False, provider=provider)
        self.assertEqual(provider.call_count, 1)
        self.assertEqual(len(provider.requests), 1)
        self.assertEqual(len(result["records"]), 1)
        self.assertEqual([record["baseline"] for record in result["records"]], ["B1"])
        self.assertEqual(result["run_manifest"]["api_calls"], 0)
        self.assertFalse(result["run_manifest"]["run_valid"])
        self.assertEqual(result["records"][0]["evaluation"]["outcome"], "PROVIDER_FAILURE")

    def test_b2_selection_provider_failure_stops_before_b3_without_retry(self) -> None:
        b1_content = self.result["records"][0]["responses"][0]["content"]
        provider = ScriptedMockProvider([b1_content, RuntimeError("B2 selection offline"), "UNEXPECTED_B3"])
        with tempfile.TemporaryDirectory() as output:
            result = run_bounded(DATASET_ROOT, output, execute=False, provider=provider)
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(len(provider.requests), 2)
        self.assertEqual([record["baseline"] for record in result["records"]], ["B1", "B2"])
        self.assertEqual(result["records"][-1]["evaluation"]["outcome"], "PROVIDER_FAILURE")
        self.assertFalse(result["run_manifest"]["run_valid"])

    def test_b3_selection_provider_failure_stops_immediately_without_retry(self) -> None:
        first_case = self.result["records"][:3]
        provider = ScriptedMockProvider([
            first_case[0]["responses"][0]["content"],
            first_case[1]["responses"][0]["content"],
            first_case[1]["responses"][1]["content"],
            RuntimeError("B3 selection offline"),
            "UNEXPECTED_NEXT_CASE",
        ])
        with tempfile.TemporaryDirectory() as output:
            result = run_bounded(DATASET_ROOT, output, execute=False, provider=provider)
        self.assertEqual(provider.call_count, 4)
        self.assertEqual(len(provider.requests), 4)
        self.assertEqual([record["baseline"] for record in result["records"]], ["B1", "B2", "B3"])
        self.assertEqual(result["records"][-1]["evaluation"]["outcome"], "PROVIDER_FAILURE")
        self.assertFalse(result["run_manifest"]["run_valid"])

    def test_execute_manifest_contract_sets_experiment_run_one_without_network(self) -> None:
        provider = FailingNoNetworkExecutionProvider()
        with tempfile.TemporaryDirectory() as output:
            with patch.dict(os.environ, {"AQUAREASON_LLM_BASE_URL": STAGE4_BASE_URL_CANDIDATE}):
                result = run_bounded(DATASET_ROOT, output, execute=True, provider=provider)
        manifest = result["run_manifest"]
        self.assertEqual(provider.call_count, 1)
        self.assertEqual(manifest["experiment_run"], 1)
        self.assertTrue(manifest["llm_api_executed"])
        self.assertEqual(manifest["api_calls"], 1)
        self.assertFalse(manifest["run_valid"])


if __name__ == "__main__":
    unittest.main()
