"""Closed contracts for the pure-local P0 synthetic capability artifacts."""

from __future__ import annotations

import hashlib
import ipaddress
import json
import re
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

MODULE_ID = "DMSV_C2B_P0_PREFLIGHT_CONTRACTS@v1"
SCHEMA_VERSION = "C2B_P0_CONTRACTS_v1"

_CANDIDATE_RE = re.compile(r"\bC2A_CAND_\d{4}\b", re.IGNORECASE)
_DOI_RE = re.compile(r"\b10\.\d{4,9}/\S+", re.IGNORECASE)
_EXTERNAL_SCHEME_RE = re.compile(r"\b(?:https?|ftp)://", re.IGNORECASE)
_SYNTHETIC_SENTINEL = ".p0_synthetic_root"
_SENTINEL_BYTES = b"DMSV_C2B_P0_SYNTHETIC_ROOT_v1\n"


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


class CaseDisposition(str, Enum):
    EXPECT_ACCEPT = "EXPECT_ACCEPT"
    EXPECT_PENDING = "EXPECT_PENDING"
    EXPECT_REJECT = "EXPECT_REJECT"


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


def reject_real_world_tokens(value: str | bytes) -> None:
    text = value.decode("utf-8", "strict") if isinstance(value, bytes) else value
    if _CANDIDATE_RE.search(text):
        raise SyntheticBoundaryError(
            BoundaryFailure.REAL_CANDIDATE_TOKEN, "candidate identifier rejected"
        )
    if _DOI_RE.search(text):
        raise SyntheticBoundaryError(BoundaryFailure.DOI_LIKE_TOKEN, "DOI-like token rejected")
    if _EXTERNAL_SCHEME_RE.search(text):
        parsed = urlsplit(text.strip())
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
    port = parsed.port
    if port is None:
        raise SyntheticBoundaryError(BoundaryFailure.EXTERNAL_URL, "explicit port required")
    path = parsed.path or "/"
    if parsed.query:
        path = f"{path}?{parsed.query}"
    return parsed.hostname, port, path


def validate_synthetic_root(root: str | Path) -> Path:
    if root is None or not str(root).strip():
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_EXPLICIT, "root required")
    resolved = Path(root).expanduser().resolve(strict=True)
    if not resolved.is_dir():
        raise SyntheticBoundaryError(BoundaryFailure.ROOT_NOT_SYNTHETIC, "root is not a directory")
    sentinel = resolved / _SYNTHETIC_SENTINEL
    if not sentinel.is_file() or sentinel.read_bytes() != _SENTINEL_BYTES:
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
