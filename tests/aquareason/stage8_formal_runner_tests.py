from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from aquareason.data import FWIDataset
from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.stage4_provider import ProviderResponse
from aquareason.stage6_protocol import parse_b4_response
from aquareason.stage8_formal_protocol import (
    BASELINES,
    BASELINE_ACCESS_MATRIX,
    FORMAL_CASE_SET_HASH,
    FROZEN_BENCHMARK_SHA256,
    PLANNED_ROUNDS_PER_REPEAT,
    PROVIDER_SETTINGS,
    assert_provider_payload_public_only,
    b3_b4_shared_evidence,
    build_provider_request,
    execute_public_tool,
    extract_user_content,
    file_sha256,
    final_response_schema,
    freeze_prompt_and_schema_identities,
    hidden_mutation_provider_request_invariance,
    load_frozen_formal_benchmark,
    public_protocol_adapters,
    public_tool_selection,
)
from aquareason.stage8_formal_runner import (
    DryRunFixtureProvider,
    RUN_ARTIFACT_FILENAMES,
    _raw_preserved,
    build_execution_protocol_manifest,
    run_formal_baseline,
    run_formal_case,
    run_no_api_preflight,
)


class InvalidB4FinalFixture(DryRunFixtureProvider):
    def complete(self, payload: dict) -> ProviderResponse:
        response = super().complete(payload)
        if self.call_count % 2 == 0:
            raw = {
                "choices": [{"finish_reason": "dry_run", "message": {"content": "{}"}}],
                "dry_run_only": True,
                "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
            }
            return ProviderResponse(raw, "{}", sha256_canonical(raw), response.requested_at, response.received_at)
        return response


class Stage8FormalRunnerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.root = Path(__file__).resolve().parents[2]
        cls.artifact_dir = cls.root / "inputs/aquareason_stage8_formal/frozen-v1"
        cls.dataset_root = cls.root / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"
        cls.benchmark = load_frozen_formal_benchmark(cls.artifact_dir)
        cls.dataset = FWIDataset.load(cls.dataset_root)
        cls.identities = freeze_prompt_and_schema_identities(cls.benchmark, cls.dataset)
        cls.first = cls.benchmark.public_cases[0]

    def test_01_benchmark_four_hashes_exact(self) -> None:
        self.assertEqual(self.benchmark.artifact_sha256, FROZEN_BENCHMARK_SHA256)
        self.assertEqual(
            {name: file_sha256(self.artifact_dir / name) for name in FROZEN_BENCHMARK_SHA256},
            FROZEN_BENCHMARK_SHA256,
        )

    def test_02_formal_case_set_hash_and_exact_order(self) -> None:
        self.assertEqual(self.benchmark.manifest["formal_case_set_hash"], FORMAL_CASE_SET_HASH)
        self.assertEqual(len(self.benchmark.case_order), 32)
        self.assertEqual(
            self.benchmark.case_order,
            tuple(item["formal_case_id"] for item in self.benchmark.manifest["cases"]),
        )

    def test_03_baseline_access_matrix_and_round_budget(self) -> None:
        self.assertEqual(set(BASELINE_ACCESS_MATRIX), set(BASELINES))
        self.assertEqual(PLANNED_ROUNDS_PER_REPEAT, {"B0": 32, "B1": 32, "B2": 64, "B3": 64, "B4": 64})
        self.assertEqual(sum(PLANNED_ROUNDS_PER_REPEAT.values()), 256)

    def test_04_all_256_provider_payloads_are_public_only(self) -> None:
        self.assertEqual(self.identities["provider_bound_payload_count"], 256)
        for payloads in self.identities["payloads"].values():
            for payload in payloads:
                assert_provider_payload_public_only(payload)

    def test_05_b0_has_no_tool_or_retrieval(self) -> None:
        serialized = canonical_json(build_provider_request(self.first, "B0", "final"))
        self.assertNotIn("temporal_tools", serialized)
        self.assertNotIn("retrieved_claims", serialized)
        self.assertNotIn("retrieval_available", serialized)

    def test_06_b1_has_retrieval_and_no_tool(self) -> None:
        serialized = canonical_json(build_provider_request(self.first, "B1", "final"))
        self.assertIn("retrieved_claims", serialized)
        self.assertNotIn("temporal_tools", serialized)

    def test_07_b2_has_tool_and_no_retrieved_claims(self) -> None:
        selection = build_provider_request(self.first, "B2", "selection")
        trace = execute_public_tool(self.first, self.dataset, public_tool_selection(self.first))
        self.assertTrue(trace.valid_tool_call)
        final = build_provider_request(self.first, "B2", "final", tool_result=trace.tool_result)
        self.assertIn("temporal_tools", canonical_json(selection))
        self.assertNotIn("validated_deterministic_tool_result", canonical_json(selection))
        self.assertNotIn("retrieved_claims", canonical_json(final))

    def test_08_b3_and_b4_have_tools_retrieval_and_shared_runtime(self) -> None:
        fairness = b3_b4_shared_evidence(self.first, self.dataset)
        self.assertTrue(all(fairness.values()))
        trace = execute_public_tool(self.first, self.dataset, public_tool_selection(self.first))
        for baseline in ("B3", "B4"):
            final = canonical_json(build_provider_request(self.first, baseline, "final", tool_result=trace.tool_result))
            self.assertIn("initial_knowledge_evidence", final)
            self.assertIn("retrieval_available", final)

    def test_09_tool_result_is_absent_before_selection_round(self) -> None:
        for record in self.benchmark.public_cases:
            for baseline in ("B2", "B3", "B4"):
                request = build_provider_request(record, baseline, "selection")
                self.assertNotIn("validated_deterministic_tool_result", canonical_json(request))

    def test_10_stage7_v2_does_not_request_temporal_retranscription(self) -> None:
        for baseline in ("B3", "B4"):
            schema = final_response_schema(self.first, baseline)
            self.assertNotIn("temporal_result", schema["required"])

    def test_11_b3_b4_shared_evidence_identity_all_cases(self) -> None:
        for record in self.benchmark.public_cases:
            fairness = b3_b4_shared_evidence(record, self.dataset)
            self.assertTrue(fairness["shared_evidence_identity"])
            self.assertTrue(fairness["tool_surface_identity"])
            self.assertTrue(fairness["retrieval_identity"])
            self.assertTrue(fairness["runtime_availability_identity"])

    def test_12_b3_direct_action_and_b4_controller_ownership(self) -> None:
        b3 = run_formal_case(
            self.first,
            self.dataset,
            baseline="B3",
            repeat_index=1,
            attempt_id="ownership-b3",
            prompt_hashes=self.identities["prompt_hashes"],
            provider=DryRunFixtureProvider("B3"),
        )
        b4 = run_formal_case(
            self.first,
            self.dataset,
            baseline="B4",
            repeat_index=1,
            attempt_id="ownership-b4",
            prompt_hashes=self.identities["prompt_hashes"],
            provider=DryRunFixtureProvider("B4"),
        )
        self.assertEqual(b3["top_level_action_owner"], "LLM")
        self.assertEqual(b3["top_level_action"], b3["parsed_original_response"]["action"])
        self.assertEqual(b4["top_level_action_owner"], "FROZEN_CONTROLLER")
        self.assertEqual(b4["top_level_action"], b4["b4_controller_output"]["action"])
        self.assertNotIn("action", b4["parsed_original_response"])

    def test_13_hidden_recursive_leakage_and_mutation_invariance(self) -> None:
        self.assertTrue(hidden_mutation_provider_request_invariance(self.benchmark, self.dataset))
        mutated = deepcopy(self.benchmark.hidden_by_case_id)
        for value in mutated.values():
            value["expected_action"] = "MUTATED_HIDDEN_SENTINEL"
        self.assertNotEqual(mutated, self.benchmark.hidden_by_case_id)
        self.assertEqual(self.identities["provider_bound_payload_count"], 256)

    def test_14_v2_availability_and_frozen_retrieval_equality(self) -> None:
        for record in self.benchmark.public_cases:
            adapters = public_protocol_adapters(record)
            self.assertEqual(canonical_json(adapters.retrieval.to_dict()), canonical_json(record["initial_retrieval"]))
            self.assertEqual(adapters.stage6.runtime.retrieval_available, record["runtime"]["retrieval_available"])

    def test_15_prompt_and_response_schema_hashes_are_frozen(self) -> None:
        prompts = self.identities["prompt_hashes"]
        self.assertEqual(len(prompts), 8)
        self.assertEqual(prompts["B2_SELECTION_PROMPT_HASH"], prompts["B3_SELECTION_PROMPT_HASH"])
        self.assertEqual(prompts["B3_SELECTION_PROMPT_HASH"], prompts["B4_SELECTION_PROMPT_HASH"])
        self.assertEqual(set(self.identities["response_schema_hashes"]), set(BASELINES))
        self.assertTrue(all(len(value) == 64 for value in (*prompts.values(), *self.identities["response_schema_hashes"].values())))

    def test_16_valid_and_invalid_response_parsing(self) -> None:
        for baseline in BASELINES:
            record = run_formal_case(
                self.first,
                self.dataset,
                baseline=baseline,
                repeat_index=1,
                attempt_id=f"parse-{baseline}",
                prompt_hashes=self.identities["prompt_hashes"],
                provider=DryRunFixtureProvider(baseline),
            )
            self.assertTrue(record["core_schema_valid"])
        with self.assertRaises(ValueError):
            parse_b4_response(public_protocol_adapters(self.first).stage6, "{}")

    def test_17_b4_core_schema_failure_is_fail_closed(self) -> None:
        record = run_formal_case(
            self.first,
            self.dataset,
            baseline="B4",
            repeat_index=1,
            attempt_id="invalid-b4",
            prompt_hashes=self.identities["prompt_hashes"],
            provider=InvalidB4FinalFixture("B4"),
        )
        self.assertFalse(record["core_schema_valid"])
        self.assertEqual(record["top_level_action"], "ABSTAIN")
        self.assertIsNone(record["b4_controller_output"])

    def test_18_response_record_provenance_and_raw_preservation(self) -> None:
        record = run_formal_case(
            self.first,
            self.dataset,
            baseline="B3",
            repeat_index=2,
            attempt_id="provenance",
            prompt_hashes=self.identities["prompt_hashes"],
            provider=DryRunFixtureProvider("B3"),
        )
        required = {
            "formal_case_id", "baseline", "repeat_index", "attempt_id", "formal_case_set_hash",
            "public_case_hash", "prompt_template_hash", "provider_request_payload_hash",
            "provider_round_count", "raw_provider_response", "raw_provider_response_hash",
            "parsed_original_response", "core_schema_valid", "tool_selection_response",
            "tool_execution_trace", "frozen_retrieval_package_hash", "retrieval_available",
            "transport_status", "finish_reason", "usage_metadata",
        }
        self.assertTrue(required.issubset(record))
        self.assertTrue(_raw_preserved(record))
        self.assertNotEqual(record["raw_provider_response"], record["parsed_original_response"])

    def test_19_transport_failure_is_atomic_and_has_no_retry(self) -> None:
        with TemporaryDirectory(prefix="s8-transport-test-") as temporary:
            result = run_formal_baseline(
                self.benchmark,
                self.dataset,
                Path(temporary) / "attempt",
                baseline="B2",
                repeat_index=1,
                attempt_id="transport",
                mode="dry-run",
                prompt_hashes=self.identities["prompt_hashes"],
                provider=DryRunFixtureProvider("B2", fail_after=3),
            )
            manifest = result["run_manifest"]
            self.assertEqual(manifest["status"], "INVALID_PROVIDER_TRANSPORT_FAILURE")
            self.assertEqual(manifest["records_written"], 2)
            self.assertEqual(manifest["provider_rounds_attempted"], 4)
            self.assertEqual(manifest["in_place_retry"], 0)
            self.assertTrue(all((Path(temporary) / "attempt" / name).is_file() for name in RUN_ARTIFACT_FILENAMES))

    def test_20_no_api_preflight_traversal_cleanup_and_determinism(self) -> None:
        with TemporaryDirectory(prefix="s8-preflight-test-") as temporary:
            result = run_no_api_preflight(
                self.root,
                artifact_dir=self.artifact_dir,
                dataset_root=self.dataset_root,
                manifest_path=Path(temporary) / "formal_execution_protocol_manifest.json",
            )
            summary = result["preflight"]
            self.assertEqual(summary["dry_run_baseline_case_traversals"], 160)
            self.assertEqual(summary["dry_run_simulated_provider_rounds"], 256)
            self.assertFalse(summary["dry_run_research_metrics_emitted"])
            self.assertTrue(summary["dry_run_artifact_cleanup"])
            self.assertTrue(summary["repeated_no_api_build_determinism"])
            self.assertTrue(summary["frozen_evaluator_compatibility"])
            self.assertEqual(summary["api_calls"], 0)

    def test_21_execution_manifest_hash_is_deterministic(self) -> None:
        preflight = {
            "status": "PASS_NO_API_PREFLIGHT",
            "provider_bound_payloads_checked": 256,
            "api_calls": 0,
        }
        first = build_execution_protocol_manifest(self.root, self.benchmark, self.identities, preflight)
        second = build_execution_protocol_manifest(self.root, self.benchmark, self.identities, preflight)
        self.assertEqual(canonical_json(first), canonical_json(second))
        expected_hash = first.pop("formal_execution_protocol_hash")
        self.assertEqual(expected_hash, sha256_canonical(first))

    def test_22_api_mode_is_fail_closed_without_authorization(self) -> None:
        with TemporaryDirectory(prefix="s8-api-block-test-") as temporary:
            with self.assertRaises(PermissionError):
                run_formal_baseline(
                    self.benchmark,
                    self.dataset,
                    Path(temporary) / "attempt",
                    baseline="B0",
                    repeat_index=1,
                    attempt_id="blocked-api",
                    mode="api",
                    prompt_hashes=self.identities["prompt_hashes"],
                )

    def test_23_loader_fails_closed_on_artifact_hash_mismatch(self) -> None:
        with TemporaryDirectory(prefix="s8-loader-test-") as temporary:
            destination = Path(temporary)
            for name in FROZEN_BENCHMARK_SHA256:
                shutil.copy2(self.artifact_dir / name, destination / name)
            with (destination / "formal_public_cases.jsonl").open("ab") as handle:
                handle.write(b" ")
            with self.assertRaises(RuntimeError):
                load_frozen_formal_benchmark(destination)

    def test_24_provider_settings_and_no_repair_are_exact(self) -> None:
        self.assertEqual(PROVIDER_SETTINGS["provider"], "DEEPSEEK_OFFICIAL")
        self.assertEqual(PROVIDER_SETTINGS["base_url"], "https://api.deepseek.com")
        self.assertEqual(PROVIDER_SETTINGS["model"], "deepseek-v4-flash")
        self.assertEqual(PROVIDER_SETTINGS["thinking"], {"type": "disabled"})
        self.assertEqual(
            (PROVIDER_SETTINGS["temperature"], PROVIDER_SETTINGS["max_tokens"], PROVIDER_SETTINGS["stream"]),
            (0, 512, False),
        )
        self.assertEqual(
            (PROVIDER_SETTINGS["auto_repair"], PROVIDER_SETTINGS["regeneration"], PROVIDER_SETTINGS["in_place_retry"]),
            (0, 0, 0),
        )


if __name__ == "__main__":
    unittest.main()
