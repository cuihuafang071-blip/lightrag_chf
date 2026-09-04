"""Independent, no-LLM evaluator for Stage 3 cases and Observation Evidence."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from statistics import median
from typing import Any

from .benchmark import BenchmarkCase
from .data import DATASET_ID, DATASET_VERSION, DEVICE_ID, CanonicalWindow, DatasetError, FWIDataset, TIMESTAMP_FORMAT, VARIABLE_UNITS
from .evidence import REQUIRED_EVIDENCE_FIELDS, canonical_json, compute_evidence_hash, sha256_canonical, source_hash_from_records

EVALUATOR_VERSION = "stage3_evaluator_v1"

# Frozen copies are intentionally local to the evaluator execution surface.
EVAL_TREND_ARGS = {"edge_points": 3, "min_valid": 6, "stable_tolerance": {"DO": 0.10, "pH": 0.02, "temperature": 0.10}}
EVAL_CHANGE_ARGS = {"min_segment": 4, "min_valid": 8, "magnitude_threshold": {"DO": 1.0, "pH": 0.25, "temperature": 1.0}}
EVAL_ANOMALY_ARGS = {"gap_seconds": 1200, "publisher_qc": True, "zero_artifact": True}
EVAL_SENSOR_ARGS = {"publisher_zero_note": True, "recorded_events": True, "conflicting_duplicates": True, "handheld_qc": True, "publisher_qc_as_weak": True}


@dataclass(frozen=True)
class EvaluationResult:
    case_id: str
    evaluator_version: str
    passed: bool
    checks: dict[str, bool]
    errors: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _trend(window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any]]:
    points = window.valid_points(variable)
    if window.has_duplicate_conflict:
        return "CONFLICTING_INPUT", {"start_value": None, "end_value": None, "slope_per_hour": None, "trend_class": "CONFLICTING", "n_valid": len(points), "time_span_seconds": 0, "tool_status": "CONFLICTING_INPUT"}
    if not window.is_continuous:
        return "DISCONTINUOUS_INPUT", {"start_value": None, "end_value": None, "slope_per_hour": None, "trend_class": "INSUFFICIENT", "n_valid": len(points), "time_span_seconds": int(window.max_unique_gap.total_seconds()), "tool_status": "DISCONTINUOUS_INPUT"}
    if len(points) < EVAL_TREND_ARGS["min_valid"]:
        span = int((points[-1][0] - points[0][0]).total_seconds()) if len(points) > 1 else 0
        return "INSUFFICIENT", {"start_value": None, "end_value": None, "slope_per_hour": None, "trend_class": "INSUFFICIENT", "n_valid": len(points), "time_span_seconds": span, "tool_status": "INSUFFICIENT"}
    edge = EVAL_TREND_ARGS["edge_points"]
    start = float(median(item[1] for item in points[:edge]))
    end = float(median(item[1] for item in points[-edge:]))
    span = int((points[-1][0] - points[0][0]).total_seconds())
    slope = (end - start) / (span / 3600.0) if span else 0.0
    delta = end - start
    tolerance = EVAL_TREND_ARGS["stable_tolerance"][variable]
    direction = "STABLE" if abs(delta) <= tolerance else ("INCREASING" if delta > 0 else "DECREASING")
    return "SUCCESS", {"start_value": start, "end_value": end, "slope_per_hour": slope, "trend_class": direction, "n_valid": len(points), "time_span_seconds": span, "tool_status": "SUCCESS"}


def _change(window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any]]:
    points = window.valid_points(variable)
    base = {"change_detected": False, "change_timestamp": None, "change_index": None, "change_magnitude": None, "score": None, "n_valid": len(points)}
    if window.has_duplicate_conflict:
        return "CONFLICTING_INPUT", {**base, "tool_status": "CONFLICTING_INPUT"}
    if not window.is_continuous:
        return "DISCONTINUOUS_INPUT", {**base, "tool_status": "DISCONTINUOUS_INPUT"}
    if len(points) < EVAL_CHANGE_ARGS["min_valid"]:
        return "INSUFFICIENT", {**base, "tool_status": "INSUFFICIENT"}
    values = [item[1] for item in points]
    prefix = [0.0]
    for value in values:
        prefix.append(prefix[-1] + value)
    candidates = []
    minimum = EVAL_CHANGE_ARGS["min_segment"]
    for split in range(minimum, len(values) - minimum + 1):
        left = prefix[split] / split
        right = (prefix[-1] - prefix[split]) / (len(values) - split)
        candidates.append((abs(right - left), split, right - left))
    score, split, magnitude = max(candidates, key=lambda item: (item[0], -item[1]))
    detected = score >= EVAL_CHANGE_ARGS["magnitude_threshold"][variable]
    return "SUCCESS", {"change_detected": detected, "change_timestamp": points[split][0].strftime(TIMESTAMP_FORMAT) if detected else None, "change_index": split if detected else None, "change_magnitude": magnitude if detected else None, "score": score, "n_valid": len(points), "tool_status": "SUCCESS"}


def _anomaly(window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any]]:
    variable_qc_column = {"DO": "QC_Flag_DO", "pH": "QC_Flag_pH", "temperature": None}[variable]
    qc_columns = ["QC_Flag_DateTime"]
    if variable_qc_column is not None:
        qc_columns.append(variable_qc_column)
    flags: set[str] = set()
    affected: list[dict[str, Any]] = []
    for row in window.rows:
        row_flags = {
            token.strip()
            for column in qc_columns
            for token in row.qc_fields[column].split(";")
            if token.strip()
        }
        if row_flags:
            flags.update(row_flags)
            affected.append({**row.source_ref(), "reasons": sorted(row_flags)})
    types = [f"RECORDED_QC_EVENT:{flag}" for flag in sorted(flags)]
    if not window.is_continuous:
        types.append("PROGRAMMATIC_ANOMALY:TIMESTAMP_GAP_GT_20_MIN")
    for row in window.rows:
        if row.values[variable] == 0.0:
            types.append("PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT")
            affected.append({**row.source_ref(), "reasons": [f"ZERO_ARTIFACT:{variable}"]})
    status = "CONFLICTING_INPUT" if window.has_duplicate_conflict else "SUCCESS"
    return status, {"anomaly_present": bool(types), "anomaly_types": sorted(set(types)), "source_qc_flags": sorted(flags), "affected_rows": sorted(affected, key=lambda item: (item["file"], item["row_number"], item["reasons"])), "tool_status": status}


def _sensor(window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any]]:
    evidence: list[tuple[str, str, dict[str, Any]]] = []
    variable_qc_column = {"DO": "QC_Flag_DO", "pH": "QC_Flag_pH", "temperature": None}[variable]
    qc_columns = ["QC_Flag_DateTime"]
    if variable_qc_column is not None:
        qc_columns.append(variable_qc_column)
    flags = False
    for row in window.rows:
        if row.values[variable] == 0.0:
            evidence.append(("PUBLISHER_ZERO_ARTIFACT", "HARD_RECORDED", row.source_ref()))
        if row.duplicate_conflict:
            evidence.append(("CONFLICTING_DUPLICATE_TIMESTAMP", "OPERATIONAL", row.source_ref()))
        if any(row.qc_fields[column] for column in qc_columns):
            flags = True
            evidence.append(("EXPLICIT_PUBLISHER_QC_FLAG", "WEAK", row.source_ref()))
    for record in window.support_records:
        if record.record_type in {"CALIBRATION", "OUTAGE", "HARDWARE_DAMAGE", "UNINSTALL_REINSTALL", "REINSTALL"}:
            evidence.append((f"RECORDED_{record.record_type}", "HARD_RECORDED", record.source_ref()))
        elif record.record_type == "HANDHELD_COMPARISON" and record.raw_fields.get("QC_Flag", "").strip():
            evidence.append(("HANDHELD_COMPARISON_FLAG", "HARD_RECORDED", record.source_ref()))
    hard = any(item[1] == "HARD_RECORDED" for item in evidence)
    operational = any(item[1] == "OPERATIONAL" for item in evidence)
    recommended = "SENSOR_SUSPECTED" if hard else ("CONFLICTING" if window.has_duplicate_conflict else ("ANOMALOUS" if flags else "VALID"))
    authority = "HARD_RECORDED" if hard else ("OPERATIONAL" if operational else ("WEAK" if evidence else "WEAK"))
    affected = sorted({(item[2]["file"], item[2]["row_number"], item[2]["timestamp"]) for item in evidence})
    return "SUCCESS", {"sensor_suspect_evidence_present": bool(evidence), "evidence_types": sorted({item[0] for item in evidence}), "evidence_authority": authority, "affected_rows": [{"file": file, "row_number": row, "timestamp": timestamp} for file, row, timestamp in affected], "recommended_observation_state": recommended, "tool_status": "SUCCESS"}


def _observation_state(primary_status: str, primary_output: dict[str, Any], primary_args: dict[str, Any], anomaly: dict[str, Any], sensor: dict[str, Any]) -> str:
    if sensor["recommended_observation_state"] == "SENSOR_SUSPECTED":
        return "SENSOR_SUSPECTED"
    min_valid = primary_args.get("min_valid")
    n_valid = primary_output.get("n_valid")
    numerically_insufficient = isinstance(min_valid, int) and isinstance(n_valid, int) and n_valid < min_valid
    if primary_status in {"INSUFFICIENT", "DISCONTINUOUS_INPUT", "INVALID_ARGUMENT"} or numerically_insufficient:
        return "INSUFFICIENT"
    if primary_status == "CONFLICTING_INPUT" or sensor["recommended_observation_state"] == "CONFLICTING":
        return "CONFLICTING"
    if anomaly["anomaly_present"] or sensor["recommended_observation_state"] == "ANOMALOUS":
        return "ANOMALOUS"
    return "VALID"


def _primary_recompute(window: CanonicalWindow, variable: str, tool_name: str) -> tuple[str, dict[str, Any], dict[str, Any]]:
    if tool_name == "stage3_endpoint_median_trend":
        status, output = _trend(window, variable)
        args = EVAL_TREND_ARGS
    elif tool_name == "stage3_single_mean_shift":
        status, output = _change(window, variable)
        args = EVAL_CHANGE_ARGS
    elif tool_name == "stage3_qc_anomaly_extract":
        status, output = _anomaly(window, variable)
        args = EVAL_ANOMALY_ARGS
    elif tool_name == "stage3_sensor_suspect_extract":
        status, output = _sensor(window, variable)
        args = EVAL_SENSOR_ARGS
    else:
        raise DatasetError(f"unknown evaluator tool: {tool_name}")
    return status, output, args


class IndependentEvaluator:
    def __init__(self, dataset: FWIDataset) -> None:
        self.dataset = dataset

    def evaluate(self, case: BenchmarkCase, evidence: dict[str, Any]) -> EvaluationResult:
        checks: dict[str, bool] = {}
        errors: list[str] = []

        def check(name: str, condition: bool, message: str) -> None:
            checks[name] = bool(condition)
            if not condition:
                errors.append(message)

        check("evidence_required_fields", set(evidence) == set(REQUIRED_EVIDENCE_FIELDS), "Observation Evidence fields are missing or unexpected")
        check("dataset_identity", evidence.get("dataset_id") == DATASET_ID and evidence.get("dataset_version") == DATASET_VERSION, "dataset identity mismatch")
        check("case_binding", evidence.get("pond_id") == case.public.pond_id and evidence.get("window_id") == case.public.window_id and evidence.get("variable") == case.public.variable, "case/evidence binding mismatch")
        check("device_identity", evidence.get("device_id") == DEVICE_ID, "pond ID must not be used as device ID")
        check("unit", evidence.get("unit") == VARIABLE_UNITS.get(case.public.variable), "unit mismatch")
        check("time_bounds", evidence.get("start_timestamp") == case.public.start_timestamp and evidence.get("end_timestamp") == case.public.end_timestamp, "window time bounds mismatch")

        evidence_identity = {
            "dataset_id": evidence.get("dataset_id"),
            "dataset_version": evidence.get("dataset_version"),
            "pond_id": evidence.get("pond_id"),
            "window_id": evidence.get("window_id"),
            "variable": evidence.get("variable"),
            "tool_name": evidence.get("tool_name"),
            "tool_version": evidence.get("tool_version"),
            "tool_args": evidence.get("tool_args"),
            "source_hash": evidence.get("source_hash"),
        }
        expected_evidence_id = f"oe_{sha256_canonical(evidence_identity)[:24]}"
        check("evidence_id", evidence.get("evidence_id") == expected_evidence_id, "evidence ID fails deterministic recomputation")

        try:
            actual_refs = sorted(evidence.get("source_rows", []), key=canonical_json)
            expected_refs = sorted(case.hidden.ground_truth_source, key=canonical_json)
            exact_source_set = canonical_json(actual_refs) == canonical_json(expected_refs)
        except (TypeError, ValueError):
            exact_source_set = False
        check("exact_source_set", exact_source_set, "evidence source rows differ from the sealed case source set")

        window: CanonicalWindow | None = None
        try:
            window = self.dataset.window_from_source_refs(
                case.public.pond_id,
                datetime.strptime(case.public.start_timestamp, TIMESTAMP_FORMAT),
                datetime.strptime(case.public.end_timestamp, TIMESTAMP_FORMAT),
                evidence.get("source_rows", []),
            )
            check("source_binding", True, "")
            check("source_hash", source_hash_from_records(window.source_records()) == evidence.get("source_hash"), "source hash mismatch")
        except (DatasetError, ValueError, TypeError) as exc:
            check("source_binding", False, f"source binding failed: {exc}")
            check("source_hash", False, "source hash could not be recomputed")

        check("evidence_hash", compute_evidence_hash(evidence) == evidence.get("evidence_hash"), "evidence hash mismatch")
        oracle = case.hidden.tool_oracle
        allowed = set(oracle["required_tool_set"]) | set(oracle["allowed_equivalent_tools"])
        check("tool_name", evidence.get("tool_name") in allowed, "tool selection mismatch")
        check("tool_version", evidence.get("tool_version") == "stage3_v1", "tool version mismatch")
        check("tool_args", evidence.get("tool_args") == oracle["expected_argument_constraints"], "tool arguments mismatch")
        check("tool_status_oracle", evidence.get("tool_status") == oracle["expected_tool_status"], "tool status does not match sealed reference")

        if window is not None and evidence.get("tool_name") in allowed:
            try:
                status, output, eval_args = _primary_recompute(window, case.public.variable, evidence["tool_name"])
                _, anomaly = _anomaly(window, case.public.variable)
                _, sensor = _sensor(window, case.public.variable)
                state = _observation_state(status, output, eval_args, anomaly, sensor)
                expected_qc_state = {
                    "observation_state": state,
                    "anomaly_present": bool(anomaly.get("anomaly_present")),
                    "anomaly_types": anomaly.get("anomaly_types", []),
                    "sensor_suspect_evidence_present": bool(sensor.get("sensor_suspect_evidence_present")),
                    "sensor_evidence_types": sensor.get("evidence_types", []),
                    "continuity_rule": "STAGE3_V1_OPERATIONAL_WINDOW_CONTINUITY_RULE",
                }
                check("independent_args", evidence.get("tool_args") == eval_args, "tool args fail evaluator contract")
                check("independent_tool_status", evidence.get("tool_status") == status, "tool status fails independent recomputation")
                check("tool_output_consistency", evidence.get("tool_output") == output, "tool output fails independent recomputation")
                check("sealed_temporal_result", output == case.hidden.expected_temporal_result, "tool output differs from benchmark reference surface")
                check("derived_observation_state", evidence.get("qc_state", {}).get("observation_state") == state, "evidence observation state fails independent derivation")
                check("full_qc_state", evidence.get("qc_state") == expected_qc_state, "evidence QC state fails independent exact recomputation")
                check("expected_observation_state", state == case.hidden.expected_observation_state, "derived state differs from hidden expected state")
            except (DatasetError, KeyError, TypeError, ValueError) as exc:
                for name in ("independent_args", "independent_tool_status", "tool_output_consistency", "sealed_temporal_result", "derived_observation_state", "full_qc_state", "expected_observation_state"):
                    check(name, False, f"independent recomputation failed: {exc}")
        else:
            for name in ("independent_args", "independent_tool_status", "tool_output_consistency", "sealed_temporal_result", "derived_observation_state", "full_qc_state", "expected_observation_state"):
                check(name, False, "independent recomputation unavailable")
        return EvaluationResult(case.public.case_id, EVALUATOR_VERSION, all(checks.values()), checks, tuple(errors))
