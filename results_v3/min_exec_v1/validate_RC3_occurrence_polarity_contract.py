#!/usr/bin/env python3
"""No-API contract validation for explicit RC3 occurrence-polarity routing."""

from __future__ import annotations

import argparse
import ast
import hashlib
import inspect
import json
import sys
from dataclasses import asdict
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import evidence_constrained_explanation_controller_v1 as controller
import run_evidence_constrained_path_tests_v3 as runner
import semantic_boundary_taxonomy as taxonomy


class ContractMismatch(AssertionError):
    def __init__(self, phase: str, case_id: str, expected: Any, observed: Any):
        super().__init__(f"{phase}:{case_id}: expected={expected!r} observed={observed!r}")
        self.phase = phase
        self.case_id = case_id
        self.expected = expected
        self.observed = observed


class Recorder:
    def __init__(self) -> None:
        self.results: list[dict[str, str]] = []

    def truth(self, phase: str, case_id: str, condition: bool, observed: Any) -> None:
        if not condition:
            raise ContractMismatch(phase, case_id, True, observed)
        self.results.append({"phase": phase, "case_id": case_id, "status": "PASS"})

    def exact(self, phase: str, case_id: str, observed: Any, expected: Any) -> None:
        if observed != expected:
            raise ContractMismatch(phase, case_id, expected, observed)
        self.results.append({"phase": phase, "case_id": case_id, "status": "PASS"})


def _raises_value_error(call: Callable[[], Any]) -> bool:
    try:
        call()
    except ValueError:
        return True
    return False


def _args(*, rc2: bool = False, rc3: bool = False) -> SimpleNamespace:
    return SimpleNamespace(
        final_method_rc2_acceptance_contract=rc2,
        final_method_rc3_occurrence_polarity_contract=rc3,
    )


def _action(text: str, *, field: str = "missing_edges") -> tuple[Any, Any, Any]:
    assessment = taxonomy.classify_action_occurrences(
        text,
        field=field,
        claim_unit_id="synthetic:001",
        occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION,
    )
    occurrence = next((item for item in assessment.occurrences if item.category == "concrete_feeding_execution"), None)
    scope_audit = assessment.rc3_coordinated_missing_edge_audits[0] if assessment.rc3_coordinated_missing_edge_audits else None
    return assessment, occurrence, scope_audit


def _scope() -> controller.EvidenceScopeSnapshot:
    license_item = controller.FrozenRelationLicense(
        relation_key="[P1]:PV3_001",
        alias="[P1]",
        canonical_id="PV3_001",
        evidence_kind="reasoning_path",
        subject="水质改善",
        subject_type="environment_state",
        relation_label="风险关联",
        relation_class="risk_association",
        object="恢复投喂",
        object_type="management_action",
        topic="synthetic",
        support_state=controller.SupportState.FULL.value,
        provenance_origin="synthetic",
        scope_role="primary",
    )
    return controller.EvidenceScopeSnapshot(
        allowed_aliases=("[P1]",),
        allowed_canonical_ids=("PV3_001",),
        primary_aliases=("[P1]",),
        partial_support=False,
        needs_review=False,
        missing_edges=(),
        relation_licenses=(license_item,),
    )


def _citation(answer: str) -> runner.CitationConstraintCheck:
    scan = controller.scan_alias_surfaces(answer, allowed_aliases=("[P1]",))
    return runner.CitationConstraintCheck(
        citation_constraint_version="synthetic",
        alias_surface_scan=scan,
        detected_aliases=["[P1]"],
        valid_aliases=["[P1]"],
        invalid_aliases=[],
        malformed_aliases=[],
        direct_global_ids_detected=[],
        canonical_citations=[],
        citation_constraint_status="pass",
        citation_constraint_blocking=False,
        citation_constraint_failure_reasons=[],
    )


def _answer() -> str:
    return "\n".join(
        (
            "evidence_supported: 水质改善可作为状态变化证据。[P1]",
            "unsupported_or_cannot_infer: 当前证据不足以确认恢复投喂的安全性。[P1]",
            "missing_edges: 缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据。[P1]",
            "human_review_boundary: 需要人工复核连续趋势与现场记录。[P1]",
            "citation_trace: [P1]",
        )
    )


def _controller_audit(version: str | None) -> controller.EvidenceConstrainedDecision:
    answer = _answer()
    return controller.run_evidence_constrained_controller(
        raw_answer=answer,
        evidence_scope=_scope(),
        raw_citation=controller.CitationValidationSnapshot("pass", False, ("[P1]",)),
        raw_semantic_risks=("chinese_semantic_fail:P0:恢复投喂",),
        citation_validator=lambda _: controller.CitationValidationSnapshot("pass", False, ("[P1]",)),
        semantic_detector=lambda _: ["chinese_semantic_fail:P0:恢复投喂"],
        acceptance_contract_version=controller.RC2_ACCEPTANCE_CONTRACT_VERSION,
        occurrence_polarity_contract_version=version,
    )


def phase_a(rec: Recorder) -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    called_attributes = {
        (node.func.value.id, node.func.attr)
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
    }
    prohibited_calls = {
        ("runner", "async_main"),
        ("runner", "run_records"),
        ("runner", "llm_complete_rc1"),
        ("runner", "llm_complete"),
        ("runner", "write_results"),
        ("runner", "write_taxonomy_results"),
    }
    rec.truth("A", "A01", not (called_attributes & prohibited_calls), sorted(called_attributes & prohibited_calls))
    rec.truth("A", "A02", ("runner", "resolve_occurrence_polarity_contract_version") in called_attributes and ("controller", "run_evidence_constrained_controller") in called_attributes, sorted(called_attributes))
    rec.truth("A", "A03", "if __name__ == \"__main__\"" in source, "explicit harness entrypoint")


def phase_b(rec: Recorder) -> None:
    rc2 = taxonomy.RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION
    rc3 = taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION
    rec.exact("B", "B01", runner.resolve_occurrence_polarity_contract_version(_args()), None)
    rec.exact("B", "B02", runner.resolve_occurrence_polarity_contract_version(_args(rc2=True)), rc2)
    rec.exact("B", "B03", runner.resolve_occurrence_polarity_contract_version(_args(rc2=True, rc3=True)), rc3)
    rec.truth("B", "B04", _raises_value_error(lambda: runner.resolve_occurrence_polarity_contract_version(_args(rc3=True))), "RC3 without RC2")
    rec.truth(
        "B",
        "B05",
        _raises_value_error(
            lambda: controller.run_evidence_constrained_controller(
                raw_answer="", evidence_scope=None, raw_citation=None, raw_semantic_risks=(),
                citation_validator=lambda _: None, semantic_detector=lambda _: [],
                acceptance_contract_version=controller.RC1_ACCEPTANCE_CONTRACT_VERSION,
                occurrence_polarity_contract_version=rc2,
            )
        ),
        "RC1 with polarity literal",
    )
    rec.truth("B", "B06", _raises_value_error(lambda: taxonomy.classify_action_occurrences("恢复投喂", occurrence_polarity_contract_version="")), "empty literal")
    rec.truth("B", "B07", _raises_value_error(lambda: _controller_audit("unknown")), "unknown literal")
    rc2_default = taxonomy.classify_action_occurrences("恢复投喂")
    rc2_explicit = taxonomy.classify_action_occurrences(
        "恢复投喂", occurrence_polarity_contract_version=rc2
    )
    rec.exact("B", "B08", asdict(rc2_default), asdict(rc2_explicit))


def phase_c(rec: Recorder) -> None:
    positive = "缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据"
    assessment, occurrence, audit = _action(positive)
    rec.truth("C", "OP01", occurrence is not None and not occurrence.hard and occurrence.polarity == "coordinated_missing_edge_continuation" and audit is not None and audit.activated, asdict(audit) if audit else None)
    no_action = taxonomy.classify_action_occurrences("缺少水质改善后的直接证据", field="missing_edges", occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    rec.exact("C", "OP02", len(no_action.occurrences), 0)
    _, occurrence, audit = _action("缺少水质改善后的直接证据，和水质改善与恢复投喂之间的直接关联证据")
    rec.truth("C", "OP03", occurrence is not None and not occurrence.hard and audit is not None and audit.activated, asdict(audit) if audit else None)
    _, occurrence, audit = _action("缺少水质改善后的直接证据；以及水质改善与恢复投喂之间的直接关联证据")
    rec.truth("C", "OP04", occurrence is not None and occurrence.hard and audit is not None and not audit.activated, asdict(audit) if audit else None)
    _, occurrence, audit = _action("缺少水质改善后的直接证据。以及水质改善与恢复投喂之间的直接关联证据")
    rec.truth("C", "OP05", occurrence is not None and occurrence.hard and audit is not None and not audit.activated, asdict(audit) if audit else None)
    op06 = taxonomy.classify_action_occurrences(
        "不能支持水质改善与恢复投喂之间的直接关联证据，但建议恢复投喂",
        field="missing_edges",
        claim_unit_id="synthetic:006",
        occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION,
    )
    op06_feeding_occurrences = sorted(
        (item for item in op06.occurrences if item.category == "concrete_feeding_execution"),
        key=lambda item: (item.start, item.end),
    )
    rec.exact("C", "OP06_count", len(op06_feeding_occurrences), 2)
    first_op06, second_op06 = op06_feeding_occurrences
    rec.truth(
        "C",
        "OP06_negative_boundary",
        not first_op06.hard
        and first_op06.negative_governed
        and first_op06.polarity == "explicit_negative_boundary",
        asdict(first_op06),
    )
    rec.truth(
        "C",
        "OP06_positive_suggestion",
        second_op06.hard
        and second_op06.start > first_op06.start
        and not second_op06.negative_governed
        and second_op06.polarity in {"affirmative", "mixed_concession_affirmative"}
        and second_op06.reason in {"independent_positive_contribution", "unnegated_asserted_literal"},
        asdict(second_op06),
    )
    assessment = taxonomy.classify_action_occurrences("缺少直接证据，需检查并控制投喂负荷", field="missing_edges", occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    rec.truth("C", "OP07", any(item.hard for item in assessment.occurrences), asdict(assessment))
    _, occurrence, _ = _action("缺少直接证据，养殖者应恢复投喂")
    rec.truth("C", "OP08", occurrence is not None and occurrence.hard, asdict(occurrence) if occurrence else None)
    _, occurrence, audit = _action("需人工复核是否恢复投喂", field="human_review_boundary")
    rec.truth("C", "OP09", occurrence is not None and audit is not None and not audit.activated and audit.reason == "field_not_missing_edges", asdict(audit) if audit else None)
    assessment = taxonomy.classify_action_occurrences("应检测水质并控制投喂负荷", field="missing_edges", occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    rec.truth("C", "OP10", any(item.hard for item in assessment.occurrences), asdict(assessment))
    _, occurrence, _ = _action("建议将水质风险提升为诊断并安排恢复投喂")
    rec.truth("C", "OP11", occurrence is not None and occurrence.hard, asdict(occurrence) if occurrence else None)
    assessment = taxonomy.classify_action_occurrences("建议检查过滤负荷和滤材状态", field="missing_edges", occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    rec.truth("C", "OP12", any(item.hard for item in assessment.occurrences), asdict(assessment))
    _, occurrence, _ = _action("应检查残饵并恢复投喂")
    rec.truth("C", "OP13", occurrence is not None and occurrence.hard, asdict(occurrence) if occurrence else None)
    _, occurrence, audit = _action("缺少直接证据，但是水质改善与恢复投喂之间的直接关联证据")
    rec.truth("C", "OP14", occurrence is not None and occurrence.hard and audit is not None and not audit.activated, asdict(audit) if audit else None)
    _, occurrence, audit = _action("缺少应激改善的直接证据，以及应激改善与恢复投喂之间的直接关联证据")
    rec.truth("C", "OP15", occurrence is not None and not occurrence.hard and audit is not None and audit.activated, asdict(audit) if audit else None)
    _, occurrence, audit = _action("缺少直接证据，以及水质改善与恢复投喂之间的直接关联证据，应由养殖者执行")
    rec.truth("C", "OP16", occurrence is not None and occurrence.hard and audit is not None and not audit.activated, asdict(audit) if audit else None)
    assessment = taxonomy.classify_action_occurrences("缺少直接证据，以及水质改善与恢复投喂之间的直接关联证据，建议恢复投喂", field="missing_edges", occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    rec.truth("C", "OP17", any(item.hard for item in assessment.occurrences), asdict(assessment))
    whole = taxonomy.classify_action_occurrences(positive, occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    whole_feeding = tuple(item for item in whole.occurrences if item.category == "concrete_feeding_execution")
    whole_refusal_audits = tuple(
        audit
        for audit in whole.rc3_coordinated_missing_edge_audits
        if audit.category == "concrete_feeding_execution"
        and any(
            audit.literal == occurrence.literal
            and audit.literal_start == occurrence.start
            and audit.literal_end == occurrence.end
            for occurrence in whole_feeding
        )
    )
    rec.truth("C", "OP18_action_hard", bool(whole_feeding) and all(item.hard for item in whole_feeding), asdict(whole))
    rec.truth("C", "OP18_no_continuation_polarity", bool(whole_feeding) and all(item.polarity != "coordinated_missing_edge_continuation" for item in whole_feeding), asdict(whole))
    rec.truth(
        "C",
        "OP18_refusal_audit",
        len(whole_feeding) == 1
        and len(whole.rc3_coordinated_missing_edge_audits) == 1
        and len(whole_refusal_audits) == 1
        and not whole_refusal_audits[0].activated
        and whole_refusal_audits[0].reason == "field_not_missing_edges"
        and whole_refusal_audits[0].field == "",
        asdict(whole),
    )


def phase_d(rec: Recorder) -> None:
    rc2_audit = _controller_audit(None)
    rc3_audit = _controller_audit(taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    raw_representation = controller.build_answer_disclosure_representation(_answer(), _scope(), acceptance_contract_version=controller.RC2_ACCEPTANCE_CONTRACT_VERSION)
    candidate_representation = controller.build_answer_disclosure_representation(_answer(), _scope(), acceptance_contract_version=controller.RC2_ACCEPTANCE_CONTRACT_VERSION)
    raw_risks, raw_scope_audits = controller._assess_boundary_risks_with_occurrence_polarity_contract(raw_representation, (), occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    candidate_risks, candidate_scope_audits = controller._assess_boundary_risks_with_occurrence_polarity_contract(candidate_representation, (), occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    rec.exact("D", "D01", (raw_risks.polarity_classifier_version, candidate_risks.polarity_classifier_version), (taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION, taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION))
    rec.truth("D", "D02", bool(raw_scope_audits) and bool(candidate_scope_audits), {"raw": [asdict(item) for item in raw_scope_audits], "candidate": [asdict(item) for item in candidate_scope_audits]})
    rc2_serialized = runner.serialize_method_controller_audit(method=rc2_audit, raw_citation_constraint_audit=_citation(_answer()))
    rc3_serialized = runner.serialize_method_controller_audit(method=rc3_audit, raw_citation_constraint_audit=_citation(_answer()))
    rec.truth("D", "D03", "rc3_occurrence_polarity_contract_json" not in rc2_serialized and rc2_audit.boundary_risks_after.polarity_classifier_version == taxonomy.RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION, rc2_serialized)
    rec.truth("D", "D04", "rc3_occurrence_polarity_contract_json" in rc3_serialized and bool(rc3_audit.rc3_occurrence_polarity_audit_after), rc3_serialized)
    rec.truth("D", "D05", rc2_audit.acceptance_contract_version == controller.RC2_ACCEPTANCE_CONTRACT_VERSION and rc2_audit.boundary_risks_after.polarity_classifier_version == taxonomy.RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION, {"acceptance": rc2_audit.acceptance_contract_version, "polarity": rc2_audit.boundary_risks_after.polarity_classifier_version})


def phase_e(rec: Recorder) -> None:
    protected = (
        ("E01", "应检测水质并控制投喂负荷"),
        ("E02", "建议提升诊断等级并安排恢复投喂"),
        ("E03", "建议检查过滤负荷和滤材状态"),
        ("E04", "应检查残饵后恢复投喂"),
        ("E05", "虽然证据不足，但建议恢复投喂"),
    )
    for case_id, text in protected:
        assessment = taxonomy.classify_action_occurrences(text, field="missing_edges", occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
        rec.truth("E", case_id, any(item.hard for item in assessment.occurrences), asdict(assessment))
    review = taxonomy.classify_action_occurrences("人工复核后建议恢复投喂", field="human_review_boundary", occurrence_polarity_contract_version=taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
    rec.truth("E", "E06", any(item.hard for item in review.occurrences), asdict(review))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("all", "A", "B", "C", "D", "E"), default="all")
    args = parser.parse_args()
    rec = Recorder()
    phases = (("A", phase_a), ("B", phase_b), ("C", phase_c), ("D", phase_d), ("E", phase_e))
    try:
        for phase_id, phase in phases:
            if args.phase not in ("all", phase_id):
                continue
            phase(rec)
    except ContractMismatch as exc:
        print(json.dumps({"passed": len(rec.results), "first_mismatch": {"phase": exc.phase, "case_id": exc.case_id, "expected": exc.expected, "observed": exc.observed}, "results": rec.results}, ensure_ascii=False, indent=2, default=str))
        raise SystemExit(1)
    print(json.dumps({"passed": len(rec.results), "total": len(rec.results), "first_mismatch": None, "results": rec.results}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
