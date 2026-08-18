"""Closed, single-use Route A state-machine orchestration.

This module owns no network, filesystem, provider, credential, or secret
capability. Effects remain behind the five caller-injected frozen ports.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Protocol

from blind_route_a_contracts_v1 import (
    NextDecision,
    RouteAStatus,
    require_lower_sha256,
    require_nfc,
)


MODULE_ID = "BLIND_ROUTE_A_SUPERVISOR@v1"
SCHEMA_VERSION = "blind_route_a_supervisor_schema_v1"


class SupervisorState(str, Enum):
    PRESTART = "PRESTART"
    PAYLOAD_VERIFIED = "PAYLOAD_VERIFIED"
    SOURCE_FETCHED = "SOURCE_FETCHED"
    REQUEST_PACKAGED = "REQUEST_PACKAGED"
    API_CALLED_ONCE = "API_CALLED_ONCE"
    PROVIDER_IDENTITY_VERIFIED = "PROVIDER_IDENTITY_VERIFIED"
    OUTPUT_VALIDATED = "OUTPUT_VALIDATED"
    ARTIFACT_FROZEN = "ARTIFACT_FROZEN"
    CLOSED = "CLOSED"
    FAILED_CLOSED = "FAILED_CLOSED"


class SupervisorFailureCode(str, Enum):
    AUTHORIZATION_INVALID = "AUTHORIZATION_INVALID"
    MODULE_SET_INVALID = "MODULE_SET_INVALID"
    PAYLOAD_VERIFICATION_FAILED = "PAYLOAD_VERIFICATION_FAILED"
    SOURCE_FETCH_FAILED = "SOURCE_FETCH_FAILED"
    REQUEST_PACKAGING_FAILED = "REQUEST_PACKAGING_FAILED"
    API_CALL_FAILED = "API_CALL_FAILED"
    PROVIDER_IDENTITY_FAILED = "PROVIDER_IDENTITY_FAILED"
    OUTPUT_VALIDATION_FAILED = "OUTPUT_VALIDATION_FAILED"
    ARTIFACT_FREEZE_FAILED = "ARTIFACT_FREEZE_FAILED"
    AUDIT_APPEND_FAILED = "AUDIT_APPEND_FAILED"
    STATE_TRANSITION_INVALID = "STATE_TRANSITION_INVALID"
    SECOND_EXECUTION_FORBIDDEN = "SECOND_EXECUTION_FORBIDDEN"


class _AuditTransitionFailure(RuntimeError):
    pass


@dataclass(frozen=True, slots=True)
class SupervisorFailure:
    code: SupervisorFailureCode
    failed_state: SupervisorState
    detail_type: str

    def __post_init__(self) -> None:
        require_nfc(self.detail_type, field="failure.detail_type")


@dataclass(frozen=True, slots=True)
class StageEvidence:
    object_id: str
    evidence_sha256: str
    value: object

    def __post_init__(self) -> None:
        require_nfc(self.object_id, field="stage_evidence.object_id")
        require_lower_sha256(
            self.evidence_sha256, field="stage_evidence.evidence_sha256"
        )


@dataclass(frozen=True, slots=True)
class ProviderCallEvidence:
    response: StageEvidence
    provider_identity_sha256: str
    invocation_count: int

    def __post_init__(self) -> None:
        require_lower_sha256(
            self.provider_identity_sha256,
            field="provider_call.provider_identity_sha256",
        )
        if type(self.invocation_count) is not int or self.invocation_count != 1:
            raise ValueError("provider invocation count must be exactly one")


@dataclass(frozen=True, slots=True)
class AuditTransitionReceipt:
    event_id: str
    chain_head_sha256: str

    def __post_init__(self) -> None:
        require_nfc(self.event_id, field="audit_receipt.event_id")
        require_lower_sha256(
            self.chain_head_sha256, field="audit_receipt.chain_head_sha256"
        )


class RequestPackagingPort(Protocol):
    def verify_frozen_payloads_once(
        self, frozen_hash_manifest: tuple[tuple[str, str], ...]
    ) -> StageEvidence:
        ...

    def package_request_once(
        self, payload_evidence: StageEvidence, source_evidence: StageEvidence
    ) -> StageEvidence:
        ...


class ExactSourceFetchPort(Protocol):
    def fetch_exact_source_once(
        self, payload_evidence: StageEvidence
    ) -> StageEvidence:
        ...


class APITransportPort(Protocol):
    def invoke_provider_once(
        self, request_evidence: StageEvidence
    ) -> ProviderCallEvidence:
        ...


class ArtifactFreezerPort(Protocol):
    def validate_reviewer_output_once(
        self, provider_response: StageEvidence
    ) -> StageEvidence:
        ...

    def freeze_artifact_once(
        self, validated_output: StageEvidence
    ) -> StageEvidence:
        ...


class AuditAppendPort(Protocol):
    def append_transition_once(
        self,
        *,
        from_state: SupervisorState,
        to_state: SupervisorState,
        evidence_sha256: str,
    ) -> AuditTransitionReceipt:
        ...


@dataclass(frozen=True, slots=True)
class RouteAExecutionAuthorization:
    authorization_id: str
    frozen_hash_manifest: tuple[tuple[str, str], ...]
    module_hash_manifest: tuple[tuple[str, str], ...]
    validator_evidence_hash: str
    request_packaging_port: RequestPackagingPort
    source_fetch_port: ExactSourceFetchPort
    api_transport_port: APITransportPort
    audit_port: AuditAppendPort
    freezer_port: ArtifactFreezerPort

    def __post_init__(self) -> None:
        require_nfc(self.authorization_id, field="authorization.authorization_id")
        if not self.authorization_id:
            raise ValueError("authorization_id must be nonempty")
        require_lower_sha256(
            self.validator_evidence_hash,
            field="authorization.validator_evidence_hash",
        )
        _validate_named_hashes(
            self.frozen_hash_manifest,
            field="authorization.frozen_hash_manifest",
        )
        _validate_named_hashes(
            self.module_hash_manifest,
            field="authorization.module_hash_manifest",
        )
        if len(self.module_hash_manifest) != 7:
            raise ValueError("module hash manifest must contain exactly seven items")


@dataclass(frozen=True, slots=True)
class RouteAExecutionReceipt:
    authorization_id: str
    state_transitions: tuple[tuple[SupervisorState, SupervisorState], ...]
    final_state: SupervisorState
    request_count: int
    source_fetch_count: int
    provider_call_count: int
    submission_count: int
    audit_chain_head: str
    artifact_freeze_receipt: object | None
    route_a_status: RouteAStatus
    next_decision: NextDecision
    failure: SupervisorFailure | None

    def __post_init__(self) -> None:
        require_nfc(self.authorization_id, field="receipt.authorization_id")
        if self.audit_chain_head:
            require_lower_sha256(
                self.audit_chain_head, field="receipt.audit_chain_head"
            )
        for field_name, value in (
            ("request_count", self.request_count),
            ("source_fetch_count", self.source_fetch_count),
            ("provider_call_count", self.provider_call_count),
            ("submission_count", self.submission_count),
        ):
            if type(value) is not int or value not in (0, 1):
                raise ValueError(f"{field_name} must be exactly zero or one")


PUBLIC_INPUT_TYPE = RouteAExecutionAuthorization
PUBLIC_OUTPUT_TYPE = RouteAExecutionReceipt
TYPED_FAILURE_ENUM = SupervisorFailureCode


_TRANSITIONS = {
    SupervisorState.PRESTART: SupervisorState.PAYLOAD_VERIFIED,
    SupervisorState.PAYLOAD_VERIFIED: SupervisorState.SOURCE_FETCHED,
    SupervisorState.SOURCE_FETCHED: SupervisorState.REQUEST_PACKAGED,
    SupervisorState.REQUEST_PACKAGED: SupervisorState.API_CALLED_ONCE,
    SupervisorState.API_CALLED_ONCE: SupervisorState.PROVIDER_IDENTITY_VERIFIED,
    SupervisorState.PROVIDER_IDENTITY_VERIFIED: SupervisorState.OUTPUT_VALIDATED,
    SupervisorState.OUTPUT_VALIDATED: SupervisorState.ARTIFACT_FROZEN,
    SupervisorState.ARTIFACT_FROZEN: SupervisorState.CLOSED,
}


def _validate_named_hashes(
    values: tuple[tuple[str, str], ...], *, field: str
) -> None:
    if type(values) is not tuple or not values:
        raise TypeError(f"{field} must be a nonempty tuple")
    names: list[str] = []
    for index, item in enumerate(values):
        if type(item) is not tuple or len(item) != 2:
            raise TypeError(f"{field}[{index}] must be an exact pair")
        name, digest = item
        require_nfc(name, field=f"{field}[{index}].name")
        if not name:
            raise ValueError(f"{field}[{index}].name must be nonempty")
        require_lower_sha256(digest, field=f"{field}[{index}].sha256")
        names.append(name)
    if len(names) != len(set(names)):
        raise ValueError(f"{field} contains duplicate names")


class RouteASupervisor:
    """Single-use coordinator; every failure is terminal and selects Route D."""

    __slots__ = ("_used",)

    def __init__(self) -> None:
        self._used = False

    def execute_once(
        self, authorization: RouteAExecutionAuthorization
    ) -> RouteAExecutionReceipt:
        if self._used:
            return _failed_receipt(
                authorization.authorization_id,
                transitions=(),
                request_count=0,
                source_fetch_count=0,
                provider_call_count=0,
                submission_count=0,
                audit_head="",
                code=SupervisorFailureCode.SECOND_EXECUTION_FORBIDDEN,
                failed_state=SupervisorState.PRESTART,
                detail_type="SECOND_EXECUTION_FORBIDDEN",
            )
        self._used = True
        state = SupervisorState.PRESTART
        transitions: list[tuple[SupervisorState, SupervisorState]] = []
        audit_head = ""
        request_count = 0
        source_fetch_count = 0
        provider_call_count = 0
        submission_count = 0
        freeze_receipt: object | None = None

        try:
            payload = (
                authorization.request_packaging_port.verify_frozen_payloads_once(
                    authorization.frozen_hash_manifest
                )
            )
            state, audit_head = _advance(
                authorization.audit_port,
                state,
                SupervisorState.PAYLOAD_VERIFIED,
                payload.evidence_sha256,
                transitions,
            )

            source = authorization.source_fetch_port.fetch_exact_source_once(payload)
            source_fetch_count = 1
            state, audit_head = _advance(
                authorization.audit_port,
                state,
                SupervisorState.SOURCE_FETCHED,
                source.evidence_sha256,
                transitions,
            )

            request = authorization.request_packaging_port.package_request_once(
                payload, source
            )
            request_count = 1
            state, audit_head = _advance(
                authorization.audit_port,
                state,
                SupervisorState.REQUEST_PACKAGED,
                request.evidence_sha256,
                transitions,
            )

            provider_call = authorization.api_transport_port.invoke_provider_once(
                request
            )
            provider_call_count = provider_call.invocation_count
            state, audit_head = _advance(
                authorization.audit_port,
                state,
                SupervisorState.API_CALLED_ONCE,
                provider_call.response.evidence_sha256,
                transitions,
            )
            state, audit_head = _advance(
                authorization.audit_port,
                state,
                SupervisorState.PROVIDER_IDENTITY_VERIFIED,
                provider_call.provider_identity_sha256,
                transitions,
            )

            validated = (
                authorization.freezer_port.validate_reviewer_output_once(
                    provider_call.response
                )
            )
            state, audit_head = _advance(
                authorization.audit_port,
                state,
                SupervisorState.OUTPUT_VALIDATED,
                validated.evidence_sha256,
                transitions,
            )

            frozen = authorization.freezer_port.freeze_artifact_once(validated)
            submission_count = 1
            freeze_receipt = frozen.value
            state, audit_head = _advance(
                authorization.audit_port,
                state,
                SupervisorState.ARTIFACT_FROZEN,
                frozen.evidence_sha256,
                transitions,
            )
            state, audit_head = _advance(
                authorization.audit_port,
                state,
                SupervisorState.CLOSED,
                frozen.evidence_sha256,
                transitions,
            )
            return RouteAExecutionReceipt(
                authorization_id=authorization.authorization_id,
                state_transitions=tuple(transitions),
                final_state=state,
                request_count=request_count,
                source_fetch_count=source_fetch_count,
                provider_call_count=provider_call_count,
                submission_count=submission_count,
                audit_chain_head=audit_head,
                artifact_freeze_receipt=freeze_receipt,
                route_a_status=RouteAStatus.COMPLETE,
                next_decision=NextDecision.NONE,
                failure=None,
            )
        except _AuditTransitionFailure as exc:
            code = SupervisorFailureCode.AUDIT_APPEND_FAILED
            detail_type = type(exc.__cause__).__name__ if exc.__cause__ else type(exc).__name__
        except Exception as exc:
            code = _failure_code_for_state(state)
            detail_type = type(exc).__name__
        return _failed_receipt(
            authorization.authorization_id,
            transitions=tuple(transitions),
            request_count=request_count,
            source_fetch_count=source_fetch_count,
            provider_call_count=provider_call_count,
            submission_count=submission_count,
            audit_head=audit_head,
            code=code,
            failed_state=state,
            detail_type=detail_type,
        )


def _advance(
    audit_port: AuditAppendPort,
    from_state: SupervisorState,
    to_state: SupervisorState,
    evidence_sha256: str,
    transitions: list[tuple[SupervisorState, SupervisorState]],
) -> tuple[SupervisorState, str]:
    require_lower_sha256(evidence_sha256, field="transition.evidence_sha256")
    if _TRANSITIONS.get(from_state) is not to_state:
        raise ValueError("closed state-machine transition rejected")
    try:
        receipt = audit_port.append_transition_once(
            from_state=from_state,
            to_state=to_state,
            evidence_sha256=evidence_sha256,
        )
    except Exception as exc:
        raise _AuditTransitionFailure("audit append failed") from exc
    transitions.append((from_state, to_state))
    return to_state, receipt.chain_head_sha256


def _failure_code_for_state(state: SupervisorState) -> SupervisorFailureCode:
    return {
        SupervisorState.PRESTART: SupervisorFailureCode.PAYLOAD_VERIFICATION_FAILED,
        SupervisorState.PAYLOAD_VERIFIED: SupervisorFailureCode.SOURCE_FETCH_FAILED,
        SupervisorState.SOURCE_FETCHED: SupervisorFailureCode.REQUEST_PACKAGING_FAILED,
        SupervisorState.REQUEST_PACKAGED: SupervisorFailureCode.API_CALL_FAILED,
        SupervisorState.API_CALLED_ONCE: SupervisorFailureCode.PROVIDER_IDENTITY_FAILED,
        SupervisorState.PROVIDER_IDENTITY_VERIFIED: (
            SupervisorFailureCode.OUTPUT_VALIDATION_FAILED
        ),
        SupervisorState.OUTPUT_VALIDATED: SupervisorFailureCode.ARTIFACT_FREEZE_FAILED,
        SupervisorState.ARTIFACT_FROZEN: SupervisorFailureCode.AUDIT_APPEND_FAILED,
        SupervisorState.CLOSED: SupervisorFailureCode.STATE_TRANSITION_INVALID,
        SupervisorState.FAILED_CLOSED: SupervisorFailureCode.STATE_TRANSITION_INVALID,
    }[state]


def _failed_receipt(
    authorization_id: str,
    *,
    transitions: tuple[tuple[SupervisorState, SupervisorState], ...],
    request_count: int,
    source_fetch_count: int,
    provider_call_count: int,
    submission_count: int,
    audit_head: str,
    code: SupervisorFailureCode,
    failed_state: SupervisorState,
    detail_type: str,
) -> RouteAExecutionReceipt:
    return RouteAExecutionReceipt(
        authorization_id=authorization_id,
        state_transitions=transitions
        + ((failed_state, SupervisorState.FAILED_CLOSED),),
        final_state=SupervisorState.FAILED_CLOSED,
        request_count=request_count,
        source_fetch_count=source_fetch_count,
        provider_call_count=provider_call_count,
        submission_count=submission_count,
        audit_chain_head=audit_head,
        artifact_freeze_receipt=None,
        route_a_status=RouteAStatus.FAILED_CLOSED,
        next_decision=NextDecision.ROUTE_D,
        failure=SupervisorFailure(
            code=code,
            failed_state=failed_state,
            detail_type=detail_type,
        ),
    )
