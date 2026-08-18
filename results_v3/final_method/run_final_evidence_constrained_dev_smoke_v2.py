#!/usr/bin/env python3
"""Explicit local API entry for the frozen v1 final-method DEV smoke runner."""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
from typing import Any


HERE = Path(__file__).resolve().parent
V1_RUNNER = HERE / "run_final_evidence_constrained_dev_smoke_v1.py"
V1_RESULT = HERE / "final_evidence_constrained_method_dev_smoke_and_freeze_v1.json"
V2_RESULT = HERE / "final_evidence_constrained_method_dev_smoke_and_freeze_v2.json"

EXPECTED_V1_RUNNER_SHA256 = (
    "f86ecd64f19e75dddad233bbfd43dbe153db06c29e82b97437936c165f787072"
)
EXPECTED_V1_RESULT_SHA256 = (
    "5f609b498285e8dbea01965ae96ff39e833a52b04f1a4e2a2a83cc931b47ed68"
)
EXPECTED_V1_OUTPUT_NAME = (
    "final_evidence_constrained_method_dev_smoke_and_freeze_v1.json"
)
V2_RECORD_TYPE = "FINAL_EVIDENCE_CONSTRAINED_METHOD_DEV_SMOKE_AND_FREEZE_V2"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def fail(code: str) -> None:
    raise RuntimeError(code)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the frozen final-method DEV API smoke into the v2 artifact."
    )
    parser.add_argument(
        "--execute-api",
        action="store_true",
        help="Explicitly authorize the existing frozen 12-call DEV API execution path.",
    )
    args = parser.parse_args(argv)
    if not args.execute_api:
        parser.error("--execute-api is required")
    return args


def load_frozen_v1() -> Any:
    if sha256_file(V1_RUNNER) != EXPECTED_V1_RUNNER_SHA256:
        fail("V1_RUNNER_SHA256_MISMATCH")
    if sha256_file(V1_RESULT) != EXPECTED_V1_RESULT_SHA256:
        fail("V1_RESULT_SHA256_MISMATCH")
    if V2_RESULT.exists() or V2_RESULT.is_symlink():
        fail("V2_OUTPUT_ALREADY_EXISTS")

    # Prevent import bytecode from creating any artifact beyond the authorized v2 JSON.
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("frozen_final_method_v1", V1_RUNNER)
    if spec is None or spec.loader is None:
        fail("V1_RUNNER_IMPORT_FAILED")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if module.OUTPUT.name != EXPECTED_V1_OUTPUT_NAME:
        fail("V1_OUTPUT_BINDING_MISMATCH")
    return module


def version_v2_artifact() -> None:
    if not V2_RESULT.is_file():
        fail("V2_OUTPUT_NOT_CREATED")
    result = json.loads(V2_RESULT.read_text(encoding="utf-8"))
    if result.get("record_type") != "FINAL_EVIDENCE_CONSTRAINED_METHOD_DEV_SMOKE_AND_FREEZE_V1":
        fail("DELEGATED_RESULT_RECORD_TYPE_MISMATCH")
    result["record_type"] = V2_RECORD_TYPE
    V2_RESULT.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def main(argv: list[str]) -> int:
    parse_args(argv)

    # Presence only: credential and endpoint values are never read into this wrapper,
    # printed, logged, or persisted. The frozen v1 delegate consumes them in-process.
    if not os.environ.get("SILICONFLOW_API_KEY") or not os.environ.get(
        "SILICONFLOW_BASE_URL"
    ):
        fail("API_ENVIRONMENT_UNAVAILABLE")

    module = load_frozen_v1()
    module.OUTPUT = V2_RESULT
    asyncio.run(module.main())
    version_v2_artifact()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
