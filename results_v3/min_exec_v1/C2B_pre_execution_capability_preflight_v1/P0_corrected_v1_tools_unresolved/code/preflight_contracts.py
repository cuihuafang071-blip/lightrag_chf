"""Closed contracts for the corrected pure-local P0 capability artifacts.

This module defines schemas and verification algorithms only.  It performs no
filesystem mutation, network access, fixture execution, or authorization at
import time.
"""

from __future__ import annotations

import hashlib
import ipaddress
import json
import os
import re
import stat
import unicodedata
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Mapping
from urllib.parse import urlsplit

MODULE_ID = "DMSV_C2B_P0_PREFLIGHT_CONTRACTS@v2"
SCHEMA_VERSION = "C2B_P0_CONTRACTS_v2"

HISTORICAL_P0_MANIFEST_RAW_SHA256 = (
    "c3d2b1748dd8b0e41851e465446e4db8f39a700b4cc993ee099b4a090d2875b5"
)
HISTORICAL_P0_REPORT_RAW_SHA256 = (
    "02c67e7defdfdd027a54c8dcc7f7aa4d0016096e3ca756e17e3b8c46065a1ef3"
)
STATIC_ISSUE_PLAN_RAW_SHA256 = (
    "518ad1bd38d70218f00f04eee96285ec00234a11cb30b2366a858ad34873ad15"
)
AUTHORITY_CORRECTION_RAW_SHA256 = (
    "6024028261f27b8456e5a4566da8956725059caf3ea27796368f90a82f3f7a38"
)

EXACT_DIRECTORY_SET = (".", "code", "fixtures")
EXACT_FILE_SET = (
    "README.md",
    "code/excerpt_lineage_read_coverage.py",
    "code/html_extractor_wrapper.py",
    "code/identity_representation_client.py",
    "code/loopback_http_fixture_server.py",
    "code/macos_atomic_no_replace_writer.py",
    "code/pdf_extractor_wrapper.py",
    "code/preflight_contracts.py",
    "code/preflight_harness.py",
    "code/repeat_extractor_worker.py",
    "code/synthetic_fixture_materializer.py",
    "code/transient_buffer_boundary.py",
    "code_tool_inventory.tsv",
    "expected_results.tsv",
    "file_inventory.tsv",
    "fixture_inventory.tsv",
    "fixtures/synthetic_fixture_catalog.json",
    "p0_freeze_manifest.md",
    "tool_inventory.md",
    "tool_lock.json",
)
EXECUTABLE_MODULE_SET = tuple(path for path in EXACT_FILE_SET if path.startswith("code/"))
P4_CANDIDATE_IDS = (
    "C2A_CAND_0001",
    "C2A_CAND_0002",
    "C2A_CAND_0004",
    "C2A_CAND_0005",
    "C2A_CAND_0007",
    "C2A_CAND_0008",
    "C2A_CAND_0009",
    "C2A_CAND_0010",
)

_CASE_COUNTS = {
    "HTTP": 14,
    "TRANSIENT": 6,
    "ATOMIC": 10,
    "HTML": 10,
    "PDF": 7,
    "LINEAGE": 3,
    "COVERAGE": 3,
    "MUTATION": 2,
    "REPEAT": 2,
}
EXPECTED_CASE_IDS = tuple(
    f"{prefix}-{index:02d}"
    for prefix, count in _CASE_COUNTS.items()
    for index in range(1, count + 1)
)
CASE_TO_PHASE = {
    case_id: (
        "P1"
        if case_id.startswith(("HTTP-", "TRANSIENT-"))
        else "P2"
        if case_id.startswith("ATOMIC-")
        else "P3"
    )
    for case_id in EXPECTED_CASE_IDS
}

_CANDIDATE_RE = re.compile(r"\bC2A_CAND_\d{4}\b", re.IGNORECASE)
_DOI_RE = re.compile(r"\b10\.\d{4,9}/\S+", re.IGNORECASE)
_URL_RE = re.compile(r"(?:https?|ftp)://[^\s\"'<>]+", re.IGNORECASE)
_SYNTHETIC_SENTINEL = ".p0_synthetic_root"
_SENTINEL_BYTES = b"DMSV_C2B_P0_SYNTHETIC_ROOT_v2\n"
_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


class BoundaryFailure(str, Enum):
    ROOT_NOT_EXPLICIT = "ROOT_NOT_EXPLICIT"
    ROOT_NOT_SYNTHETIC = "ROOT_NOT_SYNTHETIC"
    REAL_CANDIDATE_TOKEN = "REAL_CANDIDATE_TOKEN"
    DOI_LIKE_TOKEN = "DOI_LIKE_TOKEN"
    EXTERNAL_URL = "EXTERNAL_URL"
    NON_LOOPBACK = "NON_LOOPBACK"
    UNKNOWN_FIELD = "UNKNOWN_FIELD"
    HASH_MISMATCH = "HASH_MISMATCH"
    TOOL_UNAVAILABLE = "TOOL_UNAVAILABLE"
    NOT_AUTHORIZED = "NOT_AUTHORIZED"
    CLOSED_WORLD_MISMATCH = "CLOSED_WORLD_MISMATCH"
    SYMLINK_OR_SPECIAL = "SYMLINK_OR_SPECIAL"
    PATH_COLLISION = "PATH_COLLISION"


class SyntheticBoundaryError(RuntimeError):
    def __init__(self, failure: BoundaryFailure, detail: str) -> None:
        super().__init__(f"{failure.value}: {detail}")
        self.failure = failure
        self.detail = detail


@dataclass(frozen=True)
class FrozenFileIdentity:
    path: str
    size: int
    raw_sha256: str


@dataclass(frozen=True)
class DetachedAuthorizationCapability:
    """Supervisor-originated capability; never construct from CLI hash strings."""

    record_bytes: bytes
    pinned_record_raw_sha256: str
    opaque_execution_token: bytes
    supervisor_verified: bool


@dataclass(frozen=True)
class VerifiedAuthorization:
    record_raw_sha256: str
    allowed_phase: str
    allowed_command: str
    authority_bundle_sha256: str
    execution_token_id: str


def sha256_bytes(payload: bytes | bytearray | memoryview) -> str:
    return hashlib.sha256(payload).hexdigest()


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(
            value,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        + b"\n"
    )


def _closed_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for key, value in pairs:
        if key in output:
            raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, f"duplicate key {key}")
        if unicodedata.normalize("NFC", key) != key:
            raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "non-NFC JSON key")
        output[key] = value
    return output


def strict_json_object(raw: bytes) -> dict[str, Any]:
    text = raw.decode("utf-8", "strict")
    if unicodedata.normalize("NFC", text) != text:
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "non-NFC JSON")
    value = json.loads(
        text,
        object_pairs_hook=_closed_object,
        parse_constant=lambda token: (_ for _ in ()).throw(
            SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, token)
        ),
    )
    if not isinstance(value, dict):
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "object required")
    return value


def expected_assertion_id(case_id: str) -> str:
    if case_id not in CASE_TO_PHASE:
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, case_id)
    return f"{case_id.lower().replace('-', '_')}_contract"


def reject_real_world_tokens(value: str | bytes) -> None:
    text = value.decode("utf-8", "strict") if isinstance(value, bytes) else value
    if _CANDIDATE_RE.search(text):
        raise SyntheticBoundaryError(
            BoundaryFailure.REAL_CANDIDATE_TOKEN, "candidate identifier rejected"
        )
    if _DOI_RE.search(text):
        raise SyntheticBoundaryError(BoundaryFailure.DOI_LIKE_TOKEN, "DOI-like token rejected")
    for token in _URL_RE.findall(text):
        parsed = urlsplit(token)
        if not parsed.hostname:
            raise SyntheticBoundaryError(BoundaryFailure.EXTERNAL_URL, "URL token rejected")
        assert_loopback_host(parsed.hostname)


def assert_loopback_host(host: str) -> None:
    normalized = host.strip("[]").lower()
    if normalized == "localhost":
        return
    try:
        address = ipaddress.ip_address(normalized)
    except ValueError as exc:
        raise SyntheticBoundaryError(BoundaryFailure.NON_LOOPBACK, host) from exc
    if not address.is_loopback:
        raise SyntheticBoundaryError(BoundaryFailure.NON_LOOPBACK, host)


def validate_loopback_url(url: str) -> tuple[str, int, str]:
    reject_real_world_tokens(url)
    parsed = urlsplit(url)
    if parsed.scheme != "http" or not parsed.hostname:
        raise SyntheticBoundaryError(BoundaryFailure.EXTERNAL_URL, "only loopback HTTP is allowed")
    assert_loopback_host(parsed.hostname)
    if parsed.username or parsed.password or parsed.fragment:
        raise SyntheticBoundaryError(BoundaryFailure.EXTERNAL_URL, "userinfo/fragment rejected")
    if parsed.port is None:
        raise SyntheticBoundaryError(BoundaryFailure.EXTERNAL_URL, "explicit port required")
    target = parsed.path or "/"
    if parsed.query:
        target = f"{target}?{parsed.query}"
    return parsed.hostname, parsed.port, target


def validate_synthetic_root(root: str | Path) -> Path:
    if root is None or not str(root).strip():
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_EXPLICIT, "root required")
    source = Path(root).expanduser()
    if stat.S_ISLNK(os.lstat(source).st_mode):
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_SYNTHETIC, "root symlink")
    resolved = source.resolve(strict=True)
    if not resolved.is_dir():
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_SYNTHETIC, "root is not a directory")
    sentinel = resolved / _SYNTHETIC_SENTINEL
    info = os.lstat(sentinel)
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_SYNTHETIC, "sentinel type")
    if sentinel.read_bytes() != _SENTINEL_BYTES:
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_SYNTHETIC, "sentinel mismatch")
    reject_real_world_tokens(str(resolved))
    return resolved


def require_descendant(root: Path, path: str | Path) -> Path:
    resolved = Path(path).expanduser().resolve(strict=False)
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise SyntheticBoundaryError(
            BoundaryFailure.ROOT_NOT_SYNTHETIC, "path escapes synthetic root"
        ) from exc
    return resolved


def _path_set_payload() -> list[dict[str, str]]:
    entries = [{"kind": "DIRECTORY", "relative_path": item} for item in EXACT_DIRECTORY_SET]
    entries.extend({"kind": "FILE", "relative_path": item} for item in EXACT_FILE_SET)
    return sorted(entries, key=lambda item: item["relative_path"].encode("utf-8"))


def exact_path_set_sha256() -> str:
    return sha256_bytes(canonical_json_bytes(_path_set_payload()))


def verify_closed_world_root(artifact_root: str | Path) -> Path:
    source = Path(artifact_root).expanduser()
    if stat.S_ISLNK(os.lstat(source).st_mode):
        raise SyntheticBoundaryError(BoundaryFailure.SYMLINK_OR_SPECIAL, "root symlink")
    root = source.resolve(strict=True)
    observed_dirs = {"."}
    observed_files: set[str] = set()
    normalized_seen: set[str] = set()
    casefold_seen: set[str] = set()
    inode_seen: set[tuple[int, int]] = set()
    for parent, directory_names, file_names in os.walk(root, topdown=True, followlinks=False):
        parent_path = Path(parent)
        for name in tuple(directory_names) + tuple(file_names):
            if unicodedata.normalize("NFC", name) != name:
                raise SyntheticBoundaryError(BoundaryFailure.PATH_COLLISION, name)
        for directory_name in directory_names:
            path = parent_path / directory_name
            info = os.lstat(path)
            if not stat.S_ISDIR(info.st_mode) or stat.S_ISLNK(info.st_mode):
                raise SyntheticBoundaryError(BoundaryFailure.SYMLINK_OR_SPECIAL, str(path))
            observed_dirs.add(path.relative_to(root).as_posix())
        for file_name in file_names:
            path = parent_path / file_name
            info = os.lstat(path)
            if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
                raise SyntheticBoundaryError(BoundaryFailure.SYMLINK_OR_SPECIAL, str(path))
            relative = path.relative_to(root).as_posix()
            nfc = unicodedata.normalize("NFC", relative)
            folded = nfc.casefold()
            if nfc in normalized_seen or folded in casefold_seen:
                raise SyntheticBoundaryError(BoundaryFailure.PATH_COLLISION, relative)
            normalized_seen.add(nfc)
            casefold_seen.add(folded)
            identity = (info.st_dev, info.st_ino)
            if identity in inode_seen:
                raise SyntheticBoundaryError(BoundaryFailure.SYMLINK_OR_SPECIAL, "hard link")
            inode_seen.add(identity)
            if path.resolve(strict=True).parent != (root / relative).parent.resolve(strict=True):
                raise SyntheticBoundaryError(BoundaryFailure.SYMLINK_OR_SPECIAL, relative)
            observed_files.add(relative)
    if observed_dirs != set(EXACT_DIRECTORY_SET) or observed_files != set(EXACT_FILE_SET):
        raise SyntheticBoundaryError(
            BoundaryFailure.CLOSED_WORLD_MISMATCH,
            f"directories={sorted(observed_dirs)} files={sorted(observed_files)}",
        )
    return root


_AUTHORIZATION_FIELDS = {
    "schema_version",
    "replacement_P0_manifest_raw_sha256",
    "exact_20_path_closed_world_set_sha256",
    "executable_module_inventory_sha256",
    "expected_matrix_raw_sha256",
    "fixture_catalog_raw_sha256",
    "tool_lock_raw_sha256",
    "authority_bundle_sha256",
    "historical_P0_manifest_raw_sha256",
    "historical_P0_report_raw_sha256",
    "static_issue_plan_raw_sha256",
    "authority_correction_raw_sha256",
    "allowed_phase",
    "allowed_command",
    "execution_token_id",
    "execution_token_commitment_sha256",
    "authorization_scope",
    "single_use_or_reuse_policy",
    "expiry",
    "independent_review_status",
}


def _require_hashes(record: Mapping[str, Any], names: tuple[str, ...]) -> None:
    for name in names:
        value = record.get(name)
        if not isinstance(value, str) or not _HEX64_RE.fullmatch(value):
            raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, name)


def verify_detached_authorization(
    capability: DetachedAuthorizationCapability,
    *,
    artifact_root: str | Path,
    expected_phase: str,
    expected_command: str,
) -> VerifiedAuthorization:
    if not capability.supervisor_verified:
        raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "supervisor trust absent")
    if not _HEX64_RE.fullmatch(capability.pinned_record_raw_sha256):
        raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "pinned raw identity")
    record_hash = sha256_bytes(capability.record_bytes)
    if record_hash != capability.pinned_record_raw_sha256:
        raise SyntheticBoundaryError(BoundaryFailure.HASH_MISMATCH, "authorization record")
    record = strict_json_object(capability.record_bytes)
    if set(record) != _AUTHORIZATION_FIELDS:
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "authorization schema")
    if record["schema_version"] != "C2B_P0_DETACHED_EXECUTION_AUTHORIZATION_v1":
        raise SyntheticBoundaryError(BoundaryFailure.UNKNOWN_FIELD, "authorization version")
    _require_hashes(
        record,
        (
            "replacement_P0_manifest_raw_sha256",
            "exact_20_path_closed_world_set_sha256",
            "executable_module_inventory_sha256",
            "expected_matrix_raw_sha256",
            "fixture_catalog_raw_sha256",
            "tool_lock_raw_sha256",
            "authority_bundle_sha256",
            "historical_P0_manifest_raw_sha256",
            "historical_P0_report_raw_sha256",
            "static_issue_plan_raw_sha256",
            "authority_correction_raw_sha256",
            "execution_token_commitment_sha256",
        ),
    )
    if record["independent_review_status"] != "PASS":
        raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "review status")
    if record["allowed_phase"] != expected_phase or record["allowed_command"] != expected_command:
        raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "phase or command")
    if record["single_use_or_reuse_policy"] != "SINGLE_USE":
        raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "single-use required")
    if sha256_bytes(capability.opaque_execution_token) != record["execution_token_commitment_sha256"]:
        raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "token commitment")
    expected_parents = {
        "historical_P0_manifest_raw_sha256": HISTORICAL_P0_MANIFEST_RAW_SHA256,
        "historical_P0_report_raw_sha256": HISTORICAL_P0_REPORT_RAW_SHA256,
        "static_issue_plan_raw_sha256": STATIC_ISSUE_PLAN_RAW_SHA256,
        "authority_correction_raw_sha256": AUTHORITY_CORRECTION_RAW_SHA256,
    }
    if any(record[name] != value for name, value in expected_parents.items()):
        raise SyntheticBoundaryError(BoundaryFailure.HASH_MISMATCH, "parent authority")
    root = verify_closed_world_root(artifact_root)
    actual = {
        "replacement_P0_manifest_raw_sha256": sha256_bytes(
            (root / "p0_freeze_manifest.md").read_bytes()
        ),
        "exact_20_path_closed_world_set_sha256": exact_path_set_sha256(),
        "executable_module_inventory_sha256": sha256_bytes(
            (root / "code_tool_inventory.tsv").read_bytes()
        ),
        "expected_matrix_raw_sha256": sha256_bytes((root / "expected_results.tsv").read_bytes()),
        "fixture_catalog_raw_sha256": sha256_bytes(
            (root / "fixtures/synthetic_fixture_catalog.json").read_bytes()
        ),
        "tool_lock_raw_sha256": sha256_bytes((root / "tool_lock.json").read_bytes()),
    }
    for name, value in actual.items():
        if record[name] != value:
            raise SyntheticBoundaryError(BoundaryFailure.HASH_MISMATCH, name)
    bundle = {
        "schema_id": "C2B_P0_AUTHORITY_BUNDLE_v1",
        **actual,
    }
    bundle_hash = sha256_bytes(canonical_json_bytes(bundle))
    if record["authority_bundle_sha256"] != bundle_hash:
        raise SyntheticBoundaryError(BoundaryFailure.HASH_MISMATCH, "authority bundle")
    return VerifiedAuthorization(
        record_hash,
        expected_phase,
        expected_command,
        bundle_hash,
        str(record["execution_token_id"]),
    )
