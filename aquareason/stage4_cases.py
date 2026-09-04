"""Deterministic, real-FWI Stage 4 bounded DEV-like case construction."""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any, Iterable

from .benchmark import (
    Stage3BenchmarkBuilder,
    _anomaly_reference,
    _change_reference,
    _expected_state,
    _sensor_reference,
    _trend_reference,
    _window_id,
    assert_no_hidden_gold,
)
from .data import DATASET_ID, DATASET_VERSION, TIMESTAMP_FORMAT, CanonicalRow, CanonicalWindow, FWIDataset, VARIABLE_UNITS
from .evidence import sha256_canonical, source_hash_from_records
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

STAGE4_CASE_SET_VERSION = "stage4_bounded_fwi_v1"
STAGE4_BUILDER_VERSION = "stage4_builder_v1"
TARGET_CASES_PER_TASK = 8
TARGET_CASES = 32
MIN_CASES = 24
MAX_CASES = 36
MAX_CASES_PER_POND = 4

TASK_TO_TOOL = {
    "T1_TREND": TREND_TOOL_NAME,
    "T2_CHANGE_POINT": CHANGE_POINT_TOOL_NAME,
    "T3_OBSERVATION_ANOMALY": ANOMALY_TOOL_NAME,
    "T4_SENSOR_SUSPECT": SENSOR_TOOL_NAME,
}
TOOL_TO_ARGS = {
    TREND_TOOL_NAME: TREND_ARGS,
    CHANGE_POINT_TOOL_NAME: CHANGE_POINT_ARGS,
    ANOMALY_TOOL_NAME: ANOMALY_ARGS,
    SENSOR_TOOL_NAME: SENSOR_ARGS,
}
VARIABLE_TARGET = {"DO": 3, "pH": 3, "temperature": 2}


@dataclass(frozen=True)
class Stage4PublicCase:
    case_id: str
    task_type: str
    question: str
    pond_id: str
    window_id: str
    variable: str
    unit: str
    start_timestamp: str
    end_timestamp: str
    observations: tuple[dict[str, Any], ...]
    support_event_context: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        assert_no_hidden_gold(payload)
        return payload


@dataclass(frozen=True)
class Stage4HiddenGold:
    ground_truth_level: str
    ground_truth_source: tuple[dict[str, Any], ...]
    required_tool_name: str
    expected_arguments: dict[str, str]
    internal_frozen_tool_args: dict[str, Any]
    expected_tool_status: str
    expected_tool_output: dict[str, Any]
    expected_final_result: dict[str, Any]
    expected_analysis_status: str
    expected_observation_state: str
    source_hash: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Stage4Case:
    public: Stage4PublicCase
    hidden: Stage4HiddenGold

    def model_visible_payload(self) -> dict[str, Any]:
        return self.public.to_dict()


@dataclass(frozen=True)
class BuiltStage4CaseSet:
    cases: tuple[Stage4Case, ...]
    windows: dict[str, CanonicalWindow]
    case_manifest: dict[str, Any]
    stage3_case_overlap: tuple[str, ...]
    stage3_source_row_overlap: tuple[tuple[str, int, str], ...]


@dataclass(frozen=True)
class _Candidate:
    task_type: str
    scenario: str
    window: CanonicalWindow
    variable: str
    ground_truth_level: str
    primary_status: str
    primary_output: dict[str, Any]
    expected_state: str

    @property
    def window_id(self) -> str:
        return _window_id(self.window)

    @property
    def sort_key(self) -> str:
        return sha256_canonical(
            {
                "builder_version": STAGE4_BUILDER_VERSION,
                "task_type": self.task_type,
                "scenario": self.scenario,
                "window_id": self.window_id,
                "variable": self.variable,
            }
        )

    @property
    def continuous_refs(self) -> frozenset[tuple[str, int, str]]:
        return frozenset(_ref_key(row.source_ref()) for row in self.window.rows)

    @property
    def all_refs(self) -> frozenset[tuple[str, int, str]]:
        return frozenset(_ref_key(record.source_ref()) for record in self.window.source_records())


def _ref_key(ref: dict[str, Any]) -> tuple[str, int, str]:
    return (str(ref["file"]), int(ref["row_number"]), str(ref["timestamp"]))


def _visible_qc(row: CanonicalRow, variable: str) -> dict[str, str]:
    columns = ["QC_Flag_DateTime"]
    if variable == "DO":
        columns.append("QC_Flag_DO")
    elif variable == "pH":
        columns.append("QC_Flag_pH")
    return {column: row.qc_fields[column] for column in columns}


def _event_context(window: CanonicalWindow) -> tuple[dict[str, Any], ...]:
    contexts: list[dict[str, Any]] = []
    for record in window.support_records:
        raw_description = " | ".join(value.strip() for value in record.raw_fields.values() if value.strip())
        contexts.append(
            {
                "date_or_timestamp": record.timestamp_original,
                "raw_event_description": raw_description,
                "source_context": "publisher support record; date-level overlap only",
            }
        )
    return tuple(sorted(contexts, key=sha256_canonical))


def _final_result(task_type: str, output: dict[str, Any]) -> dict[str, Any]:
    if task_type == "T1_TREND":
        return {key: output.get(key) for key in ("trend_class", "start_value", "end_value", "slope_per_hour")}
    if task_type == "T2_CHANGE_POINT":
        return {key: output.get(key) for key in ("change_detected", "change_timestamp", "change_magnitude")}
    if task_type == "T3_OBSERVATION_ANOMALY":
        return {"anomaly_present": output.get("anomaly_present"), "anomaly_types": output.get("anomaly_types", [])}
    if task_type == "T4_SENSOR_SUSPECT":
        return {
            "sensor_suspect_evidence_present": output.get("sensor_suspect_evidence_present"),
            "recommended_observation_state": output.get("recommended_observation_state"),
            "evidence_types": output.get("evidence_types", []),
        }
    raise ValueError(f"unknown task type: {task_type}")


def _analysis_status(primary_status: str, expected_state: str) -> str:
    if primary_status in {"INSUFFICIENT", "DISCONTINUOUS_INPUT"} or expected_state == "INSUFFICIENT":
        return "INSUFFICIENT"
    if primary_status == "CONFLICTING_INPUT" or expected_state == "CONFLICTING":
        return "CONFLICTING"
    return "OK"


def _question(task_type: str, variable: str) -> str:
    return {
        "T1_TREND": f"What is the temporal trend of {variable} in this bounded observation window?",
        "T2_CHANGE_POINT": f"Does {variable} contain one operational mean shift in this bounded observation window?",
        "T3_OBSERVATION_ANOMALY": f"Which recorded or programmatic observation anomalies are present for {variable} in this window?",
        "T4_SENSOR_SUSPECT": f"Does this window contain recorded evidence that the reliability of {variable} should be rechecked?",
    }[task_type]


def _reference(task_type: str, window: CanonicalWindow, variable: str) -> tuple[str, dict[str, Any], str]:
    if task_type == "T1_TREND":
        status, output = _trend_reference(window, variable)
    elif task_type == "T2_CHANGE_POINT":
        status, output = _change_reference(window, variable)
    elif task_type == "T3_OBSERVATION_ANOMALY":
        status, output = _anomaly_reference(window, variable)
    elif task_type == "T4_SENSOR_SUSPECT":
        status, output = _sensor_reference(window, variable)
    else:
        raise ValueError(task_type)
    state = _expected_state(window, variable, status, output, TOOL_TO_ARGS[TASK_TO_TOOL[task_type]])
    return status, output, state


class Stage4CaseBuilder:
    """Build 8 cases per T1--T4 using canonical hash ordering and fixed strata."""

    def __init__(self, dataset: FWIDataset) -> None:
        self.dataset = dataset
        stage3 = Stage3BenchmarkBuilder(dataset).build()
        self.stage3_case_ids = frozenset(case.public.case_id for case in stage3.cases)
        self.stage3_refs = frozenset(
            _ref_key(ref)
            for case in stage3.cases
            for ref in case.hidden.ground_truth_source
        )
        self.stage3_continuous_refs = frozenset(ref for ref in self.stage3_refs if ref[0].startswith("csv/ara2_"))

    def _window_for_rows(self, rows: Iterable[CanonicalRow]) -> CanonicalWindow:
        materialized = tuple(rows)
        start = min(row.timestamp_parsed for row in materialized)
        end = max(row.timestamp_parsed for row in materialized)
        return self.dataset.window(materialized[0].pond_id, start, end, enforce_continuity=False)

    def _candidate(self, task: str, scenario: str, window: CanonicalWindow, variable: str, truth: str) -> _Candidate | None:
        status, output, state = _reference(task, window, variable)
        candidate = _Candidate(task, scenario, window, variable, truth, status, output, state)
        # Continuous measurement rows are a hard exclusion. A date-level support
        # record may overlap when all real instances of a stratum share that one
        # publisher row; the manifest reports such overlap rather than hiding it.
        if candidate.continuous_refs.intersection(self.stage3_continuous_refs):
            return None
        return candidate

    def _numeric_candidates(self, task: str) -> list[_Candidate]:
        candidates: list[_Candidate] = []
        for pond_id in self.dataset.pond_ids:
            rows = self.dataset.rows_by_pond[pond_id]
            for start in range(0, max(0, len(rows) - 11), 12):
                chunk = rows[start : start + 12]
                if len(chunk) != 12:
                    continue
                window = self._window_for_rows(chunk)
                if not window.is_continuous or window.has_duplicate_conflict:
                    continue
                if any(any(row.qc_fields.values()) or any(value == 0.0 for value in row.values.values()) for row in window.rows):
                    continue
                for variable in VARIABLE_UNITS:
                    candidate = self._candidate(task, "clean_continuous", window, variable, "OPERATIONAL_GROUND_TRUTH")
                    if candidate is not None:
                        candidates.append(candidate)
        return candidates

    def _t1_special_candidates(self) -> list[_Candidate]:
        candidates: list[_Candidate] = []
        for pond_id in self.dataset.pond_ids:
            rows = self.dataset.rows_by_pond[pond_id]
            for row in rows:
                if row.duplicate_conflict:
                    same = tuple(item for item in rows if item.timestamp_parsed == row.timestamp_parsed)
                    window = self._window_for_rows(same)
                    for variable in VARIABLE_UNITS:
                        candidate = self._candidate("T1_TREND", "conflicting_duplicate", window, variable, "HARD_GROUND_TRUTH")
                        if candidate is not None:
                            candidates.append(candidate)
                elif all(value != 0.0 for value in row.values.values()) and not any(row.qc_fields.values()):
                    window = self._window_for_rows((row,))
                    for variable in VARIABLE_UNITS:
                        candidate = self._candidate("T1_TREND", "insufficient_single_row", window, variable, "OPERATIONAL_GROUND_TRUTH")
                        if candidate is not None:
                            candidates.append(candidate)
        return candidates

    def _t3_candidates(self) -> list[_Candidate]:
        candidates: list[_Candidate] = []
        for row in self.dataset.all_rows():
            for variable in VARIABLE_UNITS:
                scoped_qc = _visible_qc(row, variable)
                if not any(scoped_qc.values()) and row.values[variable] != 0.0:
                    continue
                window = self._window_for_rows((row,))
                candidate = self._candidate("T3_OBSERVATION_ANOMALY", "recorded_qc_or_zero", window, variable, "HARD_GROUND_TRUTH")
                if candidate is not None and candidate.primary_output["anomaly_present"]:
                    candidates.append(candidate)
        for pond_id in self.dataset.pond_ids:
            unique: list[CanonicalRow] = []
            seen: set[datetime] = set()
            for row in self.dataset.rows_by_pond[pond_id]:
                if row.timestamp_parsed not in seen:
                    unique.append(row)
                    seen.add(row.timestamp_parsed)
            for left, right in zip(unique, unique[1:]):
                if (right.timestamp_parsed - left.timestamp_parsed).total_seconds() <= 1200:
                    continue
                window = self._window_for_rows((left, right))
                for variable in VARIABLE_UNITS:
                    candidate = self._candidate("T3_OBSERVATION_ANOMALY", "natural_timestamp_gap", window, variable, "HARD_GROUND_TRUTH")
                    if candidate is not None:
                        candidates.append(candidate)
        return candidates

    def _t4_candidates(self) -> list[_Candidate]:
        candidates: list[_Candidate] = []
        for row in self.dataset.all_rows():
            for variable in VARIABLE_UNITS:
                if row.values[variable] != 0.0:
                    continue
                window = self._window_for_rows((row,))
                candidate = self._candidate("T4_SENSOR_SUSPECT", "publisher_zero_artifact", window, variable, "HARD_GROUND_TRUTH")
                if candidate is not None and candidate.primary_output["sensor_suspect_evidence_present"]:
                    candidates.append(candidate)
        for record in self.dataset.support_records:
            if record.record_type not in {"CALIBRATION", "OUTAGE", "HARDWARE_DAMAGE", "UNINSTALL_REINSTALL", "REINSTALL"}:
                continue
            rows = [
                row for row in self.dataset.rows_by_pond[record.pond_id]
                if record.event_start <= row.timestamp_parsed <= record.event_end
            ]
            if not rows:
                continue
            window = self._window_for_rows(rows[:6])
            for variable in VARIABLE_UNITS:
                candidate = self._candidate("T4_SENSOR_SUSPECT", "recorded_support_event", window, variable, "HARD_GROUND_TRUTH")
                if candidate is not None and candidate.primary_output["sensor_suspect_evidence_present"]:
                    candidates.append(candidate)
        return candidates

    def _can_select(self, candidate: _Candidate, used_rows: set[tuple[str, int, str]], pond_counts: Counter[str]) -> bool:
        return pond_counts[candidate.window.pond_id] < MAX_CASES_PER_POND and not candidate.continuous_refs.intersection(used_rows)

    def _take(
        self,
        pool: list[_Candidate],
        selected: list[_Candidate],
        used_rows: set[tuple[str, int, str]],
        pond_counts: Counter[str],
        *,
        variable: str | None = None,
        state: str | None = None,
        scenario: str | None = None,
    ) -> bool:
        for candidate in sorted(pool, key=lambda item: item.sort_key):
            if candidate in selected:
                continue
            if variable is not None and candidate.variable != variable:
                continue
            if state is not None and candidate.expected_state != state:
                continue
            if scenario is not None and candidate.scenario != scenario:
                continue
            if not self._can_select(candidate, used_rows, pond_counts):
                continue
            selected.append(candidate)
            used_rows.update(candidate.continuous_refs)
            pond_counts[candidate.window.pond_id] += 1
            return True
        return False

    def _select_candidates(self) -> list[_Candidate]:
        selected: list[_Candidate] = []
        used_rows: set[tuple[str, int, str]] = set()
        pond_counts: Counter[str] = Counter()
        t1_numeric = self._numeric_candidates("T1_TREND")
        t1_special = self._t1_special_candidates()
        pools = {
            "T1_TREND": t1_numeric,
            "T2_CHANGE_POINT": self._numeric_candidates("T2_CHANGE_POINT"),
            "T3_OBSERVATION_ANOMALY": self._t3_candidates(),
            "T4_SENSOR_SUSPECT": self._t4_candidates(),
        }
        if not self._take(t1_special, selected, used_rows, pond_counts, scenario="conflicting_duplicate"):
            raise RuntimeError("no Stage3-disjoint real FWI conflicting T1 case")
        if not self._take(t1_special, selected, used_rows, pond_counts, state="INSUFFICIENT"):
            raise RuntimeError("no Stage3-disjoint real FWI insufficient T1 case")
        for task in TASK_TO_TOOL:
            task_selected = [candidate for candidate in selected if candidate.task_type == task]
            current_variables = Counter(candidate.variable for candidate in task_selected)
            for variable, target in VARIABLE_TARGET.items():
                while current_variables[variable] < target and len(task_selected) < TARGET_CASES_PER_TASK:
                    if not self._take(pools[task], selected, used_rows, pond_counts, variable=variable):
                        break
                    task_selected = [candidate for candidate in selected if candidate.task_type == task]
                    current_variables = Counter(candidate.variable for candidate in task_selected)
            while len(task_selected) < TARGET_CASES_PER_TASK:
                if not self._take(pools[task], selected, used_rows, pond_counts):
                    raise RuntimeError(f"cannot reach {TARGET_CASES_PER_TASK} valid real-FWI cases for {task}")
                task_selected = [candidate for candidate in selected if candidate.task_type == task]
        return sorted(selected, key=lambda candidate: (candidate.task_type, candidate.sort_key))

    def build(self, *, prompt_hashes: dict[str, str] | None = None) -> BuiltStage4CaseSet:
        candidates = self._select_candidates()
        cases: list[Stage4Case] = []
        windows: dict[str, CanonicalWindow] = {}
        for candidate in candidates:
            tool_name = TASK_TO_TOOL[candidate.task_type]
            identity = {
                "case_set_version": STAGE4_CASE_SET_VERSION,
                "task_type": candidate.task_type,
                "scenario": candidate.scenario,
                "window_id": candidate.window_id,
                "variable": candidate.variable,
            }
            case_id = f"s4bv_{sha256_canonical(identity)[:20]}"
            observations = tuple(
                {
                    "timestamp": row.timestamp_original,
                    "value": row.values[candidate.variable],
                    "qc": _visible_qc(row, candidate.variable),
                }
                for row in sorted(candidate.window.rows, key=lambda row: (row.timestamp_parsed, row.source_row))
            )
            public = Stage4PublicCase(
                case_id=case_id,
                task_type=candidate.task_type,
                question=_question(candidate.task_type, candidate.variable),
                pond_id=candidate.window.pond_id,
                window_id=candidate.window_id,
                variable=candidate.variable,
                unit=VARIABLE_UNITS[candidate.variable],
                start_timestamp=candidate.window.start_timestamp.strftime(TIMESTAMP_FORMAT),
                end_timestamp=candidate.window.end_timestamp.strftime(TIMESTAMP_FORMAT),
                observations=observations,
                support_event_context=_event_context(candidate.window),
            )
            hidden = Stage4HiddenGold(
                ground_truth_level=candidate.ground_truth_level,
                ground_truth_source=tuple(record.source_ref() for record in candidate.window.source_records()),
                required_tool_name=tool_name,
                expected_arguments={"window_id": candidate.window_id, "variable": candidate.variable},
                internal_frozen_tool_args=TOOL_TO_ARGS[tool_name],
                expected_tool_status=candidate.primary_status,
                expected_tool_output=candidate.primary_output,
                expected_final_result=_final_result(candidate.task_type, candidate.primary_output),
                expected_analysis_status=_analysis_status(candidate.primary_status, candidate.expected_state),
                expected_observation_state=candidate.expected_state,
                source_hash=source_hash_from_records(candidate.window.source_records()),
            )
            case = Stage4Case(public, hidden)
            assert_no_hidden_gold(case.model_visible_payload())
            cases.append(case)
            windows[case_id] = candidate.window

        case_records = [
            {
                "case_id": case.public.case_id,
                "window_id": case.public.window_id,
                "task_type": case.public.task_type,
                "variable": case.public.variable,
                "pond_id": case.public.pond_id,
                "source_hash": case.hidden.source_hash,
            }
            for case in cases
        ]
        tool_config_hashes = {name: sha256_canonical(args) for name, args in sorted(TOOL_TO_ARGS.items())}
        manifest_base = {
            "stage4_case_set_version": STAGE4_CASE_SET_VERSION,
            "stage4_builder_version": STAGE4_BUILDER_VERSION,
            "dataset_id": DATASET_ID,
            "dataset_version": DATASET_VERSION,
            "case_count": len(cases),
            "cases": case_records,
            "tool_versions": {name: TOOL_VERSION for name in sorted(TOOL_TO_ARGS)},
            "tool_config_hashes": tool_config_hashes,
            "prompt_template_hashes": dict(sorted((prompt_hashes or {}).items())),
            "benchmark_status": "STAGE4_BOUNDED_DEV_LIKE_CASE_SET",
            "formal_dev": False,
            "formal_test": False,
            "formal_benchmark": False,
            "rights_scope": "LOCAL_INTERNAL_ONLY",
        }
        manifest = {**manifest_base, "case_set_hash": sha256_canonical(manifest_base)}
        stage3_case_overlap = tuple(sorted(self.stage3_case_ids.intersection(case.public.case_id for case in cases)))
        stage4_refs = {_ref_key(ref) for case in cases for ref in case.hidden.ground_truth_source}
        stage3_source_overlap = tuple(sorted(self.stage3_refs.intersection(stage4_refs)))
        if len(cases) < MIN_CASES or len(cases) > MAX_CASES:
            raise RuntimeError(f"Stage 4 case count outside allowed range: {len(cases)}")
        return BuiltStage4CaseSet(tuple(cases), windows, manifest, stage3_case_overlap, stage3_source_overlap)


def summarize_case_coverage(case_set: BuiltStage4CaseSet) -> dict[str, Any]:
    return {
        "case_count": len(case_set.cases),
        "task_coverage": dict(sorted(Counter(case.public.task_type for case in case_set.cases).items())),
        "variable_coverage": dict(sorted(Counter(case.public.variable for case in case_set.cases).items())),
        "task_variable_coverage": {
            task: dict(sorted(Counter(case.public.variable for case in case_set.cases if case.public.task_type == task).items()))
            for task in TASK_TO_TOOL
        },
        "observation_state_coverage": dict(sorted(Counter(case.hidden.expected_observation_state for case in case_set.cases).items())),
        "distinct_ponds": len({case.public.pond_id for case in case_set.cases}),
        "max_cases_per_pond": max(Counter(case.public.pond_id for case in case_set.cases).values(), default=0),
        "stage3_case_overlap": list(case_set.stage3_case_overlap),
        "stage3_source_row_overlap": [list(item) for item in case_set.stage3_source_row_overlap],
    }
