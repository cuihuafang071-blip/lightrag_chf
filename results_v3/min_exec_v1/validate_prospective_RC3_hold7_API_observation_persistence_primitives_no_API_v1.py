from __future__ import annotations

import argparse
import asyncio
from contextlib import contextmanager
from dataclasses import dataclass, fields
import hashlib
import json
import math
import os
from pathlib import Path
import stat
import sys
import threading
import time
from typing import Any, Callable, Iterator


VALIDATOR_MODULE_NAME = (
    "validate_prospective_RC3_hold7_API_observation_"
    "persistence_primitives_no_API_v1"
)
PERSISTENCE_MODULE_NAME = (
    "prospective_rc3_hold7_api_observation_persistence_primitives_v1"
)
EXECUTION_STAGE = (
    "bounded_prospective_RC3_hold7_API_observation_"
    "persistence_primitives_one_shot_no_API_validation_v1"
)
RESULT_SCHEMA_VERSION = (
    "prospective_rc3_persistence_primitives_no_api_validator_result_v1"
)
CASE_STATE_SCHEMA_VERSION = (
    "prospective_rc3_persistence_primitives_no_api_validator_case_state_v1"
)
INVENTORY_SCHEMA_VERSION = (
    "prospective_rc3_persistence_primitives_no_api_validator_"
    "artifact_inventory_v1"
)
RECEIPT_SCHEMA_VERSION = (
    "prospective_rc3_persistence_primitives_no_api_validator_"
    "one_shot_receipt_v1"
)
LOWER_SHA256_CHARS = frozenset("0123456789abcdef")
FROZEN_ORDER_SHA256 = (
    "4a42190803d70e224075f4d48364dd6482a0967613d9c158fff44c68e809197d"
)
FROZEN_SAMPLE_IDS = (
    "P30_NEW_01",
    "QV3_006",
    "P30_NEW_04",
    "QV3_013",
    "P30_NEW_03",
    "QV3_019",
    "P30_NEW_05",
)

FROZEN_INPUTS = {
    "persistence_module": (
        "results_v3/min_exec_v1/"
        "prospective_rc3_hold7_api_observation_persistence_primitives_v1.py",
        "66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05",
    ),
    "source_correction_note": (
        "results_v3/min_exec_v1/"
        "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
        "API_observation_v1_persistence_primitives_exception_mapping_"
        "source_correction_note.md",
        "6b985bf038b025e0745cf700e775ca11b429b97c048dbeed634f73d272a7a2d9",
    ),
    "static_review_v3": (
        "results_v3/min_exec_v1/"
        "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
        "API_observation_v1_persistence_primitives_complete_static_review_v3.md",
        "99ecdcc9cec66a0bc61940daa7fdb29a02207098977b538d9f38016633d6edba",
    ),
    "exception_mapping_plan": (
        "results_v3/min_exec_v1/"
        "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
        "API_observation_v1_persistence_primitives_exception_mapping_"
        "correction_plan.md",
        "b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17",
    ),
    "directory_fsync_clarification": (
        "results_v3/min_exec_v1/"
        "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
        "API_observation_v1_persistence_primitives_directory_fsync_"
        "error_contract_design_clarification.md",
        "abb2dcc404c79fb96834b78506dc4306f83077faf2b67531fccb1b672ee72a2a",
    ),
    "correction_v2": (
        "results_v3/min_exec_v1/"
        "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
        "API_observation_v1_persistence_primitives_interface_and_"
        "module_boundary_design_correction_v2.md",
        "57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e",
    ),
    "runner": (
        "run_evidence_constrained_path_tests_v3.py",
        "dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e",
    ),
    "validator_design": (
        "results_v3/min_exec_v1/"
        "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
        "API_observation_v1_persistence_primitives_no_API_validator_design.md",
        "1d49e53f77970ae7709ce2efded8fbb79771eb5367222a3621fe87b7954250cf",
    ),
}

ONE_SHOT_ROOT_RELATIVE = Path(
    "results_v3/min_exec_v1/"
    "prospective_RC3_hold7_API_observation_persistence_primitives_"
    "no_API_validator_v1_01"
)
RECEIPT_RELATIVE = Path(
    "results_v3/min_exec_v1/"
    "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
    "API_observation_v1_persistence_primitives_no_API_validator_"
    "one_shot_run_receipt.json"
)
STATIC_REVIEW_RELATIVE = Path(
    "results_v3/min_exec_v1/"
    "min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_"
    "API_observation_v1_persistence_primitives_no_API_validator_static_review.md"
)
VALIDATOR_SOURCE_RELATIVE = Path(
    "results_v3/min_exec_v1/"
    "validate_prospective_RC3_hold7_API_observation_"
    "persistence_primitives_no_API_v1.py"
)


persistence: Any = None


class ValidatorFailure(RuntimeError):
    def __init__(
        self,
        category: str,
        assertion_id: str,
        observed: object = None,
    ) -> None:
        super().__init__(category)
        self.category = category
        self.assertion_id = assertion_id
        self.observed = observed


class ProhibitedOperation(ValidatorFailure):
    pass


class LocalDefinitiveError(Exception):
    pass


class LocalTimeoutError(Exception):
    pass


class LocalCancellationError(asyncio.CancelledError):
    pass


class LocalConnectionError(Exception):
    pass


class LocalAcknowledgementError(Exception):
    pass


class LocalUnclassifiedError(Exception):
    pass


class LocalClassifierError(Exception):
    pass


@dataclass(frozen=True, slots=True)
class CaseSpec:
    ordinal: int
    case_id: str
    family: str
    purpose: str
    expected_exception_class: str | None
    expected_code: str | None
    expected_phase: str | None
    expected_commit_state: str | None
    expected_local_exception_tag: str | None
    expected_visible_prefix: str
    expected_owner_state: str | None
    expected_provider_state: str | None
    expected_sink_state: str | None
    expected_acknowledged: bool | None
    expected_injection_target_hits: int
    pass_predicates: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class SampleRuntimeObservation:
    sequence: int
    sample_id: str
    provider_state: str
    sink_state: str | None
    callback_acknowledged: bool


@dataclass(frozen=True, slots=True)
class InjectionRuntimeObservation:
    callable_name: str | None
    total_calls: int
    target_matches: int
    injected_actions: int
    aggregate_delta: int


@dataclass(frozen=True, slots=True)
class RuntimeObservation:
    exception_class: str | None
    code: str | None
    phase: str | None
    commit_state: str | None
    propagated_local_exception_tag: str | None
    visible_prefix: str
    owner_activation_state: str | None
    provider_state: str | None
    sink_state: str | None
    callback_acknowledged: bool | None
    injection_target_hits: int
    owner_failure_code: str | None
    owner_failure_phase: str | None
    owner_failure_commit_state: str | None
    owner_provider_terminal_code: str | None
    sample_observations: tuple[SampleRuntimeObservation, ...]
    visible_entries: tuple[str, ...]
    visible_conditions: tuple[str, ...]
    injection: InjectionRuntimeObservation


@dataclass(frozen=True, slots=True)
class ObservationSourcePlan:
    case_id: str
    visibility_domain: str
    visibility_variant: str
    lifecycle_selector: str


@dataclass(slots=True)
class CaseContext:
    spec: CaseSpec
    root: Path
    case_directory: Path
    counters: dict[str, int]
    injection_active: bool = False
    observation_owner: Any = None
    observation_layout: Any = None
    publication_receipt: Any = None
    injection_observation: InjectionRuntimeObservation | None = None


@dataclass(slots=True)
class OwnerFixture:
    context: CaseContext
    base: Path
    layout: Any
    claim: Any
    owner: Any
    envelope: Any
    sink: Any
    classifier_calls: dict[str, int]


@dataclass(slots=True)
class InjectionRecord:
    callable_name: str
    total_calls: int = 0
    target_matches: int = 0
    injected_actions: int = 0


def _spec(
    ordinal: int,
    case_id: str,
    family: str,
    purpose: str,
    exc: str | None = None,
    code: str | None = None,
    phase: str | None = None,
    commit: str | None = None,
    local: str | None = None,
    prefix: str = "Q0",
    owner: str | None = None,
    provider: str | None = None,
    sink: str | None = None,
    ack: bool | None = None,
    injection: int = 0,
    predicates: tuple[str, ...] = (),
) -> CaseSpec:
    return CaseSpec(
        ordinal=ordinal,
        case_id=case_id,
        family=family,
        purpose=purpose,
        expected_exception_class=exc,
        expected_code=code,
        expected_phase=phase,
        expected_commit_state=commit,
        expected_local_exception_tag=local,
        expected_visible_prefix=prefix,
        expected_owner_state=owner,
        expected_provider_state=provider,
        expected_sink_state=sink,
        expected_acknowledged=ack,
        expected_injection_target_hits=injection,
        pass_predicates=predicates,
    )


CASE_SPECS = (
    _spec(1, "A001", "A", "frozen_identity_order", predicates=("exact_order",)),
    _spec(2, "A002", "A", "relative_base", "PersistenceFreshnessError", "invalid_base_directory", "preflight"),
    _spec(3, "A003", "A", "dotdot_base", "PersistenceFreshnessError", "invalid_base_directory", "preflight"),
    _spec(4, "A004", "A", "invalid_run_id", "PersistenceIdentityError", "invalid_frozen_run_id", "preflight"),
    _spec(5, "A005", "A", "invalid_fingerprint", "PersistenceIdentityError", "request_fingerprint_invalid", "preflight"),
    _spec(6, "A006", "A", "wrong_pair", "PersistenceOrderError", "sample_identity_invalid", "preflight"),
    _spec(7, "A007", "A", "fresh_preflight", prefix="Q0", predicates=("claim_inode", "no_creation")),
    _spec(8, "A008", "A", "nonfresh_preflight", "PersistenceFreshnessError", "run_directory_not_fresh", "preflight", prefix="R0"),
    _spec(9, "A009", "A", "base_symlink", "PersistenceFreshnessError", "artifact_symlink", "preflight"),
    _spec(10, "A010", "A", "receipt_symlink", "PersistenceFreshnessError", "artifact_symlink", "preflight"),
    _spec(11, "A011", "A", "factory_no_io", owner="unactivated", predicates=("inventory_equal", "all_unstarted")),
    _spec(12, "A012", "A", "activation_missing_run", "PersistenceFreshnessError", "run_directory_missing", "run_directory_creation", prefix="Q0", owner="failed"),
    _spec(13, "A013", "A", "activation_run_symlink", "PersistenceFreshnessError", "run_directory_symlink", "run_directory_creation", prefix="R0", owner="failed"),
    _spec(14, "A014", "A", "activation_success", prefix="RR1", owner="active", provider="returned_raw"),
    _spec(15, "B001", "B", "callback_identity", owner="unactivated", predicates=("same_bound_objects",)),
    _spec(16, "B002", "B", "shared_owner_session", prefix="RR1", owner="active", provider="returned_raw"),
    _spec(17, "B003", "B", "sink_before_activation", "PersistenceStateConflictError", "sink_before_activation", "post_controller_binding", owner="failed"),
    _spec(18, "B004", "B", "reordered_first_provider", "PersistenceOrderError", "sequence_out_of_order", "intent_publication", prefix="R0", owner="failed"),
    _spec(19, "B005", "B", "duplicate_provider", "PersistenceStateConflictError", "provider_state_conflict", "intent_publication", prefix="RR1", owner="failed"),
    _spec(20, "B006", "B", "next_before_ack", "PersistenceOrderError", "sequence_out_of_order", "intent_publication", prefix="RR1", owner="failed"),
    _spec(21, "B007", "B", "duplicate_sink", "PersistenceOrderError", "sequence_out_of_order", "post_controller_binding", prefix="ACK1", owner="failed"),
    _spec(22, "B008", "B", "concurrent_first_activation", "PersistenceStateConflictError", "deferred_activation_concurrent", "run_directory_creation", prefix="R0", owner="failed", injection=1, predicates=("outer_deferred_owner_failed",)),
    _spec(23, "B009", "B", "reentrant_first_activation", "PersistenceStateConflictError", "deferred_activation_concurrent", "run_directory_creation", prefix="R0", owner="failed", injection=1, predicates=("outer_deferred_owner_failed",)),
    _spec(24, "B010", "B", "activation_failure_latches", "PersistencePublicationError", "temp_create_failed", "run_directory_creation", prefix="R0", owner="failed", injection=1),
    _spec(25, "B011", "B", "later_call_latched", "PersistenceStateConflictError", "deferred_owner_failed", "run_directory_creation", owner="failed", predicates=("original_missing_retained",)),
    _spec(26, "C001", "C", "seven_complete_local", prefix="ACK7", owner="active", sink="callback_acknowledged", ack=True),
    _spec(27, "C002", "C", "intent_before_invoking", "PersistencePublicationError", "temp_create_failed", "invoking_publication", prefix="I1", owner="failed", injection=1),
    _spec(28, "C003", "C", "exactly_one_same_string", prefix="RR1", owner="active", provider="returned_raw", predicates=("same_string_object",)),
    _spec(29, "C004", "C", "definitive_failed", local="definitive", prefix="PF1", owner="failed", provider="failed"),
    _spec(30, "C005", "C", "timeout_unknown", local="timeout", prefix="PU1", owner="failed", provider="unknown"),
    _spec(31, "C006", "C", "cancellation_unknown", local="cancellation", prefix="PU1", owner="failed", provider="unknown"),
    _spec(32, "C007", "C", "connection_unknown", local="connection", prefix="PU1", owner="failed", provider="unknown"),
    _spec(33, "C008", "C", "ack_unknown", local="acknowledgement", prefix="PU1", owner="failed", provider="unknown"),
    _spec(34, "C009", "C", "unclassified_unknown", local="unclassified", prefix="PU1", owner="failed", provider="unknown"),
    _spec(35, "C010", "C", "classifier_raises", "PersistenceStateConflictError", "provider_classification_invalid", "provider_unknown", prefix="PU1", owner="failed"),
    _spec(36, "C011", "C", "classifier_illegal_return", "PersistenceStateConflictError", "provider_classification_invalid", "provider_unknown", prefix="PU1", owner="failed"),
    _spec(37, "C012", "C", "empty_return", "PersistenceStateConflictError", "provider_return_invalid", "raw_callback_return", prefix="PU1", owner="failed"),
    _spec(38, "C013", "C", "nonstr_return", "PersistenceStateConflictError", "provider_return_invalid", "raw_callback_return", prefix="PU1", owner="failed"),
    _spec(39, "C014", "C", "terminal_mutex_no_retry", local="definitive", prefix="PF1", owner="failed", provider="failed", predicates=("terminal_mutex", "later_unstarted")),
    _spec(40, "D001", "D", "raw_exact_canonical", prefix="RR1", predicates=("raw_sha", "payload_sha", "bindings")),
    _spec(41, "D002", "D", "raw_missing", "PersistenceBindingError", "raw_binding_missing", "post_controller_binding", prefix="V1", owner="failed"),
    _spec(42, "D003", "D", "raw_duplicate_identity", "PersistenceBindingError", "raw_binding_duplicate", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(43, "D004", "D", "competing_failed", "PersistenceBindingError", "raw_binding_duplicate", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(44, "D005", "D", "competing_unknown", "PersistenceBindingError", "raw_binding_duplicate", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(45, "D006", "D", "terminal_temp", "PersistenceFreshnessError", "artifact_temp_exists", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(46, "D007", "D", "raw_symlink", "PersistenceFreshnessError", "artifact_symlink", "post_controller_binding", prefix="RR1*", owner="failed"),
    _spec(47, "D008", "D", "raw_file_sha_tamper", "PersistenceHashMismatchError", "raw_event_hash_mismatch", "post_controller_binding", prefix="RR1*", owner="failed"),
    _spec(48, "D009", "D", "raw_fingerprint_tamper", "PersistenceHashMismatchError", "raw_event_hash_mismatch", "post_controller_binding", prefix="RR1*", owner="failed"),
    _spec(49, "D010", "D", "raw_answer_tamper", "PersistenceHashMismatchError", "raw_event_hash_mismatch", "post_controller_binding", prefix="RR1*", owner="failed"),
    _spec(50, "D011", "D", "snapshot_sha_invalid", "PersistenceHashMismatchError", "snapshot_sha_invalid", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(51, "D012", "D", "snapshot_sha_mismatch", "PersistenceHashMismatchError", "snapshot_sha_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(52, "D013", "D", "snapshot_utf8", "PersistenceSerializationError", "snapshot_utf8_invalid", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(53, "D014", "D", "snapshot_json", "PersistenceSerializationError", "snapshot_json_invalid", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(54, "D015", "D", "snapshot_duplicate_key", "PersistenceSerializationError", "snapshot_json_invalid", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(55, "D016", "D", "snapshot_nonfinite", "PersistenceSerializationError", "snapshot_json_invalid", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(56, "D017", "D", "snapshot_nonobject", "PersistenceSerializationError", "snapshot_json_invalid", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(57, "D018", "D", "snapshot_top_keys", "PersistenceBindingError", "snapshot_schema_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(58, "D019", "D", "snapshot_schema", "PersistenceBindingError", "snapshot_schema_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(59, "D020", "D", "snapshot_source_map", "PersistenceBindingError", "snapshot_source_map_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(60, "D021", "D", "snapshot_sample", "PersistenceBindingError", "snapshot_sample_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(61, "D022", "D", "snapshot_66_missing", "PersistenceBindingError", "snapshot_schema_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(62, "D023", "D", "snapshot_66_extra", "PersistenceBindingError", "snapshot_schema_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(63, "D024", "D", "snapshot_66_order", "PersistenceBindingError", "snapshot_schema_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(64, "D025", "D", "snapshot_raw_alias", "PersistenceHashMismatchError", "raw_answer_hash_mismatch", "post_controller_binding", prefix="RR1", owner="failed"),
    _spec(65, "D026", "D", "binding_consumed", "PersistenceStateConflictError", "raw_binding_consumed", "post_controller_binding", prefix="ACK1"),
    _spec(66, "D027", "D", "second_sink", "PersistenceOrderError", "sequence_out_of_order", "post_controller_binding", prefix="ACK1", owner="failed"),
    _spec(67, "D028", "D", "snapshot_exact_splice", prefix="ACK1", sink="callback_acknowledged", ack=True),
    _spec(68, "D029", "D", "closed_18_15_7", prefix="ACK1", sink="callback_acknowledged", ack=True),
    _spec(69, "E001", "E", "preexisting_final", "PersistencePublicationError", "artifact_final_exists", "sink_final_link"),
    _spec(70, "E002", "E", "preexisting_temp", "PersistencePublicationError", "artifact_temp_exists", "sink_temp_write"),
    _spec(71, "E003", "E", "publisher_parent_symlink", "PersistencePublicationError", "artifact_symlink", "sink_temp_write"),
    _spec(72, "E004", "E", "publisher_temp_symlink", "PersistencePublicationError", "artifact_symlink", "sink_temp_write"),
    _spec(73, "E005", "E", "publisher_final_symlink", "PersistencePublicationError", "artifact_symlink", "sink_final_link"),
    _spec(74, "E006", "E", "activation_events_symlink", "PersistenceFreshnessError", "artifact_symlink", "run_directory_creation", prefix="R0", owner="failed"),
    _spec(75, "E007", "E", "activation_run_opened_symlink", "PersistenceFreshnessError", "artifact_symlink", "run_directory_creation", prefix="R0", owner="failed"),
    _spec(76, "E008", "E", "activation_run_opened_temp_symlink", "PersistenceFreshnessError", "artifact_symlink", "run_directory_creation", prefix="R0", owner="failed"),
    _spec(77, "E009", "E", "sample_directory_symlink", "PersistenceFreshnessError", "artifact_symlink", "intent_publication", prefix="E0", owner="failed", injection=1),
    _spec(78, "E010", "E", "hardlink_race", "PersistencePublicationError", "final_link_collision", "sink_final_link", "temp_written", prefix="GT", injection=1),
    _spec(79, "E011", "E", "temp_create_failure", "PersistencePublicationError", "temp_create_failed", "sink_temp_write", prefix="Q0", injection=1),
    _spec(80, "E012", "E", "short_write_loop", prefix="GD", injection=1),
    _spec(81, "E013", "E", "temp_write_failure", "PersistencePublicationError", "temp_write_failed", "sink_temp_write", prefix="GT", injection=1),
    _spec(82, "E014", "E", "file_fsync_failure", "PersistencePublicationError", "temp_fsync_failed", "sink_temp_write", prefix="GT", injection=1),
    _spec(83, "E015", "E", "temp_verification_failure", "PersistencePublicationError", "temp_write_failed", "sink_temp_write", prefix="GT", injection=1),
    _spec(84, "E016", "E", "final_link_failure", "PersistencePublicationError", "final_link_failed", "sink_final_link", "temp_written", prefix="GT", injection=1),
    _spec(85, "E017", "E", "final_verification_failure", "PersistenceCommitUnknownError", "final_link_failed", "sink_final_link", "final_link_published", prefix="GL", injection=1),
    _spec(86, "E018", "E", "parent_fsync_failure", "PersistenceCommitUnknownError", "parent_fsync_failed", "sink_parent_fsync", "final_link_published", prefix="GL", injection=1),
    _spec(87, "E019", "E", "temp_cleanup_failure", "PersistenceCommitUnknownError", "temp_cleanup_failed", "sink_callback_ack", "parent_fsync_confirmed", prefix="GDT", injection=1),
    _spec(88, "E020", "E", "cleanup_fsync_failure", "PersistenceCommitUnknownError", "cleanup_parent_fsync_failed", "sink_callback_ack", "parent_fsync_confirmed", prefix="GD", injection=1),
    _spec(89, "E021", "E", "mkdir_failure", "PersistencePublicationError", "temp_create_failed", "run_directory_creation", injection=1),
    _spec(90, "E022", "E", "mkdir_parent_fsync_run", "PersistenceCommitUnknownError", "parent_fsync_failed", "run_directory_creation", injection=1),
    _spec(91, "E023", "E", "mkdir_parent_fsync_intent", "PersistenceCommitUnknownError", "parent_fsync_failed", "intent_publication", injection=1),
    _spec(92, "E024", "E", "publisher_success", prefix="GD", predicates=("receipt_inode_sha_size",)),
    _spec(93, "F001", "F", "temp_written_boundary", "PersistencePublicationError", "final_link_failed", "sink_final_link", "temp_written", prefix="GT", injection=1),
    _spec(94, "F002", "F", "final_link_boundary", "PersistenceCommitUnknownError", "parent_fsync_failed", "sink_parent_fsync", "final_link_published", prefix="GL", injection=1),
    _spec(95, "F003", "F", "parent_confirmed_boundary", "PersistenceCommitUnknownError", "temp_cleanup_failed", "sink_callback_ack", "parent_fsync_confirmed", prefix="GDT", injection=1),
    _spec(96, "F004", "F", "callback_ack_boundary", prefix="ACK1", owner="active", sink="callback_acknowledged", ack=True),
    _spec(97, "F005", "F", "visible_final_no_upgrade", "PersistenceCommitUnknownError", "parent_fsync_failed", "sink_parent_fsync", "final_link_published", prefix="GL", owner="failed", sink="final_link_published", ack=False, injection=1),
    _spec(98, "F006", "F", "partial_not_success", local="definitive", prefix="PF1", owner="failed", provider="failed", predicates=("partial_not_success",)),
    _spec(99, "F007", "F", "seven_pass_name_boundary", prefix="ACK7", owner="active", sink="callback_acknowledged", ack=True, predicates=("validator_only_claim",)),
)


OBSERVATION_SOURCE_PLANS = (
    ObservationSourcePlan("A001", "case", "no_planned_run", "NONE"),
    ObservationSourcePlan("A002", "case", "relative_base_rejected", "NONE"),
    ObservationSourcePlan("A003", "case", "dotdot_base_rejected", "NONE"),
    ObservationSourcePlan("A004", "case", "run_id_rejected", "NONE"),
    ObservationSourcePlan("A005", "case", "fingerprint_rejected", "NONE"),
    ObservationSourcePlan("A006", "case", "identity_pair_rejected", "NONE"),
    ObservationSourcePlan("A007", "standard", "planned_run_absent", "NONE"),
    ObservationSourcePlan("A008", "standard", "run_directory_collision", "NONE"),
    ObservationSourcePlan("A009", "case", "base_symlink", "NONE"),
    ObservationSourcePlan("A010", "case", "receipt_symlink", "NONE"),
    ObservationSourcePlan("A011", "standard", "planned_run_absent", "S1"),
    ObservationSourcePlan("A012", "standard", "planned_run_absent", "S1"),
    ObservationSourcePlan("A013", "standard", "run_directory_symlink", "S1"),
    ObservationSourcePlan("A014", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("B001", "standard", "planned_run_absent", "S1"),
    ObservationSourcePlan("B002", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("B003", "standard", "planned_run_absent", "S1"),
    ObservationSourcePlan("B004", "standard", "exact_standard", "S2"),
    ObservationSourcePlan("B005", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("B006", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("B007", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("B008", "standard", "activation_events_residual", "S1"),
    ObservationSourcePlan("B009", "standard", "activation_events_residual", "S1"),
    ObservationSourcePlan("B010", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("B011", "standard", "planned_run_absent", "S1"),
    ObservationSourcePlan("C001", "standard", "exact_standard", "ALL7"),
    ObservationSourcePlan("C002", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C003", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C004", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C005", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C006", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C007", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C008", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C009", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C010", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C011", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C012", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C013", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("C014", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D001", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D002", "standard", "raw_removed", "S1"),
    ObservationSourcePlan("D003", "standard", "duplicate_raw", "S1"),
    ObservationSourcePlan("D004", "standard", "failed_competitor", "S1"),
    ObservationSourcePlan("D005", "standard", "unknown_competitor", "S1"),
    ObservationSourcePlan("D006", "standard", "terminal_temp", "S1"),
    ObservationSourcePlan("D007", "standard", "raw_symlink", "S1"),
    ObservationSourcePlan("D008", "standard", "raw_invalid", "S1"),
    ObservationSourcePlan("D009", "standard", "raw_invalid", "S1"),
    ObservationSourcePlan("D010", "standard", "raw_invalid", "S1"),
    ObservationSourcePlan("D011", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D012", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D013", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D014", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D015", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D016", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D017", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D018", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D019", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D020", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D021", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D022", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D023", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D024", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D025", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D026", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D027", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D028", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("D029", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("E001", "generic", "preexisting_final", "NONE"),
    ObservationSourcePlan("E002", "generic", "preexisting_temp", "NONE"),
    ObservationSourcePlan("E003", "generic", "parent_symlink", "NONE"),
    ObservationSourcePlan("E004", "generic", "temp_symlink", "NONE"),
    ObservationSourcePlan("E005", "generic", "final_symlink", "NONE"),
    ObservationSourcePlan("E006", "standard", "events_symlink", "S1"),
    ObservationSourcePlan("E007", "standard", "run_opened_symlink", "S1"),
    ObservationSourcePlan("E008", "standard", "run_opened_temp_symlink", "S1"),
    ObservationSourcePlan("E009", "standard", "sample_directory_symlink", "S1"),
    ObservationSourcePlan("E010", "generic", "hardlink_race", "NONE"),
    ObservationSourcePlan("E011", "generic", "empty_generic", "NONE"),
    ObservationSourcePlan("E012", "generic", "published_generic", "NONE"),
    ObservationSourcePlan("E013", "generic", "temp_residual", "NONE"),
    ObservationSourcePlan("E014", "generic", "temp_residual", "NONE"),
    ObservationSourcePlan("E015", "generic", "temp_residual", "NONE"),
    ObservationSourcePlan("E016", "generic", "temp_residual", "NONE"),
    ObservationSourcePlan("E017", "generic", "linked_unconfirmed", "NONE"),
    ObservationSourcePlan("E018", "generic", "linked_unconfirmed", "NONE"),
    ObservationSourcePlan("E019", "generic", "cleanup_incomplete", "NONE"),
    ObservationSourcePlan("E020", "generic", "cleanup_fsync_unknown", "NONE"),
    ObservationSourcePlan("E021", "directory", "target_absent", "NONE"),
    ObservationSourcePlan("E022", "directory", "target_visible", "NONE"),
    ObservationSourcePlan("E023", "directory", "target_visible", "NONE"),
    ObservationSourcePlan("E024", "generic", "published_generic", "NONE"),
    ObservationSourcePlan("F001", "generic", "temp_residual", "NONE"),
    ObservationSourcePlan("F002", "generic", "linked_unconfirmed", "NONE"),
    ObservationSourcePlan("F003", "generic", "cleanup_incomplete", "NONE"),
    ObservationSourcePlan("F004", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("F005", "standard", "sink_linked_unconfirmed", "S1"),
    ObservationSourcePlan("F006", "standard", "exact_standard", "S1"),
    ObservationSourcePlan("F007", "standard", "exact_standard", "ALL7"),
)


SNAPSHOT_FIELDS = (
    "record", "triples", "paths", "topic_hints", "v3_2_gate_context",
    "v3_2_gate_status", "v3_2_primary_evidence_hit",
    "v3_2_semantic_fail_count", "v3_2_manual_scoring_ready",
    "v3_2_hard_narrowing_removed_ids", "v3_2_direct_prompt_evidence_ids",
    "v3_2_blocked_ids_present_in_prompt", "p30_new_05_minimal_fix_applied",
    "p30_new_05_filtered_or_demoted_ids", "p30_new_05_fix_reason",
    "raw_top_triples", "raw_top_paths", "reranked_top_triples",
    "reranked_top_paths", "min_rerank_score",
    "evidence_traceability_gate_applied", "prompt", "answer",
    "citation_constraint_version", "raw_citation_constraint_audit",
    "alias_map", "raw_alias_answer", "detected_aliases", "valid_aliases",
    "invalid_aliases", "malformed_aliases", "direct_global_ids_detected",
    "canonical_citations", "canonical_answer", "rendered_answer",
    "citation_constraint_status", "citation_constraint_blocking",
    "citation_constraint_failure_reasons",
    "citation_format_recoverability_audit_version",
    "citation_format_recoverability_status",
    "citation_format_recoverability_edits",
    "recoverable_citation_validation_answer",
    "recoverable_surface_citation_status",
    "recoverable_surface_citation_failure_reasons",
    "prompt_global_id_leakage_detected", "prompt_global_id_leakage_terms",
    "citation_retry_effective_enabled", "citation_retry_disabled_reason",
    "retry_on_invalid_ids", "max_id_retry", "initial_answer",
    "initial_evidence_check", "retry_attempts", "final_answer",
    "final_evidence_check", "id_retry_status", "non_evidence_risks",
    "evidence_check", "skeleton_template_audit",
    "v3_4_skeleton_template_audit", "canonicalization_audit",
    "v3_3_boundary_canonicalization_audit", "method_controller_audit",
    "elapsed_seconds", "dry_run", "rc1_generation_audit",
)

SNAPSHOT_ARRAY_FIELDS = frozenset({
    "triples", "paths", "topic_hints", "v3_2_gate_context",
    "v3_2_hard_narrowing_removed_ids", "v3_2_direct_prompt_evidence_ids",
    "p30_new_05_filtered_or_demoted_ids", "raw_top_triples",
    "raw_top_paths", "reranked_top_triples", "reranked_top_paths",
    "detected_aliases", "valid_aliases", "invalid_aliases",
    "malformed_aliases", "direct_global_ids_detected", "canonical_citations",
    "citation_constraint_failure_reasons",
    "citation_format_recoverability_edits",
    "recoverable_surface_citation_failure_reasons",
    "prompt_global_id_leakage_terms", "non_evidence_risks",
})
SNAPSHOT_OBJECT_FIELDS = frozenset({
    "raw_citation_constraint_audit", "alias_map", "initial_evidence_check",
    "final_evidence_check", "evidence_check", "skeleton_template_audit",
    "v3_4_skeleton_template_audit", "canonicalization_audit",
    "v3_3_boundary_canonicalization_audit", "method_controller_audit",
})
SNAPSHOT_BOOL_FIELDS = frozenset({
    "v3_2_primary_evidence_hit", "v3_2_manual_scoring_ready",
    "v3_2_blocked_ids_present_in_prompt", "p30_new_05_minimal_fix_applied",
    "evidence_traceability_gate_applied", "citation_constraint_blocking",
    "prompt_global_id_leakage_detected", "citation_retry_effective_enabled",
    "retry_on_invalid_ids", "dry_run",
})
SNAPSHOT_INT_FIELDS = frozenset({
    "v3_2_semantic_fail_count", "max_id_retry", "retry_attempts",
})


PROHIBITED_COUNT_KEYS = (
    "provider_api_calls", "network_calls", "retrieval_calls",
    "generation_calls", "runner_imports", "controller_imports",
    "taxonomy_imports", "evaluation_imports", "protocol_imports",
    "provider_wrapper_imports", "other_project_module_imports",
    "third_party_imports", "environment_value_reads", "secret_reads",
    "historical_artifact_reads", "historical_artifact_writes",
    "prospective_API_run_directory_creations", "source_file_mutations",
    "repair_attempts", "resume_attempts", "retry_attempts",
    "pytest_invocations", "subprocess_or_shell_calls",
)

OPERATION_COUNT_KEYS = (
    "cases_planned", "cases_started", "cases_passed", "cases_failed",
    "cases_not_run", "owner_constructions", "provider_envelope_calls",
    "sink_calls", "local_thunk_calls", "classifier_calls",
    "snapshot_constructions", "generic_publisher_calls",
    "directory_helper_calls", "injection_wrappers_installed",
    "injection_wrappers_restored", "injection_target_hits",
    "inventory_files_hashed",
)


def _require(condition: bool, assertion_id: str, observed: object = None) -> None:
    if not condition:
        raise ValidatorFailure("assertion_mismatch", assertion_id, observed)


def _is_lower_sha256(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and set(value) <= LOWER_SHA256_CHARS
    )


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _canonical_json_bytes(value: object) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def _lstat_optional(path: Path) -> os.stat_result | None:
    try:
        return os.lstat(path)
    except FileNotFoundError:
        return None


def _require_real_directory(path: Path, assertion_id: str) -> os.stat_result:
    info = _lstat_optional(path)
    _require(info is not None, assertion_id + ".missing")
    assert info is not None
    _require(not stat.S_ISLNK(info.st_mode), assertion_id + ".symlink")
    _require(stat.S_ISDIR(info.st_mode), assertion_id + ".not_directory")
    return info


def _require_regular_file(path: Path, assertion_id: str) -> os.stat_result:
    info = _lstat_optional(path)
    _require(info is not None, assertion_id + ".missing")
    assert info is not None
    _require(not stat.S_ISLNK(info.st_mode), assertion_id + ".symlink")
    _require(stat.S_ISREG(info.st_mode), assertion_id + ".not_regular")
    return info


def _read_file_no_follow(path: Path) -> bytes:
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags)
    chunks: list[bytes] = []
    try:
        info = os.fstat(fd)
        _require(stat.S_ISREG(info.st_mode), "read_file.not_regular")
        while True:
            chunk = os.read(fd, 1024 * 1024)
            if not chunk:
                break
            chunks.append(chunk)
    finally:
        os.close(fd)
    return b"".join(chunks)


def _sha256_file_no_follow(path: Path) -> tuple[str, int, os.stat_result]:
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags)
    digest = hashlib.sha256()
    count = 0
    try:
        info = os.fstat(fd)
        _require(stat.S_ISREG(info.st_mode), "hash_file.not_regular")
        while True:
            chunk = os.read(fd, 1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
            count += len(chunk)
    finally:
        os.close(fd)
    return digest.hexdigest(), count, info


def _hash_frozen_file(project_root: Path, relative: str, expected: str) -> str:
    path = project_root / relative
    info = _lstat_optional(path)
    _require(info is not None, "identity.missing", relative)
    assert info is not None
    _require(not stat.S_ISLNK(info.st_mode), "identity.symlink", relative)
    _require(stat.S_ISREG(info.st_mode), "identity.not_regular", relative)
    observed, size, opened = _sha256_file_no_follow(path)
    _require(opened.st_dev == info.st_dev, "identity.device_changed", relative)
    _require(opened.st_ino == info.st_ino, "identity.inode_changed", relative)
    _require(size == info.st_size, "identity.size_changed", relative)
    _require(observed == expected, "identity.sha_mismatch", relative)
    return observed


def _full_write(fd: int, payload: bytes) -> None:
    view = memoryview(payload)
    while view:
        written = os.write(fd, view)
        if written <= 0:
            raise OSError("validator_incomplete_write")
        view = view[written:]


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


def _atomic_no_replace_json(path: Path, value: object) -> tuple[str, int]:
    payload = _canonical_json_bytes(value)
    expected_sha = _sha256_bytes(payload)
    parent = path.parent
    _require_real_directory(parent, "writer.parent")
    temp = path.with_name(path.name + ".tmp")
    _require(_lstat_optional(path) is None, "writer.final_exists", path.name)
    _require(_lstat_optional(temp) is None, "writer.temp_exists", temp.name)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    flags |= getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(temp, flags, 0o600)
    try:
        _full_write(fd, payload)
        os.fsync(fd)
        temp_fd_info = os.fstat(fd)
        _require(stat.S_ISREG(temp_fd_info.st_mode), "writer.temp_not_regular")
        _require(temp_fd_info.st_size == len(payload), "writer.temp_size")
        _require(temp_fd_info.st_nlink == 1, "writer.temp_link_count")
    finally:
        os.close(fd)
    temp_sha, temp_size, temp_info = _sha256_file_no_follow(temp)
    _require(temp_sha == expected_sha, "writer.temp_sha")
    _require(temp_size == len(payload), "writer.temp_read_size")
    _require(temp_info.st_dev == temp_fd_info.st_dev, "writer.temp_device")
    _require(temp_info.st_ino == temp_fd_info.st_ino, "writer.temp_inode")
    os.link(temp, path, follow_symlinks=False)
    final_sha, final_size, final_info = _sha256_file_no_follow(path)
    _require(final_info.st_dev == temp_info.st_dev, "writer.final_device")
    _require(final_info.st_ino == temp_info.st_ino, "writer.final_inode")
    _require(final_sha == expected_sha, "writer.final_sha")
    _require(final_size == len(payload), "writer.final_size")
    _fsync_directory(parent)
    cleanup_info = os.lstat(temp)
    _require(cleanup_info.st_dev == temp_info.st_dev, "writer.cleanup_device")
    _require(cleanup_info.st_ino == temp_info.st_ino, "writer.cleanup_inode")
    os.unlink(temp)
    _fsync_directory(parent)
    return expected_sha, len(payload)


def _fixture_write_new(path: Path, payload: bytes) -> None:
    _require(_lstat_optional(path) is None, "fixture.final_exists", path.name)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    flags |= getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags, 0o600)
    try:
        _full_write(fd, payload)
        os.fsync(fd)
    finally:
        os.close(fd)
    _fsync_directory(path.parent)


def _fixture_overwrite(path: Path, payload: bytes) -> None:
    flags = os.O_WRONLY | os.O_TRUNC
    flags |= getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags)
    try:
        _full_write(fd, payload)
        os.fsync(fd)
    finally:
        os.close(fd)
    _fsync_directory(path.parent)


def _spec_to_object(spec: CaseSpec) -> dict[str, object]:
    return {
        field.name: getattr(spec, field.name)
        for field in fields(CaseSpec)
    }


def _stable_error_object(error: BaseException) -> dict[str, object]:
    if isinstance(error, persistence.PersistencePrimitiveError):
        return {
            "exception_class": type(error).__name__,
            "code": error.code.value,
            "phase": error.phase.value,
            "commit_state": (
                error.commit_state.value
                if error.commit_state is not None
                else None
            ),
        }
    return {
        "exception_class": type(error).__name__,
        "code": None,
        "phase": None,
        "commit_state": None,
    }


def _expect_persistence_error(
    spec: CaseSpec,
    action: Callable[[], object],
    *,
    expected_class: str | None = None,
    expected_code: str | None = None,
    expected_phase: str | None = None,
    expected_commit: str | None = None,
) -> dict[str, object]:
    try:
        action()
    except BaseException as error:
        _require(
            isinstance(error, persistence.PersistencePrimitiveError),
            spec.case_id + ".unexpected_exception_type",
            type(error).__name__,
        )
        observed = _stable_error_object(error)
        _require(
            observed["exception_class"] == (expected_class or spec.expected_exception_class),
            spec.case_id + ".exception_class",
            observed,
        )
        _require(
            observed["code"] == (expected_code or spec.expected_code),
            spec.case_id + ".error_code",
            observed,
        )
        _require(
            observed["phase"] == (expected_phase or spec.expected_phase),
            spec.case_id + ".phase",
            observed,
        )
        required_commit = (
            expected_commit
            if expected_commit is not None
            else spec.expected_commit_state
        )
        _require(
            observed["commit_state"] == required_commit,
            spec.case_id + ".commit_state",
            observed,
        )
        return observed
    raise ValidatorFailure("expected_exception_missing", spec.case_id + ".raise")


def _expect_same_local_exception(
    spec: CaseSpec,
    action: Callable[[], object],
    expected: BaseException,
) -> dict[str, object]:
    try:
        action()
    except BaseException as error:
        _require(error is expected, spec.case_id + ".local_exception_identity")
        local_tags = {
            LocalDefinitiveError: "definitive",
            LocalTimeoutError: "timeout",
            LocalCancellationError: "cancellation",
            LocalConnectionError: "connection",
            LocalAcknowledgementError: "acknowledgement",
            LocalUnclassifiedError: "unclassified",
        }
        local_tag = local_tags.get(type(error))
        _require(
            local_tag is not None,
            spec.case_id + ".local_exception_tag_unrecognized",
            type(error).__name__,
        )
        return {
            "exception_class": type(error).__name__,
            "code": None,
            "phase": None,
            "commit_state": None,
            "local_exception_tag": local_tag,
        }
    raise ValidatorFailure("expected_exception_missing", spec.case_id + ".raise")


def _approved_hashes() -> Any:
    values: dict[str, str] = {}
    for field in fields(persistence.ApprovedIdentityHashes):
        values[field.name] = _sha256_bytes(
            ("validator-local:" + field.name).encode("utf-8")
        )
    values["runner_sha256"] = FROZEN_INPUTS["runner"][1]
    values["persistence_module_sha256"] = FROZEN_INPUTS["persistence_module"][1]
    return persistence.ApprovedIdentityHashes(**values)


def _default_classifier(
    calls: dict[str, int],
    context: CaseContext,
) -> Callable[[BaseException], Any]:
    def classify(error: BaseException) -> Any:
        calls["count"] += 1
        context.counters["classifier_calls"] += 1
        if type(error) is LocalDefinitiveError:
            return persistence.ProviderFailureDisposition(
                state=persistence.ProviderEventState.FAILED,
                code=persistence.ProviderTerminalCode.DEFINITIVE_FAILURE,
            )
        if type(error) is LocalTimeoutError:
            code = persistence.ProviderTerminalCode.TIMEOUT_UNKNOWN
        elif type(error) is LocalCancellationError:
            code = persistence.ProviderTerminalCode.CANCELLATION_UNKNOWN
        elif type(error) is LocalConnectionError:
            code = persistence.ProviderTerminalCode.CONNECTION_UNKNOWN
        elif type(error) is LocalAcknowledgementError:
            code = persistence.ProviderTerminalCode.ACKNOWLEDGEMENT_UNKNOWN
        else:
            code = persistence.ProviderTerminalCode.UNCLASSIFIED_UNKNOWN
        return persistence.ProviderFailureDisposition(
            state=persistence.ProviderEventState.UNKNOWN,
            code=code,
        )
    return classify


def _make_base(context: CaseContext) -> Path:
    base = context.case_directory / "base"
    os.mkdir(base, 0o700)
    return base


def _register_owner_observation_subject(
    context: CaseContext,
    owner: Any,
    layout: Any,
) -> None:
    _require(
        context.observation_owner is None,
        context.spec.case_id + ".observation_owner_already_registered",
    )
    _require(
        context.observation_layout is None,
        context.spec.case_id + ".observation_layout_already_registered",
    )
    context.observation_owner = owner
    context.observation_layout = layout


def _plan_claim_owner(
    context: CaseContext,
    *,
    classifier: Callable[[BaseException], Any] | None = None,
) -> OwnerFixture:
    base = _make_base(context)
    layout = persistence.plan_fresh_isolated_run_directory(
        base_directory=base,
        frozen_run_id="validator_" + context.spec.case_id.lower(),
    )
    claim = persistence.preflight_fresh_isolated_run_directory(layout=layout)
    classifier_calls = {"count": 0}
    selected = classifier or _default_classifier(classifier_calls, context)
    owner = persistence.create_deferred_persistence_callbacks(
        claim=claim,
        stage=persistence.OBSERVATION_STAGE,
        approved_identity_hashes=_approved_hashes(),
        exception_classifier=selected,
    )
    context.counters["owner_constructions"] += 1
    fixture = OwnerFixture(
        context=context,
        base=base,
        layout=layout,
        claim=claim,
        owner=owner,
        envelope=owner.provider_call_envelope(),
        sink=owner.post_controller_record_sink(),
        classifier_calls=classifier_calls,
    )
    _register_owner_observation_subject(context, owner, layout)
    return fixture


def _create_runner_directory(fixture: OwnerFixture) -> None:
    os.mkdir(fixture.layout.run_directory, 0o700)


def _fingerprint(case_id: str, sequence: int) -> str:
    return _sha256_bytes(
        ("validator-local-fingerprint:" + case_id + ":" + str(sequence)).encode("utf-8")
    )


def _raw_text(case_id: str, sequence: int) -> str:
    return "validator-local-raw-answer:" + case_id + ":" + str(sequence)


def _call_provider_success(
    fixture: OwnerFixture,
    sequence: int,
    *,
    returned: object | None = None,
) -> tuple[object, dict[str, int]]:
    sample_id = FROZEN_SAMPLE_IDS[sequence - 1]
    raw_object = _raw_text(fixture.context.spec.case_id, sequence) if returned is None else returned
    calls = {"count": 0}

    async def thunk() -> Any:
        calls["count"] += 1
        fixture.context.counters["local_thunk_calls"] += 1
        return raw_object

    fixture.context.counters["provider_envelope_calls"] += 1
    result = asyncio.run(
        fixture.envelope(
            sample_id,
            sequence,
            _fingerprint(fixture.context.spec.case_id, sequence),
            thunk,
        )
    )
    return result, calls


def _provider_success_action(
    fixture: OwnerFixture,
    sequence: int,
    *,
    returned: object | None = None,
) -> tuple[Callable[[], object], dict[str, int], object]:
    sample_id = FROZEN_SAMPLE_IDS[sequence - 1]
    raw_object = _raw_text(fixture.context.spec.case_id, sequence) if returned is None else returned
    calls = {"count": 0}

    async def thunk() -> Any:
        calls["count"] += 1
        fixture.context.counters["local_thunk_calls"] += 1
        return raw_object

    def action() -> object:
        fixture.context.counters["provider_envelope_calls"] += 1
        return asyncio.run(
            fixture.envelope(
                sample_id,
                sequence,
                _fingerprint(fixture.context.spec.case_id, sequence),
                thunk,
            )
        )

    return action, calls, raw_object


def _call_provider_exception(
    fixture: OwnerFixture,
    sequence: int,
    error: BaseException,
) -> tuple[Callable[[], object], dict[str, int]]:
    sample_id = FROZEN_SAMPLE_IDS[sequence - 1]
    calls = {"count": 0}

    async def thunk() -> str:
        calls["count"] += 1
        fixture.context.counters["local_thunk_calls"] += 1
        raise error

    def action() -> object:
        fixture.context.counters["provider_envelope_calls"] += 1
        return asyncio.run(
            fixture.envelope(
                sample_id,
                sequence,
                _fingerprint(fixture.context.spec.case_id, sequence),
                thunk,
            )
        )

    return action, calls


def _snapshot_record(sample_id: str, raw_alias_answer: str) -> dict[str, object]:
    record: dict[str, object] = {}
    for key in SNAPSHOT_FIELDS:
        if key == "record":
            value: object = {"question_id": sample_id}
        elif key == "raw_alias_answer":
            value = raw_alias_answer
        elif key in SNAPSHOT_ARRAY_FIELDS:
            value = []
        elif key in SNAPSHOT_OBJECT_FIELDS:
            value = {}
        elif key in SNAPSHOT_BOOL_FIELDS:
            value = False
        elif key in SNAPSHOT_INT_FIELDS:
            value = 0
        elif key in {"min_rerank_score", "rc1_generation_audit"}:
            value = None
        elif key == "elapsed_seconds":
            value = 0.0
        else:
            value = "validator_local"
        record[key] = value
    _require(tuple(record) == SNAPSHOT_FIELDS, "snapshot.fixture_order")
    _require(len(record) == 66, "snapshot.fixture_count", len(record))
    return record


def _snapshot_bytes(
    sample_id: str,
    raw_alias_answer: str,
    *,
    record_mutator: Callable[[dict[str, object]], None] | None = None,
    top_mutator: Callable[[dict[str, object]], None] | None = None,
) -> bytes:
    record = _snapshot_record(sample_id, raw_alias_answer)
    if record_mutator is not None:
        record_mutator(record)
    value: dict[str, object] = {
        "schema_version": persistence.SNAPSHOT_SCHEMA_VERSION,
        "source_map_version": persistence.SOURCE_MAP_VERSION,
        "record": record,
    }
    if top_mutator is not None:
        top_mutator(value)
    return _canonical_json_bytes(value)


def _call_sink(
    fixture: OwnerFixture,
    sequence: int,
    payload: bytes,
    supplied_sha: str | None = None,
) -> None:
    fixture.context.counters["sink_calls"] += 1
    asyncio.run(
        fixture.sink(
            FROZEN_SAMPLE_IDS[sequence - 1],
            sequence,
            payload,
            _sha256_bytes(payload) if supplied_sha is None else supplied_sha,
        )
    )


def _complete_sample(
    fixture: OwnerFixture,
    sequence: int,
) -> tuple[str, bytes]:
    raw = _raw_text(fixture.context.spec.case_id, sequence)
    result, calls = _call_provider_success(fixture, sequence, returned=raw)
    _require(result is raw, fixture.context.spec.case_id + ".returned_identity")
    _require(calls["count"] == 1, fixture.context.spec.case_id + ".thunk_count")
    snapshot = _snapshot_bytes(FROZEN_SAMPLE_IDS[sequence - 1], raw)
    fixture.context.counters["snapshot_constructions"] += 1
    _call_sink(fixture, sequence, snapshot)
    return raw, snapshot


def _sample_directory(layout: Any, sequence: int) -> Path:
    return layout.events_directory / (
        f"{sequence:03d}_{FROZEN_SAMPLE_IDS[sequence - 1]}"
    )


def _event_path(layout: Any, sequence: int, name: str) -> Path:
    return _sample_directory(layout, sequence) / name


def _tree_entries_no_follow(root: Path) -> set[str]:
    entries: set[str] = set()

    def visit(directory: Path) -> None:
        with os.scandir(directory) as iterator:
            children = sorted(iterator, key=lambda item: item.name)
        for child in children:
            path = Path(child.path)
            relative = path.relative_to(root).as_posix()
            entries.add(relative)
            info = child.stat(follow_symlinks=False)
            if stat.S_ISDIR(info.st_mode) and not stat.S_ISLNK(info.st_mode):
                visit(path)

    visit(root)
    return entries


def _capture_visibility_facts_no_follow(
    case_directory: Path,
) -> dict[str, dict[str, object]]:
    facts: dict[str, dict[str, object]] = {}

    def visit(directory: Path) -> None:
        with os.scandir(directory) as iterator:
            children = sorted(iterator, key=lambda item: item.name)
        for child in children:
            path = Path(child.path)
            relative = path.relative_to(case_directory).as_posix()
            info = child.stat(follow_symlinks=False)
            if stat.S_ISLNK(info.st_mode):
                kind = "symlink"
            elif stat.S_ISREG(info.st_mode):
                kind = "regular_file"
            elif stat.S_ISDIR(info.st_mode):
                kind = "directory"
            else:
                raise ValidatorFailure(
                    "visibility_unknown_kind",
                    "observation.visibility_kind",
                    relative,
                )
            facts[relative] = {
                "kind": kind,
                "device": info.st_dev,
                "inode": info.st_ino,
            }
            if kind == "directory":
                visit(path)

    visit(case_directory)
    return facts


def _capture_lifecycle_observation(
    owner: Any,
    selector: str,
) -> dict[str, object]:
    if owner is None:
        _require(selector == "NONE", "observation.lifecycle_selector_without_owner")
        return {
            "activation_state": None,
            "owner_failure_code": None,
            "owner_failure_phase": None,
            "owner_failure_commit_state": None,
            "owner_provider_terminal_code": None,
            "samples": (),
            "raw_event_sha256_by_sequence": (),
            "provider_state": None,
            "sink_state": None,
            "callback_acknowledged": None,
        }
    _require(selector in {"S1", "S2", "ALL7"}, "observation.lifecycle_selector")
    view = owner.lifecycle_view()
    _require(len(view.samples) == 7, "observation.lifecycle_sample_count", len(view.samples))
    samples: list[SampleRuntimeObservation] = []
    for sequence, sample in enumerate(view.samples, start=1):
        _require(sample.identity.sequence == sequence, "observation.lifecycle_sequence", sequence)
        _require(
            sample.identity.sample_id == FROZEN_SAMPLE_IDS[sequence - 1],
            "observation.lifecycle_sample_id",
            sequence,
        )
        samples.append(
            SampleRuntimeObservation(
                sequence=sequence,
                sample_id=sample.identity.sample_id,
                provider_state=sample.provider_state.value,
                sink_state=(
                    sample.sink_commit_state.value
                    if sample.sink_commit_state is not None
                    else None
                ),
                callback_acknowledged=sample.callback_acknowledged,
            )
        )
    frozen_samples = tuple(samples)
    if selector == "ALL7":
        provider_values = {item.provider_state for item in frozen_samples}
        sink_values = {item.sink_state for item in frozen_samples}
        acknowledgement_values = {
            item.callback_acknowledged for item in frozen_samples
        }
        _require(len(provider_values) == 1, "observation.all7_provider_state")
        _require(len(sink_values) == 1, "observation.all7_sink_state")
        _require(len(acknowledgement_values) == 1, "observation.all7_ack")
        selected = frozen_samples[0]
    else:
        selected = frozen_samples[0 if selector == "S1" else 1]
    return {
        "activation_state": view.activation_state.value,
        "owner_failure_code": (
            view.owner_failure_code.value
            if view.owner_failure_code is not None
            else None
        ),
        "owner_failure_phase": (
            view.owner_failure_phase.value
            if view.owner_failure_phase is not None
            else None
        ),
        "owner_failure_commit_state": (
            view.owner_failure_commit_state.value
            if view.owner_failure_commit_state is not None
            else None
        ),
        "owner_provider_terminal_code": (
            view.owner_provider_terminal_code.value
            if view.owner_provider_terminal_code is not None
            else None
        ),
        "samples": frozen_samples,
        "raw_event_sha256_by_sequence": tuple(
            sample.raw_event_sha256 for sample in view.samples
        ),
        "provider_state": selected.provider_state,
        "sink_state": selected.sink_state,
        "callback_acknowledged": selected.callback_acknowledged,
    }


def _derive_visible_prefix(
    plan: ObservationSourcePlan,
    case_directory: Path,
    facts: dict[str, dict[str, object]],
    outcome: dict[str, object],
    publication_receipt: Any,
    samples: tuple[SampleRuntimeObservation, ...],
    raw_event_sha256_by_sequence: tuple[str | None, ...],
) -> tuple[str, tuple[str, ...]]:
    keys = set(facts)
    conditions: list[str] = []

    def kind(relative: str) -> str | None:
        item = facts.get(relative)
        return str(item["kind"]) if item is not None else None

    def require_kind(relative: str, required: str, assertion: str) -> None:
        _require(kind(relative) == required, assertion, {"path": relative, "kind": kind(relative)})

    def require_children(parent: str, expected: set[str], assertion: str) -> None:
        prefix = parent + "/"
        actual = {
            item[len(prefix):]
            for item in keys
            if item.startswith(prefix) and "/" not in item[len(prefix):]
        }
        _require(actual == expected, assertion, sorted(actual))

    base = "base"
    run = base + "/" + persistence.RUN_DIRECTORY_PREFIX + "validator_" + plan.case_id.lower()
    events = run + "/events"
    sample1 = events + "/001_" + FROZEN_SAMPLE_IDS[0]
    raw1 = sample1 + "/03_returned_raw.json"

    def returned_raw_integrity() -> tuple[str, ...]:
        if kind(raw1) != "regular_file":
            return ("returned_raw_not_regular",)
        _require(
            len(raw_event_sha256_by_sequence) == 7,
            "observation.raw_lifecycle_hashes",
            len(raw_event_sha256_by_sequence),
        )
        raw_bytes = _read_file_no_follow(case_directory / raw1)
        if _sha256_bytes(raw_bytes) != raw_event_sha256_by_sequence[0]:
            return ("returned_raw_full_file_hash_invalid",)
        try:
            decoded = json.loads(raw_bytes.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return ("returned_raw_canonical_payload_invalid",)
        if type(decoded) is not dict:
            return ("returned_raw_canonical_payload_invalid",)
        without_hash = dict(decoded)
        payload_hash = without_hash.pop("event_payload_sha256", None)
        if (
            _canonical_json_bytes(decoded) != raw_bytes
            or not _is_lower_sha256(payload_hash)
            or payload_hash != _sha256_bytes(_canonical_json_bytes(without_hash))
        ):
            return ("returned_raw_canonical_payload_invalid",)
        if decoded.get("request_fingerprint") != _fingerprint(plan.case_id, 1):
            return ("returned_raw_request_binding_invalid",)
        returned_text = decoded.get("runner_provider_return_text")
        raw_answer_sha256 = decoded.get("raw_answer_sha256")
        if (
            returned_text != _raw_text(plan.case_id, 1)
            or type(returned_text) is not str
            or not _is_lower_sha256(raw_answer_sha256)
            or raw_answer_sha256 != _sha256_bytes(returned_text.encode("utf-8"))
        ):
            return ("returned_raw_answer_binding_invalid",)
        return ()

    def run_entries(ignored: set[str] | None = None) -> set[str]:
        prefix = run + "/"
        ignored_paths = ignored or set()
        return {
            item[len(prefix):]
            for item in keys
            if item.startswith(prefix) and item not in ignored_paths
        }

    def standard_match(label: str, ignored: set[str] | None = None) -> bool:
        if kind(run) != "directory":
            return False
        actual = run_entries(ignored)
        expected = _expected_standard_entries(label)
        if actual != expected:
            return False
        for relative in expected:
            absolute = run + "/" + relative
            required = (
                "directory"
                if relative == "events" or relative.rsplit("/", 1)[-1].startswith(tuple(f"{index:03d}_" for index in range(1, 8)))
                else "regular_file"
            )
            if kind(absolute) != required:
                return False
        return True

    if plan.visibility_domain == "case":
        _require(not any(persistence.RUN_DIRECTORY_PREFIX in item for item in keys), "observation.case_run_path")
        if plan.visibility_variant == "base_symlink":
            require_kind(base, "symlink", "observation.base_symlink")
            _require(keys == {base, "real_base"}, "observation.base_symlink_entries", sorted(keys))
            require_kind("real_base", "directory", "observation.base_symlink_target")
            require_children("real_base", set(), "observation.base_symlink_target_entries")
            conditions.append("base_symlink")
        elif plan.visibility_variant == "receipt_symlink":
            receipt_links = sorted(
                item
                for item in keys
                if item.startswith(base + "/")
                and item.endswith("_pre_provider_stop_receipt.json")
                and kind(item) == "symlink"
            )
            _require(len(receipt_links) == 1, "observation.receipt_symlink", receipt_links)
            _require(
                keys == {base, "receipt_target", receipt_links[0]},
                "observation.receipt_symlink_entries",
                sorted(keys),
            )
            require_kind(base, "directory", "observation.receipt_base")
            require_kind("receipt_target", "regular_file", "observation.receipt_target")
            conditions.append("receipt_symlink")
        else:
            _require(
                plan.visibility_variant in {
                    "no_planned_run", "relative_base_rejected",
                    "dotdot_base_rejected", "run_id_rejected",
                    "fingerprint_rejected", "identity_pair_rejected",
                },
                "observation.case_variant",
                plan.visibility_variant,
            )
            _require(not keys, "observation.case_entries", sorted(keys))
        return "Q0", tuple(conditions)

    if plan.visibility_domain == "standard":
        variant = plan.visibility_variant
        if variant == "planned_run_absent":
            _require(kind(run) is None, "observation.run_absent", kind(run))
            require_kind(base, "directory", "observation.run_absent_base")
            require_children(base, set(), "observation.run_absent_base_entries")
            return "Q0", ()
        if variant == "run_directory_symlink":
            require_kind(run, "symlink", "observation.run_symlink")
            require_kind("runner_target", "directory", "observation.run_symlink_target")
            require_children("runner_target", set(), "observation.run_symlink_target_entries")
            require_children(base, {run.rsplit("/", 1)[1]}, "observation.run_symlink_base_entries")
            return "R0", ("run_directory_symlink",)
        if variant == "run_directory_collision":
            _require(standard_match("R0"), "observation.run_collision")
            return "R0", ("run_directory_collision",)
        if variant == "activation_events_residual":
            _require(kind(run) == "directory", "observation.activation_run")
            actual = run_entries()
            _require(actual in (set(), {"events"}), "observation.activation_residual", sorted(actual))
            if actual:
                require_kind(events, "directory", "observation.activation_events")
                conditions.append("empty_events_residual")
            return "R0", tuple(conditions)
        if variant == "events_symlink":
            require_kind(run, "directory", "observation.events_symlink_run")
            _require(run_entries() == {"events"}, "observation.events_symlink_entries")
            require_kind(events, "symlink", "observation.events_symlink")
            require_kind("events_target", "directory", "observation.events_symlink_target")
            require_children("events_target", set(), "observation.events_symlink_target_entries")
            return "R0", ("events_symlink",)
        if variant == "run_opened_symlink":
            path = run + "/run_opened.json"
            _require(run_entries() == {"run_opened.json"}, "observation.run_opened_symlink_entries")
            require_kind(path, "symlink", "observation.run_opened_symlink")
            require_kind("run_opened_target", "regular_file", "observation.run_opened_symlink_target")
            return "R0", ("run_opened_symlink",)
        if variant == "run_opened_temp_symlink":
            path = run + "/run_opened.json.tmp"
            _require(run_entries() == {"run_opened.json.tmp"}, "observation.run_opened_temp_entries")
            require_kind(path, "symlink", "observation.run_opened_temp_symlink")
            require_kind("run_opened_temp_target", "regular_file", "observation.run_opened_temp_target")
            return "R0", ("run_opened_temp_symlink",)
        if variant == "sample_directory_symlink":
            _require(
                run_entries() == _expected_standard_entries("E0") | {"events/001_" + FROZEN_SAMPLE_IDS[0]},
                "observation.sample_symlink_entries",
            )
            require_kind(sample1, "symlink", "observation.sample_symlink")
            require_kind("sample_target", "directory", "observation.sample_symlink_target")
            require_children("sample_target", set(), "observation.sample_symlink_target_entries")
            return "E0", ("sample_directory_symlink",)
        if variant == "raw_removed":
            _require(standard_match("V1"), "observation.raw_removed")
            return "V1", ("returned_raw_removed",)
        if variant in {"duplicate_raw", "failed_competitor", "unknown_competitor", "terminal_temp"}:
            additions = {
                "duplicate_raw": {
                    events + "/002_" + FROZEN_SAMPLE_IDS[1],
                    events + "/002_" + FROZEN_SAMPLE_IDS[1] + "/03_returned_raw.json",
                },
                "failed_competitor": {sample1 + "/03_failed.json"},
                "unknown_competitor": {sample1 + "/03_unknown.json"},
                "terminal_temp": {sample1 + "/03_unknown.json.tmp"},
            }[variant]
            _require(additions <= keys, "observation.standard_additions", sorted(additions - keys))
            _require(standard_match("RR1", additions), "observation.standard_addition_base")
            for item in additions:
                require_kind(
                    item,
                    "directory" if item.endswith(FROZEN_SAMPLE_IDS[1]) else "regular_file",
                    "observation.standard_addition_kind",
                )
            if variant == "duplicate_raw":
                duplicate = events + "/002_" + FROZEN_SAMPLE_IDS[1] + "/03_returned_raw.json"
                original_sha, _, _ = _sha256_file_no_follow(case_directory / raw1)
                duplicate_sha, _, _ = _sha256_file_no_follow(case_directory / duplicate)
                _require(
                    original_sha == duplicate_sha,
                    "observation.duplicate_raw_identity",
                    duplicate_sha,
                )
            return "RR1", (variant,)
        if variant == "raw_symlink":
            target = sample1 + "/raw_symlink_target"
            raw = sample1 + "/03_returned_raw.json"
            _require(target in keys, "observation.raw_symlink_target")
            _require(run_entries({target}) == _expected_standard_entries("RR1"), "observation.raw_symlink_base")
            require_kind(raw, "symlink", "observation.raw_symlink")
            require_kind(target, "regular_file", "observation.raw_symlink_target_kind")
            return "RR1*", ("returned_raw_symlink",)
        if variant == "raw_invalid":
            _require(standard_match("RR1"), "observation.raw_invalid_base")
            _require(outcome.get("code") == "raw_event_hash_mismatch", "observation.raw_invalid_code", outcome.get("code"))
            integrity = returned_raw_integrity()
            required_condition = {
                "D008": "returned_raw_full_file_hash_invalid",
                "D009": "returned_raw_request_binding_invalid",
                "D010": "returned_raw_answer_binding_invalid",
            }.get(plan.case_id)
            _require(
                required_condition is not None and integrity == (required_condition,),
                "observation.raw_invalid_condition",
                integrity,
            )
            return "RR1*", integrity
        if variant == "sink_linked_unconfirmed":
            final = sample1 + "/04_post_controller_record.json"
            temp = final + ".tmp"
            additions = {final, temp}
            _require(additions <= keys, "observation.sink_linked_paths")
            _require(standard_match("RR1", additions), "observation.sink_linked_base")
            require_kind(final, "regular_file", "observation.sink_final_kind")
            require_kind(temp, "regular_file", "observation.sink_temp_kind")
            _require(
                facts[final]["device"] == facts[temp]["device"]
                and facts[final]["inode"] == facts[temp]["inode"],
                "observation.sink_linked_inode",
            )
            _require(outcome.get("commit_state") == "final_link_published", "observation.sink_linked_commit")
            return "GL", ("post_controller_final_visible_unconfirmed",)
        _require(variant == "exact_standard", "observation.standard_variant", variant)
        candidates = (
            "R0", "E0", "I1", "V1", "RR1", "PF1", "PU1",
            "ACK1", "ACK2", "ACK3", "ACK4", "ACK5", "ACK6", "ACK7",
        )
        matches = tuple(label for label in candidates if standard_match(label))
        _require(len(matches) == 1, "observation.standard_unique", matches)
        label = matches[0]
        if label in {"RR1", "ACK1", "ACK2", "ACK3", "ACK4", "ACK5", "ACK6", "ACK7"}:
            integrity = returned_raw_integrity()
            _require(
                integrity == (),
                "observation.returned_raw_integrity",
                integrity,
            )
        if label.startswith("ACK"):
            count = int(label[3:])
            _require(len(samples) == 7, "observation.ack_lifecycle_missing")
            for item in samples[:count]:
                _require(
                    item.sink_state == "callback_acknowledged"
                    and item.callback_acknowledged is True,
                    "observation.ack_lifecycle",
                    item.sequence,
                )
            for item in samples[count:]:
                _require(item.provider_state == "unstarted", "observation.ack_later_sample", item.sequence)
        return label, ()

    if plan.visibility_domain == "generic":
        parent = "publisher"
        final = parent + "/artifact.json"
        temp = parent + "/artifact.json.tmp"
        variant = plan.visibility_variant
        if variant == "parent_symlink":
            require_kind(parent, "symlink", "observation.generic_parent_symlink")
            _require(
                keys == {parent, "publisher_target"},
                "observation.generic_parent_symlink_entries",
                sorted(keys),
            )
            _require(
                not any(item.startswith(parent + "/") for item in keys),
                "observation.generic_parent_symlink_children",
            )
            require_kind("publisher_target", "directory", "observation.generic_parent_target")
            require_children("publisher_target", set(), "observation.generic_parent_target_entries")
            return "Q0", ("publisher_parent_symlink",)
        require_kind(parent, "directory", "observation.generic_parent")
        final_kind = kind(final)
        temp_kind = kind(temp)
        if variant == "preexisting_final":
            require_children(parent, {"artifact.json"}, "observation.preexisting_final_entries")
            _require(final_kind == "regular_file" and temp_kind is None, "observation.preexisting_final")
            _require(outcome.get("code") == "artifact_final_exists", "observation.preexisting_final_code")
            return "Q0", ("preexisting_final_collision",)
        if variant == "preexisting_temp":
            require_children(parent, {"artifact.json.tmp"}, "observation.preexisting_temp_entries")
            _require(temp_kind == "regular_file" and final_kind is None, "observation.preexisting_temp")
            _require(outcome.get("code") == "artifact_temp_exists", "observation.preexisting_temp_code")
            return "Q0", ("preexisting_temp_collision",)
        if variant in {"temp_symlink", "final_symlink"}:
            link = temp if variant == "temp_symlink" else final
            target_name = "temp_target" if variant == "temp_symlink" else "final_target"
            require_children(
                parent,
                {link.rsplit("/", 1)[1], target_name},
                "observation.generic_symlink_entries",
            )
            require_kind(link, "symlink", "observation.generic_symlink")
            require_kind(parent + "/" + target_name, "regular_file", "observation.generic_symlink_target")
            return "Q0", (variant,)
        if variant == "empty_generic":
            require_children(parent, set(), "observation.empty_generic_entries")
            _require(final_kind is None and temp_kind is None, "observation.empty_generic")
            return "Q0", ()
        if variant == "hardlink_race":
            require_children(parent, {"artifact.json", "artifact.json.tmp"}, "observation.hardlink_race_entries")
            _require(final_kind == temp_kind == "regular_file", "observation.hardlink_race_paths")
            _require(facts[final]["device"] == facts[temp]["device"] and facts[final]["inode"] == facts[temp]["inode"], "observation.hardlink_race_inode")
            _require(outcome.get("code") == "final_link_collision", "observation.hardlink_race_code")
            return "GT", ("competing_final",)
        if variant == "temp_residual":
            require_children(parent, {"artifact.json.tmp"}, "observation.temp_residual_entries")
            _require(temp_kind == "regular_file" and final_kind is None, "observation.temp_residual")
            return "GT", ()
        if variant == "linked_unconfirmed":
            require_children(parent, {"artifact.json", "artifact.json.tmp"}, "observation.linked_entries")
            _require(final_kind == temp_kind == "regular_file", "observation.linked_paths")
            _require(facts[final]["device"] == facts[temp]["device"] and facts[final]["inode"] == facts[temp]["inode"], "observation.linked_inode")
            _require(outcome.get("commit_state") == "final_link_published", "observation.linked_commit")
            return "GL", ()
        if variant == "cleanup_incomplete":
            require_children(parent, {"artifact.json", "artifact.json.tmp"}, "observation.cleanup_entries")
            _require(final_kind == temp_kind == "regular_file", "observation.cleanup_paths")
            _require(outcome.get("commit_state") == "parent_fsync_confirmed", "observation.cleanup_commit")
            return "GDT", ()
        if variant == "cleanup_fsync_unknown":
            require_children(parent, {"artifact.json"}, "observation.cleanup_fsync_entries")
            _require(final_kind == "regular_file" and temp_kind is None, "observation.cleanup_fsync_paths")
            _require(outcome.get("commit_state") == "parent_fsync_confirmed", "observation.cleanup_fsync_commit")
            return "GD", ("cleanup_durability_unknown",)
        _require(variant == "published_generic", "observation.generic_variant", variant)
        require_children(parent, {"artifact.json"}, "observation.published_generic_entries")
        _require(final_kind == "regular_file" and temp_kind is None, "observation.published_generic_paths")
        _require(publication_receipt is not None, "observation.publication_receipt")
        _require(publication_receipt.commit_state.value == "parent_fsync_confirmed", "observation.publication_commit")
        return "GD", ()

    _require(plan.visibility_domain == "directory", "observation.visibility_domain", plan.visibility_domain)
    target = "directory_parent/created"
    require_kind("directory_parent", "directory", "observation.directory_parent")
    if plan.visibility_variant == "target_absent":
        require_children("directory_parent", set(), "observation.directory_target_absent_entries")
        _require(kind(target) is None, "observation.directory_target_absent")
        return "Q0", ("directory_target_absent",)
    _require(plan.visibility_variant == "target_visible", "observation.directory_variant")
    require_children("directory_parent", {"created"}, "observation.directory_target_visible_entries")
    require_kind(target, "directory", "observation.directory_target_visible")
    require_children(target, set(), "observation.directory_target_contents")
    return "Q0", ("directory_target_visible",)


def _capture_runtime_observation(
    context: CaseContext,
    outcome: dict[str, object],
    operation_delta: dict[str, int],
) -> RuntimeObservation:
    plans = tuple(
        item for item in OBSERVATION_SOURCE_PLANS
        if item.case_id == context.spec.case_id
    )
    _require(len(OBSERVATION_SOURCE_PLANS) == 99, "observation.plan_count")
    _require(len({item.case_id for item in OBSERVATION_SOURCE_PLANS}) == 99, "observation.plan_unique")
    _require(len(plans) == 1, "observation.plan_lookup", context.spec.case_id)
    plan = plans[0]
    lifecycle = _capture_lifecycle_observation(
        context.observation_owner,
        plan.lifecycle_selector,
    )
    samples = lifecycle["samples"]
    _require(type(samples) is tuple, "observation.sample_tuple")
    facts = _capture_visibility_facts_no_follow(context.case_directory)
    visible_prefix, visible_conditions = _derive_visible_prefix(
        plan,
        context.case_directory,
        facts,
        outcome,
        context.publication_receipt,
        samples,
        lifecycle["raw_event_sha256_by_sequence"],
    )
    aggregate_delta = operation_delta["injection_target_hits"]
    if context.injection_observation is None:
        injection = InjectionRuntimeObservation(
            callable_name=None,
            total_calls=0,
            target_matches=0,
            injected_actions=0,
            aggregate_delta=aggregate_delta,
        )
    else:
        captured = context.injection_observation
        injection = InjectionRuntimeObservation(
            callable_name=captured.callable_name,
            total_calls=captured.total_calls,
            target_matches=captured.target_matches,
            injected_actions=captured.injected_actions,
            aggregate_delta=aggregate_delta,
        )
    return RuntimeObservation(
        exception_class=outcome.get("exception_class"),
        code=outcome.get("code"),
        phase=outcome.get("phase"),
        commit_state=outcome.get("commit_state"),
        propagated_local_exception_tag=outcome.get("local_exception_tag"),
        visible_prefix=visible_prefix,
        owner_activation_state=lifecycle["activation_state"],
        provider_state=lifecycle["provider_state"],
        sink_state=lifecycle["sink_state"],
        callback_acknowledged=lifecycle["callback_acknowledged"],
        injection_target_hits=injection.target_matches,
        owner_failure_code=lifecycle["owner_failure_code"],
        owner_failure_phase=lifecycle["owner_failure_phase"],
        owner_failure_commit_state=lifecycle["owner_failure_commit_state"],
        owner_provider_terminal_code=lifecycle["owner_provider_terminal_code"],
        sample_observations=samples,
        visible_entries=tuple(sorted(facts)),
        visible_conditions=visible_conditions,
        injection=injection,
    )


def _compare_primary_field(
    case_id: str,
    field_name: str,
    actual: object,
    expected: object,
) -> None:
    if expected is None:
        return
    _require(
        type(actual) is type(expected) and actual == expected,
        case_id + ".primary_observation." + field_name,
        actual,
    )


def _expected_standard_entries(prefix: str, count: int = 1) -> set[str]:
    if prefix == "R0":
        return set()
    expected = {"events", "run_opened.json"}
    if prefix == "E0":
        return expected
    terminal = None
    include_post = False
    if prefix in {"I1", "V1", "RR1", "PF1", "PU1"}:
        count = 1
    elif prefix.startswith("ACK"):
        count = int(prefix[3:])
        include_post = True
    for sequence in range(1, count + 1):
        sample = f"events/{sequence:03d}_{FROZEN_SAMPLE_IDS[sequence - 1]}"
        expected.add(sample)
        expected.add(sample + "/01_intent.json")
        if prefix != "I1":
            expected.add(sample + "/02_invoking.json")
        if prefix in {"RR1"} or prefix.startswith("ACK"):
            terminal = "03_returned_raw.json"
        elif prefix == "PF1":
            terminal = "03_failed.json"
        elif prefix == "PU1":
            terminal = "03_unknown.json"
        if terminal is not None:
            expected.add(sample + "/" + terminal)
        if include_post:
            expected.add(sample + "/04_post_controller_record.json")
    return expected


def _assert_standard_prefix(layout: Any, prefix: str) -> None:
    if prefix == "Q0":
        _require(_lstat_optional(layout.run_directory) is None, "prefix.Q0")
        return
    _require_real_directory(layout.run_directory, "prefix.run")
    actual = _tree_entries_no_follow(layout.run_directory)
    expected = _expected_standard_entries(prefix)
    _require(actual == expected, "prefix.entries", {
        "actual": sorted(actual),
        "expected": sorted(expected),
    })


def _lifecycle_sample(owner: Any, sequence: int) -> Any:
    view = owner.lifecycle_view()
    return view, view.samples[sequence - 1]


def _assert_owner_state(
    fixture: OwnerFixture,
    *,
    activation: str,
    sequence: int = 1,
    provider_state: str | None = None,
    sink_state: str | None = None,
    acknowledged: bool | None = None,
    failure_code: str | None = None,
    failure_phase: str | None = None,
    failure_commit: str | None = None,
    terminal_code: str | None = None,
) -> None:
    view, sample = _lifecycle_sample(fixture.owner, sequence)
    _require(view.activation_state.value == activation, fixture.context.spec.case_id + ".owner_state")
    if provider_state is not None:
        _require(sample.provider_state.value == provider_state, fixture.context.spec.case_id + ".provider_state")
    if sink_state is not None:
        observed_sink = sample.sink_commit_state.value if sample.sink_commit_state is not None else None
        _require(observed_sink == sink_state, fixture.context.spec.case_id + ".sink_state", observed_sink)
    if acknowledged is not None:
        _require(sample.callback_acknowledged is acknowledged, fixture.context.spec.case_id + ".ack")
    observed_failure = view.owner_failure_code.value if view.owner_failure_code is not None else None
    observed_phase = view.owner_failure_phase.value if view.owner_failure_phase is not None else None
    observed_commit = view.owner_failure_commit_state.value if view.owner_failure_commit_state is not None else None
    observed_terminal = view.owner_provider_terminal_code.value if view.owner_provider_terminal_code is not None else None
    _require(observed_failure == failure_code, fixture.context.spec.case_id + ".owner_failure_code", observed_failure)
    _require(observed_phase == failure_phase, fixture.context.spec.case_id + ".owner_failure_phase", observed_phase)
    _require(observed_commit == failure_commit, fixture.context.spec.case_id + ".owner_failure_commit", observed_commit)
    _require(observed_terminal == terminal_code, fixture.context.spec.case_id + ".owner_terminal", observed_terminal)


@contextmanager
def _patch_os_callable(
    context: CaseContext,
    name: str,
    factory: Callable[[Callable[..., Any], InjectionRecord], Callable[..., Any]],
) -> Iterator[InjectionRecord]:
    _require(not context.injection_active, context.spec.case_id + ".nested_injection")
    original = getattr(persistence.os, name)
    record = InjectionRecord(callable_name=name)
    wrapper = factory(original, record)
    context.injection_active = True
    context.counters["injection_wrappers_installed"] += 1
    setattr(persistence.os, name, wrapper)
    try:
        yield record
    finally:
        installed = getattr(persistence.os, name)
        setattr(persistence.os, name, original)
        context.injection_active = False
        context.counters["injection_wrappers_restored"] += 1
        _require(installed is wrapper, context.spec.case_id + ".wrapper_identity")


def _assert_injection(context: CaseContext, record: InjectionRecord) -> None:
    _require(
        record.target_matches == context.spec.expected_injection_target_hits,
        context.spec.case_id + ".target_hits",
        record.target_matches,
    )
    _require(
        record.injected_actions == context.spec.expected_injection_target_hits,
        context.spec.case_id + ".injected_actions",
        record.injected_actions,
    )
    context.counters["injection_target_hits"] += record.target_matches
    context.injection_observation = InjectionRuntimeObservation(
        callable_name=record.callable_name,
        total_calls=record.total_calls,
        target_matches=record.target_matches,
        injected_actions=record.injected_actions,
        aggregate_delta=record.target_matches,
    )


def _success_observation(
    spec: CaseSpec,
    *,
    details: dict[str, object] | None = None,
) -> dict[str, object]:
    return {
        "exception_class": None,
        "code": None,
        "phase": None,
        "commit_state": None,
        "local_exception_tag": None,
        "details": details or {},
    }


def _error_observation(
    spec: CaseSpec,
    error: dict[str, object],
    *,
    details: dict[str, object] | None = None,
) -> dict[str, object]:
    result = dict(error)
    result.setdefault("local_exception_tag", None)
    result["details"] = details or {}
    return result


def _run_family_a(context: CaseContext) -> dict[str, object]:
    spec = context.spec
    if spec.case_id == "A001":
        identities = tuple(
            persistence.hold7_sample_identity(sequence=index, sample_id=sample_id)
            for index, sample_id in enumerate(FROZEN_SAMPLE_IDS, start=1)
        )
        observed_ids = tuple(item.sample_id for item in identities)
        observed_sequences = tuple(item.sequence for item in identities)
        order_bytes = _canonical_json_bytes(list(FROZEN_SAMPLE_IDS))
        _require(observed_ids == FROZEN_SAMPLE_IDS, "A001.ids")
        _require(observed_sequences == tuple(range(1, 8)), "A001.sequences")
        _require(persistence.FROZEN_HOLD7_SAMPLE_IDS == FROZEN_SAMPLE_IDS, "A001.module_order")
        _require(_sha256_bytes(order_bytes) == FROZEN_ORDER_SHA256, "A001.order_sha")
        _require(persistence.FROZEN_HOLD7_ORDER_SHA256 == FROZEN_ORDER_SHA256, "A001.module_order_sha")
        _require(persistence.PROVIDER_ATTEMPT_BUDGET == 7, "A001.budget")
        return _success_observation(spec)
    if spec.case_id in {"A002", "A003", "A004"}:
        if spec.case_id == "A002":
            base = Path("relative-validator-base")
            run_id = "validator_a002"
        elif spec.case_id == "A003":
            base = context.case_directory / "base" / ".." / "lexical"
            run_id = "validator_a003"
        else:
            base = context.case_directory / "base"
            run_id = "INVALID-RUN-ID"
        observed = _expect_persistence_error(
            spec,
            lambda: persistence.plan_fresh_isolated_run_directory(
                base_directory=base,
                frozen_run_id=run_id,
            ),
        )
        return _error_observation(spec, observed)
    if spec.case_id == "A005":
        observed = _expect_persistence_error(
            spec,
            lambda: persistence.sample_request_identity(
                sequence=1,
                sample_id=FROZEN_SAMPLE_IDS[0],
                request_fingerprint="A" * 64,
            ),
        )
        return _error_observation(spec, observed)
    if spec.case_id == "A006":
        observed = _expect_persistence_error(
            spec,
            lambda: persistence.hold7_sample_identity(
                sequence=1,
                sample_id=FROZEN_SAMPLE_IDS[1],
            ),
        )
        return _error_observation(spec, observed)
    if spec.case_id == "A007":
        base = _make_base(context)
        layout = persistence.plan_fresh_isolated_run_directory(
            base_directory=base,
            frozen_run_id="validator_a007",
        )
        before = _tree_entries_no_follow(context.case_directory)
        claim = persistence.preflight_fresh_isolated_run_directory(layout=layout)
        after = _tree_entries_no_follow(context.case_directory)
        info = os.lstat(base)
        _require(before == after, "A007.no_creation")
        _require(claim.base_directory_device == info.st_dev, "A007.device")
        _require(claim.base_directory_inode == info.st_ino, "A007.inode")
        _require(_lstat_optional(layout.run_directory) is None, "A007.run_absent")
        return _success_observation(spec)
    if spec.case_id == "A008":
        base = _make_base(context)
        layout = persistence.plan_fresh_isolated_run_directory(
            base_directory=base,
            frozen_run_id="validator_a008",
        )
        os.mkdir(layout.run_directory, 0o700)
        observed = _expect_persistence_error(
            spec,
            lambda: persistence.preflight_fresh_isolated_run_directory(layout=layout),
        )
        _assert_standard_prefix(layout, "R0")
        return _error_observation(spec, observed)
    if spec.case_id == "A009":
        real_base = context.case_directory / "real_base"
        os.mkdir(real_base, 0o700)
        base = context.case_directory / "base"
        os.symlink("real_base", base)
        layout = persistence.plan_fresh_isolated_run_directory(
            base_directory=base,
            frozen_run_id="validator_a009",
        )
        observed = _expect_persistence_error(
            spec,
            lambda: persistence.preflight_fresh_isolated_run_directory(layout=layout),
        )
        _require(stat.S_ISLNK(os.lstat(base).st_mode), "A009.symlink_retained")
        return _error_observation(spec, observed)
    if spec.case_id == "A010":
        base = _make_base(context)
        layout = persistence.plan_fresh_isolated_run_directory(
            base_directory=base,
            frozen_run_id="validator_a010",
        )
        target = context.case_directory / "receipt_target"
        _fixture_write_new(target, b"validator-local-receipt-target")
        os.symlink(
            os.path.relpath(target, layout.pre_provider_stop_receipt_path.parent),
            layout.pre_provider_stop_receipt_path,
        )
        observed = _expect_persistence_error(
            spec,
            lambda: persistence.preflight_fresh_isolated_run_directory(layout=layout),
        )
        _require(
            stat.S_ISLNK(os.lstat(layout.pre_provider_stop_receipt_path).st_mode),
            "A010.symlink_retained",
        )
        return _error_observation(spec, observed)
    if spec.case_id == "A011":
        base = _make_base(context)
        layout = persistence.plan_fresh_isolated_run_directory(
            base_directory=base,
            frozen_run_id="validator_a011",
        )
        claim = persistence.preflight_fresh_isolated_run_directory(layout=layout)
        before = _tree_entries_no_follow(context.case_directory)
        calls = {"count": 0}
        owner = persistence.create_deferred_persistence_callbacks(
            claim=claim,
            stage=persistence.OBSERVATION_STAGE,
            approved_identity_hashes=_approved_hashes(),
            exception_classifier=_default_classifier(calls, context),
        )
        _register_owner_observation_subject(context, owner, layout)
        context.counters["owner_constructions"] += 1
        envelope = owner.provider_call_envelope()
        sink = owner.post_controller_record_sink()
        after = _tree_entries_no_follow(context.case_directory)
        _require(before == after, "A011.inventory_equal")
        _require(envelope is owner.provider_call_envelope(), "A011.envelope_identity")
        _require(sink is owner.post_controller_record_sink(), "A011.sink_identity")
        view = owner.lifecycle_view()
        _require(view.activation_state.value == "unactivated", "A011.state")
        _require(all(item.provider_state.value == "unstarted" for item in view.samples), "A011.samples")
        return _success_observation(spec)
    if spec.case_id in {"A012", "A013", "A014"}:
        fixture = _plan_claim_owner(context)
        if spec.case_id == "A013":
            target = context.case_directory / "runner_target"
            os.mkdir(target, 0o700)
            os.symlink(
                os.path.relpath(target, fixture.layout.run_directory.parent),
                fixture.layout.run_directory,
            )
        elif spec.case_id == "A014":
            _create_runner_directory(fixture)
            result, calls = _call_provider_success(fixture, 1)
            _require(calls["count"] == 1, "A014.thunk")
            _require(type(result) is str, "A014.result_type")
            _assert_standard_prefix(fixture.layout, "RR1")
            _assert_owner_state(
                fixture,
                activation="active",
                provider_state="returned_raw",
            )
            return _success_observation(spec)
        action, calls, _ = _provider_success_action(fixture, 1)
        observed = _expect_persistence_error(spec, action)
        _require(calls["count"] == 0, spec.case_id + ".thunk_zero")
        _assert_owner_state(
            fixture,
            activation="failed",
            failure_code=spec.expected_code,
            failure_phase=spec.expected_phase,
        )
        if spec.case_id == "A012":
            _require(_lstat_optional(fixture.layout.run_directory) is None, "A012.run_absent")
        else:
            _require(stat.S_ISLNK(os.lstat(fixture.layout.run_directory).st_mode), "A013.run_symlink")
        return _error_observation(spec, observed)
    raise ValidatorFailure("unknown_case", spec.case_id)


def _run_family_b(context: CaseContext) -> dict[str, object]:
    spec = context.spec
    if spec.case_id == "B001":
        fixture = _plan_claim_owner(context)
        e1 = fixture.owner.provider_call_envelope()
        e2 = fixture.owner.provider_call_envelope()
        s1 = fixture.owner.post_controller_record_sink()
        s2 = fixture.owner.post_controller_record_sink()
        _require(e1 is e2 is fixture.envelope, "B001.envelope_identity")
        _require(s1 is s2 is fixture.sink, "B001.sink_identity")
        _require(getattr(e1, "__self__", None) is fixture.owner, "B001.envelope_owner")
        _require(getattr(s1, "__self__", None) is fixture.owner, "B001.sink_owner")
        _assert_owner_state(fixture, activation="unactivated")
        return _success_observation(spec)
    if spec.case_id == "B002":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        _call_provider_success(fixture, 1)
        _require(getattr(fixture.envelope, "__self__", None) is fixture.owner, "B002.envelope_owner")
        _require(getattr(fixture.sink, "__self__", None) is fixture.owner, "B002.sink_owner")
        _require(fixture.owner._session is not None, "B002.session")
        _assert_standard_prefix(fixture.layout, "RR1")
        _assert_owner_state(fixture, activation="active", provider_state="returned_raw")
        return _success_observation(spec)
    if spec.case_id == "B003":
        fixture = _plan_claim_owner(context)
        payload = _snapshot_bytes(FROZEN_SAMPLE_IDS[0], _raw_text(spec.case_id, 1))
        observed = _expect_persistence_error(
            spec,
            lambda: _call_sink(fixture, 1, payload),
        )
        _assert_owner_state(
            fixture,
            activation="failed",
            failure_code="sink_before_activation",
            failure_phase="post_controller_binding",
        )
        return _error_observation(spec, observed)
    if spec.case_id == "B004":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        action, calls, _ = _provider_success_action(fixture, 2)
        observed = _expect_persistence_error(spec, action)
        _require(calls["count"] == 0, "B004.thunk_zero")
        _assert_standard_prefix(fixture.layout, "R0")
        _assert_owner_state(
            fixture,
            activation="failed",
            failure_code="sequence_out_of_order",
            failure_phase="intent_publication",
        )
        return _error_observation(spec, observed)
    if spec.case_id in {"B005", "B006"}:
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        _, first_calls = _call_provider_success(fixture, 1)
        sequence = 1 if spec.case_id == "B005" else 2
        action, later_calls, _ = _provider_success_action(fixture, sequence)
        observed = _expect_persistence_error(spec, action)
        _require(first_calls["count"] == 1, spec.case_id + ".first_thunk")
        _require(later_calls["count"] == 0, spec.case_id + ".later_thunk")
        _assert_standard_prefix(fixture.layout, "RR1")
        _assert_owner_state(
            fixture,
            activation="failed",
            provider_state="returned_raw",
            failure_code=spec.expected_code,
            failure_phase=spec.expected_phase,
        )
        return _error_observation(spec, observed)
    if spec.case_id == "B007":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        raw, snapshot = _complete_sample(fixture, 1)
        _require(type(raw) is str, "B007.raw")
        observed = _expect_persistence_error(
            spec,
            lambda: _call_sink(fixture, 1, snapshot),
        )
        _assert_standard_prefix(fixture.layout, "ACK1")
        _assert_owner_state(
            fixture,
            activation="failed",
            provider_state="returned_raw",
            sink_state="callback_acknowledged",
            acknowledged=True,
            failure_code="sequence_out_of_order",
            failure_phase="post_controller_binding",
        )
        return _error_observation(spec, observed)
    if spec.case_id == "B008":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        entered = threading.Event()
        release = threading.Event()
        first_result: dict[str, object] = {}

        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object, mode: int = 0o777) -> Any:
                record.total_calls += 1
                if Path(path) == fixture.layout.events_directory:
                    record.target_matches += 1
                    record.injected_actions += 1
                    entered.set()
                    if not release.wait(5.0):
                        raise ValidatorFailure("concurrency_timeout", "B008.release")
                return original(path, mode)
            return wrapper

        action1, calls1, _ = _provider_success_action(fixture, 1)
        action2, calls2, _ = _provider_success_action(fixture, 1)

        def first_thread() -> None:
            try:
                action1()
            except BaseException as error:
                first_result["error"] = error

        with _patch_os_callable(context, "mkdir", factory) as record:
            thread = threading.Thread(target=first_thread, name="validator-B008")
            thread.start()
            _require(entered.wait(5.0), "B008.entered")
            observed = _expect_persistence_error(spec, action2)
            release.set()
            thread.join(5.0)
            _require(not thread.is_alive(), "B008.thread_join")
        _assert_injection(context, record)
        first_error = first_result.get("error")
        _require(isinstance(first_error, persistence.PersistenceStateConflictError), "B008.first_error")
        assert isinstance(first_error, persistence.PersistencePrimitiveError)
        _require(first_error.code.value == "deferred_owner_failed", "B008.first_code")
        _require(first_error.phase.value == "run_directory_creation", "B008.first_phase")
        _require(calls1["count"] == 0 and calls2["count"] == 0, "B008.thunks")
        _assert_owner_state(
            fixture,
            activation="failed",
            failure_code="deferred_activation_concurrent",
            failure_phase="run_directory_creation",
        )
        return _error_observation(spec, observed, details={"outer_code": "deferred_owner_failed"})
    if spec.case_id == "B009":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        inner: dict[str, object] = {}
        identity = persistence.hold7_sample_identity(sequence=1, sample_id=FROZEN_SAMPLE_IDS[0])

        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object, mode: int = 0o777) -> Any:
                record.total_calls += 1
                if Path(path) == fixture.layout.events_directory:
                    record.target_matches += 1
                    record.injected_actions += 1
                    try:
                        fixture.owner._ensure_active_from_provider(identity=identity)
                    except BaseException as error:
                        inner["error"] = error
                return original(path, mode)
            return wrapper

        action, calls, _ = _provider_success_action(fixture, 1)
        with _patch_os_callable(context, "mkdir", factory) as record:
            outer = _expect_persistence_error(
                spec,
                action,
                expected_code="deferred_owner_failed",
            )
        _assert_injection(context, record)
        inner_error = inner.get("error")
        _require(isinstance(inner_error, persistence.PersistenceStateConflictError), "B009.inner_type")
        assert isinstance(inner_error, persistence.PersistencePrimitiveError)
        _require(inner_error.code.value == "deferred_activation_concurrent", "B009.inner_code")
        _require(calls["count"] == 0, "B009.thunk_zero")
        _assert_owner_state(
            fixture,
            activation="failed",
            failure_code="deferred_activation_concurrent",
            failure_phase="run_directory_creation",
        )
        observed = {
            "exception_class": "PersistenceStateConflictError",
            "code": "deferred_activation_concurrent",
            "phase": "run_directory_creation",
            "commit_state": None,
        }
        return _error_observation(spec, observed, details={"outer": outer})
    if spec.case_id == "B010":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)

        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object, mode: int = 0o777) -> Any:
                record.total_calls += 1
                if Path(path) == fixture.layout.events_directory:
                    record.target_matches += 1
                    record.injected_actions += 1
                    raise OSError("validator_injected_mkdir")
                return original(path, mode)
            return wrapper

        action, calls, _ = _provider_success_action(fixture, 1)
        with _patch_os_callable(context, "mkdir", factory) as record:
            observed = _expect_persistence_error(spec, action)
        _assert_injection(context, record)
        _require(calls["count"] == 0, "B010.thunk_zero")
        _assert_standard_prefix(fixture.layout, "R0")
        _assert_owner_state(
            fixture,
            activation="failed",
            failure_code="temp_create_failed",
            failure_phase="run_directory_creation",
        )
        return _error_observation(spec, observed)
    if spec.case_id == "B011":
        fixture = _plan_claim_owner(context)
        first_action, first_calls, _ = _provider_success_action(fixture, 1)
        first = _expect_persistence_error(
            spec,
            first_action,
            expected_class="PersistenceFreshnessError",
            expected_code="run_directory_missing",
            expected_phase="run_directory_creation",
        )
        later_action, later_calls, _ = _provider_success_action(fixture, 1)
        observed = _expect_persistence_error(spec, later_action)
        _require(first_calls["count"] == 0 and later_calls["count"] == 0, "B011.thunks")
        view = fixture.owner.lifecycle_view()
        _require(view.owner_failure_code.value == "run_directory_missing", "B011.retained_code")
        _require(view.owner_failure_phase.value == "run_directory_creation", "B011.retained_phase")
        _require(_lstat_optional(fixture.layout.run_directory) is None, "B011.no_io")
        return _error_observation(spec, observed, details={"first": first})
    raise ValidatorFailure("unknown_case", spec.case_id)


def _local_error_for_case(case_id: str) -> tuple[BaseException, str, str]:
    if case_id in {"C004", "C014", "F006"}:
        return LocalDefinitiveError(), "provider_failed", "provider_definitive_failure"
    if case_id == "C005":
        return LocalTimeoutError(), "provider_unknown", "provider_timeout_unknown"
    if case_id == "C006":
        return LocalCancellationError(), "provider_unknown", "provider_cancellation_unknown"
    if case_id == "C007":
        return LocalConnectionError(), "provider_unknown", "provider_connection_unknown"
    if case_id == "C008":
        return LocalAcknowledgementError(), "provider_unknown", "provider_acknowledgement_unknown"
    return LocalUnclassifiedError(), "provider_unknown", "provider_unclassified_unknown"


def _run_family_c(context: CaseContext) -> dict[str, object]:
    spec = context.spec
    if spec.case_id == "C001":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        for sequence in range(1, 8):
            _complete_sample(fixture, sequence)
        _assert_standard_prefix(fixture.layout, "ACK7")
        _assert_owner_state(
            fixture,
            activation="active",
            sequence=7,
            provider_state="returned_raw",
            sink_state="callback_acknowledged",
            acknowledged=True,
        )
        _require(context.counters["local_thunk_calls"] == 7, "C001.thunk_count")
        return _success_observation(spec)
    if spec.case_id == "C002":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        target = _event_path(fixture.layout, 1, "02_invoking.json.tmp")

        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object, flags: int, mode: int = 0o777) -> Any:
                record.total_calls += 1
                if Path(path) == target:
                    record.target_matches += 1
                    record.injected_actions += 1
                    intent = _event_path(fixture.layout, 1, "01_intent.json")
                    intent_temp = _event_path(fixture.layout, 1, "01_intent.json.tmp")
                    _require_regular_file(intent, "C002.intent_final")
                    _require(_lstat_optional(intent_temp) is None, "C002.intent_temp_absent")
                    raise OSError("validator_injected_invoking_open")
                return original(path, flags, mode)
            return wrapper

        action, calls, _ = _provider_success_action(fixture, 1)
        with _patch_os_callable(context, "open", factory) as record:
            observed = _expect_persistence_error(spec, action)
        _assert_injection(context, record)
        _require(calls["count"] == 0, "C002.thunk_zero")
        _assert_standard_prefix(fixture.layout, "I1")
        return _error_observation(spec, observed)
    if spec.case_id == "C003":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        raw = "".join(("validator-local-raw-answer:", spec.case_id, ":1"))
        result, calls = _call_provider_success(fixture, 1, returned=raw)
        _require(result is raw, "C003.same_object")
        _require(calls["count"] == 1, "C003.thunk_once")
        _assert_standard_prefix(fixture.layout, "RR1")
        return _success_observation(spec)
    if spec.case_id in {"C004", "C005", "C006", "C007", "C008", "C009", "C014"}:
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        error, phase, terminal_code = _local_error_for_case(spec.case_id)
        action, calls = _call_provider_exception(fixture, 1, error)
        observed = _expect_same_local_exception(spec, action, error)
        _require(calls["count"] == 1, spec.case_id + ".thunk_once")
        _require(fixture.classifier_calls["count"] == 1, spec.case_id + ".classifier_once")
        _assert_standard_prefix(fixture.layout, spec.expected_visible_prefix)
        _assert_owner_state(
            fixture,
            activation="failed",
            provider_state=spec.expected_provider_state,
            failure_phase=phase,
            terminal_code=terminal_code,
        )
        if spec.case_id == "C014":
            sample = _sample_directory(fixture.layout, 1)
            for forbidden in (
                "03_unknown.json", "03_returned_raw.json",
                "03_failed.json.tmp", "03_unknown.json.tmp",
                "03_returned_raw.json.tmp",
            ):
                _require(_lstat_optional(sample / forbidden) is None, "C014.terminal_mutex", forbidden)
            view = fixture.owner.lifecycle_view()
            _require(all(item.provider_state.value == "unstarted" for item in view.samples[1:]), "C014.later_unstarted")
        return _error_observation(spec, observed)
    if spec.case_id in {"C010", "C011"}:
        classifier_calls = {"count": 0}

        def classifier(error: BaseException) -> Any:
            classifier_calls["count"] += 1
            context.counters["classifier_calls"] += 1
            if spec.case_id == "C010":
                raise LocalClassifierError()
            return object()

        fixture = _plan_claim_owner(context, classifier=classifier)
        _create_runner_directory(fixture)
        provider_error = LocalUnclassifiedError()
        action, calls = _call_provider_exception(fixture, 1, provider_error)
        observed = _expect_persistence_error(spec, action)
        _require(calls["count"] == 1, spec.case_id + ".thunk_once")
        _require(classifier_calls["count"] == 1, spec.case_id + ".classifier_once")
        _assert_standard_prefix(fixture.layout, "PU1")
        _assert_owner_state(
            fixture,
            activation="failed",
            provider_state="unknown",
            failure_code="provider_classification_invalid",
            failure_phase="provider_unknown",
        )
        return _error_observation(spec, observed)
    if spec.case_id in {"C012", "C013"}:
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        returned: object = "" if spec.case_id == "C012" else object()
        action, calls, _ = _provider_success_action(fixture, 1, returned=returned)
        observed = _expect_persistence_error(spec, action)
        _require(calls["count"] == 1, spec.case_id + ".thunk_once")
        _assert_standard_prefix(fixture.layout, "PU1")
        _assert_owner_state(
            fixture,
            activation="failed",
            provider_state="unknown",
            failure_code="provider_return_invalid",
            failure_phase="raw_callback_return",
        )
        return _error_observation(spec, observed)
    raise ValidatorFailure("unknown_case", spec.case_id)


def _setup_rr(context: CaseContext) -> tuple[OwnerFixture, str]:
    fixture = _plan_claim_owner(context)
    _create_runner_directory(fixture)
    raw = _raw_text(context.spec.case_id, 1)
    result, calls = _call_provider_success(fixture, 1, returned=raw)
    _require(result is raw, context.spec.case_id + ".raw_identity")
    _require(calls["count"] == 1, context.spec.case_id + ".thunk_once")
    return fixture, raw


def _snapshot_for(
    context: CaseContext,
    sample_id: str,
    raw: str,
    **kwargs: Any,
) -> bytes:
    context.counters["snapshot_constructions"] += 1
    return _snapshot_bytes(sample_id, raw, **kwargs)


def _rewrite_raw_event(
    fixture: OwnerFixture,
    mutator: Callable[[dict[str, object]], None],
) -> bytes:
    path = _event_path(fixture.layout, 1, "03_returned_raw.json")
    decoded = json.loads(_read_file_no_follow(path).decode("utf-8"))
    _require(type(decoded) is dict, fixture.context.spec.case_id + ".raw_object")
    mutator(decoded)
    decoded.pop("event_payload_sha256", None)
    payload_without_hash = _canonical_json_bytes(decoded)
    decoded["event_payload_sha256"] = _sha256_bytes(payload_without_hash)
    final = _canonical_json_bytes(decoded)
    _fixture_overwrite(path, final)
    session = fixture.owner._session
    _require(session is not None, fixture.context.spec.case_id + ".session")
    session.samples[1].raw_event_sha256 = _sha256_bytes(final)
    return final


def _sink_error_with_payload(
    context: CaseContext,
    fixture: OwnerFixture,
    payload: bytes,
    supplied_sha: str | None = None,
) -> dict[str, object]:
    return _expect_persistence_error(
        context.spec,
        lambda: _call_sink(fixture, 1, payload, supplied_sha),
    )


def _run_family_d(context: CaseContext) -> dict[str, object]:
    spec = context.spec
    fixture, raw = _setup_rr(context)
    raw_path = _event_path(fixture.layout, 1, "03_returned_raw.json")
    if spec.case_id == "D001":
        raw_bytes = _read_file_no_follow(raw_path)
        decoded = json.loads(raw_bytes.decode("utf-8"))
        _require(type(decoded) is dict, "D001.object")
        full_sha = _sha256_bytes(raw_bytes)
        view, sample = _lifecycle_sample(fixture.owner, 1)
        _require(sample.raw_event_sha256 == full_sha, "D001.full_sha")
        payload_hash = decoded["event_payload_sha256"]
        without = dict(decoded)
        without.pop("event_payload_sha256")
        _require(payload_hash == _sha256_bytes(_canonical_json_bytes(without)), "D001.payload_sha")
        _require(_canonical_json_bytes(decoded) == raw_bytes, "D001.canonical")
        _require(decoded["request_fingerprint"] == _fingerprint(spec.case_id, 1), "D001.fingerprint")
        _require(decoded["runner_provider_return_text"] == raw, "D001.raw")
        _require(decoded["raw_answer_sha256"] == _sha256_bytes(raw.encode("utf-8")), "D001.raw_sha")
        _require(view.activation_state.value == "active", "D001.active")
        _assert_standard_prefix(fixture.layout, "RR1")
        return _success_observation(spec)
    if spec.case_id == "D002":
        os.unlink(raw_path)
        _fsync_directory(raw_path.parent)
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload)
        _assert_owner_state(
            fixture,
            activation="failed",
            provider_state="returned_raw",
            failure_code="raw_binding_missing",
            failure_phase="post_controller_binding",
        )
        return _error_observation(spec, observed)
    if spec.case_id == "D003":
        other_dir = _sample_directory(fixture.layout, 2)
        os.mkdir(other_dir, 0o700)
        _fixture_write_new(other_dir / "03_returned_raw.json", _read_file_no_follow(raw_path))
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id in {"D004", "D005"}:
        name = "03_failed.json" if spec.case_id == "D004" else "03_unknown.json"
        _fixture_write_new(raw_path.parent / name, b"validator-local-competing-terminal")
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D006":
        _fixture_write_new(raw_path.parent / "03_unknown.json.tmp", b"validator-local-temp")
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D007":
        target = raw_path.parent / "raw_symlink_target"
        _fixture_write_new(target, _read_file_no_follow(raw_path))
        os.unlink(raw_path)
        os.symlink(target.name, raw_path)
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload)
        _require(stat.S_ISLNK(os.lstat(raw_path).st_mode), "D007.symlink")
        return _error_observation(spec, observed)
    if spec.case_id == "D008":
        _fixture_overwrite(raw_path, _read_file_no_follow(raw_path) + b" ")
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D009":
        _rewrite_raw_event(
            fixture,
            lambda value: value.__setitem__("request_fingerprint", "0" * 64),
        )
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D010":
        def mutate(value: dict[str, object]) -> None:
            value["runner_provider_return_text"] = raw + ":tampered"
        _rewrite_raw_event(fixture, mutate)
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D011":
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        observed = _sink_error_with_payload(context, fixture, payload, "A" * 64)
        return _error_observation(spec, observed)
    if spec.case_id == "D012":
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        supplied = "0" * 64
        _require(supplied != _sha256_bytes(payload), "D012.fixture_sha")
        observed = _sink_error_with_payload(context, fixture, payload, supplied)
        return _error_observation(spec, observed)
    if spec.case_id == "D013":
        payload = b"\xff"
        context.counters["snapshot_constructions"] += 1
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D014":
        payload = b"{"
        context.counters["snapshot_constructions"] += 1
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D015":
        payload = b'{"record":{},"record":{},"schema_version":"x","source_map_version":"y"}'
        context.counters["snapshot_constructions"] += 1
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D016":
        payload = b'{"record":NaN,"schema_version":"x","source_map_version":"y"}'
        context.counters["snapshot_constructions"] += 1
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D017":
        payload = b"[]"
        context.counters["snapshot_constructions"] += 1
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D018":
        payload = _canonical_json_bytes({
            "schema_version": persistence.SNAPSHOT_SCHEMA_VERSION,
            "source_map_version": persistence.SOURCE_MAP_VERSION,
        })
        context.counters["snapshot_constructions"] += 1
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id in {"D019", "D020"}:
        def mutate_top(value: dict[str, object]) -> None:
            key = "schema_version" if spec.case_id == "D019" else "source_map_version"
            value[key] = "validator_wrong_version"
        payload = _snapshot_for(
            context,
            FROZEN_SAMPLE_IDS[0],
            raw,
            top_mutator=mutate_top,
        )
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D021":
        def mutate_record(value: dict[str, object]) -> None:
            value["record"] = {"question_id": FROZEN_SAMPLE_IDS[1]}
        payload = _snapshot_for(
            context,
            FROZEN_SAMPLE_IDS[0],
            raw,
            record_mutator=mutate_record,
        )
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D022":
        def mutate_record(value: dict[str, object]) -> None:
            value.pop("prompt")
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw, record_mutator=mutate_record)
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D023":
        def mutate_record(value: dict[str, object]) -> None:
            value["validator_extra"] = None
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw, record_mutator=mutate_record)
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D024":
        record = _snapshot_record(FROZEN_SAMPLE_IDS[0], raw)
        record_bytes = json.dumps(
            record,
            ensure_ascii=False,
            sort_keys=False,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
        payload = (
            b'{"record":' + record_bytes
            + b',"schema_version":'
            + _canonical_json_bytes(persistence.SNAPSHOT_SCHEMA_VERSION)
            + b',"source_map_version":'
            + _canonical_json_bytes(persistence.SOURCE_MAP_VERSION)
            + b"}"
        )
        context.counters["snapshot_constructions"] += 1
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D025":
        payload = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw + ":mismatch")
        observed = _sink_error_with_payload(context, fixture, payload)
        return _error_observation(spec, observed)
    if spec.case_id == "D026":
        _complete_sample_from_rr(fixture, raw)
        session = fixture.owner._session
        _require(session is not None, "D026.session")
        identity = persistence.hold7_sample_identity(sequence=1, sample_id=FROZEN_SAMPLE_IDS[0])
        observed = _expect_persistence_error(
            spec,
            lambda: persistence._load_unique_raw_return_binding(
                session=session,
                identity=identity,
            ),
        )
        _assert_standard_prefix(fixture.layout, "ACK1")
        return _error_observation(spec, observed)
    if spec.case_id == "D027":
        snapshot = _complete_sample_from_rr(fixture, raw)
        observed = _expect_persistence_error(
            spec,
            lambda: _call_sink(fixture, 1, snapshot),
        )
        _assert_standard_prefix(fixture.layout, "ACK1")
        return _error_observation(spec, observed)
    if spec.case_id in {"D028", "D029"}:
        snapshot = _complete_sample_from_rr(fixture, raw)
        outer_path = _event_path(fixture.layout, 1, "04_post_controller_record.json")
        outer = _read_file_no_follow(outer_path)
        decoded = json.loads(outer.decode("utf-8"))
        if spec.case_id == "D028":
            needle = b'"record_snapshot":' + snapshot
            _require(outer.count(needle) == 1, "D028.splice_count")
            _require(decoded["record_snapshot_sha256"] == _sha256_bytes(snapshot), "D028.snapshot_sha")
        else:
            _require(len(decoded) == 18, "D029.outer_count", len(decoded))
            identities = decoded["approved_nonsecret_identity_hashes"]
            counts = decoded["operation_counts"]
            _require(type(identities) is dict and len(identities) == 15, "D029.identity_count")
            _require(type(counts) is dict and len(counts) == 7, "D029.operation_count")
            for name in (
                "post_controller_durable_count",
                "completed_sample_count",
                "controller_processing_count",
            ):
                item = counts[name]
                _require(item == {
                    "value": None,
                    "basis": "unknown",
                    "scope": "sample",
                    "evidence_refs": [],
                }, "D029.unknown_count", name)
        _assert_standard_prefix(fixture.layout, "ACK1")
        return _success_observation(spec)
    raise ValidatorFailure("unknown_case", spec.case_id)


def _complete_sample_from_rr(fixture: OwnerFixture, raw: str) -> bytes:
    snapshot = _snapshot_for(
        fixture.context,
        FROZEN_SAMPLE_IDS[0],
        raw,
    )
    _call_sink(fixture, 1, snapshot)
    return snapshot


def _generic_paths(context: CaseContext) -> tuple[Path, Path, Path]:
    parent = context.case_directory / "publisher"
    os.mkdir(parent, 0o700)
    final = parent / "artifact.json"
    temp = parent / "artifact.json.tmp"
    return parent, final, temp


def _publish_generic(
    context: CaseContext,
    final: Path,
    temp: Path,
) -> Any:
    context.counters["generic_publisher_calls"] += 1
    receipt = persistence._publish_immutable_bytes_no_replace(
        final_path=final,
        temp_path=temp,
        payload=b"validator-local-payload-v1",
        phases=persistence._POST_CONTROLLER_PHASES,
    )
    context.publication_receipt = receipt
    return receipt


def _assert_generic_prefix(final: Path, temp: Path, prefix: str) -> None:
    final_info = _lstat_optional(final)
    temp_info = _lstat_optional(temp)
    if prefix == "Q0":
        _require(final_info is None and temp_info is None, "generic.Q0")
    elif prefix == "GT":
        _require(final_info is None, "generic.GT.final")
        _require(temp_info is not None and stat.S_ISREG(temp_info.st_mode), "generic.GT.temp")
    elif prefix == "GL":
        _require(final_info is not None and temp_info is not None, "generic.GL.visible")
        assert final_info is not None and temp_info is not None
        _require(final_info.st_dev == temp_info.st_dev, "generic.GL.device")
        _require(final_info.st_ino == temp_info.st_ino, "generic.GL.inode")
    elif prefix == "GDT":
        _require(final_info is not None and temp_info is not None, "generic.GDT.visible")
    elif prefix == "GD":
        _require(final_info is not None and stat.S_ISREG(final_info.st_mode), "generic.GD.final")
        _require(temp_info is None, "generic.GD.temp_absent")
    else:
        raise ValidatorFailure("unknown_prefix", "generic.prefix", prefix)


def _publisher_injection_case(
    context: CaseContext,
    kind: str,
) -> tuple[dict[str, object], Path, Path]:
    spec = context.spec
    _, final, temp = _generic_paths(context)

    if kind == "hardlink_race":
        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(src: object, dst: object, *, follow_symlinks: bool = True) -> Any:
                record.total_calls += 1
                if Path(dst) == final:
                    record.target_matches += 1
                    record.injected_actions += 1
                    original(src, dst, follow_symlinks=False)
                return original(src, dst, follow_symlinks=follow_symlinks)
            return wrapper
        callable_name = "link"
    elif kind == "temp_open":
        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object, flags: int, mode: int = 0o777) -> Any:
                record.total_calls += 1
                if Path(path) == temp:
                    record.target_matches += 1
                    record.injected_actions += 1
                    raise OSError("validator_injected_temp_open")
                return original(path, flags, mode)
            return wrapper
        callable_name = "open"
    elif kind in {"short_write", "write_error"}:
        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(fd: int, value: object) -> Any:
                record.total_calls += 1
                if record.target_matches == 0:
                    record.target_matches += 1
                    record.injected_actions += 1
                    if kind == "write_error":
                        raise OSError("validator_injected_write")
                    length = len(value)
                    _require(length > 1, context.spec.case_id + ".short_write_length")
                    return original(fd, value[: max(1, length // 2)])
                return original(fd, value)
            return wrapper
        callable_name = "write"
    elif kind in {"file_fsync", "parent_fsync", "cleanup_fsync"}:
        directory_seen = {"count": 0}

        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(fd: int) -> Any:
                record.total_calls += 1
                info = os.fstat(fd)
                is_directory = stat.S_ISDIR(info.st_mode)
                target = False
                if kind == "file_fsync" and stat.S_ISREG(info.st_mode):
                    target = record.target_matches == 0
                elif is_directory:
                    directory_seen["count"] += 1
                    required = 1 if kind == "parent_fsync" else 2
                    target = kind != "file_fsync" and directory_seen["count"] == required
                if target:
                    record.target_matches += 1
                    record.injected_actions += 1
                    raise OSError("validator_injected_fsync")
                return original(fd)
            return wrapper
        callable_name = "fsync"
    elif kind in {"temp_lstat", "final_lstat"}:
        target_path = temp if kind == "temp_lstat" else final
        seen = {"count": 0}

        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object) -> Any:
                record.total_calls += 1
                if Path(path) == target_path:
                    seen["count"] += 1
                    required = 2 if kind == "temp_lstat" else 3
                    if seen["count"] == required:
                        record.target_matches += 1
                        record.injected_actions += 1
                        raise OSError("validator_injected_lstat")
                return original(path)
            return wrapper
        callable_name = "lstat"
    elif kind == "link_error":
        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(src: object, dst: object, *, follow_symlinks: bool = True) -> Any:
                record.total_calls += 1
                if Path(dst) == final:
                    record.target_matches += 1
                    record.injected_actions += 1
                    raise OSError("validator_injected_link")
                return original(src, dst, follow_symlinks=follow_symlinks)
            return wrapper
        callable_name = "link"
    elif kind == "unlink_error":
        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object) -> Any:
                record.total_calls += 1
                if Path(path) == temp:
                    record.target_matches += 1
                    record.injected_actions += 1
                    raise OSError("validator_injected_unlink")
                return original(path)
            return wrapper
        callable_name = "unlink"
    else:
        raise ValidatorFailure("unknown_injection", spec.case_id, kind)

    with _patch_os_callable(context, callable_name, factory) as record:
        if kind == "short_write":
            receipt = _publish_generic(context, final, temp)
            _require(receipt.commit_state.value == "parent_fsync_confirmed", spec.case_id + ".receipt_state")
            observed = _success_observation(spec)
        else:
            observed_error = _expect_persistence_error(
                spec,
                lambda: _publish_generic(context, final, temp),
            )
            observed = _error_observation(spec, observed_error)
    _assert_injection(context, record)
    if kind == "hardlink_race":
        _require(_lstat_optional(final) is not None, spec.case_id + ".race_final")
        _require(_lstat_optional(temp) is not None, spec.case_id + ".race_temp")
    else:
        _assert_generic_prefix(final, temp, spec.expected_visible_prefix)
    return observed, final, temp


def _activation_symlink_case(
    context: CaseContext,
    which: str,
) -> dict[str, object]:
    spec = context.spec
    fixture = _plan_claim_owner(context)
    _create_runner_directory(fixture)
    target = context.case_directory / (which + "_target")
    if which == "events":
        os.mkdir(target, 0o700)
        link = fixture.layout.events_directory
    else:
        _fixture_write_new(target, b"validator-local-symlink-target")
        link = (
            fixture.layout.run_opened_path
            if which == "run_opened"
            else fixture.layout.run_opened_path.with_name(
                fixture.layout.run_opened_path.name + persistence.IMMUTABLE_TEMP_SUFFIX
            )
        )
    os.symlink(os.path.relpath(target, link.parent), link)
    action, calls, _ = _provider_success_action(fixture, 1)
    observed = _expect_persistence_error(spec, action)
    _require(calls["count"] == 0, spec.case_id + ".thunk_zero")
    _require(stat.S_ISLNK(os.lstat(link).st_mode), spec.case_id + ".symlink_retained")
    _assert_owner_state(
        fixture,
        activation="failed",
        failure_code="artifact_symlink",
        failure_phase="run_directory_creation",
    )
    return _error_observation(spec, observed)


def _directory_helper_injection(
    context: CaseContext,
    *,
    phase: Any,
    kind: str,
) -> tuple[dict[str, object], Path]:
    spec = context.spec
    parent = context.case_directory / "directory_parent"
    os.mkdir(parent, 0o700)
    target = parent / "created"

    if kind == "mkdir":
        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object, mode: int = 0o777) -> Any:
                record.total_calls += 1
                if Path(path) == target:
                    record.target_matches += 1
                    record.injected_actions += 1
                    raise OSError("validator_injected_directory_mkdir")
                return original(path, mode)
            return wrapper
        callable_name = "mkdir"
    else:
        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(fd: int) -> Any:
                record.total_calls += 1
                info = os.fstat(fd)
                if stat.S_ISDIR(info.st_mode):
                    record.target_matches += 1
                    record.injected_actions += 1
                    raise OSError("validator_injected_directory_fsync")
                return original(fd)
            return wrapper
        callable_name = "fsync"

    def action() -> None:
        context.counters["directory_helper_calls"] += 1
        persistence._create_directory_no_replace(
            path=target,
            parent=parent,
            phase=phase,
        )

    with _patch_os_callable(context, callable_name, factory) as record:
        observed_error = _expect_persistence_error(spec, action)
    _assert_injection(context, record)
    if kind == "mkdir":
        _require(_lstat_optional(target) is None, spec.case_id + ".target_absent")
    else:
        _require_real_directory(target, spec.case_id + ".target_visible")
    return _error_observation(spec, observed_error), target


def _run_family_e(context: CaseContext) -> dict[str, object]:
    spec = context.spec
    if spec.case_id in {"E001", "E002", "E003", "E004", "E005"}:
        if spec.case_id == "E003":
            real_parent = context.case_directory / "publisher_target"
            os.mkdir(real_parent, 0o700)
            parent = context.case_directory / "publisher"
            os.symlink(real_parent.name, parent)
            final = parent / "artifact.json"
            temp = parent / "artifact.json.tmp"
        else:
            parent, final, temp = _generic_paths(context)
        if spec.case_id == "E001":
            _fixture_write_new(final, b"validator-existing-final")
        elif spec.case_id == "E002":
            _fixture_write_new(temp, b"validator-existing-temp")
        elif spec.case_id == "E004":
            target = parent / "temp_target"
            _fixture_write_new(target, b"validator-temp-target")
            os.symlink(target.name, temp)
        elif spec.case_id == "E005":
            target = parent / "final_target"
            _fixture_write_new(target, b"validator-final-target")
            os.symlink(target.name, final)
        observed = _expect_persistence_error(
            spec,
            lambda: _publish_generic(context, final, temp),
        )
        if spec.case_id in {"E003", "E004", "E005"}:
            link = parent if spec.case_id == "E003" else (temp if spec.case_id == "E004" else final)
            _require(stat.S_ISLNK(os.lstat(link).st_mode), spec.case_id + ".symlink")
        return _error_observation(spec, observed)
    if spec.case_id == "E006":
        return _activation_symlink_case(context, "events")
    if spec.case_id == "E007":
        return _activation_symlink_case(context, "run_opened")
    if spec.case_id == "E008":
        return _activation_symlink_case(context, "run_opened_temp")
    if spec.case_id == "E009":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        target = context.case_directory / "sample_target"
        os.mkdir(target, 0o700)
        sample_link = _sample_directory(fixture.layout, 1)

        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(path: object, mode: int = 0o777) -> Any:
                record.total_calls += 1
                result = original(path, mode)
                if Path(path) == fixture.layout.events_directory:
                    record.target_matches += 1
                    record.injected_actions += 1
                    os.symlink(os.path.relpath(target, sample_link.parent), sample_link)
                return result
            return wrapper

        action, calls, _ = _provider_success_action(fixture, 1)
        with _patch_os_callable(context, "mkdir", factory) as record:
            observed = _expect_persistence_error(spec, action)
        _assert_injection(context, record)
        _require(calls["count"] == 0, "E009.thunk_zero")
        _require(stat.S_ISLNK(os.lstat(sample_link).st_mode), "E009.sample_symlink")
        _require_regular_file(fixture.layout.run_opened_path, "E009.run_opened")
        return _error_observation(spec, observed)
    injection_kinds = {
        "E010": "hardlink_race",
        "E011": "temp_open",
        "E012": "short_write",
        "E013": "write_error",
        "E014": "file_fsync",
        "E015": "temp_lstat",
        "E016": "link_error",
        "E017": "final_lstat",
        "E018": "parent_fsync",
        "E019": "unlink_error",
        "E020": "cleanup_fsync",
    }
    if spec.case_id in injection_kinds:
        observed, _, _ = _publisher_injection_case(context, injection_kinds[spec.case_id])
        return observed
    if spec.case_id == "E021":
        observed, _ = _directory_helper_injection(
            context,
            phase=persistence.FailurePhase.RUN_DIRECTORY_CREATION,
            kind="mkdir",
        )
        return observed
    if spec.case_id == "E022":
        observed, _ = _directory_helper_injection(
            context,
            phase=persistence.FailurePhase.RUN_DIRECTORY_CREATION,
            kind="fsync",
        )
        return observed
    if spec.case_id == "E023":
        observed, _ = _directory_helper_injection(
            context,
            phase=persistence.FailurePhase.INTENT_PUBLICATION,
            kind="fsync",
        )
        return observed
    if spec.case_id == "E024":
        _, final, temp = _generic_paths(context)
        receipt = _publish_generic(context, final, temp)
        _assert_generic_prefix(final, temp, "GD")
        observed_sha, observed_size, observed_info = _sha256_file_no_follow(final)
        _require(receipt.final_path == final, "E024.receipt_path")
        _require(receipt.final_sha256 == observed_sha, "E024.receipt_sha")
        _require(receipt.byte_count == observed_size, "E024.receipt_size")
        _require(receipt.commit_state.value == "parent_fsync_confirmed", "E024.receipt_state")
        _require(observed_info.st_nlink == 1, "E024.final_link_count")
        return _success_observation(spec)
    raise ValidatorFailure("unknown_case", spec.case_id)


def _run_family_f(context: CaseContext) -> dict[str, object]:
    spec = context.spec
    if spec.case_id in {"F001", "F002", "F003"}:
        kind = {
            "F001": "link_error",
            "F002": "parent_fsync",
            "F003": "unlink_error",
        }[spec.case_id]
        observed, _, _ = _publisher_injection_case(context, kind)
        return observed
    if spec.case_id == "F004":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        _complete_sample(fixture, 1)
        _assert_standard_prefix(fixture.layout, "ACK1")
        _assert_owner_state(
            fixture,
            activation="active",
            provider_state="returned_raw",
            sink_state="callback_acknowledged",
            acknowledged=True,
        )
        return _success_observation(spec)
    if spec.case_id == "F005":
        fixture, raw = _setup_rr(context)
        snapshot = _snapshot_for(context, FROZEN_SAMPLE_IDS[0], raw)
        final = _event_path(fixture.layout, 1, "04_post_controller_record.json")
        directory_seen = {"count": 0}

        def factory(original: Callable[..., Any], record: InjectionRecord) -> Callable[..., Any]:
            def wrapper(fd: int) -> Any:
                record.total_calls += 1
                info = os.fstat(fd)
                if stat.S_ISDIR(info.st_mode):
                    directory_seen["count"] += 1
                    if directory_seen["count"] == 1:
                        record.target_matches += 1
                        record.injected_actions += 1
                        raise OSError("validator_injected_sink_parent_fsync")
                return original(fd)
            return wrapper

        with _patch_os_callable(context, "fsync", factory) as record:
            observed = _expect_persistence_error(
                spec,
                lambda: _call_sink(fixture, 1, snapshot),
            )
        _assert_injection(context, record)
        _require_regular_file(final, "F005.visible_final")
        for _ in range(2):
            _assert_owner_state(
                fixture,
                activation="failed",
                provider_state="returned_raw",
                sink_state="final_link_published",
                acknowledged=False,
                failure_code="parent_fsync_failed",
                failure_phase="sink_parent_fsync",
                failure_commit="final_link_published",
            )
        return _error_observation(spec, observed)
    if spec.case_id == "F006":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        error, phase, terminal = _local_error_for_case(spec.case_id)
        action, calls = _call_provider_exception(fixture, 1, error)
        observed = _expect_same_local_exception(spec, action, error)
        _require(calls["count"] == 1, "F006.thunk_once")
        _assert_standard_prefix(fixture.layout, "PF1")
        view = fixture.owner.lifecycle_view()
        _require(all(item.provider_state.value == "unstarted" for item in view.samples[1:]), "F006.later_unstarted")
        _assert_owner_state(
            fixture,
            activation="failed",
            provider_state="failed",
            failure_phase=phase,
            terminal_code=terminal,
        )
        return _error_observation(spec, observed, details={"claim": "expected_partial_case_only"})
    if spec.case_id == "F007":
        fixture = _plan_claim_owner(context)
        _create_runner_directory(fixture)
        for sequence in range(1, 8):
            _complete_sample(fixture, sequence)
        _assert_standard_prefix(fixture.layout, "ACK7")
        return _success_observation(spec, details={"claim": "validator_case_pass_only"})
    raise ValidatorFailure("unknown_case", spec.case_id)


def _dispatch_case(context: CaseContext) -> dict[str, object]:
    handlers: dict[str, Callable[[CaseContext], dict[str, object]]] = {
        "A": _run_family_a,
        "B": _run_family_b,
        "C": _run_family_c,
        "D": _run_family_d,
        "E": _run_family_e,
        "F": _run_family_f,
    }
    handler = handlers.get(context.spec.family)
    _require(handler is not None, "manifest.unknown_family", context.spec.family)
    assert handler is not None
    return handler(context)


def _validate_manifest() -> None:
    _require(len(CASE_SPECS) == 99, "manifest.count", len(CASE_SPECS))
    _require(
        tuple(spec.ordinal for spec in CASE_SPECS) == tuple(range(1, 100)),
        "manifest.ordinals",
    )
    _require(
        len({spec.case_id for spec in CASE_SPECS}) == 99,
        "manifest.case_ids_unique",
    )
    expected_ranges = {
        "A": (1, 14),
        "B": (15, 25),
        "C": (26, 39),
        "D": (40, 68),
        "E": (69, 92),
        "F": (93, 99),
    }
    for family, (first, last) in expected_ranges.items():
        observed = tuple(
            spec.ordinal for spec in CASE_SPECS if spec.family == family
        )
        _require(
            observed == tuple(range(first, last + 1)),
            "manifest.family_range." + family,
            observed,
        )
    for spec in CASE_SPECS:
        _require(
            spec.case_id == spec.family + f"{spec.ordinal - expected_ranges[spec.family][0] + 1:03d}",
            "manifest.case_id_sequence",
            spec.case_id,
        )


def _empty_operation_counts() -> dict[str, int]:
    return {key: 0 for key in OPERATION_COUNT_KEYS}


def _empty_prohibited_counts() -> dict[str, int]:
    return {key: 0 for key in PROHIBITED_COUNT_KEYS}


def _counter_delta(
    before: dict[str, int],
    after: dict[str, int],
) -> dict[str, int]:
    return {key: after[key] - before[key] for key in OPERATION_COUNT_KEYS}


def _case_expected_object(spec: CaseSpec) -> dict[str, object]:
    return {
        "exception_class": spec.expected_exception_class,
        "code": spec.expected_code,
        "phase": spec.expected_phase,
        "commit_state": spec.expected_commit_state,
        "propagated_local_exception_tag": spec.expected_local_exception_tag,
        "visible_prefix": spec.expected_visible_prefix,
        "owner_activation_state": spec.expected_owner_state,
        "provider_state": spec.expected_provider_state,
        "sink_state": spec.expected_sink_state,
        "callback_acknowledged": spec.expected_acknowledged,
        "injection_target_hits": spec.expected_injection_target_hits,
    }


def _case_manifest_entry(spec: CaseSpec) -> dict[str, object]:
    return {
        "ordinal": spec.ordinal,
        "case_id": spec.case_id,
        "family": spec.family,
        "purpose": spec.purpose,
        "case_directory_relative": (
            f"cases/{spec.ordinal:03d}_{spec.case_id}"
        ),
        "expected_exception_class": spec.expected_exception_class,
        "expected_code": spec.expected_code,
        "expected_phase": spec.expected_phase,
        "expected_commit_state": spec.expected_commit_state,
        "expected_propagated_local_exception_tag": (
            spec.expected_local_exception_tag
        ),
        "expected_visible_prefix": spec.expected_visible_prefix,
        "expected_owner_activation_state": spec.expected_owner_state,
        "expected_provider_state": spec.expected_provider_state,
        "expected_sink_state": spec.expected_sink_state,
        "expected_callback_acknowledged": spec.expected_acknowledged,
        "expected_injection_target_hits": (
            spec.expected_injection_target_hits
        ),
        "pass_predicates": list(spec.pass_predicates),
    }


def _validate_primary_observation(
    spec: CaseSpec,
    actual: RuntimeObservation,
) -> None:
    _require(type(actual) is RuntimeObservation, spec.case_id + ".runtime_observation_type")
    expected = _case_expected_object(spec)
    primary = {
        "exception_class": actual.exception_class,
        "code": actual.code,
        "phase": actual.phase,
        "commit_state": actual.commit_state,
        "propagated_local_exception_tag": actual.propagated_local_exception_tag,
        "visible_prefix": actual.visible_prefix,
        "owner_activation_state": actual.owner_activation_state,
        "provider_state": actual.provider_state,
        "sink_state": actual.sink_state,
        "callback_acknowledged": actual.callback_acknowledged,
        "injection_target_hits": actual.injection_target_hits,
    }
    _require(set(primary) == set(expected), spec.case_id + ".primary_observation_fields")
    for field_name, expected_value in expected.items():
        _compare_primary_field(
            spec.case_id,
            field_name,
            primary[field_name],
            expected_value,
        )
    injection = actual.injection
    _require(
        injection.total_calls >= injection.target_matches,
        spec.case_id + ".injection_total_calls",
        injection.total_calls,
    )
    _require(
        injection.target_matches == injection.injected_actions,
        spec.case_id + ".injection_action_consistency",
        injection.injected_actions,
    )
    _require(
        injection.target_matches == injection.aggregate_delta,
        spec.case_id + ".injection_delta_consistency",
        injection.aggregate_delta,
    )
    _require(
        actual.injection_target_hits == injection.target_matches,
        spec.case_id + ".injection_primary_consistency",
        actual.injection_target_hits,
    )


def _case_artifact_refs(case_directory: Path) -> list[str]:
    return sorted(_tree_entries_no_follow(case_directory))


def _closed_case_observation(
    actual: RuntimeObservation,
    case_directory: Path,
    operation_delta: dict[str, int],
) -> dict[str, object]:
    return {
        "exception_class": actual.exception_class,
        "code": actual.code,
        "phase": actual.phase,
        "commit_state": actual.commit_state,
        "propagated_local_exception_tag": actual.propagated_local_exception_tag,
        "visible_prefix": actual.visible_prefix,
        "owner_activation_state": actual.owner_activation_state,
        "provider_state": actual.provider_state,
        "sink_state": actual.sink_state,
        "callback_acknowledged": actual.callback_acknowledged,
        "injection_target_hits": actual.injection_target_hits,
        "artifact_inventory_refs": _case_artifact_refs(case_directory),
        "operation_counts": operation_delta,
    }


def _not_run_case_record(spec: CaseSpec) -> dict[str, object]:
    result = _case_manifest_entry(spec)
    result["observed"] = None
    result["status"] = "NOT_RUN"
    return result


def _first_failure_object(
    spec: CaseSpec,
    error: BaseException,
    observed: dict[str, object],
) -> dict[str, object]:
    if isinstance(error, ValidatorFailure):
        category = error.category
        assertion_id = error.assertion_id
    elif isinstance(error, ProhibitedOperation):
        category = "prohibited_operation"
        assertion_id = "audit.prohibited_operation"
    else:
        category = "validator_internal_exception"
        assertion_id = "case.unexpected_exception"
    return {
        "case_id": spec.case_id,
        "assertion_id": assertion_id,
        "expected": _case_expected_object(spec),
        "observed": observed,
        "failure_category": category,
    }


def _run_cases(
    root: Path,
    counters: dict[str, int],
) -> tuple[list[dict[str, object]], dict[str, object] | None]:
    cases_root = root / "cases"
    records: list[dict[str, object]] = []
    first_failure: dict[str, object] | None = None
    for spec in CASE_SPECS:
        if first_failure is not None:
            records.append(_not_run_case_record(spec))
            continue
        case_directory = cases_root / f"{spec.ordinal:03d}_{spec.case_id}"
        _require(_lstat_optional(case_directory) is None, spec.case_id + ".fresh_case")
        os.mkdir(case_directory, 0o700)
        counters["cases_started"] += 1
        context = CaseContext(
            spec=spec,
            root=root,
            case_directory=case_directory,
            counters=counters,
        )
        before = dict(counters)
        record = _case_manifest_entry(spec)
        actual: RuntimeObservation | None = None
        capture_attempted = False
        try:
            outcome = _dispatch_case(context)
            _require(not context.injection_active, spec.case_id + ".injection_restored")
            delta = _counter_delta(before, counters)
            capture_attempted = True
            actual = _capture_runtime_observation(context, outcome, delta)
            _validate_primary_observation(spec, actual)
            _require(
                delta["injection_target_hits"]
                == spec.expected_injection_target_hits,
                spec.case_id + ".aggregate_injection_hits",
                delta["injection_target_hits"],
            )
            record["observed"] = _closed_case_observation(
                actual,
                case_directory,
                delta,
            )
            record["status"] = "PASS"
            counters["cases_passed"] += 1
        except BaseException as error:
            _require(not context.injection_active, spec.case_id + ".injection_leaked")
            counters["cases_failed"] += 1
            failure_delta = _counter_delta(before, counters)
            failure_local_tag = {
                LocalDefinitiveError: "definitive",
                LocalTimeoutError: "timeout",
                LocalCancellationError: "cancellation",
                LocalConnectionError: "connection",
                LocalAcknowledgementError: "acknowledgement",
                LocalUnclassifiedError: "unclassified",
            }.get(type(error))
            if actual is None and not capture_attempted:
                stable = _stable_error_object(error)
                failure_outcome = dict(stable)
                failure_outcome["local_exception_tag"] = failure_local_tag
                failure_outcome["details"] = {}
                capture_attempted = True
                try:
                    actual = _capture_runtime_observation(
                        context,
                        failure_outcome,
                        failure_delta,
                    )
                except BaseException:
                    actual = None
            if actual is not None:
                observed_record = _closed_case_observation(
                    actual,
                    case_directory,
                    failure_delta,
                )
            else:
                stable = _stable_error_object(error)
                observed_record = {
                    "exception_class": stable["exception_class"],
                    "code": stable["code"],
                    "phase": stable["phase"],
                    "commit_state": stable["commit_state"],
                    "propagated_local_exception_tag": failure_local_tag,
                    "visible_prefix": None,
                    "owner_activation_state": None,
                    "provider_state": None,
                    "sink_state": None,
                    "callback_acknowledged": None,
                    "injection_target_hits": failure_delta["injection_target_hits"],
                    "artifact_inventory_refs": _case_artifact_refs(case_directory),
                    "operation_counts": failure_delta,
                }
            failure = _first_failure_object(spec, error, observed_record)
            record["observed"] = observed_record
            record["status"] = "FAILED"
            first_failure = failure
        records.append(record)
    counters["cases_not_run"] = 99 - counters["cases_started"]
    return records, first_failure


def _inventory_case_id(relative: Path) -> str:
    parts = relative.parts
    _require(len(parts) >= 2 and parts[0] == "cases", "inventory.case_path")
    first = parts[1]
    _require(len(first) == 8 and first[3] == "_", "inventory.case_directory", first)
    ordinal_text = first[:3]
    case_id = first[4:]
    _require(ordinal_text.isdigit(), "inventory.case_ordinal", ordinal_text)
    ordinal = int(ordinal_text)
    _require(1 <= ordinal <= 99, "inventory.case_ordinal_range", ordinal)
    spec = CASE_SPECS[ordinal - 1]
    _require(case_id == spec.case_id, "inventory.case_id", case_id)
    return case_id


def _relative_symlink_target(
    root: Path,
    path: Path,
    target: str,
) -> str:
    target_path = Path(target)
    _require(not target_path.is_absolute(), "inventory.absolute_symlink")
    lexical = Path(os.path.normpath(path.parent / target_path))
    try:
        relative = lexical.relative_to(root)
    except ValueError as error:
        raise ValidatorFailure(
            "inventory_path_escape",
            "inventory.symlink_escape",
        ) from error
    return relative.as_posix()


def _inventory_cases(
    root: Path,
    counters: dict[str, int],
) -> dict[str, object]:
    cases_root = root / "cases"
    _require_real_directory(cases_root, "inventory.cases_root")
    entries: list[dict[str, object]] = []

    def visit(directory: Path) -> None:
        before = os.lstat(directory)
        _require(stat.S_ISDIR(before.st_mode), "inventory.directory_before")
        with os.scandir(directory) as iterator:
            children = sorted(iterator, key=lambda item: item.name)
        for child in children:
            path = Path(child.path)
            relative = path.relative_to(root)
            info = child.stat(follow_symlinks=False)
            mode = stat.S_IMODE(info.st_mode)
            case_id = _inventory_case_id(relative)
            entry: dict[str, object] = {
                "relative_path": relative.as_posix(),
                "kind": None,
                "mode": mode,
                "byte_count": None,
                "sha256": None,
                "symlink_target_relative": None,
                "case_id": case_id,
            }
            if stat.S_ISLNK(info.st_mode):
                target = os.readlink(path)
                after = os.lstat(path)
                _require(
                    after.st_dev == info.st_dev and after.st_ino == info.st_ino,
                    "inventory.symlink_race",
                    relative.as_posix(),
                )
                entry["kind"] = "symlink"
                entry["symlink_target_relative"] = _relative_symlink_target(
                    root,
                    path,
                    target,
                )
            elif stat.S_ISREG(info.st_mode):
                observed_sha, byte_count, opened = _sha256_file_no_follow(path)
                _require(
                    opened.st_dev == info.st_dev and opened.st_ino == info.st_ino,
                    "inventory.file_race",
                    relative.as_posix(),
                )
                _require(byte_count == info.st_size, "inventory.file_size_race")
                counters["inventory_files_hashed"] += 1
                entry["kind"] = "regular_file"
                entry["byte_count"] = byte_count
                entry["sha256"] = observed_sha
            elif stat.S_ISDIR(info.st_mode):
                entry["kind"] = "directory"
                visit(path)
                after = os.lstat(path)
                _require(
                    after.st_dev == info.st_dev and after.st_ino == info.st_ino,
                    "inventory.directory_race",
                    relative.as_posix(),
                )
            else:
                raise ValidatorFailure(
                    "inventory_unknown_kind",
                    "inventory.entry_kind",
                    relative.as_posix(),
                )
            entries.append(entry)
        after_directory = os.lstat(directory)
        _require(
            after_directory.st_dev == before.st_dev
            and after_directory.st_ino == before.st_ino,
            "inventory.parent_race",
        )

    visit(cases_root)
    entries.sort(key=lambda entry: str(entry["relative_path"]))
    return {
        "schema_version": INVENTORY_SCHEMA_VERSION,
        "root_relative": ONE_SHOT_ROOT_RELATIVE.as_posix(),
        "entries": entries,
    }


def _install_audit_guard(
    prohibited: dict[str, int],
) -> Callable[[], None]:
    import_window = {"open": True}

    def reject(counter: str, assertion_id: str) -> None:
        prohibited[counter] += 1
        raise ProhibitedOperation(
            "prohibited_operation",
            assertion_id,
            {"counter": counter},
        )

    def audit(event: str, arguments: tuple[object, ...]) -> None:
        if event == "import":
            name = arguments[0] if arguments and type(arguments[0]) is str else ""
            root_name = name.split(".", 1)[0]
            if root_name == PERSISTENCE_MODULE_NAME:
                return
            if root_name in sys.stdlib_module_names:
                return
            lowered = root_name.lower()
            if root_name == "run_evidence_constrained_path_tests_v3":
                reject("runner_imports", "audit.runner_import")
            if "controller" in lowered:
                reject("controller_imports", "audit.controller_import")
            if "taxonomy" in lowered:
                reject("taxonomy_imports", "audit.taxonomy_import")
            if "evaluation" in lowered:
                reject("evaluation_imports", "audit.evaluation_import")
            if "protocol" in lowered:
                reject("protocol_imports", "audit.protocol_import")
            if "provider" in lowered:
                reject("provider_wrapper_imports", "audit.provider_wrapper_import")
            reject("third_party_imports", "audit.third_party_import")
        if event in {"socket.connect", "socket.bind", "socket.listen"}:
            reject("network_calls", "audit.network")
        if event in {
            "os.system", "os.posix_spawn", "os.spawn", "subprocess.Popen",
        }:
            reject("subprocess_or_shell_calls", "audit.process")
        if event in {"compile", "exec"} and not import_window["open"]:
            reject("other_project_module_imports", "audit.dynamic_code")

    sys.addaudithook(audit)

    def close_import_window() -> None:
        import_window["open"] = False

    return close_import_window


def _parse_identity_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("--expected-validator-sha256", required=True)
    parser.add_argument("--expected-validator-design-sha256", required=True)
    parser.add_argument("--expected-validator-static-review-sha256", required=True)
    arguments = parser.parse_args()
    for name, value in vars(arguments).items():
        _require(_is_lower_sha256(value), "cli.invalid_sha256", name)
    return arguments


def _preclaim_identity_gate(
    arguments: argparse.Namespace,
) -> tuple[Path, dict[str, str], str, str]:
    project_root = Path(__file__).resolve().parents[2]
    source_path = project_root / VALIDATOR_SOURCE_RELATIVE
    _require(
        Path(__file__).resolve() == source_path,
        "identity.validator_source_path",
    )
    source_sha, _, _ = _sha256_file_no_follow(source_path)
    _require(
        source_sha == arguments.expected_validator_sha256,
        "identity.validator_source_sha",
    )
    observed_inputs: dict[str, str] = {}
    for name, (relative, expected) in FROZEN_INPUTS.items():
        observed_inputs[name] = _hash_frozen_file(
            project_root,
            relative,
            expected,
        )
    design_sha = observed_inputs["validator_design"]
    _require(
        design_sha == arguments.expected_validator_design_sha256,
        "identity.validator_design_argument",
    )
    static_review_path = project_root / STATIC_REVIEW_RELATIVE
    static_review_info = _require_regular_file(
        static_review_path,
        "identity.validator_static_review",
    )
    static_review_sha, static_review_size, opened = _sha256_file_no_follow(
        static_review_path
    )
    _require(
        opened.st_dev == static_review_info.st_dev
        and opened.st_ino == static_review_info.st_ino
        and static_review_size == static_review_info.st_size,
        "identity.validator_static_review_race",
    )
    _require(
        static_review_sha == arguments.expected_validator_static_review_sha256,
        "identity.validator_static_review_argument",
    )
    fixed_root = project_root / ONE_SHOT_ROOT_RELATIVE
    receipt = project_root / RECEIPT_RELATIVE
    fixed_outputs = (
        fixed_root,
        receipt,
        receipt.with_name(receipt.name + ".tmp"),
        fixed_root / "artifact_inventory.json",
        fixed_root / "artifact_inventory.json.tmp",
        fixed_root / "case_state.json",
        fixed_root / "case_state.json.tmp",
        fixed_root / "validator_result.json",
        fixed_root / "validator_result.json.tmp",
    )
    for path in fixed_outputs:
        _require(
            _lstat_optional(path) is None,
            "identity.fixed_output_exists",
            path.relative_to(project_root).as_posix(),
        )
    return project_root, observed_inputs, source_sha, static_review_sha


def _verify_loaded_persistence(project_root: Path) -> None:
    expected_path = project_root / FROZEN_INPUTS["persistence_module"][0]
    loaded_file = getattr(persistence, "__file__", None)
    _require(type(loaded_file) is str, "identity.persistence_file_missing")
    _require(
        Path(loaded_file).resolve() == expected_path,
        "identity.persistence_loaded_path",
    )
    observed, _, _ = _sha256_file_no_follow(expected_path)
    _require(
        observed == FROZEN_INPUTS["persistence_module"][1],
        "identity.persistence_loaded_sha",
    )


def _claims(result: str, passed: int) -> dict[str, object]:
    return {
        "scope": "validator_local_persistence_primitives_only",
        "persistence_validator_case_count": 99,
        "persistence_validator_cases_passed": passed,
        "matched_expected_failures_are_validator_observations_only": True,
        "filesystem_runtime_semantics_outside_this_run_unvalidated": True,
        "provider_API_behavior_unvalidated": True,
        "hold7_passed": False,
        "provider_passed": False,
        "RC3_passed": False,
        "aggregate_language": result,
    }


def _write_outputs(
    project_root: Path,
    root: Path,
    observed_inputs: dict[str, str],
    source_sha: str,
    static_review_sha: str,
    records: list[dict[str, object]],
    first_failure: dict[str, object] | None,
    counters: dict[str, int],
    prohibited: dict[str, int],
) -> str:
    inventory = _inventory_cases(root, counters)
    manifest = [_case_manifest_entry(spec) for spec in CASE_SPECS]
    manifest_sha = _sha256_bytes(_canonical_json_bytes(manifest))
    case_state = {
        "schema_version": CASE_STATE_SCHEMA_VERSION,
        "case_manifest": manifest,
        "case_manifest_sha256": manifest_sha,
        "cases": records,
        "first_failure": first_failure,
        "not_run_suffix_count": counters["cases_not_run"],
    }
    all_prohibited_zero = all(value == 0 for value in prohibited.values())
    result_name = (
        "PASS"
        if counters["cases_passed"] == 99
        and counters["cases_failed"] == 0
        and counters["cases_not_run"] == 0
        and first_failure is None
        and all_prohibited_zero
        else "FAILED_STOP"
    )
    inventory_sha = _sha256_bytes(_canonical_json_bytes(inventory))
    case_state_sha = _sha256_bytes(_canonical_json_bytes(case_state))
    result = {
        "schema_version": RESULT_SCHEMA_VERSION,
        "stage": EXECUTION_STAGE,
        "result": result_name,
        "frozen_input_sha256s": observed_inputs,
        "validator_source_sha256": source_sha,
        "validator_module_name": VALIDATOR_MODULE_NAME,
        "validator_design_sha256": observed_inputs["validator_design"],
        "validator_static_review_sha256": static_review_sha,
        "persistence_module_sha256": observed_inputs["persistence_module"],
        "case_manifest_sha256": manifest_sha,
        "case_state_sha256": case_state_sha,
        "artifact_inventory_sha256": inventory_sha,
        "operation_counts": dict(counters),
        "prohibited_operation_counts": dict(prohibited),
        "first_failure": first_failure,
        "claims": _claims(result_name, counters["cases_passed"]),
    }
    inventory_path = root / "artifact_inventory.json"
    case_state_path = root / "case_state.json"
    result_path = root / "validator_result.json"
    inventory_written_sha, inventory_bytes = _atomic_no_replace_json(
        inventory_path,
        inventory,
    )
    _require(inventory_written_sha == inventory_sha, "output.inventory_sha")
    case_state_written_sha, case_state_bytes = _atomic_no_replace_json(
        case_state_path,
        case_state,
    )
    _require(case_state_written_sha == case_state_sha, "output.case_state_sha")
    result_sha, result_bytes = _atomic_no_replace_json(result_path, result)
    receipt = {
        "schema_version": RECEIPT_SCHEMA_VERSION,
        "stage": EXECUTION_STAGE,
        "result": result_name,
        "root_relative": ONE_SHOT_ROOT_RELATIVE.as_posix(),
        "case_counts": {
            "planned": 99,
            "started": counters["cases_started"],
            "passed": counters["cases_passed"],
            "failed": counters["cases_failed"],
            "not_run": counters["cases_not_run"],
        },
        "frozen_input_sha256s": observed_inputs,
        "validator_source_sha256": source_sha,
        "validator_module_name": VALIDATOR_MODULE_NAME,
        "validator_design_sha256": observed_inputs["validator_design"],
        "validator_static_review_sha256": static_review_sha,
        "persistence_module_sha256": observed_inputs["persistence_module"],
        "aggregate_artifacts": {
            "artifact_inventory.json": {
                "sha256": inventory_written_sha,
                "byte_count": inventory_bytes,
            },
            "case_state.json": {
                "sha256": case_state_written_sha,
                "byte_count": case_state_bytes,
            },
            "validator_result.json": {
                "sha256": result_sha,
                "byte_count": result_bytes,
            },
        },
    }
    _atomic_no_replace_json(project_root / RECEIPT_RELATIVE, receipt)
    return result_name


def main() -> int:
    global persistence
    sys.dont_write_bytecode = True
    try:
        arguments = _parse_identity_arguments()
        _validate_manifest()
        project_root, observed_inputs, source_sha, static_review_sha = (
            _preclaim_identity_gate(arguments)
        )
        counters = _empty_operation_counts()
        counters["cases_planned"] = 99
        prohibited = _empty_prohibited_counts()
        close_import_window = _install_audit_guard(prohibited)
        import prospective_rc3_hold7_api_observation_persistence_primitives_v1 as persistence
        close_import_window()
        _verify_loaded_persistence(project_root)
        root = project_root / ONE_SHOT_ROOT_RELATIVE
        os.mkdir(root, 0o700)
        os.mkdir(root / "cases", 0o700)
        records, first_failure = _run_cases(root, counters)
        result = _write_outputs(
            project_root,
            root,
            observed_inputs,
            source_sha,
            static_review_sha,
            records,
            first_failure,
            counters,
            prohibited,
        )
        return 0 if result == "PASS" else 1
    except BaseException:
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
