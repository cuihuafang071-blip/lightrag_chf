"""Two-run clean-process extractor worker with independent authority recheck."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from html_extractor_wrapper import extract_html
from pdf_extractor_wrapper import extract_pdf
from preflight_contracts import (
    DetachedAuthorizationCapability,
    canonical_json_bytes,
    reject_real_world_tokens,
    validate_synthetic_root,
    verify_detached_authorization,
)
from synthetic_fixture_materializer import fixture_bytes, load_catalog, materialize_case

MODULE_ID = "DMSV_C2B_P0_REPEAT_EXTRACTOR_WORKER@v2"
SCHEMA_VERSION = "C2B_P0_REPEAT_WORKER_v2"
SENTINEL_BYTES = b"DMSV_C2B_P0_SYNTHETIC_ROOT_v2\n"


def _run_once(
    *,
    run_root: Path,
    catalog: dict[str, object],
    tool_lock: dict[str, object],
    source_case: str,
) -> dict[str, object]:
    case = catalog["cases"][source_case]  # type: ignore[index]
    if source_case.startswith("HTML-"):
        _, payload = fixture_bytes(catalog, source_case)
        result = extract_html(
            run_root,
            payload,
            http_charset=case.get("http_charset"),  # type: ignore[union-attr]
            extractor_manifest=tool_lock["html_extractor_manifest"],  # type: ignore[arg-type]
            expected_manifest_sha256=str(tool_lock["html_extractor_manifest_sha256"]),
        )
    elif source_case.startswith("PDF-"):
        identity = materialize_case(run_root, catalog, source_case)
        result = extract_pdf(
            run_root,
            identity["path"],
            extractor_manifest=tool_lock["pdf_extractor_manifest"],  # type: ignore[arg-type]
            expected_manifest_sha256=str(tool_lock["pdf_extractor_manifest_sha256"]),
            expected_page_separator_count=int(
                case["expected_page_separator_count"]  # type: ignore[index]
            ),
            timeout_seconds=float(tool_lock["extractor_timeout_seconds"]),
        )
    else:
        raise ValueError("repeat worker accepts only frozen HTML/PDF source cases")
    return {
        "disposition": result.disposition,
        "derived_sha256": result.derived_sha256,
        "extractor_manifest_sha256": result.extractor_manifest_sha256,
        "invocation_count": result.invocation_count,
        "failure": result.failure,
    }


def execute_twice(
    *,
    artifact_root: str | Path,
    synthetic_root: str | Path,
    authorization: DetachedAuthorizationCapability,
    source_case: str,
) -> bytes:
    reject_real_world_tokens(source_case)
    verify_detached_authorization(
        authorization,
        artifact_root=artifact_root,
        expected_phase="P3",
        expected_command="P3_EXECUTE",
    )
    root = validate_synthetic_root(synthetic_root)
    artifact = Path(artifact_root).resolve(strict=True)
    catalog = load_catalog(artifact / "fixtures/synthetic_fixture_catalog.json")
    tool_lock = json.loads((artifact / "tool_lock.json").read_text(encoding="utf-8"))
    outputs: list[dict[str, object]] = []
    for run_index in range(2):
        run_root = root / f"run-{run_index}"
        run_root.mkdir(mode=0o700, parents=True, exist_ok=False)
        (run_root / ".p0_synthetic_root").write_bytes(SENTINEL_BYTES)
        outputs.append(
            _run_once(
                run_root=run_root,
                catalog=catalog,
                tool_lock=tool_lock,
                source_case=source_case,
            )
        )
    return canonical_json_bytes(
        {
            "schema_version": SCHEMA_VERSION,
            "source_case": source_case,
            "run_count": 2,
            "runs": outputs,
        }
    )


def _read_fd(fd: int) -> bytes:
    chunks: list[bytes] = []
    while True:
        chunk = os.read(fd, 65536)
        if not chunk:
            return b"".join(chunks)
        chunks.append(chunk)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", required=True)
    parser.add_argument("--synthetic-root", required=True)
    parser.add_argument("--source-case", required=True)
    parser.add_argument("--authorization-record-fd", type=int, required=True)
    parser.add_argument("--authorization-pin-fd", type=int, required=True)
    parser.add_argument("--execution-token-fd", type=int, required=True)
    args = parser.parse_args(argv)
    capability = DetachedAuthorizationCapability(
        record_bytes=_read_fd(args.authorization_record_fd),
        pinned_record_raw_sha256=_read_fd(args.authorization_pin_fd).decode("ascii", "strict"),
        opaque_execution_token=_read_fd(args.execution_token_fd),
        supervisor_verified=True,
    )
    output = execute_twice(
        artifact_root=args.artifact_root,
        synthetic_root=args.synthetic_root,
        authorization=capability,
        source_case=args.source_case,
    )
    print(output.decode("utf-8"), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
