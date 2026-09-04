"""Read-only canonical interface to the frozen FWI continuous-monitor data."""

from __future__ import annotations

import csv
import hashlib
import re
from dataclasses import dataclass, replace
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Iterable

DATASET_ID = "fwi_continuous_water_quality_monitoring"
DATASET_VERSION = "GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1"
DEVICE_ID = "UNKNOWN_PHYSICAL_DEVICE"
TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"
CONTINUITY_LIMIT = timedelta(minutes=20)
CONTINUITY_RULE = "STAGE3_V1_ADJACENT_UNIQUE_TIMESTAMPS_LE_20_MIN"

VARIABLE_COLUMNS = {
    "DO": "DO (mg/L)",
    "pH": "pH",
    "temperature": "Temperature (°C)",
}
VARIABLE_UNITS = {"DO": "mg/L", "pH": "dimensionless", "temperature": "°C"}
QC_COLUMNS = ("QC_Flag_DateTime", "QC_Flag_DO", "QC_Flag_pH")

FROZEN_CONTINUOUS_FILE_HASHES = {
    "csv/ara2_0677080b.csv": "e69a7dc69382dfa667145d6c1b7df83d4321466f5952edc858e167e8f3815d12",
    "csv/ara2_0f143c64.csv": "7b9f7e1665b61da56cd0642867f7eecbd9bf699cb59247baecf3a115b13fbdb7",
    "csv/ara2_148f1633.csv": "cd555a71f0f8fa29b48ab75cd80843146360e6dd7fc99524ac67fb937bf2bf99",
    "csv/ara2_176528d3.csv": "8eba754832eadd72da88c98d00eddf077a3c04322856f5c510a688be6a1407a9",
    "csv/ara2_29660d32.csv": "8d6269575efa48f356215654c9eec6ee73c5f50acbbb79cf9b9277f75f2afca4",
    "csv/ara2_3b2f3973.csv": "d22ef53090f710fac8b44701d95dbac056207c30c60b5e420f3446752451a2c2",
    "csv/ara2_3eab831e.csv": "4b4877713f8b90fce73d16f8dcd29c7feb7ef05c4181707a3a851e1910659a7c",
    "csv/ara2_3ed4df8e.csv": "35f18e11cb25a2e6158cdf6fd376d2b03e0387d4b57e536ec2fcdbde16520c13",
    "csv/ara2_45e1cde5.csv": "24ae63279d940069a4c04fd633e6864ea25ce6289460edfa1244abfc76628539",
    "csv/ara2_4f79fc8d.csv": "2042ce218795c7c87a1c78916789ace760217f458d6df05ccf60ec7514d774cd",
    "csv/ara2_573a2826.csv": "ff5e6f179005cae545bd0d76281f7a1d025a1b4ef4286f6ff6bc10b9f6486dda",
    "csv/ara2_6ca69422.csv": "7b53eae09f8e38893c432aced38e02d4592d6651b878a633b9bbe63d7c7e0a43",
    "csv/ara2_858b914c.csv": "1e0cfb075cf85607061b873a0948533ac1d9955a9777f29800a3dbcfaba1d45e",
    "csv/ara2_b3d128ac.csv": "38a25bb701103222037891d47e79881df712cd47cec748d52e16726f1aad9f55",
    "csv/ara2_c9cdacda.csv": "e9284db18fe004fb36b679b76a7f561b6e501c9e185a833bb587da8ef3240d3a",
    "csv/ara2_ca187575.csv": "099a3296f51239033999ea129ca4644d959a6a98f751f6ca01aefcfabcb68f4e",
    "csv/ara2_d52ddb31.csv": "507091226aa25c1d03c6cdb925fa7658013d0c2ec8d89bdb50d386e1b6af2085",
}
FROZEN_SUPPORT_FILE_HASHES = {
    "csv/Key_Events.csv": "9f39301daef6697639872f55777b684bc8dd021dc52c65d5d5546b20b387324e",
    "csv/Continuous_Monitor_vs_ProDSS_Comparison.csv": "3bd7c665bc2f9a1cdc00590c4db256b76a5b56ff5e7b9e238aeb92532552e5f7",
}


class DatasetError(RuntimeError):
    """Base class for fail-closed dataset errors."""


class MissingSourceError(DatasetError):
    pass


class UnknownPondError(DatasetError):
    pass


class UnknownVariableError(DatasetError):
    pass


class WindowContinuityError(DatasetError):
    pass


@dataclass(frozen=True)
class CanonicalRow:
    dataset_id: str
    dataset_version: str
    pond_id: str
    source_file: str
    source_row: int
    timestamp_original: str
    timestamp_parsed: datetime
    values: dict[str, float]
    qc_fields: dict[str, str]
    duplicate_conflict: bool = False

    def source_ref(self) -> dict[str, Any]:
        return {
            "file": self.source_file,
            "row_number": self.source_row,
            "timestamp": self.timestamp_original,
        }

    def source_projection(self) -> dict[str, Any]:
        return {
            "dataset_id": self.dataset_id,
            "dataset_version": self.dataset_version,
            "pond_id": self.pond_id,
            "source_file": self.source_file,
            "source_row": self.source_row,
            "timestamp_original": self.timestamp_original,
            "timestamp_parsed": self.timestamp_parsed.strftime(TIMESTAMP_FORMAT),
            "values": self.values,
            "qc_fields": self.qc_fields,
            "duplicate_conflict": self.duplicate_conflict,
        }


@dataclass(frozen=True)
class SupportRecord:
    pond_id: str
    source_file: str
    source_row: int
    timestamp_original: str
    event_start: datetime
    event_end: datetime
    record_type: str
    raw_fields: dict[str, str]

    def source_ref(self) -> dict[str, Any]:
        return {
            "file": self.source_file,
            "row_number": self.source_row,
            "timestamp": self.timestamp_original,
        }

    def source_projection(self) -> dict[str, Any]:
        return {
            "dataset_id": DATASET_ID,
            "dataset_version": DATASET_VERSION,
            "pond_id": self.pond_id,
            "source_file": self.source_file,
            "source_row": self.source_row,
            "timestamp_original": self.timestamp_original,
            "event_start": self.event_start.strftime(TIMESTAMP_FORMAT),
            "event_end": self.event_end.strftime(TIMESTAMP_FORMAT),
            "record_type": self.record_type,
            "raw_fields": self.raw_fields,
        }


SourceRecord = CanonicalRow | SupportRecord


@dataclass(frozen=True)
class CanonicalWindow:
    pond_id: str
    rows: tuple[CanonicalRow, ...]
    start_timestamp: datetime
    end_timestamp: datetime
    support_records: tuple[SupportRecord, ...] = ()

    @property
    def has_duplicate_conflict(self) -> bool:
        return any(row.duplicate_conflict for row in self.rows)

    @property
    def max_unique_gap(self) -> timedelta:
        stamps = sorted({row.timestamp_parsed for row in self.rows})
        if len(stamps) < 2:
            return timedelta(0)
        return max((right - left for left, right in zip(stamps, stamps[1:])), default=timedelta(0))

    @property
    def is_continuous(self) -> bool:
        return self.max_unique_gap <= CONTINUITY_LIMIT

    def valid_points(self, variable: str) -> list[tuple[datetime, float, CanonicalRow]]:
        if variable not in VARIABLE_COLUMNS:
            raise UnknownVariableError(variable)
        # Publisher-defined exact zeros remain in rows/provenance but are not normal values.
        return [
            (row.timestamp_parsed, row.values[variable], row)
            for row in sorted(self.rows, key=lambda item: (item.timestamp_parsed, item.source_row))
            if row.values[variable] != 0.0
        ]

    def source_records(self) -> tuple[SourceRecord, ...]:
        records: list[SourceRecord] = [*self.rows, *self.support_records]
        return tuple(sorted(records, key=lambda r: (r.source_file, r.source_row)))


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _parse_ordinal_date(text: str) -> datetime | None:
    cleaned = re.sub(r"(\d)(st|nd|rd|th)", r"\1", text.strip(), flags=re.IGNORECASE)
    for fmt in ("%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(cleaned, fmt)
        except ValueError:
            continue
    return None


def _day_bounds(day: datetime) -> tuple[datetime, datetime]:
    start = day.replace(hour=0, minute=0, second=0)
    return start, start.replace(hour=23, minute=59, second=59)


class FWIDataset:
    """In-memory, read-only canonical view over the 17 frozen pond CSVs."""

    def __init__(self, root: Path, *, verify_hashes: bool = True) -> None:
        self.root = Path(root)
        self.verify_hashes = verify_hashes
        self.rows_by_pond: dict[str, tuple[CanonicalRow, ...]] = {}
        self.support_records: tuple[SupportRecord, ...] = ()
        self._source_index: dict[tuple[str, int, str], SourceRecord] = {}

    @classmethod
    def load(cls, root: str | Path, *, verify_hashes: bool = True) -> "FWIDataset":
        dataset = cls(Path(root), verify_hashes=verify_hashes)
        dataset._load()
        return dataset

    def _load(self) -> None:
        if not self.root.is_dir():
            raise MissingSourceError(f"dataset root does not exist: {self.root}")
        expected_files = sorted(FROZEN_CONTINUOUS_FILE_HASHES)
        for relative in expected_files:
            path = self.root / relative
            if not path.is_file():
                raise MissingSourceError(f"missing frozen source: {relative}")
            if self.verify_hashes and _sha256_file(path) != FROZEN_CONTINUOUS_FILE_HASHES[relative]:
                raise DatasetError(f"frozen source hash mismatch: {relative}")
            pond_id = path.stem
            self.rows_by_pond[pond_id] = self._load_pond(path, relative, pond_id)
        if self.verify_hashes:
            for relative, expected_hash in FROZEN_SUPPORT_FILE_HASHES.items():
                path = self.root / relative
                if not path.is_file():
                    raise MissingSourceError(f"missing frozen support source: {relative}")
                if _sha256_file(path) != expected_hash:
                    raise DatasetError(f"frozen support source hash mismatch: {relative}")
        self.support_records = tuple(self._load_key_events() + self._load_comparisons())
        for record in self.all_rows():
            self._source_index[(record.source_file, record.source_row, record.timestamp_original)] = record
        for record in self.support_records:
            self._source_index[(record.source_file, record.source_row, record.timestamp_original)] = record

    def _load_pond(self, path: Path, relative: str, pond_id: str) -> tuple[CanonicalRow, ...]:
        rows: list[CanonicalRow] = []
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            required = {"Date/Time (IST)", *VARIABLE_COLUMNS.values(), *QC_COLUMNS}
            if set(reader.fieldnames or ()) != required:
                raise DatasetError(f"unexpected continuous schema: {relative}")
            for physical_row, raw in enumerate(reader, start=2):
                timestamp_original = raw["Date/Time (IST)"]
                try:
                    parsed = datetime.strptime(timestamp_original, TIMESTAMP_FORMAT)
                    values = {name: float(raw[column]) for name, column in VARIABLE_COLUMNS.items()}
                except (ValueError, TypeError) as exc:
                    raise DatasetError(f"invalid row {relative}:{physical_row}: {exc}") from exc
                rows.append(
                    CanonicalRow(
                        dataset_id=DATASET_ID,
                        dataset_version=DATASET_VERSION,
                        pond_id=pond_id,
                        source_file=relative,
                        source_row=physical_row,
                        timestamp_original=timestamp_original,
                        timestamp_parsed=parsed,
                        values=values,
                        qc_fields={column: raw[column] for column in QC_COLUMNS},
                    )
                )
        by_timestamp: dict[datetime, list[int]] = {}
        for index, row in enumerate(rows):
            by_timestamp.setdefault(row.timestamp_parsed, []).append(index)
        for indexes in by_timestamp.values():
            if len(indexes) < 2:
                continue
            projections = {
                (
                    tuple(sorted(rows[index].values.items())),
                    tuple(sorted(rows[index].qc_fields.items())),
                )
                for index in indexes
            }
            if len(projections) > 1:
                for index in indexes:
                    rows[index] = replace(rows[index], duplicate_conflict=True)
        return tuple(rows)

    def _load_key_events(self) -> list[SupportRecord]:
        relative = "csv/Key_Events.csv"
        path = self.root / relative
        if not path.is_file():
            raise MissingSourceError(f"missing support source: {relative}")
        records: list[SupportRecord] = []
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            csv_rows = list(csv.reader(handle))
        if len(csv_rows) < 3:
            raise DatasetError("Key_Events.csv is malformed")
        headers = csv_rows[1]
        for physical_row, values in enumerate(csv_rows[2:], start=3):
            raw = dict(zip(headers, values))
            pond_id = raw.get("Device IDs", "").strip()
            if pond_id not in self.rows_by_pond:
                continue
            calibration = _parse_ordinal_date(raw.get("Sensors Calibration", ""))
            if calibration:
                start, end = _day_bounds(calibration)
                records.append(SupportRecord(pond_id, relative, physical_row, raw["Sensors Calibration"], start, end, "CALIBRATION", raw))
            activity = raw.get("Important Activities During Campaign", "")
            lowered = activity.lower()
            range_match = re.search(r"from\s+(\d{1,2})\s+to\s+(\d{1,2})\s+(jan|dec)", lowered)
            if range_match:
                year = 2026 if range_match.group(3) == "jan" else 2025
                start = datetime.strptime(f"{range_match.group(1)} {range_match.group(3)} {year}", "%d %b %Y")
                end = datetime.strptime(f"{range_match.group(2)} {range_match.group(3)} {year}", "%d %b %Y").replace(hour=23, minute=59, second=59)
                records.append(SupportRecord(pond_id, relative, physical_row, activity, start, end, "OUTAGE", raw))
            for day_text, month in re.findall(r"(?:on\s+)?(\d{1,2})(?:st|nd|rd|th)?\s+(jan|dec)", lowered):
                year = 2026 if month == "jan" else 2025
                day = datetime.strptime(f"{day_text} {month} {year}", "%d %b %Y")
                start, end = _day_bounds(day)
                if "damaged" in lowered:
                    record_type = "HARDWARE_DAMAGE"
                elif "re-install" in lowered and lowered.find(day_text) > lowered.find("re-install"):
                    record_type = "REINSTALL"
                elif "uninstalled" in lowered or "uninstalled" in lowered:
                    record_type = "UNINSTALL_REINSTALL"
                elif "installation" in lowered:
                    record_type = "INSTALLATION"
                else:
                    record_type = "RECORDED_MAINTENANCE"
                candidate = SupportRecord(pond_id, relative, physical_row, activity, start, end, record_type, raw)
                if candidate not in records:
                    records.append(candidate)
        return records

    def _load_comparisons(self) -> list[SupportRecord]:
        relative = "csv/Continuous_Monitor_vs_ProDSS_Comparison.csv"
        path = self.root / relative
        if not path.is_file():
            raise MissingSourceError(f"missing support source: {relative}")
        records: list[SupportRecord] = []
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.reader(handle))
        current_date = ""
        for physical_row, values in enumerate(rows[2:], start=3):
            padded = values + [""] * (13 - len(values))
            if padded[0].strip():
                current_date = padded[0].strip()
            pond_id = padded[1].strip()
            if not current_date or pond_id not in self.rows_by_pond:
                continue
            time_text = padded[2].strip().lstrip("~")
            try:
                parsed = datetime.strptime(f"{current_date} {time_text}", "%Y-%m-%d %H:%M")
            except ValueError:
                continue
            raw = {
                "Date": current_date,
                "Pond ID": pond_id,
                "Time": padded[2].strip(),
                "DO_ProDSS": padded[3],
                "DO_Monitor": padded[4],
                "DO_Difference_abs": padded[5],
                "pH_ProDSS": padded[6],
                "pH_Monitor": padded[7],
                "pH_Difference_abs": padded[8],
                "Temperature_ProDSS": padded[9],
                "Temperature_Monitor": padded[10],
                "Temperature_Difference_abs": padded[11],
                "QC_Flag": padded[12],
            }
            records.append(SupportRecord(pond_id, relative, physical_row, f"{current_date} {padded[2].strip()}", parsed, parsed, "HANDHELD_COMPARISON", raw))
        return records

    def all_rows(self) -> Iterable[CanonicalRow]:
        for pond_id in sorted(self.rows_by_pond):
            yield from self.rows_by_pond[pond_id]

    @property
    def pond_ids(self) -> tuple[str, ...]:
        return tuple(sorted(self.rows_by_pond))

    @property
    def row_count(self) -> int:
        return sum(len(rows) for rows in self.rows_by_pond.values())

    def events_for_window(self, pond_id: str, start: datetime, end: datetime) -> tuple[SupportRecord, ...]:
        return tuple(
            record
            for record in self.support_records
            if record.pond_id == pond_id and record.event_start <= end and record.event_end >= start
        )

    def window(
        self,
        pond_id: str,
        start: datetime,
        end: datetime,
        *,
        enforce_continuity: bool = True,
    ) -> CanonicalWindow:
        if pond_id not in self.rows_by_pond:
            raise UnknownPondError(pond_id)
        if end < start:
            raise DatasetError("window end precedes start")
        rows = tuple(row for row in self.rows_by_pond[pond_id] if start <= row.timestamp_parsed <= end)
        if not rows:
            raise DatasetError("window has no source rows")
        window = CanonicalWindow(pond_id, rows, start, end, self.events_for_window(pond_id, start, end))
        if enforce_continuity and not window.is_continuous:
            raise WindowContinuityError(CONTINUITY_RULE)
        return window

    def resolve_source_ref(self, ref: dict[str, Any]) -> SourceRecord:
        key = (
            str(ref.get("file", "")),
            int(ref.get("row_number", -1)),
            str(ref.get("timestamp", "")),
        )
        try:
            record = self._source_index[key]
        except KeyError as exc:
            raise DatasetError(f"unresolvable source row: {key}") from exc
        return record

    def window_from_source_refs(
        self,
        pond_id: str,
        start: datetime,
        end: datetime,
        refs: list[dict[str, Any]],
    ) -> CanonicalWindow:
        if end < start:
            raise DatasetError("source-bound window end precedes start")
        resolved = [self.resolve_source_ref(ref) for ref in refs]
        rows = tuple(record for record in resolved if isinstance(record, CanonicalRow))
        support = tuple(record for record in resolved if isinstance(record, SupportRecord))
        if not rows:
            raise DatasetError("source binding contains no continuous rows")
        if any(row.pond_id != pond_id for row in rows):
            raise DatasetError("source rows do not bind to the evidence pond")
        if any(not (start <= row.timestamp_parsed <= end) for row in rows):
            raise DatasetError("continuous source row falls outside the evidence window")
        if any(record.pond_id != pond_id for record in support):
            raise DatasetError("support source row does not bind to the evidence pond")
        if any(record.event_start > end or record.event_end < start for record in support):
            raise DatasetError("support source row does not overlap the evidence window")
        return CanonicalWindow(pond_id, rows, start, end, support)
