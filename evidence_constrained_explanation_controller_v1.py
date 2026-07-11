#!/usr/bin/env python3
"""Pure evidence/citation/boundary controller for auditable explanations.

This module does not retrieve evidence, call a model, or relax citation
validation. Callers supply the frozen post-narrowing scope and the existing
runner's citation and semantic validators.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from enum import Enum
from typing import Callable, Iterable

from semantic_boundary_taxonomy import (
    SemanticCategoryQualification,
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


@dataclass(frozen=True)
class BoundaryRiskAssessment:
    semantic_failures: tuple[str, ...]
    risk_categories: tuple[str, ...]
    feeding_boundary_echo: bool
    independent_positive_action: bool
    hard_stop_categories: tuple[str, ...]
    polarity_qualifications: tuple[SemanticCategoryQualification, ...]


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


def build_answer_disclosure_representation(
    answer: str,
    scope: EvidenceScopeSnapshot,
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
            material = bool(re.search(r"[A-Za-z0-9\u4e00-\u9fff]{2,}", stripped))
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


def run_evidence_constrained_controller(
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
