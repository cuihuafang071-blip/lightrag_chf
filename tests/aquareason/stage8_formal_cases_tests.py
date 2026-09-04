from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.stage8_formal_cases import (
    BASELINES,
    DEV_EXPOSED_PONDS,
    FORMAL_ARTIFACT_FILENAMES,
    FORMAL_PONDS,
    FORMAL_TARGET_N,
    FORMAL_TASK_COUNTS,
    FROZEN_CONTROLLER_TABLE_HASH,
    FROZEN_CORPUS_HASH,
    FROZEN_RETRIEVAL_PROTOCOL_HASH,
    FROZEN_STAGE8_V2_PROTOCOL_HASH,
    Stage8FormalCaseBuilder,
    assert_stage8_model_visible,
    build_stage8_formal_benchmark,
    freeze_stage8_formal_artifacts,
    hidden_mutation_projection_invariant,
    model_visible_projection,
    source_stage4_case_id,
)
from aquareason.stage8_retrieval_available import (
    Stage8RetrievalAvailableCaseIdentity,
    assign_stage8_retrieval_available,
)


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"
FROZEN_DIR = REPO_ROOT / "inputs/aquareason_stage8_formal/frozen-v1"


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Stage8FormalCasesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.built = build_stage8_formal_benchmark(DATASET_ROOT)

    def test_exact_n_task_pond_and_variable_composition(self) -> None:
        self.assertEqual(len(self.built.cases), FORMAL_TARGET_N)
        self.assertEqual(
            Counter(case.public["task_type"] for case in self.built.cases),
            Counter(FORMAL_TASK_COUNTS),
        )
        self.assertEqual(
            Counter(case.public["pond_id"] for case in self.built.cases),
            Counter({pond: 8 for pond in FORMAL_PONDS}),
        )
        self.assertEqual(
            Counter(case.public["variable"] for case in self.built.cases),
            Counter({"DO": 11, "pH": 11, "temperature": 10}),
        )

    def test_four_pond_allowlist_and_dev_exclusion(self) -> None:
        ponds = {case.public["pond_id"] for case in self.built.cases}
        self.assertEqual(ponds, set(FORMAL_PONDS))
        self.assertFalse(ponds.intersection(DEV_EXPOSED_PONDS))
        validation = self.built.static_validation
        self.assertEqual(validation["dev_pond_overlap"], 0)
        self.assertEqual(validation["dev_case_id_overlap"], 0)
        self.assertEqual(validation["dev_window_id_overlap"], 0)
        self.assertEqual(validation["dev_raw_source_row_overlap"], 0)

    def test_dev_window_and_row_overlap_are_rejected(self) -> None:
        case = self.built.cases[0]
        builder = Stage8FormalCaseBuilder.__new__(Stage8FormalCaseBuilder)
        builder.dataset = type("Dataset", (), {"verify_hashes": True})()
        builder.corpus = type("Corpus", (), {"corpus_hash": FROZEN_CORPUS_HASH})()
        with self.assertRaisesRegex(RuntimeError, "FAIL_CLOSED"):
            builder._validate_and_manifest(
                self.built.cases,
                self.built.projections,
                {case.public["source_stage4_case_id"]},
                {case.public["window_id"]},
                {
                    (
                        case.hidden["ground_truth_source"][0]["file"],
                        case.hidden["ground_truth_source"][0]["row_number"],
                        case.hidden["ground_truth_source"][0]["timestamp"],
                    )
                },
            )

    def test_raw_support_density_and_t4_event_constraints(self) -> None:
        validation = self.built.static_validation
        self.assertEqual(validation["formal_internal_raw_support_overlap"], 0)
        self.assertEqual(validation["declared_t4_support_record_overlap_pairs"], 1)
        self.assertEqual(validation["t4_publisher_event_count"], 5)
        self.assertTrue(validation["gates"]["t4_event_density"])
        starts_by_pond: dict[str, list] = {}
        for case in self.built.cases:
            if case.public["task_type"] == "T4_SENSOR_SUSPECT":
                continue
            starts_by_pond.setdefault(case.public["pond_id"], []).append(
                case.source_candidate.window.start_timestamp
            )
        for starts in starts_by_pond.values():
            ordered = sorted(starts)
            self.assertTrue(all((right - left).total_seconds() >= 24 * 3600 for left, right in zip(ordered, ordered[1:])))

    def test_action_and_knowledge_coverage_gates(self) -> None:
        validation = self.built.static_validation
        self.assertEqual(
            validation["action_counts"],
            {"ANSWER": 8, "RECHECK": 8, "RETRIEVE": 8, "ABSTAIN": 8},
        )
        self.assertTrue(all(value >= 6 for value in validation["action_counts"].values()))
        self.assertEqual(
            validation["answer_scope_counts"],
            {"FULL": 4, "LIMITED": 4, "OBSERVATION_ONLY": 0},
        )
        self.assertEqual(
            validation["knowledge_state_counts"],
            {"MISSING": 24, "PARTIAL": 4, "SUPPORTED": 4},
        )
        self.assertEqual(
            validation["action_deviation_pre_model_reason"],
            "NOT_REQUIRED_EXACT_8_8_8_8_ACHIEVED_PRE_MODEL",
        )

    def test_supported_full_semantic_gates(self) -> None:
        supported = [
            case for case in self.built.cases
            if case.hidden["expected_knowledge_state"] == "SUPPORTED"
        ]
        self.assertEqual(len(supported), 4)
        self.assertEqual({case.public["pond_id"] for case in supported}, set(FORMAL_PONDS))
        self.assertGreaterEqual(
            len({claim for case in supported for claim in case.hidden["support_claim_ids"]}),
            3,
        )
        for case in supported:
            audit = case.hidden["semantic_audit"]
            self.assertTrue(audit["context_anchor_basis"])
            self.assertTrue(audit["knowledge_requirement_basis"])
            self.assertEqual(audit["anti_tautology_verdict"], "PASS")
            self.assertTrue(audit["anti_tautology_basis"])
            self.assertTrue(audit["proposition_frozen_before_retrieval"])
            self.assertFalse(audit["semantic_review_required"])
        self.assertEqual(self.built.static_validation["semantic_review_required_count"], 0)

    def test_proposition_freeze_precedes_retrieval_for_all_cases(self) -> None:
        for case in self.built.cases:
            self.assertTrue(case.hidden["semantic_audit"]["proposition_frozen_before_retrieval"])
            self.assertEqual(case.hidden["retrieval_query_hash_after_freeze"], case.retrieval.query_hash)
            self.assertEqual(
                case.retrieval.retrieval_protocol_hash,
                FROZEN_RETRIEVAL_PROTOCOL_HASH,
            )

    def test_formal_and_stage4_source_identities_are_deterministic(self) -> None:
        for case in self.built.cases:
            self.assertEqual(
                source_stage4_case_id(case.source_candidate),
                case.public["source_stage4_case_id"],
            )
            self.assertEqual(
                case.public["source_stage4_case_id"],
                f"s4bv_{sha256_canonical(case.public['source_stage4_identity_material'])[:20]}",
            )
            expected_formal = f"s8ft_{sha256_canonical({'stage8_formal_case_set_version': case.public['stage8_formal_case_set_version'], 'source_stage4_case_id': case.public['source_stage4_case_id'], 'knowledge_proposition_id': case.public['knowledge_proposition_id']})[:20]}"
            self.assertEqual(case.formal_case_id, expected_formal)

    def test_stage8_v2_protocol_binding_and_assignment_determinism(self) -> None:
        identities = tuple(
            Stage8RetrievalAvailableCaseIdentity(
                case.formal_case_id,
                case.public["task_type"],
                case.public["variable"],
                case.public["source_stage4_case_id"],
            )
            for case in self.built.cases
        )
        rerun = assign_stage8_retrieval_available(tuple(reversed(identities)))
        self.assertEqual(len(rerun), FORMAL_TARGET_N)
        for case in self.built.cases:
            self.assertEqual(case.runtime, rerun[case.formal_case_id])
            self.assertEqual(case.runtime.protocol_hash, FROZEN_STAGE8_V2_PROTOCOL_HASH)

    def test_public_hidden_separation_leakage_and_hidden_mutation(self) -> None:
        public_serialized = canonical_json(
            [case.public_artifact_record() for case in self.built.cases]
        )
        for case in self.built.cases:
            self.assertNotIn(case.hidden["hidden_gold_hash"], public_serialized)
            self.assertTrue(hidden_mutation_projection_invariant(case))
            for baseline in BASELINES:
                assert_stage8_model_visible(
                    model_visible_projection(case, baseline)
                )
        self.assertEqual(len(self.built.projections), 160)

    def test_b3_b4_case_tool_retrieval_and_availability_identity(self) -> None:
        for case in self.built.cases:
            b3 = self.built.projections[(case.formal_case_id, "B3")]
            b4 = self.built.projections[(case.formal_case_id, "B4")]
            for field in (
                "public_case",
                "temporal_tool_surface",
                "validated_deterministic_tool_result",
                "initial_knowledge_evidence",
                "runtime",
                "model_settings",
                "action_vocabulary",
            ):
                self.assertEqual(b3[field], b4[field])
            self.assertNotEqual(b3["method_contract"], b4["method_contract"])

    def test_artifact_schema_hashes_and_byte_determinism(self) -> None:
        self.assertEqual(
            {path.name for path in FROZEN_DIR.iterdir() if path.is_file()},
            set(FORMAL_ARTIFACT_FILENAMES),
        )
        with TemporaryDirectory() as left_dir, TemporaryDirectory() as right_dir:
            left = freeze_stage8_formal_artifacts(self.built, left_dir)
            right = freeze_stage8_formal_artifacts(self.built, right_dir)
            for filename in FORMAL_ARTIFACT_FILENAMES:
                left_bytes = (Path(left_dir) / filename).read_bytes()
                right_bytes = (Path(right_dir) / filename).read_bytes()
                frozen_bytes = (FROZEN_DIR / filename).read_bytes()
                self.assertEqual(left_bytes, right_bytes)
                self.assertEqual(left_bytes, frozen_bytes)
            self.assertEqual(left["formal_case_set_hash"], self.built.manifest["formal_case_set_hash"])
            self.assertEqual(
                {key: value for key, value in left.items() if key != "output_dir"},
                {key: value for key, value in right.items() if key != "output_dir"},
            )
        validation = json.loads((FROZEN_DIR / "formal_static_validation_summary.json").read_text())
        self.assertEqual(
            validation["formal_public_cases_sha256"],
            file_sha256(FROZEN_DIR / "formal_public_cases.jsonl"),
        )
        self.assertEqual(
            validation["formal_hidden_gold_sha256"],
            file_sha256(FROZEN_DIR / "formal_hidden_gold.jsonl"),
        )
        self.assertEqual(
            validation["formal_case_manifest_sha256"],
            file_sha256(FROZEN_DIR / "formal_case_manifest.json"),
        )


if __name__ == "__main__":
    unittest.main()
