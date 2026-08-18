"""Canonical, bytes-only Route A blind-review request packaging.

The packager has no filesystem, environment, network, provider, or context
access. All payload and source bytes are supplied explicitly by the caller.
"""

from __future__ import annotations

import base64
from dataclasses import dataclass
from enum import Enum

from blind_route_a_contracts_v1 import (
    CanonicalReviewRequestEnvelope,
    FixedGenerationParameters,
    FrozenPayloadBytes,
    RequestedProviderIdentity,
    SourceEvidenceBundle,
    canonical_json_digest,
    pairs_to_closed_object,
    require_lower_sha256,
    require_nfc,
    sha256_bytes,
    strict_utf8_text,
)


MODULE_ID = "BLIND_ROUTE_A_REQUEST_PACKAGER@v1"
SCHEMA_VERSION = "blind_route_a_request_packager_schema_v1"

CANDIDATE_ID = "C1A_CAND_0006"
MAXIMUM_REQUEST_ENVELOPE_BYTES = 16 * 1024 * 1024

_PAYLOAD_ORDER = (
    (
        "candidate_identity",
        "min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_candidate_identity_projection_v1.md",
        "afe279d27d2f4064ad05ce92dbbabee2bfa1b6269638fa6aac3bd16c11353c8e",
    ),
    (
        "C0_normative",
        "min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_C0_normative_projection_v1.md",
        "fe51d5e9e3df609cdeeefbd3b83966ab453a4b116fabd6a846948437e5d85d50",
    ),
    (
        "amendment_normative",
        "min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_amendment_normative_projection_v1.md",
        "ca1775bf97b910d9857e179174b32c6c172845d9356a3de660d4d23002ebf5f8",
    ),
    (
        "neutral_template",
        "min_exec_v1_stage_C1_C_CAND_0006_neutral_exact_source_verification_template_v2.md",
        "6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901",
    ),
    (
        "permit_projection",
        "min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_pre_review_permit_manifest_projection_v1.md",
        "0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6",
    ),
)

_OBSERVATION_BEGIN = "<!-- BEGIN_TEMPLATE_OBSERVATION_CANONICAL -->"
_OBSERVATION_END = "<!-- END_TEMPLATE_OBSERVATION_CANONICAL -->"
_CONTROL_BEGIN = "<!-- BEGIN_TEMPLATE_CONTROL_CANONICAL -->"
_CONTROL_END = "<!-- END_TEMPLATE_CONTROL_CANONICAL -->"

_OBSERVATION_CANONICAL_SHA256 = (
    "350ec6d6b74ba5c0e4369cc4e1716db62edf4340748d2a5b742727c2410ca300"
)
_CONTROL_CANONICAL_SHA256 = (
    "07b1c8e9d9f84d5daceb61a0cc12d99390b04d6c4d08c86968c65419e4870bac"
)
_COMBINED_CANONICAL_SHA256 = (
    "46b51a0294d080628e0ea0708bd4d4a5c96ebcff185b169031c011fd80d97d0b"
)

_FIXED_CONTROL_FIELDS = (
    ("no_anchor_comparison_before_freeze", "true"),
    ("human_verification", "false"),
    ("review_input_crossfeed", "UNKNOWN"),
    ("reviewer_process_independence", "NOT_CONFIRMED"),
    ("control_review_status", "PENDING"),
    ("control_derived_fields_reviewer_editable", "false"),
)


class RequestPackagingFailureCode(str, Enum):
    WRONG_CANDIDATE = "WRONG_CANDIDATE"
    PAYLOAD_COUNT = "PAYLOAD_COUNT"
    PAYLOAD_ORDER = "PAYLOAD_ORDER"
    PAYLOAD_FILENAME = "PAYLOAD_FILENAME"
    PAYLOAD_SIZE = "PAYLOAD_SIZE"
    PAYLOAD_HASH = "PAYLOAD_HASH"
    PAYLOAD_ENCODING = "PAYLOAD_ENCODING"
    SOURCE_BUNDLE = "SOURCE_BUNDLE"
    TEMPLATE_SCHEMA = "TEMPLATE_SCHEMA"
    SYSTEM_CONTRACT = "SYSTEM_CONTRACT"
    PROVIDER_IDENTITY = "PROVIDER_IDENTITY"
    GENERATION_PARAMETERS = "GENERATION_PARAMETERS"
    NON_STATELESS_REQUEST = "NON_STATELESS_REQUEST"
    REQUEST_TOO_LARGE = "REQUEST_TOO_LARGE"


class RequestPackagingFailure(ValueError):
    def __init__(self, code: RequestPackagingFailureCode, field: str) -> None:
        self.code = code
        self.field = field
        super().__init__(f"{code.value}:{field}")


@dataclass(frozen=True, slots=True)
class BlindRequestPackageInput:
    candidate_id: str
    blind_reviewer_system_contract_bytes: bytes
    ordered_payloads: tuple[FrozenPayloadBytes, ...]
    source_evidence_bundle: SourceEvidenceBundle
    requested_provider_identity: RequestedProviderIdentity
    fixed_generation_parameters: FixedGenerationParameters
    maximum_envelope_bytes: int = MAXIMUM_REQUEST_ENVELOPE_BYTES


@dataclass(frozen=True, slots=True)
class DerivedOutputSchema:
    template_raw_sha256: str
    observation_fields: tuple[str, ...]
    fixed_control_fields: tuple[tuple[str, str], ...]
    observation_canonical_sha256: str
    control_canonical_sha256: str
    combined_canonical_sha256: str


@dataclass(frozen=True, slots=True)
class PackagedRequest:
    request_envelope: CanonicalReviewRequestEnvelope
    output_schema: DerivedOutputSchema
    source_bundle_canonical_sha256: str


def _failure(
    code: RequestPackagingFailureCode,
    field: str,
) -> RequestPackagingFailure:
    return RequestPackagingFailure(code, field)


def _extract_canonical_block(
    template_text: str,
    *,
    begin_marker: str,
    end_marker: str,
    field: str,
) -> tuple[str, ...]:
    if template_text.count(begin_marker) != 1 or template_text.count(end_marker) != 1:
        raise _failure(RequestPackagingFailureCode.TEMPLATE_SCHEMA, field)
    between = template_text.split(begin_marker, 1)[1].split(end_marker, 1)[0]
    lines = between.splitlines()
    try:
        start = lines.index("```text")
        end = lines.index("```", start + 1)
    except ValueError as exc:
        raise _failure(
            RequestPackagingFailureCode.TEMPLATE_SCHEMA,
            field,
        ) from exc
    if any(line.strip() for line in lines[:start]):
        raise _failure(RequestPackagingFailureCode.TEMPLATE_SCHEMA, field)
    if any(line.strip() for line in lines[end + 1 :]):
        raise _failure(RequestPackagingFailureCode.TEMPLATE_SCHEMA, field)
    body = tuple(lines[start + 1 : end])
    if not body:
        raise _failure(RequestPackagingFailureCode.TEMPLATE_SCHEMA, field)
    return body


def _parse_field_lines(
    lines: tuple[str, ...],
    *,
    blank_values_required: bool,
    field: str,
) -> tuple[tuple[str, str], ...]:
    result: list[tuple[str, str]] = []
    seen: set[str] = set()
    for line in lines:
        if line.count("=") != 1:
            raise _failure(RequestPackagingFailureCode.TEMPLATE_SCHEMA, field)
        key, value = line.split("=", 1)
        require_nfc(key, field=f"{field}.key")
        require_nfc(value, field=f"{field}.{key}")
        if not key or key in seen:
            raise _failure(RequestPackagingFailureCode.TEMPLATE_SCHEMA, field)
        if blank_values_required and value:
            raise _failure(RequestPackagingFailureCode.TEMPLATE_SCHEMA, field)
        seen.add(key)
        result.append((key, value))
    return tuple(result)


def _derive_output_schema(
    neutral_template: FrozenPayloadBytes,
) -> DerivedOutputSchema:
    template_text = strict_utf8_text(
        neutral_template.content,
        field="neutral_template",
    )
    observation_lines = _extract_canonical_block(
        template_text,
        begin_marker=_OBSERVATION_BEGIN,
        end_marker=_OBSERVATION_END,
        field="observation_block",
    )
    control_lines = _extract_canonical_block(
        template_text,
        begin_marker=_CONTROL_BEGIN,
        end_marker=_CONTROL_END,
        field="control_block",
    )
    observation_pairs = _parse_field_lines(
        observation_lines,
        blank_values_required=True,
        field="observation_block",
    )
    control_pairs = _parse_field_lines(
        control_lines,
        blank_values_required=False,
        field="control_block",
    )
    if control_pairs != _FIXED_CONTROL_FIELDS:
        raise _failure(
            RequestPackagingFailureCode.TEMPLATE_SCHEMA,
            "fixed_control_fields",
        )

    observation_bytes = (
        "\n".join(f"{key}={value}" for key, value in observation_pairs) + "\n"
    ).encode("utf-8")
    control_bytes = (
        "\n".join(f"{key}={value}" for key, value in control_pairs) + "\n"
    ).encode("utf-8")
    if sha256_bytes(observation_bytes) != _OBSERVATION_CANONICAL_SHA256:
        raise _failure(
            RequestPackagingFailureCode.TEMPLATE_SCHEMA,
            "observation_canonical_sha256",
        )
    if sha256_bytes(control_bytes) != _CONTROL_CANONICAL_SHA256:
        raise _failure(
            RequestPackagingFailureCode.TEMPLATE_SCHEMA,
            "control_canonical_sha256",
        )
    if sha256_bytes(observation_bytes + control_bytes) != _COMBINED_CANONICAL_SHA256:
        raise _failure(
            RequestPackagingFailureCode.TEMPLATE_SCHEMA,
            "combined_canonical_sha256",
        )
    return DerivedOutputSchema(
        template_raw_sha256=sha256_bytes(neutral_template.content),
        observation_fields=tuple(key for key, _ in observation_pairs),
        fixed_control_fields=control_pairs,
        observation_canonical_sha256=_OBSERVATION_CANONICAL_SHA256,
        control_canonical_sha256=_CONTROL_CANONICAL_SHA256,
        combined_canonical_sha256=_COMBINED_CANONICAL_SHA256,
    )


def _validate_generation_parameters(
    value: FixedGenerationParameters,
) -> None:
    if (
        type(value.temperature) is not str
        or type(value.top_p) is not str
        or type(value.seed) is not int
        or type(value.frequency_penalty) is not str
        or type(value.presence_penalty) is not str
        or value.stop is not None
        or type(value.stream) is not bool
        or type(value.response_count) is not int
        or type(value.retry_count) is not int
        or type(value.regeneration) is not bool
    ):
        raise _failure(
            RequestPackagingFailureCode.GENERATION_PARAMETERS,
            "fixed_generation_parameter_types",
        )
    expected = FixedGenerationParameters(
        temperature="0.0",
        top_p="1.0",
        seed=0,
        frequency_penalty="0.0",
        presence_penalty="0.0",
        stop=None,
        stream=False,
        response_count=1,
        retry_count=0,
        regeneration=False,
    )
    if value != expected:
        raise _failure(
            RequestPackagingFailureCode.GENERATION_PARAMETERS,
            "fixed_generation_parameters",
        )


def _validate_payloads(
    payloads: tuple[FrozenPayloadBytes, ...],
) -> tuple[list[dict[str, object]], FrozenPayloadBytes]:
    if len(payloads) != len(_PAYLOAD_ORDER):
        raise _failure(RequestPackagingFailureCode.PAYLOAD_COUNT, "payloads")
    packaged: list[dict[str, object]] = []
    neutral_template: FrozenPayloadBytes | None = None
    for index, (payload, expected) in enumerate(zip(payloads, _PAYLOAD_ORDER)):
        expected_role, expected_filename, expected_hash = expected
        if payload.role_id != expected_role:
            raise _failure(
                RequestPackagingFailureCode.PAYLOAD_ORDER,
                f"payloads[{index}].role_id",
            )
        if payload.filename != expected_filename:
            raise _failure(
                RequestPackagingFailureCode.PAYLOAD_FILENAME,
                f"payloads[{index}].filename",
            )
        if type(payload.content) is not bytes:
            raise _failure(
                RequestPackagingFailureCode.PAYLOAD_ENCODING,
                f"payloads[{index}].content",
            )
        if (
            type(payload.expected_size_bytes) is not int
            or payload.expected_size_bytes < 0
        ):
            raise _failure(
                RequestPackagingFailureCode.PAYLOAD_SIZE,
                f"payloads[{index}].expected_size_bytes",
            )
        if len(payload.content) != payload.expected_size_bytes:
            raise _failure(
                RequestPackagingFailureCode.PAYLOAD_SIZE,
                f"payloads[{index}].content",
            )
        require_lower_sha256(
            payload.expected_raw_sha256,
            field=f"payloads[{index}].expected_raw_sha256",
        )
        observed_hash = sha256_bytes(payload.content)
        if observed_hash != expected_hash or observed_hash != payload.expected_raw_sha256:
            raise _failure(
                RequestPackagingFailureCode.PAYLOAD_HASH,
                f"payloads[{index}].content",
            )
        text = strict_utf8_text(
            payload.content,
            field=f"payloads[{index}].content",
        )
        packaged.append(
            {
                "role_id": payload.role_id,
                "filename": payload.filename,
                "size_bytes": len(payload.content),
                "raw_sha256": observed_hash,
                "utf8_text": text,
            }
        )
        if payload.role_id == "neutral_template":
            neutral_template = payload
    if neutral_template is None:
        raise _failure(
            RequestPackagingFailureCode.TEMPLATE_SCHEMA,
            "neutral_template",
        )
    return packaged, neutral_template


def _source_bundle_object(
    source: SourceEvidenceBundle,
) -> dict[str, object]:
    if source.byte_count != len(source.raw_body_bytes):
        raise _failure(RequestPackagingFailureCode.SOURCE_BUNDLE, "byte_count")
    if sha256_bytes(source.raw_body_bytes) != source.raw_body_sha256:
        raise _failure(RequestPackagingFailureCode.SOURCE_BUNDLE, "raw_body_sha256")
    text_bytes = source.strict_utf8_text.encode("utf-8")
    if sha256_bytes(text_bytes) != source.text_sha256:
        raise _failure(RequestPackagingFailureCode.SOURCE_BUNDLE, "text_sha256")
    require_lower_sha256(
        source.controller_module_sha256,
        field="source.controller_module_sha256",
    )
    headers = pairs_to_closed_object(
        source.response_headers_allowlist,
        field="source.response_headers",
    )
    return {
        "schema_id": source.schema_id,
        "requested_url": source.requested_url,
        "request_sequence": list(source.request_sequence),
        "dns_observations": [
            {
                "query_name": item.query_name,
                "answer_set": list(item.answer_set),
                "selected_ip": item.selected_ip,
            }
            for item in source.dns_observations
        ],
        "tls_observations": [
            {
                "host": item.host,
                "selected_ip": item.selected_ip,
                "tls_version": item.tls_version,
                "sni": item.sni,
                "certificate_hostname_match": item.certificate_hostname_match,
            }
            for item in source.tls_observations
        ],
        "redirect_observations": [
            {
                "source_url": item.source_url,
                "status": item.status,
                "location_base64": base64.b64encode(item.location_bytes).decode("ascii"),
                "decision": item.decision.value,
            }
            for item in source.redirect_observations
        ],
        "final_url": source.final_url,
        "status": source.status,
        "content_type": source.content_type,
        "response_headers_allowlist": headers,
        "raw_body_base64": base64.b64encode(source.raw_body_bytes).decode("ascii"),
        "raw_body_sha256": source.raw_body_sha256,
        "byte_count": source.byte_count,
        "strict_utf8_text": source.strict_utf8_text,
        "text_sha256": source.text_sha256,
        "controller_module_sha256": source.controller_module_sha256,
    }


def package_blind_review_request(
    value: BlindRequestPackageInput,
) -> PackagedRequest:
    if value.candidate_id != CANDIDATE_ID:
        raise _failure(
            RequestPackagingFailureCode.WRONG_CANDIDATE,
            "candidate_id",
        )
    system_contract = strict_utf8_text(
        value.blind_reviewer_system_contract_bytes,
        field="blind_reviewer_system_contract",
    )
    if not system_contract.strip():
        raise _failure(
            RequestPackagingFailureCode.SYSTEM_CONTRACT,
            "blind_reviewer_system_contract",
        )
    payload_objects, neutral_template = _validate_payloads(value.ordered_payloads)
    output_schema = _derive_output_schema(neutral_template)
    _validate_generation_parameters(value.fixed_generation_parameters)
    provider_identity = value.requested_provider_identity
    require_nfc(
        provider_identity.provider_identity_id,
        field="provider_identity_id",
    )
    require_nfc(
        provider_identity.requested_model_identifier,
        field="requested_model_identifier",
    )
    if (
        not provider_identity.provider_identity_id
        or not provider_identity.requested_model_identifier
        or provider_identity.immutable_revision_required is not True
    ):
        raise _failure(
            RequestPackagingFailureCode.PROVIDER_IDENTITY,
            "requested_provider_identity",
        )

    payload_manifest_digest = canonical_json_digest(
        [
            {
                "role_id": item["role_id"],
                "filename": item["filename"],
                "size_bytes": item["size_bytes"],
                "raw_sha256": item["raw_sha256"],
            }
            for item in payload_objects
        ]
    )
    source_object = _source_bundle_object(value.source_evidence_bundle)
    source_digest = canonical_json_digest(source_object)
    output_schema_object = {
        "template_raw_sha256": output_schema.template_raw_sha256,
        "observation_fields": list(output_schema.observation_fields),
        "fixed_control_fields": dict(output_schema.fixed_control_fields),
        "observation_canonical_sha256": output_schema.observation_canonical_sha256,
        "control_canonical_sha256": output_schema.control_canonical_sha256,
        "combined_canonical_sha256": output_schema.combined_canonical_sha256,
    }
    output_schema_digest = canonical_json_digest(output_schema_object)
    generation_object = {
        "temperature": value.fixed_generation_parameters.temperature,
        "top_p": value.fixed_generation_parameters.top_p,
        "seed": value.fixed_generation_parameters.seed,
        "frequency_penalty": value.fixed_generation_parameters.frequency_penalty,
        "presence_penalty": value.fixed_generation_parameters.presence_penalty,
        "stop": value.fixed_generation_parameters.stop,
        "stream": value.fixed_generation_parameters.stream,
        "response_count": value.fixed_generation_parameters.response_count,
        "retry_count": value.fixed_generation_parameters.retry_count,
        "regeneration": value.fixed_generation_parameters.regeneration,
    }
    generation_digest = canonical_json_digest(generation_object)
    system_contract_sha256 = sha256_bytes(
        value.blind_reviewer_system_contract_bytes
    )

    envelope_object = {
        "schema_id": SCHEMA_VERSION,
        "candidate_id": value.candidate_id,
        "system_contract": system_contract,
        "payloads": payload_objects,
        "source_observation": source_object,
        "output_schema": output_schema_object,
        "provider_request": {
            "provider_identity_id": provider_identity.provider_identity_id,
            "requested_model_identifier": (
                provider_identity.requested_model_identifier
            ),
            "immutable_revision_required": True,
            "generation_parameters": generation_object,
            "history_messages": [],
            "tools": [],
            "retrieval": False,
            "browser": False,
            "filesystem": False,
            "stream": False,
            "response_count": 1,
            "retry_count": 0,
            "regeneration": False,
        },
        "request_input_manifest": {
            "payload_manifest_sha256": payload_manifest_digest.canonical_sha256,
            "source_bundle_canonical_sha256": source_digest.canonical_sha256,
            "output_schema_sha256": output_schema_digest.canonical_sha256,
            "system_contract_sha256": system_contract_sha256,
            "generation_parameters_sha256": (
                generation_digest.canonical_sha256
            ),
        },
    }
    envelope_digest = canonical_json_digest(envelope_object)
    maximum = value.maximum_envelope_bytes
    if type(maximum) is not int or maximum <= 0:
        raise _failure(
            RequestPackagingFailureCode.REQUEST_TOO_LARGE,
            "maximum_envelope_bytes",
        )
    if len(envelope_digest.canonical_bytes) > maximum:
        raise _failure(
            RequestPackagingFailureCode.REQUEST_TOO_LARGE,
            "canonical_request_envelope",
        )

    envelope = CanonicalReviewRequestEnvelope(
        schema_id=SCHEMA_VERSION,
        candidate_id=value.candidate_id,
        canonical_bytes=envelope_digest.canonical_bytes,
        canonical_sha256=envelope_digest.canonical_sha256,
        payload_manifest_sha256=payload_manifest_digest.canonical_sha256,
        source_bundle_canonical_sha256=source_digest.canonical_sha256,
        output_schema_sha256=output_schema_digest.canonical_sha256,
        system_contract_sha256=system_contract_sha256,
        generation_parameters_sha256=generation_digest.canonical_sha256,
        requested_model_identifier=(
            provider_identity.requested_model_identifier
        ),
    )
    return PackagedRequest(
        request_envelope=envelope,
        output_schema=output_schema,
        source_bundle_canonical_sha256=source_digest.canonical_sha256,
    )


PUBLIC_INPUT_TYPE = BlindRequestPackageInput
PUBLIC_OUTPUT_TYPE = PackagedRequest
TYPED_FAILURE_ENUM = RequestPackagingFailureCode
