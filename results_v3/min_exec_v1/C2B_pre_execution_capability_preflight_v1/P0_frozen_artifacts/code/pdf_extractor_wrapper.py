"""Single-candidate Poppler pdftotext native-layer wrapper."""

from __future__ import annotations

import hashlib
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path

from preflight_contracts import (
    BoundaryFailure,
    SyntheticBoundaryError,
    require_descendant,
    validate_synthetic_root,
)

MODULE_ID = "DMSV_C2B_P0_PDF_EXTRACTOR_WRAPPER@v1"
SCHEMA_VERSION = "C2B_P0_PDF_EXTRACTOR_v1"
FIXED_ARGUMENTS = ("-layout", "-enc", "UTF-8", "-eol", "unix")
PAGE_SEPARATOR = b"\x0c\n"


@dataclass(frozen=True)
class PdfExtractionResult:
    disposition: str
    derived_bytes: bytes
    derived_sha256: str | None
    binary_sha256: str | None
    failure: str | None


def extract_pdf(
    synthetic_root: str | Path,
    pdf_path: str | Path,
    *,
    pdftotext_binary: str | Path,
    expected_binary_sha256: str,
    timeout_seconds: float,
) -> PdfExtractionResult:
    root = validate_synthetic_root(synthetic_root)
    source = require_descendant(root, pdf_path).resolve(strict=True)
    binary = Path(pdftotext_binary).resolve(strict=True)
    binary_hash = hashlib.sha256(binary.read_bytes()).hexdigest()
    if binary_hash != expected_binary_sha256:
        return PdfExtractionResult("PENDING", b"", None, binary_hash, "TOOL_IDENTITY_MISMATCH")
    if source.suffix.lower() != ".pdf":
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_SYNTHETIC, "PDF suffix required")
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
        return PdfExtractionResult("PENDING", b"", None, binary_hash, "EXTRACTOR_FAILURE")
    output = completed.stdout.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    try:
        output.decode("utf-8", "strict")
    except UnicodeDecodeError:
        return PdfExtractionResult("PENDING", b"", None, binary_hash, "INVALID_UTF8")
    if b"\x0c" in output and b"\x0c\n" not in output:
        return PdfExtractionResult("PENDING", b"", None, binary_hash, "PAGE_SEPARATOR")
    if not output.strip(b"\x00\t\n\r\f "):
        return PdfExtractionResult("PENDING", b"", None, binary_hash, "NO_NATIVE_TEXT")
    return PdfExtractionResult(
        "ACCEPT",
        output,
        hashlib.sha256(output).hexdigest(),
        binary_hash,
        None,
    )
