"""macOS-only same-directory atomic no-replace publication."""

from __future__ import annotations

import ctypes
import errno
import hashlib
import os
import stat
from dataclasses import dataclass
from pathlib import Path

from preflight_contracts import (
    BoundaryFailure,
    SyntheticBoundaryError,
    require_descendant,
    validate_synthetic_root,
)

MODULE_ID = "DMSV_C2B_P0_MACOS_ATOMIC_NO_REPLACE_WRITER@v1"
SCHEMA_VERSION = "C2B_P0_ATOMIC_WRITER_v1"

RENAME_EXCL = 0x00000004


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


class AtomicPublicationError(RuntimeError):
    def __init__(self, stage: str, error_number: int | None = None) -> None:
        super().__init__(f"{stage}: errno={error_number}")
        self.stage = stage
        self.error_number = error_number


def _write_all(fd: int, payload: bytes | bytearray | memoryview) -> None:
    view = memoryview(payload)
    offset = 0
    while offset < len(view):
        count = os.write(fd, view[offset:])
        if count <= 0:
            raise AtomicPublicationError("SHORT_WRITE")
        offset += count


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
    fault_stage: str | None = None,
) -> PublicationRecord:
    root = validate_synthetic_root(synthetic_root)
    if "/" in temp_name or "/" in target_name or temp_name in {"", ".", ".."}:
        raise ValueError("invalid basename")
    if target_name in {"", ".", ".."}:
        raise ValueError("invalid target basename")
    directory = require_descendant(root, root / relative_directory)
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    dir_flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | os.O_NOFOLLOW
    dir_fd = os.open(directory, dir_flags)
    temp_created = False
    published = False
    temp_fd: int | None = None
    directory_synced = False
    try:
        temp_fd = os.open(
            temp_name,
            os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
            0o600,
            dir_fd=dir_fd,
        )
        temp_created = True
        if fault_stage == "SHORT_WRITE":
            raise AtomicPublicationError("SHORT_WRITE")
        _write_all(temp_fd, payload)
        if fault_stage == "FILE_FSYNC":
            raise AtomicPublicationError("FILE_FSYNC")
        os.fsync(temp_fd)
        os.close(temp_fd)
        temp_fd = None
        if fault_stage == "PUBLICATION":
            raise AtomicPublicationError("PUBLICATION")
        _rename_exclusive(dir_fd, temp_name, target_name)
        published = True
        temp_created = False
        if fault_stage == "DIRECTORY_FSYNC":
            raise AtomicPublicationError("DIRECTORY_FSYNC")
        os.fsync(dir_fd)
        directory_synced = True
        target_fd = os.open(target_name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=dir_fd)
        try:
            info = os.fstat(target_fd)
            if not stat.S_ISREG(info.st_mode):
                raise AtomicPublicationError("POST_WRITE_NOT_REGULAR")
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
        if fault_stage == "POST_WRITE_MISMATCH":
            total += 1
        verified = total == expected_size and digest.hexdigest() == expected_sha256
        if not verified:
            raise AtomicPublicationError("POST_WRITE_MISMATCH")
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
        )
    except AtomicPublicationError:
        raise
    except OSError as exc:
        if exc.errno == errno.EEXIST:
            raise AtomicPublicationError("EXISTING_TARGET", exc.errno) from exc
        raise AtomicPublicationError("OS_ERROR", exc.errno) from exc
    finally:
        if temp_fd is not None:
            os.close(temp_fd)
        if temp_created and not published:
            try:
                os.unlink(temp_name, dir_fd=dir_fd)
            except FileNotFoundError:
                pass
        os.close(dir_fd)
