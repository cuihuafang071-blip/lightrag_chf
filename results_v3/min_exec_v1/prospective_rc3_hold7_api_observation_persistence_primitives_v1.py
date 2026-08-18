"""Forward-only persistence primitives for the bounded RC3 hold7 observation.

This module intentionally has no import-time I/O, CLI, project import, dynamic
import, provider configuration, network path, or execution entry point.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import stat
import threading
from dataclasses import dataclass, fields
from enum import Enum
from pathlib import Path
from typing import Any, Awaitable, Callable, Protocol


OBSERVATION_STAGE = "bounded_prospective_RC3_hold7_API_observation_v1"
PERSISTENCE_EVENT_SCHEMA_VERSION = "prospective_rc3_persistence_event_v1"
POST_CONTROLLER_RECORD_SCHEMA_VERSION = "prospective_rc3_post_controller_record_v1"
SNAPSHOT_SCHEMA_VERSION = "evidence_question_result_snapshot_v1"
SOURCE_MAP_VERSION = "evidence_question_result_source_map_v1"
FROZEN_HOLD7_SAMPLE_IDS = (
    "P30_NEW_01",
    "QV3_006",
    "P30_NEW_04",
    "QV3_013",
    "P30_NEW_03",
    "QV3_019",
    "P30_NEW_05",
)
FROZEN_HOLD7_ORDER_SHA256 = (
    "4a42190803d70e224075f4d48364dd6482a0967613d9c158fff44c68e809197d"
)
PROVIDER_ATTEMPT_BUDGET = 7
RUN_DIRECTORY_PREFIX = "prospective_RC3_hook_instrumented_v1_hold7_API_observation_"
IMMUTABLE_TEMP_SUFFIX = ".tmp"

_CONTROLLING_INTERFACE_DESIGN_SHA256 = (
    "57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e"
)
_RUN_ID_PATTERN = re.compile(r"[a-z0-9][a-z0-9_]{0,127}\Z", re.ASCII)
_SHA256_PATTERN = re.compile(r"[0-9a-f]{64}\Z", re.ASCII)


class ProviderEventState(str, Enum):
    UNSTARTED = "unstarted"
    INTENT = "intent"
    INVOKING = "invoking"
    RETURNED_RAW = "returned_raw"
    FAILED = "failed"
    UNKNOWN = "unknown"


class SinkCommitState(str, Enum):
    TEMP_WRITTEN = "temp_written"
    FINAL_LINK_PUBLISHED = "final_link_published"
    PARENT_FSYNC_CONFIRMED = "parent_fsync_confirmed"
    CALLBACK_ACKNOWLEDGED = "callback_acknowledged"


class ProviderTerminalCode(str, Enum):
    DEFINITIVE_FAILURE = "provider_definitive_failure"
    TIMEOUT_UNKNOWN = "provider_timeout_unknown"
    CANCELLATION_UNKNOWN = "provider_cancellation_unknown"
    CONNECTION_UNKNOWN = "provider_connection_unknown"
    ACKNOWLEDGEMENT_UNKNOWN = "provider_acknowledgement_unknown"
    UNCLASSIFIED_UNKNOWN = "provider_unclassified_unknown"


class FailurePhase(str, Enum):
    PREFLIGHT = "preflight"
    RUN_DIRECTORY_CREATION = "run_directory_creation"
    INTENT_PUBLICATION = "intent_publication"
    INVOKING_PUBLICATION = "invoking_publication"
    PROVIDER_FAILED = "provider_failed"
    PROVIDER_UNKNOWN = "provider_unknown"
    RAW_TEMP_WRITE = "raw_temp_write"
    RAW_FINAL_LINK = "raw_final_link"
    RAW_PARENT_FSYNC = "raw_parent_fsync"
    RAW_CALLBACK_RETURN = "raw_callback_return"
    CONTROLLER_OR_ANSWER_PROCESSING = "controller_or_answer_processing"
    SNAPSHOT_SERIALIZATION = "snapshot_serialization"
    POST_CONTROLLER_BINDING = "post_controller_binding"
    SINK_TEMP_WRITE = "sink_temp_write"
    SINK_FINAL_LINK = "sink_final_link"
    SINK_PARENT_FSYNC = "sink_parent_fsync"
    SINK_CALLBACK_ACK = "sink_callback_ack"
    RUNNER_FINAL_WRITE = "runner_final_write"
    RUNNER_FINAL_DURABILITY = "runner_final_durability"
    OPERATION_COUNT_VALIDATION = "operation_count_validation"
    TERMINAL_MANIFEST_WRITE = "terminal_manifest_write"
    COMPLETION_MANIFEST_WRITE = "completion_manifest_write"


class PersistenceErrorCode(str, Enum):
    INVALID_BASE_DIRECTORY = "invalid_base_directory"
    INVALID_FROZEN_RUN_ID = "invalid_frozen_run_id"
    INVALID_STAGE = "invalid_stage"
    INVALID_IDENTITY_HASH = "invalid_identity_hash"
    RUN_DIRECTORY_NOT_FRESH = "run_directory_not_fresh"
    RUN_DIRECTORY_MISSING = "run_directory_missing"
    RUN_DIRECTORY_SYMLINK = "run_directory_symlink"
    RUN_DIRECTORY_IDENTITY_CHANGED = "run_directory_identity_changed"
    ARTIFACT_FINAL_EXISTS = "artifact_final_exists"
    ARTIFACT_TEMP_EXISTS = "artifact_temp_exists"
    ARTIFACT_SYMLINK = "artifact_symlink"
    SAMPLE_IDENTITY_INVALID = "sample_identity_invalid"
    SEQUENCE_OUT_OF_ORDER = "sequence_out_of_order"
    REQUEST_FINGERPRINT_INVALID = "request_fingerprint_invalid"
    PROVIDER_STATE_CONFLICT = "provider_state_conflict"
    PROVIDER_CLASSIFICATION_INVALID = "provider_classification_invalid"
    PROVIDER_RETURN_INVALID = "provider_return_invalid"
    CANONICAL_SERIALIZATION_FAILED = "canonical_serialization_failed"
    TEMP_CREATE_FAILED = "temp_create_failed"
    TEMP_WRITE_FAILED = "temp_write_failed"
    TEMP_FSYNC_FAILED = "temp_fsync_failed"
    FINAL_LINK_FAILED = "final_link_failed"
    FINAL_LINK_COLLISION = "final_link_collision"
    PARENT_FSYNC_FAILED = "parent_fsync_failed"
    TEMP_CLEANUP_FAILED = "temp_cleanup_failed"
    CLEANUP_PARENT_FSYNC_FAILED = "cleanup_parent_fsync_failed"
    RAW_BINDING_MISSING = "raw_binding_missing"
    RAW_BINDING_DUPLICATE = "raw_binding_duplicate"
    RAW_BINDING_CONSUMED = "raw_binding_consumed"
    RAW_EVENT_HASH_MISMATCH = "raw_event_hash_mismatch"
    RAW_ANSWER_HASH_MISMATCH = "raw_answer_hash_mismatch"
    SNAPSHOT_SHA_INVALID = "snapshot_sha_invalid"
    SNAPSHOT_SHA_MISMATCH = "snapshot_sha_mismatch"
    SNAPSHOT_UTF8_INVALID = "snapshot_utf8_invalid"
    SNAPSHOT_JSON_INVALID = "snapshot_json_invalid"
    SNAPSHOT_SCHEMA_MISMATCH = "snapshot_schema_mismatch"
    SNAPSHOT_SOURCE_MAP_MISMATCH = "snapshot_source_map_mismatch"
    SNAPSHOT_SAMPLE_MISMATCH = "snapshot_sample_mismatch"
    SINK_STATE_CONFLICT = "sink_state_conflict"
    POST_CONTROLLER_COMMIT_UNKNOWN = "post_controller_commit_unknown"
    DEFERRED_ACTIVATION_CONCURRENT = "deferred_activation_concurrent"
    DEFERRED_OWNER_FAILED = "deferred_owner_failed"
    SINK_BEFORE_ACTIVATION = "sink_before_activation"


class DeferredActivationState(str, Enum):
    UNACTIVATED = "unactivated"
    ACTIVE = "active"
    FAILED = "failed"


class PersistencePrimitiveError(RuntimeError):
    def __init__(
        self,
        *,
        code: PersistenceErrorCode,
        phase: FailurePhase,
        commit_state: SinkCommitState | None = None,
    ) -> None:
        self._code = code
        self._phase = phase
        self._commit_state = commit_state
        super().__init__(code.value)

    @property
    def code(self) -> PersistenceErrorCode:
        return self._code

    @property
    def phase(self) -> FailurePhase:
        return self._phase

    @property
    def commit_state(self) -> SinkCommitState | None:
        return self._commit_state


class PersistenceIdentityError(PersistencePrimitiveError):
    pass


class PersistenceFreshnessError(PersistencePrimitiveError):
    pass


class PersistenceOrderError(PersistencePrimitiveError):
    pass


class PersistenceStateConflictError(PersistencePrimitiveError):
    pass


class PersistenceHashMismatchError(PersistencePrimitiveError):
    pass


class PersistenceBindingError(PersistencePrimitiveError):
    pass


class PersistenceSerializationError(PersistencePrimitiveError):
    pass


class PersistencePublicationError(PersistencePrimitiveError):
    pass


class PersistenceCommitUnknownError(PersistencePrimitiveError):
    pass


def _is_lower_sha256(value: object) -> bool:
    return type(value) is str and _SHA256_PATTERN.fullmatch(value) is not None


@dataclass(frozen=True, slots=True)
class FrozenSampleIdentity:
    sequence: int
    sample_id: str

    def __post_init__(self) -> None:
        if (
            type(self.sequence) is not int
            or type(self.sample_id) is not str
            or self.sequence < 1
            or self.sequence > len(FROZEN_HOLD7_SAMPLE_IDS)
            or self.sample_id != FROZEN_HOLD7_SAMPLE_IDS[self.sequence - 1]
        ):
            raise PersistenceOrderError(
                code=PersistenceErrorCode.SAMPLE_IDENTITY_INVALID,
                phase=FailurePhase.PREFLIGHT,
            )


@dataclass(frozen=True, slots=True)
class SampleRequestIdentity:
    sample: FrozenSampleIdentity
    request_fingerprint: str

    def __post_init__(self) -> None:
        if type(self.sample) is not FrozenSampleIdentity:
            raise PersistenceOrderError(
                code=PersistenceErrorCode.SAMPLE_IDENTITY_INVALID,
                phase=FailurePhase.PREFLIGHT,
            )
        if not _is_lower_sha256(self.request_fingerprint):
            raise PersistenceIdentityError(
                code=PersistenceErrorCode.REQUEST_FINGERPRINT_INVALID,
                phase=FailurePhase.PREFLIGHT,
            )


@dataclass(frozen=True, slots=True)
class Hold7RunLayout:
    base_directory: Path
    frozen_run_id: str
    run_directory: Path
    events_directory: Path
    run_opened_path: Path
    pre_provider_stop_receipt_path: Path


@dataclass(frozen=True, slots=True)
class FreshRunDirectoryClaim:
    layout: Hold7RunLayout
    base_directory_device: int
    base_directory_inode: int


@dataclass(frozen=True, slots=True)
class ApprovedIdentityHashes:
    runner_sha256: str
    architecture_design_sha256: str
    implementation_plan_sha256: str
    runner_static_review_sha256: str
    failed_implementation_note_sha256: str
    interface_design_sha256: str
    persistence_module_sha256: str
    harness_sha256: str
    invocation_manifest_sha256: str
    hold7_input_sha256: str
    controller_sha256: str
    taxonomy_sha256: str
    evaluation_sha256: str
    protocol_sha256: str
    provider_wrapper_sha256: str

    def __post_init__(self) -> None:
        for field in fields(self):
            if not _is_lower_sha256(getattr(self, field.name)):
                raise PersistenceIdentityError(
                    code=PersistenceErrorCode.INVALID_IDENTITY_HASH,
                    phase=FailurePhase.PREFLIGHT,
                )
        if self.interface_design_sha256 != _CONTROLLING_INTERFACE_DESIGN_SHA256:
            raise PersistenceIdentityError(
                code=PersistenceErrorCode.INVALID_IDENTITY_HASH,
                phase=FailurePhase.PREFLIGHT,
            )


@dataclass(frozen=True, slots=True)
class ProviderFailureDisposition:
    state: ProviderEventState
    code: ProviderTerminalCode

    def __post_init__(self) -> None:
        valid = (
            self.state is ProviderEventState.FAILED
            and self.code is ProviderTerminalCode.DEFINITIVE_FAILURE
        ) or (
            self.state is ProviderEventState.UNKNOWN
            and self.code is not ProviderTerminalCode.DEFINITIVE_FAILURE
        )
        if not valid:
            raise PersistenceStateConflictError(
                code=PersistenceErrorCode.PROVIDER_CLASSIFICATION_INVALID,
                phase=FailurePhase.PROVIDER_UNKNOWN,
            )


@dataclass(frozen=True, slots=True)
class SampleLifecycleView:
    identity: FrozenSampleIdentity
    provider_state: ProviderEventState
    sink_commit_state: SinkCommitState | None
    callback_acknowledged: bool
    raw_event_sha256: str | None
    record_snapshot_sha256: str | None


@dataclass(frozen=True, slots=True)
class RunLifecycleView:
    activation_state: DeferredActivationState
    owner_failure_code: PersistenceErrorCode | None
    owner_provider_terminal_code: ProviderTerminalCode | None
    owner_failure_phase: FailurePhase | None
    owner_failure_commit_state: SinkCommitState | None
    samples: tuple[SampleLifecycleView, ...]


ProviderInvokeOnce = Callable[[], Awaitable[str]]
ProviderCallEnvelope = Callable[
    [str, int, str, ProviderInvokeOnce],
    Awaitable[str],
]
PostControllerRecordSink = Callable[
    [str, int, bytes, str],
    Awaitable[None],
]


class ProviderExceptionClassifier(Protocol):
    def __call__(
        self,
        exception: BaseException,
        /,
    ) -> ProviderFailureDisposition: ...


@dataclass(frozen=True, slots=True)
class _PublicationPhases:
    temp_write_phase: FailurePhase
    final_link_phase: FailurePhase
    parent_fsync_phase: FailurePhase
    cleanup_phase: FailurePhase


@dataclass(frozen=True, slots=True)
class _PublicationReceipt:
    final_path: Path
    final_sha256: str
    byte_count: int
    commit_state: SinkCommitState


@dataclass(frozen=True, slots=True)
class _RawReturnBinding:
    identity: FrozenSampleIdentity
    request_fingerprint: str
    raw_event_path: Path
    raw_event_sha256: str
    raw_answer_sha256: str
    runner_provider_return_text: str


@dataclass(frozen=True, slots=True)
class _ValidatedSnapshotBinding:
    binding: _RawReturnBinding
    record_snapshot_json: bytes
    record_snapshot_sha256: str


@dataclass(slots=True)
class _MutableSampleState:
    identity: FrozenSampleIdentity
    provider_state: ProviderEventState = ProviderEventState.UNSTARTED
    sink_commit_state: SinkCommitState | None = None
    callback_acknowledged: bool = False
    intent_event_sha256: str | None = None
    invoking_event_sha256: str | None = None
    raw_event_sha256: str | None = None
    record_snapshot_sha256: str | None = None
    request_fingerprint: str | None = None
    raw_binding_consumed: bool = False


@dataclass(slots=True)
class _Hold7PersistenceSession:
    layout: Hold7RunLayout
    stage: str
    approved_identity_hashes: ApprovedIdentityHashes
    samples: dict[int, _MutableSampleState]
    expected_provider_sequence: int = 1


class _DuplicateJsonKeyError(ValueError):
    pass


_SNAPSHOT_RECORD_FIELDS = (
    "record",
    "triples",
    "paths",
    "topic_hints",
    "v3_2_gate_context",
    "v3_2_gate_status",
    "v3_2_primary_evidence_hit",
    "v3_2_semantic_fail_count",
    "v3_2_manual_scoring_ready",
    "v3_2_hard_narrowing_removed_ids",
    "v3_2_direct_prompt_evidence_ids",
    "v3_2_blocked_ids_present_in_prompt",
    "p30_new_05_minimal_fix_applied",
    "p30_new_05_filtered_or_demoted_ids",
    "p30_new_05_fix_reason",
    "raw_top_triples",
    "raw_top_paths",
    "reranked_top_triples",
    "reranked_top_paths",
    "min_rerank_score",
    "evidence_traceability_gate_applied",
    "prompt",
    "answer",
    "citation_constraint_version",
    "raw_citation_constraint_audit",
    "alias_map",
    "raw_alias_answer",
    "detected_aliases",
    "valid_aliases",
    "invalid_aliases",
    "malformed_aliases",
    "direct_global_ids_detected",
    "canonical_citations",
    "canonical_answer",
    "rendered_answer",
    "citation_constraint_status",
    "citation_constraint_blocking",
    "citation_constraint_failure_reasons",
    "citation_format_recoverability_audit_version",
    "citation_format_recoverability_status",
    "citation_format_recoverability_edits",
    "recoverable_citation_validation_answer",
    "recoverable_surface_citation_status",
    "recoverable_surface_citation_failure_reasons",
    "prompt_global_id_leakage_detected",
    "prompt_global_id_leakage_terms",
    "citation_retry_effective_enabled",
    "citation_retry_disabled_reason",
    "retry_on_invalid_ids",
    "max_id_retry",
    "initial_answer",
    "initial_evidence_check",
    "retry_attempts",
    "final_answer",
    "final_evidence_check",
    "id_retry_status",
    "non_evidence_risks",
    "evidence_check",
    "skeleton_template_audit",
    "v3_4_skeleton_template_audit",
    "canonicalization_audit",
    "v3_3_boundary_canonicalization_audit",
    "method_controller_audit",
    "elapsed_seconds",
    "dry_run",
    "rc1_generation_audit",
)


__all__ = (
    "OBSERVATION_STAGE",
    "PERSISTENCE_EVENT_SCHEMA_VERSION",
    "POST_CONTROLLER_RECORD_SCHEMA_VERSION",
    "SNAPSHOT_SCHEMA_VERSION",
    "SOURCE_MAP_VERSION",
    "FROZEN_HOLD7_SAMPLE_IDS",
    "FROZEN_HOLD7_ORDER_SHA256",
    "PROVIDER_ATTEMPT_BUDGET",
    "RUN_DIRECTORY_PREFIX",
    "IMMUTABLE_TEMP_SUFFIX",
    "ProviderEventState",
    "SinkCommitState",
    "ProviderTerminalCode",
    "FailurePhase",
    "PersistenceErrorCode",
    "DeferredActivationState",
    "FrozenSampleIdentity",
    "SampleRequestIdentity",
    "Hold7RunLayout",
    "FreshRunDirectoryClaim",
    "ApprovedIdentityHashes",
    "ProviderFailureDisposition",
    "SampleLifecycleView",
    "RunLifecycleView",
    "ProviderInvokeOnce",
    "ProviderCallEnvelope",
    "PostControllerRecordSink",
    "ProviderExceptionClassifier",
    "PersistencePrimitiveError",
    "PersistenceIdentityError",
    "PersistenceFreshnessError",
    "PersistenceOrderError",
    "PersistenceStateConflictError",
    "PersistenceHashMismatchError",
    "PersistenceBindingError",
    "PersistenceSerializationError",
    "PersistencePublicationError",
    "PersistenceCommitUnknownError",
    "DeferredHold7PersistenceCallbacks",
    "hold7_sample_identity",
    "sample_request_identity",
    "plan_fresh_isolated_run_directory",
    "preflight_fresh_isolated_run_directory",
    "create_deferred_persistence_callbacks",
)


def _sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _sha256_utf8_text(
    *,
    text: str,
    code: PersistenceErrorCode,
    phase: FailurePhase,
) -> str:
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise PersistenceSerializationError(code=code, phase=phase) from exc
    return _sha256_bytes(encoded)


def _sha256_utf8_binding_text(
    *,
    text: str,
    code: PersistenceErrorCode,
    phase: FailurePhase,
) -> str:
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise PersistenceHashMismatchError(code=code, phase=phase) from exc
    return _sha256_bytes(encoded)


def _identity_hashes_object(value: ApprovedIdentityHashes) -> dict[str, str]:
    return {field.name: getattr(value, field.name) for field in fields(value)}


def _validate_json_value(value: object) -> None:
    if value is None:
        return
    if type(value) in (str, bool, int):
        return
    if type(value) is float:
        if math.isfinite(value):
            return
        raise TypeError("nonfinite_float")
    if type(value) is list:
        for item in value:
            _validate_json_value(item)
        return
    if type(value) is dict:
        for key, item in value.items():
            if type(key) is not str:
                raise TypeError("non_string_key")
            _validate_json_value(item)
        return
    raise TypeError("unsupported_json_value")


def _canonical_json_bytes(*, value: object) -> bytes:
    try:
        _validate_json_value(value)
        return json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError, UnicodeError) as exc:
        raise PersistenceSerializationError(
            code=PersistenceErrorCode.CANONICAL_SERIALIZATION_FAILED,
            phase=FailurePhase.PREFLIGHT,
        ) from exc


def _event_bytes(
    *,
    payload_without_event_payload_sha256: dict[str, object],
    phase: FailurePhase,
) -> bytes:
    if (
        type(payload_without_event_payload_sha256) is not dict
        or "event_payload_sha256" in payload_without_event_payload_sha256
    ):
        raise PersistenceSerializationError(
            code=PersistenceErrorCode.CANONICAL_SERIALIZATION_FAILED,
            phase=phase,
        )
    try:
        payload_bytes = _canonical_json_bytes(
            value=payload_without_event_payload_sha256
        )
        final_payload = dict(payload_without_event_payload_sha256)
        final_payload["event_payload_sha256"] = _sha256_bytes(payload_bytes)
        return _canonical_json_bytes(value=final_payload)
    except PersistenceSerializationError as exc:
        raise PersistenceSerializationError(
            code=exc.code,
            phase=phase,
        ) from exc


def _json_object_with_raw_value_bytes(
    *,
    values: dict[str, object],
    raw_key: str,
    raw_value_bytes: bytes,
    phase: FailurePhase,
) -> bytes:
    if (
        type(values) is not dict
        or type(raw_key) is not str
        or raw_key in values
        or type(raw_value_bytes) is not bytes
    ):
        raise PersistenceSerializationError(
            code=PersistenceErrorCode.CANONICAL_SERIALIZATION_FAILED,
            phase=phase,
        )
    try:
        for value in values.values():
            _validate_json_value(value)
        keys = sorted((*values.keys(), raw_key))
        parts: list[bytes] = [b"{"]
        for index, key in enumerate(keys):
            if index:
                parts.append(b",")
            parts.append(_canonical_json_bytes(value=key))
            parts.append(b":")
            if key == raw_key:
                parts.append(raw_value_bytes)
            else:
                parts.append(_canonical_json_bytes(value=values[key]))
        parts.append(b"}")
        return b"".join(parts)
    except PersistencePrimitiveError as exc:
        raise PersistenceSerializationError(
            code=PersistenceErrorCode.CANONICAL_SERIALIZATION_FAILED,
            phase=phase,
        ) from exc
    except (TypeError, ValueError, UnicodeError) as exc:
        raise PersistenceSerializationError(
            code=PersistenceErrorCode.CANONICAL_SERIALIZATION_FAILED,
            phase=phase,
        ) from exc


def _pairs_without_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise _DuplicateJsonKeyError(key)
        result[key] = value
    return result


def _reject_json_constant(value: str) -> None:
    raise ValueError(value)


def _decode_json_bytes(
    *,
    payload: bytes,
    utf8_code: PersistenceErrorCode,
    json_code: PersistenceErrorCode,
    phase: FailurePhase,
    error_class: type[PersistencePrimitiveError],
) -> dict[str, Any]:
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise error_class(
            code=utf8_code,
            phase=phase,
        ) from exc
    try:
        value = json.loads(
            text,
            object_pairs_hook=_pairs_without_duplicates,
            parse_constant=_reject_json_constant,
        )
        _validate_json_value(value)
    except (
        json.JSONDecodeError,
        _DuplicateJsonKeyError,
        TypeError,
        ValueError,
    ) as exc:
        raise error_class(
            code=json_code,
            phase=phase,
        ) from exc
    if type(value) is not dict:
        raise error_class(
            code=json_code,
            phase=phase,
        )
    return value


def _lstat_optional(
    path: Path,
    *,
    error: PersistencePrimitiveError,
) -> os.stat_result | None:
    try:
        return os.lstat(path)
    except FileNotFoundError:
        return None
    except OSError as exc:
        raise error from exc


def _require_real_directory(
    *,
    path: Path,
    missing_code: PersistenceErrorCode,
    symlink_code: PersistenceErrorCode,
    phase: FailurePhase,
    missing_error_class: type[PersistencePrimitiveError],
    symlink_error_class: type[PersistencePrimitiveError],
) -> os.stat_result:
    info = _lstat_optional(
        path,
        error=missing_error_class(code=missing_code, phase=phase),
    )
    if info is None:
        raise missing_error_class(code=missing_code, phase=phase)
    if stat.S_ISLNK(info.st_mode):
        raise symlink_error_class(code=symlink_code, phase=phase)
    if not stat.S_ISDIR(info.st_mode):
        raise missing_error_class(code=missing_code, phase=phase)
    return info


def _require_absent(
    *,
    path: Path,
    exists_code: PersistenceErrorCode,
    phase: FailurePhase,
    error_class: type[PersistencePrimitiveError],
) -> None:
    info = _lstat_optional(
        path,
        error=error_class(code=exists_code, phase=phase),
    )
    if info is None:
        return
    if stat.S_ISLNK(info.st_mode):
        raise error_class(
            code=PersistenceErrorCode.ARTIFACT_SYMLINK,
            phase=phase,
        )
    raise error_class(code=exists_code, phase=phase)


def _open_directory_fd(path: Path) -> int:
    flags = os.O_RDONLY
    flags |= getattr(os, "O_DIRECTORY", 0)
    flags |= getattr(os, "O_NOFOLLOW", 0)
    return os.open(path, flags)


def _fsync_directory(path: Path) -> None:
    fd = _open_directory_fd(path)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _hash_file_no_follow(path: Path) -> tuple[str, int, os.stat_result]:
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags)
    digest = hashlib.sha256()
    byte_count = 0
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode):
            raise OSError("not_regular")
        while True:
            chunk = os.read(fd, 1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
            byte_count += len(chunk)
    finally:
        os.close(fd)
    return digest.hexdigest(), byte_count, info


def _publish_immutable_bytes_no_replace(
    *,
    final_path: Path,
    temp_path: Path,
    payload: bytes,
    phases: _PublicationPhases,
) -> _PublicationReceipt:
    if type(phases) is not _PublicationPhases:
        raise PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_CREATE_FAILED,
            phase=FailurePhase.PREFLIGHT,
        )
    if (
        not isinstance(final_path, Path)
        or not isinstance(temp_path, Path)
        or type(payload) is not bytes
        or final_path == temp_path
        or final_path.parent != temp_path.parent
        or temp_path.name != final_path.name + IMMUTABLE_TEMP_SUFFIX
    ):
        raise PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_CREATE_FAILED,
            phase=phases.temp_write_phase,
        )
    parent = final_path.parent
    try:
        _require_real_directory(
            path=parent,
            missing_code=PersistenceErrorCode.TEMP_CREATE_FAILED,
            symlink_code=PersistenceErrorCode.ARTIFACT_SYMLINK,
            phase=phases.temp_write_phase,
            missing_error_class=PersistencePublicationError,
            symlink_error_class=PersistencePublicationError,
        )
        _require_absent(
            path=temp_path,
            exists_code=PersistenceErrorCode.ARTIFACT_TEMP_EXISTS,
            phase=phases.temp_write_phase,
            error_class=PersistencePublicationError,
        )
        _require_absent(
            path=final_path,
            exists_code=PersistenceErrorCode.ARTIFACT_FINAL_EXISTS,
            phase=phases.final_link_phase,
            error_class=PersistencePublicationError,
        )
    except PersistencePrimitiveError:
        raise

    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    flags |= getattr(os, "O_NOFOLLOW", 0)
    fd: int | None = None
    try:
        fd = os.open(temp_path, flags, 0o600)
    except OSError as exc:
        raise PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_CREATE_FAILED,
            phase=phases.temp_write_phase,
        ) from exc

    expected_sha256 = _sha256_bytes(payload)
    temp_info: os.stat_result
    try:
        view = memoryview(payload)
        try:
            while view:
                written = os.write(fd, view)
                if written <= 0:
                    raise OSError("incomplete_write")
                view = view[written:]
        except OSError as exc:
            raise PersistencePublicationError(
                code=PersistenceErrorCode.TEMP_WRITE_FAILED,
                phase=phases.temp_write_phase,
            ) from exc
        try:
            os.fsync(fd)
        except OSError as exc:
            raise PersistencePublicationError(
                code=PersistenceErrorCode.TEMP_FSYNC_FAILED,
                phase=phases.temp_write_phase,
            ) from exc
        try:
            temp_info = os.fstat(fd)
        except OSError as exc:
            raise PersistencePublicationError(
                code=PersistenceErrorCode.TEMP_WRITE_FAILED,
                phase=phases.temp_write_phase,
            ) from exc
        if (
            not stat.S_ISREG(temp_info.st_mode)
            or temp_info.st_size != len(payload)
            or temp_info.st_nlink != 1
        ):
            raise PersistencePublicationError(
                code=PersistenceErrorCode.TEMP_WRITE_FAILED,
                phase=phases.temp_write_phase,
            )
    finally:
        if fd is not None:
            os.close(fd)

    observed_temp = _lstat_optional(
        temp_path,
        error=PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_WRITE_FAILED,
            phase=phases.temp_write_phase,
        ),
    )
    if (
        observed_temp is None
        or stat.S_ISLNK(observed_temp.st_mode)
        or not stat.S_ISREG(observed_temp.st_mode)
        or observed_temp.st_dev != temp_info.st_dev
        or observed_temp.st_ino != temp_info.st_ino
        or observed_temp.st_size != len(payload)
    ):
        raise PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_WRITE_FAILED,
            phase=phases.temp_write_phase,
        )
    try:
        temp_sha256, temp_size, _ = _hash_file_no_follow(temp_path)
    except OSError as exc:
        raise PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_WRITE_FAILED,
            phase=phases.temp_write_phase,
        ) from exc
    if temp_sha256 != expected_sha256 or temp_size != len(payload):
        raise PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_WRITE_FAILED,
            phase=phases.temp_write_phase,
        )

    commit_state = SinkCommitState.TEMP_WRITTEN
    raced_final = _lstat_optional(
        final_path,
        error=PersistencePublicationError(
            code=PersistenceErrorCode.FINAL_LINK_FAILED,
            phase=phases.final_link_phase,
            commit_state=commit_state,
        ),
    )
    if raced_final is not None:
        raise PersistencePublicationError(
            code=(
                PersistenceErrorCode.ARTIFACT_SYMLINK
                if stat.S_ISLNK(raced_final.st_mode)
                else PersistenceErrorCode.FINAL_LINK_COLLISION
            ),
            phase=phases.final_link_phase,
            commit_state=commit_state,
        )
    try:
        os.link(temp_path, final_path, follow_symlinks=False)
    except FileExistsError as exc:
        raise PersistencePublicationError(
            code=PersistenceErrorCode.FINAL_LINK_COLLISION,
            phase=phases.final_link_phase,
            commit_state=commit_state,
        ) from exc
    except OSError as exc:
        raise PersistencePublicationError(
            code=PersistenceErrorCode.FINAL_LINK_FAILED,
            phase=phases.final_link_phase,
            commit_state=commit_state,
        ) from exc

    commit_state = SinkCommitState.FINAL_LINK_PUBLISHED
    final_info = _lstat_optional(
        final_path,
        error=PersistenceCommitUnknownError(
            code=PersistenceErrorCode.FINAL_LINK_FAILED,
            phase=phases.final_link_phase,
            commit_state=commit_state,
        ),
    )
    if (
        final_info is None
        or stat.S_ISLNK(final_info.st_mode)
        or not stat.S_ISREG(final_info.st_mode)
        or final_info.st_dev != temp_info.st_dev
        or final_info.st_ino != temp_info.st_ino
        or final_info.st_size != len(payload)
    ):
        raise PersistenceCommitUnknownError(
            code=PersistenceErrorCode.FINAL_LINK_FAILED,
            phase=phases.final_link_phase,
            commit_state=commit_state,
        )
    try:
        final_sha256, final_size, _ = _hash_file_no_follow(final_path)
    except OSError as exc:
        raise PersistenceCommitUnknownError(
            code=PersistenceErrorCode.FINAL_LINK_FAILED,
            phase=phases.final_link_phase,
            commit_state=commit_state,
        ) from exc
    if final_sha256 != expected_sha256 or final_size != len(payload):
        raise PersistenceCommitUnknownError(
            code=PersistenceErrorCode.FINAL_LINK_FAILED,
            phase=phases.final_link_phase,
            commit_state=commit_state,
        )
    try:
        _fsync_directory(parent)
    except OSError as exc:
        raise PersistenceCommitUnknownError(
            code=PersistenceErrorCode.PARENT_FSYNC_FAILED,
            phase=phases.parent_fsync_phase,
            commit_state=commit_state,
        ) from exc
    commit_state = SinkCommitState.PARENT_FSYNC_CONFIRMED

    cleanup_info = _lstat_optional(
        temp_path,
        error=PersistenceCommitUnknownError(
            code=PersistenceErrorCode.TEMP_CLEANUP_FAILED,
            phase=phases.cleanup_phase,
            commit_state=commit_state,
        ),
    )
    if (
        cleanup_info is None
        or stat.S_ISLNK(cleanup_info.st_mode)
        or cleanup_info.st_dev != temp_info.st_dev
        or cleanup_info.st_ino != temp_info.st_ino
    ):
        raise PersistenceCommitUnknownError(
            code=PersistenceErrorCode.TEMP_CLEANUP_FAILED,
            phase=phases.cleanup_phase,
            commit_state=commit_state,
        )
    try:
        os.unlink(temp_path)
    except OSError as exc:
        raise PersistenceCommitUnknownError(
            code=PersistenceErrorCode.TEMP_CLEANUP_FAILED,
            phase=phases.cleanup_phase,
            commit_state=commit_state,
        ) from exc
    try:
        _fsync_directory(parent)
    except OSError as exc:
        raise PersistenceCommitUnknownError(
            code=PersistenceErrorCode.CLEANUP_PARENT_FSYNC_FAILED,
            phase=phases.cleanup_phase,
            commit_state=commit_state,
        ) from exc
    return _PublicationReceipt(
        final_path=final_path,
        final_sha256=expected_sha256,
        byte_count=len(payload),
        commit_state=SinkCommitState.PARENT_FSYNC_CONFIRMED,
    )


def hold7_sample_identity(
    *,
    sequence: int,
    sample_id: str,
) -> FrozenSampleIdentity:
    return FrozenSampleIdentity(sequence=sequence, sample_id=sample_id)


def sample_request_identity(
    *,
    sequence: int,
    sample_id: str,
    request_fingerprint: str,
) -> SampleRequestIdentity:
    return SampleRequestIdentity(
        sample=hold7_sample_identity(sequence=sequence, sample_id=sample_id),
        request_fingerprint=request_fingerprint,
    )


def plan_fresh_isolated_run_directory(
    *,
    base_directory: Path,
    frozen_run_id: str,
) -> Hold7RunLayout:
    if not isinstance(base_directory, Path) or not base_directory.is_absolute():
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.INVALID_BASE_DIRECTORY,
            phase=FailurePhase.PREFLIGHT,
        )
    if ".." in base_directory.parts:
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.INVALID_BASE_DIRECTORY,
            phase=FailurePhase.PREFLIGHT,
        )
    if type(frozen_run_id) is not str or _RUN_ID_PATTERN.fullmatch(frozen_run_id) is None:
        raise PersistenceIdentityError(
            code=PersistenceErrorCode.INVALID_FROZEN_RUN_ID,
            phase=FailurePhase.PREFLIGHT,
        )
    run_directory = base_directory / (RUN_DIRECTORY_PREFIX + frozen_run_id)
    receipt_name = (
        "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
        "API_observation_v1_"
        + frozen_run_id
        + "_pre_provider_stop_receipt.json"
    )
    return Hold7RunLayout(
        base_directory=base_directory,
        frozen_run_id=frozen_run_id,
        run_directory=run_directory,
        events_directory=run_directory / "events",
        run_opened_path=run_directory / "run_opened.json",
        pre_provider_stop_receipt_path=base_directory / receipt_name,
    )


def _require_exact_layout(layout: Hold7RunLayout) -> Hold7RunLayout:
    if type(layout) is not Hold7RunLayout:
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.INVALID_BASE_DIRECTORY,
            phase=FailurePhase.PREFLIGHT,
        )
    expected = plan_fresh_isolated_run_directory(
        base_directory=layout.base_directory,
        frozen_run_id=layout.frozen_run_id,
    )
    if layout != expected:
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.INVALID_BASE_DIRECTORY,
            phase=FailurePhase.PREFLIGHT,
        )
    return expected


def preflight_fresh_isolated_run_directory(
    *,
    layout: Hold7RunLayout,
) -> FreshRunDirectoryClaim:
    exact = _require_exact_layout(layout)
    base_info = _require_real_directory(
        path=exact.base_directory,
        missing_code=PersistenceErrorCode.INVALID_BASE_DIRECTORY,
        symlink_code=PersistenceErrorCode.ARTIFACT_SYMLINK,
        phase=FailurePhase.PREFLIGHT,
        missing_error_class=PersistenceFreshnessError,
        symlink_error_class=PersistenceFreshnessError,
    )
    _require_absent(
        path=exact.run_directory,
        exists_code=PersistenceErrorCode.RUN_DIRECTORY_NOT_FRESH,
        phase=FailurePhase.PREFLIGHT,
        error_class=PersistenceFreshnessError,
    )
    _require_absent(
        path=exact.pre_provider_stop_receipt_path,
        exists_code=PersistenceErrorCode.ARTIFACT_FINAL_EXISTS,
        phase=FailurePhase.PREFLIGHT,
        error_class=PersistenceFreshnessError,
    )
    return FreshRunDirectoryClaim(
        layout=exact,
        base_directory_device=base_info.st_dev,
        base_directory_inode=base_info.st_ino,
    )


_RUN_OPENED_PHASES = _PublicationPhases(
    temp_write_phase=FailurePhase.RUN_DIRECTORY_CREATION,
    final_link_phase=FailurePhase.RUN_DIRECTORY_CREATION,
    parent_fsync_phase=FailurePhase.RUN_DIRECTORY_CREATION,
    cleanup_phase=FailurePhase.RUN_DIRECTORY_CREATION,
)
_INTENT_PHASES = _PublicationPhases(
    temp_write_phase=FailurePhase.INTENT_PUBLICATION,
    final_link_phase=FailurePhase.INTENT_PUBLICATION,
    parent_fsync_phase=FailurePhase.INTENT_PUBLICATION,
    cleanup_phase=FailurePhase.INTENT_PUBLICATION,
)
_INVOKING_PHASES = _PublicationPhases(
    temp_write_phase=FailurePhase.INVOKING_PUBLICATION,
    final_link_phase=FailurePhase.INVOKING_PUBLICATION,
    parent_fsync_phase=FailurePhase.INVOKING_PUBLICATION,
    cleanup_phase=FailurePhase.INVOKING_PUBLICATION,
)
_RETURNED_RAW_PHASES = _PublicationPhases(
    temp_write_phase=FailurePhase.RAW_TEMP_WRITE,
    final_link_phase=FailurePhase.RAW_FINAL_LINK,
    parent_fsync_phase=FailurePhase.RAW_PARENT_FSYNC,
    cleanup_phase=FailurePhase.RAW_CALLBACK_RETURN,
)
_FAILED_PHASES = _PublicationPhases(
    temp_write_phase=FailurePhase.PROVIDER_FAILED,
    final_link_phase=FailurePhase.PROVIDER_FAILED,
    parent_fsync_phase=FailurePhase.PROVIDER_FAILED,
    cleanup_phase=FailurePhase.PROVIDER_FAILED,
)
_UNKNOWN_PHASES = _PublicationPhases(
    temp_write_phase=FailurePhase.PROVIDER_UNKNOWN,
    final_link_phase=FailurePhase.PROVIDER_UNKNOWN,
    parent_fsync_phase=FailurePhase.PROVIDER_UNKNOWN,
    cleanup_phase=FailurePhase.PROVIDER_UNKNOWN,
)
_POST_CONTROLLER_PHASES = _PublicationPhases(
    temp_write_phase=FailurePhase.SINK_TEMP_WRITE,
    final_link_phase=FailurePhase.SINK_FINAL_LINK,
    parent_fsync_phase=FailurePhase.SINK_PARENT_FSYNC,
    cleanup_phase=FailurePhase.SINK_CALLBACK_ACK,
)


def _create_directory_no_replace(
    *,
    path: Path,
    parent: Path,
    phase: FailurePhase,
) -> None:
    _require_real_directory(
        path=parent,
        missing_code=PersistenceErrorCode.TEMP_CREATE_FAILED,
        symlink_code=PersistenceErrorCode.ARTIFACT_SYMLINK,
        phase=phase,
        missing_error_class=PersistencePublicationError,
        symlink_error_class=PersistenceFreshnessError,
    )
    _require_absent(
        path=path,
        exists_code=PersistenceErrorCode.ARTIFACT_FINAL_EXISTS,
        phase=phase,
        error_class=PersistenceFreshnessError,
    )
    try:
        os.mkdir(path, 0o700)
    except FileExistsError as exc:
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.ARTIFACT_FINAL_EXISTS,
            phase=phase,
        ) from exc
    except OSError as exc:
        raise PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_CREATE_FAILED,
            phase=phase,
        ) from exc
    created_info = _lstat_optional(
        path,
        error=PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_CREATE_FAILED,
            phase=phase,
        ),
    )
    if (
        created_info is None
        or stat.S_ISLNK(created_info.st_mode)
        or not stat.S_ISDIR(created_info.st_mode)
    ):
        raise PersistencePublicationError(
            code=PersistenceErrorCode.TEMP_CREATE_FAILED,
            phase=phase,
        )
    try:
        _fsync_directory(parent)
    except OSError as exc:
        raise PersistenceCommitUnknownError(
            code=PersistenceErrorCode.PARENT_FSYNC_FAILED,
            phase=phase,
        ) from exc


def _sample_directory(
    *,
    session: _Hold7PersistenceSession,
    identity: FrozenSampleIdentity,
) -> Path:
    return session.layout.events_directory / (
        f"{identity.sequence:03d}_{identity.sample_id}"
    )


def _event_paths(
    *,
    session: _Hold7PersistenceSession,
    identity: FrozenSampleIdentity,
    final_name: str,
) -> tuple[Path, Path]:
    allowed = {
        "01_intent.json",
        "02_invoking.json",
        "03_returned_raw.json",
        "03_failed.json",
        "03_unknown.json",
        "04_post_controller_record.json",
    }
    if type(final_name) is not str or final_name not in allowed:
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_STATE_CONFLICT,
            phase=FailurePhase.PREFLIGHT,
        )
    final_path = _sample_directory(session=session, identity=identity) / final_name
    return final_path, final_path.with_name(final_path.name + IMMUTABLE_TEMP_SUFFIX)


def _common_event_payload(
    *,
    session: _Hold7PersistenceSession,
    identity: FrozenSampleIdentity,
    event_type: str,
) -> dict[str, object]:
    return {
        "schema_version": PERSISTENCE_EVENT_SCHEMA_VERSION,
        "stage": session.stage,
        "frozen_run_id": session.layout.frozen_run_id,
        "sequence": identity.sequence,
        "sample_id": identity.sample_id,
        "event_type": event_type,
        "approved_nonsecret_identity_hashes": _identity_hashes_object(
            session.approved_identity_hashes
        ),
    }


def _publish_event(
    *,
    session: _Hold7PersistenceSession,
    identity: FrozenSampleIdentity,
    final_name: str,
    payload_without_event_payload_sha256: dict[str, object],
    phases: _PublicationPhases,
) -> _PublicationReceipt:
    final_path, temp_path = _event_paths(
        session=session,
        identity=identity,
        final_name=final_name,
    )
    payload = _event_bytes(
        payload_without_event_payload_sha256=payload_without_event_payload_sha256,
        phase=phases.temp_write_phase,
    )
    return _publish_immutable_bytes_no_replace(
        final_path=final_path,
        temp_path=temp_path,
        payload=payload,
        phases=phases,
    )


def _publish_intent(
    *,
    session: _Hold7PersistenceSession,
    request_identity: SampleRequestIdentity,
) -> _PublicationReceipt:
    identity = request_identity.sample
    state = session.samples[identity.sequence]
    if (
        state.provider_state is not ProviderEventState.UNSTARTED
        or session.expected_provider_sequence != identity.sequence
        or state.request_fingerprint is not None
    ):
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_STATE_CONFLICT,
            phase=FailurePhase.INTENT_PUBLICATION,
        )
    sample_dir = _sample_directory(session=session, identity=identity)
    _create_directory_no_replace(
        path=sample_dir,
        parent=session.layout.events_directory,
        phase=FailurePhase.INTENT_PUBLICATION,
    )
    payload = _common_event_payload(
        session=session,
        identity=identity,
        event_type=ProviderEventState.INTENT.value,
    )
    payload.update(
        {
            "request_fingerprint": request_identity.request_fingerprint,
            "provider_attempt_budget": PROVIDER_ATTEMPT_BUDGET,
            "provider_attempt_count_for_sample": 1,
            "frozen_order_sha256": FROZEN_HOLD7_ORDER_SHA256,
        }
    )
    receipt = _publish_event(
        session=session,
        identity=identity,
        final_name="01_intent.json",
        payload_without_event_payload_sha256=payload,
        phases=_INTENT_PHASES,
    )
    state.provider_state = ProviderEventState.INTENT
    state.intent_event_sha256 = receipt.final_sha256
    state.request_fingerprint = request_identity.request_fingerprint
    return receipt


def _publish_invoking(
    *,
    session: _Hold7PersistenceSession,
    request_identity: SampleRequestIdentity,
) -> _PublicationReceipt:
    identity = request_identity.sample
    state = session.samples[identity.sequence]
    if (
        state.provider_state is not ProviderEventState.INTENT
        or state.intent_event_sha256 is None
        or state.request_fingerprint != request_identity.request_fingerprint
    ):
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_STATE_CONFLICT,
            phase=FailurePhase.INVOKING_PUBLICATION,
        )
    payload = _common_event_payload(
        session=session,
        identity=identity,
        event_type=ProviderEventState.INVOKING.value,
    )
    payload.update(
        {
            "request_fingerprint": request_identity.request_fingerprint,
            "intent_event_sha256": state.intent_event_sha256,
            "wrapper_invocation_count": 1,
        }
    )
    receipt = _publish_event(
        session=session,
        identity=identity,
        final_name="02_invoking.json",
        payload_without_event_payload_sha256=payload,
        phases=_INVOKING_PHASES,
    )
    state.provider_state = ProviderEventState.INVOKING
    state.invoking_event_sha256 = receipt.final_sha256
    return receipt


def _terminal_base_payload(
    *,
    session: _Hold7PersistenceSession,
    request_identity: SampleRequestIdentity,
    event_type: str,
    phase: FailurePhase,
) -> dict[str, object]:
    identity = request_identity.sample
    state = session.samples[identity.sequence]
    if (
        state.provider_state is not ProviderEventState.INVOKING
        or state.intent_event_sha256 is None
        or state.invoking_event_sha256 is None
        or state.request_fingerprint != request_identity.request_fingerprint
    ):
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_STATE_CONFLICT,
            phase=phase,
        )
    for terminal_name in (
        "03_returned_raw.json",
        "03_failed.json",
        "03_unknown.json",
    ):
        terminal_final, terminal_temp = _event_paths(
            session=session,
            identity=identity,
            final_name=terminal_name,
        )
        _require_absent(
            path=terminal_final,
            exists_code=PersistenceErrorCode.ARTIFACT_FINAL_EXISTS,
            phase=phase,
            error_class=PersistenceFreshnessError,
        )
        _require_absent(
            path=terminal_temp,
            exists_code=PersistenceErrorCode.ARTIFACT_TEMP_EXISTS,
            phase=phase,
            error_class=PersistenceFreshnessError,
        )
    payload = _common_event_payload(
        session=session,
        identity=identity,
        event_type=event_type,
    )
    payload.update(
        {
            "request_fingerprint": request_identity.request_fingerprint,
            "intent_event_sha256": state.intent_event_sha256,
            "invoking_event_sha256": state.invoking_event_sha256,
            "wrapper_invocation_count": 1,
        }
    )
    return payload


def _publish_returned_raw(
    *,
    session: _Hold7PersistenceSession,
    request_identity: SampleRequestIdentity,
    returned_text: str,
) -> _PublicationReceipt:
    if type(returned_text) is not str or not returned_text:
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_RETURN_INVALID,
            phase=FailurePhase.RAW_CALLBACK_RETURN,
        )
    payload = _terminal_base_payload(
        session=session,
        request_identity=request_identity,
        event_type=ProviderEventState.RETURNED_RAW.value,
        phase=FailurePhase.RAW_CALLBACK_RETURN,
    )
    raw_answer_sha256 = _sha256_utf8_text(
        text=returned_text,
        code=PersistenceErrorCode.CANONICAL_SERIALIZATION_FAILED,
        phase=FailurePhase.RAW_TEMP_WRITE,
    )
    payload.update(
        {
            "runner_provider_return_text": returned_text,
            "raw_answer_sha256": raw_answer_sha256,
        }
    )
    receipt = _publish_event(
        session=session,
        identity=request_identity.sample,
        final_name="03_returned_raw.json",
        payload_without_event_payload_sha256=payload,
        phases=_RETURNED_RAW_PHASES,
    )
    state = session.samples[request_identity.sample.sequence]
    state.provider_state = ProviderEventState.RETURNED_RAW
    state.raw_event_sha256 = receipt.final_sha256
    return receipt


def _publish_provider_terminal(
    *,
    session: _Hold7PersistenceSession,
    request_identity: SampleRequestIdentity,
    disposition: ProviderFailureDisposition,
) -> _PublicationReceipt:
    if type(disposition) is not ProviderFailureDisposition:
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_CLASSIFICATION_INVALID,
            phase=FailurePhase.PROVIDER_UNKNOWN,
        )
    if disposition.state is ProviderEventState.FAILED:
        final_name = "03_failed.json"
        phases = _FAILED_PHASES
        terminal_phase = FailurePhase.PROVIDER_FAILED
    elif disposition.state is ProviderEventState.UNKNOWN:
        final_name = "03_unknown.json"
        phases = _UNKNOWN_PHASES
        terminal_phase = FailurePhase.PROVIDER_UNKNOWN
    else:
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_CLASSIFICATION_INVALID,
            phase=FailurePhase.PROVIDER_UNKNOWN,
        )
    payload = _terminal_base_payload(
        session=session,
        request_identity=request_identity,
        event_type=disposition.state.value,
        phase=terminal_phase,
    )
    payload["provider_terminal_code"] = disposition.code.value
    receipt = _publish_event(
        session=session,
        identity=request_identity.sample,
        final_name=final_name,
        payload_without_event_payload_sha256=payload,
        phases=phases,
    )
    state = session.samples[request_identity.sample.sequence]
    state.provider_state = disposition.state
    return receipt


def _read_exact_file(path: Path, *, phase: FailurePhase) -> bytes:
    info = _lstat_optional(
        path,
        error=PersistenceBindingError(
            code=PersistenceErrorCode.RAW_BINDING_MISSING,
            phase=phase,
        ),
    )
    if info is not None and stat.S_ISLNK(info.st_mode):
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.ARTIFACT_SYMLINK,
            phase=phase,
        )
    if info is None or not stat.S_ISREG(info.st_mode):
        raise PersistenceBindingError(
            code=PersistenceErrorCode.RAW_BINDING_MISSING,
            phase=phase,
        )
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(path, flags)
    except OSError as exc:
        raise PersistenceBindingError(
            code=PersistenceErrorCode.RAW_BINDING_MISSING,
            phase=phase,
        ) from exc
    chunks: list[bytes] = []
    try:
        try:
            opened = os.fstat(fd)
            if (
                not stat.S_ISREG(opened.st_mode)
                or opened.st_dev != info.st_dev
                or opened.st_ino != info.st_ino
            ):
                raise PersistenceHashMismatchError(
                    code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
                    phase=phase,
                )
            while True:
                chunk = os.read(fd, 1024 * 1024)
                if not chunk:
                    break
                chunks.append(chunk)
        except PersistencePrimitiveError:
            raise
        except OSError as exc:
            raise PersistenceHashMismatchError(
                code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
                phase=phase,
            ) from exc
    finally:
        os.close(fd)
    return b"".join(chunks)


def _load_unique_raw_return_binding(
    *,
    session: _Hold7PersistenceSession,
    identity: FrozenSampleIdentity,
) -> _RawReturnBinding:
    state = session.samples[identity.sequence]
    if state.raw_binding_consumed:
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.RAW_BINDING_CONSUMED,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    returned_path, returned_temp = _event_paths(
        session=session,
        identity=identity,
        final_name="03_returned_raw.json",
    )
    failed_path, failed_temp = _event_paths(
        session=session,
        identity=identity,
        final_name="03_failed.json",
    )
    unknown_path, unknown_temp = _event_paths(
        session=session,
        identity=identity,
        final_name="03_unknown.json",
    )
    for temp in (returned_temp, failed_temp, unknown_temp):
        _require_absent(
            path=temp,
            exists_code=PersistenceErrorCode.ARTIFACT_TEMP_EXISTS,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
            error_class=PersistenceFreshnessError,
        )
    terminal_read_error = PersistenceBindingError(
        code=PersistenceErrorCode.RAW_BINDING_DUPLICATE,
        phase=FailurePhase.POST_CONTROLLER_BINDING,
    )
    if (
        _lstat_optional(failed_path, error=terminal_read_error) is not None
        or _lstat_optional(unknown_path, error=terminal_read_error) is not None
    ):
        raise PersistenceBindingError(
            code=PersistenceErrorCode.RAW_BINDING_DUPLICATE,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    if (
        state.provider_state is not ProviderEventState.RETURNED_RAW
        or state.raw_event_sha256 is None
        or state.request_fingerprint is None
    ):
        raise PersistenceBindingError(
            code=PersistenceErrorCode.RAW_BINDING_MISSING,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    raw_bytes = _read_exact_file(
        returned_path,
        phase=FailurePhase.POST_CONTROLLER_BINDING,
    )
    raw_file_sha256 = _sha256_bytes(raw_bytes)
    if raw_file_sha256 != state.raw_event_sha256:
        raise PersistenceHashMismatchError(
            code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    decoded = _decode_json_bytes(
        payload=raw_bytes,
        utf8_code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
        json_code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
        phase=FailurePhase.POST_CONTROLLER_BINDING,
        error_class=PersistenceHashMismatchError,
    )
    expected_keys = {
        "schema_version",
        "stage",
        "frozen_run_id",
        "sequence",
        "sample_id",
        "event_type",
        "approved_nonsecret_identity_hashes",
        "event_payload_sha256",
        "request_fingerprint",
        "intent_event_sha256",
        "invoking_event_sha256",
        "wrapper_invocation_count",
        "runner_provider_return_text",
        "raw_answer_sha256",
    }
    if set(decoded) != expected_keys:
        raise PersistenceHashMismatchError(
            code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    payload_without_hash = dict(decoded)
    event_payload_sha256 = payload_without_hash.pop("event_payload_sha256")
    canonical_bytes = _event_bytes(
        payload_without_event_payload_sha256=payload_without_hash,
        phase=FailurePhase.POST_CONTROLLER_BINDING,
    )
    if canonical_bytes != raw_bytes or not _is_lower_sha256(event_payload_sha256):
        raise PersistenceHashMismatchError(
            code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    returned_text = decoded["runner_provider_return_text"]
    raw_answer_sha256 = decoded["raw_answer_sha256"]
    if (
        decoded["schema_version"] != PERSISTENCE_EVENT_SCHEMA_VERSION
        or decoded["stage"] != session.stage
        or decoded["frozen_run_id"] != session.layout.frozen_run_id
        or type(decoded["sequence"]) is not int
        or decoded["sequence"] != identity.sequence
        or decoded["sample_id"] != identity.sample_id
        or decoded["event_type"] != ProviderEventState.RETURNED_RAW.value
        or decoded["approved_nonsecret_identity_hashes"]
        != _identity_hashes_object(session.approved_identity_hashes)
        or decoded["request_fingerprint"] != state.request_fingerprint
        or decoded["intent_event_sha256"] != state.intent_event_sha256
        or decoded["invoking_event_sha256"] != state.invoking_event_sha256
        or type(decoded["wrapper_invocation_count"]) is not int
        or decoded["wrapper_invocation_count"] != 1
        or type(returned_text) is not str
        or not returned_text
        or not _is_lower_sha256(raw_answer_sha256)
        or raw_answer_sha256
        != _sha256_utf8_binding_text(
            text=returned_text,
            code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    ):
        raise PersistenceHashMismatchError(
            code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )

    for other_sequence, other_sample_id in enumerate(FROZEN_HOLD7_SAMPLE_IDS, start=1):
        if other_sequence == identity.sequence:
            continue
        other_identity = FrozenSampleIdentity(
            sequence=other_sequence,
            sample_id=other_sample_id,
        )
        other_path, _ = _event_paths(
            session=session,
            identity=other_identity,
            final_name="03_returned_raw.json",
        )
        if (
            _lstat_optional(
                other_path,
                error=PersistenceHashMismatchError(
                    code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
                    phase=FailurePhase.POST_CONTROLLER_BINDING,
                ),
            )
            is not None
        ):
            other_bytes = _read_exact_file(
                other_path,
                phase=FailurePhase.POST_CONTROLLER_BINDING,
            )
            other_decoded = _decode_json_bytes(
                payload=other_bytes,
                utf8_code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
                json_code=PersistenceErrorCode.RAW_EVENT_HASH_MISMATCH,
                phase=FailurePhase.POST_CONTROLLER_BINDING,
                error_class=PersistenceHashMismatchError,
            )
            if (
                other_decoded.get("sequence") == identity.sequence
                or other_decoded.get("sample_id") == identity.sample_id
            ):
                raise PersistenceBindingError(
                    code=PersistenceErrorCode.RAW_BINDING_DUPLICATE,
                    phase=FailurePhase.POST_CONTROLLER_BINDING,
                )
    return _RawReturnBinding(
        identity=identity,
        request_fingerprint=state.request_fingerprint,
        raw_event_path=returned_path,
        raw_event_sha256=raw_file_sha256,
        raw_answer_sha256=raw_answer_sha256,
        runner_provider_return_text=returned_text,
    )


def _validate_snapshot_binding(
    *,
    binding: _RawReturnBinding,
    sample_id: str,
    record_snapshot_json: bytes,
    record_snapshot_sha256: str,
) -> _ValidatedSnapshotBinding:
    if type(record_snapshot_json) is not bytes:
        raise PersistenceHashMismatchError(
            code=PersistenceErrorCode.SNAPSHOT_SHA_INVALID,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    if not _is_lower_sha256(record_snapshot_sha256):
        raise PersistenceHashMismatchError(
            code=PersistenceErrorCode.SNAPSHOT_SHA_INVALID,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    recomputed_sha256 = _sha256_bytes(record_snapshot_json)
    if recomputed_sha256 != record_snapshot_sha256:
        raise PersistenceHashMismatchError(
            code=PersistenceErrorCode.SNAPSHOT_SHA_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    decoded = _decode_json_bytes(
        payload=record_snapshot_json,
        utf8_code=PersistenceErrorCode.SNAPSHOT_UTF8_INVALID,
        json_code=PersistenceErrorCode.SNAPSHOT_JSON_INVALID,
        phase=FailurePhase.POST_CONTROLLER_BINDING,
        error_class=PersistenceSerializationError,
    )
    if set(decoded) != {"schema_version", "source_map_version", "record"}:
        raise PersistenceBindingError(
            code=PersistenceErrorCode.SNAPSHOT_SCHEMA_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    if decoded["schema_version"] != SNAPSHOT_SCHEMA_VERSION:
        raise PersistenceBindingError(
            code=PersistenceErrorCode.SNAPSHOT_SCHEMA_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    if decoded["source_map_version"] != SOURCE_MAP_VERSION:
        raise PersistenceBindingError(
            code=PersistenceErrorCode.SNAPSHOT_SOURCE_MAP_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    record = decoded["record"]
    if type(record) is not dict or set(record) != set(_SNAPSHOT_RECORD_FIELDS):
        raise PersistenceBindingError(
            code=PersistenceErrorCode.SNAPSHOT_SCHEMA_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    if tuple(record) != tuple(sorted(_SNAPSHOT_RECORD_FIELDS)):
        raise PersistenceBindingError(
            code=PersistenceErrorCode.SNAPSHOT_SCHEMA_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    question_record = record.get("record")
    raw_alias_answer = record.get("raw_alias_answer")
    if (
        type(sample_id) is not str
        or sample_id != binding.identity.sample_id
        or type(question_record) is not dict
        or type(question_record.get("question_id")) is not str
        or question_record.get("question_id") != sample_id
    ):
        raise PersistenceBindingError(
            code=PersistenceErrorCode.SNAPSHOT_SAMPLE_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    if (
        type(raw_alias_answer) is not str
        or _sha256_utf8_binding_text(
            text=raw_alias_answer,
            code=PersistenceErrorCode.RAW_ANSWER_HASH_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
        != binding.raw_answer_sha256
    ):
        raise PersistenceHashMismatchError(
            code=PersistenceErrorCode.RAW_ANSWER_HASH_MISMATCH,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    return _ValidatedSnapshotBinding(
        binding=binding,
        record_snapshot_json=record_snapshot_json,
        record_snapshot_sha256=record_snapshot_sha256,
    )


def _count_object(
    *,
    value: int | None,
    basis: str,
    evidence_refs: list[str],
) -> dict[str, object]:
    return {
        "value": value,
        "basis": basis,
        "scope": "sample",
        "evidence_refs": evidence_refs,
    }


def _post_controller_operation_counts(
    *,
    identity: FrozenSampleIdentity,
) -> dict[str, object]:
    prefix = f"events/{identity.sequence:03d}_{identity.sample_id}"
    intent_ref = f"{prefix}/01_intent.json"
    invoking_ref = f"{prefix}/02_invoking.json"
    raw_ref = f"{prefix}/03_returned_raw.json"
    return {
        "provider_attempt_count": _count_object(
            value=1,
            basis="observed_event",
            evidence_refs=[intent_ref],
        ),
        "provider_invocation_count": _count_object(
            value=1,
            basis="observed_event",
            evidence_refs=[invoking_ref],
        ),
        "returned_generation_count": _count_object(
            value=1,
            basis="observed_event",
            evidence_refs=[raw_ref],
        ),
        "raw_durable_count": _count_object(
            value=1,
            basis="observed_event",
            evidence_refs=[raw_ref],
        ),
        "post_controller_durable_count": _count_object(
            value=None,
            basis="unknown",
            evidence_refs=[],
        ),
        "completed_sample_count": _count_object(
            value=None,
            basis="unknown",
            evidence_refs=[],
        ),
        "controller_processing_count": _count_object(
            value=None,
            basis="unknown",
            evidence_refs=[],
        ),
    }


def _build_post_controller_record_bytes(
    *,
    session: _Hold7PersistenceSession,
    binding: _RawReturnBinding,
    validated_snapshot: _ValidatedSnapshotBinding,
) -> bytes:
    if validated_snapshot.binding != binding:
        raise PersistenceBindingError(
            code=PersistenceErrorCode.RAW_BINDING_MISSING,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    identity = binding.identity
    values_without_payload_hash: dict[str, object] = {
        "schema_version": POST_CONTROLLER_RECORD_SCHEMA_VERSION,
        "stage": session.stage,
        "frozen_run_id": session.layout.frozen_run_id,
        "sequence": identity.sequence,
        "sample_id": identity.sample_id,
        "event_type": "post_controller_record",
        "approved_nonsecret_identity_hashes": _identity_hashes_object(
            session.approved_identity_hashes
        ),
        "request_fingerprint": binding.request_fingerprint,
        "raw_event_sha256": binding.raw_event_sha256,
        "raw_answer_sha256": binding.raw_answer_sha256,
        "record_snapshot_sha256": validated_snapshot.record_snapshot_sha256,
        "snapshot_schema_version": SNAPSHOT_SCHEMA_VERSION,
        "source_map_version": SOURCE_MAP_VERSION,
        "operation_counts": _post_controller_operation_counts(identity=identity),
        "sample_status": "post_controller_record",
        "failure_phase": None,
    }
    bytes_without_payload_hash = _json_object_with_raw_value_bytes(
        values=values_without_payload_hash,
        raw_key="record_snapshot",
        raw_value_bytes=validated_snapshot.record_snapshot_json,
        phase=FailurePhase.POST_CONTROLLER_BINDING,
    )
    final_values = dict(values_without_payload_hash)
    final_values["event_payload_sha256"] = _sha256_bytes(
        bytes_without_payload_hash
    )
    return _json_object_with_raw_value_bytes(
        values=final_values,
        raw_key="record_snapshot",
        raw_value_bytes=validated_snapshot.record_snapshot_json,
        phase=FailurePhase.POST_CONTROLLER_BINDING,
    )


def _commit_post_controller_snapshot(
    *,
    session: _Hold7PersistenceSession,
    identity: FrozenSampleIdentity,
    record_snapshot_json: bytes,
    record_snapshot_sha256: str,
) -> _PublicationReceipt:
    state = session.samples[identity.sequence]
    if (
        state.provider_state is not ProviderEventState.RETURNED_RAW
        or state.sink_commit_state is not None
        or state.callback_acknowledged
    ):
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.SINK_STATE_CONFLICT,
            phase=FailurePhase.POST_CONTROLLER_BINDING,
        )
    binding = _load_unique_raw_return_binding(
        session=session,
        identity=identity,
    )
    validated = _validate_snapshot_binding(
        binding=binding,
        sample_id=identity.sample_id,
        record_snapshot_json=record_snapshot_json,
        record_snapshot_sha256=record_snapshot_sha256,
    )
    artifact_bytes = _build_post_controller_record_bytes(
        session=session,
        binding=binding,
        validated_snapshot=validated,
    )
    final_path, temp_path = _event_paths(
        session=session,
        identity=identity,
        final_name="04_post_controller_record.json",
    )
    try:
        receipt = _publish_immutable_bytes_no_replace(
            final_path=final_path,
            temp_path=temp_path,
            payload=artifact_bytes,
            phases=_POST_CONTROLLER_PHASES,
        )
    except PersistencePrimitiveError as exc:
        if exc.commit_state is not None:
            state.sink_commit_state = exc.commit_state
        raise
    state.sink_commit_state = SinkCommitState.PARENT_FSYNC_CONFIRMED
    state.record_snapshot_sha256 = record_snapshot_sha256
    state.raw_binding_consumed = True
    return receipt


def _mark_callback_acknowledged(
    *,
    session: _Hold7PersistenceSession,
    identity: FrozenSampleIdentity,
    publication: _PublicationReceipt,
) -> None:
    state = session.samples[identity.sequence]
    if (
        type(publication) is not _PublicationReceipt
        or publication.commit_state is not SinkCommitState.PARENT_FSYNC_CONFIRMED
        or state.sink_commit_state is not SinkCommitState.PARENT_FSYNC_CONFIRMED
        or not state.raw_binding_consumed
        or state.callback_acknowledged
        or session.expected_provider_sequence != identity.sequence
    ):
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.SINK_STATE_CONFLICT,
            phase=FailurePhase.SINK_CALLBACK_ACK,
        )
    state.sink_commit_state = SinkCommitState.CALLBACK_ACKNOWLEDGED
    state.callback_acknowledged = True
    session.expected_provider_sequence += 1


_OWNER_TOKEN = object()


def _identity_for_phase(
    *,
    sequence: int,
    sample_id: str,
    phase: FailurePhase,
) -> FrozenSampleIdentity:
    if (
        type(sequence) is not int
        or type(sample_id) is not str
        or sequence < 1
        or sequence > len(FROZEN_HOLD7_SAMPLE_IDS)
        or sample_id != FROZEN_HOLD7_SAMPLE_IDS[sequence - 1]
    ):
        raise PersistenceOrderError(
            code=PersistenceErrorCode.SAMPLE_IDENTITY_INVALID,
            phase=phase,
        )
    return FrozenSampleIdentity(sequence=sequence, sample_id=sample_id)


def _request_identity_for_phase(
    *,
    sequence: int,
    sample_id: str,
    request_fingerprint: str,
    phase: FailurePhase,
) -> SampleRequestIdentity:
    identity = _identity_for_phase(
        sequence=sequence,
        sample_id=sample_id,
        phase=phase,
    )
    if not _is_lower_sha256(request_fingerprint):
        raise PersistenceIdentityError(
            code=PersistenceErrorCode.REQUEST_FINGERPRINT_INVALID,
            phase=phase,
        )
    return SampleRequestIdentity(
        sample=identity,
        request_fingerprint=request_fingerprint,
    )


class DeferredHold7PersistenceCallbacks:
    __slots__ = (
        "_claim",
        "_stage",
        "_approved_identity_hashes",
        "_exception_classifier",
        "_state_lock",
        "_callback_lock",
        "_activation_state",
        "_activation_in_progress",
        "_session",
        "_owner_failure_code",
        "_owner_provider_terminal_code",
        "_owner_failure_phase",
        "_owner_failure_commit_state",
        "_provider_callback",
        "_sink_callback",
    )

    def __init__(
        self,
        *,
        _token: object,
        claim: FreshRunDirectoryClaim,
        stage: str,
        approved_identity_hashes: ApprovedIdentityHashes,
        exception_classifier: ProviderExceptionClassifier,
    ) -> None:
        if _token is not _OWNER_TOKEN:
            raise PersistenceStateConflictError(
                code=PersistenceErrorCode.DEFERRED_OWNER_FAILED,
                phase=FailurePhase.PREFLIGHT,
            )
        self._claim = claim
        self._stage = stage
        self._approved_identity_hashes = approved_identity_hashes
        self._exception_classifier = exception_classifier
        self._state_lock = threading.Lock()
        self._callback_lock = threading.Lock()
        self._activation_state = DeferredActivationState.UNACTIVATED
        self._activation_in_progress = False
        self._session: _Hold7PersistenceSession | None = None
        self._owner_failure_code: PersistenceErrorCode | None = None
        self._owner_provider_terminal_code: ProviderTerminalCode | None = None
        self._owner_failure_phase: FailurePhase | None = None
        self._owner_failure_commit_state: SinkCommitState | None = None
        self._provider_callback = self._provider_call_envelope_impl
        self._sink_callback = self._post_controller_record_sink_impl

    def provider_call_envelope(self) -> ProviderCallEnvelope:
        return self._provider_callback

    def post_controller_record_sink(self) -> PostControllerRecordSink:
        return self._sink_callback

    def lifecycle_view(self) -> RunLifecycleView:
        with self._state_lock:
            if self._session is None:
                sample_views = tuple(
                    SampleLifecycleView(
                        identity=FrozenSampleIdentity(
                            sequence=sequence,
                            sample_id=sample_id,
                        ),
                        provider_state=ProviderEventState.UNSTARTED,
                        sink_commit_state=None,
                        callback_acknowledged=False,
                        raw_event_sha256=None,
                        record_snapshot_sha256=None,
                    )
                    for sequence, sample_id in enumerate(
                        FROZEN_HOLD7_SAMPLE_IDS,
                        start=1,
                    )
                )
            else:
                sample_views = tuple(
                    SampleLifecycleView(
                        identity=state.identity,
                        provider_state=state.provider_state,
                        sink_commit_state=state.sink_commit_state,
                        callback_acknowledged=state.callback_acknowledged,
                        raw_event_sha256=state.raw_event_sha256,
                        record_snapshot_sha256=state.record_snapshot_sha256,
                    )
                    for _, state in sorted(self._session.samples.items())
                )
            return RunLifecycleView(
                activation_state=self._activation_state,
                owner_failure_code=self._owner_failure_code,
                owner_provider_terminal_code=self._owner_provider_terminal_code,
                owner_failure_phase=self._owner_failure_phase,
                owner_failure_commit_state=self._owner_failure_commit_state,
                samples=sample_views,
            )

    def _failed_error_locked(self) -> PersistenceStateConflictError:
        return PersistenceStateConflictError(
            code=PersistenceErrorCode.DEFERRED_OWNER_FAILED,
            phase=self._owner_failure_phase or FailurePhase.RUN_DIRECTORY_CREATION,
            commit_state=self._owner_failure_commit_state,
        )

    def _latch_error_locked(self, error: PersistencePrimitiveError) -> None:
        if self._activation_state is DeferredActivationState.FAILED:
            return
        self._activation_state = DeferredActivationState.FAILED
        self._activation_in_progress = False
        self._owner_failure_code = error.code
        self._owner_provider_terminal_code = None
        self._owner_failure_phase = error.phase
        self._owner_failure_commit_state = error.commit_state

    def _latch_error(self, error: PersistencePrimitiveError) -> None:
        with self._state_lock:
            self._latch_error_locked(error)

    def _latch_provider_terminal(
        self,
        disposition: ProviderFailureDisposition,
    ) -> None:
        with self._state_lock:
            if self._activation_state is DeferredActivationState.FAILED:
                return
            self._activation_state = DeferredActivationState.FAILED
            self._activation_in_progress = False
            self._owner_failure_code = None
            self._owner_provider_terminal_code = disposition.code
            self._owner_failure_phase = (
                FailurePhase.PROVIDER_FAILED
                if disposition.state is ProviderEventState.FAILED
                else FailurePhase.PROVIDER_UNKNOWN
            )
            self._owner_failure_commit_state = None

    def _assert_activation_open(self) -> None:
        with self._state_lock:
            if self._activation_state is DeferredActivationState.FAILED:
                raise self._failed_error_locked()
            if not self._activation_in_progress:
                raise PersistenceStateConflictError(
                    code=PersistenceErrorCode.DEFERRED_OWNER_FAILED,
                    phase=FailurePhase.RUN_DIRECTORY_CREATION,
                )

    def _assert_owner_active(self) -> _Hold7PersistenceSession:
        with self._state_lock:
            if self._activation_state is DeferredActivationState.FAILED:
                raise self._failed_error_locked()
            if (
                self._activation_state is not DeferredActivationState.ACTIVE
                or self._session is None
            ):
                raise PersistenceStateConflictError(
                    code=PersistenceErrorCode.DEFERRED_OWNER_FAILED,
                    phase=FailurePhase.RUN_DIRECTORY_CREATION,
                )
            return self._session

    def _ensure_active_from_provider(
        self,
        *,
        identity: FrozenSampleIdentity,
    ) -> _Hold7PersistenceSession:
        should_activate = False
        with self._state_lock:
            if self._activation_state is DeferredActivationState.FAILED:
                raise self._failed_error_locked()
            if self._activation_state is DeferredActivationState.ACTIVE:
                if self._session is None:
                    error = PersistenceStateConflictError(
                        code=PersistenceErrorCode.DEFERRED_OWNER_FAILED,
                        phase=FailurePhase.RUN_DIRECTORY_CREATION,
                    )
                    self._latch_error_locked(error)
                    raise error
                return self._session
            if identity.sequence != 1:
                error = PersistenceOrderError(
                    code=PersistenceErrorCode.SEQUENCE_OUT_OF_ORDER,
                    phase=FailurePhase.INTENT_PUBLICATION,
                )
                self._latch_error_locked(error)
                raise error
            if self._activation_in_progress:
                error = PersistenceStateConflictError(
                    code=PersistenceErrorCode.DEFERRED_ACTIVATION_CONCURRENT,
                    phase=FailurePhase.RUN_DIRECTORY_CREATION,
                )
                self._latch_error_locked(error)
                raise error
            self._activation_in_progress = True
            should_activate = True

        if not should_activate:
            raise PersistenceStateConflictError(
                code=PersistenceErrorCode.DEFERRED_OWNER_FAILED,
                phase=FailurePhase.RUN_DIRECTORY_CREATION,
            )
        try:
            new_session = _activate_runner_created_fresh_run_directory(owner=self)
        except PersistencePrimitiveError as exc:
            with self._state_lock:
                if self._activation_state is DeferredActivationState.FAILED:
                    raise self._failed_error_locked() from exc
                self._latch_error_locked(exc)
            raise
        except BaseException as exc:
            wrapped = PersistenceStateConflictError(
                code=PersistenceErrorCode.DEFERRED_OWNER_FAILED,
                phase=FailurePhase.RUN_DIRECTORY_CREATION,
            )
            self._latch_error(wrapped)
            raise wrapped from exc

        with self._state_lock:
            if self._activation_state is DeferredActivationState.FAILED:
                raise self._failed_error_locked()
            if not self._activation_in_progress or self._session is not None:
                error = PersistenceStateConflictError(
                    code=PersistenceErrorCode.DEFERRED_OWNER_FAILED,
                    phase=FailurePhase.RUN_DIRECTORY_CREATION,
                )
                self._latch_error_locked(error)
                raise error
            self._session = new_session
            self._activation_in_progress = False
            self._activation_state = DeferredActivationState.ACTIVE
            return new_session

    def _acquire_callback_operation(self, *, phase: FailurePhase) -> None:
        with self._state_lock:
            if self._activation_state is DeferredActivationState.FAILED:
                raise self._failed_error_locked()
        if self._callback_lock.acquire(blocking=False):
            return
        error = PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_STATE_CONFLICT,
            phase=phase,
        )
        self._latch_error(error)
        raise error

    def _release_callback_operation(self) -> None:
        self._callback_lock.release()

    async def _provider_call_envelope_impl(
        self,
        sample_id: str,
        sequence: int,
        request_fingerprint: str,
        invoke_once: ProviderInvokeOnce,
    ) -> str:
        with self._state_lock:
            if self._activation_state is DeferredActivationState.FAILED:
                raise self._failed_error_locked()
        try:
            request_identity = _request_identity_for_phase(
                sequence=sequence,
                sample_id=sample_id,
                request_fingerprint=request_fingerprint,
                phase=FailurePhase.INTENT_PUBLICATION,
            )
            if not callable(invoke_once):
                raise PersistenceStateConflictError(
                    code=PersistenceErrorCode.PROVIDER_STATE_CONFLICT,
                    phase=FailurePhase.INTENT_PUBLICATION,
                )
            session = self._ensure_active_from_provider(
                identity=request_identity.sample,
            )
        except PersistencePrimitiveError as exc:
            self._latch_error(exc)
            raise
        self._acquire_callback_operation(phase=FailurePhase.INTENT_PUBLICATION)
        try:
            try:
                session = self._assert_owner_active()
                if session.expected_provider_sequence != request_identity.sample.sequence:
                    raise PersistenceOrderError(
                        code=PersistenceErrorCode.SEQUENCE_OUT_OF_ORDER,
                        phase=FailurePhase.INTENT_PUBLICATION,
                    )
                _publish_intent(
                    session=session,
                    request_identity=request_identity,
                )
                self._assert_owner_active()
                _publish_invoking(
                    session=session,
                    request_identity=request_identity,
                )
                self._assert_owner_active()
            except PersistencePrimitiveError as exc:
                self._latch_error(exc)
                raise

            try:
                returned_text = await invoke_once()
            except BaseException as provider_exc:
                try:
                    disposition = self._exception_classifier(provider_exc)
                    if type(disposition) is not ProviderFailureDisposition:
                        raise PersistenceStateConflictError(
                            code=PersistenceErrorCode.PROVIDER_CLASSIFICATION_INVALID,
                            phase=FailurePhase.PROVIDER_UNKNOWN,
                        )
                except BaseException as classifier_exc:
                    fallback = ProviderFailureDisposition(
                        state=ProviderEventState.UNKNOWN,
                        code=ProviderTerminalCode.UNCLASSIFIED_UNKNOWN,
                    )
                    try:
                        self._assert_owner_active()
                        _publish_provider_terminal(
                            session=session,
                            request_identity=request_identity,
                            disposition=fallback,
                        )
                    except PersistencePrimitiveError as persistence_exc:
                        self._latch_error(persistence_exc)
                        raise persistence_exc from provider_exc
                    error = PersistenceStateConflictError(
                        code=PersistenceErrorCode.PROVIDER_CLASSIFICATION_INVALID,
                        phase=FailurePhase.PROVIDER_UNKNOWN,
                    )
                    self._latch_error(error)
                    raise error from classifier_exc
                try:
                    self._assert_owner_active()
                    _publish_provider_terminal(
                        session=session,
                        request_identity=request_identity,
                        disposition=disposition,
                    )
                except PersistencePrimitiveError as persistence_exc:
                    self._latch_error(persistence_exc)
                    raise persistence_exc from provider_exc
                self._latch_provider_terminal(disposition)
                raise

            if type(returned_text) is not str or not returned_text:
                fallback = ProviderFailureDisposition(
                    state=ProviderEventState.UNKNOWN,
                    code=ProviderTerminalCode.UNCLASSIFIED_UNKNOWN,
                )
                try:
                    self._assert_owner_active()
                    _publish_provider_terminal(
                        session=session,
                        request_identity=request_identity,
                        disposition=fallback,
                    )
                except PersistencePrimitiveError as persistence_exc:
                    self._latch_error(persistence_exc)
                    raise
                error = PersistenceStateConflictError(
                    code=PersistenceErrorCode.PROVIDER_RETURN_INVALID,
                    phase=FailurePhase.RAW_CALLBACK_RETURN,
                )
                self._latch_error(error)
                raise error
            try:
                self._assert_owner_active()
                _publish_returned_raw(
                    session=session,
                    request_identity=request_identity,
                    returned_text=returned_text,
                )
                self._assert_owner_active()
            except PersistencePrimitiveError as exc:
                self._latch_error(exc)
                raise
            return returned_text
        finally:
            self._release_callback_operation()

    async def _post_controller_record_sink_impl(
        self,
        sample_id: str,
        sequence: int,
        record_snapshot_json: bytes,
        record_snapshot_sha256: str,
    ) -> None:
        try:
            with self._state_lock:
                if self._activation_state is DeferredActivationState.UNACTIVATED:
                    error = PersistenceStateConflictError(
                        code=PersistenceErrorCode.SINK_BEFORE_ACTIVATION,
                        phase=FailurePhase.POST_CONTROLLER_BINDING,
                    )
                    self._latch_error_locked(error)
                    raise error
                if self._activation_state is DeferredActivationState.FAILED:
                    raise self._failed_error_locked()
                if self._session is None:
                    error = PersistenceStateConflictError(
                        code=PersistenceErrorCode.SINK_STATE_CONFLICT,
                        phase=FailurePhase.POST_CONTROLLER_BINDING,
                    )
                    self._latch_error_locked(error)
                    raise error
            identity = _identity_for_phase(
                sequence=sequence,
                sample_id=sample_id,
                phase=FailurePhase.POST_CONTROLLER_BINDING,
            )
        except PersistencePrimitiveError as exc:
            self._latch_error(exc)
            raise
        self._acquire_callback_operation(phase=FailurePhase.POST_CONTROLLER_BINDING)
        try:
            try:
                session = self._assert_owner_active()
                if session.expected_provider_sequence != identity.sequence:
                    raise PersistenceOrderError(
                        code=PersistenceErrorCode.SEQUENCE_OUT_OF_ORDER,
                        phase=FailurePhase.POST_CONTROLLER_BINDING,
                    )
                publication = _commit_post_controller_snapshot(
                    session=session,
                    identity=identity,
                    record_snapshot_json=record_snapshot_json,
                    record_snapshot_sha256=record_snapshot_sha256,
                )
                _mark_callback_acknowledged(
                    session=session,
                    identity=identity,
                    publication=publication,
                )
            except PersistencePrimitiveError as exc:
                self._latch_error(exc)
                raise
        finally:
            self._release_callback_operation()


def _activate_runner_created_fresh_run_directory(
    *,
    owner: DeferredHold7PersistenceCallbacks,
) -> _Hold7PersistenceSession:
    owner._assert_activation_open()
    claim = owner._claim
    if type(claim) is not FreshRunDirectoryClaim:
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.RUN_DIRECTORY_IDENTITY_CHANGED,
            phase=FailurePhase.RUN_DIRECTORY_CREATION,
        )
    exact_layout = _require_exact_layout(claim.layout)
    base_info = _require_real_directory(
        path=exact_layout.base_directory,
        missing_code=PersistenceErrorCode.RUN_DIRECTORY_IDENTITY_CHANGED,
        symlink_code=PersistenceErrorCode.ARTIFACT_SYMLINK,
        phase=FailurePhase.RUN_DIRECTORY_CREATION,
        missing_error_class=PersistenceFreshnessError,
        symlink_error_class=PersistenceFreshnessError,
    )
    if (
        type(claim.base_directory_device) is not int
        or type(claim.base_directory_inode) is not int
        or base_info.st_dev != claim.base_directory_device
        or base_info.st_ino != claim.base_directory_inode
    ):
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.RUN_DIRECTORY_IDENTITY_CHANGED,
            phase=FailurePhase.RUN_DIRECTORY_CREATION,
        )
    _require_real_directory(
        path=exact_layout.run_directory,
        missing_code=PersistenceErrorCode.RUN_DIRECTORY_MISSING,
        symlink_code=PersistenceErrorCode.RUN_DIRECTORY_SYMLINK,
        phase=FailurePhase.RUN_DIRECTORY_CREATION,
        missing_error_class=PersistenceFreshnessError,
        symlink_error_class=PersistenceFreshnessError,
    )
    owner._assert_activation_open()
    _require_absent(
        path=exact_layout.events_directory,
        exists_code=PersistenceErrorCode.ARTIFACT_FINAL_EXISTS,
        phase=FailurePhase.RUN_DIRECTORY_CREATION,
        error_class=PersistenceFreshnessError,
    )
    _require_absent(
        path=exact_layout.run_opened_path,
        exists_code=PersistenceErrorCode.ARTIFACT_FINAL_EXISTS,
        phase=FailurePhase.RUN_DIRECTORY_CREATION,
        error_class=PersistenceFreshnessError,
    )
    _require_absent(
        path=exact_layout.run_opened_path.with_name(
            exact_layout.run_opened_path.name + IMMUTABLE_TEMP_SUFFIX
        ),
        exists_code=PersistenceErrorCode.ARTIFACT_TEMP_EXISTS,
        phase=FailurePhase.RUN_DIRECTORY_CREATION,
        error_class=PersistenceFreshnessError,
    )
    _create_directory_no_replace(
        path=exact_layout.events_directory,
        parent=exact_layout.run_directory,
        phase=FailurePhase.RUN_DIRECTORY_CREATION,
    )
    owner._assert_activation_open()
    run_opened_payload = {
        "schema_version": PERSISTENCE_EVENT_SCHEMA_VERSION,
        "stage": owner._stage,
        "frozen_run_id": exact_layout.frozen_run_id,
        "event_type": "run_opened",
        "approved_nonsecret_identity_hashes": _identity_hashes_object(
            owner._approved_identity_hashes
        ),
        "frozen_hold7_sample_ids": list(FROZEN_HOLD7_SAMPLE_IDS),
        "frozen_order_sha256": FROZEN_HOLD7_ORDER_SHA256,
        "provider_attempt_budget": PROVIDER_ATTEMPT_BUDGET,
    }
    run_opened_bytes = _event_bytes(
        payload_without_event_payload_sha256=run_opened_payload,
        phase=FailurePhase.RUN_DIRECTORY_CREATION,
    )
    _publish_immutable_bytes_no_replace(
        final_path=exact_layout.run_opened_path,
        temp_path=exact_layout.run_opened_path.with_name(
            exact_layout.run_opened_path.name + IMMUTABLE_TEMP_SUFFIX
        ),
        payload=run_opened_bytes,
        phases=_RUN_OPENED_PHASES,
    )
    owner._assert_activation_open()
    sample_states = {
        sequence: _MutableSampleState(
            identity=FrozenSampleIdentity(
                sequence=sequence,
                sample_id=sample_id,
            )
        )
        for sequence, sample_id in enumerate(FROZEN_HOLD7_SAMPLE_IDS, start=1)
    }
    return _Hold7PersistenceSession(
        layout=exact_layout,
        stage=owner._stage,
        approved_identity_hashes=owner._approved_identity_hashes,
        samples=sample_states,
    )


def create_deferred_persistence_callbacks(
    *,
    claim: FreshRunDirectoryClaim,
    stage: str,
    approved_identity_hashes: ApprovedIdentityHashes,
    exception_classifier: ProviderExceptionClassifier,
) -> DeferredHold7PersistenceCallbacks:
    if type(claim) is not FreshRunDirectoryClaim:
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.RUN_DIRECTORY_IDENTITY_CHANGED,
            phase=FailurePhase.PREFLIGHT,
        )
    _require_exact_layout(claim.layout)
    if (
        type(claim.base_directory_device) is not int
        or type(claim.base_directory_inode) is not int
    ):
        raise PersistenceFreshnessError(
            code=PersistenceErrorCode.RUN_DIRECTORY_IDENTITY_CHANGED,
            phase=FailurePhase.PREFLIGHT,
        )
    if type(stage) is not str or stage != OBSERVATION_STAGE:
        raise PersistenceIdentityError(
            code=PersistenceErrorCode.INVALID_STAGE,
            phase=FailurePhase.PREFLIGHT,
        )
    if type(approved_identity_hashes) is not ApprovedIdentityHashes:
        raise PersistenceIdentityError(
            code=PersistenceErrorCode.INVALID_IDENTITY_HASH,
            phase=FailurePhase.PREFLIGHT,
        )
    if not callable(exception_classifier):
        raise PersistenceStateConflictError(
            code=PersistenceErrorCode.PROVIDER_CLASSIFICATION_INVALID,
            phase=FailurePhase.PREFLIGHT,
        )
    return DeferredHold7PersistenceCallbacks(
        _token=_OWNER_TOKEN,
        claim=claim,
        stage=stage,
        approved_identity_hashes=approved_identity_hashes,
        exception_classifier=exception_classifier,
    )
