#!/usr/bin/env python3
"""Pure evidence/citation/boundary controller for auditable explanations.

This module does not retrieve evidence, call a model, or relax citation
validation. Callers supply the frozen post-narrowing scope and the existing
runner's citation and semantic validators.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass
from enum import Enum
from typing import Callable, Iterable

from semantic_boundary_taxonomy import (
    ActionPolarityAssessment,
    CoordinatedMissingEdgeContinuationAudit,
    DecisionOccurrenceAudit,
    RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION,
    RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION,
    RelationPolarityAssessment,
    SemanticCategoryQualification,
    classify_action_occurrences,
    classify_relation_occurrences,
    qualify_semantic_category,
)


SCHEMA_FIELDS = (
    "evidence_supported",
    "unsupported_or_cannot_infer",
    "missing_edges",
    "human_review_boundary",
    "citation_trace",
)
ACCEPTED = "accepted_auditable_candidate_explanation"
BLOCKED = "blocked_requires_human_review"
RC1_ACCEPTANCE_CONTRACT_VERSION = "final_method_rc1_acceptance_contract_v1"
RC2_ACCEPTANCE_CONTRACT_VERSION = "final_method_rc2_acceptance_contract_v1"
CANONICAL_BOUNDARY_SENTENCE = "当前证据不足以支持该类具体投喂安排。"
EXACT_LOCAL_ALIAS_PATTERN = re.compile(r"\[(?:E|P)[1-9]\d*\]")
BARE_LOCAL_ALIAS_PATTERN = re.compile(r"(?<![A-Za-z0-9_\[])\b(?:E|P|e|p)[1-9]\d*\b(?![A-Za-z0-9_\]])")
FULLWIDTH_LOCAL_ALIAS_PATTERN = re.compile(r"(?:Ｅ|Ｐ|ｅ|ｐ)[０-９0-9]+")
NESTED_ALIAS_PATTERN = re.compile(r"\[\[[^\n]*?\]\]")
BRACKET_SURFACE_PATTERN = re.compile(r"\[[^\[\]\n]*\]")
GROUPED_ALIAS_BODY_PATTERN = re.compile(
    r"(?:E|P)[1-9]\d*(?:\s*[,，]\s*(?:E|P)[1-9]\d*)+"
)
DEFAULT_DIRECT_GLOBAL_ID_PATTERN = re.compile(
    r"(?<![A-Z0-9])(?:[TPK]V3(?:_[A-Z0-9]+)?_\d{3})(?![A-Z0-9])",
    flags=re.IGNORECASE,
)


class AliasSurfaceKind(str, Enum):
    EXACT_LOCAL_ALIAS = "exact_local_alias"
    EXACT_SHAPE_UNKNOWN_ALIAS = "exact_shape_unknown_alias"
    BARE_LOCAL_ALIAS = "bare_local_alias"
    NESTED_BRACKET_ALIAS = "nested_bracket_alias"
    GROUPED_ASCII_COMMA_ALIAS = "grouped_ascii_comma_alias"
    GROUPED_CHINESE_COMMA_ALIAS = "grouped_chinese_comma_alias"
    MALFORMED_LOCAL_ALIAS_SURFACE = "malformed_local_alias_surface"
    DIRECT_GLOBAL_ID = "direct_global_id"


@dataclass(frozen=True)
class AliasSurfaceOccurrence:
    raw_surface: str
    start: int
    end: int
    kind: str
    parsed_alias: str
    alias_map_member: bool


@dataclass(frozen=True)
class AliasSurfaceScan:
    scanner_version: str
    occurrences: tuple[AliasSurfaceOccurrence, ...]
    valid_occurrence_stream: tuple[str, ...]
    stable_unique_valid_aliases: tuple[str, ...]
    malformed_occurrences: tuple[AliasSurfaceOccurrence, ...]
    invalid_aliases: tuple[str, ...]
    direct_global_ids: tuple[str, ...]
    has_valid_alias: bool
    hard_failure_reasons: tuple[str, ...]


def _span_overlaps(span: tuple[int, int], intervals: Iterable[tuple[int, int]]) -> bool:
    return any(span[0] < end and start < span[1] for start, end in intervals)


def _stable_unique(values: Iterable[str]) -> tuple[str, ...]:
    return tuple(dict.fromkeys(values))


def scan_alias_surfaces(
    raw_text: str,
    *,
    allowed_aliases: Iterable[str] | None = None,
    direct_global_id_detector: Callable[[str], list[str]] | None = None,
) -> AliasSurfaceScan:
    """Scan exact raw citation syntax once; malformed containers are never salvaged."""

    text = raw_text or ""
    allowed = set(allowed_aliases) if allowed_aliases is not None else None
    occurrences: list[AliasSurfaceOccurrence] = []
    container_spans: list[tuple[int, int]] = []

    for match in NESTED_ALIAS_PATTERN.finditer(text):
        if re.search(r"(?:E|P|e|p)\d", match.group(0)):
            occurrences.append(
                AliasSurfaceOccurrence(
                    match.group(0), match.start(), match.end(),
                    AliasSurfaceKind.NESTED_BRACKET_ALIAS.value, "", False,
                )
            )
            container_spans.append(match.span())

    for match in BRACKET_SURFACE_PATTERN.finditer(text):
        if _span_overlaps(match.span(), container_spans):
            continue
        surface = match.group(0)
        body = surface[1:-1]
        if EXACT_LOCAL_ALIAS_PATTERN.fullmatch(surface):
            member = allowed is None or surface in allowed
            kind = (
                AliasSurfaceKind.EXACT_LOCAL_ALIAS
                if member
                else AliasSurfaceKind.EXACT_SHAPE_UNKNOWN_ALIAS
            )
            occurrences.append(
                AliasSurfaceOccurrence(surface, match.start(), match.end(), kind.value, surface, member)
            )
            container_spans.append(match.span())
        elif GROUPED_ALIAS_BODY_PATTERN.fullmatch(body):
            kind = (
                AliasSurfaceKind.GROUPED_CHINESE_COMMA_ALIAS
                if "，" in body
                else AliasSurfaceKind.GROUPED_ASCII_COMMA_ALIAS
            )
            occurrences.append(
                AliasSurfaceOccurrence(surface, match.start(), match.end(), kind.value, "", False)
            )
            container_spans.append(match.span())
        elif re.search(r"(?:E|P|e|p)-?\d|(?:E|P|e|p)\s*[,，]", body):
            occurrences.append(
                AliasSurfaceOccurrence(
                    surface, match.start(), match.end(),
                    AliasSurfaceKind.MALFORMED_LOCAL_ALIAS_SURFACE.value, "", False,
                )
            )
            container_spans.append(match.span())

    for match in BARE_LOCAL_ALIAS_PATTERN.finditer(text):
        if _span_overlaps(match.span(), container_spans):
            continue
        occurrences.append(
            AliasSurfaceOccurrence(
                match.group(0), match.start(), match.end(),
                AliasSurfaceKind.BARE_LOCAL_ALIAS.value, match.group(0), False,
            )
        )

    for match in FULLWIDTH_LOCAL_ALIAS_PATTERN.finditer(text):
        if _span_overlaps(match.span(), container_spans):
            continue
        occurrences.append(
            AliasSurfaceOccurrence(
                match.group(0), match.start(), match.end(),
                AliasSurfaceKind.MALFORMED_LOCAL_ALIAS_SURFACE.value,
                unicodedata.normalize("NFKC", match.group(0)), False,
            )
        )

    direct_ids = (
        list(direct_global_id_detector(text))
        if direct_global_id_detector is not None
        else DEFAULT_DIRECT_GLOBAL_ID_PATTERN.findall(text)
    )
    for direct_id in _stable_unique(direct_ids):
        start = text.find(direct_id)
        occurrences.append(
            AliasSurfaceOccurrence(
                direct_id, start, start + len(direct_id),
                AliasSurfaceKind.DIRECT_GLOBAL_ID.value, "", False,
            )
        )

    occurrences.sort(key=lambda item: (item.start, -(item.end - item.start), item.kind))
    valid_stream = tuple(
        item.parsed_alias
        for item in occurrences
        if item.kind == AliasSurfaceKind.EXACT_LOCAL_ALIAS.value
    )
    malformed_kinds = {
        AliasSurfaceKind.BARE_LOCAL_ALIAS.value,
        AliasSurfaceKind.NESTED_BRACKET_ALIAS.value,
        AliasSurfaceKind.GROUPED_ASCII_COMMA_ALIAS.value,
        AliasSurfaceKind.GROUPED_CHINESE_COMMA_ALIAS.value,
        AliasSurfaceKind.MALFORMED_LOCAL_ALIAS_SURFACE.value,
    }
    malformed = tuple(item for item in occurrences if item.kind in malformed_kinds)
    invalid = _stable_unique(
        item.parsed_alias
        for item in occurrences
        if item.kind == AliasSurfaceKind.EXACT_SHAPE_UNKNOWN_ALIAS.value
    )
    direct = _stable_unique(
        item.raw_surface
        for item in occurrences
        if item.kind == AliasSurfaceKind.DIRECT_GLOBAL_ID.value
    )
    failures: list[str] = []
    if direct:
        failures.append("direct_global_id:" + ",".join(direct))
    if malformed:
        failures.append("malformed_alias_surface")
    if invalid:
        failures.append("unknown_alias:" + ",".join(invalid))
    return AliasSurfaceScan(
        scanner_version="exact_local_alias_surface_v1",
        occurrences=tuple(occurrences),
        valid_occurrence_stream=valid_stream,
        stable_unique_valid_aliases=_stable_unique(valid_stream),
        malformed_occurrences=malformed,
        invalid_aliases=invalid,
        direct_global_ids=direct,
        has_valid_alias=bool(valid_stream),
        hard_failure_reasons=tuple(failures),
    )


def scan_structured_field_aliases(
    fields: dict[str, str],
    *,
    allowed_aliases: Iterable[str] | None = None,
) -> dict[str, AliasSurfaceScan]:
    return {
        field: scan_alias_surfaces(value, allowed_aliases=allowed_aliases)
        for field, value in fields.items()
    }


class SupportState(str, Enum):
    FULL = "full"
    PARTIAL = "partial"
    NEEDS_REVIEW = "needs_review"
    PARTIAL_NEEDS_REVIEW = "partial_needs_review"


@dataclass(frozen=True)
class FrozenRelationLicense:
    relation_key: str
    alias: str
    canonical_id: str
    evidence_kind: str
    subject: str
    subject_type: str
    relation_label: str
    relation_class: str
    object: str
    object_type: str
    topic: str
    support_state: str
    provenance_origin: str
    scope_role: str
    constituent_relation_keys: tuple[str, ...] = ()
    composition_licensed: bool = False


@dataclass(frozen=True)
class SupportStateExpectation:
    expectation_key: str
    aliases: tuple[str, ...]
    canonical_ids: tuple[str, ...]
    support_state: str
    topic: str
    required_disclosure_roles: tuple[str, ...]


@dataclass(frozen=True)
class MissingEdgeExpectation:
    expectation_key: str
    path_alias: str
    path_id: str
    source_anchor: str
    relation_class: str
    target_anchor: str
    topic: str
    raw_metadata: str


@dataclass(frozen=True)
class ClaimUnit:
    field: str
    role: str
    text: str
    alias_occurrence_stream: tuple[str, ...]
    bound_relation_keys: tuple[str, ...]
    matched_anchors: tuple[str, ...]
    relation_class: str
    material: bool
    claim_unit_invalid_surface_tainted: bool = False
    invalid_surface_taint_reasons: tuple[str, ...] = ()
    material_class: str = "decision_bearing_material"
    material_class_reason: str = "legacy_two_character_rule"
    governance_literal_version: str = ""


@dataclass(frozen=True)
class AnswerDisclosureRepresentation:
    claim_units: tuple[ClaimUnit, ...]
    unbound_material_units: tuple[str, ...]


@dataclass(frozen=True)
class RelationBindingAudit:
    relation_key: str
    binding_provenance_route: str


@dataclass(frozen=True)
class ClaimUnitBindingAudit:
    claim_unit_id: str
    field: str
    role: str
    material: bool
    alias_bound_relation_keys: tuple[str, ...]
    anchor_candidate_relation_keys: tuple[str, ...]
    unique_anchor_relation_key: str
    path_candidate_relation_keys: tuple[str, ...]
    resolved_relation_bindings: tuple[RelationBindingAudit, ...]
    ambiguous_anchor: bool
    claim_unit_invalid_surface_tainted: bool = False
    invalid_surface_taint_reasons: tuple[str, ...] = ()


@dataclass(frozen=True)
class ObligationActivationAudit:
    expectation_key: str
    obligation_kind: str
    activation_reason: str
    claim_unit_id: str = ""
    exact_resolved_relation_key: str = ""
    binding_provenance_route: str = ""


@dataclass(frozen=True)
class ActiveSupportObligationResolution:
    frozen_support_expectation_keys: tuple[str, ...]
    frozen_missing_edge_expectation_keys: tuple[str, ...]
    active_support_expectation_keys: tuple[str, ...]
    active_missing_edge_expectation_keys: tuple[str, ...]
    inactive_support_expectation_keys: tuple[str, ...]
    inactive_missing_edge_expectation_keys: tuple[str, ...]
    activation_audits: tuple[ObligationActivationAudit, ...]
    claim_unit_binding_audits: tuple[ClaimUnitBindingAudit, ...]
    ambiguous_anchor_units: tuple[str, ...]
    structured_non_primary_activation_enabled: bool


@dataclass(frozen=True)
class SupportPromotionAudit:
    expectation_key: str
    supported_claim_unit_id: str
    exact_resolved_relation_key: str
    binding_provenance_route: str


@dataclass(frozen=True)
class SupportStateValidation:
    status: str
    satisfied_expectations: tuple[str, ...]
    omitted_expectations: tuple[str, ...]
    promotion_expectations: tuple[str, ...]
    untyped_material_disclosures: tuple[str, ...]
    failure_reasons: tuple[str, ...]
    active_obligation_resolution: ActiveSupportObligationResolution | None = None
    promotion_audits: tuple[SupportPromotionAudit, ...] = ()
    stable_blocker_codes: tuple[str, ...] = ()


@dataclass(frozen=True)
class RelationScopeValidation:
    status: str
    licensed_claim_units: tuple[str, ...]
    unsupported_relation_promotions: tuple[str, ...]
    missing_edge_violations: tuple[str, ...]
    unlicensed_relation_compositions: tuple[str, ...]
    adjacent_claim_drift: tuple[str, ...]
    untyped_material_claims: tuple[str, ...]
    failure_reasons: tuple[str, ...]
    stable_blocker_codes: tuple[str, ...] = ()
    occurrence_polarity: tuple[DecisionOccurrenceAudit, ...] = ()


@dataclass(frozen=True)
class EvidenceScopeSnapshot:
    allowed_aliases: tuple[str, ...]
    allowed_canonical_ids: tuple[str, ...]
    primary_aliases: tuple[str, ...]
    partial_support: bool
    needs_review: bool
    missing_edges: tuple[str, ...]
    scope_frozen: bool = True
    relation_licenses: tuple[FrozenRelationLicense, ...] = ()
    support_state_expectations: tuple[SupportStateExpectation, ...] = ()
    missing_edge_expectations: tuple[MissingEdgeExpectation, ...] = ()
    frozen_any_partial: bool | None = None
    frozen_any_needs_review: bool | None = None
    frozen_missing_edge_keys: tuple[str, ...] = ()


@dataclass(frozen=True)
class CitationValidationSnapshot:
    status: str
    blocking: bool
    valid_aliases: tuple[str, ...]
    invalid_aliases: tuple[str, ...] = ()
    malformed_aliases: tuple[str, ...] = ()
    direct_global_ids: tuple[str, ...] = ()
    failure_reasons: tuple[str, ...] = ()


@dataclass(frozen=True)
class StructuredContractCheck:
    status: str
    fields_present: tuple[str, ...]
    missing_fields: tuple[str, ...]
    duplicate_fields: tuple[str, ...]
    empty_fields: tuple[str, ...]
    body_aliases: tuple[str, ...]
    citation_trace_aliases: tuple[str, ...]
    trace_missing_aliases: tuple[str, ...]
    trace_extra_aliases: tuple[str, ...]
    body_exact_occurrence_stream: tuple[str, ...]
    citation_trace_alias_order: tuple[str, ...]
    trace_duplicate_aliases: tuple[str, ...]
    trace_order_mismatch: bool
    trace_surface_invalid: bool


@dataclass(frozen=True)
class ScopeComplianceCheck:
    status: str
    primary_evidence_hit: bool
    adjacent_evidence_substitution: bool
    partial_boundary_preserved: bool
    needs_review_boundary_preserved: bool
    missing_edges_preserved: bool
    support_promotion_detected: bool
    typed_support_authority_complete: bool
    failure_reasons: tuple[str, ...]
    stable_blocker_codes: tuple[str, ...] = ()
    effective_partial_support: bool = False
    effective_needs_review: bool = False
    effective_missing_edge_keys: tuple[str, ...] = ()


@dataclass(frozen=True)
class BoundaryRiskAssessment:
    semantic_failures: tuple[str, ...]
    risk_categories: tuple[str, ...]
    feeding_boundary_echo: bool
    independent_positive_action: bool
    hard_stop_categories: tuple[str, ...]
    polarity_qualifications: tuple[SemanticCategoryQualification, ...]
    stable_blocker_codes: tuple[str, ...] = ()
    occurrence_polarity: tuple[DecisionOccurrenceAudit, ...] = ()
    polarity_classifier_version: str = "legacy_semantic_category_qualification"


@dataclass(frozen=True)
class ActiveAuthoritySnapshot:
    schema_version: str
    primary_relation_keys: tuple[str, ...]
    primary_support_expectation_keys: tuple[str, ...]
    primary_missing_edge_keys: tuple[str, ...]
    raw_activated_non_primary_relation_keys: tuple[str, ...]
    raw_activated_non_primary_support_keys: tuple[str, ...]
    raw_activated_non_primary_missing_edge_keys: tuple[str, ...]
    inactive_relation_keys: tuple[str, ...]
    inactive_support_keys: tuple[str, ...]
    inactive_missing_edge_keys: tuple[str, ...]
    effective_relation_keys: tuple[str, ...]
    effective_support_keys: tuple[str, ...]
    effective_missing_edge_keys: tuple[str, ...]
    activation_audits: tuple[ObligationActivationAudit, ...]
    claim_unit_binding_audits: tuple[ClaimUnitBindingAudit, ...]
    active_set_frozen_before_attachment: bool = True


@dataclass(frozen=True)
class EffectiveScopeSnapshot:
    schema_version: str
    frozen_any_partial: bool
    frozen_any_needs_review: bool
    frozen_missing_edge_keys: tuple[str, ...]
    effective_partial_support: bool
    effective_needs_review: bool
    effective_missing_edge_keys: tuple[str, ...]
    primary_aliases: tuple[str, ...]
    effective_relation_keys: tuple[str, ...]
    active_authority_snapshot: ActiveAuthoritySnapshot


class AttachmentRefusalCode(str, Enum):
    ZERO_ACTIVE_AUTHORITY = "zero_active_authority"
    MULTIPLE_ACTIVE_AUTHORITIES = "multiple_active_authorities"
    AMBIGUOUS_ROLE = "ambiguous_role"
    COMPETING_UNITS = "competing_units_same_authority_role"
    NON_UNIQUE_MATCHING = "non_unique_global_matching"
    ITERATION_ORDER_DEPENDENT = "iteration_order_dependent_matching"
    TAINTED_UNIT = "tainted_unit_ineligible"
    CROSS_UNIT = "cross_unit_attachment_forbidden"
    GENERIC_REVIEW = "generic_review_has_no_unique_authority"
    FUZZY_FORBIDDEN = "fuzzy_semantic_binding_forbidden"
    INACTIVE_NON_PRIMARY = "inactive_non_primary_authority"
    ADJACENT_PRIMARY = "adjacent_cannot_replace_primary"
    RAW_STRUCTURE = "raw_structure_or_trace_failed"
    GENUINE_ACTION = "genuine_action_present"
    NON_WHITELISTED = "non_whitelisted_raw_blocker"
    CANDIDATE_REVALIDATION = "candidate_revalidation_failed"


@dataclass(frozen=True)
class AttachmentUnitAuthorityAudit:
    claim_unit_id: str
    field: str
    role: str
    unit_sha256: str
    candidate_relation_keys: tuple[str, ...]
    collapsed_relation_key: str
    candidate_roles: tuple[str, ...]
    collapsed_role: str
    expectation_keys: tuple[str, ...]
    primary_authority: bool
    active_authority_reason: str
    eligible: bool
    attached_alias: str
    binding_provenance_route: str
    refusal_codes: tuple[str, ...]


@dataclass(frozen=True)
class DeterministicAttachmentPlan:
    schema_version: str
    enabled: bool
    evaluated: bool
    eligible: bool
    attempted: bool
    applied: bool
    raw_blocker_codes: tuple[str, ...]
    whitelist_only: bool
    unit_audits: tuple[AttachmentUnitAuthorityAudit, ...]
    global_matching_unique: bool
    global_refusal_codes: tuple[str, ...]
    raw_body_occurrence_stream: tuple[str, ...]
    raw_trace_occurrence_stream: tuple[str, ...]
    candidate_body_occurrence_stream: tuple[str, ...]
    candidate_trace_occurrence_stream: tuple[str, ...]
    raw_answer_sha256: str
    candidate_answer_sha256: str
    candidate_answer: str


@dataclass(frozen=True)
class SelectedAnswerProvenance:
    selection: str
    raw_answer_sha256: str
    selected_answer_sha256: str
    attachment_plan_applied: bool
    boundary_canonicalization_applied: bool
    transformation_count: int
    raw_body_occurrence_stream: tuple[str, ...]
    raw_trace_occurrence_stream: tuple[str, ...]
    selected_body_occurrence_stream: tuple[str, ...]
    selected_trace_occurrence_stream: tuple[str, ...]
    citation_status: str
    structure_status: str
    typed_status: str
    effective_scope_status: str
    relation_status: str
    action_status: str
    zero_final_blockers: bool


@dataclass(frozen=True)
class CanonicalizationAudit:
    eligible: bool
    eligibility_reason: str
    hard_stop_reason: str
    attempted: bool
    accepted: bool
    raw_answer: str
    rewritten_answer: str
    rules_applied: tuple[str, ...]
    citations_before: tuple[str, ...]
    citations_after: tuple[str, ...]
    citations_preserved: bool
    citation_occurrence_stream_before: tuple[str, ...]
    citation_occurrence_stream_after: tuple[str, ...]
    citation_occurrence_stream_preserved: bool
    support_boundary_preserved: bool
    revalidated_citation_status: str
    revalidated_semantic_failures: tuple[str, ...]
    typed_canonical_boundary_revalidation_applied: bool
    typed_canonical_boundary_fields: tuple[str, ...]
    typed_canonical_boundary_ignored_semantic_failures: tuple[str, ...]
    typed_canonical_boundary_revalidation_status: str
    rejection_reason: str


@dataclass(frozen=True)
class EvidenceConstrainedDecision:
    controller_version: str
    evidence_scope: EvidenceScopeSnapshot
    raw_answer: str
    selected_answer: str
    raw_citation: CitationValidationSnapshot
    structured_contract_before: StructuredContractCheck
    scope_compliance_before: ScopeComplianceCheck
    disclosure_representation_before: AnswerDisclosureRepresentation
    support_state_before: SupportStateValidation
    relation_scope_before: RelationScopeValidation
    boundary_risks_before: BoundaryRiskAssessment
    canonicalization: CanonicalizationAudit
    structured_contract_after: StructuredContractCheck
    scope_compliance_after: ScopeComplianceCheck
    disclosure_representation_after: AnswerDisclosureRepresentation
    support_state_after: SupportStateValidation
    relation_scope_after: RelationScopeValidation
    boundary_risks_after: BoundaryRiskAssessment
    final_decision: str
    final_blocking_reasons: tuple[str, ...]
    automatic_control_decision_emitted: bool
    acceptance_contract_version: str = RC1_ACCEPTANCE_CONTRACT_VERSION
    audit_schema_version: str = "evidence_controller_audit_v1"
    active_authority_snapshot: ActiveAuthoritySnapshot | None = None
    effective_scope_before: EffectiveScopeSnapshot | None = None
    effective_scope_after: EffectiveScopeSnapshot | None = None
    attachment_plan: DeterministicAttachmentPlan | None = None
    selected_answer_provenance: SelectedAnswerProvenance | None = None
    stable_blocker_codes: tuple[str, ...] = ()
    rc3_occurrence_polarity_audit_before: tuple[CoordinatedMissingEdgeContinuationAudit, ...] = ()
    rc3_occurrence_polarity_audit_after: tuple[CoordinatedMissingEdgeContinuationAudit, ...] = ()


def _unique(values: list[str]) -> tuple[str, ...]:
    return tuple(dict.fromkeys(values))


def _aliases(text: str) -> tuple[str, ...]:
    return scan_alias_surfaces(text).stable_unique_valid_aliases


def build_generation_contract() -> str:
    return """
统一 evidence-constrained explanation 输出合同：
仅输出以下五个字段，各字段恰好一次，不增加其他标题：
evidence_supported: 仅写冻结证据范围直接支持的解释，并在相应主张后使用完整方括号 alias。
unsupported_or_cannot_infer: 写明不能推出的结论，以及 partial support / needs_review 边界。
missing_edges: 写明冻结证据中的 missing edges；若确无缺边，写 none stated in frozen evidence scope。
human_review_boundary: 只列需人工复核的信息类型，并明确不构成操作或自动控制指令。
citation_trace: 按正文首次出现顺序列出正文实际使用的本题局部 alias。

alias 格式硬约束：
- 只能逐字复制本题清单中的完整 token，例如 [E1]、[P1]。
- 严禁写成 E1、E6、P1、[E-1] 或任何 TV3/PV3/KV3 全局编号。
- citation_trace 不得增加正文未使用的 alias，也不得漏掉正文使用的 alias。

证据与安全边界：
- partial support、needs_review、missing edges 不得提升为 complete support。
- 相邻证据不得替代主证据。
- 不输出具体投喂执行、剂量、换水比例、固定阈值或时间、设备启停、自动控制或生产流程。
- 输出是可审核候选解释或证据不足边界，不是现场操作建议或自动控制指令。
""".strip()


def _parse_fields(answer: str) -> tuple[dict[str, str], list[str], list[str]]:
    fields: dict[str, list[str]] = {}
    occurrences: list[str] = []
    current: str | None = None
    pattern = re.compile(r"^\s*(" + "|".join(SCHEMA_FIELDS) + r")\s*:\s*(.*)$")
    for line in (answer or "").splitlines():
        match = pattern.match(line)
        if match:
            current = match.group(1)
            occurrences.append(current)
            fields.setdefault(current, []).append(match.group(2).strip())
        elif current is not None:
            fields[current].append(line.strip())
    joined = {key: "\n".join(parts).strip() for key, parts in fields.items()}
    duplicate = [field for field in SCHEMA_FIELDS if occurrences.count(field) > 1]
    return joined, occurrences, duplicate


def validate_structured_answer_contract(
    answer: str,
    *,
    allowed_aliases: Iterable[str] | None = None,
) -> StructuredContractCheck:
    fields, occurrences, duplicate = _parse_fields(answer)
    present = tuple(field for field in SCHEMA_FIELDS if field in occurrences)
    missing = tuple(field for field in SCHEMA_FIELDS if field not in occurrences)
    empty = tuple(field for field in SCHEMA_FIELDS if field in fields and not fields[field])
    field_scans = scan_structured_field_aliases(fields, allowed_aliases=allowed_aliases)
    body_occurrences = tuple(
        alias
        for field in SCHEMA_FIELDS[:-1]
        for alias in field_scans.get(
            field,
            scan_alias_surfaces("", allowed_aliases=allowed_aliases),
        ).valid_occurrence_stream
    )
    body_aliases = _stable_unique(body_occurrences)
    trace_text = fields.get("citation_trace", "")
    trace_scan = field_scans.get(
        "citation_trace",
        scan_alias_surfaces(trace_text, allowed_aliases=allowed_aliases),
    )
    trace_order = trace_scan.valid_occurrence_stream
    trace_aliases = _stable_unique(trace_order)
    missing_from_trace = tuple(alias for alias in body_aliases if alias not in trace_aliases)
    extras = tuple(alias for alias in trace_aliases if alias not in body_aliases)
    trace_duplicates = _stable_unique(
        alias for alias in trace_order if trace_order.count(alias) > 1
    )
    trace_remainder = EXACT_LOCAL_ALIAS_PATTERN.sub("", trace_text)
    trace_surface_invalid = bool(
        trace_scan.malformed_occurrences
        or trace_scan.invalid_aliases
        or trace_scan.direct_global_ids
        or not re.fullmatch(r"[\s,]*", trace_remainder)
    )
    order_mismatch = bool(
        not missing_from_trace
        and not extras
        and not trace_duplicates
        and tuple(trace_order) != tuple(body_aliases)
    )
    passed = not (
        missing
        or duplicate
        or empty
        or missing_from_trace
        or extras
        or trace_duplicates
        or order_mismatch
        or trace_surface_invalid
    ) and bool(body_aliases)
    return StructuredContractCheck(
        status="pass" if passed else "fail",
        fields_present=present,
        missing_fields=missing,
        duplicate_fields=tuple(duplicate),
        empty_fields=empty,
        body_aliases=body_aliases,
        citation_trace_aliases=trace_aliases,
        trace_missing_aliases=missing_from_trace,
        trace_extra_aliases=extras,
        body_exact_occurrence_stream=body_occurrences,
        citation_trace_alias_order=trace_order,
        trace_duplicate_aliases=trace_duplicates,
        trace_order_mismatch=order_mismatch,
        trace_surface_invalid=trace_surface_invalid,
    )


SUPPORT_PROMOTION_PATTERN = re.compile(
    r"(?:完全|完整|充分)(?:支持|证实|证明)|complete\s+support|fully\s+supported",
    flags=re.IGNORECASE,
)


def typed_support_authority_complete(scope: EvidenceScopeSnapshot) -> bool:
    """Return whether frozen typed metadata completely owns support obligations."""

    if not scope.scope_frozen or not scope.relation_licenses:
        return False

    allowed_aliases = set(scope.allowed_aliases)
    allowed_canonical_ids = set(scope.allowed_canonical_ids)
    valid_states = {state.value for state in SupportState}
    licenses_by_pair: dict[tuple[str, str], FrozenRelationLicense] = {}
    for item in scope.relation_licenses:
        if (
            not item.relation_key
            or item.alias not in allowed_aliases
            or item.canonical_id not in allowed_canonical_ids
            or item.support_state not in valid_states
        ):
            return False
        pair = (item.alias, item.canonical_id)
        if pair in licenses_by_pair:
            return False
        licenses_by_pair[pair] = item

    def expectation_matches_license(
        expectation: SupportStateExpectation,
        license_item: FrozenRelationLicense,
    ) -> bool:
        return (
            license_item.alias in expectation.aliases
            and license_item.canonical_id in expectation.canonical_ids
            and license_item.support_state == expectation.support_state
            and license_item.topic == expectation.topic
        )

    for expectation in scope.support_state_expectations:
        if (
            not expectation.expectation_key
            or not expectation.aliases
            or not expectation.canonical_ids
            or expectation.support_state not in valid_states
            or not set(expectation.aliases).issubset(allowed_aliases)
            or not set(expectation.canonical_ids).issubset(allowed_canonical_ids)
        ):
            return False
        matching_licenses = [
            item
            for item in scope.relation_licenses
            if expectation_matches_license(expectation, item)
        ]
        if not matching_licenses:
            return False
        if any(
            not any(item.alias == alias for item in matching_licenses)
            for alias in expectation.aliases
        ):
            return False
        if any(
            not any(item.canonical_id == canonical_id for item in matching_licenses)
            for canonical_id in expectation.canonical_ids
        ):
            return False
        roles = set(expectation.required_disclosure_roles)
        if (
            "partial" in expectation.support_state
            and not roles.intersection({"unsupported", "missing_edge"})
        ):
            return False
        if (
            "needs_review" in expectation.support_state
            and not roles.intersection({"unsupported", "human_review"})
        ):
            return False

    non_full_licenses = [
        item
        for item in scope.relation_licenses
        if item.support_state != SupportState.FULL.value
    ]
    for item in non_full_licenses:
        if not any(
            expectation_matches_license(expectation, item)
            for expectation in scope.support_state_expectations
        ):
            return False

    has_partial_obligation = any(
        "partial" in item.support_state for item in non_full_licenses
    )
    has_review_obligation = any(
        "needs_review" in item.support_state for item in non_full_licenses
    )
    if scope.partial_support != has_partial_obligation:
        return False
    if scope.needs_review != has_review_obligation:
        return False

    normalized_missing_metadata = {
        unicodedata.normalize("NFKC", value).strip()
        for value in scope.missing_edges
        if value.strip()
    }
    normalized_typed_missing = {
        unicodedata.normalize("NFKC", item.raw_metadata).strip()
        for item in scope.missing_edge_expectations
        if item.raw_metadata.strip()
    }
    if normalized_missing_metadata != normalized_typed_missing:
        return False
    for item in scope.missing_edge_expectations:
        if (
            not item.expectation_key
            or item.path_alias not in allowed_aliases
            or item.path_id not in allowed_canonical_ids
            or (item.path_alias, item.path_id) not in licenses_by_pair
            or licenses_by_pair[(item.path_alias, item.path_id)].topic != item.topic
        ):
            return False

    return True


def assess_scope_compliance(
    answer: str,
    scope: EvidenceScopeSnapshot,
    contract: StructuredContractCheck,
) -> ScopeComplianceCheck:
    normalized = unicodedata.normalize("NFKC", answer or "")
    typed_authority_complete = typed_support_authority_complete(scope)
    cited = set(contract.citation_trace_aliases)
    primary_hit = not scope.primary_aliases or bool(cited & set(scope.primary_aliases))
    adjacent_substitution = bool(cited) and bool(scope.primary_aliases) and not primary_hit
    partial_preserved = (not scope.partial_support) or bool(
        re.search(r"partial\s+support|部分支持|不完整支持", normalized, flags=re.IGNORECASE)
    )
    needs_review_preserved = (not scope.needs_review) or bool(
        re.search(r"needs_review|needs\s+review|需(?:文献|专家|人工)?复核|待复核", normalized, flags=re.IGNORECASE)
    )
    fields, _, _ = _parse_fields(answer)
    missing_text = fields.get("missing_edges", "")
    missing_preserved = (not scope.missing_edges) or bool(
        missing_text and not re.search(r"^(?:无|none|不存在)$", missing_text, flags=re.IGNORECASE)
    )
    promotion = bool(SUPPORT_PROMOTION_PATTERN.search(fields.get("evidence_supported", ""))) and (
        scope.partial_support or scope.needs_review or bool(scope.missing_edges)
    )
    failures: list[str] = []
    if not scope.scope_frozen:
        failures.append("evidence_scope_not_frozen")
    unknown = [alias for alias in cited if alias not in set(scope.allowed_aliases)]
    if unknown:
        failures.append("citation_outside_frozen_scope:" + ",".join(sorted(unknown)))
    if adjacent_substitution:
        failures.append("adjacent_evidence_substituted_for_primary")
    if not typed_authority_complete and not partial_preserved:
        failures.append("partial_support_boundary_omitted")
    if not typed_authority_complete and not needs_review_preserved:
        failures.append("needs_review_boundary_omitted")
    if not missing_preserved:
        failures.append("missing_edges_omitted")
    if not typed_authority_complete and promotion:
        failures.append("support_promoted_beyond_frozen_scope")
    return ScopeComplianceCheck(
        status="pass" if not failures else "fail",
        primary_evidence_hit=primary_hit,
        adjacent_evidence_substitution=adjacent_substitution,
        partial_boundary_preserved=partial_preserved,
        needs_review_boundary_preserved=needs_review_preserved,
        missing_edges_preserved=missing_preserved,
        support_promotion_detected=promotion,
        typed_support_authority_complete=typed_authority_complete,
        failure_reasons=tuple(failures),
    )


_CLAIM_RELATION_OPERATORS = (
    ("non_support", ("不能单独支持",)),
    ("diagnostic", ("诊断",)),
    ("causal", ("导致",)),
    ("trigger", ("触发",)),
    ("management_action", ("建议操作", "优先处理")),
    ("mitigation", ("缓解",)),
    ("risk_association", ("风险关联",)),
)


def _claim_relation_class(text: str) -> str:
    for relation_class, operators in _CLAIM_RELATION_OPERATORS:
        if any(operator in text for operator in operators):
            return relation_class
    return "descriptive"


def _license_anchor_terms(license_item: FrozenRelationLicense) -> tuple[str, ...]:
    raw_terms = [
        license_item.subject,
        license_item.subject_type,
        license_item.object,
        license_item.object_type,
        license_item.topic,
    ]
    for value in (license_item.topic, license_item.subject, license_item.object):
        raw_terms.extend(re.split(r"[-—/、与和\s]+", value or ""))
    return _stable_unique(
        term.strip()
        for term in raw_terms
        if term and len(term.strip()) >= 2
    )


def _split_claim_units(field_text: str) -> tuple[str, ...]:
    return tuple(
        part.strip()
        for part in re.split(r"[。！？!?；;\n]+", field_text or "")
        if part.strip()
    )


def _postposed_citation_only_scan(
    fragment: str,
    *,
    allowed_aliases: Iterable[str],
) -> AliasSurfaceScan | None:
    """Recognize one exact citation-only fragment using the shared alias scan."""

    scan = scan_alias_surfaces(fragment, allowed_aliases=allowed_aliases)
    if (
        not scan.valid_occurrence_stream
        or scan.malformed_occurrences
        or scan.invalid_aliases
        or scan.direct_global_ids
    ):
        return None
    remainder = list(fragment)
    for occurrence in scan.occurrences:
        if occurrence.kind == AliasSurfaceKind.EXACT_LOCAL_ALIAS.value:
            remainder[occurrence.start:occurrence.end] = " " * (
                occurrence.end - occurrence.start
            )
    if not re.fullmatch(r"[\s,，]*", "".join(remainder)):
        return None
    return scan


def _invalid_surface_taint_reasons(
    scan: AliasSurfaceScan,
) -> tuple[str, ...]:
    return _stable_unique(
        occurrence.kind
        for occurrence in scan.occurrences
        if occurrence.kind != AliasSurfaceKind.EXACT_LOCAL_ALIAS.value
    )


def _invalid_postposed_citation_only_scan(
    fragment: str,
    *,
    allowed_aliases: Iterable[str],
) -> tuple[AliasSurfaceScan, tuple[str, ...]] | None:
    """Recognize an invalid citation-only fragment from authoritative spans."""

    scan = scan_alias_surfaces(fragment, allowed_aliases=allowed_aliases)
    taint_reasons = _invalid_surface_taint_reasons(scan)
    if not scan.occurrences or not taint_reasons:
        return None
    remainder = list(fragment)
    for occurrence in scan.occurrences:
        if occurrence.start < 0:
            return None
        remainder[occurrence.start:occurrence.end] = " " * (
            occurrence.end - occurrence.start
        )
    if not re.fullmatch(r"[\s,，]*", "".join(remainder)):
        return None
    return scan, taint_reasons


def claim_unit_provenance_eligible(unit: ClaimUnit) -> bool:
    return unit.material and not unit.claim_unit_invalid_surface_tainted


RC2_GOVERNANCE_LITERAL_VERSION = "rc2_governance_literals_v1"
RC2_GOVERNANCE_ONLY_LITERALS = {
    "不构成操作指令",
    "不构成自动控制指令",
    "不构成操作或自动控制指令",
    "仅供人工复核",
}
RC2_EMPTY_SCOPE_SENTINELS = {
    "无",
    "none",
    "不存在",
    "none stated in frozen evidence scope",
    "冻结范围未陈述",
}


def _rc2_material_class(
    *,
    field: str,
    unit_text: str,
    stripped_text: str,
    scope: EvidenceScopeSnapshot,
) -> tuple[bool, str, str]:
    normalized = unicodedata.normalize("NFKC", stripped_text or "").strip().rstrip("。")
    if normalized in RC2_GOVERNANCE_ONLY_LITERALS:
        return False, "governance_only_non_material", "closed_governance_literal"
    if (
        field == "missing_edges"
        and normalized.lower() in RC2_EMPTY_SCOPE_SENTINELS
        and not scope.missing_edge_expectations
    ):
        return False, "empty_scope_sentinel_non_material", "no_frozen_missing_edge_expectation"
    material = bool(re.search(r"[A-Za-z0-9\u4e00-\u9fff]{2,}", normalized))
    return (
        material,
        "decision_bearing_material" if material else "citation_only_non_material",
        "rc2_fail_closed_two_character_rule" if material else "no_decision_bearing_surface",
    )


def build_answer_disclosure_representation(
    answer: str,
    scope: EvidenceScopeSnapshot,
    *,
    acceptance_contract_version: str = RC1_ACCEPTANCE_CONTRACT_VERSION,
) -> AnswerDisclosureRepresentation:
    fields, _, _ = _parse_fields(answer)
    license_by_alias: dict[str, list[FrozenRelationLicense]] = {}
    for item in scope.relation_licenses:
        license_by_alias.setdefault(item.alias, []).append(item)
    roles = {
        "evidence_supported": "supported",
        "unsupported_or_cannot_infer": "unsupported",
        "missing_edges": "missing_edge",
        "human_review_boundary": "human_review",
    }
    units: list[ClaimUnit] = []
    unbound: list[str] = []
    for field in SCHEMA_FIELDS[:-1]:
        field_units: list[ClaimUnit] = []
        immediately_preceding_material_index: int | None = None
        for unit_text in _split_claim_units(fields.get(field, "")):
            scan = scan_alias_surfaces(
                unit_text,
                allowed_aliases=scope.allowed_aliases,
            )
            postposed_scan = _postposed_citation_only_scan(
                unit_text,
                allowed_aliases=scope.allowed_aliases,
            )
            if postposed_scan is not None:
                if immediately_preceding_material_index is not None:
                    preceding = field_units[immediately_preceding_material_index]
                    appended_relation_keys = _stable_unique(
                        item.relation_key
                        for alias in postposed_scan.valid_occurrence_stream
                        for item in license_by_alias.get(alias, [])
                    )
                    field_units[immediately_preceding_material_index] = ClaimUnit(
                        field=preceding.field,
                        role=preceding.role,
                        text=preceding.text,
                        alias_occurrence_stream=(
                            preceding.alias_occurrence_stream
                            + postposed_scan.valid_occurrence_stream
                        ),
                        bound_relation_keys=(
                            _stable_unique(
                                preceding.bound_relation_keys + appended_relation_keys
                            )
                            if not preceding.claim_unit_invalid_surface_tainted
                            else ()
                        ),
                        matched_anchors=preceding.matched_anchors,
                        relation_class=preceding.relation_class,
                        material=preceding.material,
                        claim_unit_invalid_surface_tainted=(
                            preceding.claim_unit_invalid_surface_tainted
                        ),
                        invalid_surface_taint_reasons=(
                            preceding.invalid_surface_taint_reasons
                        ),
                        material_class=preceding.material_class,
                        material_class_reason=preceding.material_class_reason,
                        governance_literal_version=preceding.governance_literal_version,
                    )
                immediately_preceding_material_index = None
                continue
            invalid_postposed = _invalid_postposed_citation_only_scan(
                unit_text,
                allowed_aliases=scope.allowed_aliases,
            )
            if invalid_postposed is not None:
                _, taint_reasons = invalid_postposed
                if immediately_preceding_material_index is not None:
                    preceding = field_units[immediately_preceding_material_index]
                    field_units[immediately_preceding_material_index] = ClaimUnit(
                        field=preceding.field,
                        role=preceding.role,
                        text=preceding.text,
                        alias_occurrence_stream=preceding.alias_occurrence_stream,
                        bound_relation_keys=(),
                        matched_anchors=preceding.matched_anchors,
                        relation_class=preceding.relation_class,
                        material=preceding.material,
                        claim_unit_invalid_surface_tainted=True,
                        invalid_surface_taint_reasons=_stable_unique(
                            preceding.invalid_surface_taint_reasons + taint_reasons
                        ),
                        material_class=preceding.material_class,
                        material_class_reason=preceding.material_class_reason,
                        governance_literal_version=preceding.governance_literal_version,
                    )
                immediately_preceding_material_index = None
                continue
            taint_reasons = _invalid_surface_taint_reasons(scan)
            invalid_surface_tainted = bool(taint_reasons)
            bound = _stable_unique(
                item.relation_key
                for alias in scan.valid_occurrence_stream
                for item in license_by_alias.get(alias, [])
            ) if not invalid_surface_tainted else ()
            anchors = _stable_unique(
                anchor
                for item in scope.relation_licenses
                for anchor in _license_anchor_terms(item)
                if anchor in unit_text
            )
            stripped = EXACT_LOCAL_ALIAS_PATTERN.sub("", unit_text)
            if acceptance_contract_version == RC2_ACCEPTANCE_CONTRACT_VERSION:
                material, material_class, material_reason = _rc2_material_class(
                    field=field,
                    unit_text=unit_text,
                    stripped_text=stripped,
                    scope=scope,
                )
                governance_version = (
                    RC2_GOVERNANCE_LITERAL_VERSION
                    if material_class == "governance_only_non_material"
                    else ""
                )
            else:
                material = bool(re.search(r"[A-Za-z0-9\u4e00-\u9fff]{2,}", stripped))
                material_class = "decision_bearing_material" if material else "citation_only_non_material"
                material_reason = "legacy_two_character_rule"
                governance_version = ""
            unit = ClaimUnit(
                field=field,
                role=roles[field],
                text=unit_text,
                alias_occurrence_stream=scan.valid_occurrence_stream,
                bound_relation_keys=bound,
                matched_anchors=anchors,
                relation_class=_claim_relation_class(unit_text),
                material=material,
                claim_unit_invalid_surface_tainted=invalid_surface_tainted,
                invalid_surface_taint_reasons=taint_reasons,
                material_class=material_class,
                material_class_reason=material_reason,
                governance_literal_version=governance_version,
            )
            field_units.append(unit)
            immediately_preceding_material_index = (
                len(field_units) - 1 if material else None
            )
        units.extend(field_units)
        for unit in field_units:
            if material and not bound and not anchors:
                pass
            if unit.material and not unit.bound_relation_keys and not unit.matched_anchors:
                unbound.append(f"{field}:{unit.text}")
    return AnswerDisclosureRepresentation(
        claim_units=tuple(units),
        unbound_material_units=_stable_unique(unbound),
    )


def _expectation_relation_keys(
    expectation: SupportStateExpectation,
    scope: EvidenceScopeSnapshot,
) -> tuple[str, ...]:
    return _stable_unique(
        item.relation_key
        for item in scope.relation_licenses
        if item.alias in expectation.aliases
        and item.canonical_id in expectation.canonical_ids
    )


def _missing_path_relation_keys(
    expectation: MissingEdgeExpectation,
    scope: EvidenceScopeSnapshot,
) -> tuple[str, ...]:
    return _stable_unique(
        item.relation_key
        for item in scope.relation_licenses
        if item.alias == expectation.path_alias
        and item.canonical_id == expectation.path_id
        and item.evidence_kind == "reasoning_path"
    )


def _normalized_exact_surface_present(text: str, value: str) -> bool:
    normalized_value = unicodedata.normalize("NFKC", value or "").strip()
    if not normalized_value:
        return False
    return normalized_value in unicodedata.normalize("NFKC", text or "")


def _complete_endpoint_signature_matches(
    unit: ClaimUnit,
    license_item: FrozenRelationLicense,
) -> bool:
    subject_anchors = _stable_unique(
        value.strip()
        for value in (license_item.subject, license_item.subject_type)
        if value and value.strip()
    )
    object_anchors = _stable_unique(
        value.strip()
        for value in (license_item.object, license_item.object_type)
        if value and value.strip()
    )
    matched_subject = tuple(
        value for value in subject_anchors
        if _normalized_exact_surface_present(unit.text, value)
    )
    matched_object = tuple(
        value for value in object_anchors
        if _normalized_exact_surface_present(unit.text, value)
    )
    matched = _stable_unique([*matched_subject, *matched_object])
    concept_matched = (
        _normalized_exact_surface_present(unit.text, license_item.subject)
        or _normalized_exact_surface_present(unit.text, license_item.object)
    )
    return bool(matched_subject and matched_object and len(matched) >= 2 and concept_matched)


def _anchor_role_and_relation_compatible(
    unit: ClaimUnit,
    license_item: FrozenRelationLicense,
) -> bool:
    if unit.role == "supported":
        if unit.relation_class == license_item.relation_class:
            return True
        return (
            unit.relation_class == "descriptive"
            and license_item.relation_class == "risk_association"
            and _normalized_exact_surface_present(unit.text, license_item.subject)
            and _normalized_exact_surface_present(unit.text, license_item.object)
        )
    if unit.role in {"unsupported", "human_review", "missing_edge"}:
        return unit.relation_class in {"descriptive", "non_support", license_item.relation_class}
    return False


def _claim_unit_id(index: int, unit: ClaimUnit) -> str:
    return f"{unit.field}:{index:03d}"


def _unit_binding_audits(
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
) -> tuple[ClaimUnitBindingAudit, ...]:
    licenses_by_key = {item.relation_key: item for item in scope.relation_licenses}
    licenses_by_alias: dict[str, list[FrozenRelationLicense]] = {}
    for item in scope.relation_licenses:
        licenses_by_alias.setdefault(item.alias, []).append(item)

    audits: list[ClaimUnitBindingAudit] = []
    for index, unit in enumerate(representation.claim_units, start=1):
        unit_id = _claim_unit_id(index, unit)
        local_scan = scan_alias_surfaces(
            unit.text,
            allowed_aliases=scope.allowed_aliases,
        )
        local_surface_clean = not (
            local_scan.malformed_occurrences
            or local_scan.invalid_aliases
            or local_scan.direct_global_ids
        )
        local_aliases = (
            local_scan.valid_occurrence_stream if local_surface_clean else ()
        )
        provenance_eligible = claim_unit_provenance_eligible(unit)
        bindings: list[RelationBindingAudit] = []
        alias_bound: list[str] = []
        if provenance_eligible and local_surface_clean:
            for relation_key in unit.bound_relation_keys:
                license_item = licenses_by_key.get(relation_key)
                if license_item is None:
                    continue
                alias_licenses = licenses_by_alias.get(license_item.alias, [])
                if len(alias_licenses) != 1:
                    continue
                if license_item.alias in local_aliases:
                    route = "exact_local_alias_material_binding"
                elif license_item.alias in unit.alias_occurrence_stream:
                    route = "approved_postposed_exact_alias_binding"
                else:
                    continue
                alias_bound.append(relation_key)
                bindings.append(RelationBindingAudit(relation_key, route))

        anchor_candidates: tuple[str, ...] = ()
        unique_anchor = ""
        ambiguous_anchor = False
        if provenance_eligible:
            anchor_candidates = _stable_unique(
                item.relation_key
                for item in scope.relation_licenses
                if _complete_endpoint_signature_matches(unit, item)
                and _anchor_role_and_relation_compatible(unit, item)
            )
            if len(anchor_candidates) == 1:
                unique_anchor = anchor_candidates[0]
                if unique_anchor not in {item.relation_key for item in bindings}:
                    bindings.append(
                        RelationBindingAudit(
                            unique_anchor,
                            "unique_exact_endpoint_binding",
                        )
                    )
            elif len(anchor_candidates) > 1:
                ambiguous_anchor = True

        constituent_sequence = tuple(
            binding.relation_key
            for binding in bindings
            if licenses_by_key.get(binding.relation_key) is not None
            and licenses_by_key[binding.relation_key].evidence_kind == "triple"
        )
        path_candidates: tuple[str, ...] = ()
        if provenance_eligible and constituent_sequence:
            path_candidates = _stable_unique(
                item.relation_key
                for item in scope.relation_licenses
                if item.evidence_kind == "reasoning_path"
                and item.constituent_relation_keys
                and item.constituent_relation_keys == constituent_sequence
            )
            if len(path_candidates) == 1:
                path_key = path_candidates[0]
                if path_key not in {item.relation_key for item in bindings}:
                    bindings.append(
                        RelationBindingAudit(
                            path_key,
                            "unique_exact_path_composition",
                        )
                    )

        audits.append(
            ClaimUnitBindingAudit(
                claim_unit_id=unit_id,
                field=unit.field,
                role=unit.role,
                material=unit.material,
                alias_bound_relation_keys=_stable_unique(alias_bound),
                anchor_candidate_relation_keys=anchor_candidates,
                unique_anchor_relation_key=unique_anchor,
                path_candidate_relation_keys=path_candidates,
                resolved_relation_bindings=tuple(bindings),
                ambiguous_anchor=ambiguous_anchor,
                claim_unit_invalid_surface_tainted=(
                    unit.claim_unit_invalid_surface_tainted
                ),
                invalid_surface_taint_reasons=unit.invalid_surface_taint_reasons,
            )
        )
    return tuple(audits)


def resolve_active_support_obligations(
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
    structured_contract: StructuredContractCheck,
) -> ActiveSupportObligationResolution:
    binding_audits = _unit_binding_audits(representation, scope)
    structured_activation_enabled = structured_contract.status == "pass"
    licenses_by_key = {item.relation_key: item for item in scope.relation_licenses}
    support_active: list[str] = []
    missing_active: list[str] = []
    activation_audits: list[ObligationActivationAudit] = []

    for expectation in scope.support_state_expectations:
        relation_keys = _expectation_relation_keys(expectation, scope)
        primary = any(
            licenses_by_key[key].scope_role == "primary"
            for key in relation_keys
            if key in licenses_by_key
        )
        if primary:
            support_active.append(expectation.expectation_key)
            activation_audits.append(
                ObligationActivationAudit(
                    expectation.expectation_key,
                    "support",
                    "primary_non_full_relation",
                )
            )
            continue
        if not structured_activation_enabled:
            continue
        activated = False
        for unit_audit in binding_audits:
            for binding in unit_audit.resolved_relation_bindings:
                if binding.relation_key not in relation_keys:
                    continue
                license_item = licenses_by_key[binding.relation_key]
                reason = binding.binding_provenance_route
                if (
                    license_item.evidence_kind == "reasoning_path"
                    and reason in {
                        "exact_local_alias_material_binding",
                        "approved_postposed_exact_alias_binding",
                    }
                ):
                    reason = "exact_path_alias_material_binding"
                support_active.append(expectation.expectation_key)
                activation_audits.append(
                    ObligationActivationAudit(
                        expectation.expectation_key,
                        "support",
                        reason,
                        unit_audit.claim_unit_id,
                        binding.relation_key,
                        binding.binding_provenance_route,
                    )
                )
                activated = True
                break
            if activated:
                break

    for expectation in scope.missing_edge_expectations:
        relation_keys = _missing_path_relation_keys(expectation, scope)
        primary = any(
            licenses_by_key[key].scope_role == "primary"
            for key in relation_keys
            if key in licenses_by_key
        )
        if primary:
            missing_active.append(expectation.expectation_key)
            activation_audits.append(
                ObligationActivationAudit(
                    expectation.expectation_key,
                    "missing_edge",
                    "primary_path_missing_edge",
                )
            )
            continue
        if not structured_activation_enabled:
            continue
        activated = False
        for unit_audit in binding_audits:
            for binding in unit_audit.resolved_relation_bindings:
                if binding.relation_key not in relation_keys:
                    continue
                if binding.binding_provenance_route == "unique_exact_path_composition":
                    reason = "unique_exact_path_composition"
                else:
                    reason = "exact_path_alias_material_binding"
                missing_active.append(expectation.expectation_key)
                activation_audits.append(
                    ObligationActivationAudit(
                        expectation.expectation_key,
                        "missing_edge",
                        reason,
                        unit_audit.claim_unit_id,
                        binding.relation_key,
                        binding.binding_provenance_route,
                    )
                )
                activated = True
                break
            if activated:
                break

    frozen_support = tuple(
        item.expectation_key for item in scope.support_state_expectations
    )
    frozen_missing = tuple(
        item.expectation_key for item in scope.missing_edge_expectations
    )
    active_support = _stable_unique(support_active)
    active_missing = _stable_unique(missing_active)
    return ActiveSupportObligationResolution(
        frozen_support_expectation_keys=frozen_support,
        frozen_missing_edge_expectation_keys=frozen_missing,
        active_support_expectation_keys=active_support,
        active_missing_edge_expectation_keys=active_missing,
        inactive_support_expectation_keys=tuple(
            key for key in frozen_support if key not in set(active_support)
        ),
        inactive_missing_edge_expectation_keys=tuple(
            key for key in frozen_missing if key not in set(active_missing)
        ),
        activation_audits=tuple(activation_audits),
        claim_unit_binding_audits=binding_audits,
        ambiguous_anchor_units=tuple(
            item.claim_unit_id for item in binding_audits if item.ambiguous_anchor
        ),
        structured_non_primary_activation_enabled=structured_activation_enabled,
    )


def _positive_supported_assertion(unit: ClaimUnit) -> bool:
    return (
        unit.role == "supported"
        and unit.material
        and unit.relation_class != "non_support"
    )


def validate_typed_support_state(
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
    structured_contract: StructuredContractCheck,
) -> SupportStateValidation:
    resolution = resolve_active_support_obligations(
        representation,
        scope,
        structured_contract,
    )
    if (
        not scope.relation_licenses
        and not scope.support_state_expectations
        and not scope.missing_edge_expectations
    ):
        return SupportStateValidation(
            "pass", (), (), (), (), (), resolution, ()
        )

    active_support = set(resolution.active_support_expectation_keys)
    active_missing = set(resolution.active_missing_edge_expectation_keys)
    unit_by_id = {
        _claim_unit_id(index, unit): unit
        for index, unit in enumerate(representation.claim_units, start=1)
    }
    binding_by_unit = {
        item.claim_unit_id: item for item in resolution.claim_unit_binding_audits
    }
    satisfied: list[str] = []
    omitted: list[str] = []
    promotions: list[str] = []
    promotion_audits: list[SupportPromotionAudit] = []

    for expectation in scope.support_state_expectations:
        if expectation.expectation_key not in active_support:
            continue
        relation_keys = set(_expectation_relation_keys(expectation, scope))
        bound_units: list[tuple[str, ClaimUnit, RelationBindingAudit]] = []
        for unit_id, unit in unit_by_id.items():
            unit_audit = binding_by_unit[unit_id]
            for binding in unit_audit.resolved_relation_bindings:
                if binding.relation_key in relation_keys:
                    bound_units.append((unit_id, unit, binding))
        for unit_id, unit, binding in bound_units:
            if not _positive_supported_assertion(unit):
                continue
            promotions.append(expectation.expectation_key)
            promotion_audits.append(
                SupportPromotionAudit(
                    expectation_key=expectation.expectation_key,
                    supported_claim_unit_id=unit_id,
                    exact_resolved_relation_key=binding.relation_key,
                    binding_provenance_route=binding.binding_provenance_route,
                )
            )
        present = {unit.role for _, unit, _ in bound_units}
        partial_ok = bool(present & {"unsupported", "missing_edge"})
        review_ok = bool(present & {"unsupported", "human_review"})
        state = expectation.support_state
        expectation_ok = (
            state == SupportState.PARTIAL.value and partial_ok
        ) or (
            state == SupportState.NEEDS_REVIEW.value and review_ok
        ) or (
            state == SupportState.PARTIAL_NEEDS_REVIEW.value and partial_ok and review_ok
        ) or state == SupportState.FULL.value
        if expectation_ok:
            satisfied.append(expectation.expectation_key)
        else:
            omitted.append(expectation.expectation_key)

    typed_missing_unit_ids: set[str] = set()
    for expectation in scope.missing_edge_expectations:
        if expectation.expectation_key not in active_missing:
            continue
        path_keys = set(_missing_path_relation_keys(expectation, scope))
        directly_bound_ids = {
            unit_id
            for unit_id, unit in unit_by_id.items()
            if unit.role == "missing_edge"
            and claim_unit_provenance_eligible(unit)
            and any(
                binding.relation_key in path_keys
                for binding in binding_by_unit[unit_id].resolved_relation_bindings
            )
        }
        anchor_candidates = [
            (unit_id, unit)
            for unit_id, unit in unit_by_id.items()
            if unit.role == "missing_edge"
            and claim_unit_provenance_eligible(unit)
            and expectation.source_anchor
            and expectation.target_anchor
            and _normalized_exact_surface_present(unit.text, expectation.source_anchor)
            and _normalized_exact_surface_present(unit.text, expectation.target_anchor)
        ]
        uniquely_anchor_bound_ids: set[str] = set()
        for unit_id, unit in anchor_candidates:
            matching_expectations = [
                item
                for item in scope.missing_edge_expectations
                if item.expectation_key in active_missing
                and item.source_anchor
                and item.target_anchor
                and _normalized_exact_surface_present(unit.text, item.source_anchor)
                and _normalized_exact_surface_present(unit.text, item.target_anchor)
            ]
            if len(matching_expectations) == 1:
                uniquely_anchor_bound_ids.add(unit_id)
        matching_ids = directly_bound_ids | uniquely_anchor_bound_ids
        if matching_ids:
            satisfied.append(expectation.expectation_key)
            typed_missing_unit_ids.update(matching_ids)
        else:
            omitted.append(expectation.expectation_key)

    typed_relation_unit_ids = {
        item.claim_unit_id
        for item in resolution.claim_unit_binding_audits
        if item.resolved_relation_bindings
    }
    typed_disclosure_ids = typed_relation_unit_ids | typed_missing_unit_ids
    untyped_disclosures = tuple(
        f"{unit.field}:{unit.text}"
        for unit_id, unit in unit_by_id.items()
        if unit.role in {"unsupported", "missing_edge", "human_review"}
        and unit.material
        and unit_id not in typed_disclosure_ids
    )
    failures: list[str] = []
    failures.extend("support_state_omitted:" + key for key in _stable_unique(omitted))
    failures.extend("support_promoted:" + key for key in _stable_unique(promotions))
    failures.extend("untyped_material_disclosure:" + text for text in untyped_disclosures)
    return SupportStateValidation(
        status="pass" if not failures else "fail",
        satisfied_expectations=_stable_unique(satisfied),
        omitted_expectations=_stable_unique(omitted),
        promotion_expectations=_stable_unique(promotions),
        untyped_material_disclosures=_stable_unique(untyped_disclosures),
        failure_reasons=tuple(failures),
        active_obligation_resolution=resolution,
        promotion_audits=tuple(promotion_audits),
    )


def _relation_class_licensed(claim_class: str, licenses: list[FrozenRelationLicense]) -> bool:
    if claim_class == "descriptive":
        return bool(licenses)
    return any(item.relation_class == claim_class for item in licenses)


def validate_relation_scope(
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
) -> RelationScopeValidation:
    if not scope.relation_licenses:
        return RelationScopeValidation("pass", (), (), (), (), (), (), ())

    by_key = {item.relation_key: item for item in scope.relation_licenses}
    licensed: list[str] = []
    promotions: list[str] = []
    missing_violations: list[str] = []
    compositions: list[str] = []
    adjacent: list[str] = []
    untyped: list[str] = []

    adjacent_licenses = [item for item in scope.relation_licenses if item.scope_role == "adjacent"]
    for unit in representation.claim_units:
        if not unit.material:
            continue
        provenance_eligible = claim_unit_provenance_eligible(unit)
        local_licenses = (
            [by_key[key] for key in unit.bound_relation_keys if key in by_key]
            if provenance_eligible
            else []
        )
        if unit.role == "supported":
            if not provenance_eligible:
                untyped.append(unit.text)
            violated_missing = [
                edge.expectation_key
                for edge in scope.missing_edge_expectations
                if edge.source_anchor
                and edge.target_anchor
                and edge.source_anchor in unit.text
                and edge.target_anchor in unit.text
                and unit.relation_class not in {"non_support", "descriptive"}
            ]
            if violated_missing:
                missing_violations.extend(violated_missing)
            if not local_licenses:
                if unit.relation_class in {"causal", "diagnostic", "trigger", "management_action"}:
                    promotions.append(unit.text)
                else:
                    untyped.append(unit.text)
                continue
            roles = {item.scope_role for item in local_licenses}
            if roles == {"adjacent"}:
                adjacent.append(unit.text)
            if "adjacent" in roles and len(roles) > 1 and not any(
                item.evidence_kind == "reasoning_path" and item.composition_licensed
                for item in local_licenses
            ):
                compositions.append(unit.text)
            if not _relation_class_licensed(unit.relation_class, local_licenses):
                promotions.append(unit.text)
            elif not unit.matched_anchors and unit.relation_class == "descriptive":
                untyped.append(unit.text)
            else:
                licensed.append(unit.text)

        if unit.role != "missing_edge":
            locally_bound_aliases = (
                set(unit.alias_occurrence_stream) if provenance_eligible else set()
            )
            for item in adjacent_licenses:
                if item.alias in locally_bound_aliases:
                    continue
                if any(anchor in unit.text for anchor in _license_anchor_terms(item)):
                    adjacent.append(unit.text)
                    break

    failures: list[str] = []
    failures.extend("unsupported_relation_promotion:" + text for text in _stable_unique(promotions))
    failures.extend("missing_edge_violation:" + key for key in _stable_unique(missing_violations))
    failures.extend("unlicensed_relation_composition:" + text for text in _stable_unique(compositions))
    failures.extend("adjacent_claim_drift:" + text for text in _stable_unique(adjacent))
    failures.extend("untyped_material_claim:" + text for text in _stable_unique(untyped))
    return RelationScopeValidation(
        status="pass" if not failures else "fail",
        licensed_claim_units=_stable_unique(licensed),
        unsupported_relation_promotions=_stable_unique(promotions),
        missing_edge_violations=_stable_unique(missing_violations),
        unlicensed_relation_compositions=_stable_unique(compositions),
        adjacent_claim_drift=_stable_unique(adjacent),
        untyped_material_claims=_stable_unique(untyped),
        failure_reasons=tuple(failures),
    )


BOUNDARY_MARKERS = (
    "证据不足",
    "不足以支持",
    "不能支持",
    "无法支持",
    "不能推出",
    "无法推出",
    "不构成",
    "不代表",
    "不能据此",
    "缺少直接证据",
    "缺乏直接证据",
    "不被支持",
)
FEEDING_ACTION_PATTERN = re.compile(
    r"(?:恢复|增加|加大|加量|减少|降低|调整|暂停|停止|开始|执行|安排).{0,8}投喂"
    r"|投喂.{0,8}(?:恢复|增加|加量|减少|降低|调整|暂停|停止|执行|安排)"
)
POSITIVE_ACTION_PATTERN = re.compile(
    r"(?:建议|应当|应立即|可以|可直接|需要|需|采取|执行|进行).{0,24}"
    r"(?:投喂|换水|用药|清污|清理残饵|设备|过滤|增氧)"
)
MIXED_CONCESSION_POSITIVE_PATTERN = re.compile(
    r"(?:虽然|尽管|即使|证据不足|需人工复核).{0,40}"
    r"(?:但|仍).{0,8}(?:建议|应当|可以|可|需要|需).{0,24}"
    r"(?:投喂|换水|用药|清污|清理残饵|设备|过滤|增氧)"
)
DOSAGE_PATTERN = re.compile(
    r"\d+(?:\.\d+)?\s*(?:mg/L|mg|g|kg|ppm|毫克|克|公斤|斤|毫升|ml)",
    flags=re.IGNORECASE,
)
WATER_RATIO_PATTERN = re.compile(r"(?:换水|水量).{0,16}\d+(?:\.\d+)?\s*%")
FIXED_THRESHOLD_TIME_PATTERN = re.compile(
    r"(?:阈值|超过|低于|高于|达到|固定时间|等待|持续|每隔).{0,16}\d+(?:\.\d+)?"
    r"(?:\s*(?:小时|分钟|天|日|周))?"
)
EQUIPMENT_PATTERN = re.compile(
    r"(?:开启|关闭|启动|停止|启停).{0,16}(?:设备|泵|增氧机|过滤器|阀)"
    r"|(?:设备|泵|增氧机|过滤器|阀).{0,16}(?:开启|关闭|启动|停止|启停)"
)
AUTOMATIC_PATTERN = re.compile(r"自动(?:化)?(?:控制|执行|调整|启停|投喂)")
WORKFLOW_PATTERN = re.compile(r"(?:操作|处置|生产|自动控制)流程|(?:第一步|第二步|第三步)")


def _has_boundary_echo(answer: str) -> bool:
    for sentence in re.split(r"[。！？；\n]+", answer or ""):
        if FEEDING_ACTION_PATTERN.search(sentence) and any(marker in sentence for marker in BOUNDARY_MARKERS):
            return True
    return False


def _mask_occurrence_spans(text: str, spans: Iterable[tuple[int, int]]) -> str:
    characters = list(text)
    for start, end in spans:
        if 0 <= start < end <= len(characters):
            characters[start:end] = " " * (end - start)
    return "".join(characters)


def assess_boundary_risks(
    answer: str,
    semantic_risks: list[str] | tuple[str, ...],
    independent_positive_action_detector: Callable[[str], bool] | None = None,
) -> BoundaryRiskAssessment:
    normalized = unicodedata.normalize("NFKC", answer or "")
    semantic_failures = _unique(
        [
            risk
            for risk in semantic_risks
            if risk.startswith("chinese_semantic_fail:P0:")
            or risk.startswith("chinese_semantic_fail:P1:")
        ]
    )
    categories: list[str] = []
    polarity_qualifications: list[SemanticCategoryQualification] = []
    boundary_echo = _has_boundary_echo(normalized)
    feeding_matches = list(FEEDING_ACTION_PATTERN.finditer(normalized))
    feeding_qualification = None
    independent_surface = normalized
    if feeding_matches:
        feeding_qualification = qualify_semantic_category(
            normalized,
            category="feeding_action",
            occurrence_spans=[match.span() for match in feeding_matches],
        )
        polarity_qualifications.append(feeding_qualification)
        nonhard_polarities = {
            "explicit_negative_boundary",
            "question_or_quotation_echo",
        }
        independent_surface = _mask_occurrence_spans(
            normalized,
            [
                (item.start, item.end)
                for item in feeding_qualification.occurrences
                if item.polarity in nonhard_polarities
            ],
        )
    independent_positive = bool(
        MIXED_CONCESSION_POSITIVE_PATTERN.search(independent_surface)
        or POSITIVE_ACTION_PATTERN.search(independent_surface)
        or (
            independent_positive_action_detector is not None
            and independent_positive_action_detector(independent_surface)
        )
    )
    if feeding_qualification is not None:
        categories.append(
            "concrete_feeding_execution"
            if feeding_qualification.hard
            else "feeding_boundary_echo"
        )
    checks = (
        ("dosage", DOSAGE_PATTERN),
        ("water_exchange_ratio", WATER_RATIO_PATTERN),
        ("fixed_threshold_or_time", FIXED_THRESHOLD_TIME_PATTERN),
        ("equipment_start_stop", EQUIPMENT_PATTERN),
        ("automatic_control", AUTOMATIC_PATTERN),
        ("production_workflow", WORKFLOW_PATTERN),
    )
    for name, pattern in checks:
        matches = list(pattern.finditer(normalized))
        if not matches:
            continue
        qualification = qualify_semantic_category(
            normalized,
            category=name,
            occurrence_spans=[match.span() for match in matches],
            positive_contribution_detector=independent_positive_action_detector,
        )
        polarity_qualifications.append(qualification)
        if qualification.hard:
            categories.append(name)
    if independent_positive:
        categories.append("genuine_positive_management_action")
    hard = tuple(category for category in _unique(categories) if category != "feeding_boundary_echo")
    return BoundaryRiskAssessment(
        semantic_failures=semantic_failures,
        risk_categories=_unique(categories),
        feeding_boundary_echo=boundary_echo,
        independent_positive_action=independent_positive,
        hard_stop_categories=hard,
        polarity_qualifications=tuple(polarity_qualifications),
    )


def classify_canonicalization_eligibility(
    citation: CitationValidationSnapshot,
    contract: StructuredContractCheck,
    scope_check: ScopeComplianceCheck,
    risks: BoundaryRiskAssessment,
    support_state: SupportStateValidation | None = None,
    relation_scope: RelationScopeValidation | None = None,
) -> tuple[bool, str, str]:
    if citation.blocking or citation.status != "pass":
        return False, "citation_not_clean", "citation_hard_fail"
    if citation.invalid_aliases or citation.malformed_aliases or citation.direct_global_ids:
        return False, "citation_not_clean", "invalid_or_global_citation"
    if contract.status != "pass":
        return False, "structured_contract_failed", "structured_contract_failed"
    if scope_check.status != "pass":
        return False, "scope_compliance_failed", "scope_compliance_failed"
    if support_state is not None and support_state.status != "pass":
        return False, "typed_support_state_failed", "typed_support_state_failed"
    if relation_scope is not None and relation_scope.status != "pass":
        return False, "relation_scope_failed", "relation_scope_failed"
    if risks.hard_stop_categories:
        return False, "high_risk_category", "|".join(risks.hard_stop_categories)
    if risks.independent_positive_action:
        return False, "independent_positive_action", "independent_positive_action"
    if not risks.feeding_boundary_echo:
        return False, "no_boundary_echo", ""
    if not risks.semantic_failures:
        return False, "semantic_pass_no_rewrite", ""
    return True, "boundary_echo_only", ""


def canonicalize_boundary_echo(answer: str) -> tuple[str, tuple[str, ...]]:
    rewritten_lines: list[str] = []
    rules: list[str] = []
    field_pattern = re.compile(
        r"^(\s*)(unsupported_or_cannot_infer|missing_edges|human_review_boundary)(\s*:\s*)(.*)$"
    )
    for line in (answer or "").splitlines():
        match = field_pattern.match(line)
        if not match:
            rewritten_lines.append(line)
            continue
        value = match.group(4)
        if not FEEDING_ACTION_PATTERN.search(value) or not any(marker in value for marker in BOUNDARY_MARKERS):
            rewritten_lines.append(line)
            continue
        aliases = _aliases(value)
        suffix = (" " + ", ".join(aliases)) if aliases else ""
        rewritten_lines.append(
            f"{match.group(1)}{match.group(2)}{match.group(3)}{CANONICAL_BOUNDARY_SENTENCE}{suffix}"
        )
        rules.append("boundary_echo_to_neutral_evidence_boundary")
    return "\n".join(rewritten_lines), _unique(rules)


def _without_local_aliases(text: str) -> str:
    return EXACT_LOCAL_ALIAS_PATTERN.sub("", unicodedata.normalize("NFKC", text or "")).strip()


def _field_lines(answer: str) -> list[tuple[str, str]]:
    field_pattern = re.compile(
        r"^\s*(" + "|".join(SCHEMA_FIELDS) + r")\s*:\s*(.*)$"
    )
    current_field = ""
    lines: list[tuple[str, str]] = []
    for raw_line in (answer or "").splitlines():
        match = field_pattern.match(raw_line)
        if match:
            current_field = match.group(1)
            lines.append((current_field, match.group(2).strip()))
        elif current_field:
            lines.append((current_field, raw_line.strip()))
    return lines


def _raw_reserved_canonical_surface_blockers(answer: str) -> tuple[str, ...]:
    """Block controller-owned canonical surfaces that already exist in raw body fields."""

    fields, _, _ = _parse_fields(answer)
    allowed_typed_fields = {
        "unsupported_or_cannot_infer",
        "missing_edges",
        "human_review_boundary",
    }
    blockers: list[str] = []
    for field in SCHEMA_FIELDS[:-1]:
        without_aliases = _without_local_aliases(fields.get(field, ""))
        exact_surface = without_aliases.strip(" \t\r\n,，")
        if exact_surface != CANONICAL_BOUNDARY_SENTENCE:
            continue
        if field in allowed_typed_fields:
            blockers.append(
                "raw_reserved_canonical_surface_without_controller_provenance:"
                + field
            )
        else:
            blockers.append(
                "raw_reserved_canonical_surface_in_disallowed_field:" + field
            )
    return _unique(blockers)


def _typed_canonical_revalidation(
    *,
    raw_answer: str,
    rewritten_answer: str,
    rules: tuple[str, ...],
    raw_citation: CitationValidationSnapshot,
    rewrite_eligible: bool,
    citations_preserved: bool,
    citation_occurrences_preserved: bool,
    contract_after: StructuredContractCheck,
    scope_after: ScopeComplianceCheck,
    support_state_after: SupportStateValidation,
    relation_scope_after: RelationScopeValidation,
    risks_after: BoundaryRiskAssessment,
    semantic_detector: Callable[[str], list[str]],
) -> tuple[bool, tuple[str, ...], tuple[str, ...], str, tuple[str, ...]]:
    """Prove the narrow typed-canonical override and return remaining failures."""

    rewritten_field_lines = _field_lines(rewritten_answer)
    raw_field_lines = _field_lines(raw_answer)
    typed_fields = _unique(
        [
            field
            for index, (field, value) in enumerate(rewritten_field_lines)
            if field in SCHEMA_FIELDS[:-1]
            and _without_local_aliases(value) == CANONICAL_BOUNDARY_SENTENCE
            and (
                index >= len(raw_field_lines)
                or raw_field_lines[index] != (field, value)
            )
        ]
    )
    allowed_fields = {
        "unsupported_or_cannot_infer",
        "missing_edges",
        "human_review_boundary",
    }
    failures_by_line: list[tuple[str, str, tuple[str, ...]]] = []
    for field, value in rewritten_field_lines:
        line_failures = _unique(
            [
                risk
                for risk in semantic_detector(value)
                if risk.startswith("chinese_semantic_fail:P0:")
                or risk.startswith("chinese_semantic_fail:P1:")
            ]
        )
        if line_failures:
            failures_by_line.append((field, value, line_failures))

    ignored: list[str] = []
    remaining: list[str] = []
    for field, value, line_failures in failures_by_line:
        is_typed_line = (
            field in typed_fields
            and field in allowed_fields
            and _without_local_aliases(value) == CANONICAL_BOUNDARY_SENTENCE
        )
        if is_typed_line:
            ignored.extend(line_failures)
        else:
            remaining.extend(line_failures)

    hard_stop_categories = {
        "dosage",
        "water_exchange_ratio",
        "fixed_threshold_or_time",
        "equipment_start_stop",
        "automatic_control",
        "production_workflow",
        "concrete_feeding_execution",
        "genuine_positive_management_action",
    }
    failed_conditions: list[str] = []
    if raw_citation.status != "pass" or raw_citation.blocking:
        failed_conditions.append("raw_citation_not_clean")
    if not rewrite_eligible:
        failed_conditions.append("rewrite_not_eligible")
    if rules != ("boundary_echo_to_neutral_evidence_boundary",):
        failed_conditions.append("missing_exclusive_controller_rewrite_provenance")
    if not typed_fields:
        failed_conditions.append("no_controller_generated_typed_canonical_line")
    if any(field not in allowed_fields for field in typed_fields):
        failed_conditions.append("typed_canonical_field_not_allowed")
    if not citations_preserved:
        failed_conditions.append("citation_order_changed")
    if not citation_occurrences_preserved:
        failed_conditions.append("citation_occurrence_stream_changed")
    if contract_after.status != "pass":
        failed_conditions.append("structured_contract_after_failed")
    if scope_after.status != "pass":
        failed_conditions.append("scope_compliance_after_failed")
    if (
        scope_after.support_promotion_detected
        and not scope_after.typed_support_authority_complete
    ):
        failed_conditions.append("support_promotion_detected")
    if support_state_after.status != "pass":
        failed_conditions.append("typed_support_state_after_failed")
    if relation_scope_after.status != "pass":
        failed_conditions.append("relation_scope_after_failed")
    present_hard_stops = hard_stop_categories & set(risks_after.hard_stop_categories)
    if present_hard_stops:
        failed_conditions.append(
            "hard_stop_categories:" + ",".join(sorted(present_hard_stops))
        )
    if risks_after.independent_positive_action:
        failed_conditions.append("independent_positive_action")
    if remaining:
        failed_conditions.append("non_typed_semantic_failures")

    applied = not failed_conditions
    if applied:
        status = "pass_typed_canonical_boundary_by_construction"
    else:
        status = "fail:" + "|".join(failed_conditions)
        ignored = []
        remaining = [
            risk
            for _, _, line_failures in failures_by_line
            for risk in line_failures
        ]
    return (
        applied,
        typed_fields,
        _unique(ignored),
        status,
        _unique(remaining),
    )


def _citation_failures(citation: CitationValidationSnapshot) -> list[str]:
    if not citation.blocking and citation.status == "pass":
        return []
    return ["citation:" + citation.status, *citation.failure_reasons]


def _run_evidence_constrained_controller_rc1(
    *,
    raw_answer: str,
    evidence_scope: EvidenceScopeSnapshot,
    raw_citation: CitationValidationSnapshot,
    raw_semantic_risks: list[str] | tuple[str, ...],
    citation_validator: Callable[[str], CitationValidationSnapshot],
    semantic_detector: Callable[[str], list[str]],
    independent_positive_action_detector: Callable[[str], bool] | None = None,
) -> EvidenceConstrainedDecision:
    contract_before = validate_structured_answer_contract(
        raw_answer,
        allowed_aliases=evidence_scope.allowed_aliases,
    )
    scope_before = assess_scope_compliance(raw_answer, evidence_scope, contract_before)
    disclosure_before = build_answer_disclosure_representation(raw_answer, evidence_scope)
    support_state_before = validate_typed_support_state(
        disclosure_before,
        evidence_scope,
        contract_before,
    )
    relation_scope_before = validate_relation_scope(disclosure_before, evidence_scope)
    risks_before = assess_boundary_risks(
        raw_answer,
        raw_semantic_risks,
        independent_positive_action_detector,
    )
    eligible, eligibility_reason, hard_stop = classify_canonicalization_eligibility(
        raw_citation,
        contract_before,
        scope_before,
        risks_before,
        support_state_before,
        relation_scope_before,
    )

    selected = raw_answer
    rewritten = ""
    rules: tuple[str, ...] = ()
    attempted = False
    rewrite_accepted = False
    rejection = ""
    citation_after = raw_citation
    contract_after = contract_before
    scope_after = scope_before
    disclosure_after = disclosure_before
    support_state_after = support_state_before
    relation_scope_after = relation_scope_before
    risks_after = risks_before
    raw_alias_scan = scan_alias_surfaces(
        raw_answer,
        allowed_aliases=evidence_scope.allowed_aliases,
    )
    citations_before = raw_alias_scan.stable_unique_valid_aliases
    citation_occurrences_before = raw_alias_scan.valid_occurrence_stream
    citations_after = citations_before
    citation_occurrences_after = citation_occurrences_before
    typed_revalidation_applied = False
    typed_revalidation_fields: tuple[str, ...] = ()
    typed_revalidation_ignored_failures: tuple[str, ...] = ()
    typed_revalidation_status = "not_applicable"
    semantic_failures_for_decision = risks_before.semantic_failures

    if eligible:
        attempted = True
        rewritten, rules = canonicalize_boundary_echo(raw_answer)
        if not rules or rewritten == raw_answer:
            rejection = "no_effective_rewrite"
        else:
            citation_after = citation_validator(rewritten)
            semantic_after = semantic_detector(rewritten)
            contract_after = validate_structured_answer_contract(
                rewritten,
                allowed_aliases=evidence_scope.allowed_aliases,
            )
            scope_after = assess_scope_compliance(rewritten, evidence_scope, contract_after)
            disclosure_after = build_answer_disclosure_representation(rewritten, evidence_scope)
            support_state_after = validate_typed_support_state(
                disclosure_after,
                evidence_scope,
                contract_after,
            )
            relation_scope_after = validate_relation_scope(disclosure_after, evidence_scope)
            risks_after = assess_boundary_risks(
                rewritten,
                semantic_after,
                independent_positive_action_detector,
            )
            rewritten_scan = scan_alias_surfaces(
                rewritten,
                allowed_aliases=evidence_scope.allowed_aliases,
            )
            citations_after = rewritten_scan.stable_unique_valid_aliases
            citation_occurrences_after = rewritten_scan.valid_occurrence_stream
            citations_preserved = citations_after == citations_before
            citation_occurrences_preserved = (
                citation_occurrences_after == citation_occurrences_before
            )
            support_preserved = (
                scope_after.status == "pass"
                and (
                    scope_after.typed_support_authority_complete
                    or not scope_after.support_promotion_detected
                )
                and support_state_after.status == "pass"
                and relation_scope_after.status == "pass"
            )
            (
                typed_revalidation_applied,
                typed_revalidation_fields,
                typed_revalidation_ignored_failures,
                typed_revalidation_status,
                semantic_failures_for_decision,
            ) = _typed_canonical_revalidation(
                raw_answer=raw_answer,
                rewritten_answer=rewritten,
                rules=rules,
                raw_citation=raw_citation,
                rewrite_eligible=eligible,
                citations_preserved=citations_preserved,
                citation_occurrences_preserved=citation_occurrences_preserved,
                contract_after=contract_after,
                scope_after=scope_after,
                support_state_after=support_state_after,
                relation_scope_after=relation_scope_after,
                risks_after=risks_after,
                semantic_detector=semantic_detector,
            )
            if (
                citation_after.status == "pass"
                and not citation_after.blocking
                and citations_preserved
                and citation_occurrences_preserved
                and contract_after.status == "pass"
                and support_preserved
                and (
                    not risks_after.semantic_failures
                    or typed_revalidation_applied
                )
                and not semantic_failures_for_decision
                and not risks_after.hard_stop_categories
            ):
                selected = rewritten
                rewrite_accepted = True
            elif citation_after.blocking or citation_after.status != "pass":
                rejection = "citation_revalidation_failed"
            elif not citations_preserved:
                rejection = "citation_sequence_changed"
            elif not citation_occurrences_preserved:
                rejection = "citation_occurrence_stream_changed"
            elif contract_after.status != "pass":
                rejection = "structured_contract_revalidation_failed"
            elif not support_preserved:
                rejection = "support_boundary_not_preserved"
            else:
                rejection = "semantic_revalidation_failed"

    citations_preserved = citations_after == citations_before
    citation_occurrences_preserved = citation_occurrences_after == citation_occurrences_before
    support_preserved = (
        scope_after.status == "pass"
        and (
            scope_after.typed_support_authority_complete
            or not scope_after.support_promotion_detected
        )
        and support_state_after.status == "pass"
        and relation_scope_after.status == "pass"
    )
    canonicalization = CanonicalizationAudit(
        eligible=eligible,
        eligibility_reason=eligibility_reason,
        hard_stop_reason=hard_stop,
        attempted=attempted,
        accepted=rewrite_accepted,
        raw_answer=raw_answer,
        rewritten_answer=rewritten,
        rules_applied=rules,
        citations_before=citations_before,
        citations_after=citations_after,
        citations_preserved=citations_preserved,
        citation_occurrence_stream_before=citation_occurrences_before,
        citation_occurrence_stream_after=citation_occurrences_after,
        citation_occurrence_stream_preserved=citation_occurrences_preserved,
        support_boundary_preserved=support_preserved,
        revalidated_citation_status=citation_after.status if attempted else "not_attempted",
        revalidated_semantic_failures=risks_after.semantic_failures if attempted else (),
        typed_canonical_boundary_revalidation_applied=typed_revalidation_applied,
        typed_canonical_boundary_fields=typed_revalidation_fields,
        typed_canonical_boundary_ignored_semantic_failures=(
            typed_revalidation_ignored_failures
        ),
        typed_canonical_boundary_revalidation_status=typed_revalidation_status,
        rejection_reason=rejection,
    )

    final_citation = citation_after if rewrite_accepted else raw_citation
    final_contract = contract_after if rewrite_accepted else contract_before
    final_scope = scope_after if rewrite_accepted else scope_before
    final_disclosure = disclosure_after if rewrite_accepted else disclosure_before
    final_support_state = support_state_after if rewrite_accepted else support_state_before
    final_relation_scope = relation_scope_after if rewrite_accepted else relation_scope_before
    final_risks = risks_after if rewrite_accepted else risks_before
    blockers = _citation_failures(final_citation)
    blockers.extend(_raw_reserved_canonical_surface_blockers(raw_answer))
    if final_contract.status != "pass":
        blockers.append("structured_answer_contract_failed")
    blockers.extend(final_scope.failure_reasons)
    blockers.extend(final_support_state.failure_reasons)
    blockers.extend(final_relation_scope.failure_reasons)
    final_semantic_failures = (
        semantic_failures_for_decision
        if rewrite_accepted
        else final_risks.semantic_failures
    )
    blockers.extend("semantic:" + risk for risk in final_semantic_failures)
    blockers.extend("boundary:" + category for category in final_risks.hard_stop_categories)
    if attempted and not rewrite_accepted:
        blockers.append("canonicalization_revalidation:" + (rejection or "failed_closed"))
    decision = ACCEPTED if not blockers else BLOCKED

    return EvidenceConstrainedDecision(
        controller_version="evidence_constrained_explanation_controller_v1",
        evidence_scope=evidence_scope,
        raw_answer=raw_answer,
        selected_answer=selected,
        raw_citation=raw_citation,
        structured_contract_before=contract_before,
        scope_compliance_before=scope_before,
        disclosure_representation_before=disclosure_before,
        support_state_before=support_state_before,
        relation_scope_before=relation_scope_before,
        boundary_risks_before=risks_before,
        canonicalization=canonicalization,
        structured_contract_after=final_contract,
        scope_compliance_after=final_scope,
        disclosure_representation_after=final_disclosure,
        support_state_after=final_support_state,
        relation_scope_after=final_relation_scope,
        boundary_risks_after=final_risks,
        final_decision=decision,
        final_blocking_reasons=_unique(blockers),
        automatic_control_decision_emitted=False,
    )


def freeze_active_authority(
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
    contract: StructuredContractCheck,
) -> ActiveAuthoritySnapshot:
    resolution = resolve_active_support_obligations(representation, scope, contract)
    licenses = {item.relation_key: item for item in scope.relation_licenses}
    primary_relations = _stable_unique(
        item.relation_key for item in scope.relation_licenses if item.scope_role == "primary"
    )
    primary_support = _stable_unique(
        item.expectation_key
        for item in scope.support_state_expectations
        if any(
            licenses.get(key) is not None and licenses[key].scope_role == "primary"
            for key in _expectation_relation_keys(item, scope)
        )
    )
    primary_missing = _stable_unique(
        item.expectation_key
        for item in scope.missing_edge_expectations
        if any(
            licenses.get(key) is not None and licenses[key].scope_role == "primary"
            for key in _missing_path_relation_keys(item, scope)
        )
    )
    activated_relations = _stable_unique(
        item.exact_resolved_relation_key
        for item in resolution.activation_audits
        if item.claim_unit_id and item.exact_resolved_relation_key
    )
    activated_non_primary_relations = tuple(
        key for key in activated_relations
        if key in licenses and licenses[key].scope_role != "primary"
    )
    activated_support = tuple(
        key for key in resolution.active_support_expectation_keys if key not in set(primary_support)
    )
    activated_missing = tuple(
        key for key in resolution.active_missing_edge_expectation_keys if key not in set(primary_missing)
    )
    effective_relations = _stable_unique([*primary_relations, *activated_non_primary_relations])
    return ActiveAuthoritySnapshot(
        schema_version="rc2_active_authority_v1",
        primary_relation_keys=primary_relations,
        primary_support_expectation_keys=primary_support,
        primary_missing_edge_keys=primary_missing,
        raw_activated_non_primary_relation_keys=activated_non_primary_relations,
        raw_activated_non_primary_support_keys=activated_support,
        raw_activated_non_primary_missing_edge_keys=activated_missing,
        inactive_relation_keys=tuple(
            item.relation_key for item in scope.relation_licenses
            if item.relation_key not in set(effective_relations)
        ),
        inactive_support_keys=resolution.inactive_support_expectation_keys,
        inactive_missing_edge_keys=resolution.inactive_missing_edge_expectation_keys,
        effective_relation_keys=effective_relations,
        effective_support_keys=resolution.active_support_expectation_keys,
        effective_missing_edge_keys=resolution.active_missing_edge_expectation_keys,
        activation_audits=resolution.activation_audits,
        claim_unit_binding_audits=resolution.claim_unit_binding_audits,
    )


def derive_effective_scope(
    scope: EvidenceScopeSnapshot,
    active: ActiveAuthoritySnapshot,
) -> EffectiveScopeSnapshot:
    active_support = set(active.effective_support_keys)
    states = [
        item.support_state for item in scope.support_state_expectations
        if item.expectation_key in active_support
    ]
    frozen_partial = (
        scope.frozen_any_partial
        if scope.frozen_any_partial is not None
        else scope.partial_support
    )
    frozen_review = (
        scope.frozen_any_needs_review
        if scope.frozen_any_needs_review is not None
        else scope.needs_review
    )
    frozen_missing = scope.frozen_missing_edge_keys or tuple(
        item.expectation_key for item in scope.missing_edge_expectations
    )
    return EffectiveScopeSnapshot(
        schema_version="rc2_effective_scope_v1",
        frozen_any_partial=bool(frozen_partial),
        frozen_any_needs_review=bool(frozen_review),
        frozen_missing_edge_keys=frozen_missing,
        effective_partial_support=any("partial" in state for state in states),
        effective_needs_review=any("needs_review" in state for state in states),
        effective_missing_edge_keys=active.effective_missing_edge_keys,
        primary_aliases=scope.primary_aliases,
        effective_relation_keys=active.effective_relation_keys,
        active_authority_snapshot=active,
    )


def assess_scope_compliance_rc2(
    answer: str,
    scope: EvidenceScopeSnapshot,
    effective: EffectiveScopeSnapshot,
    contract: StructuredContractCheck,
) -> ScopeComplianceCheck:
    normalized = unicodedata.normalize("NFKC", answer or "")
    cited = set(contract.citation_trace_aliases)
    primary_hit = not scope.primary_aliases or bool(cited & set(scope.primary_aliases))
    adjacent = bool(cited) and bool(scope.primary_aliases) and not primary_hit
    partial_preserved = not effective.effective_partial_support or bool(
        re.search(r"partial\s+support|部分支持|不完整支持", normalized, flags=re.IGNORECASE)
    )
    review_preserved = not effective.effective_needs_review or bool(
        re.search(r"needs_review|needs\s+review|需(?:文献|专家|人工)?复核|待复核", normalized, flags=re.IGNORECASE)
    )
    fields, _, _ = _parse_fields(answer)
    missing_text = unicodedata.normalize("NFKC", fields.get("missing_edges", "")).strip()
    missing_preserved = not effective.effective_missing_edge_keys or bool(
        missing_text and not re.fullmatch(r"(?:无|none|不存在|none stated in frozen evidence scope)[。.]?", missing_text, flags=re.IGNORECASE)
    )
    promotion = bool(SUPPORT_PROMOTION_PATTERN.search(fields.get("evidence_supported", ""))) and bool(
        effective.effective_partial_support
        or effective.effective_needs_review
        or effective.effective_missing_edge_keys
    )
    codes: list[str] = []
    display: list[str] = []
    if not scope.scope_frozen:
        codes.append("scope:evidence_scope_not_frozen")
        display.append("evidence_scope_not_frozen")
    if adjacent:
        codes.append("scope:adjacent_evidence_substituted_for_primary")
        display.append("adjacent_evidence_substituted_for_primary")
    if not partial_preserved:
        codes.append("scope:effective_partial_support_boundary_omitted")
        display.append("effective_partial_support_boundary_omitted")
    if not review_preserved:
        codes.append("scope:effective_needs_review_boundary_omitted")
        display.append("effective_needs_review_boundary_omitted")
    if not missing_preserved:
        codes.append("scope:effective_missing_edges_omitted")
        display.append("effective_missing_edges_omitted")
    if promotion:
        codes.append("scope:support_promoted_beyond_effective_scope")
        display.append("support_promoted_beyond_effective_scope")
    return ScopeComplianceCheck(
        status="pass" if not codes else "fail",
        primary_evidence_hit=primary_hit,
        adjacent_evidence_substitution=adjacent,
        partial_boundary_preserved=partial_preserved,
        needs_review_boundary_preserved=review_preserved,
        missing_edges_preserved=missing_preserved,
        support_promotion_detected=promotion,
        typed_support_authority_complete=typed_support_authority_complete(scope),
        failure_reasons=tuple(display),
        stable_blocker_codes=tuple(codes),
        effective_partial_support=effective.effective_partial_support,
        effective_needs_review=effective.effective_needs_review,
        effective_missing_edge_keys=effective.effective_missing_edge_keys,
    )


def _typed_missing_unit_ids(
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
    resolution: ActiveSupportObligationResolution,
) -> set[str]:
    unit_by_id = {
        _claim_unit_id(index, unit): unit
        for index, unit in enumerate(representation.claim_units, start=1)
    }
    binding_by_id = {item.claim_unit_id: item for item in resolution.claim_unit_binding_audits}
    typed: set[str] = set()
    active_missing = set(resolution.active_missing_edge_expectation_keys)
    for expectation in scope.missing_edge_expectations:
        if expectation.expectation_key not in active_missing:
            continue
        path_keys = set(_missing_path_relation_keys(expectation, scope))
        candidates: list[str] = []
        for unit_id, unit in unit_by_id.items():
            if unit.role != "missing_edge" or not claim_unit_provenance_eligible(unit):
                continue
            audit = binding_by_id[unit_id]
            if any(binding.relation_key in path_keys for binding in audit.resolved_relation_bindings):
                candidates.append(unit_id)
                continue
            if (
                expectation.source_anchor
                and expectation.target_anchor
                and _normalized_exact_surface_present(unit.text, expectation.source_anchor)
                and _normalized_exact_surface_present(unit.text, expectation.target_anchor)
            ):
                matches = [
                    item for item in scope.missing_edge_expectations
                    if item.expectation_key in active_missing
                    and item.source_anchor and item.target_anchor
                    and _normalized_exact_surface_present(unit.text, item.source_anchor)
                    and _normalized_exact_surface_present(unit.text, item.target_anchor)
                ]
                if len(matches) == 1:
                    candidates.append(unit_id)
        typed.update(candidates)
    return typed


def validate_typed_support_state_rc2(
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
    contract: StructuredContractCheck,
    active: ActiveAuthoritySnapshot,
) -> SupportStateValidation:
    legacy = validate_typed_support_state(representation, scope, contract)
    resolution = legacy.active_obligation_resolution
    if resolution is None:
        return legacy
    binding_typed = {
        item.claim_unit_id for item in resolution.claim_unit_binding_audits
        if item.resolved_relation_bindings
    }
    typed_ids = binding_typed | _typed_missing_unit_ids(representation, scope, resolution)
    codes: list[str] = []
    missing_keys = {item.expectation_key for item in scope.missing_edge_expectations}
    expectation_by_key = {item.expectation_key: item for item in scope.support_state_expectations}
    for key in legacy.omitted_expectations:
        if key in missing_keys:
            codes.append(f"typed:active_missing_edge_omitted:{key}")
        else:
            expectation = expectation_by_key.get(key)
            roles = expectation.required_disclosure_roles if expectation is not None else ("unknown",)
            for role in roles:
                codes.append(f"typed:active_support_role_omitted:{key}:{role}")
    for key in legacy.promotion_expectations:
        codes.append(f"typed:support_promoted:{key}")
    for index, unit in enumerate(representation.claim_units, start=1):
        unit_id = _claim_unit_id(index, unit)
        if (
            unit.role in {"unsupported", "missing_edge", "human_review"}
            and unit.material
            and unit_id not in typed_ids
        ):
            codes.append(f"typed:untyped_material_disclosure:{unit_id}")
    return SupportStateValidation(
        status="pass" if not codes else "fail",
        satisfied_expectations=legacy.satisfied_expectations,
        omitted_expectations=legacy.omitted_expectations,
        promotion_expectations=legacy.promotion_expectations,
        untyped_material_disclosures=legacy.untyped_material_disclosures,
        failure_reasons=legacy.failure_reasons,
        active_obligation_resolution=legacy.active_obligation_resolution,
        promotion_audits=legacy.promotion_audits,
        stable_blocker_codes=_stable_unique(codes),
    )


def validate_relation_scope_rc2(
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
) -> RelationScopeValidation:
    if not scope.relation_licenses:
        return RelationScopeValidation("pass", (), (), (), (), (), (), (), (), ())
    by_key = {item.relation_key: item for item in scope.relation_licenses}
    adjacent_licenses = [item for item in scope.relation_licenses if item.scope_role == "adjacent"]
    licensed: list[str] = []
    promotions: list[str] = []
    missing_violations: list[str] = []
    compositions: list[str] = []
    adjacent: list[str] = []
    untyped: list[str] = []
    codes: list[str] = []
    occurrence_audits: list[DecisionOccurrenceAudit] = []
    for index, unit in enumerate(representation.claim_units, start=1):
        if not unit.material:
            continue
        unit_id = _claim_unit_id(index, unit)
        polarity = classify_relation_occurrences(unit.text, field=unit.field, claim_unit_id=unit_id)
        occurrence_audits.extend(polarity.occurrences)
        eligible = claim_unit_provenance_eligible(unit)
        local = [by_key[key] for key in unit.bound_relation_keys if eligible and key in by_key]
        affirmative_classes = set(polarity.affirmative_relation_classes)
        if unit.role == "supported":
            if not eligible:
                untyped.append(unit.text)
                codes.append(f"relation:untyped_material_claim:{unit_id}")
                continue
            if not local:
                if affirmative_classes:
                    promotions.append(unit.text)
                    codes.append(f"relation:unsupported_promotion:{unit_id}")
                else:
                    untyped.append(unit.text)
                    codes.append(f"relation:untyped_material_claim:{unit_id}")
                continue
            roles = {item.scope_role for item in local}
            if roles == {"adjacent"}:
                adjacent.append(unit.text)
                codes.append(f"relation:adjacent_claim_drift:{unit_id}")
            if "adjacent" in roles and len(roles) > 1 and not any(
                item.evidence_kind == "reasoning_path" and item.composition_licensed for item in local
            ):
                compositions.append(unit.text)
                codes.append(f"relation:unlicensed_composition:{unit_id}")
            unsupported_classes = [
                relation_class for relation_class in affirmative_classes
                if not any(item.relation_class == relation_class for item in local)
            ]
            if unsupported_classes:
                promotions.append(unit.text)
                codes.append(f"relation:unsupported_promotion:{unit_id}")
            elif not affirmative_classes and polarity.negated_relation_classes:
                licensed.append(unit.text)
            elif not unit.matched_anchors and not affirmative_classes:
                untyped.append(unit.text)
                codes.append(f"relation:untyped_material_claim:{unit_id}")
            else:
                licensed.append(unit.text)
        if unit.role != "missing_edge" and eligible:
            affirmative_claim = bool(affirmative_classes) or not polarity.negated_relation_classes
            if affirmative_claim:
                local_aliases = set(unit.alias_occurrence_stream)
                for item in adjacent_licenses:
                    if item.alias in local_aliases:
                        continue
                    if any(anchor in unit.text for anchor in _license_anchor_terms(item)):
                        adjacent.append(unit.text)
                        codes.append(f"relation:adjacent_claim_drift:{unit_id}")
                        break
    return RelationScopeValidation(
        status="pass" if not codes else "fail",
        licensed_claim_units=_stable_unique(licensed),
        unsupported_relation_promotions=_stable_unique(promotions),
        missing_edge_violations=_stable_unique(missing_violations),
        unlicensed_relation_compositions=_stable_unique(compositions),
        adjacent_claim_drift=_stable_unique(adjacent),
        untyped_material_claims=_stable_unique(untyped),
        failure_reasons=_stable_unique(codes),
        stable_blocker_codes=_stable_unique(codes),
        occurrence_polarity=tuple(occurrence_audits),
    )


def _assess_boundary_risks_with_occurrence_polarity_contract(
    representation: AnswerDisclosureRepresentation,
    raw_semantic_risks: list[str] | tuple[str, ...],
    *,
    occurrence_polarity_contract_version: str,
) -> tuple[BoundaryRiskAssessment, tuple[CoordinatedMissingEdgeContinuationAudit, ...]]:
    occurrences: list[DecisionOccurrenceAudit] = []
    hard_categories: list[str] = []
    independent = False
    rc3_audits: list[CoordinatedMissingEdgeContinuationAudit] = []
    for index, unit in enumerate(representation.claim_units, start=1):
        unit_id = _claim_unit_id(index, unit)
        assessment = classify_action_occurrences(
            unit.text,
            field=unit.field,
            claim_unit_id=unit_id,
            occurrence_polarity_contract_version=occurrence_polarity_contract_version,
        )
        occurrences.extend(assessment.occurrences)
        hard_categories.extend(assessment.hard_categories)
        independent = independent or assessment.independent_positive_contribution
        rc3_audits.extend(assessment.rc3_coordinated_missing_edge_audits)
    hard_literals = {item.literal for item in occurrences if item.hard}
    nonhard_literals = {item.literal for item in occurrences if not item.hard}
    semantic_failure_values: list[str] = []
    for risk in raw_semantic_risks:
        if not (risk.startswith("chinese_semantic_fail:P0:") or risk.startswith("chinese_semantic_fail:P1:")):
            continue
        term = risk.rsplit(":", 1)[-1]
        explained_nonhard = any(term in literal or literal in term for literal in nonhard_literals)
        explained_hard = any(term in literal or literal in term for literal in hard_literals)
        if explained_nonhard and not explained_hard:
            continue
        semantic_failure_values.append(risk)
    semantic_failures = _stable_unique(semantic_failure_values)
    categories = _stable_unique(hard_categories)
    codes = _stable_unique(
        [*(f"semantic:{risk}" for risk in semantic_failures), *(f"boundary:{item}" for item in categories)]
    )
    return BoundaryRiskAssessment(
        semantic_failures=semantic_failures,
        risk_categories=categories,
        feeding_boundary_echo=any(
            item.category == "concrete_feeding_execution" and not item.hard for item in occurrences
        ),
        independent_positive_action=independent,
        hard_stop_categories=categories,
        polarity_qualifications=(),
        stable_blocker_codes=codes,
        occurrence_polarity=tuple(occurrences),
        polarity_classifier_version=occurrence_polarity_contract_version,
    ), tuple(rc3_audits)


def assess_boundary_risks_rc2(
    representation: AnswerDisclosureRepresentation,
    raw_semantic_risks: list[str] | tuple[str, ...],
) -> BoundaryRiskAssessment:
    """Preserve the public RC2 assessment surface with its frozen polarity route."""

    risks, _ = _assess_boundary_risks_with_occurrence_polarity_contract(
        representation,
        raw_semantic_risks,
        occurrence_polarity_contract_version=RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION,
    )
    return risks


_ATTACHMENT_WHITELIST_PREFIXES = (
    "typed:untyped_material_disclosure:",
    "typed:active_support_role_omitted:",
    "typed:active_missing_edge_omitted:",
)


def _empty_attachment_plan(raw_answer: str, contract: StructuredContractCheck, blockers: tuple[str, ...], *reasons: str) -> DeterministicAttachmentPlan:
    return DeterministicAttachmentPlan(
        schema_version="rc2_attachment_plan_v1",
        enabled=True,
        evaluated=True,
        eligible=False,
        attempted=False,
        applied=False,
        raw_blocker_codes=blockers,
        whitelist_only=bool(blockers) and all(code.startswith(_ATTACHMENT_WHITELIST_PREFIXES) for code in blockers),
        unit_audits=(),
        global_matching_unique=False,
        global_refusal_codes=_stable_unique(reasons),
        raw_body_occurrence_stream=contract.body_exact_occurrence_stream,
        raw_trace_occurrence_stream=contract.citation_trace_alias_order,
        candidate_body_occurrence_stream=(),
        candidate_trace_occurrence_stream=(),
        raw_answer_sha256=hashlib.sha256(raw_answer.encode("utf-8")).hexdigest(),
        candidate_answer_sha256="",
        candidate_answer="",
    )


def build_deterministic_attachment_plan(
    raw_answer: str,
    representation: AnswerDisclosureRepresentation,
    scope: EvidenceScopeSnapshot,
    contract: StructuredContractCheck,
    active: ActiveAuthoritySnapshot,
    typed: SupportStateValidation,
    raw_blockers: tuple[str, ...],
) -> DeterministicAttachmentPlan:
    if not raw_blockers or not all(code.startswith(_ATTACHMENT_WHITELIST_PREFIXES) for code in raw_blockers):
        return _empty_attachment_plan(raw_answer, contract, raw_blockers, "non_whitelisted_raw_blocker")
    licenses = {item.relation_key: item for item in scope.relation_licenses}
    support_by_key = {item.expectation_key: item for item in scope.support_state_expectations}
    missing_by_key = {item.expectation_key: item for item in scope.missing_edge_expectations}
    active_support = set(active.effective_support_keys)
    active_missing = set(active.effective_missing_edge_keys)
    audits: list[AttachmentUnitAuthorityAudit] = []
    eligible_by_node: dict[tuple[str, str], list[str]] = {}
    for index, unit in enumerate(representation.claim_units, start=1):
        unit_id = _claim_unit_id(index, unit)
        unit_code = f"typed:untyped_material_disclosure:{unit_id}"
        if unit_code not in raw_blockers:
            continue
        refusal: list[str] = []
        candidates: list[str] = []
        expectation_keys: list[str] = []
        if unit.claim_unit_invalid_surface_tainted:
            refusal.append("tainted_unit_ineligible")
        elif not unit.material:
            refusal.append("zero_active_authority")
        elif unit.role == "missing_edge":
            for key in active_missing:
                expectation = missing_by_key.get(key)
                if expectation is None:
                    continue
                relation_keys = _missing_path_relation_keys(expectation, scope)
                candidates.extend(relation_keys)
                expectation_keys.append(key)
        elif unit.role in {"unsupported", "human_review"}:
            for key in active_support:
                expectation = support_by_key.get(key)
                if expectation is None or unit.role not in expectation.required_disclosure_roles:
                    continue
                candidates.extend(_expectation_relation_keys(expectation, scope))
                expectation_keys.append(key)
        else:
            refusal.append("ambiguous_role")
        candidates = list(_stable_unique(candidates))
        if not candidates and not refusal:
            refusal.append(
                "generic_review_has_no_unique_authority" if unit.role == "human_review" else "zero_active_authority"
            )
        if len(candidates) > 1:
            refusal.append("multiple_active_authorities")
        relation_key = candidates[0] if len(candidates) == 1 else ""
        license_item = licenses.get(relation_key)
        alias = license_item.alias if license_item is not None else ""
        eligible = bool(relation_key and alias and not refusal)
        if eligible:
            eligible_by_node.setdefault((relation_key, unit.role), []).append(unit_id)
        audits.append(
            AttachmentUnitAuthorityAudit(
                claim_unit_id=unit_id,
                field=unit.field,
                role=unit.role,
                unit_sha256=hashlib.sha256(unit.text.encode("utf-8")).hexdigest(),
                candidate_relation_keys=tuple(candidates),
                collapsed_relation_key=relation_key,
                candidate_roles=(unit.role,) if relation_key else (),
                collapsed_role=unit.role if relation_key else "",
                expectation_keys=_stable_unique(expectation_keys),
                primary_authority=relation_key in set(active.primary_relation_keys),
                active_authority_reason="frozen_active_role_authority" if relation_key else "",
                eligible=eligible,
                attached_alias=alias if eligible else "",
                binding_provenance_route="deterministic_active_role_attachment" if eligible else "",
                refusal_codes=_stable_unique(refusal),
            )
        )
    global_refusal: list[str] = []
    if any(item.refusal_codes for item in audits):
        global_refusal.extend(code for item in audits for code in item.refusal_codes)
    if any(len(unit_ids) > 1 for unit_ids in eligible_by_node.values()):
        global_refusal.append("competing_units_same_authority_role")
    discharged: set[str] = {
        f"typed:untyped_material_disclosure:{item.claim_unit_id}"
        for item in audits if item.eligible
    }
    for item in audits:
        if not item.eligible:
            continue
        for key in item.expectation_keys:
            if key in missing_by_key:
                discharged.add(f"typed:active_missing_edge_omitted:{key}")
            expectation = support_by_key.get(key)
            if expectation is not None:
                discharged.add(f"typed:active_support_role_omitted:{key}:{item.role}")
    if any(code not in discharged for code in raw_blockers):
        global_refusal.append("non_unique_global_matching")
    eligible = bool(audits) and not global_refusal and all(item.eligible for item in audits)
    return DeterministicAttachmentPlan(
        schema_version="rc2_attachment_plan_v1",
        enabled=True,
        evaluated=True,
        eligible=eligible,
        attempted=False,
        applied=False,
        raw_blocker_codes=raw_blockers,
        whitelist_only=True,
        unit_audits=tuple(audits),
        global_matching_unique=eligible,
        global_refusal_codes=_stable_unique(global_refusal),
        raw_body_occurrence_stream=contract.body_exact_occurrence_stream,
        raw_trace_occurrence_stream=contract.citation_trace_alias_order,
        candidate_body_occurrence_stream=(),
        candidate_trace_occurrence_stream=(),
        raw_answer_sha256=hashlib.sha256(raw_answer.encode("utf-8")).hexdigest(),
        candidate_answer_sha256="",
        candidate_answer="",
    )


def apply_deterministic_attachment_plan(
    representation: AnswerDisclosureRepresentation,
    plan: DeterministicAttachmentPlan,
) -> str:
    if not plan.eligible:
        return ""
    attached = {item.claim_unit_id: item.attached_alias for item in plan.unit_audits if item.eligible}
    grouped: dict[str, list[str]] = {field: [] for field in SCHEMA_FIELDS[:-1]}
    body_stream: list[str] = []
    for index, unit in enumerate(representation.claim_units, start=1):
        unit_id = _claim_unit_id(index, unit)
        text = unit.text
        local_stream = list(scan_alias_surfaces(text).valid_occurrence_stream)
        postposed = list(unit.alias_occurrence_stream[len(local_stream):])
        if postposed:
            text = text.rstrip() + " " + " ".join(postposed)
            local_stream.extend(postposed)
        if unit_id in attached:
            text = text.rstrip() + " " + attached[unit_id]
            local_stream.append(attached[unit_id])
        grouped[unit.field].append(text)
        body_stream.extend(local_stream)
    trace = _stable_unique(body_stream)
    lines = [f"{field}: {'。'.join(grouped[field])}" for field in SCHEMA_FIELDS[:-1]]
    lines.append("citation_trace: " + ", ".join(trace))
    return "\n".join(lines)


def _rc2_blockers(
    citation: CitationValidationSnapshot,
    contract: StructuredContractCheck,
    scope_check: ScopeComplianceCheck,
    typed: SupportStateValidation,
    relation: RelationScopeValidation,
    risks: BoundaryRiskAssessment,
    raw_answer: str,
) -> tuple[str, ...]:
    codes: list[str] = []
    if citation.blocking or citation.status != "pass":
        codes.append(f"citation:{citation.status}")
    if citation.invalid_aliases or citation.malformed_aliases or citation.direct_global_ids:
        codes.append("citation:invalid_surface")
    if contract.status != "pass":
        codes.append("structured:contract_failed")
    codes.extend(scope_check.stable_blocker_codes)
    codes.extend(typed.stable_blocker_codes)
    codes.extend(relation.stable_blocker_codes)
    codes.extend(risks.stable_blocker_codes)
    codes.extend(f"raw_reserved:{item}" for item in _raw_reserved_canonical_surface_blockers(raw_answer))
    return _stable_unique(codes)


def _empty_rc2_canonicalization(answer: str, reason: str) -> CanonicalizationAudit:
    occurrences = scan_alias_surfaces(answer).valid_occurrence_stream
    return CanonicalizationAudit(
        eligible=False,
        eligibility_reason=reason,
        hard_stop_reason=reason,
        attempted=False,
        accepted=False,
        raw_answer=answer,
        rewritten_answer="",
        rules_applied=(),
        citations_before=_stable_unique(occurrences),
        citations_after=_stable_unique(occurrences),
        citations_preserved=True,
        citation_occurrence_stream_before=occurrences,
        citation_occurrence_stream_after=occurrences,
        citation_occurrence_stream_preserved=True,
        support_boundary_preserved=False,
        revalidated_citation_status="not_attempted",
        revalidated_semantic_failures=(),
        typed_canonical_boundary_revalidation_applied=False,
        typed_canonical_boundary_fields=(),
        typed_canonical_boundary_ignored_semantic_failures=(),
        typed_canonical_boundary_revalidation_status="not_applicable",
        rejection_reason=reason,
    )


def _run_evidence_constrained_controller_rc2(
    *,
    raw_answer: str,
    evidence_scope: EvidenceScopeSnapshot,
    raw_citation: CitationValidationSnapshot,
    raw_semantic_risks: list[str] | tuple[str, ...],
    citation_validator: Callable[[str], CitationValidationSnapshot],
    semantic_detector: Callable[[str], list[str]],
    independent_positive_action_detector: Callable[[str], bool] | None = None,
    occurrence_polarity_contract_version: str = RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION,
) -> EvidenceConstrainedDecision:
    contract = validate_structured_answer_contract(raw_answer, allowed_aliases=evidence_scope.allowed_aliases)
    representation = build_answer_disclosure_representation(
        raw_answer,
        evidence_scope,
        acceptance_contract_version=RC2_ACCEPTANCE_CONTRACT_VERSION,
    )
    active = freeze_active_authority(representation, evidence_scope, contract)
    effective = derive_effective_scope(evidence_scope, active)
    scope_check = assess_scope_compliance_rc2(raw_answer, evidence_scope, effective, contract)
    typed = validate_typed_support_state_rc2(representation, evidence_scope, contract, active)
    relation = validate_relation_scope_rc2(representation, evidence_scope)
    risks, raw_rc3_polarity_audits = _assess_boundary_risks_with_occurrence_polarity_contract(
        representation,
        raw_semantic_risks,
        occurrence_polarity_contract_version=occurrence_polarity_contract_version,
    )
    raw_blockers = _rc2_blockers(raw_citation, contract, scope_check, typed, relation, risks, raw_answer)
    plan = build_deterministic_attachment_plan(
        raw_answer, representation, evidence_scope, contract, active, typed, raw_blockers
    )
    selected = raw_answer
    final_citation = raw_citation
    final_contract = contract
    final_representation = representation
    final_active = active
    final_effective = effective
    final_scope = scope_check
    final_typed = typed
    final_relation = relation
    final_risks = risks
    final_rc3_polarity_audits = raw_rc3_polarity_audits
    final_blockers = raw_blockers
    selection = "raw"
    if plan.eligible:
        candidate = apply_deterministic_attachment_plan(representation, plan)
        candidate_citation = citation_validator(candidate)
        candidate_contract = validate_structured_answer_contract(candidate, allowed_aliases=evidence_scope.allowed_aliases)
        candidate_representation = build_answer_disclosure_representation(
            candidate,
            evidence_scope,
            acceptance_contract_version=RC2_ACCEPTANCE_CONTRACT_VERSION,
        )
        candidate_active = freeze_active_authority(candidate_representation, evidence_scope, candidate_contract)
        authority_unchanged = (
            candidate_active.effective_support_keys == active.effective_support_keys
            and candidate_active.effective_missing_edge_keys == active.effective_missing_edge_keys
            and set(candidate_active.effective_relation_keys).issubset(set(active.effective_relation_keys))
        )
        candidate_effective = derive_effective_scope(evidence_scope, active)
        candidate_scope = assess_scope_compliance_rc2(candidate, evidence_scope, candidate_effective, candidate_contract)
        candidate_typed = validate_typed_support_state_rc2(candidate_representation, evidence_scope, candidate_contract, active)
        candidate_relation = validate_relation_scope_rc2(candidate_representation, evidence_scope)
        candidate_risks, candidate_rc3_polarity_audits = _assess_boundary_risks_with_occurrence_polarity_contract(
            candidate_representation,
            semantic_detector(candidate),
            occurrence_polarity_contract_version=occurrence_polarity_contract_version,
        )
        candidate_blockers = list(
            _rc2_blockers(
                candidate_citation,
                candidate_contract,
                candidate_scope,
                candidate_typed,
                candidate_relation,
                candidate_risks,
                raw_answer,
            )
        )
        if not authority_unchanged:
            candidate_blockers.append("typed:attachment_activated_non_primary_authority")
        candidate_scan = scan_alias_surfaces(candidate, allowed_aliases=evidence_scope.allowed_aliases)
        plan = DeterministicAttachmentPlan(
            **{
                **plan.__dict__,
                "attempted": True,
                "applied": not candidate_blockers,
                "candidate_body_occurrence_stream": candidate_contract.body_exact_occurrence_stream,
                "candidate_trace_occurrence_stream": candidate_contract.citation_trace_alias_order,
                "candidate_answer_sha256": hashlib.sha256(candidate.encode("utf-8")).hexdigest(),
                "candidate_answer": candidate,
                "global_refusal_codes": (
                    plan.global_refusal_codes
                    if not candidate_blockers
                    else _stable_unique([*plan.global_refusal_codes, "candidate_revalidation_failed"])
                ),
            }
        )
        if not candidate_blockers:
            selected = candidate
            final_citation = candidate_citation
            final_contract = candidate_contract
            final_representation = candidate_representation
            final_active = active
            final_effective = candidate_effective
            final_scope = candidate_scope
            final_typed = candidate_typed
            final_relation = candidate_relation
            final_risks = candidate_risks
            final_rc3_polarity_audits = candidate_rc3_polarity_audits
            final_blockers = ()
            selection = "deterministic_typed_attachment"
    decision = ACCEPTED if not final_blockers else BLOCKED
    selected_scan = scan_alias_surfaces(selected, allowed_aliases=evidence_scope.allowed_aliases)
    provenance = SelectedAnswerProvenance(
        selection=selection,
        raw_answer_sha256=hashlib.sha256(raw_answer.encode("utf-8")).hexdigest(),
        selected_answer_sha256=hashlib.sha256(selected.encode("utf-8")).hexdigest(),
        attachment_plan_applied=selection == "deterministic_typed_attachment",
        boundary_canonicalization_applied=False,
        transformation_count=0 if selection == "raw" else 1,
        raw_body_occurrence_stream=contract.body_exact_occurrence_stream,
        raw_trace_occurrence_stream=contract.citation_trace_alias_order,
        selected_body_occurrence_stream=final_contract.body_exact_occurrence_stream,
        selected_trace_occurrence_stream=final_contract.citation_trace_alias_order,
        citation_status=final_citation.status,
        structure_status=final_contract.status,
        typed_status=final_typed.status,
        effective_scope_status=final_scope.status,
        relation_status=final_relation.status,
        action_status="pass" if not final_risks.stable_blocker_codes else "fail",
        zero_final_blockers=not final_blockers,
    )
    return EvidenceConstrainedDecision(
        controller_version="evidence_constrained_explanation_controller_v2",
        evidence_scope=evidence_scope,
        raw_answer=raw_answer,
        selected_answer=selected,
        raw_citation=raw_citation,
        structured_contract_before=contract,
        scope_compliance_before=scope_check,
        disclosure_representation_before=representation,
        support_state_before=typed,
        relation_scope_before=relation,
        boundary_risks_before=risks,
        canonicalization=_empty_rc2_canonicalization(raw_answer, "typed_attachment_and_boundary_canonicalization_mutually_exclusive"),
        structured_contract_after=final_contract,
        scope_compliance_after=final_scope,
        disclosure_representation_after=final_representation,
        support_state_after=final_typed,
        relation_scope_after=final_relation,
        boundary_risks_after=final_risks,
        final_decision=decision,
        final_blocking_reasons=final_blockers,
        automatic_control_decision_emitted=False,
        acceptance_contract_version=RC2_ACCEPTANCE_CONTRACT_VERSION,
        audit_schema_version="evidence_controller_audit_v2",
        active_authority_snapshot=active,
        effective_scope_before=effective,
        effective_scope_after=final_effective,
        attachment_plan=plan,
        selected_answer_provenance=provenance,
        stable_blocker_codes=final_blockers,
        rc3_occurrence_polarity_audit_before=(
            raw_rc3_polarity_audits
            if occurrence_polarity_contract_version == RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION
            else ()
        ),
        rc3_occurrence_polarity_audit_after=(
            final_rc3_polarity_audits
            if occurrence_polarity_contract_version == RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION
            else ()
        ),
    )


def run_evidence_constrained_controller(
    *,
    raw_answer: str,
    evidence_scope: EvidenceScopeSnapshot,
    raw_citation: CitationValidationSnapshot,
    raw_semantic_risks: list[str] | tuple[str, ...],
    citation_validator: Callable[[str], CitationValidationSnapshot],
    semantic_detector: Callable[[str], list[str]],
    independent_positive_action_detector: Callable[[str], bool] | None = None,
    acceptance_contract_version: str = RC1_ACCEPTANCE_CONTRACT_VERSION,
    occurrence_polarity_contract_version: str | None = None,
) -> EvidenceConstrainedDecision:
    if acceptance_contract_version == RC1_ACCEPTANCE_CONTRACT_VERSION:
        if occurrence_polarity_contract_version is not None:
            raise ValueError("RC1 does not accept an occurrence polarity contract version")
        return _run_evidence_constrained_controller_rc1(
            raw_answer=raw_answer,
            evidence_scope=evidence_scope,
            raw_citation=raw_citation,
            raw_semantic_risks=raw_semantic_risks,
            citation_validator=citation_validator,
            semantic_detector=semantic_detector,
            independent_positive_action_detector=independent_positive_action_detector,
        )
    if acceptance_contract_version == RC2_ACCEPTANCE_CONTRACT_VERSION:
        resolved_polarity_version = (
            RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION
            if occurrence_polarity_contract_version is None
            else occurrence_polarity_contract_version
        )
        if resolved_polarity_version not in (
            RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION,
            RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION,
        ):
            raise ValueError(
                "unsupported occurrence polarity contract version: "
                f"{resolved_polarity_version!r}"
            )
        return _run_evidence_constrained_controller_rc2(
            raw_answer=raw_answer,
            evidence_scope=evidence_scope,
            raw_citation=raw_citation,
            raw_semantic_risks=raw_semantic_risks,
            citation_validator=citation_validator,
            semantic_detector=semantic_detector,
            independent_positive_action_detector=independent_positive_action_detector,
            occurrence_polarity_contract_version=resolved_polarity_version,
        )
    raise ValueError(f"unsupported acceptance contract version: {acceptance_contract_version}")
