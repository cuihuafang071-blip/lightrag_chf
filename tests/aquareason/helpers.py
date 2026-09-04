from __future__ import annotations

from datetime import datetime, timedelta

from aquareason.data import DATASET_ID, DATASET_VERSION, CanonicalRow, CanonicalWindow


def numeric_window(values: list[float], *, duplicate_conflict: bool = False, qc_flag: str = "") -> CanonicalWindow:
    start = datetime(2026, 1, 1)
    rows = []
    for index, value in enumerate(values):
        timestamp = start + timedelta(minutes=15 * index)
        rows.append(
            CanonicalRow(
                dataset_id=DATASET_ID,
                dataset_version=DATASET_VERSION,
                pond_id="synthetic_pond",
                source_file="golden/vector.csv",
                source_row=index + 2,
                timestamp_original=timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                timestamp_parsed=timestamp,
                values={"DO": float(value), "pH": 8.0, "temperature": 25.0},
                qc_fields={"QC_Flag_DateTime": "", "QC_Flag_DO": qc_flag if index == 0 else "", "QC_Flag_pH": ""},
                duplicate_conflict=False,
            )
        )
    if duplicate_conflict:
        timestamp = rows[3].timestamp_parsed
        rows[3] = CanonicalRow(**{**rows[3].__dict__, "duplicate_conflict": True})
        rows.insert(
            4,
            CanonicalRow(
                dataset_id=DATASET_ID,
                dataset_version=DATASET_VERSION,
                pond_id="synthetic_pond",
                source_file="golden/vector.csv",
                source_row=100,
                timestamp_original=timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                timestamp_parsed=timestamp,
                values={"DO": 99.0, "pH": 8.0, "temperature": 25.0},
                qc_fields={"QC_Flag_DateTime": "", "QC_Flag_DO": "", "QC_Flag_pH": ""},
                duplicate_conflict=True,
            ),
        )
    return CanonicalWindow("synthetic_pond", tuple(rows), min(row.timestamp_parsed for row in rows), max(row.timestamp_parsed for row in rows))
