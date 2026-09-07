"""Clean E2 V2 entry tests. Every test blocks network and real provider methods."""
from copy import deepcopy
from dataclasses import replace
import json
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from aquareason import stage9e_e2_v2 as e
from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.stage9e_e2_siliconflow_provider import extract_response, public_identity
from aquareason.stage9e_e2_siliconflow_runner import no_network, E2MockProvider


class FakeApiClient:
    """Exercise API authorization/loop with an in-memory client, never transport."""
    def __init__(self, *, allow_network, request_limit):
        assert allow_network is True and request_limit == 128
        self.call_count = 0
        self.clients = [E2MockProvider(b) for b in e.BASELINES]

    public_identity = property(lambda self: public_identity())

    def complete(self, payload):
        client = self.clients[self.call_count // 64]
        self.call_count += 1
        return client.complete(payload)


class FinalEntryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with no_network():
            cls.manifest, cls.benchmark, cls.dataset = e.build_final_manifest()

    def setUp(self):
        guard = no_network()
        guard.__enter__()
        self.addCleanup(guard.__exit__, None, None, None)
        self.temp = TemporaryDirectory(prefix="e2-entry-test-")
        self.addCleanup(self.temp.cleanup)
        self.temp_root = Path(self.temp.name).resolve()
        self.manifest_path = self.temp_root / "manifest.json"
        self.save_manifest(self.manifest)

    def save_manifest(self, manifest):
        self.manifest_path.write_text(canonical_json(manifest))

    def run_entry(self, **kwargs):
        return e.execute_formal(manifest_path=self.manifest_path, dry_run_root=self.temp_root, **kwargs)

    def read_artifacts(self, result):
        path = Path(result["output_directory"])
        records = [json.loads(s) for s in (path / "responses.jsonl").read_text().splitlines()]
        events = [json.loads(s) for s in (path / "provider_rounds.jsonl").read_text().splitlines()]
        return path, records, events

    def sandbox_repo(self, name="repo"):
        root = self.temp_root / name
        root.mkdir()
        for name in (".git", "tests", "results_v3"):
            (root / name).symlink_to(e.ROOT / name, target_is_directory=True)
        (root / "aquareason").mkdir()
        for child in (e.ROOT / "aquareason").iterdir():
            (root / "aquareason" / child.name).symlink_to(
                child, target_is_directory=child.is_dir())
        (root / "inputs").mkdir()
        for child in (e.ROOT / "inputs").iterdir():
            if child.name in {e.NAMESPACE.name, e.V1_NAMESPACE.name}:
                if child.exists():
                    shutil.copytree(child, root / "inputs" / child.name)
            else:
                (root / "inputs" / child.name).symlink_to(child, target_is_directory=child.is_dir())
        path = root / e.FINAL_PATH
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(canonical_json(self.manifest))
        return root

    def test_01_complete_formal_entry_dry_run_roundtrip(self):
        result = self.run_entry()
        self.assertTrue(result["run_valid"], result)
        self.assertEqual((result["b3_records"], result["b4_records"], result["simulated_provider_rounds"]), (32, 32, 128))
        self.assertEqual((result["api_calls"], result["provider_calls"]), (0, 0))
        path, records, events = self.read_artifacts(result)
        self.assertEqual(set(p.name for p in path.iterdir()), set(e.ARTIFACTS))
        self.assertEqual(len(events), 256)
        e.verify_runtime_records(records, self.manifest)
        self.assertIsNone(result["cross_model_robustness"])

    def test_02_api_branch_uses_same_loop_with_fake_client_only(self):
        root = self.sandbox_repo()
        with patch.dict(os.environ, {"SILICONFLOW_API_KEY": "SYNTHETIC_TEST_KEY"}, clear=True), \
                patch.object(e, "SiliconFlowProvider", FakeApiClient):
            result = e.execute_formal(root=root, mode="api", allow_api=True,
                                      acknowledge_manifest_hash=self.manifest["manifest_hash"])
        self.assertTrue(result["run_valid"], result)
        self.assertEqual(result["provider_rounds_attempted"], 128)
        self.assertEqual(result["records_written"], 64)
        self.assertIsNone(result["cross_model_robustness"])

    def test_03_missing_authorization_denies_before_client(self):
        for args in ({}, {"allow_api": True}, {"acknowledge_manifest_hash": self.manifest["manifest_hash"]}):
            with self.subTest(args=args), patch.object(e, "SiliconFlowProvider") as client:
                with self.assertRaises(PermissionError):
                    e.execute_formal(mode="api", manifest_path=self.manifest_path, **args)
                client.assert_not_called()

    def test_04_wrong_manifest_ack_denies_before_output(self):
        root = self.sandbox_repo()
        with patch.object(e, "SiliconFlowProvider") as client, self.assertRaises(PermissionError):
            e.execute_formal(root=root, mode="api", allow_api=True, acknowledge_manifest_hash="wrong")
        client.assert_not_called()
        self.assertFalse((root / e.RUNTIME_PATH).exists())

    def test_05_api_mock_or_output_injection_denied(self):
        for extra in ({"mock_factory": E2MockProvider}, {"dry_run_root": self.temp_root}):
            with self.subTest(extra=extra), self.assertRaises(PermissionError):
                e.execute_formal(mode="api", allow_api=True, acknowledge_manifest_hash=self.manifest["manifest_hash"], **extra)

    def test_06_dry_run_rejects_api_flags_and_workspace_destination(self):
        for args in ({"allow_api": True}, {"acknowledge_manifest_hash": "x"}, {"mode": "unknown"}):
            with self.subTest(args=args), self.assertRaises(PermissionError):
                self.run_entry(**args)
        with self.assertRaisesRegex(RuntimeError, "CANNOT_WRITE_WORKSPACE"):
            e.execute_formal(manifest_path=self.manifest_path, dry_run_root=e.ROOT)

    def test_07_self_hash_tampering(self):
        altered = deepcopy(self.manifest)
        altered["case_count"] = 31
        self.save_manifest(altered)
        with self.assertRaisesRegex(RuntimeError, "SELF_HASH"):
            self.run_entry()

    def test_08_rehashed_manifest_drift_denied(self):
        mutations = {"provider_settings": {**public_identity(), "model": "other"},
                     "case_order": list(reversed(self.manifest["case_order"])),
                     "source_sha256": {}, "analysis_rules": {}, "verified_smoke": {},
                     "baselines": ["B0", "B3", "B4"], "repeat_count": 2,
                     "runtime_path": "inputs/aquareason_stage8_formal/runtime/bad"}
        for key, value in mutations.items():
            with self.subTest(key=key):
                altered = deepcopy(self.manifest)
                altered[key] = value
                altered["manifest_hash"] = sha256_canonical({k: v for k, v in altered.items() if k != "manifest_hash"})
                self.save_manifest(altered)
                with self.assertRaisesRegex(RuntimeError, "MANIFEST_BINDING"):
                    self.run_entry()

    def test_09_v1_is_history_only_and_not_parent(self):
        history = self.manifest["historical_e2_v1"]
        self.assertEqual(history["role"], "IMMUTABLE_HISTORY_ONLY_NOT_EXECUTION_PARENT")
        self.assertFalse(history["research_results_imported"])
        self.assertEqual(history["research_records_imported"], 0)
        self.assertFalse(self.manifest["historical_v1_is_parent"])
        self.assertFalse(self.manifest["smoke_authorized"])
        self.assertFalse(self.manifest["diagnostic_authorized"])
        self.assertFalse(self.manifest["compatibility_confirmation_authorized"])

    def test_10_all_v1_history_hashes_unchanged(self):
        for path, digest in e.HISTORICAL_V1_SHA256.items():
            self.assertEqual(e.file_sha256(e.ROOT / path), digest, path)
        self.assertEqual(self.manifest["historical_e2_v1"]["file_sha256"],
                         e.HISTORICAL_V1_SHA256)

    def test_11_collision_denies_before_client_and_preserves_marker(self):
        root = self.sandbox_repo()
        path = root / e.RUNTIME_PATH
        path.mkdir(parents=True)
        (path / "marker").write_text("preserve")
        with patch.dict(os.environ, {"SILICONFLOW_API_KEY": "SYNTHETIC_TEST_KEY"}, clear=True), \
                patch.object(e, "SiliconFlowProvider") as client, self.assertRaises(FileExistsError):
            e.execute_formal(root=root, mode="api", allow_api=True,
                             acknowledge_manifest_hash=self.manifest["manifest_hash"])
        client.assert_not_called()
        self.assertEqual((path / "marker").read_text(), "preserve")

    def test_12_symlink_output_escape_denied(self):
        parent = self.temp_root / e.RUNTIME_PATH.parent
        parent.parent.mkdir(parents=True)
        parent.symlink_to(self.temp_root, target_is_directory=True)
        with self.assertRaisesRegex(RuntimeError, "SYMLINK_ESCAPE"):
            self.run_entry()

    def test_13_transport_failure_first_baseline_stops_preserves(self):
        result = self.run_entry(mock_factory=lambda b: E2MockProvider(b, fail_after=1))
        self.assertEqual(result["status"], "INVALID_TRANSPORT_FAILURE")
        self.assertEqual(result["simulated_provider_rounds"], 2)
        _, records, events = self.read_artifacts(result)
        self.assertEqual(len(records), 1)
        self.assertEqual([x["event"] for x in events], ["REQUEST", "RESPONSE", "REQUEST", "FAILURE"])
        self.assertIsNone(result["cross_model_robustness"])

    def test_14_transport_in_b4_invalidates_whole_pair(self):
        result = self.run_entry(mock_factory=lambda b: E2MockProvider(b, fail_after=1 if b == "B4" else None))
        self.assertEqual(result["status"], "INVALID_TRANSPORT_FAILURE")
        self.assertFalse(result["run_valid"])
        self.assertEqual(result["simulated_provider_rounds"], 66)
        self.assertEqual(result["records_written"], 33)

    def test_15_selection_schema_failure_has_no_fabricated_round(self):
        result = self.run_entry(mock_factory=lambda b: E2MockProvider(b, invalid_round=1))
        self.assertEqual(result["status"], "INVALID_SELECTION_FAILURE")
        self.assertEqual(result["simulated_provider_rounds"], 1)
        _, records, events = self.read_artifacts(result)
        self.assertEqual(records[0]["round_raw_responses"][0]["content"], "{}")
        self.assertEqual(len(events), 2)

    def test_16_final_schema_failure_continues_without_repair(self):
        result = self.run_entry(mock_factory=lambda b: E2MockProvider(b, invalid_round=2))
        self.assertTrue(result["run_valid"], result)
        self.assertEqual(result["simulated_provider_rounds"], 128)
        _, records, _ = self.read_artifacts(result)
        self.assertEqual(sum(not r["core_schema_valid"] for r in records), 2)
        for r in (records[0], records[32]):
            self.assertEqual(r["raw_provider_content"], "{}")
            self.assertEqual(r["top_level_action"], "ABSTAIN")
            self.assertIsNone(r["b4_controller_output"])

    def test_17_payload_identity_failure_stops_before_call(self):
        real = e.map_stage8_request
        def drift(source):
            payload = real(source)
            payload["messages"][0]["content"] += " unauthorized change"
            return payload
        with patch.object(e, "map_stage8_request", drift):
            result = self.run_entry()
        self.assertFalse(result["run_valid"])
        self.assertEqual(result["simulated_provider_rounds"], 0)
        self.assertIsNone(result["cross_model_robustness"])

    def test_18_hidden_gold_negative_control_before_dispatch(self):
        real = e.map_stage8_request
        def leak(source):
            payload = real(source)
            payload["messages"][-1]["content"] += ' {"hidden_gold":"E2_HIDDEN_MUTATION_CANARY"}'
            return payload
        with patch.object(e, "map_stage8_request", leak):
            result = self.run_entry()
        self.assertFalse(result["run_valid"])
        self.assertEqual(result["simulated_provider_rounds"], 0)
        _, _, events = self.read_artifacts(result)
        self.assertEqual(events, [])

    def test_19_wrong_response_model_preserved_but_invalid(self):
        class WrongModel(E2MockProvider):
            def complete(self, payload):
                response = super().complete(payload)
                raw = deepcopy(response.raw_provider_response)
                raw["model"] = "other-model"
                return extract_response(canonical_json(raw).encode(), response.requested_at, response.received_at)
        result = self.run_entry(mock_factory=WrongModel)
        self.assertFalse(result["run_valid"])
        self.assertEqual(result["simulated_provider_rounds"], 1)
        _, _, events = self.read_artifacts(result)
        self.assertEqual(events[1]["response"]["raw_provider_response"]["model"], "other-model")

    def test_20_raw_response_hash_mismatch_fails_closed(self):
        class WrongHash(E2MockProvider):
            def complete(self, payload):
                return replace(super().complete(payload), raw_response_body_sha256="wrong")
        result = self.run_entry(mock_factory=WrongHash)
        self.assertFalse(result["run_valid"])
        self.assertEqual(result["simulated_provider_rounds"], 1)

    def test_21_no_second_attempt_resume_or_overwrite(self):
        first = self.run_entry(mock_factory=lambda b: E2MockProvider(b, fail_after=0))
        self.assertFalse(first["run_valid"])
        before = {p.name: p.read_bytes() for p in Path(first["output_directory"]).iterdir()}
        with self.assertRaises(FileExistsError):
            self.run_entry()
        self.assertEqual(before, {p.name: p.read_bytes() for p in Path(first["output_directory"]).iterdir()})

    def test_22_analysis_rules_are_predeclared_paired_descriptive(self):
        rules = self.manifest["analysis_rules"]
        self.assertEqual(rules["n_pairs"], 32)
        self.assertEqual(rules["bootstrap"]["resamples"], 10000)
        self.assertEqual(rules["bootstrap"]["seed"], 20260901)
        self.assertEqual(rules["pond_analysis"]["pond_count"], 4)
        for key in ("compute_p_values", "compute_holm", "new_significance_adjudication", "change_h1_h2_h3"):
            self.assertFalse(rules[key])
        self.assertEqual(self.manifest["analysis_rules_hash"], sha256_canonical(rules))
        self.assertEqual(self.manifest["conclusion_mapping_hash"], sha256_canonical(e.CONCLUSION_RULES))

    def test_23_conclusion_mapping_supported_partial_not_supported(self):
        common = dict(valid_complete_run=True, da3=.5, da4=.5, uar3=.2, uar4=.2,
                      gar3=.5, gar4=.5, tool_preservation="PASS")
        cases = [({}, "NOT_SUPPORTED"), ({"da4": .6}, "SUPPORTED"), ({"uar4": .1}, "SUPPORTED"),
                 ({"da4": .6, "uar4": .3}, "PARTIALLY_SUPPORTED"),
                 ({"uar4": .1, "da4": .4}, "PARTIALLY_SUPPORTED"),
                 ({"da4": .6, "gar4": .4}, "PARTIALLY_SUPPORTED"),
                 ({"uar4": .1, "tool_preservation": "FAIL"}, "PARTIALLY_SUPPORTED"),
                 ({"da4": .4, "uar4": .3}, "NOT_SUPPORTED"),
                 ({"valid_complete_run": False}, None), ({"gar4": None}, None),
                 ({"tool_preservation": None}, None)]
        for changes, expected in cases:
            with self.subTest(changes=changes):
                self.assertEqual(e.classify_conclusion(**{**common, **changes}), expected)

    def test_24_prepared_command_is_unique_and_contains_no_secret(self):
        command = e.formal_command(e.ROOT, self.manifest["manifest_hash"])
        self.assertIn("-m aquareason.stage9e_e2_v2", command)
        self.assertIn("run --mode api --allow-api --ack-manifest-hash " + self.manifest["manifest_hash"], command)
        for forbidden in ("smoke", "repeat", "replacement", "API_KEY", "sk-", "--output"):
            self.assertNotIn(forbidden, command)
        self.assertFalse(self.manifest["e2_formal_api_ready"])

    def test_25_artifact_tampering_and_secret_non_serialization(self):
        original_read = Path.read_text
        def safe_read(path, *args, **kwargs):
            if path.name == ".env":
                raise AssertionError("ENV_FILE_MUST_NOT_BE_READ")
            return original_read(path, *args, **kwargs)
        with patch.dict(os.environ, {"SILICONFLOW_API_KEY": "E2_SYNTHETIC_SECRET_CANARY"}), patch.object(Path, "read_text", safe_read):
            result = self.run_entry()
        self.assertTrue(result["run_valid"], result)
        path, records, events = self.read_artifacts(result)
        for artifact in path.iterdir():
            self.assertNotIn("E2_SYNTHETIC_SECRET_CANARY", artifact.read_text())
        hashes = json.loads((path / "run_manifest.json").read_text())["artifact_sha256"]
        self.assertEqual(hashes, {name: e.file_sha256(path / name) for name in e.ARTIFACTS if name != "run_manifest.json"})
        mutations = {"provider_identity": {}, "public_case_hash": "bad", "tool_execution_trace": {},
                     "provider_round_count": 1, "verified_execution_protocol_hash": "bad", "top_level_action_owner": "LLM"}
        for key, value in mutations.items():
            with self.subTest(key=key):
                altered = deepcopy(records)
                altered[32][key] = value
                with self.assertRaises(RuntimeError):
                    e.verify_runtime_records(altered, self.manifest)
        altered = deepcopy(events)
        altered[1]["response"]["content"] = "tampered"
        with self.assertRaisesRegex(RuntimeError, "ROUND_JOURNAL"):
            e.verify_round_journal(altered, records)

    def test_26_valid_json_no_tool_selection_stops_after_one_round(self):
        class NoTool(E2MockProvider):
            def complete(self, payload):
                response = super().complete(payload)
                raw = deepcopy(response.raw_provider_response)
                raw["choices"][0]["message"]["content"] = canonical_json({"decision": "NO_TOOL", "tool_name": None, "arguments": {}})
                return extract_response(canonical_json(raw).encode(), response.requested_at, response.received_at)
        result = self.run_entry(mock_factory=NoTool)
        self.assertEqual(result["status"], "INVALID_SELECTION_FAILURE")
        self.assertEqual(result["simulated_provider_rounds"], 1)

    def test_27_interrupted_attempt_stays_invalid(self):
        class Interrupted(E2MockProvider):
            def complete(self, payload):
                self.call_count += 1
                raise KeyboardInterrupt
        result = self.run_entry(mock_factory=Interrupted)
        self.assertEqual(result["status"], "INVALID_INTERRUPTED")
        self.assertFalse(result["run_valid"])
        self.assertIsNone(result["cross_model_robustness"])
        self.assertEqual(result["simulated_provider_rounds"], 1)

    def test_28_unknown_provider_error_is_sanitized_no_retry(self):
        class UnsafeFailure(E2MockProvider):
            def complete(self, payload):
                self.call_count += 1
                raise e.ProviderFailure("unsafe E2_SYNTHETIC_SECRET_CANARY")
        result = self.run_entry(mock_factory=UnsafeFailure)
        self.assertEqual(result["status"], "INVALID_TRANSPORT_FAILURE")
        self.assertEqual(result["simulated_provider_rounds"], 1)
        for artifact in Path(result["output_directory"]).iterdir():
            self.assertNotIn("E2_SYNTHETIC_SECRET_CANARY", artifact.read_text())

    def test_29_mid_run_integrity_change_invalidates_complete_records(self):
        original = e.verify_final_manifest
        calls = []
        def verify(*args, **kwargs):
            calls.append(1)
            if len(calls) == 2:
                raise RuntimeError("E2_FINAL_MANIFEST_BINDING")
            return original(*args, **kwargs)
        with patch.object(e, "verify_final_manifest", verify):
            result = self.run_entry()
        self.assertFalse(result["run_valid"])
        self.assertEqual(result["records_written"], 64)
        self.assertEqual(result["simulated_provider_rounds"], 128)
        self.assertIsNone(result["cross_model_robustness"])

    def test_30_historical_v1_tampering_fails(self):
        root = self.sandbox_repo()
        relative = next(path for path in e.HISTORICAL_V1_SHA256 if path.endswith("e2_execution_manifest.json"))
        path = root / relative
        path.write_bytes(path.read_bytes() + b"\n")
        with self.assertRaisesRegex(RuntimeError, "HISTORICAL_V1_CHANGED"):
            e.verify_final_manifest(root / e.FINAL_PATH, root)

    def test_31_v2_manifest_tampering_fails(self):
        altered = deepcopy(self.manifest)
        altered["case_count"] = 31
        self.manifest_path.write_text(canonical_json(altered))
        with self.assertRaisesRegex(RuntimeError, "MANIFEST_SELF_HASH"):
            e.verify_final_manifest(self.manifest_path)

    def test_32_current_provider_source_mutation_fails(self):
        root = self.sandbox_repo()
        path = root / "aquareason/stage9e_e2_siliconflow_provider.py"
        path.unlink()
        shutil.copyfile(e.ROOT / "aquareason/stage9e_e2_siliconflow_provider.py", path)
        with path.open("a") as handle:
            handle.write("\n# mutation\n")
        with self.assertRaisesRegex(RuntimeError, "MANIFEST_BINDING"):
            e.verify_final_manifest(root / e.FINAL_PATH, root)

    def test_33_compatibility_normalization_mutation_fails(self):
        altered_rule = {**e.system_message_normalization_rule(), "separator": "changed"}
        with patch.object(e, "system_message_normalization_rule", return_value=altered_rule), \
                self.assertRaisesRegex(RuntimeError, "COMPATIBILITY_RULE"):
            e.verify_final_manifest(self.manifest_path)

    def test_34_benchmark_case_order_mutation_fails(self):
        benchmark = replace(self.benchmark, case_order=tuple(reversed(self.benchmark.case_order)))
        with patch.object(e, "load_context", return_value=(benchmark, self.dataset)), \
                self.assertRaises(RuntimeError):
            e.verify_final_manifest(self.manifest_path)

    def test_35_compatibility_audit_binds_hidden_isolation_and_fairness(self):
        audit = self.manifest["prompt_and_isolation_audit"]
        self.assertEqual(audit["hidden_gold_leakage_test"], "PASS")
        self.assertEqual(audit["b3_b4_fairness"], "PASS")
        self.assertEqual(audit["provider_visible_normalization"],
                         "PASS_DETERMINISTIC_FROM_FROZEN_SOURCE")
        self.assertEqual(audit["normalized_payload_count"], 128)
        self.assertTrue(all(all(row["checks"].values()) for row in audit["case_checks"]))

    def test_36_flat_manifest_binds_protocol_without_v1_parent(self):
        for forbidden in ("predecessor_manifest", "authoritative_parent_manifest",
                          "historical_provenance_chain", "recovery"):
            self.assertNotIn(forbidden, self.manifest)
        self.assertEqual(self.manifest["restart_design"],
                         "CLEAN_V2_NAMESPACE_FLAT_MANIFEST_NO_V1_PARENT")
        self.assertEqual(self.manifest["output_namespace"], e.NAMESPACE.as_posix())
        self.assertEqual(self.manifest["attempt_id"], "paired-run1-attempt1")
        self.assertEqual(self.manifest["case_count"], 32)
        self.assertEqual(self.manifest["provider_rounds_planned"], 128)
        self.assertEqual(self.manifest["provider_settings"], public_identity())
        self.assertEqual(self.manifest["compatibility_normalization"]["separator"], "\n\n")
        for path, digest in self.manifest["source_sha256"].items():
            self.assertEqual(e.file_sha256(e.ROOT / path), digest, path)


if __name__ == "__main__":
    unittest.main()
