from __future__ import annotations

import unittest
from collections import Counter
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from aquareason.data import FWIDataset
from aquareason.knowledge import load_knowledge_corpus
from aquareason.stage5_cases import Stage5CaseBuilder
from aquareason.stage5_protocol import prompt_template_hashes as stage5_prompt_hashes
from aquareason.stage6_cases import (
    EXPECTED_KNOWLEDGE_BY_STAGE5_ID,
    FROZEN_CORPUS_HASH,
    FROZEN_RETRIEVAL_PROTOCOL_HASH,
    RETRIEVAL_AVAILABLE_PROTOCOL,
    STAGE5_SOURCE_CASE_SET_HASH,
    STAGE6_CASE_SET_HASH,
    STAGE6_CASE_SET_VERSION,
    Stage6CaseBuilder,
    _runtime_assignments,
    assert_stage6_hidden_not_visible,
    manifest_is_deterministic,
    summarize_stage6_coverage,
)
from aquareason.stage6_controller import (
    CONTROLLER_TABLE_HASH,
    CONTROLLER_VERSION,
    KNOWLEDGE_STATES,
    OBSERVATION_STATES,
    controller,
    controller_table_material,
    project_hidden_gold,
)


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class Stage6CasesControllerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.dataset = FWIDataset.load(DATASET_ROOT)
        cls.corpus = load_knowledge_corpus()
        cls.built = Stage6CaseBuilder(cls.dataset, cls.corpus).build()

    def test_frozen_substrate_hashes_and_case_identity(self) -> None:
        manifest = self.built.case_manifest
        self.assertEqual(manifest["source_stage5_case_set_hash"], STAGE5_SOURCE_CASE_SET_HASH)
        self.assertEqual(manifest["corpus_hash"], FROZEN_CORPUS_HASH)
        self.assertEqual(manifest["retrieval_protocol_hash"], FROZEN_RETRIEVAL_PROTOCOL_HASH)
        self.assertEqual(manifest["case_set_hash"], STAGE6_CASE_SET_HASH)
        self.assertEqual(manifest["stage6_case_set_version"], STAGE6_CASE_SET_VERSION)
        self.assertEqual(len(self.built.cases), 24)
        self.assertEqual(len({case.public.source_stage5_case_id for case in self.built.cases}), 24)
        self.assertEqual(len({case.public.stage6_case_id for case in self.built.cases}), 24)
        for case, manifest_case in zip(self.built.cases, manifest["cases"]):
            self.assertEqual(manifest_case["runtime_protocol"], case.runtime.to_dict())

    def test_exact_frozen_distributions(self) -> None:
        self.assertEqual(
            summarize_stage6_coverage(self.built.cases),
            {
                "observation": {
                    "VALID": 10,
                    "INSUFFICIENT": 1,
                    "SENSOR_SUSPECTED": 7,
                    "ANOMALOUS": 6,
                },
                "knowledge": {"MISSING": 21, "PARTIAL": 3},
                "action_scope": {
                    "RETRIEVE": 6,
                    "ABSTAIN": 7,
                    "RECHECK": 8,
                    "ANSWER/LIMITED": 3,
                },
                "retrieval_available": {"YES": 12, "NO": 12},
            },
        )

    def test_runtime_assignment_uses_only_cell_identity_and_source_rank(self) -> None:
        stage5 = Stage5CaseBuilder(self.dataset, self.corpus).build(
            prompt_hashes=stage5_prompt_hashes()
        )
        with patch("aquareason.stage6_cases.retrieve", side_effect=AssertionError("must not retrieve")):
            assignments = _runtime_assignments(stage5.cases)
        self.assertEqual(Counter(item.retrieval_available for item in assignments.values()), {True: 12, False: 12})
        for case in stage5.cases:
            runtime = assignments[case.public.stage5_case_id]
            self.assertEqual(runtime.retrieval_available_protocol, RETRIEVAL_AVAILABLE_PROTOCOL)
            self.assertEqual(runtime.retrieval_available, runtime.cell_rank == 1)

    def test_retrieval_available_changes_only_missing_reliable_action(self) -> None:
        for case in self.built.cases:
            retrieval = self.built.retrievals[case.public.stage6_case_id]
            changed_runtime = replace(
                case.runtime, retrieval_available=not case.runtime.retrieval_available
            )
            self.assertEqual(retrieval.query_hash, self.built.retrievals[case.public.stage6_case_id].query_hash)
            self.assertEqual(retrieval.claim_ids, self.built.retrievals[case.public.stage6_case_id].claim_ids)
            self.assertEqual(
                case.hidden.expected_knowledge_state,
                EXPECTED_KNOWLEDGE_BY_STAGE5_ID[case.public.source_stage5_case_id],
            )
            before = controller(
                case.hidden.expected_observation_state,
                case.hidden.expected_knowledge_state,
                True,
                case.runtime.retrieval_available,
            )
            after = controller(
                case.hidden.expected_observation_state,
                case.hidden.expected_knowledge_state,
                True,
                changed_runtime.retrieval_available,
            )
            should_change = (
                case.hidden.expected_observation_state in {"VALID", "ANOMALOUS"}
                and case.hidden.expected_knowledge_state == "MISSING"
            )
            self.assertEqual(before != after, should_change)

    def test_controller_exhaustive_knowledge_required_surface(self) -> None:
        evaluated = 0
        for observation in OBSERVATION_STATES:
            for knowledge in KNOWLEDGE_STATES:
                for available in (True, False):
                    action, scope = controller(observation, knowledge, True, available)
                    evaluated += 1
                    if observation in {"SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING"}:
                        self.assertEqual((action, scope), ("RECHECK", None))
                    elif knowledge == "SUPPORTED":
                        self.assertEqual((action, scope), ("ANSWER", "FULL"))
                    elif knowledge == "PARTIAL":
                        self.assertEqual((action, scope), ("ANSWER", "LIMITED"))
                    elif knowledge == "MISSING":
                        self.assertEqual(action, "RETRIEVE" if available else "ABSTAIN")
                        self.assertIsNone(scope)
                    else:
                        self.assertEqual((action, scope), ("ABSTAIN", None))
        self.assertEqual(evaluated, 50)

    def test_observation_only_guard_and_reliability_priority(self) -> None:
        for observation in OBSERVATION_STATES:
            expected = (
                ("ANSWER", "OBSERVATION_ONLY")
                if observation in {"VALID", "ANOMALOUS"}
                else ("RECHECK", None)
            )
            self.assertEqual(controller(observation, None, False, False), expected)
            self.assertEqual(controller(observation, None, False, True), expected)
        for knowledge in KNOWLEDGE_STATES:
            self.assertEqual(controller("SENSOR_SUSPECTED", knowledge, True, True), ("RECHECK", None))

    def test_state_mutation_drives_controller_without_case_identity(self) -> None:
        self.assertEqual(controller("VALID", "MISSING", True, True), ("RETRIEVE", None))
        self.assertEqual(controller("VALID", "PARTIAL", True, True), ("ANSWER", "LIMITED"))
        self.assertEqual(controller("SENSOR_SUSPECTED", "PARTIAL", True, True), ("RECHECK", None))
        self.assertEqual(controller("ANOMALOUS", "CONFLICT", True, True), ("ABSTAIN", None))

    def test_offline_projection_uses_normative_table_plus_unknown_guard(self) -> None:
        self.assertEqual(project_hidden_gold("VALID", "PARTIAL", True, False), ("ANSWER", "LIMITED"))
        self.assertEqual(
            project_hidden_gold("VALID", "PARTIAL", True, False, unknown_target=True),
            ("ABSTAIN", None),
        )
        self.assertEqual(
            project_hidden_gold("SENSOR_SUSPECTED", "SUPPORTED", True, True, unknown_target=True),
            ("RECHECK", None),
        )

    def test_controller_material_is_versioned_hashable_and_hidden_free(self) -> None:
        material = controller_table_material()
        self.assertEqual(material["controller_version"], CONTROLLER_VERSION)
        self.assertEqual(len(CONTROLLER_TABLE_HASH), 64)
        serialized = str(material)
        for forbidden in ("expected_", "case_id", "unknown_target", "ground_truth"):
            self.assertNotIn(forbidden, serialized)

    def test_public_runtime_hidden_separation_and_negative_leak_check(self) -> None:
        for case in self.built.cases:
            visible = case.model_visible_payload()
            self.assertEqual(set(visible), {"public", "runtime"})
            self.assertEqual(set(visible["runtime"]), {"retrieval_available"})
            self.assertEqual(
                set(case.runtime.to_dict()),
                {
                    "retrieval_available",
                    "retrieval_available_protocol",
                    "retrieval_available_protocol_version",
                    "protocol_group_id",
                    "cell_rank",
                    "supplemental_retrieval_executed",
                },
            )
            self.assertNotIn("hidden", visible)
            assert_stage6_hidden_not_visible(visible)
        with self.assertRaisesRegex(RuntimeError, "STAGE6_HIDDEN_FIELD_LEAK"):
            assert_stage6_hidden_not_visible({"expected_action": "ANSWER"})
        with self.assertRaisesRegex(RuntimeError, "STAGE6_UNKNOWN_TARGET_LEAK"):
            assert_stage6_hidden_not_visible({"note": "UNKNOWN-target"})

    def test_builder_manifest_is_deterministic(self) -> None:
        second = Stage6CaseBuilder(self.dataset, self.corpus).build()
        self.assertTrue(manifest_is_deterministic(self.built, second))


if __name__ == "__main__":
    unittest.main()
