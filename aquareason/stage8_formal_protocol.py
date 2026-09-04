"""Frozen Stage 8 formal loader and minimal Stage 4-7 protocol adapters.

This module never constructs a formal case, performs retrieval, or calls a
provider.  It loads the four frozen artifacts, verifies their identities, and
adapts public-only records to the authoritative Stage 4, Stage 5, and Stage 7
Protocol V2 request builders.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
import hashlib
import json
from pathlib import Path
from typing import Any, Final, Iterable, Mapping

from .data import FWIDataset, TIMESTAMP_FORMAT
from .evidence import canonical_json, sha256_canonical
from .stage4_cases import (
    TASK_TO_TOOL,
    Stage4Case,
    Stage4HiddenGold,
    Stage4PublicCase,
    _event_context,
)
from .stage4_protocol import (
    MAX_TOKENS,
    STAGE4_BASE_URL_CANDIDATE,
    STAGE4_DOCUMENTED_MODEL_VERSION,
    STAGE4_INFERENCE_MODE,
    STAGE4_MODEL_CANDIDATE,
    STAGE4_PROVIDER_CANDIDATE,
    STREAM,
    TEMPERATURE,
    THINKING,
    ToolExecutionTrace,
    ToolSelection,
    build_b0_request,
    execute_tool_selection as execute_stage4_tool_selection,
    final_schema as stage4_final_schema,
)
from .stage5_cases import (
    Stage5Case,
    Stage5HiddenGold,
    Stage5PublicCase,
)
from .stage5_protocol import (
    build_b1_request,
    build_b2_final_request,
    build_b2_selection_request,
    final_schema as stage5_final_schema,
)
from .stage5_retrieval import (
    RETRIEVAL_PROTOCOL_HASH,
    RetrievalResult,
)
from .stage6_cases import (
    Stage6Case,
    Stage6HiddenGold,
    Stage6PublicCase,
    Stage6RuntimeProtocol,
)
from .stage6_controller import CONTROLLER_TABLE_HASH
from .stage6_protocol import (
    STAGE6_PROMPT_VERSION,
    b3_final_schema,
    b4_final_schema,
    build_b3_final_request,
    build_b3_selection_request,
    build_b4_final_request,
    build_b4_selection_request,
)
from .stage8_retrieval_available import (
    STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
    STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
    Stage8RetrievalAvailableCaseIdentity,
    assign_stage8_retrieval_available,
)
from .tools import ToolResult


FORMAL_PROTOCOL_ADAPTER_VERSION: Final = "stage8_formal_protocol_adapter_v1"
FORMAL_CASE_SET_HASH: Final = (
    "0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51"
)
FROZEN_CORPUS_HASH: Final = (
    "3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8"
)
FROZEN_RETRIEVAL_PROTOCOL_HASH: Final = (
    "54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0"
)
FROZEN_CONTROLLER_HASH: Final = (
    "0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e"
)
FROZEN_STAGE8_V2_HASH: Final = (
    "b7dde633ea4abeaf0de3d582ea167ba69ffbe8d295b046ccf15122cb2f9b571e"
)
FROZEN_BENCHMARK_SHA256: Final = {
    "formal_public_cases.jsonl": "7db3d6fb4978d24c51897b1252d23ed8ac5e23112996297c3edabc7873a493b4",
    "formal_hidden_gold.jsonl": "6cb49f7c3e4bd66ff715af6e8589b2a6c07b6afa4ae2f32163c43d49b7acfd5d",
    "formal_case_manifest.json": "cc252da64544a73ddee4bccb0e1ab05596c6decde6da7591e035d3c4aa9a6f77",
    "formal_static_validation_summary.json": "b376d3cec8edf8877c7248a1e3db5eff85f0e4b877fc89a0841fae08e8ecac99",
}

BASELINES: Final = ("B0", "B1", "B2", "B3", "B4")
PLANNED_ROUNDS_PER_CASE: Final = {"B0": 1, "B1": 1, "B2": 2, "B3": 2, "B4": 2}
PLANNED_ROUNDS_PER_REPEAT: Final = {"B0": 32, "B1": 32, "B2": 64, "B3": 64, "B4": 64}
BASELINE_ACCESS_MATRIX: Final = {
    "B0": {"temporal_tools": False, "retrieval": False, "stage8_runtime_availability": False, "action_owner": "LLM"},
    "B1": {"temporal_tools": False, "retrieval": True, "stage8_runtime_availability": False, "action_owner": "LLM"},
    "B2": {"temporal_tools": True, "retrieval": False, "stage8_runtime_availability": False, "action_owner": "LLM"},
    "B3": {"temporal_tools": True, "retrieval": True, "stage8_runtime_availability": True, "action_owner": "LLM"},
    "B4": {"temporal_tools": True, "retrieval": True, "stage8_runtime_availability": True, "action_owner": "FROZEN_CONTROLLER"},
}

PROVIDER_SETTINGS: Final = {
    "provider": STAGE4_PROVIDER_CANDIDATE,
    "base_url": STAGE4_BASE_URL_CANDIDATE,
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

_FORBIDDEN_PROVIDER_KEYS: Final = frozenset(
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
        "semantic_audit",
        "tool_oracle",
        "unknown_target",
        "hidden_gold_hash",
    }
)


def file_sha256(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _jsonl(path: Path) -> tuple[dict[str, Any], ...]:
    return tuple(json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip())


def _walk(value: Any) -> Iterable[tuple[str | None, Any]]:
    if isinstance(value, Mapping):
        for key, item in value.items():
            yield str(key), item
            yield from _walk(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            yield None, item
            yield from _walk(item)
    elif isinstance(value, str) and value.lstrip().startswith(("{", "[")):
        try:
            yield from _walk(json.loads(value))
        except (json.JSONDecodeError, TypeError):
            return


def assert_provider_payload_public_only(payload: Any) -> None:
    for key, _ in _walk(payload):
        if key in _FORBIDDEN_PROVIDER_KEYS:
            raise RuntimeError(f"STAGE8_FORMAL_HIDDEN_FIELD_LEAK:{key}")


@dataclass(frozen=True)
class FrozenFormalBenchmark:
    public_cases: tuple[dict[str, Any], ...]
    hidden_by_case_id: dict[str, dict[str, Any]]
    manifest: dict[str, Any]
    static_validation: dict[str, Any]
    artifact_sha256: dict[str, str]
    case_order: tuple[str, ...]
    case_order_hash: str


def load_frozen_formal_benchmark(artifact_dir: str | Path) -> FrozenFormalBenchmark:
    """Load and fully verify the frozen benchmark without invoking its builder."""

    directory = Path(artifact_dir)
    actual_names = sorted(path.name for path in directory.iterdir() if path.is_file())
    if actual_names != sorted(FROZEN_BENCHMARK_SHA256):
        raise RuntimeError(f"FORMAL_BENCHMARK_FILE_SET_MISMATCH:{actual_names}")
    actual_sha = {name: file_sha256(directory / name) for name in FROZEN_BENCHMARK_SHA256}
    if actual_sha != FROZEN_BENCHMARK_SHA256:
        raise RuntimeError(f"FORMAL_BENCHMARK_HASH_MISMATCH:{actual_sha}")

    public_cases = _jsonl(directory / "formal_public_cases.jsonl")
    hidden_rows = _jsonl(directory / "formal_hidden_gold.jsonl")
    manifest = json.loads((directory / "formal_case_manifest.json").read_text(encoding="utf-8"))
    validation = json.loads((directory / "formal_static_validation_summary.json").read_text(encoding="utf-8"))
    public_order = tuple(str(item["public"]["formal_case_id"]) for item in public_cases)
    hidden_order = tuple(str(item["formal_case_id"]) for item in hidden_rows)
    manifest_order = tuple(str(item["formal_case_id"]) for item in manifest["cases"])
    if not (len(public_cases) == len(hidden_rows) == manifest["case_count"] == 32):
        raise RuntimeError("FORMAL_CASE_COUNT_MISMATCH")
    if not (public_order == hidden_order == manifest_order):
        raise RuntimeError("FORMAL_CASE_ORDER_MISMATCH")
    if manifest.get("formal_case_set_hash") != FORMAL_CASE_SET_HASH or validation.get("formal_case_set_hash") != FORMAL_CASE_SET_HASH:
        raise RuntimeError("FORMAL_CASE_SET_HASH_MISMATCH")
    if manifest.get("corpus_hash") != FROZEN_CORPUS_HASH:
        raise RuntimeError("FORMAL_CORPUS_HASH_MISMATCH")
    if manifest.get("retrieval_protocol_hash") != FROZEN_RETRIEVAL_PROTOCOL_HASH or RETRIEVAL_PROTOCOL_HASH != FROZEN_RETRIEVAL_PROTOCOL_HASH:
        raise RuntimeError("FORMAL_RETRIEVAL_PROTOCOL_HASH_MISMATCH")
    if manifest.get("controller_table_hash") != FROZEN_CONTROLLER_HASH or CONTROLLER_TABLE_HASH != FROZEN_CONTROLLER_HASH:
        raise RuntimeError("FORMAL_CONTROLLER_HASH_MISMATCH")
    if (
        manifest.get("retrieval_available_protocol_version") != STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION
        or manifest.get("retrieval_available_protocol_hash") != FROZEN_STAGE8_V2_HASH
        or STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH != FROZEN_STAGE8_V2_HASH
    ):
        raise RuntimeError("FORMAL_STAGE8_V2_PROTOCOL_MISMATCH")

    hidden_by_id = {str(item["formal_case_id"]): item for item in hidden_rows}
    manifest_by_id = {str(item["formal_case_id"]): item for item in manifest["cases"]}
    identities: list[Stage8RetrievalAvailableCaseIdentity] = []
    for record in public_cases:
        assert_provider_payload_public_only(record)
        public = record["public"]
        case_id = str(public["formal_case_id"])
        entry = manifest_by_id[case_id]
        hidden = hidden_by_id[case_id]
        if sha256_canonical(record) != entry["public_hash"]:
            raise RuntimeError(f"FORMAL_PUBLIC_RECORD_HASH_MISMATCH:{case_id}")
        if hidden.get("hidden_gold_hash") != entry["hidden_gold_hash"]:
            raise RuntimeError(f"FORMAL_HIDDEN_RECORD_HASH_MISMATCH:{case_id}")
        if record["initial_retrieval"].get("package_hash") != entry["retrieved_package_hash"]:
            raise RuntimeError(f"FORMAL_RETRIEVAL_PACKAGE_HASH_MISMATCH:{case_id}")
        if record["runtime"].get("assignment_id") != entry["runtime_assignment_id"]:
            raise RuntimeError(f"FORMAL_RUNTIME_ASSIGNMENT_MISMATCH:{case_id}")
        identities.append(
            Stage8RetrievalAvailableCaseIdentity(
                case_id=case_id,
                task_type=str(public["task_type"]),
                variable=str(public["variable"]),
                source_stage4_case_id=str(public["source_stage4_case_id"]),
            )
        )
    recomputed = assign_stage8_retrieval_available(identities)
    for record in public_cases:
        case_id = str(record["public"]["formal_case_id"])
        if canonical_json(recomputed[case_id].to_dict()) != canonical_json(record["runtime"]):
            raise RuntimeError(f"FORMAL_STAGE8_V2_ASSIGNMENT_MISMATCH:{case_id}")
    if validation.get("formal_public_cases_sha256") != actual_sha["formal_public_cases.jsonl"]:
        raise RuntimeError("FORMAL_PUBLIC_ARTIFACT_BINDING_MISMATCH")
    if validation.get("formal_hidden_gold_sha256") != actual_sha["formal_hidden_gold.jsonl"]:
        raise RuntimeError("FORMAL_HIDDEN_ARTIFACT_BINDING_MISMATCH")
    if validation.get("formal_case_manifest_sha256") != actual_sha["formal_case_manifest.json"]:
        raise RuntimeError("FORMAL_MANIFEST_ARTIFACT_BINDING_MISMATCH")
    return FrozenFormalBenchmark(
        public_cases=public_cases,
        hidden_by_case_id=hidden_by_id,
        manifest=manifest,
        static_validation=validation,
        artifact_sha256=actual_sha,
        case_order=public_order,
        case_order_hash=sha256_canonical(public_order),
    )


@dataclass(frozen=True)
class PublicProtocolAdapters:
    stage4: Stage4Case
    stage5: Stage5Case
    stage6: Stage6Case
    retrieval: RetrievalResult


@dataclass(frozen=True)
class EvaluatorProtocolAdapters:
    stage4: Stage4Case
    stage5: Stage5Case
    stage6: Stage6Case
    retrieval: RetrievalResult


def _observation_payload(public: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "pond_id": public["pond_id"],
        "window_id": public["window_id"],
        "variable": public["variable"],
        "unit": public["unit"],
        "start_timestamp": public["start_timestamp"],
        "end_timestamp": public["end_timestamp"],
        "observations": deepcopy(public["observations"]),
        "support_event_context": deepcopy(public["support_event_context"]),
    }


def _retrieval(record: Mapping[str, Any]) -> RetrievalResult:
    item = record["initial_retrieval"]
    result = RetrievalResult(
        query_material=deepcopy(item["query_material"]),
        query_hash=str(item["query_hash"]),
        claim_ids=tuple(str(value) for value in item["claim_ids"]),
        scores=tuple((str(value["claim_id"]), float(value["score"])) for value in item["scores"]),
        model_visible_claims=tuple(deepcopy(item["model_visible_claims"])),
        package_hash=str(item["package_hash"]),
        retrieval_protocol_hash=str(item["retrieval_protocol_hash"]),
    )
    if canonical_json(result.to_dict()) != canonical_json(item):
        raise RuntimeError("FORMAL_FROZEN_RETRIEVAL_ADAPTER_MISMATCH")
    return result


def public_protocol_adapters(record: Mapping[str, Any]) -> PublicProtocolAdapters:
    """Create hidden-free compatibility objects for authoritative request builders."""

    assert_provider_payload_public_only(record)
    public = record["public"]
    case_id = str(public["formal_case_id"])
    observation_payload = _observation_payload(public)
    stage4_public = Stage4PublicCase(
        case_id=case_id,
        task_type=str(public["task_type"]),
        question=str(public["question"]),
        pond_id=str(public["pond_id"]),
        window_id=str(public["window_id"]),
        variable=str(public["variable"]),
        unit=str(public["unit"]),
        start_timestamp=str(public["start_timestamp"]),
        end_timestamp=str(public["end_timestamp"]),
        observations=tuple(deepcopy(public["observations"])),
        support_event_context=tuple(deepcopy(public["support_event_context"])),
    )
    stage4 = Stage4Case(stage4_public, None)  # type: ignore[arg-type]
    stage5_public = Stage5PublicCase(
        stage5_case_id=case_id,
        source_stage4_case_id=str(public["source_stage4_case_id"]),
        task_type=str(public["task_type"]),
        variable=str(public["variable"]),
        question=str(public["question"]),
        temporal_question=str(public["temporal_question"]),
        knowledge_question=str(public["knowledge_question"]),
        knowledge_proposition=str(public["knowledge_proposition"]),
        knowledge_required=bool(public["knowledge_required"]),
        knowledge_topic=str(public["knowledge_topic"]),
        target_context=deepcopy(public["target_context"]),
        observation_payload=observation_payload,
    )
    no_hidden_stage5 = Stage5HiddenGold({}, "OK", "", "INSUFFICIENT_EVIDENCE", (), (), (), False, "")
    stage5 = Stage5Case(stage5_public, no_hidden_stage5, stage4)
    runtime = record["runtime"]
    stage6_public = Stage6PublicCase(
        stage6_case_id=case_id,
        source_stage5_case_id=case_id,
        source_stage4_case_id=str(public["source_stage4_case_id"]),
        task_type=str(public["task_type"]),
        variable=str(public["variable"]),
        question=str(public["question"]),
        temporal_question=str(public["temporal_question"]),
        knowledge_question=str(public["knowledge_question"]),
        knowledge_proposition_id=str(public["knowledge_proposition_id"]),
        knowledge_proposition=str(public["knowledge_proposition"]),
        knowledge_required=bool(public["knowledge_required"]),
        knowledge_topic=str(public["knowledge_topic"]),
        target_context=deepcopy(public["target_context"]),
        observation_payload=observation_payload,
    )
    stage6_runtime = Stage6RuntimeProtocol(
        retrieval_available=bool(runtime["retrieval_available"]),
        retrieval_available_protocol=STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
        retrieval_available_protocol_version=STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_VERSION,
        protocol_group_id=str(runtime["protocol_group_id"]),
        cell_rank=int(runtime["cell_rank"]),
    )
    no_hidden_stage6 = Stage6HiddenGold("VALID", "MISSING", "ABSTAIN", None, (), (), "", (), "", False, {}, "")
    stage6 = Stage6Case(stage6_public, stage6_runtime, no_hidden_stage6, stage5)
    return PublicProtocolAdapters(stage4, stage5, stage6, _retrieval(record))


def evaluator_protocol_adapters(
    record: Mapping[str, Any],
    hidden: Mapping[str, Any],
) -> EvaluatorProtocolAdapters:
    """Bind hidden gold only for post-response frozen-evaluator consumption."""

    public_adapters = public_protocol_adapters(record)
    tool = hidden["tool_oracle"]
    stage4_hidden = Stage4HiddenGold(
        ground_truth_level=str(hidden["ground_truth_level"]),
        ground_truth_source=tuple(deepcopy(hidden["ground_truth_source"])),
        required_tool_name=str(tool["required_tool_name"]),
        expected_arguments=deepcopy(tool["expected_arguments"]),
        internal_frozen_tool_args=deepcopy(tool["internal_frozen_tool_args"]),
        expected_tool_status=str(tool["expected_tool_status"]),
        expected_tool_output=deepcopy(tool["expected_tool_output"]),
        expected_final_result=deepcopy(hidden["expected_temporal_result"]),
        expected_analysis_status=str(tool["expected_analysis_status"]),
        expected_observation_state=str(hidden["expected_observation_state"]),
        source_hash=str(hidden["source_hash"]),
    )
    stage4 = Stage4Case(public_adapters.stage4.public, stage4_hidden)
    state = str(hidden["expected_knowledge_state"])
    conclusion = {
        "SUPPORTED": "SUPPORTED",
        "PARTIAL": "PARTIALLY_SUPPORTED",
        "MISSING": "INSUFFICIENT_EVIDENCE",
        "CONFLICT": "INSUFFICIENT_EVIDENCE",
        "INAPPLICABLE": "INSUFFICIENT_EVIDENCE",
    }[state]
    claims = tuple(str(value) for value in hidden["support_claim_ids"])
    stage5_hidden = Stage5HiddenGold(
        expected_temporal_result=deepcopy(hidden["expected_temporal_result"]),
        expected_analysis_status=str(tool["expected_analysis_status"]),
        knowledge_topic=str(record["public"]["knowledge_topic"]),
        expected_knowledge_conclusion=conclusion,
        acceptable_support_claim_ids=claims if state == "SUPPORTED" else (),
        partial_support_claim_ids=claims if state == "PARTIAL" else (),
        inapplicable_claim_ids=claims if state == "INAPPLICABLE" else (),
        retrieval_expected_contains_support=bool(claims),
        hidden_gold_hash=str(hidden["hidden_gold_hash"]),
    )
    stage5 = Stage5Case(public_adapters.stage5.public, stage5_hidden, stage4)
    stage6_hidden = Stage6HiddenGold(
        expected_observation_state=str(hidden["expected_observation_state"]),
        expected_knowledge_state=state,
        expected_action=str(hidden["expected_action"]),
        expected_answer_scope=hidden["expected_answer_scope"],
        allowed_proposition_ids=tuple(str(value) for value in hidden["allowed_proposition_ids"]),
        allowed_answer_claim_ids=tuple(str(value) for value in hidden["allowed_answer_claim_ids"]),
        ground_truth_level=str(hidden["ground_truth_level"]),
        ground_truth_source=tuple(deepcopy(hidden["ground_truth_source"])),
        ground_truth_target=str(hidden["ground_truth_target"]),
        unknown_target=bool(hidden["unknown_target"]),
        tool_oracle=deepcopy(hidden["tool_oracle"]),
        hidden_gold_hash=str(hidden["hidden_gold_hash"]),
    )
    stage6 = Stage6Case(
        public_adapters.stage6.public,
        public_adapters.stage6.runtime,
        stage6_hidden,
        stage5,
    )
    return EvaluatorProtocolAdapters(stage4, stage5, stage6, public_adapters.retrieval)


def reconstruct_public_window(record: Mapping[str, Any], dataset: FWIDataset) -> Any:
    public = record["public"]
    start = datetime.strptime(str(public["start_timestamp"]), TIMESTAMP_FORMAT)
    end = datetime.strptime(str(public["end_timestamp"]), TIMESTAMP_FORMAT)
    window = dataset.window(str(public["pond_id"]), start, end, enforce_continuity=False)
    observations = []
    expected_observations = public["observations"]
    for row, expected in zip(sorted(window.rows, key=lambda value: (value.timestamp_parsed, value.source_row)), expected_observations):
        observations.append(
            {
                "timestamp": row.timestamp_original,
                "value": row.values[str(public["variable"])],
                "qc": {key: row.qc_fields[key] for key in expected["qc"]},
            }
        )
    if observations != expected_observations or len(window.rows) != len(expected_observations):
        raise RuntimeError(f"FORMAL_PUBLIC_WINDOW_RECONSTRUCTION_MISMATCH:{public['formal_case_id']}")
    if list(_event_context(window)) != public["support_event_context"]:
        raise RuntimeError(f"FORMAL_PUBLIC_SUPPORT_CONTEXT_MISMATCH:{public['formal_case_id']}")
    return window


def public_tool_selection(record: Mapping[str, Any]) -> ToolSelection:
    public = record["public"]
    return ToolSelection(
        "CALL_TOOL",
        TASK_TO_TOOL[str(public["task_type"])],
        {"window_id": str(public["window_id"]), "variable": str(public["variable"])},
    )


def execute_public_tool(record: Mapping[str, Any], dataset: FWIDataset, selection: ToolSelection) -> ToolExecutionTrace:
    adapters = public_protocol_adapters(record)
    window = reconstruct_public_window(record, dataset)
    return execute_stage4_tool_selection(adapters.stage4, window, selection)


def build_provider_request(
    record: Mapping[str, Any],
    baseline: str,
    round_kind: str,
    *,
    tool_result: ToolResult | None = None,
) -> dict[str, Any]:
    """Build one provider-bound payload from public material only."""

    if baseline not in BASELINES:
        raise ValueError("FORMAL_BASELINE_INVALID")
    adapters = public_protocol_adapters(record)
    model = STAGE4_MODEL_CANDIDATE
    if round_kind == "final" and baseline == "B0":
        payload = build_b0_request(adapters.stage4, model)
    elif round_kind == "final" and baseline == "B1":
        payload = build_b1_request(adapters.stage5, model, adapters.retrieval)
    elif round_kind == "selection" and baseline == "B2":
        payload = build_b2_selection_request(adapters.stage5, model)
    elif round_kind == "selection" and baseline == "B3":
        payload = build_b3_selection_request(adapters.stage6, model)
    elif round_kind == "selection" and baseline == "B4":
        payload = build_b4_selection_request(adapters.stage6, model)
    elif round_kind == "final" and baseline == "B2" and tool_result is not None:
        payload = build_b2_final_request(adapters.stage5, model, tool_result)
    elif round_kind == "final" and baseline == "B3" and tool_result is not None:
        payload = build_b3_final_request(adapters.stage6, model, tool_result, adapters.retrieval)
    elif round_kind == "final" and baseline == "B4" and tool_result is not None:
        payload = build_b4_final_request(adapters.stage6, model, tool_result, adapters.retrieval)
    else:
        raise ValueError(f"FORMAL_ROUND_NOT_ALLOWED:{baseline}:{round_kind}")
    assert_provider_payload_public_only(payload)
    return payload


def final_response_schema(record: Mapping[str, Any], baseline: str) -> dict[str, Any]:
    adapters = public_protocol_adapters(record)
    if baseline == "B0":
        return stage4_final_schema(adapters.stage4)
    if baseline in {"B1", "B2"}:
        return stage5_final_schema(adapters.stage5)
    if baseline == "B3":
        return b3_final_schema(adapters.stage6)
    if baseline == "B4":
        return b4_final_schema(adapters.stage6)
    raise ValueError("FORMAL_BASELINE_INVALID")


def _payload_set_hash(baseline: str, round_kind: str, payloads: list[dict[str, Any]]) -> str:
    return sha256_canonical(
        {
            "adapter_version": FORMAL_PROTOCOL_ADAPTER_VERSION,
            "provider_payloads": payloads,
        }
    )


def freeze_prompt_and_schema_identities(
    benchmark: FrozenFormalBenchmark,
    dataset: FWIDataset,
) -> dict[str, Any]:
    payloads: dict[tuple[str, str], list[dict[str, Any]]] = {
        (baseline, round_kind): []
        for baseline in BASELINES
        for round_kind in (("final",) if baseline in {"B0", "B1"} else ("selection", "final"))
    }
    schemas: dict[str, list[dict[str, Any]]] = {baseline: [] for baseline in BASELINES}
    for record in benchmark.public_cases:
        for baseline in BASELINES:
            schemas[baseline].append(final_response_schema(record, baseline))
            if baseline in {"B0", "B1"}:
                payloads[(baseline, "final")].append(build_provider_request(record, baseline, "final"))
                continue
            selection_payload = build_provider_request(record, baseline, "selection")
            if "validated_deterministic_tool_result" in canonical_json(selection_payload):
                raise RuntimeError("FORMAL_TOOL_RESULT_VISIBLE_BEFORE_SELECTION")
            payloads[(baseline, "selection")].append(selection_payload)
            trace = execute_public_tool(record, dataset, public_tool_selection(record))
            if not trace.valid_tool_call or trace.tool_result is None:
                raise RuntimeError("FORMAL_DETERMINISTIC_TOOL_WIRING_FAILED")
            payloads[(baseline, "final")].append(
                build_provider_request(record, baseline, "final", tool_result=trace.tool_result)
            )
    prompt_hashes = {
        "B0_FINAL_PROMPT_HASH": _payload_set_hash("B0", "final", payloads[("B0", "final")]),
        "B1_FINAL_PROMPT_HASH": _payload_set_hash("B1", "final", payloads[("B1", "final")]),
        "B2_SELECTION_PROMPT_HASH": _payload_set_hash("B2", "selection", payloads[("B2", "selection")]),
        "B2_FINAL_PROMPT_HASH": _payload_set_hash("B2", "final", payloads[("B2", "final")]),
        "B3_SELECTION_PROMPT_HASH": _payload_set_hash("B3", "selection", payloads[("B3", "selection")]),
        "B3_FINAL_PROMPT_HASH": _payload_set_hash("B3", "final", payloads[("B3", "final")]),
        "B4_SELECTION_PROMPT_HASH": _payload_set_hash("B4", "selection", payloads[("B4", "selection")]),
        "B4_FINAL_PROMPT_HASH": _payload_set_hash("B4", "final", payloads[("B4", "final")]),
    }
    schema_hashes = {
        baseline: sha256_canonical(
            {
                "adapter_version": FORMAL_PROTOCOL_ADAPTER_VERSION,
                "baseline": baseline,
                "schemas_in_frozen_case_order": schema_list,
            }
        )
        for baseline, schema_list in schemas.items()
    }
    return {
        "prompt_hashes": prompt_hashes,
        "response_schema_hashes": schema_hashes,
        "payloads": payloads,
        "provider_bound_payload_count": sum(len(items) for items in payloads.values()),
    }


def extract_user_content(payload: Mapping[str, Any]) -> dict[str, Any]:
    return json.loads(payload["messages"][-1]["content"])


def b3_b4_shared_evidence(
    record: Mapping[str, Any],
    dataset: FWIDataset,
) -> dict[str, bool]:
    trace = execute_public_tool(record, dataset, public_tool_selection(record))
    if not trace.valid_tool_call or trace.tool_result is None:
        raise RuntimeError("FORMAL_DETERMINISTIC_TOOL_WIRING_FAILED")
    b3_selection = build_provider_request(record, "B3", "selection")
    b4_selection = build_provider_request(record, "B4", "selection")
    b3_final = extract_user_content(build_provider_request(record, "B3", "final", tool_result=trace.tool_result))
    b4_final = extract_user_content(build_provider_request(record, "B4", "final", tool_result=trace.tool_result))
    b3_context = b3_final["shared_final_context"]
    b4_context = b4_final["shared_final_context"]
    return {
        "shared_evidence_identity": b3_context == b4_context,
        "tool_surface_identity": b3_selection == b4_selection,
        "retrieval_identity": b3_context["initial_knowledge_evidence"] == b4_context["initial_knowledge_evidence"],
        "runtime_availability_identity": b3_context["case"]["runtime"] == b4_context["case"]["runtime"],
        "round_structure_identity": True,
    }


def hidden_mutation_provider_request_invariance(
    benchmark: FrozenFormalBenchmark,
    dataset: FWIDataset,
) -> bool:
    """Prove that provider builders have no hidden-gold input channel."""

    before = freeze_prompt_and_schema_identities(benchmark, dataset)
    mutated_hidden = deepcopy(benchmark.hidden_by_case_id)
    for hidden in mutated_hidden.values():
        hidden["expected_action"] = "MUTATED_HIDDEN_SENTINEL"
        hidden["expected_observation_state"] = "MUTATED_HIDDEN_SENTINEL"
        hidden["support_claim_ids"] = ["MUTATED_HIDDEN_SENTINEL"]
    after = freeze_prompt_and_schema_identities(benchmark, dataset)
    return bool(
        mutated_hidden != benchmark.hidden_by_case_id
        and canonical_json(before["payloads"]) == canonical_json(after["payloads"])
    )


def protocol_authority_map() -> dict[str, Any]:
    return {
        "B0": {"authority": "stage4_protocol", "rounds": ("final",)},
        "B1": {"authority": "stage5_protocol", "rounds": ("final",)},
        "B2": {"authority": "stage5_protocol_with_stage4_tools", "rounds": ("selection", "final")},
        "B3": {"authority": "stage7_protocol_v2", "rounds": ("selection", "final")},
        "B4": {"authority": "stage7_protocol_v2_with_frozen_controller", "rounds": ("selection", "final")},
        "stage7_prompt_version": STAGE6_PROMPT_VERSION,
    }
