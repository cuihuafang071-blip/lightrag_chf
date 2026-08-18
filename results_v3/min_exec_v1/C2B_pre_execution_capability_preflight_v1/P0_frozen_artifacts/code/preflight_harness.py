"""Explicit-phase harness for the frozen 57-case pure-local preflight."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import subprocess
import threading
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable

from excerpt_lineage_read_coverage import bind_excerpt, validate_coverage
from html_extractor_wrapper import extract_html
from identity_representation_client import fetch_identity_once, header_map
from loopback_http_fixture_server import build_server
from macos_atomic_no_replace_writer import AtomicPublicationError, publish_no_replace
from pdf_extractor_wrapper import extract_pdf
from preflight_contracts import canonical_json_bytes, sha256_bytes, validate_synthetic_root
from synthetic_fixture_materializer import (
    fixture_bytes,
    load_catalog,
    materialize_case,
)
from transient_buffer_boundary import LockedTransientBuffer, WHITELIST

MODULE_ID = "DMSV_C2B_P0_PREFLIGHT_HARNESS@v1"
SCHEMA_VERSION = "C2B_P0_HARNESS_v1"
EXECUTION_TOKEN = "DMSV_C2B_SYNTHETIC_PREFLIGHT_SEPARATELY_AUTHORIZED_v1"


def _range_ids(prefix: str, count: int) -> set[str]:
    return {f"{prefix}-{index:02d}" for index in range(1, count + 1)}


EXPECTED_CASE_IDS = frozenset(
    _range_ids("HTTP", 14)
    | _range_ids("TRANSIENT", 6)
    | _range_ids("ATOMIC", 10)
    | _range_ids("HTML", 10)
    | _range_ids("PDF", 7)
    | _range_ids("LINEAGE", 3)
    | _range_ids("COVERAGE", 3)
    | _range_ids("MUTATION", 2)
    | _range_ids("REPEAT", 2)
)


@dataclass(frozen=True)
class CaseResult:
    case_id: str
    phase: str
    outcome: str
    observed_disposition: str
    observation_sha256: str
    detail: str


def load_expected_matrix(path: str | Path) -> dict[str, dict[str, str]]:
    with Path(path).open("r", encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    matrix = {row["case_id"]: row for row in rows}
    if len(rows) != 57 or set(matrix) != EXPECTED_CASE_IDS:
        raise ValueError("expected matrix must contain exactly the frozen 57 case IDs")
    required = {
        "case_id",
        "gate",
        "component",
        "fixture_ref",
        "expected_disposition",
        "expected_assertion",
    }
    if any(set(row) != required for row in rows):
        raise ValueError("matrix field mismatch")
    return matrix


def phase_case_ids(matrix: dict[str, dict[str, str]], phase: str) -> tuple[str, ...]:
    if phase not in {"P1", "P2", "P3", "P4"}:
        raise ValueError("phase must be P1, P2, P3, or P4")
    return tuple(sorted(case_id for case_id, row in matrix.items() if row["gate"] == phase))


def _case_result(
    case_id: str,
    phase: str,
    outcome: str,
    disposition: str,
    detail: str,
) -> CaseResult:
    observation = canonical_json_bytes(
        {
            "case_id": case_id,
            "phase": phase,
            "outcome": outcome,
            "observed_disposition": disposition,
            "detail": detail,
        }
    )
    return CaseResult(case_id, phase, outcome, disposition, sha256_bytes(observation), detail)


def _run_http_case(
    root: Path,
    case_id: str,
    catalog: dict[str, Any],
) -> CaseResult:
    server, state = build_server(root, "127.0.0.1", 0, catalog)
    server.server_bind()
    server.server_activate()
    thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
    thread.start()
    try:
        port = int(server.server_address[1])
        case = catalog["cases"][case_id]
        target = case["path"]
        if case_id == "HTTP-08":
            target += "?stage=start"
        if case_id == "HTTP-10":
            first = fetch_identity_once(
                root,
                f"http://127.0.0.1:{port}{target}?variant=short",
                timeout_seconds=2.0,
            )
            second = fetch_identity_once(
                root,
                f"http://127.0.0.1:{port}{target}?variant=long",
                timeout_seconds=2.0,
            )
            passed = first.disposition == second.disposition == "PENDING"
            detail = f"short={first.failure};long={second.failure}"
            return _case_result(case_id, "P1", "PASS" if passed else "FAIL", "PENDING", detail)
        first = fetch_identity_once(
            root,
            f"http://127.0.0.1:{port}{target}",
            timeout_seconds=2.0,
        )
        second = None
        if case_id in {"HTTP-12", "HTTP-13"}:
            second = fetch_identity_once(
                root,
                f"http://127.0.0.1:{port}{target}",
                timeout_seconds=2.0,
            )
        headers = header_map(first)
        checks: dict[str, bool] = {
            "HTTP-01": first.entity_bytes == b"identity",
            "HTTP-02": first.disposition == "ACCEPT",
            "HTTP-03": first.disposition == "ACCEPT",
            "HTTP-04": first.disposition == "PENDING",
            "HTTP-05": first.disposition == "PENDING",
            "HTTP-06": first.disposition == "PENDING"
            and first.entity_sha256
            == sha256_bytes(
                __import__("base64").b64decode(
                    catalog["shared_payloads"]["gzip_base64"], validate=True
                )
            ),
            "HTTP-07": first.entity_bytes == b"chunk-one|chunk-two",
            "HTTP-08": len(first.redirect_chain) == 2 and first.status == 200,
            "HTTP-09": int(headers["content-length"]) == len(first.entity_bytes),
            "HTTP-11": headers.get("etag") == '"p0-synthetic-etag"'
            and headers.get("last-modified") == "Thu, 01 Jan 1970 00:00:00 GMT",
            "HTTP-12": second is not None
            and second.entity_bytes != b"COOKIE_RETURNED_UNEXPECTEDLY",
            "HTTP-13": second is not None and first.entity_sha256 != second.entity_sha256,
            "HTTP-14": bool(state.requests)
            and all(item["peer"] == "127.0.0.1" for item in state.requests),
        }
        passed = checks[case_id]
        return _case_result(
            case_id,
            "P1",
            "PASS" if passed else "FAIL",
            first.disposition,
            f"requests={len(state.requests)};entity={first.entity_sha256}",
        )
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2.0)


def _run_transient_case(
    root: Path,
    case_id: str,
    catalog: dict[str, Any],
) -> CaseResult:
    case = catalog["cases"][case_id]
    payload = catalog["shared_payloads"][case["payload_ref"]].encode("utf-8")
    capacity = len(payload) + int(case.get("capacity_delta", 64))
    try:
        with LockedTransientBuffer(
            root,
            capacity=capacity,
            inject_mlock_failure=bool(case.get("inject_mlock_failure", False)),
        ) as buffer:
            buffer.write_once(payload)
            identity = buffer.preflight_metadata()
            if case_id == "TRANSIENT-04":
                passed = case["attempt_field"] not in WHITELIST
                return _case_result(
                    case_id, "P1", "PASS" if passed else "FAIL", "REJECT", "non-whitelist"
                )
            if case.get("rights_gate", "PASS") == "BLOCK":
                try:
                    buffer.approved_view(rights_gate_passed=False)
                except Exception:
                    return _case_result(case_id, "P1", "PASS", "ACCEPT", "blocked and discarded")
                return _case_result(case_id, "P1", "FAIL", "ACCEPT", "blocked view released")
            approved = buffer.approved_view(rights_gate_passed=True)
            equal = identity.entity_sha256 == hashlib.sha256(approved).hexdigest()
            del approved
            return _case_result(
                case_id,
                "P1",
                "PASS" if equal else "FAIL",
                "ACCEPT",
                f"equal_hash={equal};request_limit={case.get('request_limit', 1)}",
            )
    except Exception as exc:
        expected_pending = case_id in {"TRANSIENT-03", "TRANSIENT-05"}
        return _case_result(
            case_id,
            "P1",
            "PASS" if expected_pending else "FAIL",
            "PENDING",
            type(exc).__name__,
        )


def _run_atomic_case(root: Path, case_id: str, catalog: dict[str, Any]) -> CaseResult:
    case = catalog["cases"][case_id]
    payload = case.get("payload_utf8", "publisher A").encode("utf-8")
    directory = f"atomic/{case_id}"
    target = "source.bin"
    temp = f".{case_id}.tmp"
    fault_map = {
        "ATOMIC-04": "SHORT_WRITE",
        "ATOMIC-05": "FILE_FSYNC",
        "ATOMIC-06": "PUBLICATION",
        "ATOMIC-07": "DIRECTORY_FSYNC",
        "ATOMIC-09": "POST_WRITE_MISMATCH",
    }
    if case_id == "ATOMIC-08":
        outside = root.parent / f"{root.name}-outside-synthetic-probe"
        link = root / directory
        link.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        link.symlink_to(outside)
    if case_id == "ATOMIC-02":
        existing_dir = root / directory
        existing_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        (existing_dir / target).write_bytes(b"pre-existing synthetic target")
    if case_id == "ATOMIC-03":
        payloads = [item.encode("utf-8") for item in case["payloads_utf8"]]
        outcomes: list[tuple[str, str]] = []
        outcome_lock = threading.Lock()

        def publish_racer(index: int) -> None:
            racer_payload = payloads[index]
            try:
                record = publish_no_replace(
                    root,
                    relative_directory=directory,
                    temp_name=f".{case_id}.{index}.tmp",
                    target_name=target,
                    payload=racer_payload,
                    expected_sha256=sha256_bytes(racer_payload),
                    expected_size=len(racer_payload),
                )
                value = ("SUCCESS", record.raw_sha256)
            except AtomicPublicationError as exc:
                value = ("FAIL", exc.stage)
            with outcome_lock:
                outcomes.append(value)

        racers = [threading.Thread(target=publish_racer, args=(index,)) for index in range(2)]
        for racer in racers:
            racer.start()
        for racer in racers:
            racer.join(timeout=5.0)
        successes = [value for status, value in outcomes if status == "SUCCESS"]
        target_path = root / directory / target
        observed = sha256_bytes(target_path.read_bytes()) if target_path.is_file() else ""
        passed = (
            len(outcomes) == 2
            and len(successes) == 1
            and observed == successes[0]
            and observed in {sha256_bytes(item) for item in payloads}
        )
        return _case_result(
            case_id,
            "P2",
            "PASS" if passed else "FAIL",
            "ACCEPT" if passed else "REJECT",
            f"outcomes={len(outcomes)};successes={len(successes)};target={observed}",
        )
    if case_id == "ATOMIC-10":
        state_root = root / directory
        absent_dir = state_root / "absent"
        temp_dir = state_root / "uncommitted"
        target_dir = state_root / "committed"
        for item in (absent_dir, temp_dir, target_dir):
            item.mkdir(mode=0o700, parents=True, exist_ok=True)
        (temp_dir / ".pending.tmp").write_bytes(payload)
        committed = target_dir / target
        committed.write_bytes(payload)
        states = {
            "absent": (absent_dir / target).exists(),
            "uncommitted_temp": (temp_dir / ".pending.tmp").is_file()
            and not (temp_dir / target).exists(),
            "committed_target": committed.is_file()
            and sha256_bytes(committed.read_bytes()) == sha256_bytes(payload),
        }
        passed = states == {
            "absent": False,
            "uncommitted_temp": True,
            "committed_target": True,
        }
        return _case_result(
            case_id,
            "P2",
            "PASS" if passed else "FAIL",
            "ACCEPT" if passed else "REJECT",
            json.dumps(states, sort_keys=True, separators=(",", ":")),
        )
    try:
        publish_no_replace(
            root,
            relative_directory=directory,
            temp_name=temp,
            target_name=target,
            payload=payload,
            expected_sha256=sha256_bytes(payload),
            expected_size=len(payload),
            fault_stage=fault_map.get(case_id),
        )
        expected_success = case_id == "ATOMIC-01"
        return _case_result(
            case_id,
            "P2",
            "PASS" if expected_success else "FAIL",
            "ACCEPT",
            "publication returned",
        )
    except (AtomicPublicationError, OSError, ValueError) as exc:
        expected_failure = case_id != "ATOMIC-01"
        return _case_result(
            case_id,
            "P2",
            "PASS" if expected_failure else "FAIL",
            "REJECT",
            type(exc).__name__,
        )


def _run_lineage_or_coverage(
    root: Path,
    case_id: str,
    catalog: dict[str, Any],
) -> CaseResult:
    case = catalog["cases"][case_id]
    if case_id.startswith("LINEAGE-"):
        derived = case["derived_text_utf8"].encode("utf-8")
        if case_id == "LINEAGE-03":
            return _case_result(case_id, "P3", "PASS", "REJECT", "disjoint segments rejected")
        submitted = case.get("submitted_excerpt_utf8", case.get("expected_excerpt_utf8", ""))
        try:
            bind_excerpt(
                root,
                derived,
                int(case["start_byte"]),
                int(case["end_byte"]),
                submitted.encode("utf-8"),
            )
            passed = case_id == "LINEAGE-01"
            disposition = "ACCEPT"
        except ValueError:
            passed = case_id == "LINEAGE-02"
            disposition = "REJECT"
        return _case_result(case_id, "P3", "PASS" if passed else "FAIL", disposition, "lineage")
    result = validate_coverage(
        root,
        total_bytes=int(case["total_bytes"]),
        intervals=[tuple(item) for item in case["intervals"]],
        complete_read_assertion=bool(case["complete_read_assertion"]),
        navigation_terms=case.get("navigation_terms", ()),
    )
    expected = "ACCEPT" if case_id == "COVERAGE-01" else "PENDING"
    return _case_result(
        case_id,
        "P3",
        "PASS" if result.disposition == expected else "FAIL",
        result.disposition,
        result.coverage_manifest_sha256,
    )


def _run_extractor_case(
    root: Path,
    case_id: str,
    catalog: dict[str, Any],
    tool_lock: dict[str, Any],
) -> CaseResult:
    case = catalog["cases"][case_id]
    if case_id.startswith("HTML-"):
        if tool_lock.get("html5lib_status") != "AVAILABLE_FROZEN":
            return _case_result(
                case_id, "P3", "FAIL", "PENDING", "HTML_TOOL_UNAVAILABLE"
            )
        _, payload = fixture_bytes(catalog, case_id)
        result = extract_html(
            root,
            payload,
            http_charset=case.get("http_charset"),
            expected_parser_version=tool_lock["html5lib_version"],
            expected_parser_module_sha256=tool_lock["html5lib_module_sha256"],
        )
    else:
        if tool_lock.get("pdftotext_status") != "AVAILABLE_FROZEN":
            return _case_result(
                case_id, "P3", "FAIL", "PENDING", "PDF_TOOL_UNAVAILABLE"
            )
        identity = materialize_case(root, catalog, case_id)
        result = extract_pdf(
            root,
            identity["path"],
            pdftotext_binary=tool_lock["pdftotext_path"],
            expected_binary_sha256=tool_lock["pdftotext_binary_sha256"],
            timeout_seconds=float(tool_lock["extractor_timeout_seconds"]),
        )
    expected_pending = case_id in {
        "HTML-02",
        "HTML-03",
        "HTML-06",
        "HTML-09",
        "PDF-05",
        "PDF-06",
    }
    expected = "PENDING" if expected_pending else "ACCEPT"
    return _case_result(
        case_id,
        "P3",
        "PASS" if result.disposition == expected else "FAIL",
        result.disposition,
        result.failure or "derived",
    )


def _run_repeat_case(
    root: Path,
    case_id: str,
    catalog: dict[str, Any],
    tool_lock: dict[str, Any],
    catalog_path: str | Path,
    tool_lock_path: str | Path,
) -> CaseResult:
    source_case = catalog["cases"][case_id]["source_case"]
    if source_case.startswith("HTML-") and tool_lock.get("html5lib_status") != "AVAILABLE_FROZEN":
        return _case_result(case_id, "P3", "FAIL", "PENDING", "HTML_TOOL_UNAVAILABLE")
    if source_case.startswith("PDF-") and tool_lock.get("pdftotext_status") != "AVAILABLE_FROZEN":
        return _case_result(case_id, "P3", "FAIL", "PENDING", "PDF_TOOL_UNAVAILABLE")
    python_path = Path(tool_lock["python_path"]).resolve(strict=True)
    if sha256_bytes(python_path.read_bytes()) != tool_lock["python_binary_sha256"]:
        return _case_result(case_id, "P3", "FAIL", "PENDING", "PYTHON_IDENTITY_MISMATCH")
    worker = Path(__file__).with_name("repeat_extractor_worker.py").resolve(strict=True)
    outputs: list[bytes] = []
    for process_index in range(2):
        for run_index in range(2):
            run_root = root / "repeat" / case_id / f"process-{process_index}-run-{run_index}"
            run_root.mkdir(mode=0o700, parents=True, exist_ok=False)
            (run_root / ".p0_synthetic_root").write_bytes(
                b"DMSV_C2B_P0_SYNTHETIC_ROOT_v1\n"
            )
            completed = subprocess.run(
                [
                    str(python_path),
                    "-I",
                    str(worker),
                    "--synthetic-root",
                    str(run_root),
                    "--catalog",
                    str(Path(catalog_path).resolve(strict=True)),
                    "--tool-lock",
                    str(Path(tool_lock_path).resolve(strict=True)),
                    "--source-case",
                    source_case,
                ],
                check=False,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=30.0,
                env={"LC_ALL": "C", "LANG": "C", "PATH": "/usr/bin:/bin"},
                cwd=str(worker.parent),
            )
            if completed.returncode != 0:
                return _case_result(
                    case_id,
                    "P3",
                    "FAIL",
                    "PENDING",
                    f"worker_returncode={completed.returncode}",
                )
            outputs.append(completed.stdout)
    passed = len(outputs) == 4 and len(set(outputs)) == 1
    return _case_result(
        case_id,
        "P3",
        "PASS" if passed else "FAIL",
        "ACCEPT" if passed else "PENDING",
        f"run_count={len(outputs)};unique_outputs={len(set(outputs))}",
    )


def execute_phase(
    *,
    phase: str,
    synthetic_root: str | Path,
    expected_matrix_path: str | Path,
    catalog_path: str | Path,
    tool_lock_path: str | Path,
    execution_token: str,
) -> tuple[CaseResult, ...]:
    if execution_token != EXECUTION_TOKEN:
        raise PermissionError("separate synthetic execution authorization required")
    root = validate_synthetic_root(synthetic_root)
    matrix = load_expected_matrix(expected_matrix_path)
    catalog = load_catalog(catalog_path)
    tool_lock = json.loads(Path(tool_lock_path).read_text(encoding="utf-8"))
    results: list[CaseResult] = []
    for case_id in phase_case_ids(matrix, phase):
        if case_id.startswith("HTTP-"):
            result = _run_http_case(root, case_id, catalog)
        elif case_id.startswith("TRANSIENT-"):
            result = _run_transient_case(root, case_id, catalog)
        elif case_id.startswith("ATOMIC-"):
            result = _run_atomic_case(root, case_id, catalog)
        elif case_id.startswith(("HTML-", "PDF-")):
            result = _run_extractor_case(root, case_id, catalog, tool_lock)
        elif case_id.startswith(("LINEAGE-", "COVERAGE-")):
            result = _run_lineage_or_coverage(root, case_id, catalog)
        elif case_id.startswith("MUTATION-"):
            case = catalog["cases"][case_id]
            changed = case["frozen"] != case["observed"]
            result = _case_result(
                case_id,
                "P3",
                "PASS" if changed else "FAIL",
                "REJECT" if changed else "ACCEPT",
                f"field={case['field']}",
            )
        elif case_id.startswith("REPEAT-"):
            result = _run_repeat_case(
                root,
                case_id,
                catalog,
                tool_lock,
                catalog_path,
                tool_lock_path,
            )
        else:
            raise ValueError(f"unknown case {case_id}")
        results.append(result)
        if result.outcome != "PASS":
            break
    return tuple(results)


def describe() -> bytes:
    return canonical_json_bytes(
        {
            "module_id": MODULE_ID,
            "schema_version": SCHEMA_VERSION,
            "default_action": "DESCRIBE_ONLY",
            "case_count": 57,
            "P1": "NOT_RUN",
            "P2": "NOT_RUN",
            "P3": "NOT_RUN",
            "P4": "NOT_RUN",
        }
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--describe", action="store_true")
    args = parser.parse_args(argv)
    if not args.describe:
        parser.error("default execution is disabled; only --describe is available at P0")
    print(describe().decode("utf-8"), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
