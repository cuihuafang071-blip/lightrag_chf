"""In-place append-only writer for the rooted CAND_0006 audit chain.

No file is opened at import time. The actual log can only be opened when an
explicit command is passed to ``append_audit_event``.
"""

from __future__ import annotations

import fcntl
import os
import re
import stat
from dataclasses import dataclass
from enum import Enum

from blind_route_a_contracts_v1 import (
    AuditDecision,
    AuditEventRecord,
    AuditResult,
    require_lower_sha256,
    require_nfc,
    sha256_bytes,
)


MODULE_ID = "BLIND_ROUTE_A_AUDIT_APPEND_WRITER@v1"
SCHEMA_VERSION = "blind_route_a_audit_append_writer_schema_v1"

ACTUAL_LOG_PATH = (
    "/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/"
    "min_exec_v1_stage_C1_C_CAND_0006_blind_machine_access_log_seed_v1.md"
)
FROZEN_LOG_INODE = 40431027
FROZEN_LOG_UID = 501
FROZEN_LOG_GID = 20
FROZEN_LOG_MODE = 0o644
FROZEN_LOG_LINK_COUNT = 1
FROZEN_SEED_RAW_SHA256 = (
    "b1d17ddd2a94b3914756e1eb8d602946bf9fa696a71b95eef19ae0bb78d78ac3"
)
FROZEN_EVENT_COUNT = 8
FROZEN_CHAIN_HEAD = (
    "c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f"
)
FROZEN_NEXT_EVENT_ID = 9

_TIMESTAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+0800$")


class AuditAppendFailureCode(str, Enum):
    WRONG_PATH = "WRONG_PATH"
    NOFOLLOW_UNAVAILABLE = "NOFOLLOW_UNAVAILABLE"
    LSTAT_FAILED = "LSTAT_FAILED"
    OPEN_FAILED = "OPEN_FAILED"
    LOCK_FAILED = "LOCK_FAILED"
    INODE_MISMATCH = "INODE_MISMATCH"
    OWNER_MISMATCH = "OWNER_MISMATCH"
    MODE_MISMATCH = "MODE_MISMATCH"
    LINK_COUNT_MISMATCH = "LINK_COUNT_MISMATCH"
    APPEND_FLAG_MISSING = "APPEND_FLAG_MISSING"
    FILE_HASH_MISMATCH = "FILE_HASH_MISMATCH"
    CHAIN_PARSE_FAILURE = "CHAIN_PARSE_FAILURE"
    CHAIN_EVENT_ID_MISMATCH = "CHAIN_EVENT_ID_MISMATCH"
    CHAIN_PREV_MISMATCH = "CHAIN_PREV_MISMATCH"
    CHAIN_HASH_MISMATCH = "CHAIN_HASH_MISMATCH"
    INVALID_EVENT = "INVALID_EVENT"
    PARTIAL_WRITE = "PARTIAL_WRITE"
    FSYNC_FAILED = "FSYNC_FAILED"
    POST_APPEND_VERIFICATION = "POST_APPEND_VERIFICATION"


class AuditAppendFailure(RuntimeError):
    def __init__(self, code: AuditAppendFailureCode, field: str) -> None:
        self.code = code
        self.field = field
        super().__init__(f"{code.value}:{field}")


@dataclass(frozen=True, slots=True)
class FrozenActualLogIdentity:
    path: str
    inode: int
    uid: int
    gid: int
    mode: int
    link_count: int
    expected_raw_sha256: str
    expected_event_count: int
    expected_chain_head: str
    next_event_id: int
    require_uappnd: bool = True


@dataclass(frozen=True, slots=True)
class AuditAppendCommand:
    log_identity: FrozenActualLogIdentity
    event: AuditEventRecord
    expected_prev_event_sha256: str


@dataclass(frozen=True, slots=True)
class AuditAppendReceipt:
    schema_id: str
    event_id: int
    prev_event_sha256: str
    event_sha256: str
    bytes_appended: int
    file_inode: int
    file_size_after: int
    file_raw_sha256_after: str
    flags_after: int
    fsync_complete: bool
    full_chain_event_count: int
    full_chain_head: str


def frozen_seed_identity() -> FrozenActualLogIdentity:
    return FrozenActualLogIdentity(
        path=ACTUAL_LOG_PATH,
        inode=FROZEN_LOG_INODE,
        uid=FROZEN_LOG_UID,
        gid=FROZEN_LOG_GID,
        mode=FROZEN_LOG_MODE,
        link_count=FROZEN_LOG_LINK_COUNT,
        expected_raw_sha256=FROZEN_SEED_RAW_SHA256,
        expected_event_count=FROZEN_EVENT_COUNT,
        expected_chain_head=FROZEN_CHAIN_HEAD,
        next_event_id=FROZEN_NEXT_EVENT_ID,
        require_uappnd=True,
    )


def _failure(
    code: AuditAppendFailureCode,
    field: str,
) -> AuditAppendFailure:
    return AuditAppendFailure(code, field)


def _required_nofollow() -> int:
    value = getattr(os, "O_NOFOLLOW", 0)
    if value == 0:
        raise _failure(
            AuditAppendFailureCode.NOFOLLOW_UNAVAILABLE,
            "O_NOFOLLOW",
        )
    return value


def _uappnd_mask() -> int:
    value = getattr(stat, "UF_APPEND", 0)
    if value == 0:
        raise _failure(
            AuditAppendFailureCode.APPEND_FLAG_MISSING,
            "UF_APPEND",
        )
    return value


def _validate_stat(
    observed: os.stat_result,
    identity: FrozenActualLogIdentity,
) -> None:
    if observed.st_ino != identity.inode:
        raise _failure(AuditAppendFailureCode.INODE_MISMATCH, "inode")
    if observed.st_uid != identity.uid or observed.st_gid != identity.gid:
        raise _failure(AuditAppendFailureCode.OWNER_MISMATCH, "owner")
    if stat.S_IMODE(observed.st_mode) != identity.mode:
        raise _failure(AuditAppendFailureCode.MODE_MISMATCH, "mode")
    if observed.st_nlink != identity.link_count:
        raise _failure(
            AuditAppendFailureCode.LINK_COUNT_MISMATCH,
            "link_count",
        )
    flags = getattr(observed, "st_flags", 0)
    if identity.require_uappnd and flags & _uappnd_mask() == 0:
        raise _failure(
            AuditAppendFailureCode.APPEND_FLAG_MISSING,
            "uappnd",
        )
    if not stat.S_ISREG(observed.st_mode):
        raise _failure(AuditAppendFailureCode.MODE_MISMATCH, "file_type")


def _read_all_no_follow(
    identity: FrozenActualLogIdentity,
) -> tuple[bytes, os.stat_result]:
    flags = os.O_RDONLY | _required_nofollow()
    try:
        fd = os.open(ACTUAL_LOG_PATH, flags)
    except OSError as exc:
        raise _failure(AuditAppendFailureCode.OPEN_FAILED, "read") from exc
    try:
        observed = os.fstat(fd)
        _validate_stat(observed, identity)
        chunks: list[bytes] = []
        while True:
            chunk = os.read(fd, 1024 * 1024)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks), observed
    finally:
        os.close(fd)


def _recompute_chain(raw: bytes) -> tuple[int, str]:
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise _failure(
            AuditAppendFailureCode.CHAIN_PARSE_FAILURE,
            "utf8",
        ) from exc
    lines = text.splitlines()
    current = "0" * 64
    count = 0
    for index, line in enumerate(lines):
        if not line.startswith("event_id="):
            continue
        if index + 2 >= len(lines):
            raise _failure(
                AuditAppendFailureCode.CHAIN_PARSE_FAILURE,
                f"event[{count + 1}]",
            )
        prev_line = lines[index + 1]
        hash_line = lines[index + 2]
        if not prev_line.startswith("prev_event_sha256="):
            raise _failure(
                AuditAppendFailureCode.CHAIN_PARSE_FAILURE,
                f"event[{count + 1}].prev",
            )
        if not hash_line.startswith("event_sha256="):
            raise _failure(
                AuditAppendFailureCode.CHAIN_PARSE_FAILURE,
                f"event[{count + 1}].hash",
            )
        count += 1
        event_id_prefix = f"event_id={count:04d}|"
        if not line.startswith(event_id_prefix):
            raise _failure(
                AuditAppendFailureCode.CHAIN_EVENT_ID_MISMATCH,
                f"event[{count}]",
            )
        observed_prev = prev_line.removeprefix("prev_event_sha256=")
        if observed_prev != current:
            raise _failure(
                AuditAppendFailureCode.CHAIN_PREV_MISMATCH,
                f"event[{count}]",
            )
        calculated = sha256_bytes(
            f"{current}\n{line}\n".encode("utf-8")
        )
        observed_hash = hash_line.removeprefix("event_sha256=")
        if observed_hash != calculated:
            raise _failure(
                AuditAppendFailureCode.CHAIN_HASH_MISMATCH,
                f"event[{count}]",
            )
        current = calculated
    if count == 0:
        raise _failure(AuditAppendFailureCode.CHAIN_PARSE_FAILURE, "events")
    return count, current


def _clean_event_text(value: str, *, field: str) -> str:
    require_nfc(value, field=field)
    if not value or "|" in value or "\n" in value or "\r" in value:
        raise _failure(AuditAppendFailureCode.INVALID_EVENT, field)
    return value


def _canonical_event_record(event: AuditEventRecord) -> str:
    if type(event.event_id) is not int or event.event_id < 1:
        raise _failure(AuditAppendFailureCode.INVALID_EVENT, "event_id")
    if (
        type(event.timestamp) is not str
        or _TIMESTAMP.fullmatch(event.timestamp) is None
    ):
        raise _failure(AuditAppendFailureCode.INVALID_EVENT, "timestamp")
    if event.timezone != "Asia/Singapore":
        raise _failure(AuditAppendFailureCode.INVALID_EVENT, "timezone")
    if type(event.decision) is not AuditDecision:
        raise _failure(AuditAppendFailureCode.INVALID_EVENT, "decision")
    if type(event.result) is not AuditResult:
        raise _failure(AuditAppendFailureCode.INVALID_EVENT, "result")
    require_lower_sha256(event.evidence_sha256, field="evidence_sha256")
    actor_id = _clean_event_text(event.actor_id, field="actor_id")
    action = _clean_event_text(event.action, field="action")
    object_id = _clean_event_text(event.object_id, field="object_id")
    return (
        f"event_id={event.event_id:04d}"
        f"|timestamp={event.timestamp}"
        f"|timezone={event.timezone}"
        f"|actor_id={actor_id}"
        f"|action={action}"
        f"|object={object_id}"
        f"|decision={event.decision.value}"
        f"|result={event.result.value}"
        f"|evidence_sha256={event.evidence_sha256}"
    )


def _append_block(
    *,
    event_record: str,
    prev_event_sha256: str,
    event_sha256: str,
) -> bytes:
    event_id = event_record.split("|", 1)[0].removeprefix("event_id=")
    return (
        f"\n### Event {event_id} continuation\n\n"
        "```text\n"
        f"{event_record}\n"
        f"prev_event_sha256={prev_event_sha256}\n"
        f"event_sha256={event_sha256}\n"
        "```\n"
    ).encode("utf-8")


def _write_all(fd: int, payload: bytes) -> None:
    offset = 0
    while offset < len(payload):
        try:
            written = os.write(fd, payload[offset:])
        except OSError as exc:
            raise _failure(
                AuditAppendFailureCode.PARTIAL_WRITE,
                "os.write",
            ) from exc
        if written <= 0:
            raise _failure(
                AuditAppendFailureCode.PARTIAL_WRITE,
                "os.write",
            )
        offset += written


def append_audit_event(
    command: AuditAppendCommand,
) -> AuditAppendReceipt:
    identity = command.log_identity
    if identity.path != ACTUAL_LOG_PATH:
        raise _failure(AuditAppendFailureCode.WRONG_PATH, "path")
    require_lower_sha256(
        identity.expected_raw_sha256,
        field="expected_raw_sha256",
    )
    require_lower_sha256(
        identity.expected_chain_head,
        field="expected_chain_head",
    )
    require_lower_sha256(
        command.expected_prev_event_sha256,
        field="expected_prev_event_sha256",
    )
    if (
        command.expected_prev_event_sha256 != identity.expected_chain_head
        or identity.next_event_id != identity.expected_event_count + 1
        or command.event.event_id != identity.next_event_id
    ):
        raise _failure(
            AuditAppendFailureCode.CHAIN_EVENT_ID_MISMATCH,
            "next_event_id",
        )

    try:
        before_lstat = os.lstat(ACTUAL_LOG_PATH)
    except OSError as exc:
        raise _failure(AuditAppendFailureCode.LSTAT_FAILED, "path") from exc
    _validate_stat(before_lstat, identity)

    flags = os.O_WRONLY | os.O_APPEND | _required_nofollow()
    try:
        writer_fd = os.open(ACTUAL_LOG_PATH, flags)
    except OSError as exc:
        raise _failure(AuditAppendFailureCode.OPEN_FAILED, "append") from exc
    locked = False
    try:
        try:
            fcntl.flock(writer_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            locked = True
        except OSError as exc:
            raise _failure(AuditAppendFailureCode.LOCK_FAILED, "flock") from exc
        writer_stat = os.fstat(writer_fd)
        _validate_stat(writer_stat, identity)
        if writer_stat.st_ino != before_lstat.st_ino:
            raise _failure(AuditAppendFailureCode.INODE_MISMATCH, "open_race")

        before_raw, read_stat = _read_all_no_follow(identity)
        if read_stat.st_ino != writer_stat.st_ino:
            raise _failure(AuditAppendFailureCode.INODE_MISMATCH, "read_race")
        before_raw_sha256 = sha256_bytes(before_raw)
        if before_raw_sha256 != identity.expected_raw_sha256:
            raise _failure(
                AuditAppendFailureCode.FILE_HASH_MISMATCH,
                "expected_raw_sha256",
            )
        event_count, chain_head = _recompute_chain(before_raw)
        if event_count != identity.expected_event_count:
            raise _failure(
                AuditAppendFailureCode.CHAIN_EVENT_ID_MISMATCH,
                "expected_event_count",
            )
        if chain_head != identity.expected_chain_head:
            raise _failure(
                AuditAppendFailureCode.CHAIN_HASH_MISMATCH,
                "expected_chain_head",
            )

        event_record = _canonical_event_record(command.event)
        event_sha256 = sha256_bytes(
            f"{chain_head}\n{event_record}\n".encode("utf-8")
        )
        block = _append_block(
            event_record=event_record,
            prev_event_sha256=chain_head,
            event_sha256=event_sha256,
        )
        _write_all(writer_fd, block)
        try:
            os.fsync(writer_fd)
        except OSError as exc:
            raise _failure(
                AuditAppendFailureCode.FSYNC_FAILED,
                "file",
            ) from exc

        after_stat = os.fstat(writer_fd)
        _validate_stat(after_stat, identity)
        after_raw, verification_stat = _read_all_no_follow(identity)
        if verification_stat.st_ino != after_stat.st_ino:
            raise _failure(
                AuditAppendFailureCode.POST_APPEND_VERIFICATION,
                "inode",
            )
        after_count, after_head = _recompute_chain(after_raw)
        if (
            after_count != event_count + 1
            or after_head != event_sha256
            or not after_raw.endswith(block)
        ):
            raise _failure(
                AuditAppendFailureCode.POST_APPEND_VERIFICATION,
                "chain",
            )
        return AuditAppendReceipt(
            schema_id=SCHEMA_VERSION,
            event_id=command.event.event_id,
            prev_event_sha256=chain_head,
            event_sha256=event_sha256,
            bytes_appended=len(block),
            file_inode=verification_stat.st_ino,
            file_size_after=len(after_raw),
            file_raw_sha256_after=sha256_bytes(after_raw),
            flags_after=getattr(verification_stat, "st_flags", 0),
            fsync_complete=True,
            full_chain_event_count=after_count,
            full_chain_head=after_head,
        )
    finally:
        if locked:
            try:
                fcntl.flock(writer_fd, fcntl.LOCK_UN)
            except OSError:
                pass
        os.close(writer_fd)


PUBLIC_INPUT_TYPE = AuditAppendCommand
PUBLIC_OUTPUT_TYPE = AuditAppendReceipt
TYPED_FAILURE_ENUM = AuditAppendFailureCode
