from __future__ import annotations

import unittest
from dataclasses import dataclass, fields
from pathlib import Path
from unittest.mock import patch

from aquareason.data import FWIDataset
from aquareason.evidence import canonical_json, sha256_canonical
from aquareason.knowledge import load_knowledge_corpus
from aquareason.stage5_cases import Stage5CaseBuilder
from aquareason.stage5_protocol import prompt_template_hashes as stage5_prompt_hashes
from aquareason.stage6_cases import (
    RETRIEVAL_AVAILABLE_PROTOCOL_HASH as V1_PROTOCOL_HASH_FROM_CODE,
    RETRIEVAL_AVAILABLE_PROTOCOL_VERSION as V1_PROTOCOL_VERSION_FROM_CODE,
    _runtime_assignments,
)
from aquareason.stage8_retrieval_available import (
    STAGE6_STAGE7_RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
    STAGE6_STAGE7_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
    STAGE8_RETRIEVAL_AVAILABLE_ASSIGNMENT_RULE,
    STAGE8_RETRIEVAL_AVAILABLE_GROUP_KEY,
    STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
    STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_MATERIAL_JSON,
    STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
    Stage8RetrievalAvailableAssignment,
    Stage8RetrievalAvailableCaseIdentity,
    assign_stage8_retrieval_available,
    assignment_material,
    b3_b4_runtime_availability,
    protocol_material,
)


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"
EXPECTED_V1_HASH = "78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6"
EXPECTED_LABELS = {
    1: ["YES"],
    2: ["YES", "NO"],
    3: ["YES", "NO", "YES"],
    4: ["YES", "NO", "YES", "NO"],
    5: ["YES", "NO", "YES", "NO", "YES"],
    6: ["YES", "NO", "YES", "NO", "YES", "NO"],
}


def fixture_cell(size: int) -> tuple[Stage8RetrievalAvailableCaseIdentity, ...]:
    return tuple(
        Stage8RetrievalAvailableCaseIdentity(
            case_id=f"fixture_case_{index}",
            task_type="T1_TREND",
            variable="DO",
            source_stage4_case_id=f"public_source_{index:02d}",
        )
        for index in range(1, size + 1)
    )


@dataclass(frozen=True)
class HiddenMutationFixture:
    public_identity: Stage8RetrievalAvailableCaseIdentity
    hidden_gold: dict[str, object]


class Stage8RetrievalAvailableUnitTests(unittest.TestCase):
    def test_v2_schema_and_protocol_material_are_exact_and_hash_bound(self) -> None:
        self.assertEqual(
            STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
            "stage8_retrieval_available_cell_alternating_rank_v2",
        )
        self.assertEqual(STAGE8_RETRIEVAL_AVAILABLE_GROUP_KEY, ("task_type", "variable"))
        self.assertEqual(
            STAGE8_RETRIEVAL_AVAILABLE_ASSIGNMENT_RULE,
            "1_BASED_CANONICAL_PUBLIC_SOURCE_IDENTITY_RANK_ODD_YES_EVEN_NO",
        )
        self.assertEqual(
            tuple(field.name for field in fields(Stage8RetrievalAvailableCaseIdentity)),
            ("case_id", "task_type", "variable", "source_stage4_case_id"),
        )
        material = protocol_material()
        self.assertEqual(canonical_json(material), STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_MATERIAL_JSON)
        self.assertEqual(sha256_canonical(material), STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH)
        self.assertEqual(material["canonical_ordering"]["identity_visibility"], "PUBLIC_ONLY")
        self.assertEqual(material["rank"]["base"], 1)
        self.assertEqual(material["rank"]["odd"], "YES")
        self.assertEqual(material["rank"]["even"], "NO")
        self.assertNotEqual(STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH, EXPECTED_V1_HASH)

    def test_cell_sizes_one_through_six_alternate_without_len_two_constraint(self) -> None:
        for size, expected in EXPECTED_LABELS.items():
            with self.subTest(size=size):
                assignments = assign_stage8_retrieval_available(fixture_cell(size))
                self.assertEqual(
                    [assignment.availability_label for assignment in assignments.values()],
                    expected,
                )
                self.assertEqual(
                    [assignment.cell_rank for assignment in assignments.values()],
                    list(range(1, size + 1)),
                )

    def test_determinism_and_enumeration_order_invariance(self) -> None:
        cases = fixture_cell(6)
        orders = (cases, tuple(reversed(cases)), cases[2:] + cases[:2])
        materials = [canonical_json(assignment_material(order)) for order in orders]
        self.assertEqual(materials[0], materials[1])
        self.assertEqual(materials[0], materials[2])
        self.assertEqual(
            [STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH for _ in orders],
            [STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH] * 3,
        )

    def test_public_source_identity_not_case_enumeration_controls_rank(self) -> None:
        cases = (
            Stage8RetrievalAvailableCaseIdentity("case_a", "T1_TREND", "DO", "source_03"),
            Stage8RetrievalAvailableCaseIdentity("case_z", "T1_TREND", "DO", "source_01"),
            Stage8RetrievalAvailableCaseIdentity("case_m", "T1_TREND", "DO", "source_02"),
        )
        assignments = assign_stage8_retrieval_available(cases)
        self.assertEqual(assignments["case_z"].cell_rank, 1)
        self.assertEqual(assignments["case_m"].cell_rank, 2)
        self.assertEqual(assignments["case_a"].cell_rank, 3)

    def test_public_only_schema_and_hidden_gold_mutation_invariance(self) -> None:
        public = fixture_cell(3)
        fixtures_a = tuple(
            HiddenMutationFixture(item, {"expected_action": "ANSWER", "formal_score": 1})
            for item in public
        )
        fixtures_b = tuple(
            HiddenMutationFixture(item, {"expected_action": "ABSTAIN", "formal_score": -999})
            for item in public
        )
        left = assignment_material(item.public_identity for item in fixtures_a)
        right = assignment_material(item.public_identity for item in fixtures_b)
        self.assertEqual(left, right)
        prohibited = set(protocol_material()["prohibited_assignment_inputs"])
        input_fields = {field.name for field in fields(Stage8RetrievalAvailableCaseIdentity)}
        assignment_fields = {field.name for field in fields(Stage8RetrievalAvailableAssignment)}
        self.assertTrue(prohibited.isdisjoint(input_fields))
        self.assertTrue(prohibited.isdisjoint(assignment_fields))
        with self.assertRaisesRegex(TypeError, "PUBLIC_IDENTITY_SCHEMA_REQUIRED"):
            assign_stage8_retrieval_available(fixtures_a)  # type: ignore[arg-type]

    def test_duplicate_public_identities_fail_closed(self) -> None:
        duplicate = (
            Stage8RetrievalAvailableCaseIdentity("case_1", "T1_TREND", "DO", "source_1"),
            Stage8RetrievalAvailableCaseIdentity("case_2", "T1_TREND", "DO", "source_1"),
        )
        with self.assertRaisesRegex(ValueError, "DUPLICATE_PUBLIC_SOURCE_IDENTITY"):
            assign_stage8_retrieval_available(duplicate)

    def test_every_two_member_cell_is_v1_equivalent(self) -> None:
        cases = fixture_cell(2)
        assignments = assign_stage8_retrieval_available(cases)
        expected_v1 = {case.case_id: rank == 1 for rank, case in enumerate(cases, start=1)}
        actual_v2 = {
            case_id: assignment.retrieval_available
            for case_id, assignment in assignments.items()
        }
        self.assertEqual(actual_v2, expected_v1)

    def test_b3_and_b4_receive_one_identical_assignment_projection(self) -> None:
        runtime = b3_b4_runtime_availability(fixture_cell(6))
        self.assertEqual(set(runtime), {"B3", "B4"})
        self.assertEqual(runtime["B3"], runtime["B4"])


class Stage8RetrievalAvailableStage7CompatibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        dataset = FWIDataset.load(DATASET_ROOT)
        corpus = load_knowledge_corpus()
        cls.stage5_cases = Stage5CaseBuilder(dataset, corpus).build(
            prompt_hashes=stage5_prompt_hashes()
        ).cases

    def test_v1_code_identity_is_immutable(self) -> None:
        self.assertEqual(V1_PROTOCOL_VERSION_FROM_CODE, STAGE6_STAGE7_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION)
        self.assertEqual(V1_PROTOCOL_HASH_FROM_CODE, EXPECTED_V1_HASH)
        self.assertEqual(STAGE6_STAGE7_RETRIEVAL_AVAILABLE_PROTOCOL_HASH, EXPECTED_V1_HASH)

    def test_frozen_stage7_24_case_v1_v2_assignment_equality(self) -> None:
        with patch("aquareason.stage6_cases.retrieve", side_effect=AssertionError("must not retrieve")):
            v1 = _runtime_assignments(self.stage5_cases)
        public_inputs = tuple(
            Stage8RetrievalAvailableCaseIdentity(
                case_id=case.public.stage5_case_id,
                task_type=case.public.task_type,
                variable=case.public.variable,
                source_stage4_case_id=case.public.source_stage4_case_id,
            )
            for case in self.stage5_cases
        )
        v2 = assign_stage8_retrieval_available(tuple(reversed(public_inputs)))
        self.assertEqual(len(v1), 24)
        self.assertEqual(len(v2), 24)
        equality = sum(
            v1[case_id].retrieval_available == v2[case_id].retrieval_available
            for case_id in v1
        )
        self.assertEqual(equality, 24)
        self.assertEqual(
            {case_id: item.cell_rank for case_id, item in v1.items()},
            {case_id: item.cell_rank for case_id, item in v2.items()},
        )


if __name__ == "__main__":
    unittest.main()
