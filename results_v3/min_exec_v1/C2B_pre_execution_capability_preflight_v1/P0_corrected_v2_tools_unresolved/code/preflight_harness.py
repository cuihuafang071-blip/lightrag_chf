"""Authority-gated harness for the corrected 57-case pure-local preflight."""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import json
import os
import signal
import stat
import subprocess
import threading
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable, Mapping

from excerpt_lineage_read_coverage import (
    bind_excerpt,
    bind_single_segment_excerpt,
    validate_coverage,
)
from html_extractor_wrapper import extract_html, verify_html_manifest
from identity_representation_client import fetch_identity_once, header_map
from loopback_http_fixture_server import build_server
from macos_atomic_no_replace_writer import (
    PROGRESS_STAGES,
    AtomicPublicationError,
    OperationAdapter,
    publish_no_replace,
)
from pdf_extractor_wrapper import extract_pdf, verify_pdf_manifest
from preflight_contracts import (
    CASE_TO_PHASE,
    EXPECTED_CASE_IDS,
    P4_CANDIDATE_IDS,
    DetachedAuthorizationCapability,
    SyntheticBoundaryError,
    canonical_json_bytes,
    expected_assertion_id,
    reject_real_world_tokens,
    sha256_bytes,
    validate_synthetic_root,
    verify_detached_authorization,
)
from synthetic_fixture_materializer import fixture_bytes, load_catalog, materialize_case
from transient_buffer_boundary import LockedTransientBuffer

MODULE_ID = "DMSV_C2B_P0_PREFLIGHT_HARNESS@v3"
SCHEMA_VERSION = "C2B_P0_HARNESS_v3"
EXPECTED_MATRIX_FIELDS = (
    "case_id",
    "gate",
    "component",
    "fixture_ref",
    "expected_disposition",
    "assertion_id",
    "expected_assertion",
)
EXPECTED_DISPOSITIONS = {
    "EXPECT_ACCEPT": "ACCEPT",
    "EXPECT_PENDING": "PENDING",
    "EXPECT_REJECT": "REJECT",
}
BLOCKER_PRIORITY = (
    "BLOCKED_VERSION_TRANSITION",
    "BLOCKED_RIGHTS_MAPPING",
    "BLOCKED_EFFECTIVE_T07_COVERAGE",
    "BLOCKED_CARRIER_CAPABILITY",
    "BLOCKED_EXTRACTOR_CAPABILITY",
    "PENDING_PREFLIGHT_VALIDATION",
)
SENTINEL_BYTES = b"DMSV_C2B_P0_SYNTHETIC_ROOT_v2\n"


@dataclass(frozen=True)
class CaseObservation:
    case_id: str
    phase: str
    observed_disposition: str
    evidence: Mapping[str, Any]
    evidence_sha256: str


@dataclass(frozen=True)
class CaseResult:
    case_id: str
    phase: str
    outcome: str
    expected_disposition: str
    observed_disposition: str
    assertion_id: str
    central_predicate_result: bool | None
    expected_assertion_sha256: str
    evidence: Mapping[str, Any]
    evidence_sha256: str


@dataclass(frozen=True)
class PhaseResultBundle:
    phase: str
    authorization_identity: str
    authority_bundle_sha256: str
    ordered_case_results: tuple[CaseResult, ...]
    attempted_case_count: int
    stop_case_id: str | None
    stop_reason: str | None
    remaining_NOT_RUN_count: int
    phase_result_set_sha256: str
    phase_bundle_sha256: str


@dataclass(frozen=True)
class ClosureResult:
    closure_status: str
    result_count: int
    result_set_sha256: str
    candidate_ledger: tuple[Mapping[str, Any], ...]
    blocking_reason_set: tuple[str, ...]
    effective_readiness: str
    P1_writer_identity: Mapping[str, Any] | None
    P2_writer_identity: Mapping[str, Any] | None
    writer_identity_consistent: bool
    real_C2B_execution_authorized: bool
    closure_sha256: str


def load_expected_matrix(path: str | Path) -> dict[str, dict[str, str]]:
    raw = Path(path).read_bytes()
    reject_real_world_tokens(raw)
    with Path(path).open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if tuple(reader.fieldnames or ()) != EXPECTED_MATRIX_FIELDS:
            raise ValueError("matrix closed field order mismatch")
        rows = list(reader)
    if len(rows) != 57:
        raise ValueError("matrix must contain exactly 57 rows")
    if tuple(row["case_id"] for row in rows) != EXPECTED_CASE_IDS:
        raise ValueError("matrix case order is immutable")
    matrix: dict[str, dict[str, str]] = {}
    for row in rows:
        case_id = row["case_id"]
        if (
            row["gate"] != CASE_TO_PHASE[case_id]
            or row["assertion_id"] != expected_assertion_id(case_id)
            or row["expected_disposition"] not in EXPECTED_DISPOSITIONS
            or not row["expected_assertion"].strip()
            or case_id in matrix
        ):
            raise ValueError(f"matrix semantic binding failed for {case_id}")
        matrix[case_id] = row
    return matrix


def phase_case_ids(phase: str) -> tuple[str, ...]:
    if phase not in {"P1", "P2", "P3"}:
        raise ValueError("case phases are P1, P2, or P3")
    return tuple(case_id for case_id in EXPECTED_CASE_IDS if CASE_TO_PHASE[case_id] == phase)


AssertionPredicate = Callable[[Mapping[str, Any], Mapping[str, Any]], bool]


def _make_closed_predicate(
    case_id: str,
    expected_disposition: str,
) -> AssertionPredicate:
    """Build one case-bound predicate; unknown IDs never receive a callable."""

    def predicate(evidence: Mapping[str, Any], fixture_parameters: Mapping[str, Any]) -> bool:
        facts = evidence.get("contract_facts")
        if not isinstance(facts, Mapping) or not facts:
            return False
        if any(not isinstance(name, str) or not isinstance(value, bool) for name, value in facts.items()):
            return False
        fixture_binding = sha256_bytes(canonical_json_bytes(fixture_parameters))
        return (
            evidence.get("case_id") == case_id
            and evidence.get("observed_disposition") == expected_disposition
            and evidence.get("fixture_parameters_sha256") == fixture_binding
            and all(facts.values())
        )

    return predicate


_EXPECTED_DISPOSITION_BY_CASE = {
    case_id: EXPECTED_DISPOSITIONS[
        "EXPECT_PENDING"
        if case_id in {
            "HTTP-04", "HTTP-05", "HTTP-06", "HTTP-10",
            "TRANSIENT-03", "TRANSIENT-05",
            "HTML-02", "HTML-03", "HTML-06", "HTML-09",
            "PDF-05", "PDF-06",
            "COVERAGE-02", "COVERAGE-03",
        }
        else "EXPECT_REJECT"
        if case_id in {
            "TRANSIENT-04",
            "ATOMIC-02", "ATOMIC-04", "ATOMIC-05", "ATOMIC-06",
            "ATOMIC-07", "ATOMIC-08", "ATOMIC-09",
            "LINEAGE-02", "LINEAGE-03",
            "MUTATION-01", "MUTATION-02",
        }
        else "EXPECT_ACCEPT"
    ]
    for case_id in EXPECTED_CASE_IDS
}

ASSERTION_REGISTRY: dict[str, AssertionPredicate] = {
    expected_assertion_id(case_id): _make_closed_predicate(
        case_id, _EXPECTED_DISPOSITION_BY_CASE[case_id]
    )
    for case_id in EXPECTED_CASE_IDS
}
if (
    len(ASSERTION_REGISTRY) != 57
    or set(ASSERTION_REGISTRY)
    != {expected_assertion_id(case_id) for case_id in EXPECTED_CASE_IDS}
):
    raise RuntimeError("closed assertion registry must cover exactly 57 assertion IDs")


def evaluate_observation(
    row: Mapping[str, str],
    observation: CaseObservation,
    fixture_parameters: Mapping[str, Any],
) -> CaseResult:
    assertion_id = row["assertion_id"]
    if assertion_id not in ASSERTION_REGISTRY:
        raise ValueError(f"unregistered assertion ID: {assertion_id}")
    predicate_evidence = {
        **dict(observation.evidence),
        "case_id": observation.case_id,
        "observed_disposition": observation.observed_disposition,
        "fixture_parameters_sha256": sha256_bytes(canonical_json_bytes(fixture_parameters)),
    }
    if sha256_bytes(canonical_json_bytes(dict(observation.evidence))) != observation.evidence_sha256:
        raise ValueError("observation evidence hash mismatch")
    central_result = ASSERTION_REGISTRY[assertion_id](
        predicate_evidence, fixture_parameters
    )
    semantic_match = (
        observation.case_id == row["case_id"]
        and observation.phase == row["gate"]
        and observation.observed_disposition
        == EXPECTED_DISPOSITIONS[row["expected_disposition"]]
        and central_result
    )
    payload = {
        "case_id": observation.case_id,
        "phase": observation.phase,
        "expected_disposition": row["expected_disposition"],
        "observed_disposition": observation.observed_disposition,
        "assertion_id": assertion_id,
        "expected_assertion": row["expected_assertion"],
        "central_predicate_result": central_result,
        "evidence": predicate_evidence,
    }
    evidence_hash = sha256_bytes(canonical_json_bytes(predicate_evidence))
    return CaseResult(
        observation.case_id,
        observation.phase,
        "PASS" if semantic_match else "FAIL",
        row["expected_disposition"],
        observation.observed_disposition,
        assertion_id,
        central_result,
        sha256_bytes(row["expected_assertion"].encode("utf-8")),
        predicate_evidence,
        evidence_hash,
    )


def _observation(
    case_id: str,
    disposition: str,
    contract_facts: Mapping[str, bool],
    evidence: Mapping[str, Any],
) -> CaseObservation:
    canonical_evidence = {
        "contract_facts": dict(contract_facts),
        **dict(evidence),
    }
    return CaseObservation(
        case_id,
        CASE_TO_PHASE[case_id],
        disposition,
        canonical_evidence,
        sha256_bytes(canonical_json_bytes(canonical_evidence)),
    )


def _run_http_case(root: Path, case_id: str, catalog: dict[str, Any]) -> CaseObservation:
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
            variants = {}
            for name in (
                "body_shorter_than_declared",
                "body_longer_than_declared",
            ):
                result = fetch_identity_once(
                    root,
                    f"http://127.0.0.1:{port}{target}?variant={name}",
                    timeout_seconds=2.0,
                )
                variants[name] = result
            passed = all(
                result.disposition == "PENDING"
                and result.failure == "CONTENT_LENGTH_MISMATCH"
                and result.declared_content_length != result.observed_entity_length
                for result in variants.values()
            )
            return _observation(
                case_id,
                "PENDING",
                {
                    "both_variants_pending": all(
                        item.disposition == "PENDING" for item in variants.values()
                    ),
                    "both_failures_are_length_mismatch": all(
                        item.failure == "CONTENT_LENGTH_MISMATCH"
                        for item in variants.values()
                    ),
                    "both_lengths_differ": all(
                        item.declared_content_length != item.observed_entity_length
                        for item in variants.values()
                    ),
                },
                {
                    name: {
                        "declared": result.declared_content_length,
                        "observed": result.observed_entity_length,
                        "failure": result.failure,
                    }
                    for name, result in variants.items()
                },
            )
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
        checks = {
            "HTTP-01": first.entity_bytes == b"identity",
            "HTTP-02": first.disposition == "ACCEPT",
            "HTTP-03": first.disposition == "ACCEPT",
            "HTTP-04": first.disposition == "PENDING",
            "HTTP-05": first.disposition == "PENDING",
            "HTTP-06": first.disposition == "PENDING"
            and first.entity_sha256
            == sha256_bytes(base64.b64decode(catalog["shared_payloads"]["gzip_base64"])),
            "HTTP-07": first.entity_bytes == b"chunk-one|chunk-two",
            "HTTP-08": len(first.redirect_chain) == 2 and first.status == 200,
            "HTTP-09": int(headers["content-length"]) == first.observed_entity_length,
            "HTTP-11": headers.get("etag") == '"p0-synthetic-etag"'
            and headers.get("last-modified") == "Thu, 01 Jan 1970 00:00:00 GMT",
            "HTTP-12": second is not None
            and second.entity_bytes != b"COOKIE_RETURNED_UNEXPECTEDLY",
            "HTTP-13": second is not None and first.entity_sha256 != second.entity_sha256,
            "HTTP-14": bool(state.requests)
            and all(item["peer"] == "127.0.0.1" for item in state.requests),
        }
        return _observation(
            case_id,
            first.disposition,
            {"case_specific_observed_fact": bool(checks[case_id])},
            {
                "request_count": len(state.requests),
                "entity_sha256": first.entity_sha256,
                "failure": first.failure,
            },
        )
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2.0)


def _path_snapshot(path: Path) -> Mapping[str, Any]:
    if not path.exists():
        return {"exists": False}
    info = os.lstat(path)
    if not stat.S_ISREG(info.st_mode):
        return {
            "exists": True,
            "regular": False,
            "inode": info.st_ino,
            "mode": stat.S_IMODE(info.st_mode),
        }
    payload = path.read_bytes()
    return {
        "exists": True,
        "regular": True,
        "inode": info.st_ino,
        "mode": stat.S_IMODE(info.st_mode),
        "size": len(payload),
        "raw_sha256": sha256_bytes(payload),
    }


def _directory_inventory(directory: Path) -> tuple[tuple[str, Mapping[str, Any]], ...]:
    if not directory.exists():
        return ()
    return tuple(
        (path.name, _path_snapshot(path))
        for path in sorted(directory.iterdir(), key=lambda item: item.name)
    )


def _run_transient_case(
    root: Path,
    case_id: str,
    catalog: dict[str, Any],
) -> CaseObservation:
    case = catalog["cases"][case_id]
    server, state = build_server(root, "127.0.0.1", 0, catalog)
    server.server_bind()
    server.server_activate()
    thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
    thread.start()
    publication_dir = root / "transient-publication" / case_id
    before_inventory = _directory_inventory(publication_dir)
    try:
        port = int(server.server_address[1])
        representation = fetch_identity_once(
            root,
            f"http://127.0.0.1:{port}{case['path']}",
            timeout_seconds=2.0,
        )
        payload = representation.entity_bytes
        capacity = len(payload) + int(case.get("capacity_delta", 64))
        if case_id == "TRANSIENT-03":
            capacity = max(1, len(payload) - 1)
        try:
            with LockedTransientBuffer(
                root,
                capacity=capacity,
                inject_mlock_failure=bool(case.get("inject_mlock_failure", False)),
            ) as buffer:
                buffer.write_once(payload)
                identity = buffer.preflight_metadata()
                if case_id == "TRANSIENT-04":
                    denied = False
                    try:
                        buffer.read_preflight_field(str(case["attempt_field"]))
                    except SyntheticBoundaryError:
                        denied = True
                    audits = buffer.audit_records()
                    passed = (
                        denied
                        and len(audits) == 1
                        and audits[0].decision == "DENY"
                        and not audits[0].claim_text_returned
                    )
                    return _observation(
                        case_id,
                        "REJECT",
                        {
                            "field_access_denied": denied,
                            "single_audit_record": len(audits) == 1,
                            "audit_decision_deny": bool(audits)
                            and audits[0].decision == "DENY",
                            "claim_text_not_returned": bool(audits)
                            and not audits[0].claim_text_returned,
                        },
                        {
                            "audit_sha256": audits[0].audit_sha256 if audits else None,
                            "request_count": len(state.requests),
                        },
                    )
                if case.get("rights_gate") == "BLOCK":
                    blocked = False
                    try:
                        buffer.approved_view(rights_gate_passed=False)
                    except SyntheticBoundaryError:
                        blocked = True
                    after = _directory_inventory(publication_dir)
                    passed = (
                        blocked
                        and before_inventory == after == ()
                        and len(state.requests) == 1
                    )
                    return _observation(
                        case_id,
                        "ACCEPT",
                        {
                            "rights_gate_blocked": blocked,
                            "before_inventory_empty": before_inventory == (),
                            "after_inventory_unchanged": before_inventory == after,
                            "single_request": len(state.requests) == 1,
                        },
                        {
                            "rights_gate": "BLOCK",
                            "request_count": len(state.requests),
                            "before": before_inventory,
                            "after": after,
                        },
                    )
                approved = buffer.approved_view(rights_gate_passed=True)
                approved_bytes = bytes(approved)
                del approved
                equal = identity.entity_sha256 == sha256_bytes(approved_bytes)
                if case_id == "TRANSIENT-01":
                    writer_path = Path(__file__).with_name(
                        "macos_atomic_no_replace_writer.py"
                    )
                    record = publish_no_replace(
                        root,
                        relative_directory=f"transient-publication/{case_id}",
                        temp_name=".source.bin.tmp",
                        target_name="source.bin",
                        payload=approved_bytes,
                        expected_sha256=identity.entity_sha256,
                        expected_size=identity.entity_size,
                    )
                    passed = (
                        equal
                        and len(state.requests) == 1
                        and record.raw_sha256 == representation.entity_sha256
                        and record.post_write_verified
                    )
                    return _observation(
                        case_id,
                        "ACCEPT",
                        {
                            "buffer_hash_matches": equal,
                            "single_request": len(state.requests) == 1,
                            "published_hash_matches":
                                record.raw_sha256 == representation.entity_sha256,
                            "post_write_verified": record.post_write_verified,
                        },
                        {
                            "request_count": len(state.requests),
                            "writer_module_raw_sha256": sha256_bytes(writer_path.read_bytes()),
                            "writer_configuration_sha256": sha256_bytes(
                                canonical_json_bytes(
                                    {
                                        "primitive": "renameatx_np_RENAME_EXCL",
                                        "target": "source.bin",
                                    }
                                )
                            ),
                            "transient_buffer_raw_sha256": identity.entity_sha256,
                            "publication": asdict(record),
                            "P1_writer_call_implies_P2_PASS": False,
                        },
                    )
                passed = equal and len(state.requests) == 1
                return _observation(
                    case_id,
                    "ACCEPT",
                    {
                        "buffer_hash_matches": equal,
                        "single_request": len(state.requests) == 1,
                    },
                    {
                        "request_count": len(state.requests),
                        "entity_sha256": identity.entity_sha256,
                        "no_refetch": len(state.requests) == 1,
                    },
                )
        except (SyntheticBoundaryError, ValueError, OSError) as exc:
            expected_pending = case_id in {"TRANSIENT-03", "TRANSIENT-05"}
            return _observation(
                case_id,
                "PENDING",
                {
                    "case_is_expected_pending": expected_pending,
                    "persistence_inventory_unchanged":
                        _directory_inventory(publication_dir) == before_inventory,
                },
                {
                    "failure": type(exc).__name__,
                    "request_count": len(state.requests),
                    "persistence_inventory": _directory_inventory(publication_dir),
                },
            )
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2.0)


def _atomic_worker(
    root: Path,
    directory: str,
    payload: bytes,
    progress_write_fd: int,
    continue_read_fd: int,
) -> None:
    def progress(stage: str) -> None:
        os.write(progress_write_fd, (stage + "\n").encode("ascii"))
        if not os.read(continue_read_fd, 1):
            raise RuntimeError("parent control closed")

    publish_no_replace(
        root,
        relative_directory=directory,
        temp_name=".termination.tmp",
        target_name="source.bin",
        payload=payload,
        expected_sha256=sha256_bytes(payload),
        expected_size=len(payload),
        progress_hook=progress,
    )


def _run_atomic_termination_case(
    root: Path,
    case_id: str,
    payload: bytes,
) -> CaseObservation:
    records: list[Mapping[str, Any]] = []
    for boundary_index, kill_stage in enumerate(PROGRESS_STAGES):
        run_root = root / "atomic" / case_id / f"boundary-{boundary_index:02d}"
        run_root.mkdir(mode=0o700, parents=True, exist_ok=False)
        (run_root / ".p0_synthetic_root").write_bytes(SENTINEL_BYTES)
        progress_read, progress_write = os.pipe()
        continue_read, continue_write = os.pipe()
        child = os.fork()
        if child == 0:
            try:
                os.close(progress_read)
                os.close(continue_write)
                _atomic_worker(
                    run_root,
                    "publication",
                    payload,
                    progress_write,
                    continue_read,
                )
            finally:
                os._exit(0)
        os.close(progress_write)
        os.close(continue_read)
        observed_stages: list[str] = []
        stream = os.fdopen(progress_read, "rb", buffering=0)
        while True:
            line = stream.readline()
            if not line:
                break
            stage = line.decode("ascii", "strict").strip()
            observed_stages.append(stage)
            if stage == kill_stage:
                os.kill(child, signal.SIGKILL)
                break
            os.write(continue_write, b"1")
        os.close(continue_write)
        os.waitpid(child, 0)
        directory = run_root / "publication"
        temp = directory / ".termination.tmp"
        target = directory / "source.bin"
        record = {
            "kill_stage": kill_stage,
            "observed_stages": observed_stages,
            "temp": _path_snapshot(temp),
            "target": _path_snapshot(target),
        }
        if temp.exists() and not target.exists():
            os.unlink(temp)
            record["recovery"] = "UNCOMMITTED_TEMP_REMOVED"
        else:
            record["recovery"] = "PUBLISHED_TARGET_RETAINED_OR_ABSENT"
        record["post_recovery_temp"] = _path_snapshot(temp)
        record["post_recovery_target"] = _path_snapshot(target)
        records.append(record)
    passed = (
        len(records) == len(PROGRESS_STAGES)
        and all(record["kill_stage"] in record["observed_stages"] for record in records)
        and all(not record["post_recovery_temp"]["exists"] for record in records)
        and all(
            not record["post_recovery_target"]["exists"]
            or record["post_recovery_target"].get("raw_sha256") == sha256_bytes(payload)
            for record in records
        )
    )
    return _observation(
        case_id,
        "ACCEPT",
        {
            "all_boundaries_observed": len(records) == len(PROGRESS_STAGES),
            "kill_stage_seen": all(
                record["kill_stage"] in record["observed_stages"] for record in records
            ),
            "no_temp_after_recovery": all(
                not record["post_recovery_temp"]["exists"] for record in records
            ),
            "retained_targets_byte_exact": all(
                not record["post_recovery_target"]["exists"]
                or record["post_recovery_target"].get("raw_sha256")
                == sha256_bytes(payload)
                for record in records
            ),
        },
        {
            "boundary_count": len(records),
            "records_sha256": sha256_bytes(canonical_json_bytes(records)),
            "records": records,
        },
    )


def _run_atomic_case(root: Path, case_id: str, catalog: dict[str, Any]) -> CaseObservation:
    case = catalog["cases"][case_id]
    payload = case.get("payload_utf8", "publisher A").encode("utf-8")
    directory = f"atomic/{case_id}"
    target_name = "source.bin"
    temp_name = f".{case_id}.tmp"
    target_path = root / directory / target_name
    temp_path = root / directory / temp_name
    if case_id == "ATOMIC-10":
        return _run_atomic_termination_case(root, case_id, payload)
    if case_id == "ATOMIC-03":
        payloads = [item.encode("utf-8") for item in case["payloads_utf8"]]
        outcomes: list[tuple[str, str]] = []
        lock = threading.Lock()

        def publish(index: int) -> None:
            item = payloads[index]
            try:
                record = publish_no_replace(
                    root,
                    relative_directory=directory,
                    temp_name=f".race-{index}.tmp",
                    target_name=target_name,
                    payload=item,
                    expected_sha256=sha256_bytes(item),
                    expected_size=len(item),
                )
                outcome = ("SUCCESS", record.raw_sha256)
            except AtomicPublicationError as exc:
                outcome = ("FAIL", exc.stage)
            with lock:
                outcomes.append(outcome)

        threads = [threading.Thread(target=publish, args=(index,)) for index in range(2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=5.0)
        successes = [value for status, value in outcomes if status == "SUCCESS"]
        snapshot = _path_snapshot(target_path)
        passed = (
            len(outcomes) == 2
            and len(successes) == 1
            and snapshot.get("raw_sha256") == successes[0]
        )
        return _observation(
            case_id,
            "ACCEPT",
            {
                "two_publishers_completed": len(outcomes) == 2,
                "exactly_one_success": len(successes) == 1,
                "target_matches_winner": bool(successes)
                and snapshot.get("raw_sha256") == successes[0],
            },
            {"outcomes": outcomes, "target": snapshot},
        )
    if case_id == "ATOMIC-08":
        outside = root.parent / f"{root.name}-outside-synthetic-probe"
        link = root / directory
        link.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        link.symlink_to(outside)
    if case_id == "ATOMIC-02":
        target_path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        fd = os.open(target_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 0o640)
        os.write(fd, b"pre-existing synthetic target")
        os.close(fd)
    before_target = _path_snapshot(target_path)
    before_temp = _path_snapshot(temp_path)
    fault_by_case = {
        "ATOMIC-04": "SHORT_WRITE",
        "ATOMIC-05": "FILE_FSYNC",
        "ATOMIC-06": "PUBLICATION",
        "ATOMIC-07": "DIRECTORY_FSYNC",
    }
    expected_stage = {
        "ATOMIC-02": "EXISTING_TARGET",
        "ATOMIC-04": "SHORT_WRITE",
        "ATOMIC-05": "FILE_FSYNC",
        "ATOMIC-06": "PUBLICATION",
        "ATOMIC-07": "DIRECTORY_FSYNC",
        "ATOMIC-08": "BOUNDARY",
        "ATOMIC-09": "POST_WRITE_MISMATCH",
    }
    expected_hash = sha256_bytes(payload)
    if case_id == "ATOMIC-09":
        expected_hash = "0" * 64
    try:
        record = publish_no_replace(
            root,
            relative_directory=directory,
            temp_name=temp_name,
            target_name=target_name,
            payload=payload,
            expected_sha256=expected_hash,
            expected_size=len(payload),
            operations=OperationAdapter(fault_by_case.get(case_id)),
        )
        passed = case_id == "ATOMIC-01"
        return _observation(
            case_id,
            "ACCEPT",
            {
                "normal_case": passed,
                "post_write_verified": record.post_write_verified,
            },
            {
                "publication": asdict(record),
                "writer_module_raw_sha256": sha256_bytes(
                    Path(__file__).with_name("macos_atomic_no_replace_writer.py").read_bytes()
                ),
            },
        )
    except (AtomicPublicationError, SyntheticBoundaryError, OSError, ValueError) as exc:
        if isinstance(exc, AtomicPublicationError):
            stage = exc.stage
        elif isinstance(exc, SyntheticBoundaryError):
            stage = "BOUNDARY"
        else:
            stage = type(exc).__name__
        after_target = _path_snapshot(target_path)
        after_temp = _path_snapshot(temp_path)
        exact_stage = stage == expected_stage.get(case_id)
        if case_id == "ATOMIC-02":
            postcondition = before_target == after_target and not after_temp["exists"]
        elif case_id in {"ATOMIC-04", "ATOMIC-05", "ATOMIC-06", "ATOMIC-08"}:
            postcondition = not after_target["exists"] and not after_temp["exists"]
        elif case_id in {"ATOMIC-07", "ATOMIC-09"}:
            postcondition = (
                after_target.get("raw_sha256") == sha256_bytes(payload)
                and not after_temp["exists"]
            )
        else:
            postcondition = False
        return _observation(
            case_id,
            "REJECT",
            {
                "failure_stage_exact": exact_stage,
                "postcondition_exact": postcondition,
            },
            {
                "expected_stage": expected_stage.get(case_id),
                "observed_stage": stage,
                "before_target": before_target,
                "before_temp": before_temp,
                "after_target": after_target,
                "after_temp": after_temp,
                "postcondition": postcondition,
                "writer_module_raw_sha256": sha256_bytes(
                    Path(__file__).with_name("macos_atomic_no_replace_writer.py").read_bytes()
                ),
            },
        )


def _run_lineage_or_coverage(
    root: Path,
    case_id: str,
    catalog: dict[str, Any],
) -> CaseObservation:
    case = catalog["cases"][case_id]
    if case_id.startswith("LINEAGE-"):
        derived = case["derived_text_utf8"].encode("utf-8")
        try:
            if case_id == "LINEAGE-03":
                segments = [tuple(item) for item in case["segments"]]
                submitted = b"".join(derived[start:end] for start, end in segments)
                bind_single_segment_excerpt(root, derived, segments, submitted)
            else:
                submitted = case.get(
                    "submitted_excerpt_utf8", case.get("expected_excerpt_utf8", "")
                ).encode("utf-8")
                bind_excerpt(
                    root,
                    derived,
                    int(case["start_byte"]),
                    int(case["end_byte"]),
                    submitted,
                )
            disposition = "ACCEPT"
            passed = case_id == "LINEAGE-01"
        except ValueError:
            disposition = "REJECT"
            passed = case_id in {"LINEAGE-02", "LINEAGE-03"}
        return _observation(
            case_id,
            disposition,
            {
                "validator_invoked": True,
                "disposition_matches_case_contract": passed,
            },
            {
                "derived_text_sha256": sha256_bytes(derived),
                "submitted_excerpt_sha256": sha256_bytes(submitted),
            },
        )
    result = validate_coverage(
        root,
        total_bytes=int(case["total_bytes"]),
        intervals=[tuple(item) for item in case["intervals"]],
        complete_read_assertion=bool(case["complete_read_assertion"]),
        navigation_terms=case.get("navigation_terms", ()),
    )
    expected = "ACCEPT" if case_id == "COVERAGE-01" else "PENDING"
    return _observation(
        case_id,
        result.disposition,
        {"coverage_disposition_matches": result.disposition == expected},
        {"coverage_manifest_sha256": result.coverage_manifest_sha256},
    )


def _run_extractor_case(
    root: Path,
    case_id: str,
    catalog: dict[str, Any],
    tool_lock: dict[str, Any],
) -> CaseObservation:
    case = catalog["cases"][case_id]
    if case_id.startswith("HTML-"):
        _, payload = fixture_bytes(catalog, case_id)
        result = extract_html(
            root,
            payload,
            http_charset=case.get("http_charset"),
            extractor_manifest=tool_lock["html_extractor_manifest"],
            expected_manifest_sha256=tool_lock["html_extractor_manifest_sha256"],
        )
        expected_bytes = case.get("expected_utf8", "").encode("utf-8")
        passed = (
            result.disposition == "PENDING"
            if case_id in {"HTML-02", "HTML-03", "HTML-06", "HTML-09"}
            else result.derived_bytes == expected_bytes
        )
    else:
        identity = materialize_case(root, catalog, case_id)
        result = extract_pdf(
            root,
            identity["path"],
            extractor_manifest=tool_lock["pdf_extractor_manifest"],
            expected_manifest_sha256=tool_lock["pdf_extractor_manifest_sha256"],
            expected_page_separator_count=int(case["expected_page_separator_count"]),
            timeout_seconds=float(tool_lock["extractor_timeout_seconds"]),
        )
        expected_disposition = "PENDING" if case_id in {"PDF-05", "PDF-06"} else "ACCEPT"
        passed = result.disposition == expected_disposition
    return _observation(
        case_id,
        result.disposition,
        {
            "extractor_disposition_or_bytes_match": passed,
            "manifest_identity_present": bool(result.extractor_manifest_sha256),
        },
        {
            "extractor_manifest_sha256": result.extractor_manifest_sha256,
            "invocation_count": result.invocation_count,
            "failure": result.failure,
            "derived_sha256": result.derived_sha256,
        },
    )


def _run_mutation_case(
    case_id: str,
    catalog: dict[str, Any],
    tool_lock: dict[str, Any],
) -> CaseObservation:
    case = catalog["cases"][case_id]
    manifest_key = "html_extractor_manifest" if case["manifest"] == "HTML" else "pdf_extractor_manifest"
    hash_key = f"{manifest_key}_sha256"
    observed = json.loads(json.dumps(tool_lock[manifest_key]))
    observed[case["field"]] = case["observed"]
    invocation_count = 0
    rejected = False
    try:
        if case["manifest"] == "HTML":
            verify_html_manifest(observed, tool_lock[hash_key])
        else:
            verify_pdf_manifest(observed, tool_lock[hash_key])
    except SyntheticBoundaryError:
        rejected = True
    return _observation(
        case_id,
        "REJECT",
        {
            "manifest_mutation_rejected": rejected,
            "zero_tool_invocations": invocation_count == 0,
        },
        {
            "mutated_field": case["field"],
            "invocation_count": invocation_count,
            "rejected_before_invocation": rejected,
        },
    )


def _pipe_bytes(payload: bytes) -> int:
    read_fd, write_fd = os.pipe()
    os.write(write_fd, payload)
    os.close(write_fd)
    return read_fd


def _run_repeat_case(
    root: Path,
    artifact_root: Path,
    case_id: str,
    catalog: dict[str, Any],
    tool_lock: dict[str, Any],
    authorization: DetachedAuthorizationCapability,
) -> CaseObservation:
    source_case = catalog["cases"][case_id]["source_case"]
    python_path = Path(tool_lock["python_path"]).resolve(strict=True)
    if sha256_bytes(python_path.read_bytes()) != tool_lock["python_binary_sha256"]:
        return _observation(
            case_id,
            "PENDING",
            {"python_identity_matches": False},
            {"failure": "PYTHON_IDENTITY_MISMATCH"},
        )
    worker = Path(__file__).with_name("repeat_extractor_worker.py").resolve(strict=True)
    outputs: list[bytes] = []
    for process_index in range(2):
        process_root = root / "repeat" / case_id / f"process-{process_index}"
        process_root.mkdir(mode=0o700, parents=True, exist_ok=False)
        (process_root / ".p0_synthetic_root").write_bytes(SENTINEL_BYTES)
        record_fd = _pipe_bytes(authorization.record_bytes)
        pin_fd = _pipe_bytes(authorization.pinned_record_raw_sha256.encode("ascii"))
        token_fd = _pipe_bytes(authorization.opaque_execution_token)
        try:
            completed = subprocess.run(
                [
                    str(python_path),
                    "-I",
                    str(worker),
                    "--artifact-root",
                    str(artifact_root),
                    "--synthetic-root",
                    str(process_root),
                    "--source-case",
                    source_case,
                    "--authorization-record-fd",
                    str(record_fd),
                    "--authorization-pin-fd",
                    str(pin_fd),
                    "--execution-token-fd",
                    str(token_fd),
                ],
                check=False,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=30.0,
                env={"LC_ALL": "C", "LANG": "C", "PATH": "/usr/bin:/bin"},
                cwd=str(worker.parent),
                pass_fds=(record_fd, pin_fd, token_fd),
            )
        finally:
            for fd in (record_fd, pin_fd, token_fd):
                os.close(fd)
        if completed.returncode != 0:
            return _observation(
                case_id,
                "PENDING",
                {"worker_completed_successfully": False},
                {"worker_returncode": completed.returncode},
            )
        outputs.append(completed.stdout)
    decoded = [json.loads(item.decode("utf-8")) for item in outputs]
    run_records = [run for process in decoded for run in process["runs"]]
    passed = (
        len(decoded) == 2
        and all(process["run_count"] == 2 for process in decoded)
        and len(run_records) == 4
        and len({canonical_json_bytes(item) for item in run_records}) == 1
    )
    return _observation(
        case_id,
        "ACCEPT" if passed else "PENDING",
        {
            "two_processes": len(decoded) == 2,
            "two_runs_per_process": all(
                process["run_count"] == 2 for process in decoded
            ),
            "four_total_runs": len(run_records) == 4,
            "all_run_records_identical":
                len({canonical_json_bytes(item) for item in run_records}) == 1,
        },
        {
            "process_count": len(decoded),
            "runs_per_process": [item["run_count"] for item in decoded],
            "combined_outputs_sha256": sha256_bytes(canonical_json_bytes(run_records)),
        },
    )


_RIGHTS_BLOCKED = {
    "C2A_CAND_0002",
    "C2A_CAND_0005",
    "C2A_CAND_0009",
    "C2A_CAND_0010",
}
_VERSION_SENSITIVE = {"C2A_CAND_0007"}


def _result_payload(results: tuple[CaseResult, ...]) -> list[Mapping[str, Any]]:
    return [asdict(result) for result in results]


def _not_run_result(
    row: Mapping[str, str],
    *,
    reason: str,
    stop_case_id: str | None,
) -> CaseResult:
    evidence = {
        "case_id": row["case_id"],
        "status": "NOT_RUN",
        "reason": reason,
        "upstream_stop_case_id": stop_case_id,
    }
    return CaseResult(
        row["case_id"],
        row["gate"],
        "NOT_RUN",
        row["expected_disposition"],
        "NOT_RUN",
        row["assertion_id"],
        None,
        sha256_bytes(row["expected_assertion"].encode("utf-8")),
        evidence,
        sha256_bytes(canonical_json_bytes(evidence)),
    )


def _phase_bundle_payload(
    *,
    phase: str,
    authorization_identity: str,
    authority_bundle_sha256: str,
    results: tuple[CaseResult, ...],
    attempted_case_count: int,
    stop_case_id: str | None,
    stop_reason: str | None,
    remaining_not_run_count: int,
    phase_result_set_sha256: str,
) -> Mapping[str, Any]:
    return {
        "schema_version": "C2B_P0_PHASE_RESULT_BUNDLE_v1",
        "phase": phase,
        "authorization_identity": authorization_identity,
        "authority_bundle_sha256": authority_bundle_sha256,
        "ordered_case_results": _result_payload(results),
        "attempted_case_count": attempted_case_count,
        "stop_case_id": stop_case_id,
        "stop_reason": stop_reason,
        "remaining_NOT_RUN_count": remaining_not_run_count,
        "phase_result_set_sha256": phase_result_set_sha256,
    }


def _build_phase_bundle(
    *,
    phase: str,
    authorization_identity: str,
    authority_bundle_sha256: str,
    results: tuple[CaseResult, ...],
    attempted_case_count: int,
    stop_case_id: str | None,
    stop_reason: str | None,
) -> PhaseResultBundle:
    result_hash = sha256_bytes(canonical_json_bytes(_result_payload(results)))
    remaining = sum(result.outcome == "NOT_RUN" for result in results)
    payload = _phase_bundle_payload(
        phase=phase,
        authorization_identity=authorization_identity,
        authority_bundle_sha256=authority_bundle_sha256,
        results=results,
        attempted_case_count=attempted_case_count,
        stop_case_id=stop_case_id,
        stop_reason=stop_reason,
        remaining_not_run_count=remaining,
        phase_result_set_sha256=result_hash,
    )
    return PhaseResultBundle(
        phase,
        authorization_identity,
        authority_bundle_sha256,
        results,
        attempted_case_count,
        stop_case_id,
        stop_reason,
        remaining,
        result_hash,
        sha256_bytes(canonical_json_bytes(payload)),
    )


def verify_phase_bundle(
    bundle: PhaseResultBundle,
    *,
    expected_phase: str,
    expected_authority_bundle_sha256: str,
) -> None:
    if bundle.phase != expected_phase:
        raise ValueError("phase bundle phase mismatch")
    expected_ids = phase_case_ids(expected_phase)
    results = bundle.ordered_case_results
    if tuple(result.case_id for result in results) != expected_ids:
        raise ValueError("phase bundle case order mismatch")
    if any(result.phase != expected_phase for result in results):
        raise ValueError("phase bundle result phase mismatch")
    if bundle.authority_bundle_sha256 != expected_authority_bundle_sha256:
        raise ValueError("phase bundle authority mismatch")
    if not bundle.authorization_identity or len(bundle.authorization_identity) != 64:
        raise ValueError("phase bundle authorization identity")
    for result in results:
        if sha256_bytes(canonical_json_bytes(dict(result.evidence))) != result.evidence_sha256:
            raise ValueError("phase result evidence hash mismatch")
    outcomes = tuple(result.outcome for result in results)
    attempted = tuple(item for item in outcomes if item != "NOT_RUN")
    if bundle.attempted_case_count != len(attempted):
        raise ValueError("phase attempted count mismatch")
    first_fail = next((index for index, value in enumerate(outcomes) if value == "FAIL"), None)
    if first_fail is None:
        if "NOT_RUN" in outcomes or bundle.stop_case_id is not None or bundle.stop_reason is not None:
            raise ValueError("phase stop chain mismatch")
    else:
        if (
            any(value != "PASS" for value in outcomes[:first_fail])
            or any(value != "NOT_RUN" for value in outcomes[first_fail + 1 :])
            or bundle.stop_case_id != results[first_fail].case_id
            or bundle.stop_reason != "FIRST_CENTRAL_ASSERTION_FAIL"
        ):
            raise ValueError("phase early-stop chain mismatch")
    if bundle.remaining_NOT_RUN_count != outcomes.count("NOT_RUN"):
        raise ValueError("phase NOT_RUN count mismatch")
    result_hash = sha256_bytes(canonical_json_bytes(_result_payload(results)))
    if bundle.phase_result_set_sha256 != result_hash:
        raise ValueError("phase result set hash mismatch")
    payload = _phase_bundle_payload(
        phase=bundle.phase,
        authorization_identity=bundle.authorization_identity,
        authority_bundle_sha256=bundle.authority_bundle_sha256,
        results=results,
        attempted_case_count=bundle.attempted_case_count,
        stop_case_id=bundle.stop_case_id,
        stop_reason=bundle.stop_reason,
        remaining_not_run_count=bundle.remaining_NOT_RUN_count,
        phase_result_set_sha256=bundle.phase_result_set_sha256,
    )
    if bundle.phase_bundle_sha256 != sha256_bytes(canonical_json_bytes(payload)):
        raise ValueError("phase bundle hash mismatch")


def _writer_identities(
    results: tuple[CaseResult, ...],
) -> tuple[Mapping[str, Any] | None, Mapping[str, Any] | None, bool]:
    p1 = next((result for result in results if result.case_id == "TRANSIENT-01"), None)
    p1_identity = None
    if p1 is not None and p1.outcome == "PASS":
        p1_identity = {
            "writer_module_raw_sha256": p1.evidence.get("writer_module_raw_sha256"),
            "writer_configuration_sha256": p1.evidence.get(
                "writer_configuration_sha256"
            ),
            "atomic_dependent_evidence_sha256": p1.evidence_sha256,
        }
    p2_results = tuple(result for result in results if result.phase == "P2")
    writer_hashes = {
        result.evidence.get("writer_module_raw_sha256")
        for result in p2_results
        if result.outcome == "PASS"
        and isinstance(result.evidence.get("writer_module_raw_sha256"), str)
    }
    p2_identity = None
    if p2_results:
        p2_identity = {
            "writer_module_raw_sha256":
                next(iter(writer_hashes)) if len(writer_hashes) == 1 else None,
            "atomic_case_result_set_sha256": sha256_bytes(
                canonical_json_bytes(_result_payload(p2_results))
            ),
            "all_atomic_cases_PASS": all(
                result.outcome == "PASS" for result in p2_results
            ),
        }
    consistent = bool(
        p1_identity
        and p2_identity
        and p1_identity["writer_module_raw_sha256"]
        == p2_identity["writer_module_raw_sha256"]
        and p2_identity["all_atomic_cases_PASS"]
    )
    return p1_identity, p2_identity, consistent


def _derive_candidate_ledger(
    *,
    technical_status: str,
) -> tuple[tuple[Mapping[str, Any], ...], tuple[str, ...], str]:
    rows: list[Mapping[str, Any]] = []
    aggregate: set[str] = set()
    for candidate_id in P4_CANDIDATE_IDS:
        blockers: set[str] = {"BLOCKED_EFFECTIVE_T07_COVERAGE"}
        if candidate_id in _RIGHTS_BLOCKED:
            blockers.add("BLOCKED_RIGHTS_MAPPING")
        if candidate_id in _VERSION_SENSITIVE:
            blockers.add("BLOCKED_VERSION_TRANSITION")
        if technical_status != "TECHNICALLY_READY":
            blockers.add("PENDING_PREFLIGHT_VALIDATION")
        ordered = tuple(item for item in BLOCKER_PRIORITY if item in blockers)
        aggregate.update(ordered)
        rows.append(
            {
                "candidate_id": candidate_id,
                "technical_capability_status": technical_status,
                "rights_mapping_status":
                    "BLOCKED" if candidate_id in _RIGHTS_BLOCKED else "NOT_BLOCKED_BY_FROZEN_FACT",
                "version_status":
                    "VERSION_SENSITIVE"
                    if candidate_id in _VERSION_SENSITIVE
                    else "NOT_VERSION_SENSITIVE_BY_FROZEN_FACT",
                "effective_T07_coverage": 0,
                "blocking_reason_set": list(ordered),
                "effective_readiness": ordered[0]
                if ordered
                else "READY_FOR_LATER_C2B_EXECUTION",
            }
        )
    aggregate_ordered = tuple(item for item in BLOCKER_PRIORITY if item in aggregate)
    effective = (
        aggregate_ordered[0]
        if aggregate_ordered
        else "READY_FOR_LATER_C2B_EXECUTION"
    )
    return tuple(rows), aggregate_ordered, effective


def close_capability(
    *,
    phase_bundles: tuple[PhaseResultBundle, ...],
    P4_authorization_identity: str,
    authority_bundle_sha256: str,
    matrix: Mapping[str, Mapping[str, str]],
) -> ClosureResult:
    if tuple(bundle.phase for bundle in phase_bundles) not in {
        (),
        ("P1",),
        ("P1", "P2"),
        ("P1", "P2", "P3"),
    }:
        raise ValueError("P4 accepts only an ordered prefix of trusted phase bundles")
    bundle_by_phase = {bundle.phase: bundle for bundle in phase_bundles}
    upstream_stop: str | None = None
    results: list[CaseResult] = []
    for phase in ("P1", "P2", "P3"):
        bundle = bundle_by_phase.get(phase)
        if bundle is not None:
            if upstream_stop is not None:
                raise ValueError("downstream phase bundle exists after upstream stop")
            verify_phase_bundle(
                bundle,
                expected_phase=phase,
                expected_authority_bundle_sha256=authority_bundle_sha256,
            )
            results.extend(bundle.ordered_case_results)
            if bundle.stop_case_id is not None:
                upstream_stop = bundle.stop_case_id
        else:
            reason = (
                "UPSTREAM_PHASE_FAILED"
                if upstream_stop is not None
                else "PHASE_NOT_EXECUTED"
            )
            results.extend(
                _not_run_result(
                    matrix[case_id],
                    reason=reason,
                    stop_case_id=upstream_stop,
                )
                for case_id in phase_case_ids(phase)
            )
            upstream_stop = upstream_stop or f"{phase}_NOT_EXECUTED"
    ordered_results = tuple(results)
    if len(ordered_results) != 57 or tuple(
        result.case_id for result in ordered_results
    ) != EXPECTED_CASE_IDS:
        raise ValueError("P4 closure must contain exactly ordered 57 results")
    p1_writer, p2_writer, writer_consistent = _writer_identities(ordered_results)
    p2_pass = all(
        result.outcome == "PASS"
        for result in ordered_results
        if result.phase == "P2"
    )
    all_cases_pass = all(result.outcome == "PASS" for result in ordered_results)
    if all_cases_pass and p2_pass and writer_consistent:
        technical = "TECHNICALLY_READY"
    elif any(result.outcome == "FAIL" for result in ordered_results):
        technical = "TECHNICAL_FAIL"
    else:
        technical = "PENDING_PREFLIGHT_VALIDATION"
    candidate_rows, aggregate_blockers, effective = _derive_candidate_ledger(
        technical_status=technical
    )
    result_hash = sha256_bytes(canonical_json_bytes(_result_payload(ordered_results)))
    closure = {
        "schema_version": "C2B_P0_CAPABILITY_CLOSURE_v2",
        "P4_authorization_identity": P4_authorization_identity,
        "authority_bundle_sha256": authority_bundle_sha256,
        "result_count": 57,
        "result_set_sha256": result_hash,
        "all_cases_pass": all_cases_pass,
        "P2_pass": p2_pass,
        "P1_writer_identity": p1_writer,
        "P2_writer_identity": p2_writer,
        "writer_identity_consistent": writer_consistent,
        "candidate_ledger": candidate_rows,
        "blocking_reason_set": list(aggregate_blockers),
        "effective_readiness": effective,
        "real_C2B_execution_authorized": False,
    }
    closure_hash = sha256_bytes(canonical_json_bytes(closure))
    return ClosureResult(
        "PASS_TECHNICAL_GOVERNANCE_BLOCKED"
        if all_cases_pass and p2_pass and writer_consistent
        else "FAILED_CLOSED",
        57,
        result_hash,
        candidate_rows,
        aggregate_blockers,
        effective,
        p1_writer,
        p2_writer,
        writer_consistent,
        False,
        closure_hash,
    )


def execute_phase(
    *,
    phase: str,
    artifact_root: str | Path,
    synthetic_root: str | Path,
    authorization: DetachedAuthorizationCapability,
    prior_phase_bundles: tuple[PhaseResultBundle, ...] = (),
) -> PhaseResultBundle | ClosureResult:
    if phase not in {"P1", "P2", "P3", "P4"}:
        raise ValueError("phase must be P1, P2, P3, or P4")
    verified = verify_detached_authorization(
        authorization,
        artifact_root=artifact_root,
        expected_phase=phase,
        expected_command=f"{phase}_EXECUTE",
    )
    artifact = Path(artifact_root).resolve(strict=True)
    matrix = load_expected_matrix(artifact / "expected_results.tsv")
    catalog = load_catalog(artifact / "fixtures/synthetic_fixture_catalog.json")
    for prior in prior_phase_bundles:
        verify_phase_bundle(
            prior,
            expected_phase=prior.phase,
            expected_authority_bundle_sha256=verified.authority_bundle_sha256,
        )
    if phase == "P4":
        return close_capability(
            phase_bundles=prior_phase_bundles,
            P4_authorization_identity=verified.authorization_identity,
            authority_bundle_sha256=verified.authority_bundle_sha256,
            matrix=matrix,
        )
    required_prefix = {
        "P1": (),
        "P2": ("P1",),
        "P3": ("P1", "P2"),
    }[phase]
    if tuple(bundle.phase for bundle in prior_phase_bundles) != required_prefix:
        raise ValueError("phase predecessor bundle sequence mismatch")
    if any(
        any(result.outcome != "PASS" for result in bundle.ordered_case_results)
        for bundle in prior_phase_bundles
    ):
        raise ValueError("downstream phase prohibited after predecessor non-PASS")
    root = validate_synthetic_root(synthetic_root)
    tool_lock = json.loads((artifact / "tool_lock.json").read_text(encoding="utf-8"))
    results: list[CaseResult] = []
    stop_case_id: str | None = None
    stop_reason: str | None = None
    phase_ids = phase_case_ids(phase)
    for index, case_id in enumerate(phase_ids):
        if case_id.startswith("HTTP-"):
            observation = _run_http_case(root, case_id, catalog)
        elif case_id.startswith("TRANSIENT-"):
            observation = _run_transient_case(root, case_id, catalog)
        elif case_id.startswith("ATOMIC-"):
            observation = _run_atomic_case(root, case_id, catalog)
        elif case_id.startswith(("HTML-", "PDF-")):
            observation = _run_extractor_case(root, case_id, catalog, tool_lock)
        elif case_id.startswith(("LINEAGE-", "COVERAGE-")):
            observation = _run_lineage_or_coverage(root, case_id, catalog)
        elif case_id.startswith("MUTATION-"):
            observation = _run_mutation_case(case_id, catalog, tool_lock)
        elif case_id.startswith("REPEAT-"):
            observation = _run_repeat_case(
                root,
                artifact,
                case_id,
                catalog,
                tool_lock,
                authorization,
            )
        else:
            raise ValueError(f"unknown case {case_id}")
        result = evaluate_observation(
            matrix[case_id], observation, catalog["cases"][case_id]
        )
        results.append(result)
        if result.outcome != "PASS":
            stop_case_id = case_id
            stop_reason = "FIRST_CENTRAL_ASSERTION_FAIL"
            results.extend(
                _not_run_result(
                    matrix[remaining_case_id],
                    reason="EARLY_STOP_AFTER_FIRST_FAIL",
                    stop_case_id=case_id,
                )
                for remaining_case_id in phase_ids[index + 1 :]
            )
            break
    return _build_phase_bundle(
        phase=phase,
        authorization_identity=verified.authorization_identity,
        authority_bundle_sha256=verified.authority_bundle_sha256,
        results=tuple(results),
        attempted_case_count=sum(result.outcome != "NOT_RUN" for result in results),
        stop_case_id=stop_case_id,
        stop_reason=stop_reason,
    )


def describe() -> bytes:
    return canonical_json_bytes(
        {
            "module_id": MODULE_ID,
            "schema_version": SCHEMA_VERSION,
            "default_action": "DESCRIBE_ONLY",
            "authority_root": "DETACHED_INDEPENDENTLY_REVIEWED_RECORD",
            "case_count": 57,
            "P1": "NOT_RUN",
            "P2": "NOT_RUN",
            "P3": "NOT_RUN",
            "P4": "NOT_RUN",
            "real_C2B_execution_authorized": False,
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
