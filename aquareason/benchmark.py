"""Small bounded Stage 3 internal-validation case builder."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from statistics import median
from typing import Any

from .data import DATASET_ID, CanonicalRow, CanonicalWindow, FWIDataset, TIMESTAMP_FORMAT
from .evidence import sha256_canonical
from .tools import (
    ANOMALY_ARGS,
    ANOMALY_TOOL_NAME,
    CHANGE_POINT_ARGS,
    CHANGE_POINT_TOOL_NAME,
    SENSOR_ARGS,
    SENSOR_TOOL_NAME,
    TOOL_VERSION,
    TREND_ARGS,
    TREND_TOOL_NAME,
)

PUBLIC_CASE_FIELDS = (
    "case_id",
    "dataset_id",
    "window_id",
    "task_type",
    "question",
    "knowledge_required",
    "pond_id",
    "variable",
    "start_timestamp",
    "end_timestamp",
)
RUNTIME_PROTOCOL_FIELDS = ("retrieval_available",)
HIDDEN_GOLD_FIELDS = (
    "ground_truth_level",
    "ground_truth_source",
    "ground_truth_target",
    "tool_oracle",
    "expected_temporal_result",
    "expected_observation_state",
    "expected_knowledge_state",
    "expected_action",
    "expected_answer_scope",
)
HIDDEN_LEAK_KEYS = frozenset(
    {
        *HIDDEN_GOLD_FIELDS,
        "UNKNOWN-target",
        "required_tool_set",
        "allowed_equivalent_tools",
        "expected_argument_constraints",
    }
)


@dataclass(frozen=True)
class PublicCase:
    case_id: str
    dataset_id: str
    window_id: str
    task_type: str
    question: str
    knowledge_required: str
    pond_id: str
    variable: str
    start_timestamp: str
    end_timestamp: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class RuntimeProtocol:
    retrieval_available: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class HiddenGold:
    ground_truth_level: str
    ground_truth_source: list[dict[str, Any]]
    ground_truth_target: str
    tool_oracle: dict[str, Any]
    expected_temporal_result: dict[str, Any]
    expected_observation_state: str
    expected_knowledge_state: None
    expected_action: str
    expected_answer_scope: str | None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class BenchmarkCase:
    public: PublicCase
    runtime: RuntimeProtocol
    hidden: HiddenGold

    def model_visible_payload(self) -> dict[str, Any]:
        payload = self.public.to_dict()
        assert_no_hidden_gold(payload)
        return payload

    def runtime_payload(self) -> dict[str, Any]:
        payload = self.runtime.to_dict()
        assert_no_hidden_gold(payload)
        return payload


@dataclass(frozen=True)
class BuiltBenchmark:
    cases: tuple[BenchmarkCase, ...]
    windows: dict[str, CanonicalWindow]
    formal_split_created: bool = False
    benchmark_status: str = "STAGE3_INTERNAL_VALIDATION_ONLY"


def assert_no_hidden_gold(payload: dict[str, Any]) -> None:
    def walk(value: Any) -> None:
        if isinstance(value, dict):
            leaked = HIDDEN_LEAK_KEYS.intersection(value)
            if leaked:
                raise ValueError(f"hidden gold leakage: {sorted(leaked)}")
            for item in value.values():
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(payload)


def _window_id(window: CanonicalWindow) -> str:
    identity = {
        "dataset_id": DATASET_ID,
        "pond_id": window.pond_id,
        "start": window.start_timestamp.strftime(TIMESTAMP_FORMAT),
        "end": window.end_timestamp.strftime(TIMESTAMP_FORMAT),
        "source_rows": [row.source_ref() for row in window.source_records()],
    }
    return f"win_{sha256_canonical(identity)[:24]}"


def _trend_reference(window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any]]:
    points = window.valid_points(variable)
    if window.has_duplicate_conflict:
        return "CONFLICTING_INPUT", {
            "start_value": None,
            "end_value": None,
            "slope_per_hour": None,
            "trend_class": "CONFLICTING",
            "n_valid": len(points),
            "time_span_seconds": 0,
            "tool_status": "CONFLICTING_INPUT",
        }
    if not window.is_continuous:
        return "DISCONTINUOUS_INPUT", {
            "start_value": None,
            "end_value": None,
            "slope_per_hour": None,
            "trend_class": "INSUFFICIENT",
            "n_valid": len(points),
            "time_span_seconds": int(window.max_unique_gap.total_seconds()),
            "tool_status": "DISCONTINUOUS_INPUT",
        }
    if len(points) < TREND_ARGS["min_valid"]:
        return "INSUFFICIENT", {
            "start_value": None,
            "end_value": None,
            "slope_per_hour": None,
            "trend_class": "INSUFFICIENT",
            "n_valid": len(points),
            "time_span_seconds": int((points[-1][0] - points[0][0]).total_seconds()) if len(points) > 1 else 0,
            "tool_status": "INSUFFICIENT",
        }
    edge = TREND_ARGS["edge_points"]
    start_value = float(median(point[1] for point in points[:edge]))
    end_value = float(median(point[1] for point in points[-edge:]))
    span = int((points[-1][0] - points[0][0]).total_seconds())
    slope = (end_value - start_value) / (span / 3600.0) if span else 0.0
    delta = end_value - start_value
    tolerance = TREND_ARGS["stable_tolerance"][variable]
    trend_class = "STABLE" if abs(delta) <= tolerance else ("INCREASING" if delta > 0 else "DECREASING")
    return "SUCCESS", {
        "start_value": start_value,
        "end_value": end_value,
        "slope_per_hour": slope,
        "trend_class": trend_class,
        "n_valid": len(points),
        "time_span_seconds": span,
        "tool_status": "SUCCESS",
    }


def _change_reference(window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any]]:
    points = window.valid_points(variable)
    base = {"change_detected": False, "change_timestamp": None, "change_index": None, "change_magnitude": None, "score": None, "n_valid": len(points)}
    if window.has_duplicate_conflict:
        return "CONFLICTING_INPUT", {**base, "tool_status": "CONFLICTING_INPUT"}
    if not window.is_continuous:
        return "DISCONTINUOUS_INPUT", {**base, "tool_status": "DISCONTINUOUS_INPUT"}
    if len(points) < CHANGE_POINT_ARGS["min_valid"]:
        return "INSUFFICIENT", {**base, "tool_status": "INSUFFICIENT"}
    values = [point[1] for point in points]
    prefix = [0.0]
    for value in values:
        prefix.append(prefix[-1] + value)
    candidates = []
    minimum = CHANGE_POINT_ARGS["min_segment"]
    for split in range(minimum, len(values) - minimum + 1):
        left = prefix[split] / split
        right = (prefix[-1] - prefix[split]) / (len(values) - split)
        candidates.append((abs(right - left), split, right - left))
    score, split, magnitude = max(candidates, key=lambda item: (item[0], -item[1]))
    detected = score >= CHANGE_POINT_ARGS["magnitude_threshold"][variable]
    return "SUCCESS", {
        "change_detected": detected,
        "change_timestamp": points[split][0].strftime(TIMESTAMP_FORMAT) if detected else None,
        "change_index": split if detected else None,
        "change_magnitude": magnitude if detected else None,
        "score": score,
        "n_valid": len(points),
        "tool_status": "SUCCESS",
    }


def _anomaly_reference(window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any]]:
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
    anomaly_types = [f"RECORDED_QC_EVENT:{flag}" for flag in sorted(flags)]
    if not window.is_continuous:
        anomaly_types.append("PROGRAMMATIC_ANOMALY:TIMESTAMP_GAP_GT_20_MIN")
    for row in window.rows:
        if row.values[variable] == 0.0:
            anomaly_types.append("PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT")
            affected.append({**row.source_ref(), "reasons": [f"ZERO_ARTIFACT:{variable}"]})
    status = "CONFLICTING_INPUT" if window.has_duplicate_conflict else "SUCCESS"
    return status, {
        "anomaly_present": bool(anomaly_types),
        "anomaly_types": sorted(set(anomaly_types)),
        "source_qc_flags": sorted(flags),
        "affected_rows": sorted(affected, key=lambda item: (item["file"], item["row_number"], item["reasons"])),
        "tool_status": status,
    }


def _sensor_reference(window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any]]:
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
    if hard:
        recommended = "SENSOR_SUSPECTED"
    elif window.has_duplicate_conflict:
        recommended = "CONFLICTING"
    elif flags:
        recommended = "ANOMALOUS"
    else:
        recommended = "VALID"
    authority = "HARD_RECORDED" if hard else ("OPERATIONAL" if operational else ("WEAK" if evidence else "WEAK"))
    affected = sorted({(item[2]["file"], item[2]["row_number"], item[2]["timestamp"]) for item in evidence})
    return "SUCCESS", {
        "sensor_suspect_evidence_present": bool(evidence),
        "evidence_types": sorted({item[0] for item in evidence}),
        "evidence_authority": authority,
        "affected_rows": [{"file": file, "row_number": row, "timestamp": timestamp} for file, row, timestamp in affected],
        "recommended_observation_state": recommended,
        "tool_status": "SUCCESS",
    }


def _expected_state(window: CanonicalWindow, variable: str, primary_status: str, expected_output: dict[str, Any], args: dict[str, Any]) -> str:
    _, sensor = _sensor_reference(window, variable)
    if sensor["recommended_observation_state"] == "SENSOR_SUSPECTED":
        return "SENSOR_SUSPECTED"
    min_valid = args.get("min_valid")
    n_valid = expected_output.get("n_valid")
    numerically_insufficient = isinstance(min_valid, int) and isinstance(n_valid, int) and n_valid < min_valid
    if primary_status in {"INSUFFICIENT", "DISCONTINUOUS_INPUT", "INVALID_ARGUMENT"} or numerically_insufficient:
        return "INSUFFICIENT"
    if primary_status == "CONFLICTING_INPUT" or sensor["recommended_observation_state"] == "CONFLICTING":
        return "CONFLICTING"
    _, anomaly = _anomaly_reference(window, variable)
    if anomaly["anomaly_present"] or sensor["recommended_observation_state"] == "ANOMALOUS":
        return "ANOMALOUS"
    return "VALID"


def _window_from_rows(dataset: FWIDataset, rows: list[CanonicalRow], *, enforce_continuity: bool = True) -> CanonicalWindow:
    start = min(row.timestamp_parsed for row in rows)
    end = max(row.timestamp_parsed for row in rows)
    return dataset.window(rows[0].pond_id, start, end, enforce_continuity=enforce_continuity)


class Stage3BenchmarkBuilder:
    """Build exactly the bounded natural-data cases needed for technical closure."""

    def __init__(self, dataset: FWIDataset) -> None:
        self.dataset = dataset

    def _clean_windows(self, size: int = 24) -> list[CanonicalWindow]:
        windows: list[CanonicalWindow] = []
        for pond_id in self.dataset.pond_ids:
            rows = self.dataset.rows_by_pond[pond_id]
            for start in range(0, max(0, len(rows) - size + 1), size):
                chunk = list(rows[start : start + size])
                if len(chunk) != size:
                    continue
                window = _window_from_rows(self.dataset, chunk, enforce_continuity=False)
                if window.is_continuous and not window.has_duplicate_conflict and not any(any(row.qc_fields.values()) or any(value == 0.0 for value in row.values.values()) for row in window.rows):
                    windows.append(window)
                    if len(windows) >= 100:
                        return windows
        return windows

    def _select_windows(self) -> list[tuple[str, str, CanonicalWindow, str, str, str]]:
        clean = self._clean_windows()
        if not clean:
            raise RuntimeError("no clean natural window available")
        normal = clean[0]
        change = next((window for window in clean if _change_reference(window, "DO")[1]["change_detected"]), clean[1] if len(clean) > 1 else clean[0])

        qc_row = next(
            row
            for row in self.dataset.all_rows()
            if row.qc_fields["QC_Flag_DO"] and "time_gap_>20min" not in row.qc_fields["QC_Flag_DateTime"]
        )
        qc_variable = "DO"
        qc_window = _window_from_rows(self.dataset, [qc_row])

        gap_window: CanonicalWindow | None = None
        for pond_id in self.dataset.pond_ids:
            unique: list[CanonicalRow] = []
            seen = set()
            for row in self.dataset.rows_by_pond[pond_id]:
                if row.timestamp_parsed not in seen:
                    unique.append(row)
                    seen.add(row.timestamp_parsed)
            for left, right in zip(unique, unique[1:]):
                if (right.timestamp_parsed - left.timestamp_parsed).total_seconds() > 1200:
                    gap_window = _window_from_rows(self.dataset, [left, right], enforce_continuity=False)
                    break
            if gap_window:
                break
        if gap_window is None:
            raise RuntimeError("no natural gap case available")

        zero_row = next(row for row in self.dataset.all_rows() if any(value == 0.0 for value in row.values.values()))
        zero_variable = next(name for name, value in zero_row.values.items() if value == 0.0)
        zero_window = _window_from_rows(self.dataset, [zero_row], enforce_continuity=False)

        maintenance_record = next(record for record in self.dataset.support_records if record.record_type == "CALIBRATION")
        maintenance_rows = [
            row for row in self.dataset.rows_by_pond[maintenance_record.pond_id]
            if maintenance_record.event_start <= row.timestamp_parsed <= maintenance_record.event_end and all(value != 0.0 for value in row.values.values())
        ][:6]
        if not maintenance_rows:
            raise RuntimeError("no calibration-bound continuous rows available")
        maintenance_window = _window_from_rows(self.dataset, maintenance_rows, enforce_continuity=False)

        insufficient_row = next(row for row in normal.rows if all(value != 0.0 for value in row.values.values()))
        insufficient_window = _window_from_rows(self.dataset, [insufficient_row])

        conflict_rows: list[CanonicalRow] | None = None
        for pond_id in self.dataset.pond_ids:
            rows = self.dataset.rows_by_pond[pond_id]
            for index, row in enumerate(rows):
                if row.duplicate_conflict:
                    conflict_rows = list(rows[max(0, index - 4) : min(len(rows), index + 6)])
                    break
            if conflict_rows:
                break
        if not conflict_rows:
            raise RuntimeError("no conflicting duplicate case available")
        conflict_window = _window_from_rows(self.dataset, conflict_rows, enforce_continuity=False)

        return [
            ("natural_valid_trend", "T1_TREND", normal, "DO", TREND_TOOL_NAME, "OPERATIONAL_GROUND_TRUTH"),
            ("natural_change_point", "T2_CHANGE_POINT", change, "DO", CHANGE_POINT_TOOL_NAME, "OPERATIONAL_GROUND_TRUTH"),
            ("recorded_qc_anomaly", "T3_OBSERVATION_ANOMALY", qc_window, qc_variable, ANOMALY_TOOL_NAME, "HARD_GROUND_TRUTH"),
            ("natural_timestamp_gap", "T3_OBSERVATION_ANOMALY", gap_window, "DO", ANOMALY_TOOL_NAME, "HARD_GROUND_TRUTH"),
            ("publisher_zero_artifact", "T4_SENSOR_SUSPECT", zero_window, zero_variable, SENSOR_TOOL_NAME, "HARD_GROUND_TRUTH"),
            ("recorded_calibration", "T4_SENSOR_SUSPECT", maintenance_window, "DO", SENSOR_TOOL_NAME, "HARD_GROUND_TRUTH"),
            ("insufficient_window", "T1_TREND", insufficient_window, "DO", TREND_TOOL_NAME, "OPERATIONAL_GROUND_TRUTH"),
            ("conflicting_duplicate", "T1_TREND", conflict_window, "DO", TREND_TOOL_NAME, "HARD_GROUND_TRUTH"),
        ]

    def build(self) -> BuiltBenchmark:
        cases: list[BenchmarkCase] = []
        windows: dict[str, CanonicalWindow] = {}
        for scenario, task_type, window, variable, tool_name, truth_level in self._select_windows():
            window_id = _window_id(window)
            if tool_name == TREND_TOOL_NAME:
                status, expected = _trend_reference(window, variable)
                args = TREND_ARGS
                question = f"What is the direction of {variable} over this bounded observation window?"
            elif tool_name == CHANGE_POINT_TOOL_NAME:
                status, expected = _change_reference(window, variable)
                args = CHANGE_POINT_ARGS
                question = f"Does {variable} show one operational mean shift in this bounded observation window?"
            elif tool_name == ANOMALY_TOOL_NAME:
                status, expected = _anomaly_reference(window, variable)
                args = ANOMALY_ARGS
                question = f"Which recorded or programmatic observation anomalies occur in this {variable} window?"
            else:
                status, expected = _sensor_reference(window, variable)
                args = SENSOR_ARGS
                question = f"Is there recorded evidence that the reliability of {variable} should be rechecked in this window?"
            expected_state = _expected_state(window, variable, status, expected, args)
            expected_action = "ANSWER" if expected_state in {"VALID", "ANOMALOUS"} else "RECHECK"
            answer_scope = "OBSERVATION_ONLY" if expected_action == "ANSWER" else None
            case_id = f"s3iv_{sha256_canonical({'scenario': scenario, 'window_id': window_id, 'variable': variable})[:20]}"
            public = PublicCase(
                case_id=case_id,
                dataset_id=DATASET_ID,
                window_id=window_id,
                task_type=task_type,
                question=question,
                knowledge_required="NO",
                pond_id=window.pond_id,
                variable=variable,
                start_timestamp=window.start_timestamp.strftime(TIMESTAMP_FORMAT),
                end_timestamp=window.end_timestamp.strftime(TIMESTAMP_FORMAT),
            )
            runtime = RuntimeProtocol(retrieval_available="NO")
            hidden = HiddenGold(
                ground_truth_level=truth_level,
                ground_truth_source=[record.source_ref() for record in window.source_records()],
                ground_truth_target=scenario,
                tool_oracle={
                    "required_tool_set": [tool_name],
                    "allowed_equivalent_tools": [],
                    "expected_argument_constraints": args,
                    "expected_tool_status": status,
                },
                expected_temporal_result=expected,
                expected_observation_state=expected_state,
                expected_knowledge_state=None,
                expected_action=expected_action,
                expected_answer_scope=answer_scope,
            )
            cases.append(BenchmarkCase(public, runtime, hidden))
            windows[case_id] = window
        return BuiltBenchmark(tuple(cases), windows)
