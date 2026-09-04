"""Frozen, deterministic Stage 3 temporal and observation-side tools."""

from __future__ import annotations

from dataclasses import dataclass
from statistics import median
from typing import Any, Callable

from .data import CanonicalWindow, VARIABLE_UNITS, UnknownVariableError

TOOL_VERSION = "stage3_v1"

TREND_TOOL_NAME = "stage3_endpoint_median_trend"
CHANGE_POINT_TOOL_NAME = "stage3_single_mean_shift"
ANOMALY_TOOL_NAME = "stage3_qc_anomaly_extract"
SENSOR_TOOL_NAME = "stage3_sensor_suspect_extract"

TREND_ARGS = {
    "edge_points": 3,
    "min_valid": 6,
    "stable_tolerance": {"DO": 0.10, "pH": 0.02, "temperature": 0.10},
}
CHANGE_POINT_ARGS = {
    "min_segment": 4,
    "min_valid": 8,
    "magnitude_threshold": {"DO": 1.0, "pH": 0.25, "temperature": 1.0},
}
ANOMALY_ARGS = {"gap_seconds": 1200, "publisher_qc": True, "zero_artifact": True}
SENSOR_ARGS = {
    "publisher_zero_note": True,
    "recorded_events": True,
    "conflicting_duplicates": True,
    "handheld_qc": True,
    "publisher_qc_as_weak": True,
}


@dataclass(frozen=True)
class ToolResult:
    tool_name: str
    tool_version: str
    tool_args: dict[str, Any]
    tool_status: str
    output: dict[str, Any]


def _invalid_result(name: str, args: dict[str, Any], message: str) -> ToolResult:
    output = {"tool_status": "INVALID_ARGUMENT", "error": message}
    return ToolResult(name, TOOL_VERSION, args, "INVALID_ARGUMENT", output)


def _validate_variable(variable: str) -> str | None:
    if variable not in VARIABLE_UNITS:
        return f"unknown variable: {variable}"
    return None


def _validate_args(actual: dict[str, Any] | None, frozen: dict[str, Any]) -> tuple[dict[str, Any], str | None]:
    args = frozen if actual is None else actual
    if args != frozen:
        return args, "arguments do not match the frozen Stage 3 V1 contract"
    return args, None


def trend_tool(window: CanonicalWindow, variable: str, args: dict[str, Any] | None = None) -> ToolResult:
    frozen_args, error = _validate_args(args, TREND_ARGS)
    error = error or _validate_variable(variable)
    if error:
        return _invalid_result(TREND_TOOL_NAME, frozen_args, error)
    points = window.valid_points(variable)
    if window.has_duplicate_conflict:
        output = {
            "start_value": None,
            "end_value": None,
            "slope_per_hour": None,
            "trend_class": "CONFLICTING",
            "n_valid": len(points),
            "time_span_seconds": 0,
            "tool_status": "CONFLICTING_INPUT",
        }
        return ToolResult(TREND_TOOL_NAME, TOOL_VERSION, frozen_args, "CONFLICTING_INPUT", output)
    if not window.is_continuous:
        status = "DISCONTINUOUS_INPUT"
        output = {
            "start_value": None,
            "end_value": None,
            "slope_per_hour": None,
            "trend_class": "INSUFFICIENT",
            "n_valid": len(points),
            "time_span_seconds": int(window.max_unique_gap.total_seconds()),
            "tool_status": status,
        }
        return ToolResult(TREND_TOOL_NAME, TOOL_VERSION, frozen_args, status, output)
    min_valid = frozen_args["min_valid"]
    if len(points) < min_valid:
        output = {
            "start_value": None,
            "end_value": None,
            "slope_per_hour": None,
            "trend_class": "INSUFFICIENT",
            "n_valid": len(points),
            "time_span_seconds": int((points[-1][0] - points[0][0]).total_seconds()) if len(points) > 1 else 0,
            "tool_status": "INSUFFICIENT",
        }
        return ToolResult(TREND_TOOL_NAME, TOOL_VERSION, frozen_args, "INSUFFICIENT", output)
    edge_points = frozen_args["edge_points"]
    start_value = float(median(point[1] for point in points[:edge_points]))
    end_value = float(median(point[1] for point in points[-edge_points:]))
    span_seconds = int((points[-1][0] - points[0][0]).total_seconds())
    slope = (end_value - start_value) / (span_seconds / 3600.0) if span_seconds else 0.0
    delta = end_value - start_value
    tolerance = frozen_args["stable_tolerance"][variable]
    trend_class = "STABLE" if abs(delta) <= tolerance else ("INCREASING" if delta > 0 else "DECREASING")
    output = {
        "start_value": start_value,
        "end_value": end_value,
        "slope_per_hour": slope,
        "trend_class": trend_class,
        "n_valid": len(points),
        "time_span_seconds": span_seconds,
        "tool_status": "SUCCESS",
    }
    return ToolResult(TREND_TOOL_NAME, TOOL_VERSION, frozen_args, "SUCCESS", output)


def change_point_tool(window: CanonicalWindow, variable: str, args: dict[str, Any] | None = None) -> ToolResult:
    frozen_args, error = _validate_args(args, CHANGE_POINT_ARGS)
    error = error or _validate_variable(variable)
    if error:
        return _invalid_result(CHANGE_POINT_TOOL_NAME, frozen_args, error)
    points = window.valid_points(variable)
    base = {
        "change_detected": False,
        "change_timestamp": None,
        "change_index": None,
        "change_magnitude": None,
        "score": None,
        "n_valid": len(points),
    }
    if window.has_duplicate_conflict:
        output = {**base, "tool_status": "CONFLICTING_INPUT"}
        return ToolResult(CHANGE_POINT_TOOL_NAME, TOOL_VERSION, frozen_args, "CONFLICTING_INPUT", output)
    if not window.is_continuous:
        output = {**base, "tool_status": "DISCONTINUOUS_INPUT"}
        return ToolResult(CHANGE_POINT_TOOL_NAME, TOOL_VERSION, frozen_args, "DISCONTINUOUS_INPUT", output)
    if len(points) < frozen_args["min_valid"]:
        output = {**base, "tool_status": "INSUFFICIENT"}
        return ToolResult(CHANGE_POINT_TOOL_NAME, TOOL_VERSION, frozen_args, "INSUFFICIENT", output)
    values = [point[1] for point in points]
    prefix = [0.0]
    for value in values:
        prefix.append(prefix[-1] + value)
    min_segment = frozen_args["min_segment"]
    candidates: list[tuple[float, int, float]] = []
    for split in range(min_segment, len(values) - min_segment + 1):
        left_mean = prefix[split] / split
        right_mean = (prefix[-1] - prefix[split]) / (len(values) - split)
        magnitude = right_mean - left_mean
        candidates.append((abs(magnitude), split, magnitude))
    score, split, magnitude = max(candidates, key=lambda item: (item[0], -item[1]))
    detected = score >= frozen_args["magnitude_threshold"][variable]
    output = {
        "change_detected": detected,
        "change_timestamp": points[split][0].strftime("%Y-%m-%d %H:%M:%S") if detected else None,
        "change_index": split if detected else None,
        "change_magnitude": magnitude if detected else None,
        "score": score,
        "n_valid": len(points),
        "tool_status": "SUCCESS",
    }
    return ToolResult(CHANGE_POINT_TOOL_NAME, TOOL_VERSION, frozen_args, "SUCCESS", output)


def _qc_tokens(window: CanonicalWindow, variable: str) -> tuple[list[str], list[dict[str, Any]]]:
    variable_qc_column = {"DO": "QC_Flag_DO", "pH": "QC_Flag_pH", "temperature": None}[variable]
    qc_columns = ["QC_Flag_DateTime"]
    if variable_qc_column is not None:
        qc_columns.append(variable_qc_column)
    flags: set[str] = set()
    affected: list[dict[str, Any]] = []
    for row in window.rows:
        row_flags: set[str] = set()
        for column in qc_columns:
            value = row.qc_fields[column]
            row_flags.update(token.strip() for token in value.split(";") if token.strip())
        if row_flags:
            flags.update(row_flags)
            affected.append({**row.source_ref(), "reasons": sorted(row_flags)})
    return sorted(flags), affected


def anomaly_tool(window: CanonicalWindow, variable: str, args: dict[str, Any] | None = None) -> ToolResult:
    frozen_args, error = _validate_args(args, ANOMALY_ARGS)
    error = error or _validate_variable(variable)
    if error:
        return _invalid_result(ANOMALY_TOOL_NAME, frozen_args, error)
    flags, affected = _qc_tokens(window, variable)
    anomaly_types = [f"RECORDED_QC_EVENT:{flag}" for flag in flags]
    if not window.is_continuous:
        anomaly_types.append("PROGRAMMATIC_ANOMALY:TIMESTAMP_GAP_GT_20_MIN")
    for row in window.rows:
        if row.values[variable] == 0.0:
            anomaly_types.append("PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT")
            affected.append({**row.source_ref(), "reasons": [f"ZERO_ARTIFACT:{variable}"]})
    anomaly_types = sorted(set(anomaly_types))
    status = "CONFLICTING_INPUT" if window.has_duplicate_conflict else "SUCCESS"
    output = {
        "anomaly_present": bool(anomaly_types),
        "anomaly_types": anomaly_types,
        "source_qc_flags": flags,
        "affected_rows": sorted(affected, key=lambda item: (item["file"], item["row_number"], item["reasons"])),
        "tool_status": status,
    }
    return ToolResult(ANOMALY_TOOL_NAME, TOOL_VERSION, frozen_args, status, output)


def sensor_suspect_tool(window: CanonicalWindow, variable: str, args: dict[str, Any] | None = None) -> ToolResult:
    frozen_args, error = _validate_args(args, SENSOR_ARGS)
    error = error or _validate_variable(variable)
    if error:
        return _invalid_result(SENSOR_TOOL_NAME, frozen_args, error)
    flags, qc_affected = _qc_tokens(window, variable)
    evidence: list[tuple[str, str, dict[str, Any]]] = []
    if any(row.values[variable] == 0.0 for row in window.rows):
        for row in window.rows:
            if row.values[variable] == 0.0:
                evidence.append(("PUBLISHER_ZERO_ARTIFACT", "HARD_RECORDED", row.source_ref()))
    for record in window.support_records:
        if record.record_type in {"CALIBRATION", "OUTAGE", "HARDWARE_DAMAGE", "UNINSTALL_REINSTALL", "REINSTALL"}:
            evidence.append((f"RECORDED_{record.record_type}", "HARD_RECORDED", record.source_ref()))
        elif record.record_type == "HANDHELD_COMPARISON" and record.raw_fields.get("QC_Flag", "").strip():
            evidence.append(("HANDHELD_COMPARISON_FLAG", "HARD_RECORDED", record.source_ref()))
    if window.has_duplicate_conflict:
        for row in window.rows:
            if row.duplicate_conflict:
                evidence.append(("CONFLICTING_DUPLICATE_TIMESTAMP", "OPERATIONAL", row.source_ref()))
    if flags:
        for affected in qc_affected:
            evidence.append(
                (
                    "EXPLICIT_PUBLISHER_QC_FLAG",
                    "WEAK",
                    {key: affected[key] for key in ("file", "row_number", "timestamp")},
                )
            )
    authorities = {item[1] for item in evidence}
    if any(item[0] == "PUBLISHER_ZERO_ARTIFACT" or item[0].startswith("RECORDED_") or item[0] == "HANDHELD_COMPARISON_FLAG" for item in evidence):
        recommended = "SENSOR_SUSPECTED"
    elif window.has_duplicate_conflict:
        recommended = "CONFLICTING"
    elif flags:
        recommended = "ANOMALOUS"
    else:
        recommended = "VALID"
    authority = "HARD_RECORDED" if "HARD_RECORDED" in authorities else ("OPERATIONAL" if "OPERATIONAL" in authorities else ("WEAK" if "WEAK" in authorities else "WEAK"))
    output = {
        "sensor_suspect_evidence_present": bool(evidence),
        "evidence_types": sorted({item[0] for item in evidence}),
        "evidence_authority": authority,
        "affected_rows": sorted({(item[2]["file"], item[2]["row_number"], item[2]["timestamp"]) for item in evidence}),
        "recommended_observation_state": recommended,
        "tool_status": "SUCCESS",
    }
    output["affected_rows"] = [
        {"file": file, "row_number": row, "timestamp": timestamp}
        for file, row, timestamp in output["affected_rows"]
    ]
    return ToolResult(SENSOR_TOOL_NAME, TOOL_VERSION, frozen_args, "SUCCESS", output)


TOOL_DISPATCH: dict[str, Callable[[CanonicalWindow, str, dict[str, Any] | None], ToolResult]] = {
    TREND_TOOL_NAME: trend_tool,
    CHANGE_POINT_TOOL_NAME: change_point_tool,
    ANOMALY_TOOL_NAME: anomaly_tool,
    SENSOR_TOOL_NAME: sensor_suspect_tool,
}


def run_tool(name: str, window: CanonicalWindow, variable: str, args: dict[str, Any] | None = None) -> ToolResult:
    try:
        tool = TOOL_DISPATCH[name]
    except KeyError:
        return _invalid_result(name, args or {}, f"unknown tool: {name}")
    try:
        return tool(window, variable, args)
    except UnknownVariableError as exc:
        return _invalid_result(name, args or {}, str(exc))
