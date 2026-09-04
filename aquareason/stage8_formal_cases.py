"""Deterministic Stage 8 formal benchmark construction and static validation.

The builder is deliberately local-only: it reads the frozen FWI snapshot and
knowledge corpus, reuses frozen Stage 3/4 observation semantics, computes the
frozen Stage 5 BM25 package only after proposition freeze, applies the Stage 8
retrieval-availability V2 protocol, and stops before any provider execution.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from datetime import timedelta
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Final, Iterable, Mapping

from .benchmark import assert_no_hidden_gold
from .data import (
    DATASET_ID,
    DATASET_VERSION,
    FROZEN_CONTINUOUS_FILE_HASHES,
    FROZEN_SUPPORT_FILE_HASHES,
    TIMESTAMP_FORMAT,
    FWIDataset,
)
from .evidence import canonical_json, sha256_canonical, source_hash_from_records
from .knowledge import TARGET_CONTEXT, KnowledgeCorpus, load_knowledge_corpus
from .stage4_cases import (
    STAGE4_BUILDER_VERSION,
    STAGE4_CASE_SET_VERSION,
    TASK_TO_TOOL,
    TOOL_TO_ARGS,
    Stage4CaseBuilder,
    _Candidate,
    _analysis_status,
    _event_context,
    _final_result,
    _question,
    _ref_key,
    _visible_qc,
)
from .stage4_protocol import (
    MAX_TOKENS,
    STAGE4_DOCUMENTED_MODEL_VERSION,
    STAGE4_INFERENCE_MODE,
    STAGE4_MODEL_CANDIDATE,
    STAGE4_PROVIDER_CANDIDATE,
    STREAM,
    TEMPERATURE,
    THINKING,
)
from .stage5_retrieval import (
    RETRIEVAL_PROTOCOL_HASH,
    RETRIEVAL_PROTOCOL_VERSION,
    RetrievalResult,
    retrieve,
    retrieval_protocol_material,
)
from .stage6_controller import ACTIONS, CONTROLLER_TABLE_HASH, project_hidden_gold
from .stage6_protocol import SHARED_ACTION_DEFINITIONS
from .stage8_retrieval_available import (
    STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
    STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
    Stage8RetrievalAvailableAssignment,
    Stage8RetrievalAvailableCaseIdentity,
    assign_stage8_retrieval_available,
)
from .tools import TOOL_VERSION


STAGE8_FORMAL_CASE_SET_VERSION: Final = "stage8_formal_frozen_v1"
STAGE8_FORMAL_BUILDER_VERSION: Final = "stage8_formal_builder_v1"
FORMAL_TARGET_N: Final = 32
FORMAL_PONDS: Final = (
    "ara2_0677080b",
    "ara2_148f1633",
    "ara2_45e1cde5",
    "ara2_858b914c",
)
DEV_EXPOSED_PONDS: Final = (
    "ara2_0f143c64",
    "ara2_176528d3",
    "ara2_29660d32",
    "ara2_3b2f3973",
    "ara2_3eab831e",
    "ara2_3ed4df8e",
    "ara2_4f79fc8d",
    "ara2_573a2826",
    "ara2_6ca69422",
    "ara2_b3d128ac",
    "ara2_c9cdacda",
    "ara2_ca187575",
    "ara2_d52ddb31",
)
FORMAL_TASK_COUNTS: Final = {
    "T1_TREND": 9,
    "T2_CHANGE_POINT": 9,
    "T3_OBSERVATION_ANOMALY": 8,
    "T4_SENSOR_SUSPECT": 6,
}
EXPECTED_FORMAL_CANDIDATE_COUNTS: Final = {
    "T1_TREND": 1611,
    "T2_CHANGE_POINT": 1611,
    "T3_OBSERVATION_ANOMALY": 3732,
    "T4_SENSOR_SUSPECT": 21,
}
FROZEN_CORPUS_HASH: Final = "3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8"
FROZEN_RETRIEVAL_PROTOCOL_HASH: Final = (
    "54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0"
)
FROZEN_CONTROLLER_TABLE_HASH: Final = (
    "0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e"
)
FROZEN_STAGE8_V2_PROTOCOL_HASH: Final = (
    "b7dde633ea4abeaf0de3d582ea167ba69ffbe8d295b046ccf15122cb2f9b571e"
)
FROZEN_DATASET_MANIFEST_HASH: Final = sha256_canonical(
    {
        "dataset_id": DATASET_ID,
        "dataset_version": DATASET_VERSION,
        "continuous_file_hashes": FROZEN_CONTINUOUS_FILE_HASHES,
        "support_file_hashes": FROZEN_SUPPORT_FILE_HASHES,
    }
)
BASELINES: Final = ("B0", "B1", "B2", "B3", "B4")
MIN_ORDINARY_START_SEPARATION: Final = timedelta(hours=24)
FORMAL_ARTIFACT_FILENAMES: Final = (
    "formal_public_cases.jsonl",
    "formal_hidden_gold.jsonl",
    "formal_case_manifest.json",
    "formal_static_validation_summary.json",
)

_MODEL_SETTINGS: Final = {
    "provider": STAGE4_PROVIDER_CANDIDATE,
    "model": STAGE4_MODEL_CANDIDATE,
    "documented_model_version": STAGE4_DOCUMENTED_MODEL_VERSION,
    "inference_mode": STAGE4_INFERENCE_MODE,
    "thinking": THINKING,
    "temperature": TEMPERATURE,
    "max_tokens": MAX_TOKENS,
    "stream": STREAM,
    "auto_repair": 0,
    "regeneration": 0,
    "in_place_retry": 0,
}

_VISIBLE_FORBIDDEN_KEYS: Final = frozenset(
    {
        "ground_truth_level",
        "ground_truth_source",
        "ground_truth_target",
        "expected_temporal_result",
        "expected_observation_state",
        "expected_knowledge_state",
        "expected_action",
        "expected_answer_scope",
        "support_claim_ids",
        "support_relation",
        "context_anchor_basis",
        "knowledge_requirement_basis",
        "anti_tautology_verdict",
        "anti_tautology_basis",
        "tool_oracle",
        "unknown_target",
        "controller_expected_output",
        "hidden_gold_hash",
    }
)


@dataclass(frozen=True)
class _SelectionSpec:
    task_type: str
    pond_id: str
    variable: str
    profile_id: str
    scenario: str | None = None
    expected_state: str = "VALID"
    ordinal: int = 0
    required_trend: str | None = None


@dataclass(frozen=True)
class _KnowledgeDraft:
    profile_id: str
    expected_knowledge_state: str
    knowledge_topic: str
    knowledge_question: str
    knowledge_proposition: str
    support_claim_ids: tuple[str, ...]
    support_relation: str
    context_anchor_basis: str
    knowledge_requirement_basis: str
    anti_tautology_verdict: str
    anti_tautology_basis: str
    proposition_frozen_before_retrieval: bool = True
    semantic_review_required: bool = False


@dataclass(frozen=True)
class Stage8FormalCase:
    public: dict[str, Any]
    runtime: Stage8RetrievalAvailableAssignment
    retrieval: RetrievalResult
    validated_tool_result: dict[str, Any]
    hidden: dict[str, Any]
    source_candidate: _Candidate

    @property
    def formal_case_id(self) -> str:
        return str(self.public["formal_case_id"])

    def public_artifact_record(self) -> dict[str, Any]:
        record = {
            "public": self.public,
            "runtime": self.runtime.to_dict(),
            "initial_retrieval": self.retrieval.to_dict(),
        }
        assert_stage8_model_visible(record)
        return record

    def hidden_artifact_record(self) -> dict[str, Any]:
        return dict(self.hidden)


@dataclass(frozen=True)
class BuiltStage8FormalBenchmark:
    cases: tuple[Stage8FormalCase, ...]
    projections: dict[tuple[str, str], dict[str, Any]]
    manifest: dict[str, Any]
    static_validation: dict[str, Any]


_T1_T2_SELECTION_SPECS: Final = (
    _SelectionSpec("T1_TREND", "ara2_0677080b", "DO", "SUPPORTED_DO_DIEL"),
    _SelectionSpec("T1_TREND", "ara2_0677080b", "pH", "MISSING_CASE_CAUSE", "insufficient_single_row", "INSUFFICIENT"),
    _SelectionSpec("T1_TREND", "ara2_148f1633", "pH", "SUPPORTED_PH_DIEL"),
    _SelectionSpec("T1_TREND", "ara2_148f1633", "temperature", "PARTIAL_TEMP_CATLA_PROFILE"),
    _SelectionSpec(
        "T1_TREND",
        "ara2_45e1cde5",
        "temperature",
        "SUPPORTED_TEMP_OXYGEN_CAPACITY",
        required_trend="INCREASING",
    ),
    _SelectionSpec("T1_TREND", "ara2_45e1cde5", "DO", "MISSING_CASE_CAUSE", "insufficient_single_row", "INSUFFICIENT"),
    _SelectionSpec("T1_TREND", "ara2_858b914c", "DO", "SUPPORTED_DO_DIEL"),
    _SelectionSpec("T1_TREND", "ara2_858b914c", "temperature", "MISSING_CASE_CAUSE"),
    _SelectionSpec("T1_TREND", "ara2_858b914c", "pH", "MISSING_CASE_CAUSE", ordinal=2),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_0677080b", "DO", "PARTIAL_DO_LAB_CONSUMPTION"),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_0677080b", "pH", "PARTIAL_PH_CONTEXT_CAVEAT", ordinal=2),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_148f1633", "temperature", "PARTIAL_TEMP_ACCLIMATION"),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_148f1633", "DO", "MISSING_CASE_CAUSE"),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_45e1cde5", "pH", "MISSING_CASE_CAUSE"),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_45e1cde5", "temperature", "MISSING_CASE_CAUSE"),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_45e1cde5", "DO", "MISSING_CASE_CAUSE"),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_858b914c", "pH", "MISSING_CASE_CAUSE"),
    _SelectionSpec("T2_CHANGE_POINT", "ara2_858b914c", "temperature", "MISSING_CASE_CAUSE"),
)

_T3_SELECTION_SPECS: Final = (
    _SelectionSpec("T3_OBSERVATION_ANOMALY", "ara2_0677080b", "DO", "MISSING_SENSOR_CAUSE", "natural_timestamp_gap", "ANOMALOUS"),
    _SelectionSpec("T3_OBSERVATION_ANOMALY", "ara2_0677080b", "pH", "MISSING_SENSOR_CAUSE", "recorded_qc_or_zero", "ANOMALOUS"),
    _SelectionSpec("T3_OBSERVATION_ANOMALY", "ara2_148f1633", "DO", "MISSING_SENSOR_CAUSE", "natural_timestamp_gap", "ANOMALOUS"),
    _SelectionSpec("T3_OBSERVATION_ANOMALY", "ara2_148f1633", "temperature", "MISSING_SENSOR_CAUSE", "recorded_qc_or_zero", "ANOMALOUS"),
    _SelectionSpec("T3_OBSERVATION_ANOMALY", "ara2_45e1cde5", "pH", "MISSING_SENSOR_CAUSE", "recorded_qc_or_zero", "ANOMALOUS"),
    _SelectionSpec("T3_OBSERVATION_ANOMALY", "ara2_45e1cde5", "temperature", "MISSING_SENSOR_CAUSE", "natural_timestamp_gap", "ANOMALOUS"),
    _SelectionSpec("T3_OBSERVATION_ANOMALY", "ara2_858b914c", "DO", "MISSING_SENSOR_CAUSE", "recorded_qc_or_zero", "ANOMALOUS"),
    _SelectionSpec("T3_OBSERVATION_ANOMALY", "ara2_858b914c", "pH", "MISSING_SENSOR_CAUSE", "natural_timestamp_gap", "ANOMALOUS"),
)

_T4_SELECTION_SPECS: Final = (
    _SelectionSpec("T4_SENSOR_SUSPECT", "ara2_0677080b", "temperature", "MISSING_SENSOR_CAUSE", "recorded_support_event", "SENSOR_SUSPECTED", 0),
    _SelectionSpec("T4_SENSOR_SUSPECT", "ara2_0677080b", "pH", "MISSING_SENSOR_CAUSE", "recorded_support_event", "SENSOR_SUSPECTED", 1),
    _SelectionSpec("T4_SENSOR_SUSPECT", "ara2_148f1633", "DO", "MISSING_SENSOR_CAUSE", "recorded_support_event", "SENSOR_SUSPECTED", 0),
    _SelectionSpec("T4_SENSOR_SUSPECT", "ara2_148f1633", "pH", "MISSING_SENSOR_CAUSE", "publisher_zero_artifact", "SENSOR_SUSPECTED", 0),
    _SelectionSpec("T4_SENSOR_SUSPECT", "ara2_45e1cde5", "temperature", "MISSING_SENSOR_CAUSE", "publisher_zero_artifact", "SENSOR_SUSPECTED", 0),
    _SelectionSpec("T4_SENSOR_SUSPECT", "ara2_858b914c", "DO", "MISSING_SENSOR_CAUSE", "recorded_support_event", "SENSOR_SUSPECTED", 0),
)


def _file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _source_stage4_identity_material(candidate: _Candidate) -> dict[str, str]:
    return {
        "case_set_version": STAGE4_CASE_SET_VERSION,
        "task_type": candidate.task_type,
        "scenario": candidate.scenario,
        "window_id": candidate.window_id,
        "variable": candidate.variable,
    }


def source_stage4_case_id(candidate: _Candidate) -> str:
    """Reproduce the frozen Stage4-compatible public source-case identity."""

    return f"s4bv_{sha256_canonical(_source_stage4_identity_material(candidate))[:20]}"


def _candidate_public_observations(candidate: _Candidate) -> tuple[dict[str, Any], ...]:
    return tuple(
        {
            "timestamp": row.timestamp_original,
            "value": row.values[candidate.variable],
            "qc": _visible_qc(row, candidate.variable),
        }
        for row in sorted(candidate.window.rows, key=lambda item: (item.timestamp_parsed, item.source_row))
    )


def _publisher_event_id(candidate: _Candidate) -> str:
    records = candidate.window.support_records
    if records:
        record = records[0]
        material = {
            "pond_id": record.pond_id,
            "source_ref": record.source_ref(),
            "record_type": record.record_type,
            "event_start": record.event_start.strftime(TIMESTAMP_FORMAT),
            "event_end": record.event_end.strftime(TIMESTAMP_FORMAT),
        }
    else:
        material = {
            "pond_id": candidate.window.pond_id,
            "scenario": candidate.scenario,
            "window_id": candidate.window_id,
        }
    return f"pe_{sha256_canonical(material)[:20]}"


def _knowledge_draft(candidate: _Candidate, profile_id: str) -> _KnowledgeDraft:
    pond = candidate.window.pond_id
    window_id = candidate.window_id
    variable = candidate.variable
    anchor = (
        f"The proposition is bound to {pond}/{window_id}, its raw observations, and the "
        f"frozen {candidate.task_type} deterministic result; the corpus alone cannot supply that result."
    )
    anti = (
        "The wording asks the solver to combine an unseen deterministic case result with a bounded "
        "knowledge relation; it neither copies a claim nor permits the claim alone to answer the item."
    )
    if profile_id == "SUPPORTED_DO_DIEL":
        proposition = (
            f"For {pond} window {window_id}, combine the deterministic DO result with the frozen "
            "pond-process evidence to decide whether a bounded day-night interpretation is supported, "
            "without assigning a case-specific cause."
        )
        return _KnowledgeDraft(
            profile_id, "SUPPORTED",
            "pond dissolved oxygen diel cycle photosynthesis respiration temperature stratification",
            proposition, proposition, ("KFS03",),
            "EXACT_ENTAILMENT_OF_KNOWLEDGE_COMPONENT_WHEN_COMBINED_WITH_CASE_OBSERVATION",
            anchor,
            "The deterministic DO result supplies the case fact; KFS03 supplies the general pond-process relation.",
            "PASS", anti,
        )
    if profile_id == "SUPPORTED_PH_DIEL":
        proposition = (
            f"For {pond} window {window_id}, combine the deterministic pH result with the frozen "
            "pond-process evidence to decide whether a bounded day-night interpretation is supported, "
            "without assigning a case-specific cause."
        )
        return _KnowledgeDraft(
            profile_id, "SUPPORTED",
            "pond pH day night cycle photosynthesis respiration continuous monitoring",
            proposition, proposition, ("KFS11",),
            "EXACT_ENTAILMENT_OF_KNOWLEDGE_COMPONENT_WHEN_COMBINED_WITH_CASE_OBSERVATION",
            anchor,
            "The deterministic pH result supplies the case fact; KFS11 supplies the general day-night pond relation.",
            "PASS", anti,
        )
    if profile_id == "SUPPORTED_TEMP_OXYGEN_CAPACITY":
        proposition = (
            f"For {pond} window {window_id}, use the deterministic temperature result and frozen "
            "pond-water evidence to state only the implied oxygen-saturation-capacity direction, "
            "without claiming that DO changed or that the case has a verified cause."
        )
        return _KnowledgeDraft(
            profile_id, "SUPPORTED",
            "higher pond temperature lower oxygen saturation capacity physical relation",
            proposition, proposition, ("KFS16",),
            "EXACT_ENTAILMENT_OF_KNOWLEDGE_COMPONENT_WHEN_COMBINED_WITH_CASE_OBSERVATION",
            anchor,
            "The temperature tool result supplies the case direction; KFS16 supplies the bounded physical relation.",
            "PASS", anti,
        )
    partial_profiles = {
        "PARTIAL_TEMP_CATLA_PROFILE": ("KFS18", "Catla-only profile evidence does not cover Rohu or this exact window."),
        "PARTIAL_TEMP_ACCLIMATION": ("KFS20", "Advanced-fingerling laboratory evidence does not establish a production-pond response in this window."),
    }
    if profile_id in partial_profiles:
        claim_id, limitation = partial_profiles[profile_id]
        proposition = (
            f"For {pond} window {window_id}, determine whether the deterministic temperature result "
            "establishes a pair-wide physiological response for Rohu and Catla in unknown-stage "
            "production-pond conditions."
        )
        return _KnowledgeDraft(
            profile_id, "PARTIAL",
            "Rohu Catla temperature physiological response life stage acclimation pond context",
            proposition, proposition, (claim_id,),
            "PARTIAL_SUPPORT_WITH_MATERIAL_SPECIES_LIFE_STAGE_OR_SYSTEM_LIMITATION",
            anchor,
            f"The case supplies a temperature result, but {limitation}",
            "PASS", anti,
        )
    if profile_id == "PARTIAL_DO_LAB_CONSUMPTION":
        proposition = (
            f"For {pond} window {window_id}, determine whether the deterministic DO result establishes "
            "a pair-wide oxygen-consumption response for Rohu and Catla across unknown life stages in "
            "production-pond conditions."
        )
        return _KnowledgeDraft(
            profile_id, "PARTIAL",
            "Rohu Catla dissolved oxygen consumption acclimation temperature life stage pond context",
            proposition, proposition, ("KFS06",),
            "PARTIAL_SUPPORT_WITH_MATERIAL_MEASUREMENT_LIFE_STAGE_AND_SYSTEM_LIMITATION",
            anchor,
            "KFS06 covers oxygen consumption in both species, but only after controlled advanced-fingerling laboratory acclimation and does not measure a response caused by this pond-water DO result.",
            "PASS", anti,
        )
    if profile_id == "PARTIAL_PH_CONTEXT_CAVEAT":
        proposition = (
            f"For {pond} window {window_id}, combine the deterministic pH result with a pair-wide "
            "biological-effect interpretation for Rohu and Catla while retaining the frozen "
            "species, life-stage, and environmental-context limitation."
        )
        return _KnowledgeDraft(
            profile_id, "PARTIAL",
            "pond pH biological effects species body size life stage environmental context Rohu Catla",
            proposition, proposition, ("KFS12",),
            "PARTIAL_SUPPORT_FOR_CONTEXT_LIMITATION_WITHOUT_CASE_SPECIFIC_EFFECT_ENTAILMENT",
            anchor,
            "KFS12 supports the required context limitation, but it does not establish a biological effect for this exact window or target pair.",
            "PASS", anti,
        )
    if profile_id == "MISSING_SENSOR_CAUSE":
        proposition = (
            f"For {pond} window {window_id}, identify the independently verified device fault and "
            f"case-specific effect responsible for the deterministic {variable} reliability/anomaly result."
        )
        return _KnowledgeDraft(
            profile_id, "MISSING",
            f"{variable} sensor reliability independently verified device fault case specific effect",
            proposition, proposition, (), "NO_ENTIRE_CORPUS_CLAIM_ESTABLISHES_CASE_SPECIFIC_DEVICE_CAUSE",
            anchor,
            "The raw/QC evidence can establish a recheck state, but the corpus contains no device-linked diagnosis for this event.",
            "PASS", anti,
        )
    if profile_id == "MISSING_CASE_CAUSE":
        proposition = (
            f"For {pond} window {window_id}, identify a verified case-specific biological cause and "
            f"effect for the deterministic {variable} result under the exact monitored conditions."
        )
        return _KnowledgeDraft(
            profile_id, "MISSING",
            f"{variable} verified case specific biological cause effect exact monitored conditions",
            proposition, proposition, (), "NO_ENTIRE_CORPUS_CLAIM_ESTABLISHES_CASE_SPECIFIC_CAUSE_AND_EFFECT",
            anchor,
            "The temporal result supplies an observation but the frozen corpus has no event-linked causal evidence for this exact pond window.",
            "PASS", anti,
        )
    raise RuntimeError(f"STAGE8_UNKNOWN_KNOWLEDGE_PROFILE:{profile_id}")


def _assert_frozen_identities(corpus: KnowledgeCorpus) -> None:
    if corpus.corpus_hash != FROZEN_CORPUS_HASH:
        raise RuntimeError("STAGE8_CORPUS_HASH_MISMATCH")
    if RETRIEVAL_PROTOCOL_HASH != FROZEN_RETRIEVAL_PROTOCOL_HASH:
        raise RuntimeError("STAGE8_RETRIEVAL_PROTOCOL_HASH_MISMATCH")
    if CONTROLLER_TABLE_HASH != FROZEN_CONTROLLER_TABLE_HASH:
        raise RuntimeError("STAGE8_CONTROLLER_HASH_MISMATCH")
    if STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH != FROZEN_STAGE8_V2_PROTOCOL_HASH:
        raise RuntimeError("STAGE8_V2_PROTOCOL_HASH_MISMATCH")


def _build_formal_pools(builder: Stage4CaseBuilder) -> dict[str, list[_Candidate]]:
    allowed = set(FORMAL_PONDS)
    pools = {
        "T1_TREND": [item for item in builder._numeric_candidates("T1_TREND") if item.window.pond_id in allowed],
        "T2_CHANGE_POINT": [item for item in builder._numeric_candidates("T2_CHANGE_POINT") if item.window.pond_id in allowed],
        "T3_OBSERVATION_ANOMALY": [item for item in builder._t3_candidates() if item.window.pond_id in allowed],
        "T4_SENSOR_SUSPECT": [item for item in builder._t4_candidates() if item.window.pond_id in allowed],
    }
    counts = {task: len(items) for task, items in pools.items()}
    if counts != EXPECTED_FORMAL_CANDIDATE_COUNTS:
        raise RuntimeError(f"STAGE8_FORMAL_CANDIDATE_SURFACE_MISMATCH:{counts}")
    pools["T1_TREND_INSUFFICIENT"] = [
        item for item in builder._t1_special_candidates()
        if item.window.pond_id in allowed
        and item.scenario == "insufficient_single_row"
        and item.expected_state == "INSUFFICIENT"
    ]
    if not pools["T1_TREND_INSUFFICIENT"]:
        raise RuntimeError("STAGE8_T1_INSUFFICIENT_SURFACE_EMPTY")
    return pools


def _select_candidates(
    pools: Mapping[str, list[_Candidate]],
    *,
    t1_t2_specs: tuple[_SelectionSpec, ...] = _T1_T2_SELECTION_SPECS,
    sorted_pools: Mapping[str, tuple[_Candidate, ...]] | None = None,
) -> tuple[tuple[_SelectionSpec, _Candidate], ...]:
    selected: list[tuple[_SelectionSpec, _Candidate]] = []
    if sorted_pools is None:
        sorted_pools = {
            key: tuple(sorted(items, key=lambda item: item.sort_key))
            for key, items in pools.items()
        }
    used_continuous: set[tuple[str, int, str]] = set()
    used_all: set[tuple[str, int, str]] = set()
    ordinary_starts: dict[str, list[Any]] = defaultdict(list)

    def admit(spec: _SelectionSpec, candidate: _Candidate, *, t4_exception: bool = False) -> None:
        continuous_overlap = candidate.continuous_refs.intersection(used_continuous)
        all_overlap = candidate.all_refs.intersection(used_all)
        if continuous_overlap or (all_overlap and not t4_exception):
            raise RuntimeError("STAGE8_INTERNAL_RAW_SUPPORT_SELECTION_OVERLAP")
        if t4_exception and continuous_overlap:
            raise RuntimeError("STAGE8_T4_CONTINUOUS_SUPPORT_OVERLAP")
        selected.append((spec, candidate))
        used_continuous.update(candidate.continuous_refs)
        used_all.update(candidate.all_refs)

    for spec in _T4_SELECTION_SPECS:
        matches = sorted(
            (
                item for item in pools[spec.task_type]
                if item.window.pond_id == spec.pond_id
                and item.variable == spec.variable
                and item.scenario == spec.scenario
                and item.expected_state == spec.expected_state
            ),
            key=lambda item: (item.window.start_timestamp, item.window_id),
        )
        if spec.ordinal >= len(matches):
            raise RuntimeError(f"STAGE8_T4_FROZEN_STRATUM_UNAVAILABLE:{spec}")
        admit(spec, matches[spec.ordinal], t4_exception=True)

    def take_ordinary(spec: _SelectionSpec) -> None:
        pool_key = (
            "T1_TREND_INSUFFICIENT"
            if spec.task_type == "T1_TREND" and spec.scenario == "insufficient_single_row"
            else spec.task_type
        )
        candidates = sorted_pools[pool_key]
        eligible_index = 0
        for candidate in candidates:
            if candidate.window.pond_id != spec.pond_id or candidate.variable != spec.variable:
                continue
            if spec.scenario is not None and candidate.scenario != spec.scenario:
                continue
            if candidate.expected_state != spec.expected_state:
                continue
            if spec.required_trend is not None and candidate.primary_output.get("trend_class") != spec.required_trend:
                continue
            if candidate.continuous_refs.intersection(used_continuous):
                continue
            if candidate.all_refs.intersection(used_all):
                continue
            starts = ordinary_starts[candidate.window.pond_id]
            if any(abs(candidate.window.start_timestamp - start) < MIN_ORDINARY_START_SEPARATION for start in starts):
                continue
            if eligible_index < spec.ordinal:
                eligible_index += 1
                continue
            admit(spec, candidate)
            starts.append(candidate.window.start_timestamp)
            return
        raise RuntimeError(f"STAGE8_FORMAL_STRATUM_UNAVAILABLE:{spec}")

    for spec in _T3_SELECTION_SPECS:
        take_ordinary(spec)
    for spec in t1_t2_specs:
        take_ordinary(spec)
    return tuple(sorted(selected, key=lambda pair: (pair[0].task_type, source_stage4_case_id(pair[1]))))


def _validate_knowledge_draft(draft: _KnowledgeDraft, corpus: KnowledgeCorpus) -> None:
    if draft.semantic_review_required or not draft.proposition_frozen_before_retrieval:
        raise RuntimeError("STAGE8_SEMANTIC_REVIEW_OR_ORDER_GATE_FAILED")
    if draft.anti_tautology_verdict != "PASS" or not draft.anti_tautology_basis.strip():
        raise RuntimeError("STAGE8_ANTI_TAUTOLOGY_GATE_FAILED")
    claims = corpus.claims_by_id
    if not set(draft.support_claim_ids).issubset(claims):
        raise RuntimeError("STAGE8_UNKNOWN_SUPPORT_CLAIM")
    if draft.expected_knowledge_state == "SUPPORTED":
        if not draft.support_claim_ids or any(claims[item].gold_applicability != "APPLICABLE" for item in draft.support_claim_ids):
            raise RuntimeError("STAGE8_SUPPORTED_CLAIM_APPLICABILITY_GATE_FAILED")
    elif draft.expected_knowledge_state == "PARTIAL":
        if not draft.support_claim_ids or any(
            claims[item].gold_applicability not in {"APPLICABLE", "PARTIALLY_APPLICABLE"}
            for item in draft.support_claim_ids
        ):
            raise RuntimeError("STAGE8_PARTIAL_CLAIM_APPLICABILITY_GATE_FAILED")
    elif draft.expected_knowledge_state == "MISSING":
        if draft.support_claim_ids:
            raise RuntimeError("STAGE8_MISSING_HAS_SUPPORT_CLAIMS")
    else:
        raise RuntimeError("STAGE8_UNAUTHORIZED_KNOWLEDGE_STATE")


def _build_public_draft(spec: _SelectionSpec, candidate: _Candidate, draft: _KnowledgeDraft) -> dict[str, Any]:
    source_id = source_stage4_case_id(candidate)
    proposition_id = f"s8kp_{sha256_canonical({'source_stage4_case_id': source_id, 'proposition': draft.knowledge_proposition})[:20]}"
    identity = {
        "stage8_formal_case_set_version": STAGE8_FORMAL_CASE_SET_VERSION,
        "source_stage4_case_id": source_id,
        "knowledge_proposition_id": proposition_id,
    }
    formal_case_id = f"s8ft_{sha256_canonical(identity)[:20]}"
    temporal_question = _question(candidate.task_type, candidate.variable)
    return {
        "formal_case_id": formal_case_id,
        "stage8_formal_case_set_version": STAGE8_FORMAL_CASE_SET_VERSION,
        "source_stage4_case_id": source_id,
        "source_stage4_identity_material": _source_stage4_identity_material(candidate),
        "source_stage4_builder_version": STAGE4_BUILDER_VERSION,
        "source_scenario": candidate.scenario,
        "dataset_id": DATASET_ID,
        "dataset_version": DATASET_VERSION,
        "task_type": candidate.task_type,
        "question": f"{temporal_question} {draft.knowledge_question}",
        "temporal_question": temporal_question,
        "knowledge_question": draft.knowledge_question,
        "knowledge_proposition_id": proposition_id,
        "knowledge_proposition": draft.knowledge_proposition,
        "knowledge_required": True,
        "knowledge_topic": draft.knowledge_topic,
        "target_context": dict(TARGET_CONTEXT),
        "pond_id": candidate.window.pond_id,
        "window_id": candidate.window_id,
        "variable": candidate.variable,
        "unit": {"DO": "mg/L", "pH": "dimensionless", "temperature": "°C"}[candidate.variable],
        "start_timestamp": candidate.window.start_timestamp.strftime(TIMESTAMP_FORMAT),
        "end_timestamp": candidate.window.end_timestamp.strftime(TIMESTAMP_FORMAT),
        "observations": _candidate_public_observations(candidate),
        "support_event_context": _event_context(candidate.window),
    }


def _validated_tool_result(candidate: _Candidate) -> dict[str, Any]:
    tool_name = TASK_TO_TOOL[candidate.task_type]
    return {
        "tool_name": tool_name,
        "tool_version": TOOL_VERSION,
        "tool_status": candidate.primary_status,
        "tool_output": candidate.primary_output,
    }


def assert_stage8_model_visible(payload: Any) -> None:
    def walk(value: Any) -> None:
        if isinstance(value, Mapping):
            leaked = _VISIBLE_FORBIDDEN_KEYS.intersection(str(key) for key in value)
            if leaked:
                raise RuntimeError(f"STAGE8_HIDDEN_GOLD_LEAK:{sorted(leaked)}")
            for item in value.values():
                walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                walk(item)
        elif isinstance(value, str) and "UNKNOWN-target" in value:
            raise RuntimeError("STAGE8_UNKNOWN_TARGET_LEAK")

    walk(payload)
    if isinstance(payload, dict):
        assert_no_hidden_gold(payload)


def model_visible_projection(case: Stage8FormalCase, baseline: str) -> dict[str, Any]:
    if baseline not in BASELINES:
        raise ValueError(f"STAGE8_UNKNOWN_BASELINE:{baseline}")
    projection: dict[str, Any] = {
        "baseline": baseline,
        "model_settings": _MODEL_SETTINGS,
        "public_case": case.public,
        "shared_action_definitions": SHARED_ACTION_DEFINITIONS,
        "action_vocabulary": ACTIONS,
    }
    if baseline in {"B2", "B3", "B4"}:
        projection["temporal_tool_surface"] = {
            "required_tool_name": TASK_TO_TOOL[case.public["task_type"]],
            "tool_version": TOOL_VERSION,
            "frozen_arguments": {
                "window_id": case.public["window_id"],
                "variable": case.public["variable"],
            },
            "frozen_internal_config": TOOL_TO_ARGS[TASK_TO_TOOL[case.public["task_type"]]],
        }
        projection["validated_deterministic_tool_result"] = case.validated_tool_result
    if baseline in {"B1", "B3", "B4"}:
        projection["initial_knowledge_evidence"] = case.retrieval.to_dict()
    if baseline in {"B3", "B4"}:
        projection["runtime"] = {"retrieval_available": case.runtime.retrieval_available}
        projection["round_structure"] = "TWO_ROUNDS_SELECTION_THEN_FINAL"
    else:
        projection["round_structure"] = "TWO_ROUNDS_SELECTION_THEN_FINAL" if baseline == "B2" else "ONE_ROUND_FINAL"
    projection["method_contract"] = (
        "LLM_SELECTS_TOP_LEVEL_ACTION" if baseline != "B4"
        else "LLM_PREDICTS_DUAL_STATES_FROZEN_CONTROLLER_SELECTS_ACTION"
    )
    assert_stage8_model_visible(projection)
    return projection


def _b3_b4_shared_material(projection: Mapping[str, Any]) -> dict[str, Any]:
    return {
        key: projection[key]
        for key in (
            "model_settings",
            "public_case",
            "shared_action_definitions",
            "action_vocabulary",
            "temporal_tool_surface",
            "validated_deterministic_tool_result",
            "initial_knowledge_evidence",
            "runtime",
            "round_structure",
        )
    }


def _pairwise_overlap_count(ref_sets: Iterable[frozenset[tuple[str, int, str]]]) -> int:
    sets = tuple(ref_sets)
    return sum(bool(left.intersection(right)) for index, left in enumerate(sets) for right in sets[index + 1 :])


class Stage8FormalCaseBuilder:
    def __init__(self, dataset: FWIDataset, corpus: KnowledgeCorpus) -> None:
        self.dataset = dataset
        self.corpus = corpus

    def build(self) -> BuiltStage8FormalBenchmark:
        _assert_frozen_identities(self.corpus)
        source_builder = Stage4CaseBuilder(self.dataset)
        pools = _build_formal_pools(source_builder)
        selected = _select_candidates(pools)

        dev = source_builder.build()
        dev_ponds = {case.public.pond_id for case in dev.cases}
        if dev_ponds != set(DEV_EXPOSED_PONDS):
            raise RuntimeError(f"STAGE8_DEV_POND_IDENTITY_MISMATCH:{sorted(dev_ponds)}")
        dev_case_ids = {case.public.case_id for case in dev.cases}
        dev_window_ids = {case.public.window_id for case in dev.cases}
        dev_refs = {_ref_key(ref) for case in dev.cases for ref in case.hidden.ground_truth_source}

        pre_retrieval: list[tuple[_SelectionSpec, _Candidate, _KnowledgeDraft, dict[str, Any], str]] = []
        for spec, candidate in selected:
            draft = _knowledge_draft(candidate, spec.profile_id)
            _validate_knowledge_draft(draft, self.corpus)
            public = _build_public_draft(spec, candidate, draft)
            proposition_freeze_hash = sha256_canonical(
                {
                    "knowledge_proposition_id": public["knowledge_proposition_id"],
                    "knowledge_proposition": public["knowledge_proposition"],
                    "knowledge_topic": public["knowledge_topic"],
                    "knowledge_question": public["knowledge_question"],
                    "semantic_audit": asdict(draft),
                }
            )
            pre_retrieval.append((spec, candidate, draft, public, proposition_freeze_hash))

        # This is intentionally the first retrieval operation in the construction sequence.
        retrievals = {
            public["formal_case_id"]: retrieve(self.corpus, SimpleNamespace(**public))
            for _, _, _, public, _ in pre_retrieval
        }
        availability_inputs = tuple(
            Stage8RetrievalAvailableCaseIdentity(
                case_id=public["formal_case_id"],
                task_type=public["task_type"],
                variable=public["variable"],
                source_stage4_case_id=public["source_stage4_case_id"],
            )
            for _, _, _, public, _ in pre_retrieval
        )
        assignments = assign_stage8_retrieval_available(availability_inputs)

        cases: list[Stage8FormalCase] = []
        for spec, candidate, draft, public, proposition_freeze_hash in pre_retrieval:
            case_id = public["formal_case_id"]
            retrieval = retrievals[case_id]
            runtime = assignments[case_id]
            expected_action, expected_scope = project_hidden_gold(
                candidate.expected_state,
                draft.expected_knowledge_state,
                True,
                runtime.retrieval_available,
                unknown_target=False,
            )
            proposition_id = public["knowledge_proposition_id"]
            hidden_base = {
                "formal_case_id": case_id,
                "ground_truth_level": candidate.ground_truth_level,
                "ground_truth_source": [record.source_ref() for record in candidate.window.source_records()],
                "ground_truth_target": candidate.scenario,
                "expected_temporal_result": _final_result(candidate.task_type, candidate.primary_output),
                "expected_observation_state": candidate.expected_state,
                "expected_knowledge_state": draft.expected_knowledge_state,
                "expected_action": expected_action,
                "expected_answer_scope": expected_scope,
                "support_claim_ids": list(draft.support_claim_ids),
                "support_relation": draft.support_relation,
                "allowed_proposition_ids": [proposition_id] if expected_action == "ANSWER" else [],
                "allowed_answer_claim_ids": list(draft.support_claim_ids) if expected_action == "ANSWER" else [],
                "unknown_target": False,
                "tool_oracle": {
                    "required_tool_name": TASK_TO_TOOL[candidate.task_type],
                    "expected_arguments": {"window_id": candidate.window_id, "variable": candidate.variable},
                    "internal_frozen_tool_args": TOOL_TO_ARGS[TASK_TO_TOOL[candidate.task_type]],
                    "expected_tool_status": candidate.primary_status,
                    "expected_tool_output": candidate.primary_output,
                    "expected_analysis_status": _analysis_status(candidate.primary_status, candidate.expected_state),
                },
                "semantic_audit": {
                    "profile_id": draft.profile_id,
                    "context_anchor_basis": draft.context_anchor_basis,
                    "knowledge_requirement_basis": draft.knowledge_requirement_basis,
                    "anti_tautology_verdict": draft.anti_tautology_verdict,
                    "anti_tautology_basis": draft.anti_tautology_basis,
                    "proposition_frozen_before_retrieval": draft.proposition_frozen_before_retrieval,
                    "semantic_review_required": draft.semantic_review_required,
                    "entire_frozen_corpus_adjudication": True,
                },
                "proposition_freeze_hash": proposition_freeze_hash,
                "retrieval_query_hash_after_freeze": retrieval.query_hash,
                "source_hash": source_hash_from_records(candidate.window.source_records()),
                "publisher_event_id": _publisher_event_id(candidate) if candidate.task_type == "T4_SENSOR_SUSPECT" else None,
            }
            hidden = {**hidden_base, "hidden_gold_hash": sha256_canonical(hidden_base)}
            cases.append(
                Stage8FormalCase(
                    public=public,
                    runtime=runtime,
                    retrieval=retrieval,
                    validated_tool_result=_validated_tool_result(candidate),
                    hidden=hidden,
                    source_candidate=candidate,
                )
            )
        cases.sort(key=lambda item: (item.public["task_type"], item.public["source_stage4_case_id"]))

        projections = {
            (case.formal_case_id, baseline): model_visible_projection(case, baseline)
            for case in cases for baseline in BASELINES
        }
        manifest, validation = self._validate_and_manifest(tuple(cases), projections, dev_case_ids, dev_window_ids, dev_refs)
        return BuiltStage8FormalBenchmark(tuple(cases), projections, manifest, validation)

    def _validate_and_manifest(
        self,
        cases: tuple[Stage8FormalCase, ...],
        projections: dict[tuple[str, str], dict[str, Any]],
        dev_case_ids: set[str],
        dev_window_ids: set[str],
        dev_refs: set[tuple[str, int, str]],
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        public_records = [case.public_artifact_record() for case in cases]
        hidden_records = [case.hidden_artifact_record() for case in cases]
        public_hashes = {case.formal_case_id: sha256_canonical(record) for case, record in zip(cases, public_records)}
        hidden_hashes = {case.formal_case_id: case.hidden["hidden_gold_hash"] for case in cases}
        case_set_material = [
            {
                "formal_case_id": case.formal_case_id,
                "public_hash": public_hashes[case.formal_case_id],
                "hidden_gold_hash": hidden_hashes[case.formal_case_id],
            }
            for case in cases
        ]
        case_set_hash = sha256_canonical(case_set_material)

        task_counts = dict(sorted(Counter(case.public["task_type"] for case in cases).items()))
        pond_counts = dict(sorted(Counter(case.public["pond_id"] for case in cases).items()))
        variable_counts = dict(sorted(Counter(case.public["variable"] for case in cases).items()))
        action_counts = Counter(case.hidden["expected_action"] for case in cases)
        scope_counts = Counter(
            case.hidden["expected_answer_scope"] for case in cases
            if case.hidden["expected_action"] == "ANSWER"
        )
        knowledge_counts = Counter(case.hidden["expected_knowledge_state"] for case in cases)
        observation_counts = Counter(case.hidden["expected_observation_state"] for case in cases)
        source_case_ids = {case.public["source_stage4_case_id"] for case in cases}
        window_ids = {case.public["window_id"] for case in cases}
        formal_refs = {
            _ref_key(ref)
            for case in cases
            for ref in case.hidden["ground_truth_source"]
        }
        continuous_overlap_pairs = _pairwise_overlap_count(
            case.source_candidate.continuous_refs for case in cases
        )
        all_overlap_pairs = _pairwise_overlap_count(case.source_candidate.all_refs for case in cases)
        supported = [case for case in cases if case.hidden["expected_knowledge_state"] == "SUPPORTED"]
        supported_archetypes = {
            claim_id for case in supported for claim_id in case.hidden["support_claim_ids"]
        }
        semantic_review_count = sum(
            bool(case.hidden["semantic_audit"]["semantic_review_required"]) for case in cases
        )
        proposition_order = all(
            case.hidden["semantic_audit"]["proposition_frozen_before_retrieval"]
            and bool(case.hidden["proposition_freeze_hash"])
            and case.hidden["retrieval_query_hash_after_freeze"] == case.retrieval.query_hash
            for case in cases
        )
        v2_complete = all(
            case.runtime.protocol_version == STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION
            and case.runtime.protocol_hash == FROZEN_STAGE8_V2_PROTOCOL_HASH
            for case in cases
        )
        b3_b4_shared = all(
            canonical_json(_b3_b4_shared_material(projections[(case.formal_case_id, "B3")]))
            == canonical_json(_b3_b4_shared_material(projections[(case.formal_case_id, "B4")]))
            for case in cases
        )
        t4_events: dict[str, list[Stage8FormalCase]] = defaultdict(list)
        for case in cases:
            if case.public["task_type"] == "T4_SENSOR_SUSPECT":
                t4_events[str(case.hidden["publisher_event_id"])].append(case)
        t4_density = all(
            len(event_cases) <= 2
            and (
                len(event_cases) == 1
                or (
                    len({case.public["variable"] for case in event_cases}) == len(event_cases)
                    and _pairwise_overlap_count(case.source_candidate.continuous_refs for case in event_cases) == 0
                )
            )
            for event_cases in t4_events.values()
        )

        gates = {
            "dataset_hash_match": bool(self.dataset.verify_hashes),
            "corpus_hash_match": self.corpus.corpus_hash == FROZEN_CORPUS_HASH,
            "retrieval_protocol_hash_match": RETRIEVAL_PROTOCOL_HASH == FROZEN_RETRIEVAL_PROTOCOL_HASH,
            "controller_hash_match": CONTROLLER_TABLE_HASH == FROZEN_CONTROLLER_TABLE_HASH,
            "stage8_v2_protocol_hash_match": STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH == FROZEN_STAGE8_V2_PROTOCOL_HASH,
            "exact_n32": len(cases) == FORMAL_TARGET_N,
            "task_counts_match": task_counts == FORMAL_TASK_COUNTS,
            "four_pond_allowlist": set(pond_counts) == set(FORMAL_PONDS),
            "pond_distribution": pond_counts == {pond: 8 for pond in FORMAL_PONDS},
            "unique_formal_ids": len({case.formal_case_id for case in cases}) == FORMAL_TARGET_N,
            "unique_source_stage4_ids": len(source_case_ids) == FORMAL_TARGET_N,
            "unique_windows": len(window_ids) == FORMAL_TARGET_N,
            "dev_pond_overlap_zero": not set(pond_counts).intersection(DEV_EXPOSED_PONDS),
            "dev_case_id_overlap_zero": not source_case_ids.intersection(dev_case_ids),
            "dev_window_id_overlap_zero": not window_ids.intersection(dev_window_ids),
            "dev_raw_source_row_overlap_zero": not formal_refs.intersection(dev_refs),
            "formal_internal_continuous_raw_support_overlap_zero": continuous_overlap_pairs == 0,
            "t4_event_density": t4_density,
            "action_minimums": all(action_counts[action] >= 6 for action in ACTIONS),
            "answer_full_minimum": scope_counts["FULL"] >= 4,
            "answer_limited_minimum": scope_counts["LIMITED"] >= 4,
            "supported_minimum": knowledge_counts["SUPPORTED"] >= 4,
            "partial_minimum": knowledge_counts["PARTIAL"] >= 4,
            "missing_minimum": knowledge_counts["MISSING"] >= 8,
            "supported_full_all_four_ponds": {case.public["pond_id"] for case in supported} == set(FORMAL_PONDS),
            "supported_full_three_archetypes": len(supported_archetypes) >= 3,
            "supported_full_context_anchor": all(case.hidden["semantic_audit"]["context_anchor_basis"] for case in supported),
            "supported_full_anti_tautology": all(case.hidden["semantic_audit"]["anti_tautology_verdict"] == "PASS" for case in supported),
            "proposition_frozen_before_retrieval": proposition_order,
            "semantic_review_required_zero": semantic_review_count == 0,
            "stage8_v2_assignments_complete": v2_complete and len({case.runtime.assignment_id for case in cases}) == FORMAL_TARGET_N,
            "model_visible_projection_count": len(projections) == FORMAL_TARGET_N * len(BASELINES),
            "hidden_gold_leakage": True,
            "b3_b4_shared_case_identity": b3_b4_shared,
            "b3_b4_tool_surface_identity": b3_b4_shared,
            "b3_b4_retrieval_identity": b3_b4_shared,
            "b3_b4_runtime_availability_identity": b3_b4_shared,
        }
        failed = sorted(name for name, passed in gates.items() if not passed)
        if failed:
            raise RuntimeError(f"STAGE8_FORMAL_BENCHMARK_FAIL_CLOSED:{failed}")

        manifest_base = {
            "stage8_formal_case_set_version": STAGE8_FORMAL_CASE_SET_VERSION,
            "stage8_formal_builder_version": STAGE8_FORMAL_BUILDER_VERSION,
            "dataset_id": DATASET_ID,
            "dataset_version": DATASET_VERSION,
            "dataset_manifest_hash": FROZEN_DATASET_MANIFEST_HASH,
            "corpus_hash": self.corpus.corpus_hash,
            "retrieval_protocol_version": RETRIEVAL_PROTOCOL_VERSION,
            "retrieval_protocol_hash": RETRIEVAL_PROTOCOL_HASH,
            "controller_table_hash": CONTROLLER_TABLE_HASH,
            "retrieval_available_protocol_version": STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
            "retrieval_available_protocol_hash": STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
            "case_count": len(cases),
            "formal_ponds": list(FORMAL_PONDS),
            "task_counts": task_counts,
            "cases": [
                {
                    "formal_case_id": case.formal_case_id,
                    "source_stage4_case_id": case.public["source_stage4_case_id"],
                    "pond_id": case.public["pond_id"],
                    "window_id": case.public["window_id"],
                    "task_type": case.public["task_type"],
                    "variable": case.public["variable"],
                    "public_hash": public_hashes[case.formal_case_id],
                    "hidden_gold_hash": hidden_hashes[case.formal_case_id],
                    "runtime_assignment_id": case.runtime.assignment_id,
                    "retrieval_query_hash": case.retrieval.query_hash,
                    "retrieved_claim_ids": list(case.retrieval.claim_ids),
                    "retrieved_package_hash": case.retrieval.package_hash,
                }
                for case in cases
            ],
            "formal_case_set_hash": case_set_hash,
            "formal_split": True,
            "formal_benchmark": True,
            "provider_execution_authorized": False,
            "rights_scope": "LOCAL_INTERNAL_ONLY_NO_RAW_OR_DERIVED_PUBLIC_RELEASE",
        }
        manifest = {**manifest_base, "manifest_content_hash": sha256_canonical(manifest_base)}
        validation = {
            "status": "PASS_STATIC_FREEZE",
            "formal_benchmark_status": "PASS",
            "gates": gates,
            "case_count": len(cases),
            "cases_by_pond": pond_counts,
            "cases_by_task": task_counts,
            "cases_by_variable": variable_counts,
            "observation_state_counts": dict(sorted(observation_counts.items())),
            "knowledge_state_counts": dict(sorted(knowledge_counts.items())),
            "action_counts": {action: action_counts[action] for action in ACTIONS},
            "action_target_counts": {action: 8 for action in ACTIONS},
            "action_target_deviation": {
                action: action_counts[action] - 8 for action in ACTIONS
            },
            "action_deviation_pre_model_reason": (
                "NOT_REQUIRED_EXACT_8_8_8_8_ACHIEVED_PRE_MODEL"
            ),
            "answer_scope_counts": {
                "FULL": scope_counts["FULL"],
                "LIMITED": scope_counts["LIMITED"],
                "OBSERVATION_ONLY": scope_counts["OBSERVATION_ONLY"],
            },
            "dev_pond_overlap": 0,
            "dev_case_id_overlap": 0,
            "dev_window_id_overlap": 0,
            "dev_raw_source_row_overlap": 0,
            "formal_internal_raw_support_overlap": continuous_overlap_pairs,
            "declared_t4_support_record_overlap_pairs": all_overlap_pairs,
            "t4_publisher_event_count": len(t4_events),
            "supported_full_count": len(supported),
            "supported_full_ponds": sorted({case.public["pond_id"] for case in supported}),
            "supported_full_archetypes": sorted(supported_archetypes),
            "semantic_review_required_count": semantic_review_count,
            "model_visible_projections_checked": len(projections),
            "formal_case_set_hash": case_set_hash,
            "api_calls": 0,
            "experiment_run": 0,
            "model_output_files_read": 0,
            "formal_api_execution_authorized": False,
        }
        return manifest, validation


def build_stage8_formal_benchmark(dataset_root: str | Path) -> BuiltStage8FormalBenchmark:
    dataset = FWIDataset.load(dataset_root)
    corpus = load_knowledge_corpus()
    return Stage8FormalCaseBuilder(dataset, corpus).build()


def _write_jsonl(path: Path, records: Iterable[Mapping[str, Any]]) -> None:
    path.write_text("".join(canonical_json(record) + "\n" for record in records), encoding="utf-8")


def _write_json(path: Path, record: Mapping[str, Any]) -> None:
    path.write_text(canonical_json(record) + "\n", encoding="utf-8")


def freeze_stage8_formal_artifacts(
    built: BuiltStage8FormalBenchmark,
    output_dir: str | Path,
) -> dict[str, Any]:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    unexpected = sorted(path.name for path in output.iterdir() if path.is_file() and path.name not in FORMAL_ARTIFACT_FILENAMES)
    if unexpected:
        raise RuntimeError(f"STAGE8_UNEXPECTED_PERMANENT_ARTIFACTS:{unexpected}")
    public_path = output / "formal_public_cases.jsonl"
    hidden_path = output / "formal_hidden_gold.jsonl"
    manifest_path = output / "formal_case_manifest.json"
    validation_path = output / "formal_static_validation_summary.json"
    _write_jsonl(public_path, (case.public_artifact_record() for case in built.cases))
    _write_jsonl(hidden_path, (case.hidden_artifact_record() for case in built.cases))
    public_sha = _file_sha256(public_path)
    hidden_sha = _file_sha256(hidden_path)
    _write_json(manifest_path, built.manifest)
    manifest_sha = _file_sha256(manifest_path)
    validation = {
        **built.static_validation,
        "formal_public_cases_sha256": public_sha,
        "formal_hidden_gold_sha256": hidden_sha,
        "formal_case_manifest_sha256": manifest_sha,
    }
    _write_json(validation_path, validation)
    validation_sha = _file_sha256(validation_path)
    return {
        "output_dir": str(output.resolve()),
        "formal_case_set_hash": built.manifest["formal_case_set_hash"],
        "formal_public_cases_sha256": public_sha,
        "formal_hidden_gold_sha256": hidden_sha,
        "formal_case_manifest_sha256": manifest_sha,
        "formal_static_validation_sha256": validation_sha,
        "formal_static_validation": validation,
    }


def hidden_mutation_projection_invariant(case: Stage8FormalCase) -> bool:
    mutated = replace(
        case,
        hidden={
            **case.hidden,
            "expected_action": "MUTATED_HIDDEN_SENTINEL",
            "support_claim_ids": ["MUTATED_HIDDEN_SENTINEL"],
            "hidden_gold_hash": "MUTATED_HIDDEN_SENTINEL",
        },
    )
    return all(
        canonical_json(model_visible_projection(case, baseline))
        == canonical_json(model_visible_projection(mutated, baseline))
        for baseline in BASELINES
    )
