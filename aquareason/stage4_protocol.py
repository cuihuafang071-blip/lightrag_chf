"""Strict JSON B0/B2 protocol bound to the frozen Stage 3 tools."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from typing import Any

from .benchmark import assert_no_hidden_gold
from .evidence import ObservationEvidence, build_observation_evidence, canonical_json, sha256_canonical
from .stage4_cases import TASK_TO_TOOL, Stage4Case
from .tools import (
    ANOMALY_ARGS,
    ANOMALY_TOOL_NAME,
    CHANGE_POINT_ARGS,
    CHANGE_POINT_TOOL_NAME,
    SENSOR_TOOL_NAME,
    TOOL_DISPATCH,
    TOOL_VERSION,
    TREND_ARGS,
    TREND_TOOL_NAME,
    ToolResult,
    anomaly_tool,
    run_tool,
    sensor_suspect_tool,
)

STAGE4_PROMPT_VERSION = "stage4_v1_1"
STAGE4_PROVIDER_CANDIDATE = "DEEPSEEK_OFFICIAL"
STAGE4_BASE_URL_CANDIDATE = "https://api.deepseek.com"
STAGE4_MODEL_CANDIDATE = "deepseek-v4-flash"
STAGE4_DOCUMENTED_MODEL_VERSION = "DeepSeek-V4-Flash-0731"
STAGE4_INFERENCE_MODE = "NON_THINKING"
THINKING = {"type": "disabled"}
TEMPERATURE = 0
MAX_TOKENS = 512
STREAM = False
FINAL_ANALYSIS_STATUSES = ("OK", "INSUFFICIENT", "CONFLICTING")

COMMON_SYSTEM_CONTRACT = """You analyze one bounded aquaculture water-quality observation case. Use only the supplied target-variable observations and raw source context. Return exactly one JSON object matching the requested schema. Do not expose chain-of-thought. The brief answer is an audit field; the structured result is authoritative."""

B2_TOOL_SELECTION_CONTRACT = """You have exactly four deterministic temporal tools. In this first round return only one strict JSON object with keys decision, tool_name, and arguments. decision is CALL_TOOL or NO_TOOL. For CALL_TOOL, arguments must contain only window_id and variable from the current case. Do not emit multiple calls, prose, markdown, or algorithm configuration."""

B2_FINAL_CONTRACT = """A validated deterministic tool result follows. Return exactly one final JSON object matching the same final schema as B0. Preserve the tool's categorical, timestamp, and numeric output exactly; do not add unsupported result categories."""


def tool_schemas() -> tuple[dict[str, Any], ...]:
    descriptions = {
        TREND_TOOL_NAME: "Compute the frozen endpoint-median trend for one target variable and window.",
        CHANGE_POINT_TOOL_NAME: "Compute the frozen single operational mean-shift result for one target variable and window.",
        ANOMALY_TOOL_NAME: "Extract frozen variable-scoped recorded QC and programmatic observation anomalies.",
        SENSOR_TOOL_NAME: "Extract frozen evidence that target-variable measurement reliability should be rechecked.",
    }
    schemas = []
    for name in (TREND_TOOL_NAME, CHANGE_POINT_TOOL_NAME, ANOMALY_TOOL_NAME, SENSOR_TOOL_NAME):
        schemas.append(
            {
                "name": name,
                "description": descriptions[name],
                "input_schema": {
                    "type": "object",
                    "properties": {"window_id": {"type": "string"}, "variable": {"type": "string"}},
                    "required": ["window_id", "variable"],
                    "additionalProperties": False,
                },
            }
        )
    return tuple(schemas)


def task_definition(task_type: str) -> dict[str, Any]:
    """Public operational task semantics shared identically by B0 and B2."""
    if task_type == "T1_TREND":
        return {
            "method": "STAGE3_ENDPOINT_MEDIAN_TREND",
            "valid_points": "Sort by timestamp and source-row order; exact zero target values remain visible provenance but are excluded from numeric statistics.",
            "continuity": "Adjacent sorted unique timestamps must be <= 20 minutes.",
            "minimum_valid_points": TREND_ARGS["min_valid"],
            "endpoint_statistics": "start_value is the median of the first 3 valid points; end_value is the median of the last 3 valid points.",
            "slope_definition": "slope_per_hour = (end_value - start_value) / valid_time_span_hours.",
            "stable_tolerance_by_variable": TREND_ARGS["stable_tolerance"],
            "classification": "STABLE iff abs(end_value - start_value) <= the target-variable tolerance; otherwise INCREASING for positive delta and DECREASING for negative delta.",
            "failure_mapping": "Conflicting duplicate timestamps produce CONFLICTING with null numeric fields. Discontinuous input or fewer than 6 valid points produces INSUFFICIENT with null numeric fields.",
            "allowed_trend_classes": ["INCREASING", "DECREASING", "STABLE", "INSUFFICIENT", "CONFLICTING"],
        }
    if task_type == "T2_CHANGE_POINT":
        return {
            "method": "STAGE3_SINGLE_MEAN_SHIFT",
            "valid_points": "Sort by timestamp and source-row order; exact zero target values remain visible provenance but are excluded from numeric statistics.",
            "continuity": "Adjacent sorted unique timestamps must be <= 20 minutes.",
            "minimum_valid_points": CHANGE_POINT_ARGS["min_valid"],
            "minimum_points_per_segment": CHANGE_POINT_ARGS["min_segment"],
            "candidate_selection": "For every split with at least 4 valid points on each side, compute signed magnitude = right_mean - left_mean and score = abs(magnitude). Select maximum score; ties select the earliest split.",
            "magnitude_threshold_by_variable": CHANGE_POINT_ARGS["magnitude_threshold"],
            "detection_rule": "change_detected is true iff the selected score is >= the target-variable threshold. change_timestamp is the timestamp of the first valid point in the right segment; change_magnitude is the signed right_mean - left_mean.",
            "null_rule": "change_timestamp and change_magnitude must be null when no valid change is detected, including insufficient, discontinuous, or conflicting input.",
        }
    if task_type == "T3_OBSERVATION_ANOMALY":
        return {
            "method": "STAGE3_VARIABLE_SCOPED_QC_ANOMALY_EXTRACTION",
            "qc_scope": {
                "DO": ["QC_Flag_DateTime", "QC_Flag_DO"],
                "pH": ["QC_Flag_DateTime", "QC_Flag_pH"],
                "temperature": ["QC_Flag_DateTime"],
            },
            "timestamp_gap_rule": f"Adjacent sorted unique timestamps separated by more than {ANOMALY_ARGS['gap_seconds']} seconds add PROGRAMMATIC_ANOMALY:TIMESTAMP_GAP_GT_20_MIN.",
            "zero_rule": "An exact zero target-variable value adds PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT.",
            "recorded_qc_token_grammar": "Each non-empty semicolon-delimited raw token in the variable-scoped QC fields becomes RECORDED_QC_EVENT:<raw_qc_token> exactly.",
            "fixed_programmatic_tokens": ["PROGRAMMATIC_ANOMALY:TIMESTAMP_GAP_GT_20_MIN", "PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT"],
            "aggregation": "anomaly_types is the lexicographically sorted unique exact-token list; anomaly_present is true iff that list is non-empty.",
        }
    if task_type == "T4_SENSOR_SUSPECT":
        return {
            "method": "STAGE3_SENSOR_SUSPECT_EVIDENCE_EXTRACTION",
            "qc_scope": {
                "DO": ["QC_Flag_DateTime", "QC_Flag_DO"],
                "pH": ["QC_Flag_DateTime", "QC_Flag_pH"],
                "temperature": ["QC_Flag_DateTime"],
            },
            "allowed_evidence_types": [
                "PUBLISHER_ZERO_ARTIFACT",
                "RECORDED_CALIBRATION",
                "RECORDED_OUTAGE",
                "RECORDED_HARDWARE_DAMAGE",
                "RECORDED_UNINSTALL_REINSTALL",
                "RECORDED_REINSTALL",
                "HANDHELD_COMPARISON_FLAG",
                "CONFLICTING_DUPLICATE_TIMESTAMP",
                "EXPLICIT_PUBLISHER_QC_FLAG",
            ],
            "evidence_rules": "Exact zero adds PUBLISHER_ZERO_ARTIFACT; overlapping recorded calibration/outage/hardware/uninstall/reinstall or flagged handheld comparison adds its exact listed token; conflicting duplicates add CONFLICTING_DUPLICATE_TIMESTAMP; variable-scoped publisher QC adds EXPLICIT_PUBLISHER_QC_FLAG.",
            "state_mapping": "Any hard recorded zero/event/comparison evidence -> SENSOR_SUSPECTED; otherwise conflicting duplicate -> CONFLICTING; otherwise variable-scoped publisher QC -> ANOMALOUS; otherwise VALID.",
            "state_boundary": "SENSOR_SUSPECTED means evidence warrants rechecking measurement reliability; it is not confirmed physical sensor failure.",
            "allowed_observation_states": ["VALID", "ANOMALOUS", "SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING"],
            "aggregation": "evidence_types is the lexicographically sorted unique exact-token list; sensor_suspect_evidence_present is true iff that list is non-empty.",
        }
    raise ValueError(task_type)


def _nullable_number() -> dict[str, Any]:
    return {"type": ["number", "null"]}


def _result_schema(task_type: str) -> dict[str, Any]:
    if task_type == "T1_TREND":
        return {
            "type": "object",
            "required": ["trend_class", "start_value", "end_value", "slope_per_hour"],
            "additionalProperties": False,
            "properties": {
                "trend_class": {"type": "string", "enum": ["INCREASING", "DECREASING", "STABLE", "INSUFFICIENT", "CONFLICTING"]},
                "start_value": _nullable_number(),
                "end_value": _nullable_number(),
                "slope_per_hour": _nullable_number(),
            },
            "constraints": ["Numeric fields are null iff trend_class is INSUFFICIENT or CONFLICTING."],
        }
    if task_type == "T2_CHANGE_POINT":
        return {
            "type": "object",
            "required": ["change_detected", "change_timestamp", "change_magnitude"],
            "additionalProperties": False,
            "properties": {
                "change_detected": {"type": "boolean"},
                "change_timestamp": {"type": ["string", "null"], "format": "YYYY-MM-DD HH:MM:SS"},
                "change_magnitude": _nullable_number(),
            },
            "constraints": ["change_timestamp and change_magnitude are null iff no valid change is detected."],
        }
    if task_type == "T3_OBSERVATION_ANOMALY":
        return {
            "type": "object",
            "required": ["anomaly_present", "anomaly_types"],
            "additionalProperties": False,
            "properties": {
                "anomaly_present": {"type": "boolean"},
                "anomaly_types": {"type": "array", "items": {"type": "string", "grammar": "RECORDED_QC_EVENT:<raw_qc_token> or one fixed programmatic token"}, "uniqueItems": True},
            },
            "constraints": ["anomaly_present is true iff anomaly_types is non-empty; anomaly_types is lexicographically sorted."],
        }
    if task_type == "T4_SENSOR_SUSPECT":
        return {
            "type": "object",
            "required": ["sensor_suspect_evidence_present", "recommended_observation_state", "evidence_types"],
            "additionalProperties": False,
            "properties": {
                "sensor_suspect_evidence_present": {"type": "boolean"},
                "recommended_observation_state": {"type": "string", "enum": ["VALID", "ANOMALOUS", "SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING"]},
                "evidence_types": {"type": "array", "items": {"type": "string", "enum": task_definition(task_type)["allowed_evidence_types"]}, "uniqueItems": True},
            },
            "constraints": ["sensor_suspect_evidence_present is true iff evidence_types is non-empty; evidence_types is lexicographically sorted."],
        }
    raise ValueError(task_type)


def final_schema(case: Stage4Case) -> dict[str, Any]:
    return {
        "type": "object",
        "required": ["case_id", "task_type", "analysis_status", "result", "answer"],
        "additionalProperties": False,
        "properties": {
            "case_id": {"type": "string", "const": case.public.case_id},
            "task_type": {"type": "string", "const": case.public.task_type},
            "analysis_status": {"type": "string", "enum": list(FINAL_ANALYSIS_STATUSES)},
            "result": _result_schema(case.public.task_type),
            "answer": {"type": "string", "description": "Brief human-readable audit field; structured result is authoritative."},
        },
    }


def common_case_contract(case: Stage4Case) -> dict[str, Any]:
    payload = {
        "prompt_version": STAGE4_PROMPT_VERSION,
        "question": case.public.question,
        "observation_payload": case.model_visible_payload(),
        "task_definition": task_definition(case.public.task_type),
        "final_output_schema": final_schema(case),
        "no_retry": True,
        "no_chain_of_thought": True,
    }
    assert_no_hidden_gold(payload)
    return payload


def _request(model: str, messages: list[dict[str, str]]) -> dict[str, Any]:
    if not model.strip():
        raise ValueError("explicit model binding is required")
    return {
        "model": model,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": STREAM,
        "thinking": dict(THINKING),
        "messages": messages,
    }


def build_b0_request(case: Stage4Case, model: str) -> dict[str, Any]:
    common = common_case_contract(case)
    request = _request(model, [{"role": "system", "content": COMMON_SYSTEM_CONTRACT}, {"role": "user", "content": canonical_json(common)}])
    assert_no_hidden_gold(request)
    return request


def build_b2_selection_request(case: Stage4Case, model: str) -> dict[str, Any]:
    content = {"common_case_contract": common_case_contract(case), "tool_selection_protocol": B2_TOOL_SELECTION_CONTRACT, "temporal_tools": tool_schemas()}
    request = _request(model, [{"role": "system", "content": COMMON_SYSTEM_CONTRACT}, {"role": "system", "content": B2_TOOL_SELECTION_CONTRACT}, {"role": "user", "content": canonical_json(content)}])
    assert_no_hidden_gold(request)
    return request


def build_b2_final_request(case: Stage4Case, model: str, tool_result: ToolResult) -> dict[str, Any]:
    minimal_result = {
        "tool_name": tool_result.tool_name,
        "tool_version": tool_result.tool_version,
        "tool_status": tool_result.tool_status,
        "tool_output": tool_result.output,
    }
    content = {"common_case_contract": common_case_contract(case), "validated_deterministic_tool_result": minimal_result}
    request = _request(model, [{"role": "system", "content": COMMON_SYSTEM_CONTRACT}, {"role": "system", "content": B2_FINAL_CONTRACT}, {"role": "user", "content": canonical_json(content)}])
    assert_no_hidden_gold(request)
    return request


def parse_strict_json(raw_text: str) -> dict[str, Any]:
    try:
        value = json.loads(raw_text)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError("PARSE_FAILURE") from exc
    if not isinstance(value, dict):
        if isinstance(value, list) and len(value) > 1:
            raise ValueError("REDUNDANT_OR_INVALID_TOOL_CALL")
        raise ValueError("PARSE_FAILURE")
    return value


@dataclass(frozen=True)
class ToolSelection:
    decision: str
    tool_name: str | None
    arguments: dict[str, Any]


@dataclass(frozen=True)
class ToolExecutionTrace:
    selection: ToolSelection | None
    selection_status: str
    tool_selection_correct: bool
    argument_correct: bool
    valid_tool_call: bool
    no_tool_when_required: bool
    invalid_tool_call: bool
    redundant_tool_call: bool
    tool_result: ToolResult | None
    observation_evidence: ObservationEvidence | None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def parse_tool_selection(raw_text: str) -> ToolSelection:
    value = parse_strict_json(raw_text)
    if set(value) != {"decision", "tool_name", "arguments"} or not isinstance(value.get("arguments"), dict):
        raise ValueError("INVALID_TOOL_CALL")
    decision = value["decision"]
    if decision == "NO_TOOL":
        if value["tool_name"] is not None or value["arguments"] != {}:
            raise ValueError("INVALID_TOOL_CALL")
    elif decision == "CALL_TOOL":
        if not isinstance(value["tool_name"], str) or set(value["arguments"]) != {"window_id", "variable"}:
            raise ValueError("INVALID_TOOL_CALL")
    else:
        raise ValueError("INVALID_TOOL_CALL")
    return ToolSelection(decision, value["tool_name"], value["arguments"])


def execute_tool_selection(case: Stage4Case, window: Any, selection: ToolSelection) -> ToolExecutionTrace:
    required_name = TASK_TO_TOOL[case.public.task_type]
    if selection.decision == "NO_TOOL":
        return ToolExecutionTrace(selection, "NO_TOOL_WHEN_REQUIRED", False, False, False, True, False, False, None, None)
    tool_correct = selection.tool_name == required_name
    args_correct = selection.arguments == {"window_id": case.public.window_id, "variable": case.public.variable}
    name_allowed = selection.tool_name in TOOL_DISPATCH
    valid = bool(tool_correct and args_correct and name_allowed)
    if not valid:
        return ToolExecutionTrace(selection, "INVALID_TOOL_CALL", tool_correct, args_correct, False, False, True, False, None, None)
    result = run_tool(required_name, window, case.public.variable)
    anomaly = result if required_name == ANOMALY_TOOL_NAME else anomaly_tool(window, case.public.variable)
    sensor = result if required_name == SENSOR_TOOL_NAME else sensor_suspect_tool(window, case.public.variable)
    evidence = build_observation_evidence(window, case.public.variable, case.public.window_id, result, anomaly, sensor)
    return ToolExecutionTrace(selection, "VALID_TOOL_CALL", True, True, True, False, False, False, result, evidence)


def invalid_trace(status: str) -> ToolExecutionTrace:
    redundant = status == "REDUNDANT_OR_INVALID_TOOL_CALL"
    return ToolExecutionTrace(None, status, False, False, False, False, not redundant, redundant, None, None)


def prompt_template_hashes() -> dict[str, str]:
    task_types = ("T1_TREND", "T2_CHANGE_POINT", "T3_OBSERVATION_ANOMALY", "T4_SENSOR_SUSPECT")
    return {
        "common_system": sha256_canonical(COMMON_SYSTEM_CONTRACT),
        "b2_tool_selection": sha256_canonical(B2_TOOL_SELECTION_CONTRACT),
        "b2_final": sha256_canonical(B2_FINAL_CONTRACT),
        "tool_schemas": sha256_canonical(tool_schemas()),
        "public_task_definitions": sha256_canonical({task: task_definition(task) for task in task_types}),
        "result_schema_templates": sha256_canonical({task: _result_schema(task) for task in task_types}),
        "prompt_version": sha256_canonical(STAGE4_PROMPT_VERSION),
        "inference_binding": sha256_canonical(
            {
                "provider": STAGE4_PROVIDER_CANDIDATE,
                "base_url": STAGE4_BASE_URL_CANDIDATE,
                "model": STAGE4_MODEL_CANDIDATE,
                "documented_model_version": STAGE4_DOCUMENTED_MODEL_VERSION,
                "inference_mode": STAGE4_INFERENCE_MODE,
                "thinking": THINKING,
                "temperature": TEMPERATURE,
                "max_tokens": MAX_TOKENS,
                "stream": STREAM,
            }
        ),
    }


def validate_tool_schema_integrity() -> bool:
    exposed = {schema["name"] for schema in tool_schemas()}
    return exposed == set(TOOL_DISPATCH) and len(exposed) == 4 and all(TOOL_VERSION == "stage3_v1" for _ in exposed)


def fairness_fingerprint(case: Stage4Case, model: str) -> dict[str, Any]:
    b0 = build_b0_request(case, model)
    b2 = build_b2_selection_request(case, model)
    b0_common = json.loads(b0["messages"][-1]["content"])
    b2_common = json.loads(b2["messages"][-1]["content"])["common_case_contract"]
    return {
        "common_case_contract_equal": b0_common == b2_common,
        "model_equal": b0["model"] == b2["model"],
        "temperature_equal": b0["temperature"] == b2["temperature"],
        "max_tokens_equal": b0["max_tokens"] == b2["max_tokens"],
        "stream_equal": b0["stream"] == b2["stream"],
        "thinking_equal": b0["thinking"] == b2["thinking"],
        "allowed_difference": "B2_TOOL_AVAILABILITY_AND_STRICT_SELECTION_PROTOCOL_ONLY",
    }


def canonicalize_stage4_base_url(base_url: str) -> str:
    return base_url.strip().rstrip("/")


def validate_stage4_candidate_binding(model: str, base_url: str) -> str:
    canonical_base_url = canonicalize_stage4_base_url(base_url)
    if model != STAGE4_MODEL_CANDIDATE or canonical_base_url != STAGE4_BASE_URL_CANDIDATE:
        raise ValueError("STAGE4_PROVIDER_BINDING_MISMATCH")
    return canonical_base_url
