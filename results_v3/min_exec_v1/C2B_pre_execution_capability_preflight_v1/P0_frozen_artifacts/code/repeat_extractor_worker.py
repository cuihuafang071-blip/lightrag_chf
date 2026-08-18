"""One explicit clean-process extraction worker for REPEAT-01/02."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from html_extractor_wrapper import extract_html
from pdf_extractor_wrapper import extract_pdf
from preflight_contracts import canonical_json_bytes, validate_synthetic_root
from synthetic_fixture_materializer import fixture_bytes, load_catalog, materialize_case

MODULE_ID = "DMSV_C2B_P0_REPEAT_EXTRACTOR_WORKER@v1"
SCHEMA_VERSION = "C2B_P0_REPEAT_WORKER_v1"


def execute_once(
    *,
    synthetic_root: str | Path,
    catalog_path: str | Path,
    tool_lock_path: str | Path,
    source_case: str,
) -> bytes:
    root = validate_synthetic_root(synthetic_root)
    catalog = load_catalog(catalog_path)
    tool_lock = json.loads(Path(tool_lock_path).read_text(encoding="utf-8"))
    case = catalog["cases"][source_case]
    if source_case.startswith("HTML-"):
        _, payload = fixture_bytes(catalog, source_case)
        result = extract_html(
            root,
            payload,
            http_charset=case.get("http_charset"),
            expected_parser_version=tool_lock["html5lib_version"],
            expected_parser_module_sha256=tool_lock["html5lib_module_sha256"],
        )
    elif source_case.startswith("PDF-"):
        identity = materialize_case(root, catalog, source_case)
        result = extract_pdf(
            root,
            identity["path"],
            pdftotext_binary=tool_lock["pdftotext_path"],
            expected_binary_sha256=tool_lock["pdftotext_binary_sha256"],
            timeout_seconds=float(tool_lock["extractor_timeout_seconds"]),
        )
    else:
        raise ValueError("repeat worker accepts only frozen HTML/PDF source cases")
    return canonical_json_bytes(
        {
            "schema_version": SCHEMA_VERSION,
            "source_case": source_case,
            "disposition": result.disposition,
            "derived_sha256": result.derived_sha256,
            "failure": result.failure,
        }
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--synthetic-root", required=True)
    parser.add_argument("--catalog", required=True)
    parser.add_argument("--tool-lock", required=True)
    parser.add_argument("--source-case", required=True)
    args = parser.parse_args(argv)
    output = execute_once(
        synthetic_root=args.synthetic_root,
        catalog_path=args.catalog,
        tool_lock_path=args.tool_lock,
        source_case=args.source_case,
    )
    print(output.decode("utf-8"), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
