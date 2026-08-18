"""Deterministically materialize only frozen artificial fixture recipes."""

from __future__ import annotations

import base64
import json
import os
from pathlib import Path
from typing import Any

from preflight_contracts import (
    BoundaryFailure,
    SyntheticBoundaryError,
    reject_real_world_tokens,
    require_descendant,
    sha256_bytes,
    validate_synthetic_root,
)

MODULE_ID = "DMSV_C2B_P0_SYNTHETIC_FIXTURE_MATERIALIZER@v1"
SCHEMA_VERSION = "C2B_P0_FIXTURE_MATERIALIZER_v1"


def load_catalog(catalog_path: str | Path) -> dict[str, Any]:
    raw = Path(catalog_path).read_bytes()
    reject_real_world_tokens(raw)
    catalog = json.loads(raw.decode("utf-8", "strict"))
    if catalog.get("schema_version") != "P0_SYNTHETIC_FIXTURE_CATALOG_v1":
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "catalog schema")
    if catalog.get("synthetic_only") is not True or catalog.get("case_count") != 57:
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_SYNTHETIC, "catalog boundary")
    if set(catalog) != {
        "schema_version",
        "synthetic_only",
        "candidate_content_present",
        "external_url_present",
        "case_count",
        "shared_payloads",
        "cases",
    }:
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "catalog top-level field")
    if len(catalog["cases"]) != 57:
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "catalog case count")
    return catalog


def _pdf_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def build_minimal_pdf(recipe: dict[str, Any]) -> bytes:
    """Build a deterministic ASCII PDF fixture from an artificial recipe."""
    pages = recipe["pages"]
    page_count = len(pages)
    font_id = 3 + page_count * 2
    objects: list[bytes] = []
    objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")
    kids = " ".join(f"{3 + i * 2} 0 R" for i in range(page_count))
    objects.append(f"<< /Type /Pages /Kids [{kids}] /Count {page_count} >>".encode("ascii"))
    for index, items in enumerate(pages):
        page_id = 3 + index * 2
        stream_id = page_id + 1
        page_obj = (
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            f"/Resources << /Font << /F1 {font_id} 0 R >> >> /Contents {stream_id} 0 R >>"
        ).encode("ascii")
        commands: list[str] = []
        for item in items:
            if "raw_pdf_string" in item:
                shown = item["raw_pdf_string"]
            else:
                shown = _pdf_escape(item["text"])
            commands.append(
                f"BT /F1 12 Tf {int(item['x'])} {int(item['y'])} Td ({shown}) Tj ET"
            )
        stream = ("\n".join(commands) + ("\n" if commands else "")).encode("ascii")
        stream_obj = (
            f"<< /Length {len(stream)} >>\nstream\n".encode("ascii")
            + stream
            + b"endstream"
        )
        objects.extend([page_obj, stream_obj])
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")

    output = bytearray(b"%PDF-1.4\n%\x80\x81\x82\x83\n")
    offsets = [0]
    for object_id, body in enumerate(objects, start=1):
        offsets.append(len(output))
        output.extend(f"{object_id} 0 obj\n".encode("ascii"))
        output.extend(body)
        output.extend(b"\nendobj\n")
    xref_offset = len(output)
    output.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(
        (
            f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_offset}\n%%EOF\n"
        ).encode("ascii")
    )
    return bytes(output)


def fixture_bytes(catalog: dict[str, Any], case_id: str) -> tuple[str, bytes]:
    reject_real_world_tokens(case_id)
    case = catalog["cases"][case_id]
    kind = case["kind"]
    if kind == "html":
        if "bytes_base64" in case:
            return ".html", base64.b64decode(case["bytes_base64"], validate=True)
        return ".html", case["bytes_utf8"].encode("utf-8")
    if kind == "pdf_recipe":
        return ".pdf", build_minimal_pdf(case)
    raise SyntheticBoundaryError(
        BoundaryFailure.NOT_AUTHORIZED, f"{case_id} has no materialized file"
    )


def materialize_case(
    synthetic_root: str | Path,
    catalog: dict[str, Any],
    case_id: str,
) -> dict[str, str | int]:
    root = validate_synthetic_root(synthetic_root)
    suffix, payload = fixture_bytes(catalog, case_id)
    target = require_descendant(root, root / "materialized" / f"{case_id}{suffix}")
    target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 0o600)
    try:
        view = memoryview(payload)
        written = 0
        while written < len(view):
            count = os.write(fd, view[written:])
            if count <= 0:
                raise OSError("short fixture write")
            written += count
        os.fsync(fd)
    finally:
        os.close(fd)
    return {
        "case_id": case_id,
        "path": str(target),
        "size": len(payload),
        "raw_sha256": sha256_bytes(payload),
    }
