from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.run_stage4_bounded import run_bounded
from aquareason.run_stage4_provider_smoke import run_provider_smoke
from aquareason.stage4_protocol import STAGE4_BASE_URL_CANDIDATE, STAGE4_MODEL_CANDIDATE
from aquareason.stage4_provider import ProviderResponse, ScriptedMockProvider


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class SmokeMockProvider:
    def __init__(self, raw: dict) -> None:
        self.raw = raw
        self.call_count = 0
        self.requests = []

    @property
    def public_identity(self):
        return {"provider": "SMOKE_MOCK", "base_url": STAGE4_BASE_URL_CANDIDATE}

    def complete(self, payload):
        self.call_count += 1
        self.requests.append(payload)
        content = self.raw.get("choices", [{}])[0].get("message", {}).get("content", "")
        return ProviderResponse(self.raw, content, sha256_canonical(self.raw), "MOCK_REQUESTED", "MOCK_RECEIVED")


def smoke_raw(*, content='{"status":"AQUAREASON_PROVIDER_SMOKE_PASS","value":4}', model=STAGE4_MODEL_CANDIDATE, fingerprint="fp_smoke", reasoning_content=None):
    return {
        "model": model,
        "system_fingerprint": fingerprint,
        "choices": [
            {
                "message": {"content": content, "reasoning_content": reasoning_content},
                "finish_reason": "stop",
            }
        ],
        "usage": {"completion_tokens_details": {"reasoning_tokens": 0}},
    }


class Stage4RunnerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.output_dir = Path(cls.temp_dir.name) / "dry-run"
        cls.result = run_bounded(DATASET_ROOT, cls.output_dir, model="stage4-static-mock", execute=False)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temp_dir.cleanup()

    def test_full_no_api_dry_run_covers_32_paired_cases(self) -> None:
        manifest = self.result["run_manifest"]
        self.assertEqual(manifest["case_count"], 32)
        self.assertEqual(manifest["records_written"], 64)
        self.assertEqual(manifest["api_calls"], 0)
        self.assertFalse(manifest["llm_api_executed"])
        self.assertEqual(manifest["b0_provider_calls"], 32)
        self.assertEqual(manifest["b2_tool_selection_calls"], 32)
        self.assertEqual(manifest["b2_final_calls"], 32)

    def test_dry_run_serializes_all_four_required_artifacts(self) -> None:
        expected = {"run_manifest.json", "case_manifest.json", "responses.jsonl", "comparison_summary.json"}
        self.assertEqual({path.name for path in self.output_dir.iterdir()}, expected)
        lines = (self.output_dir / "responses.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 64)
        self.assertTrue(all(json.loads(line)["provider_error"] is None for line in lines))

    def test_mock_pipeline_exercises_tool_and_evidence_path(self) -> None:
        b2 = [record for record in self.result["records"] if record["baseline"] == "B2"]
        self.assertTrue(all(record["provider_round_count"] == 2 for record in b2))
        self.assertTrue(all(record["tool_result"] is not None and record["tool_result"] != "NOT_APPLICABLE" for record in b2))
        self.assertTrue(all(record["observation_evidence_hash"] for record in b2))
        self.assertEqual(self.result["comparison_summary"]["B2_TOOL_USE"]["tool_output_consistency"], 1.0)
        for baseline in ("B0", "B2"):
            self.assertEqual(self.result["comparison_summary"][baseline]["structured_result_exact_accuracy"], 1.0)
            self.assertEqual(self.result["comparison_summary"][baseline]["t1_trend_accuracy"], 1.0)
            self.assertIn("t2_change_timestamp_error_seconds", self.result["comparison_summary"][baseline])

    def test_logged_request_hashes_include_non_thinking_payload(self) -> None:
        request_records = [request for record in self.result["records"] for request in record["requests"]]
        self.assertTrue(request_records)
        for request_record in request_records:
            payload = request_record["payload_without_secret"]
            self.assertEqual(payload["thinking"], {"type": "disabled"})
            self.assertEqual(request_record["request_hash"], sha256_canonical(payload))

    def test_model_binding_is_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as output:
            with self.assertRaisesRegex(ValueError, "model"):
                run_bounded(DATASET_ROOT, output, model="", execute=False)

    def test_execute_model_mismatch_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as output:
            with patch.dict(os.environ, {"AQUAREASON_LLM_BASE_URL": STAGE4_BASE_URL_CANDIDATE}):
                with self.assertRaisesRegex(ValueError, "STAGE4_PROVIDER_BINDING_MISMATCH"):
                    run_bounded(DATASET_ROOT, output, model="wrong-model", execute=True)

    def test_execute_base_url_mismatch_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as output:
            with patch.dict(os.environ, {"AQUAREASON_LLM_BASE_URL": "https://example.invalid"}):
                with self.assertRaisesRegex(ValueError, "STAGE4_PROVIDER_BINDING_MISMATCH"):
                    run_bounded(DATASET_ROOT, output, model=STAGE4_MODEL_CANDIDATE, execute=True)

    def test_provider_failure_preserves_partial_invalid_run(self) -> None:
        with tempfile.TemporaryDirectory() as output:
            result = run_bounded(DATASET_ROOT, output, model="m", execute=False, provider=ScriptedMockProvider([RuntimeError("offline")]))
            self.assertFalse(result["run_manifest"]["run_valid"])
            self.assertTrue(result["run_manifest"]["provider_failure"])
            self.assertEqual(result["run_manifest"]["records_written"], 1)
            self.assertEqual(result["records"][0]["evaluation"]["outcome"], "PROVIDER_FAILURE")
            self.assertEqual(result["run_manifest"]["api_calls"], 0)

    def test_smoke_static_mode_makes_zero_calls_and_is_synthetic(self) -> None:
        provider = SmokeMockProvider(smoke_raw())
        with tempfile.TemporaryDirectory() as output:
            result = run_provider_smoke(output, model=STAGE4_MODEL_CANDIDATE, execute=False, provider=provider)
            self.assertEqual(provider.call_count, 0)
            self.assertEqual(result["summary"]["PROVIDER_CALLS"], 0)
            self.assertEqual(result["summary"]["SMOKE_STATUS"], "NOT_EXECUTED")
            self.assertEqual({path.name for path in Path(output).iterdir()}, {"smoke_request.json", "smoke_response.json", "smoke_summary.json"})
            serialized = canonical_json(result["request"]["payload_without_secret"])
            for forbidden in ("FWI", "case_id", "window_id", "observation_payload", "hidden", "gold", "tool"):
                self.assertNotIn(forbidden, serialized)

    def test_smoke_positive_mock_passes_with_exactly_one_call(self) -> None:
        provider = SmokeMockProvider(smoke_raw())
        with tempfile.TemporaryDirectory() as output:
            result = run_provider_smoke(output, model=STAGE4_MODEL_CANDIDATE, execute=True, provider=provider)
            self.assertEqual(provider.call_count, 1)
            self.assertEqual(result["summary"]["PROVIDER_CALLS"], 1)
            self.assertEqual(result["summary"]["SMOKE_STATUS"], "PASS")
            self.assertEqual(provider.requests[0]["thinking"], {"type": "disabled"})

    def test_smoke_secret_is_never_serialized(self) -> None:
        secret = "test-secret-never-persist"
        provider = SmokeMockProvider(smoke_raw())
        with tempfile.TemporaryDirectory() as output:
            with patch.dict(os.environ, {"AQUAREASON_LLM_API_KEY": secret}):
                result = run_provider_smoke(output, model=STAGE4_MODEL_CANDIDATE, execute=True, provider=provider)
            persisted = "\n".join(path.read_text(encoding="utf-8") for path in Path(output).iterdir())
            self.assertNotIn(secret, persisted)
            self.assertFalse(result["summary"]["SECRET_RECORDED"])

    def test_smoke_malformed_content_json_fails_without_retry(self) -> None:
        provider = SmokeMockProvider(smoke_raw(content="not json"))
        with tempfile.TemporaryDirectory() as output:
            result = run_provider_smoke(output, model=STAGE4_MODEL_CANDIDATE, execute=True, provider=provider)
            self.assertEqual(provider.call_count, 1)
            self.assertEqual(result["summary"]["SMOKE_STATUS"], "FAIL_CONTENT_JSON_PARSE")
            self.assertEqual(result["summary"]["RETRY"], 0)

    def test_smoke_missing_model_metadata_is_blocked(self) -> None:
        provider = SmokeMockProvider(smoke_raw(model=None))
        with tempfile.TemporaryDirectory() as output:
            result = run_provider_smoke(output, model=STAGE4_MODEL_CANDIDATE, execute=True, provider=provider)
            self.assertEqual(result["summary"]["SMOKE_STATUS"], "BLOCKED_PROVIDER_RESPONSE_CONTRACT_MISMATCH")

    def test_smoke_nonempty_reasoning_content_is_blocked(self) -> None:
        provider = SmokeMockProvider(smoke_raw(reasoning_content="hidden reasoning"))
        with tempfile.TemporaryDirectory() as output:
            result = run_provider_smoke(output, model=STAGE4_MODEL_CANDIDATE, execute=True, provider=provider)
            self.assertTrue(result["summary"]["REASONING_CONTENT_PRESENT"])
            self.assertEqual(result["summary"]["SMOKE_STATUS"], "BLOCKED_PROVIDER_RESPONSE_CONTRACT_MISMATCH")


if __name__ == "__main__":
    unittest.main()
