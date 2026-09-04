"""Stage 8-only public retrieval-availability assignment protocol.

This module extends the frozen Stage 6/7 two-member cell rule without changing
its historical implementation.  It assigns one shared runtime bit for B3 and
B4 from public case identity only; it does not construct Stage 8 formal cases.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass
import json
from typing import Final, Iterable

from .evidence import canonical_json, sha256_canonical


STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION: Final = (
    "stage8_retrieval_available_cell_alternating_rank_v2"
)
STAGE8_RETRIEVAL_AVAILABLE_GROUP_KEY: Final = ("task_type", "variable")
STAGE8_RETRIEVAL_AVAILABLE_PUBLIC_SOURCE_IDENTITY_FIELD: Final = "source_stage4_case_id"
STAGE8_RETRIEVAL_AVAILABLE_ASSIGNMENT_RULE: Final = (
    "1_BASED_CANONICAL_PUBLIC_SOURCE_IDENTITY_RANK_ODD_YES_EVEN_NO"
)
STAGE6_STAGE7_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION: Final = (
    "stage6_retrieval_available_cell_rank_v1"
)
STAGE6_STAGE7_RETRIEVAL_AVAILABLE_PROTOCOL_HASH: Final = (
    "78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6"
)

_PROHIBITED_ASSIGNMENT_INPUTS: Final = (
    "hidden_gold",
    "expected_observation_state",
    "expected_knowledge_state",
    "expected_action",
    "expected_answer_scope",
    "ground_truth",
    "claim_support",
    "retrieval_result",
    "model_output",
    "formal_score",
)

_PROTOCOL_MATERIAL: Final = {
    "protocol_version": STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
    "applicability": "STAGE8_FORMAL_BENCHMARK_ONLY",
    "group_key": STAGE8_RETRIEVAL_AVAILABLE_GROUP_KEY,
    "canonical_ordering": {
        "identity_field": STAGE8_RETRIEVAL_AVAILABLE_PUBLIC_SOURCE_IDENTITY_FIELD,
        "identity_visibility": "PUBLIC_ONLY",
        "normalization": "NONEMPTY_CANONICAL_STRING_IDENTITY",
        "order": "PYTHON_STRING_ASCENDING",
        "ties": "FORBIDDEN_WITHIN_CELL",
    },
    "rank": {
        "base": 1,
        "odd": "YES",
        "even": "NO",
        "cell_cardinality_constraint": "ANY_POSITIVE_INTEGER",
    },
    "assignment_inputs": (
        "case_id",
        "task_type",
        "variable",
        STAGE8_RETRIEVAL_AVAILABLE_PUBLIC_SOURCE_IDENTITY_FIELD,
    ),
    "prohibited_assignment_inputs": _PROHIBITED_ASSIGNMENT_INPUTS,
    "baseline_sharing": "ONE_ASSIGNMENT_MATERIAL_SHARED_IDENTICALLY_BY_B3_AND_B4",
    "backward_compatibility": (
        "FOR_EVERY_TWO_MEMBER_CELL_V2_RANK_ASSIGNMENTS_EQUAL_"
        "STAGE6_STAGE7_V1_RANK1_YES_RANK2_NO"
    ),
    "historical_scope": (
        "STAGE6_AND_STAGE7_REMAIN_ON_IMMUTABLE_"
        "stage6_retrieval_available_cell_rank_v1"
    ),
}

STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_MATERIAL_JSON: Final = canonical_json(
    _PROTOCOL_MATERIAL
)
STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH: Final = sha256_canonical(_PROTOCOL_MATERIAL)


@dataclass(frozen=True, slots=True)
class Stage8RetrievalAvailableCaseIdentity:
    """The complete and deliberately public-only V2 assignment input schema."""

    case_id: str
    task_type: str
    variable: str
    source_stage4_case_id: str

    def __post_init__(self) -> None:
        for field_name, value in asdict(self).items():
            if type(value) is not str or not value.strip():
                raise ValueError(f"STAGE8_RETRIEVAL_AVAILABLE_INVALID_IDENTITY:{field_name}")

    def to_dict(self) -> dict[str, str]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class Stage8RetrievalAvailableAssignment:
    """One deterministic V2 assignment derived from public identity only."""

    case_id: str
    task_type: str
    variable: str
    source_stage4_case_id: str
    cell_rank: int
    retrieval_available: bool
    protocol_group_id: str
    assignment_id: str
    protocol_version: str = STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION
    protocol_hash: str = STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH

    @property
    def availability_label(self) -> str:
        return "YES" if self.retrieval_available else "NO"

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def protocol_material() -> dict[str, object]:
    """Return a detached canonical copy of the frozen V2 protocol material."""

    return json.loads(STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_MATERIAL_JSON)


def assign_stage8_retrieval_available(
    cases: Iterable[Stage8RetrievalAvailableCaseIdentity],
) -> dict[str, Stage8RetrievalAvailableAssignment]:
    """Assign Stage 8 availability using public cell identity and alternating rank."""

    cells: dict[tuple[str, str], list[Stage8RetrievalAvailableCaseIdentity]] = defaultdict(list)
    seen_case_ids: set[str] = set()
    seen_source_ids: set[str] = set()
    for case in cases:
        if type(case) is not Stage8RetrievalAvailableCaseIdentity:
            raise TypeError("STAGE8_RETRIEVAL_AVAILABLE_PUBLIC_IDENTITY_SCHEMA_REQUIRED")
        if case.case_id in seen_case_ids:
            raise ValueError(f"STAGE8_RETRIEVAL_AVAILABLE_DUPLICATE_CASE_ID:{case.case_id}")
        if case.source_stage4_case_id in seen_source_ids:
            raise ValueError(
                "STAGE8_RETRIEVAL_AVAILABLE_DUPLICATE_PUBLIC_SOURCE_IDENTITY:"
                f"{case.source_stage4_case_id}"
            )
        seen_case_ids.add(case.case_id)
        seen_source_ids.add(case.source_stage4_case_id)
        cells[(case.task_type, case.variable)].append(case)

    assignments: dict[str, Stage8RetrievalAvailableAssignment] = {}
    for (task_type, variable), cell in sorted(cells.items()):
        ordered = sorted(cell, key=lambda item: item.source_stage4_case_id)
        group_material = {
            "task_type": task_type,
            "variable": variable,
            "protocol_version": STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
        }
        protocol_group_id = f"s8rapg_{sha256_canonical(group_material)[:20]}"
        for rank, case in enumerate(ordered, start=1):
            assignment_material = {
                **group_material,
                "case_id": case.case_id,
                "source_stage4_case_id": case.source_stage4_case_id,
                "cell_rank": rank,
                "retrieval_available": rank % 2 == 1,
            }
            assignments[case.case_id] = Stage8RetrievalAvailableAssignment(
                case_id=case.case_id,
                task_type=task_type,
                variable=variable,
                source_stage4_case_id=case.source_stage4_case_id,
                cell_rank=rank,
                retrieval_available=rank % 2 == 1,
                protocol_group_id=protocol_group_id,
                assignment_id=f"s8rap_{sha256_canonical(assignment_material)[:20]}",
            )
    return assignments


def assignment_material(
    cases: Iterable[Stage8RetrievalAvailableCaseIdentity],
) -> dict[str, object]:
    """Return canonical, enumeration-order-invariant public assignment material."""

    assignments = assign_stage8_retrieval_available(cases)
    return {
        "protocol_hash": STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
        "protocol_version": STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
        "assignments": [assignment.to_dict() for assignment in assignments.values()],
    }


def b3_b4_runtime_availability(
    cases: Iterable[Stage8RetrievalAvailableCaseIdentity],
) -> dict[str, dict[str, bool]]:
    """Project one computed assignment material identically onto B3 and B4."""

    shared = {
        case_id: assignment.retrieval_available
        for case_id, assignment in assign_stage8_retrieval_available(cases).items()
    }
    return {"B3": dict(shared), "B4": dict(shared)}
