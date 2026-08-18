#!/usr/bin/env python3
"""Bounded no-API validation for retained citation audit serialization."""

from __future__ import annotations

import json
import re
import sys
from dataclasses import asdict, fields
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import evidence_constrained_explanation_controller_v1 as controller
import run_evidence_constrained_path_tests_v3 as runner
import validate_bounded_final_method_controller_contract_alignment as alignment
from semantic_boundary_taxonomy import (
    SemanticCategoryQualification,
    SemanticOccurrenceQualification,
)


ARTIFACT_DIR = (
    ROOT
    / "results_v3/min_exec_v1/authoritative_citation_audit_serialization_validation"
)
ARTIFACT = ARTIFACT_DIR / "serialized_samples.md"


class ContractMismatch(AssertionError):
    def __init__(self, case_id: str, observed: Any):
        super().__init__(f"{case_id}: {observed!r}")
        self.case_id = case_id
        self.observed = observed


class Recorder:
    def __init__(self) -> None:
        self.results: list[dict[str, str]] = []

    def truth(self, case_id: str, condition: bool, observed: Any = None) -> None:
        if not condition:
            raise ContractMismatch(case_id, observed)
        self.results.append({"case_id": case_id, "status": "PASS"})


def _run_with_authority(
    answer: str,
    scope: controller.EvidenceScopeSnapshot,
) -> tuple[runner.CitationConstraintCheck, controller.EvidenceConstrainedDecision]:
    check = alignment._citation_check(answer, scope.allowed_aliases)
    alias_map, evidence = alignment._alias_fixture(scope.allowed_aliases)

    def validate(candidate: str) -> controller.CitationValidationSnapshot:
        return alignment._method_snapshot(
            runner.evaluate_citation_constraint(
                raw_alias_answer=candidate,
                alias_map=alias_map,
                evidence_check=evidence,
                prompt_global_id_leakage_terms=[],
                require_citation=True,
                evaluate_answer_citations=True,
            )
        )

    semantic = lambda text: runner.detect_chinese_forbidden_semantic_risks(text, [])
    method = controller.run_evidence_constrained_controller(
        raw_answer=answer,
        evidence_scope=scope,
        raw_citation=alignment._method_snapshot(check),
        raw_semantic_risks=semantic(answer),
        citation_validator=validate,
        semantic_detector=semantic,
        independent_positive_action_detector=runner.has_independent_positive_contribution,
    )
    return check, method


def _minimal_result(
    check: runner.CitationConstraintCheck,
    method: controller.EvidenceConstrainedDecision,
) -> runner.EvidenceQuestionResult:
    values = {item.name: None for item in fields(runner.EvidenceQuestionResult)}
    values.update(
        citation_constraint_version=check.citation_constraint_version,
        raw_citation_constraint_audit=check,
        detected_aliases=check.detected_aliases,
        valid_aliases=check.valid_aliases,
        invalid_aliases=check.invalid_aliases,
        malformed_aliases=check.malformed_aliases,
        direct_global_ids_detected=check.direct_global_ids_detected,
        canonical_citations=check.canonical_citations,
        citation_constraint_status=check.citation_constraint_status,
        citation_constraint_blocking=check.citation_constraint_blocking,
        citation_constraint_failure_reasons=check.citation_constraint_failure_reasons,
        method_controller_audit=method,
    )
    return runner.EvidenceQuestionResult(**values)


def _authority_consistent(result: runner.EvidenceQuestionResult) -> bool:
    retained = result.raw_citation_constraint_audit
    raw = result.method_controller_audit.raw_citation
    flattened_consistent = (
        result.citation_constraint_version == retained.citation_constraint_version
        and result.detected_aliases == retained.detected_aliases
        and result.valid_aliases == retained.valid_aliases
        and result.invalid_aliases == retained.invalid_aliases
        and result.malformed_aliases == retained.malformed_aliases
        and result.direct_global_ids_detected == retained.direct_global_ids_detected
        and result.canonical_citations == retained.canonical_citations
        and result.citation_constraint_status == retained.citation_constraint_status
        and result.citation_constraint_blocking == retained.citation_constraint_blocking
        and result.citation_constraint_failure_reasons
        == retained.citation_constraint_failure_reasons
    )
    controller_consistent = (
        raw.status == retained.citation_constraint_status
        and raw.blocking == retained.citation_constraint_blocking
        and raw.valid_aliases == tuple(retained.valid_aliases)
        and raw.invalid_aliases == tuple(retained.invalid_aliases)
        and raw.malformed_aliases == tuple(retained.malformed_aliases)
        and raw.direct_global_ids == tuple(retained.direct_global_ids_detected)
        and raw.failure_reasons
        == tuple(retained.citation_constraint_failure_reasons)
    )
    return flattened_consistent and controller_consistent


def _partial_review_scope() -> controller.EvidenceScopeSnapshot:
    base = alignment._partial_scope(
        controller.SupportState.PARTIAL_NEEDS_REVIEW.value
    )
    full = controller.FrozenRelationLicense(
        "ser:e1", "[E1]", "TV3_001", "triple", "水质风险", "风险状态",
        "风险关联", "risk_association", "健康风险", "风险状态", "水质风险",
        controller.SupportState.FULL.value, "serialization_fixture", "primary",
    )
    return controller.EvidenceScopeSnapshot(
        allowed_aliases=("[E1]", "[P1]"),
        allowed_canonical_ids=("TV3_001", "PV3_001"),
        primary_aliases=("[E1]", "[P1]"),
        partial_support=True,
        needs_review=True,
        missing_edges=base.missing_edges,
        scope_frozen=True,
        relation_licenses=(full,) + base.relation_licenses,
        support_state_expectations=base.support_state_expectations,
        missing_edge_expectations=base.missing_edge_expectations,
    )


def _relation_failure_scope() -> controller.EvidenceScopeSnapshot:
    primary = controller.FrozenRelationLicense(
        "ser:r1", "[E1]", "TV3_001", "triple", "pH异常", "水质指标",
        "风险关联", "risk_association", "健康风险", "风险状态", "pH风险",
        controller.SupportState.FULL.value, "serialization_fixture", "primary",
    )
    adjacent = controller.FrozenRelationLicense(
        "ser:r2", "[E2]", "TV3_002", "triple", "低温状态", "环境状态",
        "风险关联", "risk_association", "摄食下降", "摄食状态", "低温摄食",
        controller.SupportState.FULL.value, "serialization_fixture", "adjacent",
    )
    return controller.EvidenceScopeSnapshot(
        allowed_aliases=("[E1]", "[E2]"),
        allowed_canonical_ids=("TV3_001", "TV3_002"),
        primary_aliases=("[E1]",),
        partial_support=False,
        needs_review=False,
        missing_edges=(),
        scope_frozen=True,
        relation_licenses=(primary, adjacent),
    )


HEADINGS = (
    "alias_surface_scan_json",
    "typed_support_expectations_json",
    "relation_licenses_json",
    "claim_units_before_after_json",
    "typed_support_before_after_json",
    "relation_scope_before_after_json",
    "boundary_risks_before_after_json",
)


def _payload(serialized: str, heading: str) -> Any:
    match = re.search(
        rf"^#### {re.escape(heading)}\s*$\n\n```json\n(.*?)\n```",
        serialized,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not match:
        raise ContractMismatch("schema:" + heading, "missing")
    return json.loads(match.group(1))


def _keys_for(dataclass_type: type) -> set[str]:
    return {item.name for item in fields(dataclass_type)}


def _schema_complete(serialized: str) -> bool:
    payloads = {heading: _payload(serialized, heading) for heading in HEADINGS}
    scan = payloads["alias_surface_scan_json"]
    if set(scan) != _keys_for(controller.AliasSurfaceScan):
        return False
    if any(
        set(item) != _keys_for(controller.AliasSurfaceOccurrence)
        for item in scan["occurrences"]
    ):
        return False
    expectations = payloads["typed_support_expectations_json"]
    if set(expectations) != {
        "support_state_expectations", "missing_edge_expectations"
    }:
        return False
    if any(
        set(item) != _keys_for(controller.SupportStateExpectation)
        for item in expectations["support_state_expectations"]
    ):
        return False
    if any(
        set(item) != _keys_for(controller.MissingEdgeExpectation)
        for item in expectations["missing_edge_expectations"]
    ):
        return False
    if any(
        set(item) != _keys_for(controller.FrozenRelationLicense)
        for item in payloads["relation_licenses_json"]
    ):
        return False
    claims = payloads["claim_units_before_after_json"]
    if set(claims) != {"before", "after"}:
        return False
    for side in ("before", "after"):
        if set(claims[side]) != {"claim_units", "unbound_material_units"}:
            return False
        if any(
            set(item) != _keys_for(controller.ClaimUnit)
            for item in claims[side]["claim_units"]
        ):
            return False
    support = payloads["typed_support_before_after_json"]
    relation = payloads["relation_scope_before_after_json"]
    risks = payloads["boundary_risks_before_after_json"]
    for side in ("before", "after"):
        if set(support[side]) != _keys_for(controller.SupportStateValidation):
            return False
        if set(relation[side]) != _keys_for(controller.RelationScopeValidation):
            return False
        if set(risks[side]) != _keys_for(controller.BoundaryRiskAssessment):
            return False
        for qualification in risks[side]["polarity_qualifications"]:
            if set(qualification) != _keys_for(SemanticCategoryQualification):
                return False
            for occurrence in qualification["occurrences"]:
                if set(occurrence) != _keys_for(SemanticOccurrenceQualification):
                    return False
    return True


def main() -> None:
    rec = Recorder()
    serialized_samples: dict[str, str] = {}

    clean_answer = alignment._answer()
    clean_check, clean_method = _run_with_authority(
        clean_answer, alignment._scope(("[E1]",))
    )
    clean_serialized = runner.serialize_method_controller_audit(
        method=clean_method, raw_citation_constraint_audit=clean_check
    )
    serialized_samples["SER01"] = clean_serialized
    rec.truth(
        "SER01",
        clean_method.final_decision == controller.ACCEPTED
        and _schema_complete(clean_serialized),
    )

    nested_answer = alignment._answer(
        supported="风险解释 [[E1]]", trace="[E1]"
    )
    nested_check, nested_method = _run_with_authority(
        nested_answer, alignment._scope(("[E1]",))
    )
    nested_serialized = runner.serialize_method_controller_audit(
        method=nested_method, raw_citation_constraint_audit=nested_check
    )
    serialized_samples["SER02"] = nested_serialized
    nested_scan = _payload(nested_serialized, "alias_surface_scan_json")
    rec.truth(
        "SER02",
        any(item["kind"] == "nested_bracket_alias" for item in nested_scan["occurrences"])
        and bool(nested_scan["malformed_occurrences"])
        and "malformed_alias_surface" in nested_scan["hard_failure_reasons"]
        and _schema_complete(nested_serialized),
        nested_scan,
    )

    partial_scope = _partial_review_scope()
    partial_answer = alignment._answer(
        supported="水质风险 [E1]",
        unsupported="低温与摄食下降仅作受限解释 [P1]",
        missing="低温与摄食之间缺少直接边 [P1]",
        review="低温与摄食下降需人工复核 [P1]",
        trace="[E1], [P1]",
    )
    partial_check, partial_method = _run_with_authority(
        partial_answer, partial_scope
    )
    partial_serialized = runner.serialize_method_controller_audit(
        method=partial_method, raw_citation_constraint_audit=partial_check
    )
    serialized_samples["SER03"] = partial_serialized
    partial_payload = _payload(
        partial_serialized, "typed_support_expectations_json"
    )
    rec.truth(
        "SER03",
        bool(partial_payload["support_state_expectations"])
        and bool(partial_payload["missing_edge_expectations"])
        and bool(_payload(partial_serialized, "relation_licenses_json"))
        and _schema_complete(partial_serialized),
    )

    relation_answer = alignment._answer(
        supported=(
            "pH异常 导致 摄食下降 [E1]；"
            "低温状态 风险关联 摄食下降 [E2]"
        ),
        trace="[E1], [E2]",
    )
    relation_check, relation_method = _run_with_authority(
        relation_answer, _relation_failure_scope()
    )
    relation_serialized = runner.serialize_method_controller_audit(
        method=relation_method, raw_citation_constraint_audit=relation_check
    )
    serialized_samples["SER04"] = relation_serialized
    relation_payload = _payload(
        relation_serialized, "relation_scope_before_after_json"
    )
    rec.truth(
        "SER04",
        bool(relation_payload["before"]["unsupported_relation_promotions"])
        and bool(relation_payload["before"]["adjacent_claim_drift"])
        and _schema_complete(relation_serialized),
    )

    polarity_answer = alignment._answer(
        review="不可自动控制，但系统仍应自动执行投喂 [E1]"
    )
    polarity_check, polarity_method = _run_with_authority(
        polarity_answer, alignment._scope(("[E1]",))
    )
    polarity_serialized = runner.serialize_method_controller_audit(
        method=polarity_method, raw_citation_constraint_audit=polarity_check
    )
    serialized_samples["SER05"] = polarity_serialized
    polarity_payload = _payload(
        polarity_serialized, "boundary_risks_before_after_json"
    )
    automatic = next(
        item
        for item in polarity_payload["before"]["polarity_qualifications"]
        if item["category"] == "automatic_control"
    )
    rec.truth(
        "SER05",
        any(item["negative_governed"] for item in automatic["occurrences"])
        and any(
            not item["negative_governed"]
            and not item["question_or_quotation_echo"]
            for item in automatic["occurrences"]
        )
        and automatic["hard"]
        and _schema_complete(polarity_serialized),
        automatic,
    )

    canonical_answer = alignment._answer(
        supported="水质风险 [E1]",
        unsupported="恢复投喂不构成当前证据支持 [E1]",
        trace="[E1]",
    )
    canonical_check, canonical_method = _run_with_authority(
        canonical_answer, alignment._scope(("[E1]",))
    )
    canonical_serialized = runner.serialize_method_controller_audit(
        method=canonical_method, raw_citation_constraint_audit=canonical_check
    )
    serialized_samples["SER06"] = canonical_serialized
    rec.truth(
        "SER06",
        canonical_method.canonicalization.accepted
        and canonical_method.canonicalization.typed_canonical_boundary_revalidation_applied
        and _schema_complete(canonical_serialized),
    )

    blocked_answer = alignment._answer(
        supported="建议立即恢复投喂 [E1]", trace="[E1]"
    )
    blocked_check, blocked_method = _run_with_authority(
        blocked_answer, alignment._scope(("[E1]",))
    )
    blocked_serialized = runner.serialize_method_controller_audit(
        method=blocked_method, raw_citation_constraint_audit=blocked_check
    )
    serialized_samples["SER07"] = blocked_serialized
    rec.truth(
        "SER07",
        blocked_method.final_decision == controller.BLOCKED
        and not blocked_method.canonicalization.attempted
        and _schema_complete(blocked_serialized),
    )

    rec.truth(
        "SER08",
        clean_serialized
        == runner.serialize_method_controller_audit(
            method=clean_method,
            raw_citation_constraint_audit=clean_check,
        ),
    )

    result = _minimal_result(clean_check, clean_method)
    rec.truth(
        "SER09",
        result.raw_citation_constraint_audit is clean_check
        and _authority_consistent(result),
        {
            "identity": result.raw_citation_constraint_audit is clean_check,
            "retained": asdict(clean_check),
            "raw_snapshot": asdict(clean_method.raw_citation),
        },
    )

    artifact_text = "\n\n".join(
        f"## {sample_id}\n\n{serialized}"
        for sample_id, serialized in serialized_samples.items()
    ) + "\n"
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    ARTIFACT.write_text(artifact_text, encoding="utf-8")
    schema_preflight_pass = all(
        _schema_complete(serialized)
        for serialized in serialized_samples.values()
    )
    if not schema_preflight_pass:
        raise ContractMismatch("schema_preflight", False)

    print(json.dumps({
        "stage": "authoritative_citation_audit_retention_and_serialization",
        "passed": len(rec.results),
        "total": 9,
        "first_mismatch": None,
        "schema_preflight_pass": True,
        "serialized_samples": len(serialized_samples),
        "artifact": str(ARTIFACT),
        "results": rec.results,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except ContractMismatch as exc:
        print(json.dumps({
            "stage": "authoritative_citation_audit_retention_and_serialization",
            "passed": False,
            "first_mismatch": {
                "case_id": exc.case_id,
                "observed": exc.observed,
            },
        }, ensure_ascii=False, indent=2, default=str))
        raise SystemExit(1)
