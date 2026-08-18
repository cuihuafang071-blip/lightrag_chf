"""macOS same-directory atomic no-replace publication, with bounded fault hooks."""

from __future__ import annotations

import ctypes
import errno
import hashlib
import os
import stat
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from preflight_contracts import require_descendant, validate_synthetic_root

MODULE_ID = "DMSV_C2B_P0_MACOS_ATOMIC_NO_REPLACE_WRITER@v2"
SCHEMA_VERSION = "C2B_P0_ATOMIC_WRITER_v2"
RENAME_EXCL = 0x00000004
PROGRESS_STAGES = (
    "BEFORE_TEMP_CREATE",
    "AFTER_TEMP_CREATE",
    "AFTER_FIRST_WRITE",
    "AFTER_FULL_WRITE",
    "AFTER_FILE_FSYNC",
    "AFTER_RENAME_EXCL",
    "AFTER_DIRECTORY_FSYNC",
    "AFTER_POST_WRITE_VERIFY",
)


@dataclass(frozen=True)
class PublicationRecord:
    target_path: str
    size: int
    raw_sha256: str
    inode: int
    mode: int
    uid: int
    gid: int
    directory_fsync_passed: bool
    post_write_verified: bool
    operation_evidence: tuple[str, ...]


class AtomicPublicationError(RuntimeError):
    def __init__(
        self,
        stage: str,
        error_number: int | None = None,
        operation_evidence: tuple[str, ...] = (),
    ) -> None:
        super().__init__(f"{stage}: errno={error_number}")
        self.stage = stage
        self.error_number = error_number
        self.operation_evidence = operation_evidence


class OperationAdapter:
    """Frozen synthetic fault adapter; the default path has no injected fault."""

    ALLOWED_FAULTS = {
        None,
        "SHORT_WRITE",
        "FILE_FSYNC",
        "PUBLICATION",
        "DIRECTORY_FSYNC",
    }

    def __init__(self, fault_stage: str | None = None) -> None:
        if fault_stage not in self.ALLOWED_FAULTS:
            raise ValueError("unknown fault stage")
        self.fault_stage = fault_stage
        self.write_call_count = 0
        self.evidence: list[str] = []

    def write(self, fd: int, payload: memoryview) -> int:
        self.write_call_count += 1
        self.evidence.append(f"WRITE_CALL_{self.write_call_count}")
        if self.fault_stage == "SHORT_WRITE":
            if self.write_call_count == 1:
                count = max(1, len(payload) // 2)
                return os.write(fd, payload[:count])
            return 0
        return os.write(fd, payload)

    def fsync(self, fd: int, *, kind: str) -> None:
        self.evidence.append(f"{kind}_FSYNC_CALL")
        os.fsync(fd)
        if self.fault_stage == f"{kind}_FSYNC":
            self.evidence.append(f"{kind}_FSYNC_INJECTED_FAILURE")
            raise AtomicPublicationError(
                f"{kind}_FSYNC",
                errno.EIO,
                tuple(self.evidence),
            )

    def publish(self, dir_fd: int, temp_name: str, target_name: str) -> None:
        self.evidence.append("RENAMEATX_NP_RENAME_EXCL_CALL")
        if self.fault_stage == "PUBLICATION":
            blocker = ".p0-publication-fault-target"
            blocker_fd = os.open(
                blocker,
                os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
                0o600,
                dir_fd=dir_fd,
            )
            os.close(blocker_fd)
            try:
                _rename_exclusive(dir_fd, temp_name, blocker)
            except AtomicPublicationError as exc:
                self.evidence.append(
                    f"PUBLICATION_REAL_RENAME_FAILURE_ERRNO_{exc.error_number}"
                )
            else:
                raise AtomicPublicationError(
                    "PUBLICATION_FAULT_NOT_TRIGGERED",
                    None,
                    tuple(self.evidence),
                )
            finally:
                os.unlink(blocker, dir_fd=dir_fd)
            raise AtomicPublicationError(
                "PUBLICATION", errno.EEXIST, tuple(self.evidence)
            )
        _rename_exclusive(dir_fd, temp_name, target_name)


def _write_all(
    fd: int,
    payload: bytes | bytearray | memoryview,
    operations: OperationAdapter,
    progress_hook: Callable[[str], None],
) -> None:
    view = memoryview(payload)
    offset = 0
    first = True
    while offset < len(view):
        count = operations.write(fd, view[offset:])
        if count <= 0:
            raise AtomicPublicationError(
                "SHORT_WRITE", None, tuple(operations.evidence)
            )
        offset += count
        if first:
            progress_hook("AFTER_FIRST_WRITE")
            first = False


def _rename_exclusive(dir_fd: int, temp_name: str, target_name: str) -> None:
    libc = ctypes.CDLL(None, use_errno=True)
    function = getattr(libc, "renameatx_np", None)
    if function is None:
        raise AtomicPublicationError("RENAMEATX_NP_UNAVAILABLE")
    function.argtypes = [
        ctypes.c_int,
        ctypes.c_char_p,
        ctypes.c_int,
        ctypes.c_char_p,
        ctypes.c_uint,
    ]
    function.restype = ctypes.c_int
    result = function(
        dir_fd,
        temp_name.encode("utf-8", "strict"),
        dir_fd,
        target_name.encode("utf-8", "strict"),
        RENAME_EXCL,
    )
    if result != 0:
        raise AtomicPublicationError("RENAMEATX_NP_RENAME_EXCL", ctypes.get_errno())


def publish_no_replace(
    synthetic_root: str | Path,
    *,
    relative_directory: str,
    temp_name: str,
    target_name: str,
    payload: bytes | bytearray | memoryview,
    expected_sha256: str,
    expected_size: int,
    operations: OperationAdapter | None = None,
    progress_hook: Callable[[str], None] | None = None,
) -> PublicationRecord:
    root = validate_synthetic_root(synthetic_root)
    if any("/" in value or value in {"", ".", ".."} for value in (temp_name, target_name)):
        raise ValueError("invalid basename")
    adapter = operations or OperationAdapter()
    progress = progress_hook or (lambda _stage: None)
    directory = require_descendant(root, root / relative_directory)
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    dir_flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | os.O_NOFOLLOW
    dir_fd = os.open(directory, dir_flags)
    temp_created = False
    published = False
    temp_fd: int | None = None
    directory_synced = False
    try:
        progress("BEFORE_TEMP_CREATE")
        temp_fd = os.open(
            temp_name,
            os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
            0o600,
            dir_fd=dir_fd,
        )
        temp_created = True
        progress("AFTER_TEMP_CREATE")
        _write_all(temp_fd, payload, adapter, progress)
        progress("AFTER_FULL_WRITE")
        adapter.fsync(temp_fd, kind="FILE")
        progress("AFTER_FILE_FSYNC")
        os.close(temp_fd)
        temp_fd = None
        adapter.publish(dir_fd, temp_name, target_name)
        published = True
        temp_created = False
        progress("AFTER_RENAME_EXCL")
        adapter.fsync(dir_fd, kind="DIRECTORY")
        directory_synced = True
        progress("AFTER_DIRECTORY_FSYNC")
        target_fd = os.open(target_name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=dir_fd)
        try:
            info = os.fstat(target_fd)
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                raise AtomicPublicationError(
                    "POST_WRITE_NOT_REGULAR", None, tuple(adapter.evidence)
                )
            digest = hashlib.sha256()
            total = 0
            while True:
                chunk = os.read(target_fd, 1024 * 1024)
                if not chunk:
                    break
                digest.update(chunk)
                total += len(chunk)
        finally:
            os.close(target_fd)
        if total != expected_size or digest.hexdigest() != expected_sha256:
            raise AtomicPublicationError(
                "POST_WRITE_MISMATCH", None, tuple(adapter.evidence)
            )
        progress("AFTER_POST_WRITE_VERIFY")
        return PublicationRecord(
            str(directory / target_name),
            total,
            digest.hexdigest(),
            info.st_ino,
            stat.S_IMODE(info.st_mode),
            info.st_uid,
            info.st_gid,
            directory_synced,
            True,
            tuple(adapter.evidence),
        )
    except AtomicPublicationError:
        raise
    except OSError as exc:
        if exc.errno == errno.EEXIST:
            stage = "EXISTING_TARGET"
        else:
            stage = "OS_ERROR"
        raise AtomicPublicationError(stage, exc.errno, tuple(adapter.evidence)) from exc
    finally:
        if temp_fd is not None:
            os.close(temp_fd)
        if temp_created and not published:
            try:
                os.unlink(temp_name, dir_fd=dir_fd)
            except FileNotFoundError:
                pass
        os.close(dir_fd)
