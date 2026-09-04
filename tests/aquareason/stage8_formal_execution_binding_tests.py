from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from aquareason.evidence import canonical_json, sha256_canonical
import aquareason.stage8_formal_runner as formal_runner
from aquareason.stage8_formal_runner import (
    FORMAL_EXECUTION_PROTOCOL_MANIFEST_VERSION,
    FORMAL_RUNNER_VERSION,
    authorize_formal_api_execution,
    run_guarded_formal_baseline,
    verify_execution_protocol_manifest,
)


class Stage8FormalExecutionBindingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.root = Path(__file__).resolve().parents[2]
        cls.artifact_dir = cls.root / "inputs/aquareason_stage8_formal/frozen-v1"
        cls.dataset_root = cls.root / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"
        cls.v1_path = cls.root / "inputs/aquareason_stage8_formal/execution-preflight-v1/formal_execution_protocol_manifest.json"
        cls.v2_path = cls.root / "inputs/aquareason_stage8_formal/execution-preflight-v2/formal_execution_protocol_manifest.json"
        cls.v2_manifest = json.loads(cls.v2_path.read_text(encoding="utf-8"))
        cls.expected_hash = cls.v2_manifest["formal_execution_protocol_hash"]

    def _verify(self, manifest_path: Path | None = None):
        return verify_execution_protocol_manifest(
            self.root,
            artifact_dir=self.artifact_dir,
            dataset_root=self.dataset_root,
            manifest_path=manifest_path or self.v2_path,
        )

    def _write_mutation(
        self,
        directory: Path,
        mutate,
        *,
        rehash: bool = True,
    ) -> Path:
        manifest = deepcopy(self.v2_manifest)
        mutate(manifest)
        if rehash:
            unsigned = deepcopy(manifest)
            unsigned.pop("formal_execution_protocol_hash", None)
            manifest["formal_execution_protocol_hash"] = sha256_canonical(unsigned)
        path = directory / "mutated_manifest.json"
        path.write_text(canonical_json(manifest) + "\n", encoding="utf-8")
        return path

    def _assert_api_gate_fails_before_provider(self, **authorization):
        with TemporaryDirectory(prefix="s8-api-gate-") as temporary:
            with patch.object(formal_runner, "OpenAICompatibleProvider") as provider_class:
                with self.assertRaises(PermissionError):
                    run_guarded_formal_baseline(
                        self.root,
                        Path(temporary) / "attempt",
                        artifact_dir=self.artifact_dir,
                        dataset_root=self.dataset_root,
                        manifest_path=self.v2_path,
                        baseline="B0",
                        repeat_index=1,
                        attempt_id="authorization-gate",
                        mode="api",
                        **authorization,
                    )
                provider_class.assert_not_called()

    def test_a_api_mode_without_allow_api_fails_before_provider(self) -> None:
        self._assert_api_gate_fails_before_provider(
            allow_api=False,
            acknowledge_execution_protocol_hash=self.expected_hash,
        )

    def test_b_api_mode_without_acknowledgement_fails_before_provider(self) -> None:
        self._assert_api_gate_fails_before_provider(
            allow_api=True,
            acknowledge_execution_protocol_hash=None,
        )

    def test_c_wrong_acknowledgement_fails_before_provider(self) -> None:
        self._assert_api_gate_fails_before_provider(
            allow_api=True,
            acknowledge_execution_protocol_hash="0" * 64,
        )

    def test_d_canonical_hash_mutation_fails_before_provider(self) -> None:
        with TemporaryDirectory(prefix="s8-manifest-hash-") as temporary:
            path = self._write_mutation(
                Path(temporary),
                lambda manifest: manifest["provider_settings"].update({"max_tokens": 513}),
                rehash=False,
            )
            with patch.object(formal_runner, "OpenAICompatibleProvider") as provider_class:
                with self.assertRaisesRegex(RuntimeError, "CANONICAL_HASH_MISMATCH"):
                    self._verify(path)
                provider_class.assert_not_called()

    def test_e_runner_source_sha_mismatch_fails_before_provider(self) -> None:
        with TemporaryDirectory(prefix="s8-runner-sha-") as temporary:
            path = self._write_mutation(
                Path(temporary),
                lambda manifest: manifest["source_sha256"].update(
                    {"aquareason/stage8_formal_runner.py": "0" * 64}
                ),
            )
            with self.assertRaisesRegex(RuntimeError, "SOURCE_SHA256_MISMATCH"):
                self._verify(path)

    def test_f_protocol_source_sha_mismatch_fails_before_provider(self) -> None:
        with TemporaryDirectory(prefix="s8-protocol-sha-") as temporary:
            path = self._write_mutation(
                Path(temporary),
                lambda manifest: manifest["source_sha256"].update(
                    {"aquareason/stage8_formal_protocol.py": "0" * 64}
                ),
            )
            with self.assertRaisesRegex(RuntimeError, "SOURCE_SHA256_MISMATCH"):
                self._verify(path)

    def test_g_prompt_hash_mismatch_fails_before_provider(self) -> None:
        with TemporaryDirectory(prefix="s8-prompt-hash-") as temporary:
            path = self._write_mutation(
                Path(temporary),
                lambda manifest: manifest["prompt_template_hashes"].update(
                    {"B0_FINAL_PROMPT_HASH": "0" * 64}
                ),
            )
            with self.assertRaisesRegex(RuntimeError, "PROMPT_TEMPLATE_HASHES_MISMATCH"):
                self._verify(path)

    def test_h_response_schema_hash_mismatch_fails_before_provider(self) -> None:
        with TemporaryDirectory(prefix="s8-schema-hash-") as temporary:
            path = self._write_mutation(
                Path(temporary),
                lambda manifest: manifest["response_schema_hashes"].update(
                    {"B0": "0" * 64}
                ),
            )
            with self.assertRaisesRegex(RuntimeError, "RESPONSE_SCHEMA_HASHES_MISMATCH"):
                self._verify(path)

    def test_i_provider_settings_mismatch_fails_before_provider(self) -> None:
        with TemporaryDirectory(prefix="s8-provider-settings-") as temporary:
            path = self._write_mutation(
                Path(temporary),
                lambda manifest: manifest["provider_settings"].update({"temperature": 1}),
            )
            with self.assertRaisesRegex(RuntimeError, "PROVIDER_SETTINGS_MISMATCH"):
                self._verify(path)

    def test_j_case_order_hash_mismatch_fails_before_provider(self) -> None:
        with TemporaryDirectory(prefix="s8-case-order-") as temporary:
            path = self._write_mutation(
                Path(temporary),
                lambda manifest: manifest.update({"formal_case_order_hash": "0" * 64}),
            )
            with self.assertRaisesRegex(RuntimeError, "FORMAL_CASE_ORDER_HASH_MISMATCH"):
                self._verify(path)

    def test_k_correct_manifest_and_runtime_ack_gate_pass_without_network(self) -> None:
        verified = self._verify()
        with patch.object(formal_runner, "OpenAICompatibleProvider") as provider_class:
            authorized = authorize_formal_api_execution(
                verified,
                allow_api=True,
                acknowledge_execution_protocol_hash=self.expected_hash,
            )
            self.assertEqual(
                authorized.verified.formal_execution_protocol_hash,
                self.expected_hash,
            )
            provider_class.assert_not_called()

    def test_l_api_authorization_requires_no_source_mutation(self) -> None:
        self.assertFalse(hasattr(formal_runner, "FORMAL_API_EXECUTION_AUTHORIZED"))
        self.assertFalse(self.v2_manifest["api_authorization_policy"]["source_mutation_required"])
        verified = self._verify()
        self.assertEqual(
            authorize_formal_api_execution(
                verified,
                allow_api=True,
                acknowledge_execution_protocol_hash=self.expected_hash,
            ).verified.formal_execution_protocol_hash,
            self.expected_hash,
        )

    def test_m_historical_v1_manifest_is_rejected_by_current_runner(self) -> None:
        with self.assertRaises(RuntimeError):
            self._verify(self.v1_path)

    def test_n_v2_manifest_verifies_all_current_identities(self) -> None:
        verified = self._verify()
        self.assertEqual(verified.formal_execution_protocol_hash, self.expected_hash)
        self.assertEqual(self.v2_manifest["manifest_version"], FORMAL_EXECUTION_PROTOCOL_MANIFEST_VERSION)
        self.assertEqual(self.v2_manifest["runner_version"], FORMAL_RUNNER_VERSION)

    def test_o_guarded_dry_run_records_verified_execution_identity(self) -> None:
        with TemporaryDirectory(prefix="s8-verified-dry-run-") as temporary:
            result = run_guarded_formal_baseline(
                self.root,
                Path(temporary) / "attempt",
                artifact_dir=self.artifact_dir,
                dataset_root=self.dataset_root,
                manifest_path=self.v2_path,
                baseline="B0",
                repeat_index=1,
                attempt_id="verified-dry-run",
                mode="dry-run",
            )
            run_manifest = result["run_manifest"]
            self.assertTrue(run_manifest["execution_protocol_integrity_verified"])
            self.assertEqual(run_manifest["verified_execution_protocol_hash"], self.expected_hash)
            self.assertTrue(all(record["execution_protocol_integrity_verified"] for record in result["records"]))
            self.assertTrue(all(record["verified_execution_protocol_hash"] == self.expected_hash for record in result["records"]))
            self.assertEqual(run_manifest["api_calls"], 0)


if __name__ == "__main__":
    unittest.main()
