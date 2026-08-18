"""Single-candidate Poppler pdftotext native-layer wrapper."""

from __future__ import annotations

import hashlib
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

from preflight_contracts import (
    BoundaryFailure,
    SyntheticBoundaryError,
    canonical_json_bytes,
    require_descendant,
    sha256_bytes,
    validate_synthetic_root,
)

MODULE_ID = "DMSV_C2B_P0_PDF_EXTRACTOR_WRAPPER@v2"
SCHEMA_VERSION = "C2B_P0_PDF_EXTRACTOR_v2"
FIXED_ARGUMENTS = ("-layout", "-enc", "UTF-8", "-eol", "unix")
PAGE_SEPARATOR = b"\x0c\n"
_MANIFEST_FIELDS = {
    "schema_version",
    "status",
    "wrapper_raw_sha256",
    "provider",
    "binary_path",
    "binary_version",
    "binary_raw_sha256",
    "dynamic_libraries",
    "dynamic_library_inventory_sha256",
    "arguments",
    "reading_order_mode",
    "page_separator_hex",
    "garbled_text_rules_sha256",
}


@dataclass(frozen=True)
class PdfExtractionResult:
    disposition: str
    derived_bytes: bytes
    derived_sha256: str | None
    extractor_manifest_sha256: str
    invocation_count: int
    failure: str | None


def _dynamic_inventory(paths: list[str]) -> str:
    rows: list[dict[str, str | int]] = []
    for item in paths:
        path = Path(item).resolve(strict=True)
        payload = path.read_bytes()
        rows.append(
            {
                "path": str(path),
                "size": len(payload),
                "raw_sha256": sha256_bytes(payload),
            }
        )
    return sha256_bytes(canonical_json_bytes(rows))


def verify_pdf_manifest(
    manifest: Mapping[str, Any],
    expected_manifest_sha256: str,
) -> str:
    if set(manifest) != _MANIFEST_FIELDS:
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "PDF manifest")
    manifest_hash = sha256_bytes(canonical_json_bytes(dict(manifest)))
    if manifest_hash != expected_manifest_sha256:
        raise SyntheticBoundaryError(BoundaryFailure.HASH_MISMATCH, "PDF manifest")
    wrapper_hash = sha256_bytes(Path(__file__).resolve(strict=True).read_bytes())
    if wrapper_hash != manifest["wrapper_raw_sha256"]:
        raise SyntheticBoundaryError(BoundaryFailure.HASH_MISMATCH, "PDF wrapper")
    if (
        manifest["schema_version"] != "C2B_P0_PDF_EXTRACTOR_MANIFEST_v1"
        or manifest["provider"] != "Poppler"
        or tuple(manifest["arguments"]) != FIXED_ARGUMENTS
        or manifest["reading_order_mode"] != "PHYSICAL_LAYOUT"
        or manifest["page_separator_hex"] != PAGE_SEPARATOR.hex()
    ):
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "PDF manifest values")
    return manifest_hash


def _garbled_text(decoded: str) -> bool:
    if "\ufffd" in decoded or "\x00" in decoded:
        return True
    allowed_controls = {"\t", "\n", "\f"}
    return any(ord(character) < 32 and character not in allowed_controls for character in decoded)


def extract_pdf(
    synthetic_root: str | Path,
    pdf_path: str | Path,
    *,
    extractor_manifest: Mapping[str, Any],
    expected_manifest_sha256: str,
    expected_page_separator_count: int,
    timeout_seconds: float,
) -> PdfExtractionResult:
    root = validate_synthetic_root(synthetic_root)
    manifest_hash = verify_pdf_manifest(extractor_manifest, expected_manifest_sha256)
    if extractor_manifest["status"] != "AVAILABLE_FROZEN":
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 0, "TOOL_UNAVAILABLE"
        )
    source = require_descendant(root, pdf_path).resolve(strict=True)
    if source.suffix.lower() != ".pdf":
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_SYNTHETIC, "PDF suffix required")
    binary = Path(str(extractor_manifest["binary_path"])).resolve(strict=True)
    if sha256_bytes(binary.read_bytes()) != extractor_manifest["binary_raw_sha256"]:
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 0, "TOOL_IDENTITY_MISMATCH"
        )
    libraries = list(extractor_manifest["dynamic_libraries"])
    if _dynamic_inventory(libraries) != extractor_manifest["dynamic_library_inventory_sha256"]:
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 0, "TOOL_IDENTITY_MISMATCH"
        )
    command = [str(binary), *FIXED_ARGUMENTS, str(source), "-"]
    completed = subprocess.run(
        command,
        check=False,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout_seconds,
        env={"LC_ALL": "C", "LANG": "C", "PATH": "/usr/bin:/bin"},
    )
    if completed.returncode != 0:
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 1, "EXTRACTOR_FAILURE"
        )
    output = completed.stdout
    try:
        decoded = output.decode("utf-8", "strict")
    except UnicodeDecodeError:
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 1, "INVALID_UTF8"
        )
    if output.count(PAGE_SEPARATOR) != expected_page_separator_count:
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 1, "PAGE_SEPARATOR"
        )
    if b"\x0c" in output.replace(PAGE_SEPARATOR, b""):
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 1, "PAGE_SEPARATOR"
        )
    if _garbled_text(decoded):
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 1, "GARBLED_TEXT"
        )
    if not output.strip(b"\t\n\f "):
        return PdfExtractionResult(
            "PENDING", b"", None, manifest_hash, 1, "NO_NATIVE_TEXT"
        )
    return PdfExtractionResult(
        "ACCEPT",
        output,
        hashlib.sha256(output).hexdigest(),
        manifest_hash,
        1,
        None,
    )
