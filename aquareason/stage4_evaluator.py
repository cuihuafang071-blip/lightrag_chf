"""Machine-only Stage 4 evaluator for structured B0/B2 results and tool traces."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass
from datetime import datetime
from math import isclose
from typing import Any, Iterable

from .data import TIMESTAMP_FORMAT
from .stage4_cases import Stage4Case, _final_result
from .stage4_protocol import FINAL_ANALYSIS_STATUSES, ToolExecutionTrace

STAGE4_EVALUATOR_VERSION = "stage4_evaluator_v1"
NUMERIC_ABS_TOLERANCE = 1e-9


@dataclass(frozen=True)
class Stage4Evaluation:
    case_id: str
    baseline: str
    evaluator_version: str
    outcome: str
    final_schema_valid: bool
    structured_result_exact_accuracy: bool
    analysis_status_accuracy: bool
    t1_trend_accuracy: bool | None
    t2_change_detection_accuracy: bool | None
    t2_change_timestamp_error_seconds: float | None
    t3_anomaly_accuracy: bool | None
    t4_sensor_suspect_result_accuracy: bool | None
    tool_selection_accuracy: bool | None
    argument_accuracy: bool | None
    valid_tool_call: bool | None
    no_tool_when_required: bool | None
    invalid_tool_call: bool | None
    redundant_tool_call: bool | None
    tool_output_consistency: bool | None
    errors: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _equal(expected: Any, actual: Any) -> bool:
    if isinstance(expected, bool) or isinstance(actual, bool):
        return type(expected) is type(actual) and expected == actual
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
        return isclose(float(expected), float(actual), rel_tol=0.0, abs_tol=NUMERIC_ABS_TOLERANCE)
    if isinstance(expected, dict) and isinstance(actual, dict):
        return set(expected) == set(actual) and all(_equal(expected[key], actual[key]) for key in expected)
    if isinstance(expected, list) and isinstance(actual, list):
        return len(expected) == len(actual) and all(_equal(left, right) for left, right in zip(expected, actual))
    return type(expected) is type(actual) and expected == actual


def _expected_result_keys(task_type: str) -> set[str]:
    return {
        "T1_TREND": {"trend_class", "start_value", "end_value", "slope_per_hour"},
        "T2_CHANGE_POINT": {"change_detected", "change_timestamp", "change_magnitude"},
        "T3_OBSERVATION_ANOMALY": {"anomaly_present", "anomaly_types"},
        "T4_SENSOR_SUSPECT": {"sensor_suspect_evidence_present", "recommended_observation_state", "evidence_types"},
    }[task_type]


def _schema_valid(case: Stage4Case, parsed: dict[str, Any] | None) -> bool:
    if not isinstance(parsed, dict) or set(parsed) != {"case_id", "task_type", "analysis_status", "result", "answer"}:
        return False
    if parsed["case_id"] != case.public.case_id or parsed["task_type"] != case.public.task_type:
        return False
    if parsed["analysis_status"] not in FINAL_ANALYSIS_STATUSES or not isinstance(parsed["answer"], str):
        return False
    result = parsed["result"]
    if not isinstance(result, dict) or set(result) != _expected_result_keys(case.public.task_type):
        return False
    if case.public.task_type == "T1_TREND":
        if result["trend_class"] not in {"INCREASING", "DECREASING", "STABLE", "INSUFFICIENT", "CONFLICTING"}:
            return False
        if any(value is not None and (not isinstance(value, (int, float)) or isinstance(value, bool)) for value in (result["start_value"], result["end_value"], result["slope_per_hour"])):
            return False
    if case.public.task_type == "T2_CHANGE_POINT":
        if not isinstance(result["change_detected"], bool):
            return False
        if result["change_timestamp"] is not None and not isinstance(result["change_timestamp"], str):
            return False
        if result["change_magnitude"] is not None and (not isinstance(result["change_magnitude"], (int, float)) or isinstance(result["change_magnitude"], bool)):
            return False
    if case.public.task_type == "T3_OBSERVATION_ANOMALY":
        if not isinstance(result["anomaly_present"], bool) or not isinstance(result["anomaly_types"], list):
            return False
        fixed = {"PROGRAMMATIC_ANOMALY:TIMESTAMP_GAP_GT_20_MIN", "PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT"}
        tokens = result["anomaly_types"]
        if any(not isinstance(token, str) or (token not in fixed and not token.startswith("RECORDED_QC_EVENT:") or token == "RECORDED_QC_EVENT:") for token in tokens):
            return False
        if tokens != sorted(set(tokens)):
            return False
    if case.public.task_type == "T4_SENSOR_SUSPECT":
        if not isinstance(result["sensor_suspect_evidence_present"], bool):
            return False
        if result["recommended_observation_state"] not in {"VALID", "ANOMALOUS", "SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING"}:
            return False
        if not isinstance(result["evidence_types"], list):
            return False
        allowed = {
            "PUBLISHER_ZERO_ARTIFACT",
            "RECORDED_CALIBRATION",
            "RECORDED_OUTAGE",
            "RECORDED_HARDWARE_DAMAGE",
            "RECORDED_UNINSTALL_REINSTALL",
            "RECORDED_REINSTALL",
            "HANDHELD_COMPARISON_FLAG",
            "CONFLICTING_DUPLICATE_TIMESTAMP",
            "EXPLICIT_PUBLISHER_QC_FLAG",
        }
        if any(token not in allowed for token in result["evidence_types"]) or result["evidence_types"] != sorted(set(result["evidence_types"])):
            return False
    return True


def _timestamp_error(expected: Any, actual: Any) -> float | None:
    if expected is None and actual is None:
        return None
    if not isinstance(expected, str) or not isinstance(actual, str):
        return None
    try:
        return abs((datetime.strptime(actual, TIMESTAMP_FORMAT) - datetime.strptime(expected, TIMESTAMP_FORMAT)).total_seconds())
    except ValueError:
        return None


def evaluate_response(
    case: Stage4Case,
    baseline: str,
    parsed: dict[str, Any] | None,
    *,
    trace: ToolExecutionTrace | None = None,
    failure_type: str | None = None,
) -> Stage4Evaluation:
    if baseline not in {"B0", "B2"}:
        raise ValueError("Stage 4 evaluator only accepts B0 or B2")
    errors: list[str] = []
    schema_valid = _schema_valid(case, parsed)
    if not schema_valid:
        errors.append("FINAL_SCHEMA_INVALID")
    result = parsed.get("result") if schema_valid and parsed is not None else None
    structured_exact = bool(schema_valid and _equal(case.hidden.expected_final_result, result))
    status_correct = bool(schema_valid and parsed is not None and parsed["analysis_status"] == case.hidden.expected_analysis_status)
    if not structured_exact:
        errors.append("STRUCTURED_RESULT_NOT_EXACT")
    if not status_correct:
        errors.append("ANALYSIS_STATUS_INCORRECT")

    t1 = (
        bool(schema_valid and result is not None and result.get("trend_class") == case.hidden.expected_final_result["trend_class"])
        if case.public.task_type == "T1_TREND"
        else None
    )
    t2 = None
    t2_error = None
    t3 = structured_exact if case.public.task_type == "T3_OBSERVATION_ANOMALY" else None
    t4 = structured_exact if case.public.task_type == "T4_SENSOR_SUSPECT" else None
    if case.public.task_type == "T2_CHANGE_POINT":
        t2 = bool(schema_valid and result is not None and result.get("change_detected") == case.hidden.expected_final_result["change_detected"])
        if schema_valid and result is not None:
            t2_error = _timestamp_error(case.hidden.expected_final_result["change_timestamp"], result.get("change_timestamp"))

    if baseline == "B2":
        selection_accuracy = bool(trace and trace.tool_selection_correct)
        argument_accuracy = bool(trace and trace.argument_correct)
        valid_call = bool(trace and trace.valid_tool_call)
        no_tool = bool(trace and trace.no_tool_when_required)
        invalid_call = bool(trace and trace.invalid_tool_call)
        redundant_call = bool(trace and trace.redundant_tool_call)
        if trace and trace.tool_result is not None and schema_valid:
            consistency = _equal(_final_result(case.public.task_type, trace.tool_result.output), result)
        else:
            consistency = False
        if not consistency:
            errors.append("TOOL_OUTPUT_INCONSISTENT")
    else:
        selection_accuracy = argument_accuracy = valid_call = no_tool = invalid_call = redundant_call = consistency = None

    outcome = failure_type or ("PASS" if structured_exact and status_correct and (baseline == "B0" or consistency) else "MODEL_REASONING_FAILURE")
    if failure_type:
        errors.append(failure_type)
    return Stage4Evaluation(
        case.public.case_id,
        baseline,
        STAGE4_EVALUATOR_VERSION,
        outcome,
        schema_valid,
        structured_exact,
        status_correct,
        t1,
        t2,
        t2_error,
        t3,
        t4,
        selection_accuracy,
        argument_accuracy,
        valid_call,
        no_tool,
        invalid_call,
        redundant_call,
        consistency,
        tuple(dict.fromkeys(errors)),
    )


def _rate(values: Iterable[bool | None]) -> float | None:
    eligible = [value for value in values if value is not None]
    return (sum(bool(value) for value in eligible) / len(eligible)) if eligible else None


def _timestamp_error_summary(items: Iterable[dict[str, Any]]) -> dict[str, Any]:
    values = [
        float(item["evaluation"]["t2_change_timestamp_error_seconds"])
        for item in items
        if item["evaluation"]["t2_change_timestamp_error_seconds"] is not None
    ]
    return {
        "eligible_count": len(values),
        "mean_absolute_error": (sum(values) / len(values)) if values else None,
        "max_absolute_error": max(values) if values else None,
    }


def paired_summary(records: Iterable[dict[str, Any]]) -> dict[str, Any]:
    materialized = list(records)
    by_baseline: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in materialized:
        by_baseline[record["baseline"]].append(record)
    summary: dict[str, Any] = {"evaluator_version": STAGE4_EVALUATOR_VERSION, "descriptive_only": True, "significance_test": False}
    for baseline in ("B0", "B2"):
        items = by_baseline.get(baseline, [])
        summary[baseline] = {
            "case_count": len(items),
            "structured_result_exact_accuracy": _rate(item["evaluation"]["structured_result_exact_accuracy"] for item in items),
            "t1_trend_accuracy": _rate(item["evaluation"]["t1_trend_accuracy"] for item in items),
            "t2_change_detection_accuracy": _rate(item["evaluation"]["t2_change_detection_accuracy"] for item in items),
            "t2_change_timestamp_error_seconds": _timestamp_error_summary(items),
            "t3_anomaly_accuracy": _rate(item["evaluation"]["t3_anomaly_accuracy"] for item in items),
            "t4_sensor_suspect_accuracy": _rate(item["evaluation"]["t4_sensor_suspect_result_accuracy"] for item in items),
            "analysis_status_accuracy": _rate(item["evaluation"]["analysis_status_accuracy"] for item in items),
            "per_task_structured_result_exact_accuracy": {
                task: _rate(item["evaluation"]["structured_result_exact_accuracy"] for item in items if item["task_type"] == task)
                for task in ("T1_TREND", "T2_CHANGE_POINT", "T3_OBSERVATION_ANOMALY", "T4_SENSOR_SUSPECT")
            },
            "provider_failures": sum(item["evaluation"]["outcome"] == "PROVIDER_FAILURE" for item in items),
            "parse_failures": sum(item["evaluation"]["outcome"] == "PARSE_FAILURE" for item in items),
        }
    delta_metrics = (
        "structured_result_exact_accuracy",
        "t1_trend_accuracy",
        "t2_change_detection_accuracy",
        "t3_anomaly_accuracy",
        "t4_sensor_suspect_accuracy",
    )
    summary["paired_delta_b2_minus_b0"] = {
        metric: (
            summary["B2"][metric] - summary["B0"][metric]
            if summary["B2"][metric] is not None and summary["B0"][metric] is not None
            else None
        )
        for metric in delta_metrics
    }
    b0_time = summary["B0"]["t2_change_timestamp_error_seconds"]["mean_absolute_error"]
    b2_time = summary["B2"]["t2_change_timestamp_error_seconds"]["mean_absolute_error"]
    summary["paired_delta_b2_minus_b0"]["t2_change_timestamp_mean_absolute_error_seconds"] = (
        b2_time - b0_time if b0_time is not None and b2_time is not None else None
    )
    b2_items = by_baseline.get("B2", [])
    summary["B2_TOOL_USE"] = {
        "tool_selection_accuracy": _rate(item["evaluation"]["tool_selection_accuracy"] for item in b2_items),
        "argument_accuracy": _rate(item["evaluation"]["argument_accuracy"] for item in b2_items),
        "valid_tool_call_rate": _rate(item["evaluation"]["valid_tool_call"] for item in b2_items),
        "no_tool_when_required_rate": _rate(item["evaluation"]["no_tool_when_required"] for item in b2_items),
        "invalid_tool_call_rate": _rate(item["evaluation"]["invalid_tool_call"] for item in b2_items),
        "redundant_tool_call_rate": _rate(item["evaluation"]["redundant_tool_call"] for item in b2_items),
        "tool_output_consistency": _rate(item["evaluation"]["tool_output_consistency"] for item in b2_items),
    }
    return summary
