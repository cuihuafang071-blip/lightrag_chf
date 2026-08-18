"""Memory-locked transient buffer and head-only metadata boundary."""

from __future__ import annotations

import ctypes
import hashlib
import mmap
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Final

from preflight_contracts import (
    BoundaryFailure,
    SyntheticBoundaryError,
    canonical_json_bytes,
    sha256_bytes,
    validate_synthetic_root,
)

MODULE_ID = "DMSV_C2B_P0_TRANSIENT_BUFFER_BOUNDARY@v2"
SCHEMA_VERSION = "C2B_P0_TRANSIENT_BUFFER_v2"

WHITELIST: Final[frozenset[str]] = frozenset(
    {
        "p0-title",
        "p0-formal-id",
        "p0-version",
        "p0-published-date",
        "p0-rights",
        "p0-integrity-link",
        "p0-carrier-url",
        "p0-carrier-type",
    }
)


class _HeadMetadataParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.values: dict[str, str] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "meta":
            return
        mapped = {name.lower(): value for name, value in attrs if value is not None}
        name = mapped.get("name", "")
        if name in WHITELIST:
            self.values[name] = mapped.get("content", "")


@dataclass(frozen=True)
class TransientIdentity:
    entity_size: int
    entity_sha256: str
    metadata: tuple[tuple[str, str], ...]
    claim_text_used_in_preflight: bool = False


@dataclass(frozen=True)
class AccessAudit:
    requested_field: str
    decision: str
    claim_text_returned: bool
    audit_sha256: str


class LockedTransientBuffer:
    """Explicitly allocated anonymous buffer; no file-backed mode exists."""

    def __init__(
        self,
        synthetic_root: str | Path,
        *,
        capacity: int,
        inject_mlock_failure: bool = False,
    ) -> None:
        validate_synthetic_root(synthetic_root)
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._size = 0
        self._released = False
        self._metadata: dict[str, str] | None = None
        self._audit: list[AccessAudit] = []
        self._map = mmap.mmap(-1, capacity, access=mmap.ACCESS_WRITE)
        self._address = ctypes.addressof(ctypes.c_char.from_buffer(self._map))
        self._libc = ctypes.CDLL(None, use_errno=True)
        if inject_mlock_failure:
            self._map.close()
            raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "synthetic mlock fault")
        if self._libc.mlock(ctypes.c_void_p(self._address), ctypes.c_size_t(capacity)) != 0:
            error_number = ctypes.get_errno()
            self._map.close()
            raise SyntheticBoundaryError(
                BoundaryFailure.NOT_AUTHORIZED, f"mlock failed errno={error_number}"
            )

    def write_once(self, payload: bytes) -> None:
        if self._size != 0 or self._released:
            raise RuntimeError("buffer is single-write")
        if len(payload) > self._capacity:
            raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "capacity exceeded")
        self._map.seek(0)
        self._map.write(payload)
        self._size = len(payload)

    def _view(self) -> memoryview:
        if self._released:
            raise RuntimeError("buffer released")
        return memoryview(self._map)[: self._size]

    def preflight_metadata(self) -> TransientIdentity:
        view = self._view()
        payload = bytes(view)
        end = payload.lower().find(b"</head>")
        if end < 0:
            raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "head boundary missing")
        head_only = payload[: end + len(b"</head>")]
        parser = _HeadMetadataParser()
        parser.feed(head_only.decode("utf-8", "strict"))
        self._metadata = dict(parser.values)
        return TransientIdentity(
            len(payload),
            hashlib.sha256(view).hexdigest(),
            tuple(sorted(parser.values.items())),
        )

    def read_preflight_field(self, field_name: str) -> str:
        if self._metadata is None:
            raise RuntimeError("preflight metadata must be parsed first")
        allowed = field_name in WHITELIST
        payload = {
            "schema_version": SCHEMA_VERSION,
            "requested_field": field_name,
            "decision": "ALLOW" if allowed else "DENY",
            "claim_text_returned": False,
        }
        audit = AccessAudit(
            field_name,
            payload["decision"],
            False,
            sha256_bytes(canonical_json_bytes(payload)),
        )
        self._audit.append(audit)
        if not allowed:
            raise SyntheticBoundaryError(
                BoundaryFailure.NOT_AUTHORIZED, f"non-whitelist field {field_name}"
            )
        return self._metadata.get(field_name, "")

    def audit_records(self) -> tuple[AccessAudit, ...]:
        return tuple(self._audit)

    def approved_view(self, *, rights_gate_passed: bool) -> memoryview:
        if not rights_gate_passed:
            raise SyntheticBoundaryError(BoundaryFailure.NOT_AUTHORIZED, "rights gate blocked")
        return self._view()

    def close(self) -> None:
        if self._released:
            return
        self._map.seek(0)
        remaining = self._capacity
        zeroes = b"\x00" * min(65536, self._capacity)
        while remaining:
            block = zeroes[: min(len(zeroes), remaining)]
            self._map.write(block)
            remaining -= len(block)
        self._libc.munlock(ctypes.c_void_p(self._address), ctypes.c_size_t(self._capacity))
        self._map.close()
        self._released = True

    def __enter__(self) -> "LockedTransientBuffer":
        return self

    def __exit__(self, _type: object, _value: object, _traceback: object) -> None:
        self.close()
