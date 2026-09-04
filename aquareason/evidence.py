"""Canonical hashing and Observation Evidence construction."""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import asdict, dataclass
from typing import Any, Iterable

from .data import DATASET_ID, DATASET_VERSION, DEVICE_ID, CanonicalWindow, SourceRecord, VARIABLE_UNITS
from .tools import ToolResult

OBSERVATION_STATES = ("VALID", "ANOMALOUS", "SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING")


def _normalize(value: Any) -> Any:
    """Freeze JSON values; floats use Python's shortest round-trip finite decimal."""
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("non-finite floats are forbidden in canonical JSON")
        return 0.0 if value == 0.0 else value
    if isinstance(value, dict):
        return {str(key): _normalize(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_normalize(item) for item in value]
    if value is None or isinstance(value, (str, int, bool)):
        return value
    raise TypeError(f"unsupported canonical JSON type: {type(value).__name__}")


def canonical_json(value: Any) -> str:
    """UTF-8 JSON contract: sorted keys, compact separators, finite binary64 floats."""
    return json.dumps(
        _normalize(value),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    )


def sha256_canonical(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def source_hash_from_records(records: Iterable[SourceRecord]) -> str:
    projections = [record.source_projection() for record in records]
    projections.sort(key=lambda item: (item["source_file"], item["source_row"]))
    return sha256_canonical(projections)


def derive_observation_state(
    tool_result: ToolResult,
    anomaly_result: ToolResult,
    sensor_result: ToolResult,
) -> str:
    """Apply the frozen Stage 1 state priority without implementing an action controller."""
    sensor_state = sensor_result.output.get("recommended_observation_state")
    if sensor_state == "SENSOR_SUSPECTED":
        return "SENSOR_SUSPECTED"
    min_valid = tool_result.tool_args.get("min_valid")
    n_valid = tool_result.output.get("n_valid")
    numerically_insufficient = isinstance(min_valid, int) and isinstance(n_valid, int) and n_valid < min_valid
    if tool_result.tool_status in {"INSUFFICIENT", "DISCONTINUOUS_INPUT", "INVALID_ARGUMENT"} or numerically_insufficient:
        return "INSUFFICIENT"
    if tool_result.tool_status == "CONFLICTING_INPUT" or sensor_state == "CONFLICTING":
        return "CONFLICTING"
    if anomaly_result.output.get("anomaly_present") or sensor_state == "ANOMALOUS":
        return "ANOMALOUS"
    return "VALID"


@dataclass(frozen=True)
class ObservationEvidence:
    evidence_id: str
    dataset_id: str
    dataset_version: str
    pond_id: str
    device_id: str
    window_id: str
    variable: str
    unit: str
    start_timestamp: str
    end_timestamp: str
    tool_name: str
    tool_version: str
    tool_args: dict[str, Any]
    tool_status: str
    tool_output: dict[str, Any]
    qc_state: dict[str, Any]
    source_rows: list[dict[str, Any]]
    source_hash: str
    evidence_hash: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


REQUIRED_EVIDENCE_FIELDS = tuple(ObservationEvidence.__dataclass_fields__)


def compute_evidence_hash(evidence: dict[str, Any]) -> str:
    protected = dict(evidence)
    protected.pop("evidence_hash", None)
    return sha256_canonical(protected)


def build_observation_evidence(
    window: CanonicalWindow,
    variable: str,
    window_id: str,
    tool_result: ToolResult,
    anomaly_result: ToolResult,
    sensor_result: ToolResult,
) -> ObservationEvidence:
    source_records = window.source_records()
    source_rows = [record.source_ref() for record in source_records]
    source_hash = source_hash_from_records(source_records)
    observation_state = derive_observation_state(tool_result, anomaly_result, sensor_result)
    qc_state = {
        "observation_state": observation_state,
        "anomaly_present": bool(anomaly_result.output.get("anomaly_present")),
        "anomaly_types": anomaly_result.output.get("anomaly_types", []),
        "sensor_suspect_evidence_present": bool(sensor_result.output.get("sensor_suspect_evidence_present")),
        "sensor_evidence_types": sensor_result.output.get("evidence_types", []),
        "continuity_rule": "STAGE3_V1_OPERATIONAL_WINDOW_CONTINUITY_RULE",
    }
    identity = {
        "dataset_id": DATASET_ID,
        "dataset_version": DATASET_VERSION,
        "pond_id": window.pond_id,
        "window_id": window_id,
        "variable": variable,
        "tool_name": tool_result.tool_name,
        "tool_version": tool_result.tool_version,
        "tool_args": tool_result.tool_args,
        "source_hash": source_hash,
    }
    evidence_id = f"oe_{sha256_canonical(identity)[:24]}"
    draft = {
        "evidence_id": evidence_id,
        "dataset_id": DATASET_ID,
        "dataset_version": DATASET_VERSION,
        "pond_id": window.pond_id,
        "device_id": DEVICE_ID,
        "window_id": window_id,
        "variable": variable,
        "unit": VARIABLE_UNITS[variable],
        "start_timestamp": window.start_timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        "end_timestamp": window.end_timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        "tool_name": tool_result.tool_name,
        "tool_version": tool_result.tool_version,
        "tool_args": tool_result.tool_args,
        "tool_status": tool_result.tool_status,
        "tool_output": tool_result.output,
        "qc_state": qc_state,
        "source_rows": source_rows,
        "source_hash": source_hash,
    }
    return ObservationEvidence(**draft, evidence_hash=compute_evidence_hash(draft))
