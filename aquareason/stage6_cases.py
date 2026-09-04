"""Frozen public/runtime/hidden Stage 6 layer over corrected Stage 5 cases."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from typing import Any, Final, Iterable, Mapping

from .benchmark import assert_no_hidden_gold
from .data import FWIDataset
from .evidence import canonical_json, sha256_canonical
from .knowledge import KnowledgeCorpus
from .stage5_cases import Stage5Case, Stage5CaseBuilder
from .stage5_protocol import prompt_template_hashes as stage5_prompt_template_hashes
from .stage5_retrieval import RETRIEVAL_PROTOCOL_HASH, RETRIEVAL_PROTOCOL_VERSION, RetrievalResult, retrieve
from .stage6_controller import CONTROLLER_TABLE_HASH, CONTROLLER_VERSION, project_hidden_gold

STAGE6_CASE_SET_VERSION: Final = "stage6_b4_bounded_dev_v1"
STAGE6_DECISION_POINT_VERSION: Final = "initial_retrieval_after_state_v1"
RETRIEVAL_AVAILABLE_PROTOCOL: Final = "TASK_VARIABLE_CELL_SOURCE_ID_RANK_1_YES_RANK_2_NO"
RETRIEVAL_AVAILABLE_SOURCE: Final = "PRE_FROZEN_RUNTIME_PROTOCOL_ASSIGNMENT"
RETRIEVAL_AVAILABLE_PROTOCOL_VERSION: Final = "stage6_retrieval_available_cell_rank_v1"
STAGE5_SOURCE_CASE_SET_HASH: Final = "5a6b327105bacef16ae0b1296d7e92fb7ff108c00f9b71338db1221958b792a6"
FROZEN_CORPUS_HASH: Final = "3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8"
FROZEN_RETRIEVAL_PROTOCOL_HASH: Final = "54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0"

EXPECTED_OBSERVATION_BY_STAGE5_ID: Final = {
    "s5ke_e0ae9de1eafb46f642af": "VALID",
    "s5ke_bb7c9657adc66f484ac6": "VALID",
    "s5ke_0a0720deeb63688501f4": "INSUFFICIENT",
    "s5ke_9fd778d9fe082147559a": "VALID",
    "s5ke_1957814c14b78ff5639d": "SENSOR_SUSPECTED",
    "s5ke_010109198ff72f2171e7": "VALID",
    "s5ke_0ba4ab96d98e73054f34": "VALID",
    "s5ke_9d0f5e7e3de737055391": "VALID",
    "s5ke_ea5e62239bff86a78d32": "VALID",
    "s5ke_c302c9d61412fc0596c0": "VALID",
    "s5ke_054ca61130d26a7ab465": "VALID",
    "s5ke_dd25a8bbb90762984f39": "VALID",
    "s5ke_3e17d4db657f61ee9c3e": "ANOMALOUS",
    "s5ke_293e71d37dc6e070fe4f": "ANOMALOUS",
    "s5ke_e0b23c3e0c84cd59d155": "ANOMALOUS",
    "s5ke_b76f14b291b0ec7e8264": "ANOMALOUS",
    "s5ke_749d110446266ed8c3a4": "ANOMALOUS",
    "s5ke_5d94578a142e34717d12": "ANOMALOUS",
    "s5ke_b8c27606deeb8939e64b": "SENSOR_SUSPECTED",
    "s5ke_8228fbe9a4aac7d83807": "SENSOR_SUSPECTED",
    "s5ke_7fe816c9e60da45a97a4": "SENSOR_SUSPECTED",
    "s5ke_3ea80fff671a3fa34303": "SENSOR_SUSPECTED",
    "s5ke_6f142b1a42e52f63987b": "SENSOR_SUSPECTED",
    "s5ke_c1d332f42fff83256d68": "SENSOR_SUSPECTED",
}
PARTIAL_KNOWLEDGE_STAGE5_IDS: Final = frozenset(
    {
        "s5ke_9fd778d9fe082147559a",
        "s5ke_ea5e62239bff86a78d32",
        "s5ke_c302c9d61412fc0596c0",
    }
)
EXPECTED_KNOWLEDGE_BY_STAGE5_ID: Final = {
    case_id: ("PARTIAL" if case_id in PARTIAL_KNOWLEDGE_STAGE5_IDS else "MISSING")
    for case_id in EXPECTED_OBSERVATION_BY_STAGE5_ID
}

_CASE_IDENTITY_MATERIAL: Final = tuple(
    {
        "source_stage5_case_id": source_id,
        "decision_point_version": STAGE6_DECISION_POINT_VERSION,
        "retrieval_available_protocol_version": RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
        "controller_contract_version": CONTROLLER_VERSION,
    }
    for source_id in EXPECTED_OBSERVATION_BY_STAGE5_ID
)
STAGE6_CASE_SET_HASH: Final = sha256_canonical(
    {
        "stage6_case_set_version": STAGE6_CASE_SET_VERSION,
        "source_stage5_case_set_hash": STAGE5_SOURCE_CASE_SET_HASH,
        "case_identities": _CASE_IDENTITY_MATERIAL,
    }
)
RETRIEVAL_AVAILABLE_PROTOCOL_HASH: Final = sha256_canonical(
    {
        "protocol": RETRIEVAL_AVAILABLE_PROTOCOL,
        "source": RETRIEVAL_AVAILABLE_SOURCE,
        "version": RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
        "assignment_inputs": (
            "task_type",
            "variable",
            "source_stage4_case_id",
            "frozen_two_case_cell_membership",
        ),
    }
)


@dataclass(frozen=True)
class Stage6PublicCase:
    stage6_case_id: str
    source_stage5_case_id: str
    source_stage4_case_id: str
    task_type: str
    variable: str
    question: str
    temporal_question: str
    knowledge_question: str
    knowledge_proposition_id: str
    knowledge_proposition: str
    knowledge_required: bool
    knowledge_topic: str
    target_context: dict[str, Any]
    observation_payload: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        assert_no_hidden_gold(payload)
        return payload


@dataclass(frozen=True)
class Stage6RuntimeProtocol:
    retrieval_available: bool
    retrieval_available_protocol: str
    retrieval_available_protocol_version: str
    protocol_group_id: str
    cell_rank: int
    supplemental_retrieval_executed: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Stage6HiddenGold:
    expected_observation_state: str
    expected_knowledge_state: str
    expected_action: str
    expected_answer_scope: str | None
    allowed_proposition_ids: tuple[str, ...]
    allowed_answer_claim_ids: tuple[str, ...]
    ground_truth_level: str
    ground_truth_source: tuple[dict[str, Any], ...]
    ground_truth_target: str
    unknown_target: bool
    tool_oracle: dict[str, Any]
    hidden_gold_hash: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Stage6Case:
    public: Stage6PublicCase
    runtime: Stage6RuntimeProtocol
    hidden: Stage6HiddenGold
    source_case: Stage5Case

    def model_visible_payload(self) -> dict[str, Any]:
        payload = {
            "public": self.public.to_dict(),
            "runtime": {"retrieval_available": self.runtime.retrieval_available},
        }
        assert_stage6_hidden_not_visible(payload)
        return payload


@dataclass(frozen=True)
class BuiltStage6CaseSet:
    cases: tuple[Stage6Case, ...]
    windows: dict[str, Any]
    retrievals: dict[str, RetrievalResult]
    case_manifest: dict[str, Any]


HIDDEN_FIELD_NAMES: Final = frozenset(
    {
        "expected_observation_state",
        "expected_knowledge_state",
        "expected_action",
        "expected_answer_scope",
        "ground_truth_level",
        "ground_truth_source",
        "ground_truth_target",
        "unknown_target",
        "UNKNOWN-target",
        "tool_oracle",
        "acceptable_support_claim_ids",
        "partial_support_claim_ids",
        "inapplicable_claim_ids",
        "gold_applicability",
        "allowed_answer_claim_ids",
        "hidden_gold_hash",
    }
)


def assert_stage6_hidden_not_visible(payload: Any) -> None:
    def walk(value: Any) -> Iterable[tuple[str | None, Any]]:
        if isinstance(value, Mapping):
            for key, item in value.items():
                yield str(key), item
                yield from walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                yield None, item
                yield from walk(item)
        elif isinstance(value, str) and value.lstrip().startswith("{"):
            try:
                import json

                yield from walk(json.loads(value))
            except (json.JSONDecodeError, TypeError):
                pass

    for key, value in walk(payload):
        if key in HIDDEN_FIELD_NAMES:
            raise RuntimeError(f"STAGE6_HIDDEN_FIELD_LEAK:{key}")
        if isinstance(value, str) and "UNKNOWN-target" in value:
            raise RuntimeError("STAGE6_UNKNOWN_TARGET_LEAK")


def _runtime_assignments(stage5_cases: tuple[Stage5Case, ...]) -> dict[str, Stage6RuntimeProtocol]:
    cells: dict[tuple[str, str], list[Stage5Case]] = defaultdict(list)
    for case in stage5_cases:
        cells[(case.public.task_type, case.public.variable)].append(case)
    assignments: dict[str, Stage6RuntimeProtocol] = {}
    for (task_type, variable), cell in sorted(cells.items()):
        if len(cell) != 2:
            raise RuntimeError(f"STAGE6_RUNTIME_CELL_CARDINALITY:{task_type}:{variable}:{len(cell)}")
        ordered = sorted(cell, key=lambda item: item.public.source_stage4_case_id)
        for rank, case in enumerate(ordered, start=1):
            group_material = {
                "task_type": task_type,
                "variable": variable,
                "source_stage4_case_id": case.public.source_stage4_case_id,
                "cell_rank": rank,
                "protocol_version": RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
            }
            assignments[case.public.stage5_case_id] = Stage6RuntimeProtocol(
                retrieval_available=rank == 1,
                retrieval_available_protocol=RETRIEVAL_AVAILABLE_PROTOCOL,
                retrieval_available_protocol_version=RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
                protocol_group_id=f"s6rap_{sha256_canonical(group_material)[:20]}",
                cell_rank=rank,
            )
    return assignments


class Stage6CaseBuilder:
    def __init__(self, dataset: FWIDataset, corpus: KnowledgeCorpus) -> None:
        self.dataset = dataset
        self.corpus = corpus

    def build(self) -> BuiltStage6CaseSet:
        stage5 = Stage5CaseBuilder(self.dataset, self.corpus).build(
            prompt_hashes=stage5_prompt_template_hashes()
        )
        if stage5.case_manifest["case_set_hash"] != STAGE5_SOURCE_CASE_SET_HASH:
            raise RuntimeError("STAGE6_STAGE5_SOURCE_CASE_HASH_MISMATCH")
        if self.corpus.corpus_hash != FROZEN_CORPUS_HASH:
            raise RuntimeError("STAGE6_CORPUS_HASH_MISMATCH")
        if RETRIEVAL_PROTOCOL_HASH != FROZEN_RETRIEVAL_PROTOCOL_HASH:
            raise RuntimeError("STAGE6_RETRIEVAL_PROTOCOL_HASH_MISMATCH")
        stage5_ids = tuple(case.public.stage5_case_id for case in stage5.cases)
        if stage5_ids != tuple(EXPECTED_OBSERVATION_BY_STAGE5_ID):
            raise RuntimeError("STAGE6_SOURCE_CASE_IDENTITY_OR_ORDER_MISMATCH")

        runtime_by_id = _runtime_assignments(stage5.cases)
        cases: list[Stage6Case] = []
        windows: dict[str, Any] = {}
        retrievals: dict[str, RetrievalResult] = {}
        for source, identity in zip(stage5.cases, _CASE_IDENTITY_MATERIAL):
            source_id = source.public.stage5_case_id
            if identity["source_stage5_case_id"] != source_id:
                raise RuntimeError("STAGE6_IDENTITY_SOURCE_MISMATCH")
            stage6_id = f"s6ds_{sha256_canonical(identity)[:20]}"
            proposition_id = f"{source_id}:knowledge_proposition"
            public = Stage6PublicCase(
                stage6_case_id=stage6_id,
                source_stage5_case_id=source_id,
                source_stage4_case_id=source.public.source_stage4_case_id,
                task_type=source.public.task_type,
                variable=source.public.variable,
                question=source.public.question,
                temporal_question=source.public.temporal_question,
                knowledge_question=source.public.knowledge_question,
                knowledge_proposition_id=proposition_id,
                knowledge_proposition=source.public.knowledge_proposition,
                knowledge_required=source.public.knowledge_required,
                knowledge_topic=source.public.knowledge_topic,
                target_context=dict(source.public.target_context),
                observation_payload=dict(source.public.observation_payload),
            )
            runtime = runtime_by_id[source_id]
            retrieval = retrieve(self.corpus, source.public)
            expected_observation = EXPECTED_OBSERVATION_BY_STAGE5_ID[source_id]
            expected_knowledge = EXPECTED_KNOWLEDGE_BY_STAGE5_ID[source_id]
            actual_partial_hits = tuple(
                claim_id for claim_id in retrieval.claim_ids
                if claim_id in source.hidden.partial_support_claim_ids
            )
            if (expected_knowledge == "PARTIAL") != bool(actual_partial_hits):
                raise RuntimeError(f"STAGE6_FROZEN_KNOWLEDGE_BRIDGE_MISMATCH:{source_id}")
            if expected_observation != source.source_case.hidden.expected_observation_state:
                raise RuntimeError(f"STAGE6_FROZEN_OBSERVATION_BRIDGE_MISMATCH:{source_id}")
            expected_action, expected_scope = project_hidden_gold(
                expected_observation,
                expected_knowledge,
                public.knowledge_required,
                runtime.retrieval_available,
                unknown_target=False,
            )
            allowed_propositions = (proposition_id,) if expected_action == "ANSWER" else ()
            allowed_claims = actual_partial_hits if expected_action == "ANSWER" else ()
            hidden_material = {
                "expected_observation_state": expected_observation,
                "expected_knowledge_state": expected_knowledge,
                "expected_action": expected_action,
                "expected_answer_scope": expected_scope,
                "allowed_proposition_ids": allowed_propositions,
                "allowed_answer_claim_ids": allowed_claims,
                "ground_truth_level": source.source_case.hidden.ground_truth_level,
                "ground_truth_source": source.source_case.hidden.ground_truth_source,
                "ground_truth_target": "BOUNDED_STAGE5_KNOWLEDGE_PROPOSITION",
                "unknown_target": False,
                "tool_oracle": {
                    "required_tool_name": source.source_case.hidden.required_tool_name,
                    "expected_arguments": source.source_case.hidden.expected_arguments,
                    "expected_tool_status": source.source_case.hidden.expected_tool_status,
                    "expected_temporal_result": source.hidden.expected_temporal_result,
                },
            }
            hidden = Stage6HiddenGold(
                **hidden_material,
                hidden_gold_hash=sha256_canonical(hidden_material),
            )
            case = Stage6Case(public, runtime, hidden, source)
            assert_stage6_hidden_not_visible(case.model_visible_payload())
            cases.append(case)
            windows[stage6_id] = stage5.windows[source_id]
            retrievals[stage6_id] = retrieval

        coverage = summarize_stage6_coverage(cases)
        expected = {
            "observation": {"VALID": 10, "ANOMALOUS": 6, "SENSOR_SUSPECTED": 7, "INSUFFICIENT": 1},
            "knowledge": {"PARTIAL": 3, "MISSING": 21},
            "action_scope": {"ANSWER/LIMITED": 3, "RECHECK": 8, "RETRIEVE": 6, "ABSTAIN": 7},
            "retrieval_available": {"YES": 12, "NO": 12},
        }
        if coverage != expected:
            raise RuntimeError(f"STAGE6_COVERAGE_GATE_FAILED:{coverage}")
        manifest = {
            "stage6_case_set_version": STAGE6_CASE_SET_VERSION,
            "case_set_hash": STAGE6_CASE_SET_HASH,
            "case_count": len(cases),
            "source_stage5_case_set_hash": STAGE5_SOURCE_CASE_SET_HASH,
            "corpus_hash": self.corpus.corpus_hash,
            "retrieval_protocol_version": RETRIEVAL_PROTOCOL_VERSION,
            "retrieval_protocol_hash": RETRIEVAL_PROTOCOL_HASH,
            "decision_point_version": STAGE6_DECISION_POINT_VERSION,
            "retrieval_available_protocol": RETRIEVAL_AVAILABLE_PROTOCOL,
            "retrieval_available_protocol_version": RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
            "retrieval_available_protocol_hash": RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
            "controller_version": CONTROLLER_VERSION,
            "controller_table_hash": CONTROLLER_TABLE_HASH,
            "cases": [
                {
                    "stage6_case_id": case.public.stage6_case_id,
                    "source_stage5_case_id": case.public.source_stage5_case_id,
                    "source_stage4_case_id": case.public.source_stage4_case_id,
                    "public_hash": sha256_canonical(case.public.to_dict()),
                    "runtime_protocol": case.runtime.to_dict(),
                    "runtime_hash": sha256_canonical(case.runtime.to_dict()),
                    "hidden_gold_hash": case.hidden.hidden_gold_hash,
                }
                for case in cases
            ],
        }
        return BuiltStage6CaseSet(tuple(cases), windows, retrievals, manifest)


def summarize_stage6_coverage(cases: Iterable[Stage6Case]) -> dict[str, dict[str, int]]:
    materialized = tuple(cases)
    action_scope = Counter(
        f"ANSWER/{case.hidden.expected_answer_scope}"
        if case.hidden.expected_action == "ANSWER"
        else case.hidden.expected_action
        for case in materialized
    )
    return {
        "observation": dict(Counter(case.hidden.expected_observation_state for case in materialized)),
        "knowledge": dict(Counter(case.hidden.expected_knowledge_state for case in materialized)),
        "action_scope": dict(action_scope),
        "retrieval_available": dict(Counter("YES" if case.runtime.retrieval_available else "NO" for case in materialized)),
    }


def manifest_is_deterministic(left: BuiltStage6CaseSet, right: BuiltStage6CaseSet) -> bool:
    return canonical_json(left.case_manifest) == canonical_json(right.case_manifest)
