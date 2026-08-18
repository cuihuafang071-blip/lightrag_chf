"""One-shot validation and same-directory atomic artifact freeze.

No output directory or artifact is opened at import time. A caller must supply
an already authorized directory descriptor and complete candidate bytes.
"""

from __future__ import annotations

import fcntl
import os
import re
import stat
from dataclasses import dataclass
from enum import Enum

from blind_route_a_contracts_v1 import (
    ProviderResponseEnvelope,
    require_lower_sha256,
    require_nfc,
    sha256_bytes,
    strict_utf8_text,
)


MODULE_ID = "BLIND_ROUTE_A_ARTIFACT_FREEZER@v1"
SCHEMA_VERSION = "blind_route_a_artifact_freezer_schema_v1"

NEUTRAL_TEMPLATE_RAW_SHA256 = (
    "6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901"
)
FIXED_OUTPUT_SCHEMA_COMBINED_SHA256 = (
    "46b51a0294d080628e0ea0708bd4d4a5c96ebcff185b169031c011fd80d97d0b"
)
FIXED_FINAL_FILENAME = (
    "min_exec_v1_stage_C1_C_CAND_0006_blind_machine_"
    "stateless_API_reviewer_artifact_v1.md"
)

_OBSERVATION_BEGIN = "<!-- BEGIN_TEMPLATE_OBSERVATION_CANONICAL -->"
_OBSERVATION_END = "<!-- END_TEMPLATE_OBSERVATION_CANONICAL -->"
_CONTROL_BEGIN = "<!-- BEGIN_TEMPLATE_CONTROL_CANONICAL -->"
_CONTROL_END = "<!-- END_TEMPLATE_CONTROL_CANONICAL -->"
_NONCE = re.compile(r"^[0-9a-f]{32}$")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_TIME = re.compile(r"^\d{2}:\d{2}:\d{2}$")

_FIXED_CONTROL_FIELDS = (
    ("no_anchor_comparison_before_freeze", "true"),
    ("human_verification", "false"),
    ("review_input_crossfeed", "UNKNOWN"),
    ("reviewer_process_independence", "NOT_CONFIRMED"),
    ("control_review_status", "PENDING"),
    ("control_derived_fields_reviewer_editable", "false"),
)
_VERIFICATION_DEPTHS = frozenset(
    {
        "FULL_TEXT_HTML",
        "FULL_TEXT_PDF_OFFICIAL",
        "ABSTRACT_ONLY",
        "METADATA_ONLY",
        "INDEXED_TEXT_NOT_DIRECT",
        "NO_READABLE_CONTENT",
    }
)
_REQUIRED_NONBLANK_FIELDS = frozenset(
    {
        "review_artifact_id",
        "review_artifact_schema_version",
        "reviewer_type",
        "reviewer_id",
        "reviewer_tool_identity",
        "reviewer_tool_version",
        "permit_manifest_projection_id",
        "permit_manifest_projection_raw_sha256",
        "workspace_id",
        "environment_attestation_id",
        "environment_attestation_raw_sha256",
        "access_log_id",
        "access_log_raw_sha256",
        "candidate_id",
        "candidate_version",
        "source_access_result",
        "verification_depth",
    }
)
_CONTROLLER_DERIVED_FIELDS = frozenset(
    {
        "review_result_frozen",
        "freeze_date",
        "freeze_time",
        "freeze_timezone",
        "freeze_access_log_sequence",
        "canonical_sha256",
        "raw_sha256",
        "normalized_self_sha256",
    }
)


class ArtifactFreezeFailureCode(str, Enum):
    ALREADY_USED = "ALREADY_USED"
    INVALID_DIRECTORY = "INVALID_DIRECTORY"
    DIRECTORY_NOT_EMPTY = "DIRECTORY_NOT_EMPTY"
    INVALID_FILENAME = "INVALID_FILENAME"
    INVALID_NONCE = "INVALID_NONCE"
    TEMPLATE_HASH_MISMATCH = "TEMPLATE_HASH_MISMATCH"
    TEMPLATE_SCHEMA_MISMATCH = "TEMPLATE_SCHEMA_MISMATCH"
    ARTIFACT_SCHEMA_MISMATCH = "ARTIFACT_SCHEMA_MISMATCH"
    FIXED_CONTROL_CHANGED = "FIXED_CONTROL_CHANGED"
    REQUIRED_FIELD_MISSING = "REQUIRED_FIELD_MISSING"
    INVALID_VERIFICATION_DEPTH = "INVALID_VERIFICATION_DEPTH"
    INVALID_FREEZE_METADATA = "INVALID_FREEZE_METADATA"
    PROHIBITED_CONCLUSION = "PROHIBITED_CONCLUSION"
    DUPLICATE_SUBMISSION = "DUPLICATE_SUBMISSION"
    TEMP_CREATE_FAILED = "TEMP_CREATE_FAILED"
    TEMP_WRITE_FAILED = "TEMP_WRITE_FAILED"
    FSYNC_FAILED = "FSYNC_FAILED"
    MODE_FREEZE_FAILED = "MODE_FREEZE_FAILED"
    ATOMIC_RENAME_FAILED = "ATOMIC_RENAME_FAILED"
    POST_FREEZE_MISMATCH = "POST_FREEZE_MISMATCH"


class ArtifactFreezeFailure(RuntimeError):
    def __init__(self, code: ArtifactFreezeFailureCode, field: str) -> None:
        self.code = code
        self.field = field
        super().__init__(f"{code.value}:{field}")


@dataclass(frozen=True, slots=True)
class ArtifactFreezeCommand:
    provider_response_envelope: ProviderResponseEnvelope
    neutral_template_v2_bytes: bytes
    fixed_output_schema_sha256: str
    output_directory_fd: int
    temporary_nonce: str
    fixed_final_filename: str
    expected_submission_count: int
    expected_freeze_date: str
    expected_freeze_time: str
    expected_freeze_timezone: str
    expected_freeze_access_log_sequence: str


@dataclass(frozen=True, slots=True)
class ArtifactFreezeReceipt:
    schema_id: str
    submission_count: int
    temporary_filename: str
    final_filename: str
    temporary_inode: int
    final_inode: int
    canonical_sha256: str
    raw_sha256: str
    normalized_sha256: str
    final_size: int
    final_mode: int
    rename_complete: bool
    file_fsync_complete: bool
    directory_fsync_complete: bool
    post_freeze_hash_gate: bool


def _failure(
    code: ArtifactFreezeFailureCode,
    field: str,
) -> ArtifactFreezeFailure:
    return ArtifactFreezeFailure(code, field)


def _required_nofollow() -> int:
    value = getattr(os, "O_NOFOLLOW", 0)
    if value == 0:
        raise _failure(
            ArtifactFreezeFailureCode.INVALID_DIRECTORY,
            "O_NOFOLLOW",
        )
    return value


def _extract_block_lines(
    text: str,
    *,
    begin: str,
    end: str,
    field: str,
) -> tuple[str, ...]:
    if text.count(begin) != 1 or text.count(end) != 1:
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            field,
        )
    between = text.split(begin, 1)[1].split(end, 1)[0]
    lines = between.splitlines()
    try:
        start = lines.index("```text")
        finish = lines.index("```", start + 1)
    except ValueError as exc:
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            field,
        ) from exc
    if any(line.strip() for line in lines[:start]):
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            field,
        )
    if any(line.strip() for line in lines[finish + 1 :]):
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            field,
        )
    result = tuple(lines[start + 1 : finish])
    if not result:
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            field,
        )
    return result


def _field_pairs(
    lines: tuple[str, ...],
    *,
    field: str,
) -> tuple[tuple[str, str], ...]:
    result: list[tuple[str, str]] = []
    seen: set[str] = set()
    for line in lines:
        if line.count("=") != 1:
            raise _failure(
                ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
                field,
            )
        key, value = line.split("=", 1)
        require_nfc(key, field=f"{field}.key")
        require_nfc(value, field=f"{field}.{key}")
        if not key or key in seen:
            raise _failure(
                ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
                field,
            )
        if "\r" in value or "\n" in value:
            raise _failure(
                ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
                field,
            )
        seen.add(key)
        result.append((key, value))
    return tuple(result)


def _template_schema(
    neutral_template_bytes: bytes,
) -> tuple[tuple[str, ...], tuple[tuple[str, str], ...]]:
    if sha256_bytes(neutral_template_bytes) != NEUTRAL_TEMPLATE_RAW_SHA256:
        raise _failure(
            ArtifactFreezeFailureCode.TEMPLATE_HASH_MISMATCH,
            "neutral_template_v2_bytes",
        )
    text = strict_utf8_text(
        neutral_template_bytes,
        field="neutral_template_v2_bytes",
    )
    observation = _field_pairs(
        _extract_block_lines(
            text,
            begin=_OBSERVATION_BEGIN,
            end=_OBSERVATION_END,
            field="template_observation",
        ),
        field="template_observation",
    )
    if any(value for _, value in observation):
        raise _failure(
            ArtifactFreezeFailureCode.TEMPLATE_SCHEMA_MISMATCH,
            "template_observation",
        )
    control = _field_pairs(
        _extract_block_lines(
            text,
            begin=_CONTROL_BEGIN,
            end=_CONTROL_END,
            field="template_control",
        ),
        field="template_control",
    )
    if control != _FIXED_CONTROL_FIELDS:
        raise _failure(
            ArtifactFreezeFailureCode.TEMPLATE_SCHEMA_MISMATCH,
            "template_control",
        )
    return tuple(key for key, _ in observation), control


def _artifact_blocks(
    artifact_bytes: bytes,
) -> tuple[tuple[tuple[str, str], ...], tuple[tuple[str, str], ...]]:
    text = strict_utf8_text(artifact_bytes, field="artifact_bytes")
    observation = _field_pairs(
        _extract_block_lines(
            text,
            begin=_OBSERVATION_BEGIN,
            end=_OBSERVATION_END,
            field="artifact_observation",
        ),
        field="artifact_observation",
    )
    control = _field_pairs(
        _extract_block_lines(
            text,
            begin=_CONTROL_BEGIN,
            end=_CONTROL_END,
            field="artifact_control",
        ),
        field="artifact_control",
    )
    return observation, control


def _validate_artifact(
    command: ArtifactFreezeCommand,
) -> tuple[bytes, bytes, bytes]:
    response = command.provider_response_envelope
    if response.invocation_count != 1:
        raise _failure(
            ArtifactFreezeFailureCode.DUPLICATE_SUBMISSION,
            "provider_response_envelope.invocation_count",
        )
    if (
        sha256_bytes(response.raw_response_body_bytes)
        != response.raw_response_body_sha256
    ):
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            "provider_response_envelope.raw_response_body_sha256",
        )
    require_nfc(
        response.reviewer_content,
        field="provider_response_envelope.reviewer_content",
    )
    reviewer_output_bytes = response.reviewer_content.encode("utf-8")
    if (
        sha256_bytes(reviewer_output_bytes)
        != response.reviewer_content_raw_sha256
    ):
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            "provider_response_envelope.reviewer_content_raw_sha256",
        )
    require_lower_sha256(
        command.fixed_output_schema_sha256,
        field="fixed_output_schema_sha256",
    )
    if (
        command.fixed_output_schema_sha256
        != FIXED_OUTPUT_SCHEMA_COMBINED_SHA256
    ):
        raise _failure(
            ArtifactFreezeFailureCode.TEMPLATE_SCHEMA_MISMATCH,
            "fixed_output_schema_sha256",
        )
    template_fields, template_control = _template_schema(
        command.neutral_template_v2_bytes
    )
    reviewer_output_text = strict_utf8_text(
        reviewer_output_bytes,
        field="provider_response_envelope.reviewer_content",
    )
    observation, control = _artifact_blocks(reviewer_output_bytes)
    observed_fields = tuple(key for key, _ in observation)
    if observed_fields != template_fields:
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            "observation_field_order",
        )
    if control != template_control:
        raise _failure(
            ArtifactFreezeFailureCode.FIXED_CONTROL_CHANGED,
            "control_fields",
        )
    values = dict(observation)
    for field in sorted(_REQUIRED_NONBLANK_FIELDS):
        if not values[field]:
            raise _failure(
                ArtifactFreezeFailureCode.REQUIRED_FIELD_MISSING,
                field,
            )
    if values["candidate_id"] != "C1A_CAND_0006":
        raise _failure(
            ArtifactFreezeFailureCode.ARTIFACT_SCHEMA_MISMATCH,
            "candidate_id",
        )
    if values["verification_depth"] not in _VERIFICATION_DEPTHS:
        raise _failure(
            ArtifactFreezeFailureCode.INVALID_VERIFICATION_DEPTH,
            "verification_depth",
        )
    if any(values[field] for field in _CONTROLLER_DERIVED_FIELDS):
        raise _failure(
            ArtifactFreezeFailureCode.INVALID_FREEZE_METADATA,
            "controller_derived_fields_must_be_blank",
        )
    if (
        _DATE.fullmatch(command.expected_freeze_date) is None
    ):
        raise _failure(
            ArtifactFreezeFailureCode.INVALID_FREEZE_METADATA,
            "freeze_date",
        )
    if (
        _TIME.fullmatch(command.expected_freeze_time) is None
    ):
        raise _failure(
            ArtifactFreezeFailureCode.INVALID_FREEZE_METADATA,
            "freeze_time",
        )
    if (
        command.expected_freeze_timezone != "Asia/Singapore"
    ):
        raise _failure(
            ArtifactFreezeFailureCode.INVALID_FREEZE_METADATA,
            "freeze_timezone",
        )
    if (
        not command.expected_freeze_access_log_sequence.isdigit()
    ):
        raise _failure(
            ArtifactFreezeFailureCode.INVALID_FREEZE_METADATA,
            "freeze_access_log_sequence",
        )
    prohibited_fields = (
        "anchor_comparison",
        "qualification",
        "admission",
        "seal",
        "snapshot",
        "lifecycle_transition",
    )
    lower_observation_values = "\n".join(value for _, value in observation).lower()
    if any(term in lower_observation_values for term in prohibited_fields):
        raise _failure(
            ArtifactFreezeFailureCode.PROHIBITED_CONCLUSION,
            "observation_values",
        )

    controller_values = {
        "review_result_frozen": "true",
        "freeze_date": command.expected_freeze_date,
        "freeze_time": command.expected_freeze_time,
        "freeze_timezone": command.expected_freeze_timezone,
        "freeze_access_log_sequence": (
            command.expected_freeze_access_log_sequence
        ),
        "canonical_sha256": "",
        "raw_sha256": "",
        "normalized_self_sha256": "0" * 64,
    }
    provisional_observation = tuple(
        (key, controller_values.get(key, value))
        for key, value in observation
    )
    control_bytes = (
        "\n".join(f"{key}={value}" for key, value in control) + "\n"
    ).encode("utf-8")
    provisional_text = _replace_observation_block(
        reviewer_output_text,
        provisional_observation,
    )
    normalized_bytes = provisional_text.encode("utf-8")
    normalized_sha256 = sha256_bytes(normalized_bytes)
    finalized_observation = tuple(
        (
            key,
            normalized_sha256 if key == "normalized_self_sha256" else value,
        )
        for key, value in provisional_observation
    )
    observation_bytes = (
        "\n".join(f"{key}={value}" for key, value in finalized_observation)
        + "\n"
    ).encode("utf-8")
    canonical_bytes = observation_bytes + control_bytes
    final_text = _replace_observation_block(
        reviewer_output_text,
        finalized_observation,
    )
    artifact_bytes = final_text.encode("utf-8")
    if sha256_bytes(normalized_bytes) != normalized_sha256:
        raise _failure(
            ArtifactFreezeFailureCode.INVALID_FREEZE_METADATA,
            "normalized_self_sha256",
        )
    return canonical_bytes, artifact_bytes, normalized_bytes


def _replace_observation_block(
    text: str,
    observation: tuple[tuple[str, str], ...],
) -> str:
    start = text.index(_OBSERVATION_BEGIN)
    end = text.index(_OBSERVATION_END, start) + len(_OBSERVATION_END)
    rendered = (
        f"{_OBSERVATION_BEGIN}\n"
        "```text\n"
        + "\n".join(f"{key}={value}" for key, value in observation)
        + "\n```\n"
        f"{_OBSERVATION_END}"
    )
    return text[:start] + rendered + text[end:]


def _read_all_fd(fd: int) -> bytes:
    chunks: list[bytes] = []
    while True:
        chunk = os.read(fd, 1024 * 1024)
        if not chunk:
            break
        chunks.append(chunk)
    return b"".join(chunks)


def _write_all(fd: int, payload: bytes) -> None:
    offset = 0
    while offset < len(payload):
        try:
            written = os.write(fd, payload[offset:])
        except OSError as exc:
            raise _failure(
                ArtifactFreezeFailureCode.TEMP_WRITE_FAILED,
                "os.write",
            ) from exc
        if written <= 0:
            raise _failure(
                ArtifactFreezeFailureCode.TEMP_WRITE_FAILED,
                "os.write",
            )
        offset += written


class OneShotArtifactFreezer:
    __slots__ = ("_used",)

    def __init__(self) -> None:
        self._used = False

    def freeze_once(
        self,
        command: ArtifactFreezeCommand,
    ) -> ArtifactFreezeReceipt:
        if self._used:
            raise _failure(
                ArtifactFreezeFailureCode.ALREADY_USED,
                "freezer",
            )
        self._used = True
        if (
            type(command.expected_submission_count) is not int
            or command.expected_submission_count != 1
        ):
            raise _failure(
                ArtifactFreezeFailureCode.DUPLICATE_SUBMISSION,
                "expected_submission_count",
            )
        if (
            type(command.fixed_final_filename) is not str
            or command.fixed_final_filename != FIXED_FINAL_FILENAME
        ):
            raise _failure(
                ArtifactFreezeFailureCode.INVALID_FILENAME,
                "fixed_final_filename",
            )
        if (
            "/" in command.fixed_final_filename
            or "\x00" in command.fixed_final_filename
        ):
            raise _failure(
                ArtifactFreezeFailureCode.INVALID_FILENAME,
                "fixed_final_filename",
            )
        if (
            type(command.temporary_nonce) is not str
            or _NONCE.fullmatch(command.temporary_nonce) is None
        ):
            raise _failure(
                ArtifactFreezeFailureCode.INVALID_NONCE,
                "temporary_nonce",
            )
        for field, value in (
            ("expected_freeze_date", command.expected_freeze_date),
            ("expected_freeze_time", command.expected_freeze_time),
            ("expected_freeze_timezone", command.expected_freeze_timezone),
            (
                "expected_freeze_access_log_sequence",
                command.expected_freeze_access_log_sequence,
            ),
        ):
            if type(value) is not str:
                raise _failure(
                    ArtifactFreezeFailureCode.INVALID_FREEZE_METADATA,
                    field,
                )
            require_nfc(value, field=field)
        if (
            type(command.output_directory_fd) is not int
            or command.output_directory_fd < 0
        ):
            raise _failure(
                ArtifactFreezeFailureCode.INVALID_DIRECTORY,
                "output_directory_fd",
            )
        temporary_filename = f".route_a_artifact.tmp.{command.temporary_nonce}"
        try:
            directory_stat = os.fstat(command.output_directory_fd)
        except OSError as exc:
            raise _failure(
                ArtifactFreezeFailureCode.INVALID_DIRECTORY,
                "output_directory_fd",
            ) from exc
        if not stat.S_ISDIR(directory_stat.st_mode):
            raise _failure(
                ArtifactFreezeFailureCode.INVALID_DIRECTORY,
                "output_directory_fd",
            )

        try:
            fcntl.flock(
                command.output_directory_fd,
                fcntl.LOCK_EX | fcntl.LOCK_NB,
            )
        except OSError as exc:
            raise _failure(
                ArtifactFreezeFailureCode.INVALID_DIRECTORY,
                "directory_lock",
            ) from exc
        try:
            if os.listdir(command.output_directory_fd):
                raise _failure(
                    ArtifactFreezeFailureCode.DIRECTORY_NOT_EMPTY,
                    "output_directory",
                )
            canonical_bytes, raw_bytes, normalized_bytes = _validate_artifact(
                command
            )
            canonical_sha256 = sha256_bytes(canonical_bytes)
            raw_sha256 = sha256_bytes(raw_bytes)
            normalized_sha256 = sha256_bytes(normalized_bytes)

            flags = (
                os.O_WRONLY
                | os.O_CREAT
                | os.O_EXCL
                | _required_nofollow()
            )
            try:
                temp_fd = os.open(
                    temporary_filename,
                    flags,
                    0o600,
                    dir_fd=command.output_directory_fd,
                )
            except OSError as exc:
                raise _failure(
                    ArtifactFreezeFailureCode.TEMP_CREATE_FAILED,
                    "temporary_file",
                ) from exc
            try:
                temporary_stat = os.fstat(temp_fd)
                if (
                    not stat.S_ISREG(temporary_stat.st_mode)
                    or temporary_stat.st_nlink != 1
                ):
                    raise _failure(
                        ArtifactFreezeFailureCode.TEMP_CREATE_FAILED,
                        "temporary_identity",
                    )
                _write_all(temp_fd, raw_bytes)
                try:
                    os.fsync(temp_fd)
                except OSError as exc:
                    raise _failure(
                        ArtifactFreezeFailureCode.FSYNC_FAILED,
                        "temporary_file",
                    ) from exc
                try:
                    os.fchmod(temp_fd, 0o444)
                    os.fsync(temp_fd)
                except OSError as exc:
                    raise _failure(
                        ArtifactFreezeFailureCode.MODE_FREEZE_FAILED,
                        "temporary_file",
                    ) from exc
                temporary_stat = os.fstat(temp_fd)
            finally:
                os.close(temp_fd)

            try:
                os.stat(
                    command.fixed_final_filename,
                    dir_fd=command.output_directory_fd,
                    follow_symlinks=False,
                )
            except FileNotFoundError:
                pass
            else:
                raise _failure(
                    ArtifactFreezeFailureCode.DUPLICATE_SUBMISSION,
                    "final_file",
                )
            try:
                os.rename(
                    temporary_filename,
                    command.fixed_final_filename,
                    src_dir_fd=command.output_directory_fd,
                    dst_dir_fd=command.output_directory_fd,
                )
            except OSError as exc:
                raise _failure(
                    ArtifactFreezeFailureCode.ATOMIC_RENAME_FAILED,
                    "rename",
                ) from exc
            try:
                os.fsync(command.output_directory_fd)
            except OSError as exc:
                raise _failure(
                    ArtifactFreezeFailureCode.FSYNC_FAILED,
                    "output_directory",
                ) from exc

            try:
                final_fd = os.open(
                    command.fixed_final_filename,
                    os.O_RDONLY | _required_nofollow(),
                    dir_fd=command.output_directory_fd,
                )
            except OSError as exc:
                raise _failure(
                    ArtifactFreezeFailureCode.POST_FREEZE_MISMATCH,
                    "final_file",
                ) from exc
            try:
                final_stat = os.fstat(final_fd)
                final_bytes = _read_all_fd(final_fd)
            finally:
                os.close(final_fd)
            final_observation, final_control = _artifact_blocks(final_bytes)
            final_canonical_bytes = (
                "\n".join(
                    f"{key}={value}" for key, value in final_observation
                )
                + "\n"
                + "\n".join(
                    f"{key}={value}" for key, value in final_control
                )
                + "\n"
            ).encode("utf-8")
            normalized_identity = (
                f"normalized_self_sha256={normalized_sha256}".encode("ascii")
            )
            zero_identity = (
                b"normalized_self_sha256=" + (b"0" * 64)
            )
            if final_bytes.count(normalized_identity) != 1:
                raise _failure(
                    ArtifactFreezeFailureCode.POST_FREEZE_MISMATCH,
                    "normalized_self_identity",
                )
            post_freeze_normalized = final_bytes.replace(
                normalized_identity,
                zero_identity,
                1,
            )
            if (
                final_stat.st_ino != temporary_stat.st_ino
                or stat.S_IMODE(final_stat.st_mode) != 0o444
                or final_stat.st_nlink != 1
                or final_bytes != raw_bytes
                or sha256_bytes(final_bytes) != raw_sha256
                or final_canonical_bytes != canonical_bytes
                or sha256_bytes(final_canonical_bytes) != canonical_sha256
                or post_freeze_normalized != normalized_bytes
                or sha256_bytes(post_freeze_normalized)
                != normalized_sha256
            ):
                raise _failure(
                    ArtifactFreezeFailureCode.POST_FREEZE_MISMATCH,
                    "final_file",
                )
            return ArtifactFreezeReceipt(
                schema_id=SCHEMA_VERSION,
                submission_count=1,
                temporary_filename=temporary_filename,
                final_filename=command.fixed_final_filename,
                temporary_inode=temporary_stat.st_ino,
                final_inode=final_stat.st_ino,
                canonical_sha256=canonical_sha256,
                raw_sha256=raw_sha256,
                normalized_sha256=normalized_sha256,
                final_size=len(final_bytes),
                final_mode=stat.S_IMODE(final_stat.st_mode),
                rename_complete=True,
                file_fsync_complete=True,
                directory_fsync_complete=True,
                post_freeze_hash_gate=True,
            )
        finally:
            try:
                fcntl.flock(command.output_directory_fd, fcntl.LOCK_UN)
            except OSError:
                pass


PUBLIC_INPUT_TYPE = ArtifactFreezeCommand
PUBLIC_OUTPUT_TYPE = ArtifactFreezeReceipt
TYPED_FAILURE_ENUM = ArtifactFreezeFailureCode
