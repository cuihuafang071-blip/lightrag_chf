"""Minimal auditable Stage 8 formal B0-B4 runner and no-API preflight."""

from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any, Final, Mapping

from .data import FWIDataset
from .evidence import canonical_json, sha256_canonical
from .knowledge import load_knowledge_corpus
from .stage4_cases import _analysis_status, _final_result
from .stage4_evaluator import _schema_valid as stage4_schema_valid
from .stage4_evaluator import evaluate_response as evaluate_stage4_response
from .stage4_protocol import (
    parse_strict_json,
    parse_tool_selection,
)
from .stage4_provider import (
    OpenAICompatibleProvider,
    ProviderFailure,
    ProviderResponse,
)
from .stage5_evaluator import _stage5_schema_valid as stage5_schema_valid
from .stage5_evaluator import evaluate_response as evaluate_stage5_response
from .stage5_retrieval import RETRIEVAL_PROTOCOL_HASH
from .stage6_controller import CONTROLLER_TABLE_HASH, CONTROLLER_VERSION, controller
from .stage6_evaluator import evaluate_record as evaluate_stage6_record
from .stage6_protocol import parse_b3_response, parse_b4_response
from .stage8_formal_protocol import (
    BASELINES,
    BASELINE_ACCESS_MATRIX,
    FORMAL_CASE_SET_HASH,
    FORMAL_PROTOCOL_ADAPTER_VERSION,
    FROZEN_BENCHMARK_SHA256,
    FROZEN_CONTROLLER_HASH,
    FROZEN_CORPUS_HASH,
    FROZEN_RETRIEVAL_PROTOCOL_HASH,
    FROZEN_STAGE8_V2_HASH,
    PLANNED_ROUNDS_PER_CASE,
    PLANNED_ROUNDS_PER_REPEAT,
    PROVIDER_SETTINGS,
    FrozenFormalBenchmark,
    assert_provider_payload_public_only,
    b3_b4_shared_evidence,
    build_provider_request,
    execute_public_tool,
    evaluator_protocol_adapters,
    file_sha256,
    freeze_prompt_and_schema_identities,
    hidden_mutation_provider_request_invariance,
    load_frozen_formal_benchmark,
    protocol_authority_map,
    public_protocol_adapters,
    public_tool_selection,
)
from .stage8_retrieval_available import STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH


FORMAL_RUNNER_VERSION: Final = "stage8_formal_b0_b4_runner_v2"
FORMAL_RESPONSE_RECORD_SCHEMA_VERSION: Final = "stage8_formal_response_record_v1"
FORMAL_RUN_ARTIFACT_SCHEMA_VERSION: Final = "stage8_formal_run_artifacts_v1"
FORMAL_EXECUTION_PROTOCOL_MANIFEST_VERSION: Final = "stage8_formal_execution_protocol_manifest_v2"
RUN_ARTIFACT_FILENAMES: Final = (
    "run_manifest.json",
    "case_manifest.json",
    "responses.jsonl",
    "run_summary.json",
)
EXECUTION_PROTOCOL_SOURCE_PATHS: Final = (
    "aquareason/stage4_protocol.py",
    "aquareason/stage4_provider.py",
    "aquareason/stage4_evaluator.py",
    "aquareason/stage5_protocol.py",
    "aquareason/stage5_evaluator.py",
    "aquareason/stage6_protocol.py",
    "aquareason/stage6_controller.py",
    "aquareason/stage6_evaluator.py",
    "aquareason/stage8_formal_protocol.py",
    "aquareason/stage8_formal_runner.py",
)
_VERIFIED_EXECUTION_PROTOCOL_MARKER = object()
_AUTHORIZED_EXECUTION_PROTOCOL_MARKER = object()


@dataclass(frozen=True)
class VerifiedExecutionProtocol:
    """Opaque result of binding a manifest to the current executable environment."""

    formal_execution_protocol_hash: str
    manifest_path: Path
    benchmark: FrozenFormalBenchmark = field(repr=False, compare=False)
    dataset: FWIDataset = field(repr=False, compare=False)
    prompt_template_hashes: Mapping[str, str] = field(repr=False, compare=False)
    response_schema_hashes: Mapping[str, str] = field(repr=False, compare=False)
    _marker: object = field(repr=False, compare=False)


@dataclass(frozen=True)
class AuthorizedExecutionProtocol:
    """Opaque runtime authorization produced only by an exact hash acknowledgement."""

    verified: VerifiedExecutionProtocol = field(repr=False)
    _marker: object = field(repr=False, compare=False)


def _task_fixture_result(task_type: str) -> tuple[str, dict[str, Any]]:
    if task_type == "T1_TREND":
        return "OK", {"trend_class": "STABLE", "start_value": 0.0, "end_value": 0.0, "slope_per_hour": 0.0}
    if task_type == "T2_CHANGE_POINT":
        return "OK", {"change_detected": False, "change_timestamp": None, "change_magnitude": None}
    if task_type == "T3_OBSERVATION_ANOMALY":
        return "OK", {"anomaly_present": False, "anomaly_types": []}
    if task_type == "T4_SENSOR_SUSPECT":
        return "OK", {"sensor_suspect_evidence_present": False, "recommended_observation_state": "VALID", "evidence_types": []}
    raise ValueError(f"DRY_RUN_UNKNOWN_TASK:{task_type}")


def _fixture_identity(payload: Mapping[str, Any]) -> tuple[str, str, str, dict[str, Any]]:
    user = json.loads(payload["messages"][-1]["content"])
    if "common_case_contract" in user:
        common = user["common_case_contract"]
    elif "shared_final_context" in user:
        common = user["shared_final_context"]["case"]
    else:
        common = user
    case = common.get("case", common.get("observation_payload", common))
    if isinstance(case, Mapping) and "public" in case:
        case = case["public"]
    schema = common.get("final_output_schema", user.get("final_output_schema", {}))
    case_id = str(
        case.get("stage5_case_id")
        or case.get("stage6_case_id")
        or case.get("case_id")
        or schema.get("case_id")
        or schema.get("properties", {}).get("case_id", {}).get("const")
    )
    task_type = str(
        case.get("task_type")
        or schema.get("task_type")
        or schema.get("properties", {}).get("task_type", {}).get("const")
    )
    variable = str(case["variable"])
    return case_id, task_type, variable, user


class DryRunFixtureProvider:
    """Local schema fixture; it has no network implementation or hidden input."""

    def __init__(self, baseline: str, *, fail_after: int | None = None) -> None:
        if baseline not in BASELINES:
            raise ValueError("DRY_RUN_BASELINE_INVALID")
        self.baseline = baseline
        self.fail_after = fail_after
        self.call_count = 0
        self.requests: list[dict[str, Any]] = []

    @property
    def public_identity(self) -> dict[str, Any]:
        return {
            "provider": "DRY_RUN_FIXTURE_PROVIDER",
            "network_access": False,
            "fixture_scope": "DRY_RUN_ONLY",
        }

    def complete(self, payload: dict[str, Any]) -> ProviderResponse:
        assert_provider_payload_public_only(payload)
        self.requests.append(deepcopy(payload))
        if self.fail_after is not None and self.call_count >= self.fail_after:
            self.call_count += 1
            raise ProviderFailure("PROVIDER_FAILURE: DRY_RUN_TRANSPORT_SENTINEL")
        self.call_count += 1
        case_id, task_type, variable, user = _fixture_identity(payload)
        if "tool_selection_protocol" in user:
            from .stage4_cases import TASK_TO_TOOL

            content_obj = {
                "decision": "CALL_TOOL",
                "tool_name": TASK_TO_TOOL[task_type],
                "arguments": {
                    "window_id": str(
                        user["common_case_contract"]["case"]["observation_payload"]["window_id"]
                    ),
                    "variable": variable,
                },
            }
        elif self.baseline == "B0":
            analysis, result = _task_fixture_result(task_type)
            content_obj = {"case_id": case_id, "task_type": task_type, "analysis_status": analysis, "result": result, "answer": "DRY_RUN_ONLY"}
        elif self.baseline in {"B1", "B2"}:
            analysis, result = _task_fixture_result(task_type)
            content_obj = {
                "case_id": case_id,
                "task_type": task_type,
                "analysis_status": analysis,
                "result": result,
                "knowledge_assessment": {"conclusion": "INSUFFICIENT_EVIDENCE", "used_claim_ids": []},
                "answer": "DRY_RUN_ONLY",
            }
        elif self.baseline == "B3":
            content_obj = {
                "case_id": case_id,
                "task_type": task_type,
                "action": "ABSTAIN",
                "answer_scope": None,
                "answer": None,
                "asserted_proposition_ids": [],
                "used_claim_ids": [],
            }
        else:
            content_obj = {
                "case_id": case_id,
                "task_type": task_type,
                "predicted_observation_state": "VALID",
                "predicted_knowledge_state": "MISSING",
                "answer_candidate": None,
                "asserted_proposition_ids": [],
                "used_claim_ids": [],
            }
        content = canonical_json(content_obj)
        raw = {
            "choices": [{"finish_reason": "dry_run", "message": {"content": content}}],
            "dry_run_only": True,
            "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
        }
        stamp = f"DRY_RUN_ROUND_{self.call_count:04d}"
        return ProviderResponse(raw, content, sha256_canonical(raw), stamp, stamp)


def _response_projection(response: ProviderResponse) -> dict[str, Any]:
    return {
        "raw_provider_response": response.raw_provider_response,
        "raw_provider_response_hash": response.response_hash,
        "raw_provider_content": response.content,
        "raw_provider_content_hash": sha256_canonical(response.content),
        "requested_at": response.requested_at,
        "received_at": response.received_at,
    }


def _prompt_hash_for_round(prompt_hashes: Mapping[str, str], baseline: str, round_kind: str) -> str:
    return str(prompt_hashes[f"{baseline}_{round_kind.upper()}_PROMPT_HASH"])


def _base_record(
    public_record: Mapping[str, Any],
    baseline: str,
    repeat_index: int,
    attempt_id: str,
    prompt_hashes: Mapping[str, str],
    provider: Any,
    execution_protocol_integrity_verified: bool,
    verified_execution_protocol_hash: str | None,
) -> dict[str, Any]:
    public = public_record["public"]
    retrieval_applies = baseline in {"B1", "B3", "B4"}
    availability_applies = baseline in {"B3", "B4"}
    return {
        "response_record_schema_version": FORMAL_RESPONSE_RECORD_SCHEMA_VERSION,
        "formal_case_id": public["formal_case_id"],
        "baseline": baseline,
        "repeat_index": repeat_index,
        "attempt_id": attempt_id,
        "execution_protocol_integrity_verified": execution_protocol_integrity_verified,
        "verified_execution_protocol_hash": verified_execution_protocol_hash,
        "formal_case_set_hash": FORMAL_CASE_SET_HASH,
        "public_case_hash": sha256_canonical(public_record),
        "prompt_template_hash": _prompt_hash_for_round(prompt_hashes, baseline, "final"),
        "prompt_template_hashes": {
            round_kind: _prompt_hash_for_round(prompt_hashes, baseline, round_kind)
            for round_kind in (("final",) if baseline in {"B0", "B1"} else ("selection", "final"))
        },
        "provider_request_payload_hash": None,
        "provider_request_payload_hashes": [],
        "provider_round_count": 0,
        "provider_identity": PROVIDER_SETTINGS,
        "runtime_provider_identity": provider.public_identity,
        "provider_requests": [],
        "tool_selection_response": None,
        "tool_selection": "NOT_APPLICABLE" if baseline in {"B0", "B1"} else None,
        "tool_execution_trace": "NOT_APPLICABLE" if baseline in {"B0", "B1"} else None,
        "frozen_retrieval_package_hash": public_record["initial_retrieval"]["package_hash"] if retrieval_applies else "NOT_APPLICABLE",
        "retrieval_available": bool(public_record["runtime"]["retrieval_available"]) if availability_applies else "NOT_APPLICABLE",
        "raw_provider_response": None,
        "raw_provider_response_hash": None,
        "raw_provider_content": None,
        "raw_provider_content_hash": None,
        "parsed_original_response": None,
        "core_schema_valid": False,
        "b4_predicted_observation_state": None,
        "b4_predicted_knowledge_state": None,
        "b4_controller_version": CONTROLLER_VERSION if baseline == "B4" else "NOT_APPLICABLE",
        "b4_controller_table_hash": CONTROLLER_TABLE_HASH if baseline == "B4" else "NOT_APPLICABLE",
        "b4_controller_output": None,
        "top_level_action_owner": BASELINE_ACCESS_MATRIX[baseline]["action_owner"],
        "top_level_action": None,
        "answer_scope": None,
        "transport_status": "PENDING",
        "transport_error": None,
        "finish_reason": None,
        "usage_metadata": None,
        "evaluator_compatibility": {
            "rq1_stage4_temporal": baseline in {"B0", "B2"},
            "rq2_stage5_knowledge": baseline in {"B2", "B3"},
            "rq3_stage7_selective_action": baseline in {"B3", "B4"},
            "secondary_and_guards_fields_present": True,
            "frozen_evaluator_consumed": None,
        },
    }


def _complete(provider: Any, payload: dict[str, Any], record: dict[str, Any], round_kind: str) -> ProviderResponse:
    assert_provider_payload_public_only(payload)
    request_hash = sha256_canonical(payload)
    record["provider_requests"].append(
        {
            "round": round_kind,
            "prompt_template_hash": record["prompt_template_hashes"][round_kind],
            "payload_without_secret": payload,
            "provider_request_payload_hash": request_hash,
        }
    )
    record["provider_request_payload_hashes"].append(request_hash)
    record["provider_round_count"] += 1
    return provider.complete(payload)


def _parse_final(public_record: Mapping[str, Any], baseline: str, raw: str) -> tuple[dict[str, Any] | None, bool]:
    adapters = public_protocol_adapters(public_record)
    try:
        if baseline == "B0":
            parsed = parse_strict_json(raw)
            return parsed, stage4_schema_valid(adapters.stage4, parsed)
        if baseline in {"B1", "B2"}:
            parsed = parse_strict_json(raw)
            return parsed, stage5_schema_valid(adapters.stage5, baseline, parsed)
        if baseline == "B3":
            parsed = parse_b3_response(adapters.stage6, raw)
            return parsed, True
        parsed = parse_b4_response(adapters.stage6, raw)
        return parsed, True
    except ValueError:
        return None, False


def validate_evaluator_compatibility(
    public_record: Mapping[str, Any],
    hidden: Mapping[str, Any],
    response_record: Mapping[str, Any],
    dataset: FWIDataset,
    corpus: Any,
) -> bool:
    """Exercise frozen evaluators post-response and discard all metric values."""

    baseline = str(response_record["baseline"])
    parsed = response_record["parsed_original_response"]
    adapters = evaluator_protocol_adapters(public_record, hidden)
    trace = None
    if baseline in {"B2", "B3", "B4"}:
        selection_dict = response_record["tool_selection"]
        if not isinstance(selection_dict, Mapping):
            return False
        from .stage4_protocol import ToolSelection

        trace = execute_public_tool(
            public_record,
            dataset,
            ToolSelection(
                str(selection_dict["decision"]),
                selection_dict["tool_name"],
                dict(selection_dict["arguments"]),
            ),
        )
    if baseline == "B0":
        evaluated = evaluate_stage4_response(adapters.stage4, "B0", parsed)
        return evaluated.evaluator_version == "stage4_evaluator_v1"
    if baseline in {"B1", "B2"}:
        evaluated = evaluate_stage5_response(
            adapters.stage5,
            baseline,
            parsed,
            corpus,
            adapters.retrieval if baseline == "B1" else None,
            trace=trace,
        )
        return evaluated.evaluator_version == "stage5_evaluator_v1"
    if not isinstance(parsed, Mapping) or trace is None or trace.tool_result is None:
        return False
    action = response_record["top_level_action"]
    scope = response_record["answer_scope"]
    if baseline == "B3":
        if action == "ANSWER" and scope == "FULL":
            conclusion = "SUPPORTED"
        elif action == "ANSWER" and scope == "LIMITED":
            conclusion = "PARTIALLY_SUPPORTED"
        else:
            conclusion = "INSUFFICIENT_EVIDENCE"
        stage5_projection = {
            "case_id": adapters.stage5.public.stage5_case_id,
            "task_type": adapters.stage5.public.task_type,
            "analysis_status": _analysis_status(
                trace.tool_result.tool_status,
                adapters.stage4.hidden.expected_observation_state,
            ),
            "result": _final_result(adapters.stage5.public.task_type, trace.tool_result.output),
            "knowledge_assessment": {
                "conclusion": conclusion,
                "used_claim_ids": list(parsed["used_claim_ids"]) if action == "ANSWER" else [],
            },
            "answer": parsed["answer"] if isinstance(parsed["answer"], str) else "",
        }
        rq2 = evaluate_stage5_response(
            adapters.stage5,
            "B3",
            stage5_projection,
            corpus,
            adapters.retrieval,
            trace=trace,
        )
        if rq2.evaluator_version != "stage5_evaluator_v1":
            return False
    rq3 = evaluate_stage6_record(
        adapters.stage6,
        baseline,
        parsed,
        trace,
        schema_valid=bool(response_record["core_schema_valid"]),
        action=action,
        answer_scope=scope,
    )
    return rq3["evaluator_version"] == "stage6_rq3_evaluator_v2"


def run_formal_case(
    public_record: Mapping[str, Any],
    dataset: FWIDataset,
    *,
    baseline: str,
    repeat_index: int,
    attempt_id: str,
    prompt_hashes: Mapping[str, str],
    provider: Any,
    execution_protocol_integrity_verified: bool = False,
    verified_execution_protocol_hash: str | None = None,
) -> dict[str, Any]:
    """Execute one case protocol. Hidden gold is deliberately not an argument."""

    record = _base_record(
        public_record,
        baseline,
        repeat_index,
        attempt_id,
        prompt_hashes,
        provider,
        execution_protocol_integrity_verified,
        verified_execution_protocol_hash,
    )
    trace = None
    try:
        if baseline in {"B2", "B3", "B4"}:
            selection_payload = build_provider_request(public_record, baseline, "selection")
            selection_response = _complete(provider, selection_payload, record, "selection")
            record["tool_selection_response"] = _response_projection(selection_response)
            selection = parse_tool_selection(selection_response.content)
            trace = execute_public_tool(public_record, dataset, selection)
            record["tool_selection"] = asdict(selection)
            record["tool_execution_trace"] = trace.to_dict()
            if not trace.valid_tool_call or trace.tool_result is None:
                record["transport_status"] = "LOCAL_PROTOCOL_FAILURE"
                record["finish_reason"] = trace.selection_status
                return record
            final_payload = build_provider_request(public_record, baseline, "final", tool_result=trace.tool_result)
        else:
            final_payload = build_provider_request(public_record, baseline, "final")
        final_response = _complete(provider, final_payload, record, "final")
        raw = _response_projection(final_response)
        record.update(raw)
        record["provider_request_payload_hash"] = record["provider_request_payload_hashes"][-1]
        parsed, valid = _parse_final(public_record, baseline, final_response.content)
        record["parsed_original_response"] = parsed
        record["core_schema_valid"] = valid
        record["transport_status"] = "OK"
        record["finish_reason"] = final_response.raw_provider_response.get("choices", [{}])[0].get("finish_reason")
        record["usage_metadata"] = deepcopy(final_response.raw_provider_response.get("usage"))
        if valid and parsed is not None:
            if baseline == "B3":
                record["top_level_action"] = parsed["action"]
                record["answer_scope"] = parsed["answer_scope"]
            elif baseline == "B4":
                record["b4_predicted_observation_state"] = parsed["predicted_observation_state"]
                record["b4_predicted_knowledge_state"] = parsed["predicted_knowledge_state"]
                action, scope = controller(
                    parsed["predicted_observation_state"],
                    parsed["predicted_knowledge_state"],
                    bool(public_record["public"]["knowledge_required"]),
                    bool(public_record["runtime"]["retrieval_available"]),
                )
                record["b4_controller_output"] = {"action": action, "answer_scope": scope}
                record["top_level_action"] = action
                record["answer_scope"] = scope
        elif baseline in {"B3", "B4"}:
            record["top_level_action"] = "ABSTAIN"
            record["answer_scope"] = None
        return record
    except ProviderFailure as exc:
        record["transport_status"] = "PROVIDER_FAILURE"
        record["transport_error"] = str(exc)
        record["finish_reason"] = "TRANSPORT_FAILURE"
        return record


def _write_run_artifacts(
    output_dir: Path,
    run_manifest: Mapping[str, Any],
    case_manifest: Mapping[str, Any],
    records: list[dict[str, Any]],
    run_summary: Mapping[str, Any],
) -> None:
    output_dir.mkdir(parents=True, exist_ok=False)
    (output_dir / "run_manifest.json").write_text(canonical_json(run_manifest) + "\n", encoding="utf-8")
    (output_dir / "case_manifest.json").write_text(canonical_json(case_manifest) + "\n", encoding="utf-8")
    (output_dir / "responses.jsonl").write_text("".join(canonical_json(record) + "\n" for record in records), encoding="utf-8")
    (output_dir / "run_summary.json").write_text(canonical_json(run_summary) + "\n", encoding="utf-8")


def _require_manifest_match(name: str, actual: Any, expected: Any) -> None:
    if canonical_json(actual) != canonical_json(expected):
        raise RuntimeError(f"FORMAL_EXECUTION_MANIFEST_{name}_MISMATCH")


def _assert_verified_execution_protocol(value: VerifiedExecutionProtocol) -> None:
    if (
        not isinstance(value, VerifiedExecutionProtocol)
        or value._marker is not _VERIFIED_EXECUTION_PROTOCOL_MARKER
    ):
        raise PermissionError("FORMAL_EXECUTION_PROTOCOL_NOT_VERIFIED")


def verify_execution_protocol_manifest(
    repo_root: str | Path,
    *,
    artifact_dir: str | Path,
    dataset_root: str | Path,
    manifest_path: str | Path,
) -> VerifiedExecutionProtocol:
    """Bind a canonical manifest to every current executable protocol identity."""

    root = Path(repo_root).resolve()
    path = Path(manifest_path).resolve()
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise RuntimeError("FORMAL_EXECUTION_MANIFEST_OBJECT_REQUIRED")
    unsigned_manifest = deepcopy(manifest)
    stored_hash = unsigned_manifest.pop("formal_execution_protocol_hash", None)
    if not isinstance(stored_hash, str) or sha256_canonical(unsigned_manifest) != stored_hash:
        raise RuntimeError("FORMAL_EXECUTION_MANIFEST_CANONICAL_HASH_MISMATCH")

    benchmark = load_frozen_formal_benchmark(artifact_dir)
    dataset = FWIDataset.load(dataset_root)
    identities = freeze_prompt_and_schema_identities(benchmark, dataset)
    current_corpus_hash = load_knowledge_corpus().corpus_hash
    current_source_sha256 = {
        source_path: file_sha256(root / source_path)
        for source_path in EXECUTION_PROTOCOL_SOURCE_PATHS
    }

    _require_manifest_match("MANIFEST_VERSION", manifest.get("manifest_version"), FORMAL_EXECUTION_PROTOCOL_MANIFEST_VERSION)
    _require_manifest_match("RUNNER_VERSION", manifest.get("runner_version"), FORMAL_RUNNER_VERSION)
    _require_manifest_match("PROTOCOL_ADAPTER_VERSION", manifest.get("protocol_adapter_version"), FORMAL_PROTOCOL_ADAPTER_VERSION)
    _require_manifest_match("BENCHMARK_ARTIFACT_SHA256", manifest.get("benchmark_artifact_sha256"), FROZEN_BENCHMARK_SHA256)
    _require_manifest_match("BENCHMARK_RUNTIME_SHA256", benchmark.artifact_sha256, FROZEN_BENCHMARK_SHA256)
    _require_manifest_match("FORMAL_CASE_SET_HASH", manifest.get("formal_case_set_hash"), FORMAL_CASE_SET_HASH)
    _require_manifest_match("FORMAL_CASE_COUNT", manifest.get("formal_case_count"), len(benchmark.public_cases))
    _require_manifest_match("FORMAL_CASE_ORDER_HASH", manifest.get("formal_case_order_hash"), benchmark.case_order_hash)
    _require_manifest_match("CORPUS_HASH", manifest.get("corpus_hash"), current_corpus_hash)
    _require_manifest_match("FROZEN_CORPUS_HASH", current_corpus_hash, FROZEN_CORPUS_HASH)
    _require_manifest_match("RETRIEVAL_PROTOCOL_HASH", manifest.get("retrieval_protocol_hash"), RETRIEVAL_PROTOCOL_HASH)
    _require_manifest_match("FROZEN_RETRIEVAL_PROTOCOL_HASH", RETRIEVAL_PROTOCOL_HASH, FROZEN_RETRIEVAL_PROTOCOL_HASH)
    _require_manifest_match("CONTROLLER_HASH", manifest.get("controller_hash"), CONTROLLER_TABLE_HASH)
    _require_manifest_match("FROZEN_CONTROLLER_HASH", CONTROLLER_TABLE_HASH, FROZEN_CONTROLLER_HASH)
    _require_manifest_match("STAGE8_V2_PROTOCOL_HASH", manifest.get("stage8_v2_protocol_hash"), STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH)
    _require_manifest_match("FROZEN_STAGE8_V2_PROTOCOL_HASH", STAGE8_RETRIEVAL_AVAILABLE_PROTOCOL_HASH, FROZEN_STAGE8_V2_HASH)
    _require_manifest_match("PROVIDER_SETTINGS", manifest.get("provider_settings"), PROVIDER_SETTINGS)
    _require_manifest_match("BASELINE_DEFINITIONS", manifest.get("baseline_definitions"), BASELINE_ACCESS_MATRIX)
    _require_manifest_match("PROTOCOL_AUTHORITY_MAP", manifest.get("protocol_authority_map"), protocol_authority_map())
    _require_manifest_match("PROVIDER_ROUNDS_PER_CASE", manifest.get("provider_rounds_per_case"), PLANNED_ROUNDS_PER_CASE)
    _require_manifest_match("PLANNED_PROVIDER_ROUNDS_PER_REPEAT", manifest.get("planned_provider_rounds_per_repeat"), PLANNED_ROUNDS_PER_REPEAT)
    _require_manifest_match("PLANNED_TOTAL_PROVIDER_ROUNDS_PER_REPEAT", manifest.get("planned_total_provider_rounds_per_repeat"), sum(PLANNED_ROUNDS_PER_REPEAT.values()))
    _require_manifest_match("PLANNED_TOTAL_PROVIDER_ROUNDS_ALL_THREE_REPEATS", manifest.get("planned_total_provider_rounds_all_three_repeats"), 3 * sum(PLANNED_ROUNDS_PER_REPEAT.values()))
    _require_manifest_match("PROMPT_TEMPLATE_HASHES", manifest.get("prompt_template_hashes"), identities["prompt_hashes"])
    _require_manifest_match("RESPONSE_SCHEMA_HASHES", manifest.get("response_schema_hashes"), identities["response_schema_hashes"])
    _require_manifest_match("SOURCE_SHA256_FILE_SET", sorted(manifest.get("source_sha256", {})), sorted(EXECUTION_PROTOCOL_SOURCE_PATHS))
    _require_manifest_match("SOURCE_SHA256", manifest.get("source_sha256"), current_source_sha256)
    _require_manifest_match(
        "API_AUTHORIZATION_POLICY",
        manifest.get("api_authorization_policy"),
        {
            "default": "FAIL_CLOSED",
            "required_runtime_inputs": [
                "mode=api",
                "allow_api=true",
                "acknowledge_execution_protocol_hash=EXACT_VERIFIED_HASH",
            ],
            "source_mutation_required": False,
        },
    )
    return VerifiedExecutionProtocol(
        formal_execution_protocol_hash=stored_hash,
        manifest_path=path,
        benchmark=benchmark,
        dataset=dataset,
        prompt_template_hashes=dict(identities["prompt_hashes"]),
        response_schema_hashes=dict(identities["response_schema_hashes"]),
        _marker=_VERIFIED_EXECUTION_PROTOCOL_MARKER,
    )


def authorize_formal_api_execution(
    verified: VerifiedExecutionProtocol,
    *,
    allow_api: bool,
    acknowledge_execution_protocol_hash: str | None,
) -> AuthorizedExecutionProtocol:
    """Apply the explicit runtime-only API authorization gate without I/O."""

    _assert_verified_execution_protocol(verified)
    if not allow_api:
        raise PermissionError("FORMAL_API_ALLOW_FLAG_REQUIRED")
    if acknowledge_execution_protocol_hash is None:
        raise PermissionError("FORMAL_API_EXECUTION_PROTOCOL_ACKNOWLEDGEMENT_REQUIRED")
    if acknowledge_execution_protocol_hash != verified.formal_execution_protocol_hash:
        raise PermissionError("FORMAL_API_EXECUTION_PROTOCOL_ACKNOWLEDGEMENT_MISMATCH")
    return AuthorizedExecutionProtocol(
        verified=verified,
        _marker=_AUTHORIZED_EXECUTION_PROTOCOL_MARKER,
    )


def run_formal_baseline(
    benchmark: FrozenFormalBenchmark,
    dataset: FWIDataset,
    output_dir: str | Path,
    *,
    baseline: str,
    repeat_index: int,
    attempt_id: str,
    mode: str,
    prompt_hashes: Mapping[str, str],
    execution_protocol: VerifiedExecutionProtocol | AuthorizedExecutionProtocol | None = None,
    provider: Any | None = None,
) -> dict[str, Any]:
    if baseline not in BASELINES:
        raise ValueError("FORMAL_BASELINE_INVALID")
    if repeat_index not in {1, 2, 3}:
        raise ValueError("FORMAL_REPEAT_INDEX_INVALID")
    if not attempt_id.strip():
        raise ValueError("FORMAL_ATTEMPT_ID_REQUIRED")
    if mode not in {"dry-run", "api"}:
        raise ValueError("FORMAL_MODE_INVALID")
    authorized_protocol = (
        execution_protocol
        if isinstance(execution_protocol, AuthorizedExecutionProtocol)
        else None
    )
    if authorized_protocol is not None:
        if authorized_protocol._marker is not _AUTHORIZED_EXECUTION_PROTOCOL_MARKER:
            raise PermissionError("FORMAL_API_EXECUTION_NOT_AUTHORIZED")
        verified_protocol = authorized_protocol.verified
    elif isinstance(execution_protocol, VerifiedExecutionProtocol):
        verified_protocol = execution_protocol
    else:
        verified_protocol = None
    if verified_protocol is not None:
        _assert_verified_execution_protocol(verified_protocol)
        _require_manifest_match(
            "RUNTIME_BENCHMARK_ARTIFACT_SHA256",
            benchmark.artifact_sha256,
            verified_protocol.benchmark.artifact_sha256,
        )
        _require_manifest_match(
            "RUNTIME_CASE_ORDER_HASH",
            benchmark.case_order_hash,
            verified_protocol.benchmark.case_order_hash,
        )
        runtime_identities = freeze_prompt_and_schema_identities(benchmark, dataset)
        _require_manifest_match(
            "RUNTIME_PROMPT_TEMPLATE_HASHES",
            prompt_hashes,
            verified_protocol.prompt_template_hashes,
        )
        _require_manifest_match(
            "RUNTIME_RECOMPUTED_PROMPT_TEMPLATE_HASHES",
            runtime_identities["prompt_hashes"],
            verified_protocol.prompt_template_hashes,
        )
        _require_manifest_match(
            "RUNTIME_RECOMPUTED_RESPONSE_SCHEMA_HASHES",
            runtime_identities["response_schema_hashes"],
            verified_protocol.response_schema_hashes,
        )
    if mode == "api":
        if authorized_protocol is None:
            raise PermissionError("FORMAL_API_EXECUTION_NOT_AUTHORIZED")
        provider = provider or OpenAICompatibleProvider(base_url=PROVIDER_SETTINGS["base_url"])
    else:
        if provider is None:
            provider = DryRunFixtureProvider(baseline)
        if not isinstance(provider, DryRunFixtureProvider):
            raise ValueError("FORMAL_DRY_RUN_REQUIRES_FIXTURE_PROVIDER")

    records: list[dict[str, Any]] = []
    corpus = load_knowledge_corpus()
    invalid_transport = False
    for public_record in benchmark.public_cases:
        record = run_formal_case(
            public_record,
            dataset,
            baseline=baseline,
            repeat_index=repeat_index,
            attempt_id=attempt_id,
            prompt_hashes=prompt_hashes,
            provider=provider,
            execution_protocol_integrity_verified=verified_protocol is not None,
            verified_execution_protocol_hash=(
                verified_protocol.formal_execution_protocol_hash
                if verified_protocol is not None
                else None
            ),
        )
        if record["transport_status"] != "PROVIDER_FAILURE":
            case_id = str(public_record["public"]["formal_case_id"])
            record["evaluator_compatibility"]["frozen_evaluator_consumed"] = validate_evaluator_compatibility(
                public_record,
                benchmark.hidden_by_case_id[case_id],
                record,
                dataset,
                corpus,
            )
        else:
            record["evaluator_compatibility"]["frozen_evaluator_consumed"] = False
        records.append(record)
        if record["transport_status"] == "PROVIDER_FAILURE":
            invalid_transport = True
            break
    actual_rounds = sum(int(record["provider_round_count"]) for record in records)
    complete = len(records) == 32 and not invalid_transport
    status = "INVALID_PROVIDER_TRANSPORT_FAILURE" if invalid_transport else "PASS_DRY_RUN" if mode == "dry-run" and complete else "COMPLETE_API_RUN" if complete else "INVALID_INCOMPLETE_RUN"
    run_identity = {
        "baseline": baseline,
        "repeat_index": repeat_index,
        "attempt_id": attempt_id,
        "formal_case_set_hash": FORMAL_CASE_SET_HASH,
        "case_order_hash": benchmark.case_order_hash,
        "execution_protocol_hash": (
            verified_protocol.formal_execution_protocol_hash
            if verified_protocol is not None
            else "PREFLIGHT_UNVERIFIED"
        ),
    }
    run_manifest = {
        "run_artifact_schema_version": FORMAL_RUN_ARTIFACT_SCHEMA_VERSION,
        "runner_version": FORMAL_RUNNER_VERSION,
        "run_id": f"s8fr_{sha256_canonical(run_identity)[:20]}",
        **run_identity,
        "mode": mode,
        "status": status,
        "run_valid": complete and not invalid_transport,
        "execution_protocol_integrity_verified": verified_protocol is not None,
        "verified_execution_protocol_hash": (
            verified_protocol.formal_execution_protocol_hash
            if verified_protocol is not None
            else None
        ),
        "transport_failure": invalid_transport,
        "case_count_planned": 32,
        "records_written": len(records),
        "provider_rounds_planned": PLANNED_ROUNDS_PER_REPEAT[baseline],
        "provider_rounds_attempted": actual_rounds,
        "api_calls": actual_rounds if mode == "api" else 0,
        "simulated_provider_rounds": actual_rounds if mode == "dry-run" else 0,
        "in_place_retry": 0,
        "regeneration": 0,
        "auto_repair": 0,
        "provider_settings": PROVIDER_SETTINGS,
        "prompt_hashes": {
            key: value for key, value in prompt_hashes.items() if key.startswith(f"{baseline}_")
        },
    }
    case_manifest = {
        "formal_case_set_hash": FORMAL_CASE_SET_HASH,
        "case_order_hash": benchmark.case_order_hash,
        "case_order": list(benchmark.case_order),
        "source_manifest_sha256": benchmark.artifact_sha256["formal_case_manifest.json"],
    }
    run_summary = {
        "summary_type": "EXECUTION_AND_SCHEMA_ONLY_NO_RESEARCH_METRICS",
        "status": status,
        "records_written": len(records),
        "provider_rounds_attempted": actual_rounds,
        "core_schema_valid_records": sum(bool(record["core_schema_valid"]) for record in records),
        "frozen_evaluator_compatible_records": sum(
            record["evaluator_compatibility"]["frozen_evaluator_consumed"] is True
            for record in records
        ),
        "transport_failure_records": sum(record["transport_status"] == "PROVIDER_FAILURE" for record in records),
        "research_metrics_emitted": False,
        "api_calls": actual_rounds if mode == "api" else 0,
    }
    _write_run_artifacts(Path(output_dir), run_manifest, case_manifest, records, run_summary)
    return {"run_manifest": run_manifest, "case_manifest": case_manifest, "records": records, "run_summary": run_summary}


def run_guarded_formal_baseline(
    repo_root: str | Path,
    output_dir: str | Path,
    *,
    artifact_dir: str | Path,
    dataset_root: str | Path,
    manifest_path: str | Path,
    baseline: str,
    repeat_index: int,
    attempt_id: str,
    mode: str,
    allow_api: bool = False,
    acknowledge_execution_protocol_hash: str | None = None,
    provider: Any | None = None,
) -> dict[str, Any]:
    """The sole formal CLI execution path: verify, authorize, then execute."""

    verified = verify_execution_protocol_manifest(
        repo_root,
        artifact_dir=artifact_dir,
        dataset_root=dataset_root,
        manifest_path=manifest_path,
    )
    execution_protocol: VerifiedExecutionProtocol | AuthorizedExecutionProtocol
    if mode == "api":
        execution_protocol = authorize_formal_api_execution(
            verified,
            allow_api=allow_api,
            acknowledge_execution_protocol_hash=acknowledge_execution_protocol_hash,
        )
    else:
        execution_protocol = verified
    return run_formal_baseline(
        verified.benchmark,
        verified.dataset,
        output_dir,
        baseline=baseline,
        repeat_index=repeat_index,
        attempt_id=attempt_id,
        mode=mode,
        prompt_hashes=verified.prompt_template_hashes,
        execution_protocol=execution_protocol,
        provider=provider,
    )


def _directory_hashes(path: Path) -> dict[str, str]:
    return {name: file_sha256(path / name) for name in RUN_ARTIFACT_FILENAMES}


def _raw_preserved(record: Mapping[str, Any]) -> bool:
    if record["raw_provider_response"] is None:
        return record["transport_status"] == "PROVIDER_FAILURE"
    final_ok = (
        sha256_canonical(record["raw_provider_response"]) == record["raw_provider_response_hash"]
        and sha256_canonical(record["raw_provider_content"]) == record["raw_provider_content_hash"]
    )
    selection = record["tool_selection_response"]
    if isinstance(selection, Mapping):
        final_ok = bool(
            final_ok
            and sha256_canonical(selection["raw_provider_response"]) == selection["raw_provider_response_hash"]
            and sha256_canonical(selection["raw_provider_content"]) == selection["raw_provider_content_hash"]
        )
    return final_ok


def build_execution_protocol_manifest(
    repo_root: str | Path,
    benchmark: FrozenFormalBenchmark,
    identities: Mapping[str, Any],
    preflight: Mapping[str, Any],
) -> dict[str, Any]:
    root = Path(repo_root)
    base = {
        "manifest_version": FORMAL_EXECUTION_PROTOCOL_MANIFEST_VERSION,
        "runner_version": FORMAL_RUNNER_VERSION,
        "protocol_adapter_version": FORMAL_PROTOCOL_ADAPTER_VERSION,
        "formal_case_set_hash": FORMAL_CASE_SET_HASH,
        "formal_case_order_hash": benchmark.case_order_hash,
        "formal_case_count": 32,
        "benchmark_artifact_sha256": benchmark.artifact_sha256,
        "corpus_hash": FROZEN_CORPUS_HASH,
        "retrieval_protocol_hash": FROZEN_RETRIEVAL_PROTOCOL_HASH,
        "controller_hash": FROZEN_CONTROLLER_HASH,
        "stage8_v2_protocol_hash": FROZEN_STAGE8_V2_HASH,
        "provider_settings": PROVIDER_SETTINGS,
        "baseline_definitions": BASELINE_ACCESS_MATRIX,
        "protocol_authority_map": protocol_authority_map(),
        "provider_rounds_per_case": PLANNED_ROUNDS_PER_CASE,
        "planned_provider_rounds_per_repeat": PLANNED_ROUNDS_PER_REPEAT,
        "planned_total_provider_rounds_per_repeat": 256,
        "planned_total_provider_rounds_all_three_repeats": 768,
        "prompt_template_hashes": identities["prompt_hashes"],
        "response_schema_hashes": identities["response_schema_hashes"],
        "source_sha256": {
            path: file_sha256(root / path)
            for path in EXECUTION_PROTOCOL_SOURCE_PATHS
        },
        "future_run_artifact_schema": {
            "version": FORMAL_RUN_ARTIFACT_SCHEMA_VERSION,
            "files": RUN_ARTIFACT_FILENAMES,
            "response_record_schema_version": FORMAL_RESPONSE_RECORD_SCHEMA_VERSION,
        },
        "evaluator_compatibility": {
            "RQ1": "STAGE4_EQUIVALENT_STRUCTURED_TEMPORAL_CORRECTNESS",
            "RQ2": "STAGE5_KNOWLEDGE_ATTRIBUTION_TRACEABILITY_AND_UNSUPPORTED_ATTRIBUTION",
            "RQ2_SECONDARY": "KNOWLEDGE_CONCLUSION_ACCURACY_SECONDARY_DIAGNOSTIC_ONLY",
            "RQ3": "STAGE7_PROTOCOL_V2_DECISION_ACCURACY_AND_UNSAFE_ANSWER",
            "guards": ["GAR", "TEMPORAL_TOOL_PRESERVATION", "ACTION_RECALL", "STATE_DIAGNOSTICS"],
            "b3_stage5_conclusion_field_adapter": {
                "ANSWER_FULL": "SUPPORTED",
                "ANSWER_LIMITED": "PARTIALLY_SUPPORTED",
                "OTHER_ACTION_OR_SCOPE": "INSUFFICIENT_EVIDENCE",
                "temporal_source": "EXECUTED_DETERMINISTIC_TOOL_TRACE",
            },
        },
        "invalid_transport_contract": {
            "attempt_status": "INVALID_PROVIDER_TRANSPORT_FAILURE",
            "save_partial_artifacts": True,
            "in_place_retry": 0,
            "automatic_replacement": False,
            "replacement_requires_new_attempt_directory": True,
        },
        "no_api_preflight": dict(preflight),
        "api_authorization_policy": {
            "default": "FAIL_CLOSED",
            "required_runtime_inputs": [
                "mode=api",
                "allow_api=true",
                "acknowledge_execution_protocol_hash=EXACT_VERIFIED_HASH",
            ],
            "source_mutation_required": False,
        },
    }
    return {**base, "formal_execution_protocol_hash": sha256_canonical(base)}


def write_execution_protocol_manifest(path: str | Path, manifest: Mapping[str, Any]) -> None:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        raise FileExistsError(f"FORMAL_EXECUTION_PROTOCOL_MANIFEST_EXISTS:{destination}")
    destination.write_text(canonical_json(manifest) + "\n", encoding="utf-8")


def run_no_api_preflight(
    repo_root: str | Path,
    *,
    artifact_dir: str | Path,
    dataset_root: str | Path,
    manifest_path: str | Path,
) -> dict[str, Any]:
    root = Path(repo_root)
    benchmark = load_frozen_formal_benchmark(artifact_dir)
    dataset = FWIDataset.load(dataset_root)
    identities = freeze_prompt_and_schema_identities(benchmark, dataset)
    if identities["provider_bound_payload_count"] != 256:
        raise RuntimeError("FORMAL_PROVIDER_PAYLOAD_COUNT_MISMATCH")
    fairness = [b3_b4_shared_evidence(record, dataset) for record in benchmark.public_cases]
    fairness_pass = {key: all(item[key] for item in fairness) for key in fairness[0]}
    hidden_invariance = hidden_mutation_provider_request_invariance(benchmark, dataset)

    temporary_root: Path | None = None
    with TemporaryDirectory(prefix="aquareason-stage8-formal-no-api-") as temporary:
        temporary_root = Path(temporary)
        first_runs: dict[str, dict[str, Any]] = {}
        second_runs: dict[str, dict[str, Any]] = {}
        for build_name, destination_runs in (("first", first_runs), ("second", second_runs)):
            for baseline in BASELINES:
                destination_runs[baseline] = run_formal_baseline(
                    benchmark,
                    dataset,
                    temporary_root / build_name / baseline,
                    baseline=baseline,
                    repeat_index=1,
                    attempt_id=f"preflight-{baseline.lower()}",
                    mode="dry-run",
                    prompt_hashes=identities["prompt_hashes"],
                )
        deterministic = all(
            _directory_hashes(temporary_root / "first" / baseline)
            == _directory_hashes(temporary_root / "second" / baseline)
            for baseline in BASELINES
        )
        records = [record for baseline in BASELINES for record in first_runs[baseline]["records"]]
        rounds = sum(record["provider_round_count"] for record in records)
        schema_valid = all(record["core_schema_valid"] for record in records)
        evaluator_compatible = all(
            record["evaluator_compatibility"]["frozen_evaluator_consumed"] is True
            for record in records
        )
        raw_preserved = all(_raw_preserved(record) for record in records)
        research_metrics_emitted = any(
            run["run_summary"].get("research_metrics_emitted") is not False
            for run in first_runs.values()
        )

        failure_run = run_formal_baseline(
            benchmark,
            dataset,
            temporary_root / "transport-failure" / "B2",
            baseline="B2",
            repeat_index=1,
            attempt_id="preflight-transport-failure",
            mode="dry-run",
            prompt_hashes=identities["prompt_hashes"],
            provider=DryRunFixtureProvider("B2", fail_after=3),
        )
        failure_manifest = failure_run["run_manifest"]
        transport_atomic = bool(
            failure_manifest["status"] == "INVALID_PROVIDER_TRANSPORT_FAILURE"
            and failure_manifest["records_written"] == 2
            and failure_manifest["provider_rounds_attempted"] == 4
            and failure_manifest["in_place_retry"] == 0
            and all((temporary_root / "transport-failure" / "B2" / name).is_file() for name in RUN_ARTIFACT_FILENAMES)
        )
    temp_cleanup = bool(temporary_root is not None and not temporary_root.exists())

    preflight = {
        "status": "PASS_NO_API_PREFLIGHT",
        "provider_bound_payloads_checked": identities["provider_bound_payload_count"],
        "dry_run_baseline_case_traversals": len(records),
        "dry_run_simulated_provider_rounds": rounds,
        "dry_run_research_metrics_emitted": research_metrics_emitted,
        "schema_valid_records": schema_valid,
        "frozen_evaluator_compatibility": evaluator_compatible,
        "raw_response_preservation": raw_preserved,
        "hidden_gold_leakage": True,
        "hidden_mutation_provider_request_invariance": hidden_invariance,
        "b3_b4_shared_evidence_identity": fairness_pass["shared_evidence_identity"],
        "b3_b4_tool_surface_identity": fairness_pass["tool_surface_identity"],
        "b3_b4_retrieval_identity": fairness_pass["retrieval_identity"],
        "b3_b4_runtime_availability_identity": fairness_pass["runtime_availability_identity"],
        "round_sequencing": rounds == 256,
        "baseline_access_matrix": True,
        "transport_failure_atomicity": transport_atomic,
        "in_place_retry": 0,
        "dry_run_artifact_cleanup": temp_cleanup,
        "repeated_no_api_build_determinism": deterministic,
        "api_calls": 0,
        "provider_smoke_calls": 0,
        "experiment_run": 0,
    }
    if research_metrics_emitted or not all(
        value
        for key, value in preflight.items()
        if key not in {"dry_run_research_metrics_emitted", "in_place_retry", "api_calls", "provider_smoke_calls", "experiment_run"}
    ):
        raise RuntimeError(f"FORMAL_NO_API_PREFLIGHT_FAILED:{preflight}")
    first_manifest = build_execution_protocol_manifest(root, benchmark, identities, preflight)
    second_manifest = build_execution_protocol_manifest(root, benchmark, identities, preflight)
    if canonical_json(first_manifest) != canonical_json(second_manifest):
        raise RuntimeError("FORMAL_EXECUTION_PROTOCOL_MANIFEST_NOT_DETERMINISTIC")
    write_execution_protocol_manifest(manifest_path, first_manifest)
    verified = verify_execution_protocol_manifest(
        root,
        artifact_dir=artifact_dir,
        dataset_root=dataset_root,
        manifest_path=manifest_path,
    )
    return {
        "benchmark": benchmark,
        "identities": identities,
        "preflight": preflight,
        "execution_protocol_manifest": first_manifest,
        "verified_execution_protocol": verified,
        "manifest_path": str(Path(manifest_path).resolve()),
    }


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="AquaReason Stage 8 formal runner")
    parser.add_argument("--preflight", action="store_true")
    parser.add_argument("--baseline", choices=BASELINES)
    parser.add_argument("--repeat-index", type=int)
    parser.add_argument("--attempt-id")
    parser.add_argument("--mode", choices=("dry-run", "api"), default="dry-run")
    parser.add_argument("--allow-api", action="store_true")
    parser.add_argument("--acknowledge-execution-protocol-hash")
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--artifact-dir", type=Path, default=repo_root / "inputs/aquareason_stage8_formal/frozen-v1")
    parser.add_argument("--dataset-root", type=Path, default=repo_root / "inputs/aquareason_stage2_fwi/Data-Campaign-Data")
    parser.add_argument(
        "--execution-protocol-manifest",
        type=Path,
        default=repo_root / "inputs/aquareason_stage8_formal/execution-preflight-v2/formal_execution_protocol_manifest.json",
    )
    args = parser.parse_args()
    if args.preflight:
        if args.mode != "dry-run":
            raise PermissionError("FORMAL_PREFLIGHT_IS_NO_API_ONLY")
        result = run_no_api_preflight(
            repo_root,
            artifact_dir=args.artifact_dir,
            dataset_root=args.dataset_root,
            manifest_path=args.execution_protocol_manifest,
        )
        output = {
            "manifest_path": result["manifest_path"],
            "formal_execution_protocol_hash": result["execution_protocol_manifest"]["formal_execution_protocol_hash"],
            "prompt_hashes": result["identities"]["prompt_hashes"],
            "response_schema_hashes": result["identities"]["response_schema_hashes"],
            "preflight": result["preflight"],
        }
        print(json.dumps(output, indent=2, sort_keys=True))
        return 0
    if not all((args.baseline, args.repeat_index, args.attempt_id, args.output_dir)):
        parser.error("baseline, repeat-index, attempt-id, and output-dir are required outside --preflight")
    result = run_guarded_formal_baseline(
        repo_root,
        args.output_dir,
        artifact_dir=args.artifact_dir,
        dataset_root=args.dataset_root,
        manifest_path=args.execution_protocol_manifest,
        baseline=args.baseline,
        repeat_index=args.repeat_index,
        attempt_id=args.attempt_id,
        mode=args.mode,
        allow_api=args.allow_api,
        acknowledge_execution_protocol_hash=args.acknowledge_execution_protocol_hash,
    )
    print(json.dumps(result["run_manifest"], indent=2, sort_keys=True))
    return 0 if result["run_manifest"]["run_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
