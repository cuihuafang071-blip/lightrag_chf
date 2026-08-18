#!/usr/bin/env python3
"""Shared experimental protocol metadata for v3 validation-layer logging.

This module standardizes the comparable surface across the three existing
paths. It does not rewrite path-specific prompts or retrieval behavior; the
only intended experimental variable remains retrieval/evidence constraint.
"""

from __future__ import annotations

import json
import hashlib
import importlib.metadata
import sys
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any


VALIDATION_OUTPUT_DIR = Path("results_v3/validation_layer_outputs")
PROTOCOL_OUTPUT_DIR = VALIDATION_OUTPUT_DIR / "protocol_logs"
ALIAS_CITATION_CONSTRAINT_VERSION = "local_alias_canonical_v1"
CITATION_VALIDATION_ADAPTER_VERSION = "citation_validation_adapter_v1"
LEGACY_VALIDATION_ADAPTER_VERSION = "legacy_validation_surface_v1"
ALIAS_PROTOCOL_SURFACE_VERSION = "four_surface_alias_v1"
LEGACY_PROTOCOL_SURFACE_VERSION = "legacy_single_answer_surface_v1"
RC1_GENERATION_PROTOCOL_VERSION = "final_method_rc1_generation_protocol_v1"

OUTPUT_SCHEMA_V1 = {
    "sample_id": "string",
    "path_name": "no-retrieval | structured-path | evidence-constrained",
    "visible_fields": "object",
    "prompt": "string",
    "answer": "string",
    "validation_adapter_version": "string",
    "evaluation_answer_text_surface": "string",
    "evaluation_evidence_surface": "string",
    "taxonomy_text_surface": "string",
    "protocol_record_surface_version": "string",
    "citation_constraint_version": "string|null",
    "alias_map": "object|null",
    "raw_alias_answer": "string|null",
    "detected_aliases": "array|null",
    "valid_aliases": "array|null",
    "invalid_aliases": "array|null",
    "malformed_aliases": "array|null",
    "direct_global_ids_detected": "array|null",
    "canonical_citations": "array|null",
    "canonical_answer": "string|null",
    "rendered_answer": "string|null",
    "citation_constraint_status": "string|null",
    "citation_constraint_blocking": "boolean|null",
    "citation_constraint_failure_reasons": "array|null",
    "prompt_global_id_leakage_detected": "boolean|null",
    "prompt_global_id_leakage_terms": "array|null",
    "citation_retry_effective_enabled": "boolean|null",
    "citation_retry_disabled_reason": "string|null",
    "rc1_generation_audit": "object|null",
    "evaluation": "object|null",
    "semantic_boundary_failures": "array",
}

TOKEN_BUDGET_V1 = {
    "max_prompt_budget_label": "runner-native",
    "max_completion_budget_label": "runner-native",
    "normalization_rule": "No runner-specific token expansion is introduced by the validation layer.",
}

INSTRUCTION_STYLE_BASELINE_V1 = {
    "language": "Chinese",
    "stance": "research-grade, evidence-aware, safety-bounded",
    "hidden_gold_fields": "excluded from prompt",
    "core_prompt_content": "owned by each runner; path-specific prompt and citation contracts may be versioned and logged",
}


@dataclass(frozen=True)
class ProtocolConfig:
    path_name: str
    prompt_template_interface: str
    token_budget: dict[str, str]
    output_schema: dict[str, str]
    instruction_style: dict[str, str]
    invariant_principle: str
    variable_under_test: str


@dataclass(frozen=True)
class RC1GenerationProtocol:
    protocol_version: str
    model: str
    temperature: float
    top_p: float
    max_tokens: int
    stream: bool
    requested_seed: int
    frequency_penalty: float
    presence_penalty: float
    stop: None
    n: int
    timeout_seconds: float
    sdk_retry_count: int
    wrapper_network_retry_count: int
    application_regeneration_count: int
    citation_retry_count: int
    concurrency: int
    cache_read_enabled: bool
    cache_write_enabled: bool
    fresh_output_required: bool
    sample_rerun_forbidden: bool
    provider_determinism_not_guaranteed: bool
    python_executable: str
    python_version: str
    openai_sdk_version: str


@dataclass(frozen=True)
class RC1SampleGenerationAudit:
    protocol_version: str
    protocol_sha256: str
    wrapper_source_sha256: str
    rendered_prompt_sha256: str
    provider_attempt_count: int
    sdk_retry_count: int
    wrapper_network_retry_count: int
    application_regeneration_count: int
    citation_retry_count: int
    timeout_seconds: float
    cache_read_enabled: bool
    cache_write_enabled: bool
    sample_order: tuple[str, ...]
    provider_determinism_not_guaranteed: bool


def build_rc1_generation_protocol() -> RC1GenerationProtocol:
    return RC1GenerationProtocol(
        protocol_version=RC1_GENERATION_PROTOCOL_VERSION,
        model="Qwen/Qwen2.5-14B-Instruct",
        temperature=0.0,
        top_p=1.0,
        max_tokens=2048,
        stream=False,
        requested_seed=0,
        frequency_penalty=0.0,
        presence_penalty=0.0,
        stop=None,
        n=1,
        timeout_seconds=180.0,
        sdk_retry_count=0,
        wrapper_network_retry_count=0,
        application_regeneration_count=0,
        citation_retry_count=0,
        concurrency=1,
        cache_read_enabled=False,
        cache_write_enabled=False,
        fresh_output_required=True,
        sample_rerun_forbidden=True,
        provider_determinism_not_guaranteed=True,
        python_executable=sys.executable,
        python_version=sys.version.split()[0],
        openai_sdk_version=importlib.metadata.version("openai"),
    )


def stable_rc1_protocol_sha256(protocol: RC1GenerationProtocol) -> str:
    payload = json.dumps(
        asdict(protocol),
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def protocol_for_path(path_name: str) -> ProtocolConfig:
    return ProtocolConfig(
        path_name=path_name,
        prompt_template_interface="build_prompt(record, retrieved_context?) -> prompt",
        token_budget=dict(TOKEN_BUDGET_V1),
        output_schema=dict(OUTPUT_SCHEMA_V1),
        instruction_style=dict(INSTRUCTION_STYLE_BASELINE_V1),
        invariant_principle="Only retrieval/evidence constraint mechanism differs across paths.",
        variable_under_test="retrieval/evidence_constraint",
    )


def result_to_protocol_record(
    result: Any,
    *,
    path_name: str,
    evaluation: Any | None = None,
    semantic_boundary_failures: list[Any] | None = None,
) -> dict[str, Any]:
    record = getattr(result, "record", None)
    sample_id = (
        getattr(record, "record_id", None)
        or getattr(record, "question_id", None)
        or getattr(record, "case_id", None)
        or "unknown_sample"
    )
    visible_fields = getattr(record, "visible_fields", {})
    evaluation_payload = asdict(evaluation) if evaluation is not None else None
    failure_payload = [
        asdict(failure) if hasattr(failure, "__dataclass_fields__") else failure
        for failure in (semantic_boundary_failures or [])
    ]

    def optional_payload(name: str) -> Any:
        value = getattr(result, name, None)
        if hasattr(value, "__dataclass_fields__"):
            return asdict(value)
        if isinstance(value, list):
            return [
                asdict(item) if hasattr(item, "__dataclass_fields__") else item
                for item in value
            ]
        if isinstance(value, dict):
            return {
                key: asdict(item) if hasattr(item, "__dataclass_fields__") else item
                for key, item in value.items()
            }
        return value

    def evaluation_field(name: str, default: Any = None) -> Any:
        if evaluation is None:
            return default
        if isinstance(evaluation, dict):
            return evaluation.get(name, default)
        return getattr(evaluation, name, default)

    citation_version = optional_payload("citation_constraint_version")
    alias_v1 = citation_version == ALIAS_CITATION_CONSTRAINT_VERSION
    validation_adapter_version = evaluation_field(
        "validation_adapter_version",
        CITATION_VALIDATION_ADAPTER_VERSION if alias_v1 else LEGACY_VALIDATION_ADAPTER_VERSION,
    )
    evaluation_answer_text_surface = evaluation_field(
        "evaluation_answer_text_surface",
        "raw_alias_answer" if alias_v1 else "answer",
    )
    evaluation_evidence_surface = evaluation_field(
        "evaluation_evidence_surface",
        "canonical_citations" if alias_v1 else "answer/evidence_check",
    )
    taxonomy_text_surface = "raw_alias_answer" if alias_v1 else "answer"
    protocol_record_surface_version = (
        ALIAS_PROTOCOL_SURFACE_VERSION
        if validation_adapter_version == CITATION_VALIDATION_ADAPTER_VERSION or alias_v1
        else LEGACY_PROTOCOL_SURFACE_VERSION
    )

    return {
        "sample_id": sample_id,
        "path_name": path_name,
        "visible_fields": visible_fields,
        "prompt": getattr(result, "prompt", ""),
        "answer": getattr(result, "answer", ""),
        "validation_adapter_version": validation_adapter_version,
        "evaluation_answer_text_surface": evaluation_answer_text_surface,
        "evaluation_evidence_surface": evaluation_evidence_surface,
        "taxonomy_text_surface": taxonomy_text_surface,
        "protocol_record_surface_version": protocol_record_surface_version,
        "citation_constraint_version": optional_payload("citation_constraint_version"),
        "alias_map": optional_payload("alias_map"),
        "raw_alias_answer": optional_payload("raw_alias_answer"),
        "detected_aliases": optional_payload("detected_aliases"),
        "valid_aliases": optional_payload("valid_aliases"),
        "invalid_aliases": optional_payload("invalid_aliases"),
        "malformed_aliases": optional_payload("malformed_aliases"),
        "direct_global_ids_detected": optional_payload("direct_global_ids_detected"),
        "canonical_citations": optional_payload("canonical_citations"),
        "canonical_answer": optional_payload("canonical_answer"),
        "rendered_answer": optional_payload("rendered_answer"),
        "citation_constraint_status": optional_payload("citation_constraint_status"),
        "citation_constraint_blocking": optional_payload("citation_constraint_blocking"),
        "citation_constraint_failure_reasons": optional_payload("citation_constraint_failure_reasons"),
        "prompt_global_id_leakage_detected": optional_payload("prompt_global_id_leakage_detected"),
        "prompt_global_id_leakage_terms": optional_payload("prompt_global_id_leakage_terms"),
        "citation_retry_effective_enabled": optional_payload("citation_retry_effective_enabled"),
        "citation_retry_disabled_reason": optional_payload("citation_retry_disabled_reason"),
        "rc1_generation_audit": optional_payload("rc1_generation_audit"),
        "evaluation": evaluation_payload,
        "semantic_boundary_failures": failure_payload,
    }


def write_protocol_log(
    *,
    path_name: str,
    results: list[Any],
    evaluations: list[Any] | None = None,
    taxonomy_failures: list[Any] | None = None,
    output_dir: Path = PROTOCOL_OUTPUT_DIR,
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{path_name.replace('-', '_')}_protocol_log.json"
    evaluation_by_id = {
        getattr(evaluation, "sample_id", ""): evaluation for evaluation in (evaluations or [])
    }
    failures_by_id: dict[str, list[Any]] = {}
    for failure in taxonomy_failures or []:
        failures_by_id.setdefault(getattr(failure, "sample_id", ""), []).append(failure)

    records = []
    for result in results:
        record = getattr(result, "record", None)
        sample_id = (
            getattr(record, "record_id", None)
            or getattr(record, "question_id", None)
            or getattr(record, "case_id", None)
            or "unknown_sample"
        )
        records.append(
            result_to_protocol_record(
                result,
                path_name=path_name,
                evaluation=evaluation_by_id.get(sample_id),
                semantic_boundary_failures=failures_by_id.get(sample_id, []),
            )
        )

    payload = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "protocol": asdict(protocol_for_path(path_name)),
        "records": records,
    }
    output_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return output_file
