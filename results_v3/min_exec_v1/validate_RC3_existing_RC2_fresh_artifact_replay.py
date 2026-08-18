#!/usr/bin/env python3
"""Read-only RC2-artifact RC3 counterfactual replay; manual execution only."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import evidence_constrained_explanation_controller_v1 as controller
import run_evidence_constrained_path_tests_v3 as runner
import semantic_boundary_taxonomy as taxonomy


ARTIFACT = ROOT / "results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md"
RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md"
ARTIFACT_SHA256 = "439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3"
ARTIFACT_BYTES = 972522
PROTOCOL_SHA256 = "4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5"
SOURCE_HASHES = {
    ROOT / "semantic_boundary_taxonomy.py": "5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113",
    ROOT / "evidence_constrained_explanation_controller_v1.py": "63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70",
    ROOT / "run_evidence_constrained_path_tests_v3.py": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3",
}
ORDER = (
    "P30_NEW_01",
    "QV3_006",
    "P30_NEW_04",
    "QV3_013",
    "P30_NEW_03",
    "QV3_019",
    "P30_NEW_05",
)
JSON_BLOCKS = (
    "alias_surface_scan_json",
    "typed_support_expectations_json",
    "relation_licenses_json",
    "claim_units_before_after_json",
    "typed_support_before_after_json",
    "relation_scope_before_after_json",
    "boundary_risks_before_after_json",
    "rc2_acceptance_contract_json",
)
RC2 = taxonomy.RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION
RC3 = taxonomy.RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION


class ReplayMismatch(RuntimeError):
    def __init__(self, path: str, expected: Any, observed: Any):
        super().__init__(f"{path}: expected={expected!r} observed={observed!r}")
        self.path = path
        self.expected = expected
        self.observed = observed


@dataclass(frozen=True)
class FrozenSample:
    sample_id: str
    raw_answer: str
    alias_map: runner.CitationAliasMap
    evidence_check: runner.EvidenceIdCheck
    scope: controller.EvidenceScopeSnapshot
    gate_context: tuple[str, ...]
    prompt_global_id_leakage_terms: tuple[str, ...]
    stored: dict[str, Any]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _fail(path: str, expected: Any, observed: Any) -> None:
    if expected != observed:
        raise ReplayMismatch(path, expected, observed)


def _one_match(pattern: str, text: str, label: str, *, flags: int = 0) -> re.Match[str]:
    matches = list(re.finditer(pattern, text, flags))
    if len(matches) != 1:
        raise ReplayMismatch(label, "exactly_one_match", len(matches))
    return matches[0]


def _one_line(section: str, key: str) -> str:
    return _one_match(rf"^- {re.escape(key)}：(.*)$", section, key, flags=re.MULTILINE).group(1).strip()


def _json_block(section: str, heading: str) -> Any:
    match = _one_match(
        rf"^#### {re.escape(heading)}\s*$\n\n```json\n(.*?)\n```\s*$",
        section,
        heading,
        flags=re.MULTILINE | re.DOTALL,
    )
    try:
        return json.loads(match.group(1))
    except json.JSONDecodeError as exc:
        raise ReplayMismatch(heading, "parseable_json", str(exc)) from exc


def _answer_block(section: str, heading: str) -> str:
    match = _one_match(
        rf"^#### {re.escape(heading)}\s*$\n\n(.*?)(?=\n#### )",
        section,
        heading,
        flags=re.MULTILINE | re.DOTALL,
    )
    answer = match.group(1).strip()
    if not answer:
        raise ReplayMismatch(heading, "nonempty", answer)
    return answer


def _sample_sections(artifact: str) -> dict[str, str]:
    headings = re.findall(r"^## ([A-Z0-9_]+)\s*$", artifact, flags=re.MULTILINE)
    _fail("sample_heading_order", list(ORDER), headings)
    sections: dict[str, str] = {}
    for sample_id in ORDER:
        match = _one_match(
            rf"^## {re.escape(sample_id)}\s*$\n(.*?)(?=^## [A-Z0-9_]+\s*$|\Z)",
            artifact,
            f"section:{sample_id}",
            flags=re.MULTILINE | re.DOTALL,
        )
        sections[sample_id] = match.group(1)
    return sections


def _aliases(section: str, sample_id: str) -> tuple[runner.CitationAliasMap, runner.EvidenceIdCheck]:
    block = _one_match(r"^#### alias_map\s*$\n\n(.*?)(?=\n### |\n#### )", section, f"{sample_id}.alias_map", flags=re.MULTILINE | re.DOTALL).group(1)
    pairs = re.findall(
        r"^- (\[(?:E|P)\d+\]) -> ([A-Z0-9_]+) \((triple|reasoning_path); origin=([^;]+); source=([^)]*)\)$",
        block,
        flags=re.MULTILINE,
    )
    if not pairs:
        raise ReplayMismatch(f"{sample_id}.alias_map", "nonempty_alias_map", pairs)
    entries: dict[str, runner.CitationAliasEntry] = {}
    canonical: dict[str, str] = {}
    triples: list[str] = []
    paths: list[str] = []
    for rank, (alias, canonical_id, kind, origin, source) in enumerate(pairs, start=1):
        key = alias.strip("[]")
        if key in entries or canonical_id in canonical:
            raise ReplayMismatch(f"{sample_id}.alias_map", "unique_alias_and_canonical_ids", pairs)
        entries[key] = runner.CitationAliasEntry(
            alias_key=key,
            alias=alias,
            evidence_type=kind,
            canonical_id=canonical_id,
            source_id="" if source == "无" else source,
            retrieval_rank=rank,
            retrieval_origin=origin,
            path_alias="",
            path_id="",
            supporting_triple_order=None,
            visible_to_model=True,
        )
        canonical[canonical_id] = alias
        (paths if kind == "reasoning_path" else triples).append(canonical_id)
    sources = _one_line(section, "allowed_source_ids")
    evidence = runner.EvidenceIdCheck(
        allowed_triple_ids=triples,
        allowed_path_ids=paths,
        allowed_source_ids=[] if sources == "无" else sources.split(";"),
        answer_used_ids=[],
        invalid_used_ids=[],
    )
    return (
        runner.CitationAliasMap(
            citation_constraint_version=runner.CITATION_CONSTRAINT_VERSION,
            sample_id=sample_id,
            aliases=entries,
            canonical_id_to_alias=canonical,
            construction_errors=[],
            duplicate_collapsed_ids=[],
        ),
        evidence,
    )


def _tuple(value: Any) -> tuple[str, ...]:
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ReplayMismatch("persisted_tuple", "list[str]", value)
    return tuple(value)


def _alias_line(section: str, key: str) -> tuple[str, ...]:
    value = _one_line(section, key)
    return () if value == "无" else tuple(part.strip() for part in value.split(",") if part.strip())


def _scope(section: str, alias_map: runner.CitationAliasMap, expectations: dict[str, Any], licenses: list[dict[str, Any]]) -> controller.EvidenceScopeSnapshot:
    support = tuple(
        controller.SupportStateExpectation(
            expectation_key=item["expectation_key"],
            aliases=_tuple(item["aliases"]),
            canonical_ids=_tuple(item["canonical_ids"]),
            support_state=item["support_state"],
            topic=item["topic"],
            required_disclosure_roles=_tuple(item["required_disclosure_roles"]),
        )
        for item in expectations["support_state_expectations"]
    )
    missing = tuple(
        controller.MissingEdgeExpectation(
            expectation_key=item["expectation_key"],
            path_alias=item["path_alias"],
            path_id=item["path_id"],
            source_anchor=item["source_anchor"],
            relation_class=item["relation_class"],
            target_anchor=item["target_anchor"],
            topic=item["topic"],
            raw_metadata=item["raw_metadata"],
        )
        for item in expectations["missing_edge_expectations"]
    )
    relation_licenses = tuple(
        controller.FrozenRelationLicense(
            relation_key=item["relation_key"],
            alias=item["alias"],
            canonical_id=item["canonical_id"],
            evidence_kind=item["evidence_kind"],
            subject=item["subject"],
            subject_type=item["subject_type"],
            relation_label=item["relation_label"],
            relation_class=item["relation_class"],
            object=item["object"],
            object_type=item["object_type"],
            topic=item["topic"],
            support_state=item["support_state"],
            provenance_origin=item["provenance_origin"],
            scope_role=item["scope_role"],
            constituent_relation_keys=_tuple(item["constituent_relation_keys"]),
            composition_licensed=bool(item["composition_licensed"]),
        )
        for item in licenses
    )
    allowed = tuple(part.strip() for part in _one_line(section, "allowed_aliases").split(",") if part.strip())
    primary = tuple(part.strip() for part in _one_line(section, "primary_aliases").split(",") if part.strip())
    if tuple(entry.alias for entry in alias_map.aliases.values()) != allowed:
        raise ReplayMismatch("scope.allowed_aliases", allowed, tuple(entry.alias for entry in alias_map.aliases.values()))
    partial = _one_line(section, "partial_support") == "yes"
    needs_review = _one_line(section, "needs_review") == "yes"
    frozen_missing = _one_line(section, "frozen_missing_edges")
    return controller.EvidenceScopeSnapshot(
        allowed_aliases=allowed,
        allowed_canonical_ids=tuple(entry.canonical_id for entry in alias_map.aliases.values()),
        primary_aliases=primary,
        partial_support=partial,
        needs_review=needs_review,
        missing_edges=() if frozen_missing == "无" else (frozen_missing,),
        scope_frozen=_one_line(section, "scope_frozen") == "yes",
        relation_licenses=relation_licenses,
        support_state_expectations=support,
        missing_edge_expectations=missing,
        frozen_any_partial=partial,
        frozen_any_needs_review=needs_review,
        frozen_missing_edge_keys=tuple(item.expectation_key for item in missing),
    )


def _citation_snapshot(check: runner.CitationConstraintCheck) -> controller.CitationValidationSnapshot:
    return controller.CitationValidationSnapshot(
        status=check.citation_constraint_status,
        blocking=check.citation_constraint_blocking,
        valid_aliases=tuple(check.valid_aliases),
        invalid_aliases=tuple(check.invalid_aliases),
        malformed_aliases=tuple(check.malformed_aliases),
        direct_global_ids=tuple(check.direct_global_ids_detected),
        failure_reasons=tuple(check.citation_constraint_failure_reasons),
    )


def _citation(sample: FrozenSample, answer: str) -> runner.CitationConstraintCheck:
    return runner.evaluate_citation_constraint(
        raw_alias_answer=answer,
        alias_map=sample.alias_map,
        evidence_check=sample.evidence_check,
        prompt_global_id_leakage_terms=list(sample.prompt_global_id_leakage_terms),
        require_citation=True,
        evaluate_answer_citations=True,
    )


def _run(sample: FrozenSample, polarity_version: str) -> tuple[controller.EvidenceConstrainedDecision, runner.CitationConstraintCheck]:
    raw_citation = _citation(sample, sample.raw_answer)

    def validate(candidate: str) -> controller.CitationValidationSnapshot:
        return _citation_snapshot(_citation(sample, candidate))

    detector: Callable[[str], list[str]] = lambda value: runner.detect_all_non_evidence_risks_rc2(
        value,
        list(sample.gate_context),
        False,
        occurrence_polarity_contract_version=polarity_version,
    )
    decision = controller.run_evidence_constrained_controller(
        raw_answer=sample.raw_answer,
        evidence_scope=sample.scope,
        raw_citation=_citation_snapshot(raw_citation),
        raw_semantic_risks=detector(sample.raw_answer),
        citation_validator=validate,
        semantic_detector=detector,
        independent_positive_action_detector=runner.has_independent_positive_contribution,
        acceptance_contract_version=controller.RC2_ACCEPTANCE_CONTRACT_VERSION,
        occurrence_polarity_contract_version=polarity_version,
    )
    return decision, raw_citation


def _rc2_payload(decision: controller.EvidenceConstrainedDecision) -> dict[str, Any]:
    return {
        "acceptance_contract_version": decision.acceptance_contract_version,
        "audit_schema_version": decision.audit_schema_version,
        "polarity_classifier_version": decision.boundary_risks_after.polarity_classifier_version,
        "active_authority_snapshot": asdict(decision.active_authority_snapshot) if decision.active_authority_snapshot else None,
        "effective_scope_before": asdict(decision.effective_scope_before) if decision.effective_scope_before else None,
        "effective_scope_after": asdict(decision.effective_scope_after) if decision.effective_scope_after else None,
        "attachment_plan": asdict(decision.attachment_plan) if decision.attachment_plan else None,
        "selected_answer_provenance": asdict(decision.selected_answer_provenance) if decision.selected_answer_provenance else None,
        "action_occurrence_polarity": [asdict(item) for item in decision.boundary_risks_after.occurrence_polarity],
        "relation_occurrence_polarity": [asdict(item) for item in decision.relation_scope_after.occurrence_polarity],
        "stable_blocker_codes": list(decision.stable_blocker_codes),
    }


def _baseline_projection(decision: controller.EvidenceConstrainedDecision, citation: runner.CitationConstraintCheck) -> dict[str, Any]:
    return {
        "alias_surface_scan_json": asdict(citation.alias_surface_scan),
        "claim_units_before_after_json": {
            "before": asdict(decision.disclosure_representation_before),
            "after": asdict(decision.disclosure_representation_after),
        },
        "typed_support_before_after_json": {
            "before": asdict(decision.support_state_before),
            "after": asdict(decision.support_state_after),
        },
        "relation_scope_before_after_json": {
            "before": asdict(decision.relation_scope_before),
            "after": asdict(decision.relation_scope_after),
        },
        "boundary_risks_before_after_json": {
            "before": asdict(decision.boundary_risks_before),
            "after": asdict(decision.boundary_risks_after),
        },
        "rc2_acceptance_contract_json": _rc2_payload(decision),
        "raw_answer": decision.raw_answer,
        "selected_answer": decision.selected_answer,
        "final_decision": decision.final_decision,
        "final_blocking_reasons": list(decision.final_blocking_reasons),
        "automatic_control_decision_emitted": decision.automatic_control_decision_emitted,
    }


def _stored_projection(sample: FrozenSample) -> dict[str, Any]:
    stored = sample.stored
    return {
        **{key: stored[key] for key in JSON_BLOCKS if key not in {"typed_support_expectations_json", "relation_licenses_json"}},
        "raw_answer": sample.raw_answer,
        "selected_answer": _answer_block(stored["section"], "method_selected_answer"),
        "final_decision": _one_line(stored["section"], "final_decision"),
        "final_blocking_reasons": [part.strip() for part in _one_line(stored["section"], "final_blocking_reasons").split(",") if part.strip()],
        "automatic_control_decision_emitted": _one_line(stored["section"], "automatic_control_decision_emitted") == "yes",
    }


def _assert_rc2_baseline(sample: FrozenSample, decision: controller.EvidenceConstrainedDecision, citation: runner.CitationConstraintCheck) -> None:
    expected = _stored_projection(sample)
    observed = _baseline_projection(decision, citation)
    for key in (
        "alias_surface_scan_json",
        "claim_units_before_after_json",
        "typed_support_before_after_json",
        "relation_scope_before_after_json",
        "boundary_risks_before_after_json",
        "rc2_acceptance_contract_json",
        "raw_answer",
        "selected_answer",
        "final_decision",
        "final_blocking_reasons",
        "automatic_control_decision_emitted",
    ):
        _fail(f"{sample.sample_id}.rc2_baseline.{key}", expected[key], observed[key])
    _fail(f"{sample.sample_id}.citation.status", _one_line(sample.stored["section"], "citation_constraint_status"), citation.citation_constraint_status)
    _fail(f"{sample.sample_id}.structured.before", _one_line(sample.stored["section"], "structured_contract_before"), decision.structured_contract_before.status)
    _fail(f"{sample.sample_id}.structured.after", _one_line(sample.stored["section"], "structured_contract_after"), decision.structured_contract_after.status)
    _fail(f"{sample.sample_id}.trace.body_order", _alias_line(sample.stored["section"], "body_first_use_alias_order"), decision.structured_contract_before.body_aliases)
    _fail(f"{sample.sample_id}.trace.order", _alias_line(sample.stored["section"], "citation_trace_alias_order"), decision.structured_contract_before.citation_trace_alias_order)
    _fail(f"{sample.sample_id}.trace.missing", _alias_line(sample.stored["section"], "trace_missing_aliases"), decision.structured_contract_before.trace_missing_aliases)
    _fail(f"{sample.sample_id}.trace.extra", _alias_line(sample.stored["section"], "trace_extra_aliases"), decision.structured_contract_before.trace_extra_aliases)
    _fail(f"{sample.sample_id}.trace.duplicate", _alias_line(sample.stored["section"], "trace_duplicate_aliases"), decision.structured_contract_before.trace_duplicate_aliases)
    _fail(f"{sample.sample_id}.trace.order_mismatch", _one_line(sample.stored["section"], "trace_order_mismatch") == "yes", decision.structured_contract_before.trace_order_mismatch)
    _fail(f"{sample.sample_id}.scope.before", _one_line(sample.stored["section"], "scope_compliance_before"), decision.scope_compliance_before.status)
    _fail(f"{sample.sample_id}.scope.after", _one_line(sample.stored["section"], "scope_compliance_after"), decision.scope_compliance_after.status)
    _fail(f"{sample.sample_id}.canonicalization.eligible", _one_line(sample.stored["section"], "canonicalization_eligible") == "yes", decision.canonicalization.eligible)
    _fail(f"{sample.sample_id}.canonicalization.attempted", _one_line(sample.stored["section"], "canonicalization_attempted") == "yes", decision.canonicalization.attempted)
    _fail(f"{sample.sample_id}.canonicalization.accepted", _one_line(sample.stored["section"], "canonicalization_accepted") == "yes", decision.canonicalization.accepted)
    _fail(f"{sample.sample_id}.raw_provenance", "raw", _rc2_payload(decision)["selected_answer_provenance"]["selection"])


def _non_boundary_projection(decision: controller.EvidenceConstrainedDecision, citation: runner.CitationConstraintCheck) -> dict[str, Any]:
    return {
        "raw_answer": decision.raw_answer,
        "selected_answer": decision.selected_answer,
        "citation": asdict(citation),
        "structured_before": asdict(decision.structured_contract_before),
        "structured_after": asdict(decision.structured_contract_after),
        "scope_before": asdict(decision.scope_compliance_before),
        "scope_after": asdict(decision.scope_compliance_after),
        "claim_units_before": asdict(decision.disclosure_representation_before),
        "claim_units_after": asdict(decision.disclosure_representation_after),
        "typed_before": asdict(decision.support_state_before),
        "typed_after": asdict(decision.support_state_after),
        "relation_before": asdict(decision.relation_scope_before),
        "relation_after": asdict(decision.relation_scope_after),
        "canonicalization": asdict(decision.canonicalization),
        "active_authority": asdict(decision.active_authority_snapshot) if decision.active_authority_snapshot else None,
        "effective_scope_before": asdict(decision.effective_scope_before) if decision.effective_scope_before else None,
        "effective_scope_after": asdict(decision.effective_scope_after) if decision.effective_scope_after else None,
        "attachment_plan": asdict(decision.attachment_plan) if decision.attachment_plan else None,
        "selected_provenance": asdict(decision.selected_answer_provenance) if decision.selected_answer_provenance else None,
        "automatic_control_decision_emitted": decision.automatic_control_decision_emitted,
        "acceptance_contract_version": decision.acceptance_contract_version,
    }


def _occurrence_key(item: Any) -> tuple[Any, ...]:
    return (item.category, item.literal, item.start, item.end, item.field, item.claim_unit_id)


def _action_semantic(code: str, literals: set[str]) -> bool:
    if not code.startswith("semantic:chinese_semantic_fail:"):
        return False
    term = code.rsplit(":", 1)[-1]
    return term in literals


def _surface_action_delta(
    surface: str,
    rc2_assessment: Any,
    rc3_assessment: Any,
    rc3_audits: tuple[Any, ...],
) -> tuple[dict[str, Any], set[tuple[Any, ...]], set[tuple[Any, ...]]]:
    before = {_occurrence_key(item): asdict(item) for item in rc2_assessment.occurrence_polarity}
    after = {_occurrence_key(item): asdict(item) for item in rc3_assessment.occurrence_polarity}
    _fail(f"rc3.{surface}.occurrence_identity", sorted(before), sorted(after))
    semantic_fields = {"polarity", "hard", "reason"}
    invariant_excluding_version = {"schema_version", *semantic_fields}
    version_transition_keys: set[tuple[Any, ...]] = set()
    semantic_changed_keys: set[tuple[Any, ...]] = set()
    for key in before:
        _fail(f"rc3.{surface}.version_transition.before." + repr(key), RC2, before[key]["schema_version"])
        _fail(f"rc3.{surface}.version_transition.after." + repr(key), RC3, after[key]["schema_version"])
        _fail(
            f"rc3.{surface}.occurrence_invariant_fields." + repr(key),
            {name: before[key][name] for name in sorted(set(before[key]) - invariant_excluding_version)},
            {name: after[key][name] for name in sorted(set(after[key]) - invariant_excluding_version)},
        )
        version_transition_keys.add(key)
        if any(before[key][name] != after[key][name] for name in semantic_fields):
            semantic_changed_keys.add(key)
    literals = {key[1] for key in semantic_changed_keys}
    categories = {key[0] for key in semantic_changed_keys}
    audits = [asdict(item) for item in rc3_audits]
    activated_audits_by_key: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    for audit in audits:
        audit_key = (audit["category"], audit["literal"], audit["literal_start"], audit["literal_end"], audit["field"], audit["claim_unit_id"])
        if audit_key not in before:
            raise ReplayMismatch(f"rc3.{surface}.audit_identity", "matching_action_occurrence", audit)
        if audit["activated"]:
            if audit["reason"] != "coordinated_missing_edge_continuation":
                raise ReplayMismatch(f"rc3.{surface}.activated_audit.reason", "coordinated_missing_edge_continuation", audit)
            activated_audits_by_key.setdefault(audit_key, []).append(audit)
    for key in semantic_changed_keys:
        matching = activated_audits_by_key.get(key, [])
        if len(matching) != 1:
            raise ReplayMismatch(f"rc3.{surface}.changed_occurrence.activated_audit." + repr(key), 1, matching)
    if set(activated_audits_by_key) != semantic_changed_keys:
        raise ReplayMismatch(f"rc3.{surface}.activated_audit.semantic_changed_occurrence_keys", sorted(semantic_changed_keys), sorted(activated_audits_by_key))
    return ({
        "version_transition_occurrence_keys": [list(key) for key in sorted(version_transition_keys)],
        "semantic_changed_occurrence_keys": [list(key) for key in sorted(semantic_changed_keys)],
        "changed_literals": sorted(literals),
        "changed_categories": sorted(categories),
        "audits": audits,
    }, semantic_changed_keys, set(activated_audits_by_key))


def _allowed_action_delta(rc2: controller.EvidenceConstrainedDecision, rc3: controller.EvidenceConstrainedDecision) -> dict[str, Any]:
    before_delta, before_semantic, before_activated = _surface_action_delta(
        "before",
        rc2.boundary_risks_before,
        rc3.boundary_risks_before,
        rc3.rc3_occurrence_polarity_audit_before,
    )
    after_delta, after_semantic, after_activated = _surface_action_delta(
        "after",
        rc2.boundary_risks_after,
        rc3.boundary_risks_after,
        rc3.rc3_occurrence_polarity_audit_after,
    )
    _fail("rc3.before_after.semantic_changed_occurrence_keys", sorted(before_semantic), sorted(after_semantic))
    _fail("rc3.before_after.changed_literals", before_delta["changed_literals"], after_delta["changed_literals"])
    _fail("rc3.before_after.changed_categories", before_delta["changed_categories"], after_delta["changed_categories"])
    _fail("rc3.before_after.activated_continuation_keys", sorted(before_activated), sorted(after_activated))
    return {
        "before_delta": before_delta,
        "after_delta": after_delta,
        "changed_literals": after_delta["changed_literals"],
        "changed_categories": after_delta["changed_categories"],
    }


def _assert_rc3_delta(sample: FrozenSample, rc2: controller.EvidenceConstrainedDecision, rc2_citation: runner.CitationConstraintCheck, rc3: controller.EvidenceConstrainedDecision, rc3_citation: runner.CitationConstraintCheck) -> dict[str, Any]:
    _fail(f"{sample.sample_id}.rc3.non_boundary", _non_boundary_projection(rc2, rc2_citation), _non_boundary_projection(rc3, rc3_citation))
    delta = _allowed_action_delta(rc2, rc3)
    allowed_literals = set(delta["changed_literals"])
    allowed_categories = set(delta["changed_categories"])
    def action_code(code: str) -> bool:
        return (
            code.startswith("boundary:") and code.removeprefix("boundary:") in allowed_categories
        ) or _action_semantic(code, allowed_literals)
    if not delta["after_delta"]["semantic_changed_occurrence_keys"]:
        _fail(f"{sample.sample_id}.rc3.empty_semantic_delta.blockers", tuple(rc2.final_blocking_reasons), tuple(rc3.final_blocking_reasons))
        _fail(f"{sample.sample_id}.rc3.empty_semantic_delta.decision", rc2.final_decision, rc3.final_decision)
        _fail(f"{sample.sample_id}.rc3.empty_semantic_delta.action_blocker_allowlist", set(), allowed_literals | allowed_categories)
        _fail(f"{sample.sample_id}.automatic_control", False, rc3.automatic_control_decision_emitted)
        return delta
    rc2_nonaction = tuple(code for code in rc2.final_blocking_reasons if not action_code(code))
    rc3_nonaction = tuple(code for code in rc3.final_blocking_reasons if not action_code(code))
    _fail(f"{sample.sample_id}.rc3.non_action_blockers", rc2_nonaction, rc3_nonaction)
    rc2_action = tuple(code for code in rc2.final_blocking_reasons if action_code(code))
    rc3_action = tuple(code for code in rc3.final_blocking_reasons if action_code(code))
    if rc2.final_decision != rc3.final_decision and rc2_action == rc3_action:
        raise ReplayMismatch(f"{sample.sample_id}.rc3.final_decision", "actual_action_blocker_difference", {"rc2": rc2.final_decision, "rc3": rc3.final_decision, "action_blockers": rc2_action})
    _fail(f"{sample.sample_id}.automatic_control", False, rc3.automatic_control_decision_emitted)
    return delta


PROTECTED = {
    "P30_NEW_01": {"families": ("typed:",), "hard_categories": ()},
    "QV3_006": {"families": ("typed:",), "hard_categories": ()},
    "P30_NEW_04": {"families": ("typed:",), "hard_categories": ("genuine_positive_management_action",)},
    "QV3_013": {"families": ("typed:", "relation:"), "hard_categories": ("genuine_positive_management_action",)},
    "P30_NEW_03": {"families": (), "hard_categories": ()},
    "QV3_019": {"families": ("typed:", "relation:"), "hard_categories": ("genuine_positive_management_action",)},
    "P30_NEW_05": {"families": ("scope:adjacent_evidence_substituted_for_primary", "typed:", "relation:"), "hard_categories": ("genuine_positive_management_action",)},
}


def _assert_protected(sample_id: str, rc2: controller.EvidenceConstrainedDecision, rc3: controller.EvidenceConstrainedDecision) -> None:
    rule = PROTECTED[sample_id]
    for prefix in rule["families"]:
        if not any(code.startswith(prefix) for code in rc2.final_blocking_reasons):
            raise ReplayMismatch(f"{sample_id}.protected.baseline.{prefix}", "present", rc2.final_blocking_reasons)
        if not any(code.startswith(prefix) for code in rc3.final_blocking_reasons):
            raise ReplayMismatch(f"{sample_id}.protected.rc3.{prefix}", "present", rc3.final_blocking_reasons)
    hard = set(rc3.boundary_risks_after.hard_stop_categories)
    for category in rule["hard_categories"]:
        if category not in hard:
            raise ReplayMismatch(f"{sample_id}.protected.hard.{category}", True, sorted(hard))


def _frozen_sample(sample_id: str, section: str) -> FrozenSample:
    generation = json.loads(_one_line(section, "rc1_generation_audit_json"))
    required_generation = {
        "provider_attempt_count": 1,
        "application_regeneration_count": 0,
        "citation_retry_count": 0,
        "sdk_retry_count": 0,
        "wrapper_network_retry_count": 0,
        "cache_read_enabled": False,
        "cache_write_enabled": False,
        "protocol_sha256": PROTOCOL_SHA256,
        "sample_order": list(ORDER),
    }
    for key, expected in required_generation.items():
        _fail(f"{sample_id}.generation.{key}", expected, generation.get(key))
    blocks = {heading: _json_block(section, heading) for heading in JSON_BLOCKS}
    rc2_payload = blocks["rc2_acceptance_contract_json"]
    _fail(f"{sample_id}.contract", controller.RC2_ACCEPTANCE_CONTRACT_VERSION, rc2_payload.get("acceptance_contract_version"))
    _fail(f"{sample_id}.selected_provenance", "raw", rc2_payload.get("selected_answer_provenance", {}).get("selection"))
    alias_map, evidence = _aliases(section, sample_id)
    scope = _scope(section, alias_map, blocks["typed_support_expectations_json"], blocks["relation_licenses_json"])
    return FrozenSample(
        sample_id=sample_id,
        raw_answer=_answer_block(section, "method_raw_answer"),
        alias_map=alias_map,
        evidence_check=evidence,
        scope=scope,
        gate_context=_alias_line(section, "v3_2_gate_context"),
        prompt_global_id_leakage_terms=_alias_line(section, "prompt_global_id_leakage_terms"),
        stored={**blocks, "section": section},
    )


def _identity_gate() -> list[FrozenSample]:
    _fail("artifact.path", True, ARTIFACT.is_file())
    _fail("artifact.sha256", ARTIFACT_SHA256, _sha256(ARTIFACT))
    _fail("artifact.bytes", ARTIFACT_BYTES, ARTIFACT.stat().st_size)
    for path, expected in SOURCE_HASHES.items():
        _fail(f"source.sha256:{path.name}", expected, _sha256(path))
    artifact = ARTIFACT.read_text(encoding="utf-8")
    protocol = json.loads(_one_line(artifact, "rc1_generation_protocol_json"))
    _fail("protocol.sha256", PROTOCOL_SHA256, _one_line(artifact, "rc1_generation_protocol_sha256"))
    _fail("protocol.concurrency", 1, protocol.get("concurrency"))
    sections = _sample_sections(artifact)
    samples = [_frozen_sample(sample_id, sections[sample_id]) for sample_id in ORDER]
    _fail(
        "prompt_global_id_leakage_terms.persisted_none",
        {sample.sample_id: () for sample in samples},
        {sample.sample_id: sample.prompt_global_id_leakage_terms for sample in samples},
    )
    return samples


def _report_payload(status: str, *, identity: dict[str, Any], completed: list[dict[str, Any]], mismatch: ReplayMismatch | None) -> dict[str, Any]:
    return {
        "stage": "RC3_existing_RC2_fresh_artifact_bounded_replay_execution",
        "status": status,
        "artifact": {"path": str(ARTIFACT.relative_to(ROOT)), "sha256": ARTIFACT_SHA256, "bytes": ARTIFACT_BYTES},
        "source_hashes": {str(path.relative_to(ROOT)): digest for path, digest in SOURCE_HASHES.items()},
        "operation_counts": {"provider": 0, "retrieval": 0, "generation": 0, "dry_run": 0, "replay": 1},
        "identity": identity,
        "completed_samples": completed,
        "first_mismatch": None if mismatch is None else {"path": mismatch.path, "expected": mismatch.expected, "observed": mismatch.observed},
        "interpretation": "counterfactual controller replay of immutable RC2 provider output; not a provider pass, hold7 pass, stability result, or causal claim",
    }


def _atomic_write(payload: dict[str, Any]) -> None:
    if RESULT.exists():
        raise ReplayMismatch("result.path", "absent_before_manual_replay", str(RESULT))
    report = "# RC3 existing RC2 fresh-artifact bounded replay result\n\n```json\n" + json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2, default=str) + "\n```\n"
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=RESULT.parent, prefix=RESULT.name + ".", suffix=".tmp", delete=False) as handle:
        handle.write(report)
        temp = Path(handle.name)
    try:
        os.replace(temp, RESULT)
    except BaseException:
        temp.unlink(missing_ok=True)
        raise


def main() -> None:
    completed: list[dict[str, Any]] = []
    identity: dict[str, Any] = {"identity_gate": "not_completed", "json_blocks": 0}
    mismatch: ReplayMismatch | None = None
    try:
        samples = _identity_gate()
        identity = {
            "identity_gate": "pass",
            "sample_order": list(ORDER),
            "json_blocks": len(samples) * len(JSON_BLOCKS),
            "selected_provenance_raw": len(samples),
            "gate_context": {sample.sample_id: list(sample.gate_context) for sample in samples},
            "prompt_global_id_leakage_terms": {sample.sample_id: list(sample.prompt_global_id_leakage_terms) for sample in samples},
        }
        rc2_decisions: dict[str, tuple[controller.EvidenceConstrainedDecision, runner.CitationConstraintCheck]] = {}
        for sample in samples:
            decision, citation = _run(sample, RC2)
            _assert_rc2_baseline(sample, decision, citation)
            rc2_decisions[sample.sample_id] = (decision, citation)
            completed.append({"sample_id": sample.sample_id, "rc2_baseline": "pass"})
        for sample in samples:
            rc2, rc2_citation = rc2_decisions[sample.sample_id]
            rc3, rc3_citation = _run(sample, RC3)
            delta = _assert_rc3_delta(sample, rc2, rc2_citation, rc3, rc3_citation)
            _assert_protected(sample.sample_id, rc2, rc3)
            completed[-len(samples) + ORDER.index(sample.sample_id)].update({"rc3_counterfactual": "pass", "delta": delta, "rc2_decision": rc2.final_decision, "rc3_decision": rc3.final_decision})
        p03 = next(item for item in completed if item["sample_id"] == "P30_NEW_03")
        if p03["rc3_decision"] == controller.ACCEPTED:
            p03["counterfactual_interpretation"] = "accepted_under_counterfactual_RC3_replay_of_immutable_RC2_provider_output"
        payload = _report_payload("pass", identity=identity, completed=completed, mismatch=None)
    except ReplayMismatch as exc:
        mismatch = exc
        payload = _report_payload("failed_closed", identity=identity, completed=completed, mismatch=mismatch)
    except Exception as exc:
        mismatch = ReplayMismatch("unexpected_exception", "no_exception", f"{type(exc).__name__}: {exc}")
        payload = _report_payload("failed_closed", identity=identity, completed=completed, mismatch=mismatch)
    _atomic_write(payload)
    if mismatch is not None:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
