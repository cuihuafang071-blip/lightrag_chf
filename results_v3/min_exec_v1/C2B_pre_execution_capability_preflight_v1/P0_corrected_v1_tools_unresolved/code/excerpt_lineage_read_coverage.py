"""Exact excerpt lineage and canonical read-coverage validation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from preflight_contracts import canonical_json_bytes, sha256_bytes, validate_synthetic_root

MODULE_ID = "DMSV_C2B_P0_EXCERPT_LINEAGE_READ_COVERAGE@v2"
SCHEMA_VERSION = "C2B_P0_LINEAGE_COVERAGE_v2"


@dataclass(frozen=True)
class ExcerptLineage:
    derived_text_raw_sha256: str
    start_byte_offset: int
    end_byte_offset: int
    excerpt_text_raw_sha256: str


@dataclass(frozen=True)
class CoverageResult:
    disposition: str
    coverage_manifest_sha256: str
    canonical_manifest_bytes: bytes
    uncovered_intervals: tuple[tuple[int, int], ...]


def bind_excerpt(
    synthetic_root: str | Path,
    derived_bytes: bytes,
    start_byte_offset: int,
    end_byte_offset: int,
    submitted_excerpt: bytes,
) -> ExcerptLineage:
    validate_synthetic_root(synthetic_root)
    if not 0 <= start_byte_offset <= end_byte_offset <= len(derived_bytes):
        raise ValueError("invalid half-open offsets")
    sliced = derived_bytes[start_byte_offset:end_byte_offset]
    if sliced != submitted_excerpt:
        raise ValueError("excerpt is not the exact continuous byte slice")
    submitted_excerpt.decode("utf-8", "strict")
    return ExcerptLineage(
        sha256_bytes(derived_bytes),
        start_byte_offset,
        end_byte_offset,
        sha256_bytes(submitted_excerpt),
    )


def bind_single_segment_excerpt(
    synthetic_root: str | Path,
    derived_bytes: bytes,
    segments: Iterable[tuple[int, int]],
    submitted_excerpt: bytes,
) -> ExcerptLineage:
    """Reject disjoint passages before producing any excerpt identity."""
    frozen_segments = tuple(segments)
    if len(frozen_segments) != 1:
        raise ValueError("exactly one continuous segment is required")
    start, end = frozen_segments[0]
    return bind_excerpt(
        synthetic_root,
        derived_bytes,
        int(start),
        int(end),
        submitted_excerpt,
    )


def _canonical_intervals(
    total_bytes: int,
    intervals: Iterable[tuple[int, int]],
) -> tuple[tuple[int, int], ...]:
    ordered = tuple(sorted((int(start), int(end)) for start, end in intervals))
    previous_end = 0
    for start, end in ordered:
        if start < previous_end or start < 0 or end < start or end > total_bytes:
            raise ValueError("coverage intervals are invalid or overlapping")
        previous_end = end
    return ordered


def _gaps(total_bytes: int, intervals: tuple[tuple[int, int], ...]) -> tuple[tuple[int, int], ...]:
    gaps: list[tuple[int, int]] = []
    cursor = 0
    for start, end in intervals:
        if start > cursor:
            gaps.append((cursor, start))
        cursor = end
    if cursor < total_bytes:
        gaps.append((cursor, total_bytes))
    return tuple(gaps)


def validate_coverage(
    synthetic_root: str | Path,
    *,
    total_bytes: int,
    intervals: Iterable[tuple[int, int]],
    complete_read_assertion: bool,
    navigation_terms: Iterable[str] = (),
) -> CoverageResult:
    validate_synthetic_root(synthetic_root)
    ordered = _canonical_intervals(total_bytes, intervals)
    uncovered = _gaps(total_bytes, ordered)
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "total_derived_text_bytes": total_bytes,
        "examined_intervals": [list(item) for item in ordered],
        "uncovered_intervals": [list(item) for item in uncovered],
        "navigation_terms": list(navigation_terms),
        "search_terms_are_evidence": False,
        "complete_read_assertion": bool(complete_read_assertion),
    }
    canonical = canonical_json_bytes(manifest)
    disposition = "ACCEPT" if complete_read_assertion and not uncovered else "PENDING"
    return CoverageResult(disposition, sha256_bytes(canonical), canonical, uncovered)
