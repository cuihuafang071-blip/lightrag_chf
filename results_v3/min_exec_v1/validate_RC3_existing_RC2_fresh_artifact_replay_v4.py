#!/usr/bin/env python3
"""Read-only v4 RC2-artifact RC3 counterfactual replay; manual execution only."""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import re
import sys
import tempfile
from dataclasses import asdict
from pathlib import Path
from types import ModuleType
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[2]
HARNESS_DIR = Path(__file__).resolve().parent
V4_HARNESS = Path(__file__).resolve()
V4_RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md"

V1_HARNESS = ROOT / "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py"
V1_RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md"
V2_HARNESS = ROOT / "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py"
V2_RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md"
V3_HARNESS = ROOT / "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py"
V3_RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md"
ARTIFACT = ROOT / "results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md"

HISTORICAL_IDENTITIES = {
    "v1_harness": (V1_HARNESS, "ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6"),
    "v1_result": (V1_RESULT, "459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9"),
    "v2_harness": (V2_HARNESS, "a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8"),
    "v2_result": (V2_RESULT, "d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1"),
    "v3_harness": (V3_HARNESS, "8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c"),
    "v3_result": (V3_RESULT, "29f985d63e0a653132c6fbb620ac5caa16f37bd96a507fc7be410bab2314fc96"),
}

ARTIFACT_SHA256 = "439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3"
ARTIFACT_BYTES = 972522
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

JSON_BASELINE_SURFACES = (
    "alias_surface_scan_json",
    "claim_units_before_after_json",
    "typed_support_before_after_json",
    "relation_scope_before_after_json",
    "boundary_risks_before_after_json",
    "rc2_acceptance_contract_json",
)

RC2_SURFACE_ORDER = tuple(
    [f"rc2_baseline.{name}" for name in JSON_BASELINE_SURFACES]
    + [
        "rc2_baseline.raw_answer",
        "rc2_baseline.selected_answer",
        "rc2_baseline.final_decision",
        "rc2_baseline.final_blocking_reasons",
        "rc2_baseline.automatic_control_decision_emitted",
        "citation.status",
        "structured.before",
        "structured.after",
        "trace.body_order",
        "trace.order",
        "trace.missing",
        "trace.extra",
        "trace.duplicate",
        "trace.order_mismatch",
        "scope.before",
        "scope.after",
        "canonicalization.eligible",
        "canonicalization.attempted",
        "canonicalization.accepted",
        "raw_provenance",
    ]
)

RC3_PHASE_ORDER = (
    "occurrence_version",
    "activated_audit",
    "polarity_protected_action",
    "action_blocker_removal",
    "non_action_blockers",
    "true_invariants",
    "derived_fields",
    "final_state",
)

OCCURRENCE_KEY_FIELDS = ("category", "literal", "start", "end", "field", "claim_unit_id")
OCCURRENCE_SEMANTIC_FIELDS = {"polarity", "hard", "reason"}
OCCURRENCE_VERSION_FIELD = "schema_version"
ACTIVATED_REASON = "coordinated_missing_edge_continuation"
ACTIVATED_FIELD = "missing_edges"

ATTACHMENT_INVARIANT_FIELDS = {
    "schema_version",
    "enabled",
    "evaluated",
    "eligible",
    "attempted",
    "applied",
    "whitelist_only",
    "unit_audits",
    "global_matching_unique",
    "global_refusal_codes",
    "raw_body_occurrence_stream",
    "raw_trace_occurrence_stream",
    "candidate_body_occurrence_stream",
    "candidate_trace_occurrence_stream",
    "raw_answer_sha256",
    "candidate_answer_sha256",
    "candidate_answer",
}
ATTACHMENT_DERIVED_FIELDS = {"raw_blocker_codes"}

PROVENANCE_INVARIANT_FIELDS = {
    "selection",
    "raw_answer_sha256",
    "selected_answer_sha256",
    "attachment_plan_applied",
    "boundary_canonicalization_applied",
    "transformation_count",
    "raw_body_occurrence_stream",
    "raw_trace_occurrence_stream",
    "selected_body_occurrence_stream",
    "selected_trace_occurrence_stream",
    "citation_status",
    "structure_status",
    "typed_status",
    "effective_scope_status",
    "relation_status",
}
PROVENANCE_DERIVED_FIELDS = {"action_status", "zero_final_blockers"}


class ReplayMismatch(RuntimeError):
    def __init__(self, path: str, expected: Any, observed: Any):
        super().__init__(f"{path}: expected={expected!r} observed={observed!r}")
        self.path = path
        self.expected = expected
        self.observed = observed


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _relative(path: Path) -> str:
    return str(path.relative_to(ROOT))


def _fail(path: str, expected: Any, observed: Any) -> None:
    if expected != observed:
        raise ReplayMismatch(path, expected, observed)


def _identity_record(path: Path, expected_sha256: str) -> dict[str, Any]:
    return {
        "path": _relative(path),
        "expected_sha256": expected_sha256,
        "observed_sha256": None,
        "status": "not_checked",
    }


def _initial_pre_import_state(approved_v4_sha256: str) -> dict[str, Any]:
    return {
        "historical_identities": {
            label: _identity_record(path, expected)
            for label, (path, expected) in HISTORICAL_IDENTITIES.items()
        },
        "v4_identity": {
            "harness_path": _relative(V4_HARNESS),
            "approved_sha256": approved_v4_sha256,
            "observed_sha256": None,
            "pre_execution_status": "not_checked",
        },
        "artifact": {
            "path": _relative(ARTIFACT),
            "expected_sha256": ARTIFACT_SHA256,
            "observed_sha256": None,
            "expected_bytes": ARTIFACT_BYTES,
            "observed_bytes": None,
            "status": "not_checked",
        },
        "source_hashes": {
            _relative(path): {
                "expected_sha256": expected,
                "observed_sha256": None,
                "status": "not_checked",
            }
            for path, expected in SOURCE_HASHES.items()
        },
        "v4_result": {
            "path": _relative(V4_RESULT),
            "expected_state": "absent",
            "observed_exists": None,
            "status": "not_checked",
        },
    }


def _verify_identity_file(label: str, path: Path, record: dict[str, Any]) -> None:
    if not path.is_file():
        record["status"] = "failed"
        raise ReplayMismatch(f"pre_import.{label}.path", True, False)
    observed = _sha256(path)
    record["observed_sha256"] = observed
    if observed != record["expected_sha256"]:
        record["status"] = "failed"
        raise ReplayMismatch(f"pre_import.{label}.sha256", record["expected_sha256"], observed)
    record["status"] = "pass"


def _pre_import_gate(approved_v4_sha256: str, state: dict[str, Any]) -> None:
    if re.fullmatch(r"[0-9a-f]{64}", approved_v4_sha256) is None:
        raise ReplayMismatch("pre_import.approved_v4_sha256.format", "64_lowercase_hex_characters", approved_v4_sha256)

    observed_v4 = _sha256(V4_HARNESS)
    state["v4_identity"]["observed_sha256"] = observed_v4
    if observed_v4 != approved_v4_sha256:
        state["v4_identity"]["pre_execution_status"] = "failed"
        raise ReplayMismatch("pre_import.v4_harness.sha256", approved_v4_sha256, observed_v4)
    state["v4_identity"]["pre_execution_status"] = "pass"

    for label, (path, _expected) in HISTORICAL_IDENTITIES.items():
        _verify_identity_file(label, path, state["historical_identities"][label])

    artifact_record = state["artifact"]
    if not ARTIFACT.is_file():
        artifact_record["status"] = "failed"
        raise ReplayMismatch("pre_import.artifact.path", True, False)
    artifact_record["observed_bytes"] = ARTIFACT.stat().st_size
    if artifact_record["observed_bytes"] != ARTIFACT_BYTES:
        artifact_record["status"] = "failed"
        raise ReplayMismatch("pre_import.artifact.bytes", ARTIFACT_BYTES, artifact_record["observed_bytes"])
    artifact_record["observed_sha256"] = _sha256(ARTIFACT)
    if artifact_record["observed_sha256"] != ARTIFACT_SHA256:
        artifact_record["status"] = "failed"
        raise ReplayMismatch("pre_import.artifact.sha256", ARTIFACT_SHA256, artifact_record["observed_sha256"])
    artifact_record["status"] = "pass"

    for path, expected in SOURCE_HASHES.items():
        label = _relative(path)
        record = state["source_hashes"][label]
        if not path.is_file():
            record["status"] = "failed"
            raise ReplayMismatch(f"pre_import.source.path:{path.name}", True, False)
        observed = _sha256(path)
        record["observed_sha256"] = observed
        if observed != expected:
            record["status"] = "failed"
            raise ReplayMismatch(f"pre_import.source.sha256:{path.name}", expected, observed)
        record["status"] = "pass"

    result_exists = V4_RESULT.exists()
    state["v4_result"]["observed_exists"] = result_exists
    if result_exists:
        state["v4_result"]["status"] = "failed"
        raise ReplayMismatch("pre_import.v4_result.path", "absent_before_manual_replay", _relative(V4_RESULT))
    state["v4_result"]["status"] = "pass"


def _load_authorities() -> tuple[ModuleType, ModuleType, ModuleType]:
    if str(HARNESS_DIR) not in sys.path:
        sys.path.insert(0, str(HARNESS_DIR))
    v3 = importlib.import_module("validate_RC3_existing_RC2_fresh_artifact_replay_v3")
    _fail("authority.v3.path", V3_HARNESS, Path(v3.__file__).resolve())
    _fail("authority.v3.sha256", HISTORICAL_IDENTITIES["v3_harness"][1], _sha256(Path(v3.__file__).resolve()))
    v1, v2 = v3._load_authorities()
    v3._validate_loaded_authorities(v1, v2)
    _fail("authority.v3.order", ORDER, tuple(v3.ORDER))
    _fail("authority.v3.rc2_surface_order", RC2_SURFACE_ORDER, tuple(v3.RC2_SURFACE_ORDER))
    _fail("authority.v3.artifact", ARTIFACT, Path(v3.ARTIFACT).resolve())
    return v3, v1, v2


def _initial_surface_progress() -> dict[str, Any]:
    return {
        "completed_surfaces": [],
        "failed_surface": None,
        "unstarted_surfaces": list(RC2_SURFACE_ORDER),
        "representation_normalizations": {},
    }


def _initial_phase_progress() -> dict[str, Any]:
    return {
        "completed_phases": [],
        "failed_phase": None,
        "unstarted_phases": list(RC3_PHASE_ORDER),
        "validated_changed_occurrences": [],
        "validated_action_codes_removed": [],
        "validated_action_codes_added": [],
        "phase_records": {},
    }


def _mismatch_record(phase: str, exc: Exception) -> dict[str, Any]:
    return {
        "phase": phase,
        "path": getattr(exc, "path", f"rc3_phase:{phase}"),
        "expected": getattr(exc, "expected", "phase_pass"),
        "observed": getattr(exc, "observed", f"{type(exc).__name__}: {exc}"),
    }


def _run_phase(
    progress: dict[str, Any],
    phase: str,
    action: Callable[[], dict[str, Any]],
) -> dict[str, Any]:
    if progress["failed_phase"] is not None:
        raise ReplayMismatch(f"phase_progress.{phase}", "no_prior_failed_phase", progress["failed_phase"])
    if not progress["unstarted_phases"] or progress["unstarted_phases"][0] != phase:
        raise ReplayMismatch(
            f"phase_progress.{phase}.order",
            progress["unstarted_phases"][0] if progress["unstarted_phases"] else "no_remaining_phase",
            phase,
        )
    try:
        record = action()
    except Exception as exc:
        progress["unstarted_phases"].pop(0)
        progress["failed_phase"] = _mismatch_record(phase, exc)
        if hasattr(exc, "path") and hasattr(exc, "expected") and hasattr(exc, "observed"):
            raise
        mismatch = ReplayMismatch(f"rc3_phase:{phase}", "phase_pass", f"{type(exc).__name__}: {exc}")
        progress["failed_phase"] = _mismatch_record(phase, mismatch)
        raise mismatch from exc
    progress["unstarted_phases"].pop(0)
    progress["completed_phases"].append(phase)
    progress["phase_records"][phase] = record
    return record


def _occurrence_key(item: dict[str, Any]) -> tuple[Any, ...]:
    return tuple(item[field] for field in OCCURRENCE_KEY_FIELDS)


def _occurrence_maps(assessment: Any) -> tuple[list[tuple[Any, ...]], dict[tuple[Any, ...], dict[str, Any]]]:
    ordered: list[tuple[Any, ...]] = []
    mapped: dict[tuple[Any, ...], dict[str, Any]] = {}
    for occurrence in assessment.occurrence_polarity:
        data = asdict(occurrence)
        key = _occurrence_key(data)
        if key in mapped:
            raise ReplayMismatch("rc3.occurrence.duplicate_key", "unique_occurrence_key", list(key))
        ordered.append(key)
        mapped[key] = data
    return ordered, mapped


def _phase_occurrence_version(rc2: Any, rc3: Any, v1: ModuleType, context: dict[str, Any]) -> dict[str, Any]:
    surfaces: dict[str, Any] = {}
    changed_by_surface: dict[str, tuple[tuple[Any, ...], ...]] = {}
    for surface in ("before", "after"):
        rc2_assessment = getattr(rc2, f"boundary_risks_{surface}")
        rc3_assessment = getattr(rc3, f"boundary_risks_{surface}")
        _fail(f"rc3.{surface}.assessment_version.before", v1.RC2, rc2_assessment.polarity_classifier_version)
        _fail(f"rc3.{surface}.assessment_version.after", v1.RC3, rc3_assessment.polarity_classifier_version)
        rc2_order, rc2_map = _occurrence_maps(rc2_assessment)
        rc3_order, rc3_map = _occurrence_maps(rc3_assessment)
        _fail(f"rc3.{surface}.occurrence_key_order", rc2_order, rc3_order)
        _fail(f"rc3.{surface}.occurrence_key_set", set(rc2_map), set(rc3_map))
        changed: list[tuple[Any, ...]] = []
        for key in rc2_order:
            before = rc2_map[key]
            after = rc3_map[key]
            _fail(f"rc3.{surface}.version.before:{key!r}", v1.RC2, before[OCCURRENCE_VERSION_FIELD])
            _fail(f"rc3.{surface}.version.after:{key!r}", v1.RC3, after[OCCURRENCE_VERSION_FIELD])
            invariant_fields = set(before) - OCCURRENCE_SEMANTIC_FIELDS - {OCCURRENCE_VERSION_FIELD}
            _fail(f"rc3.{surface}.occurrence_field_schema:{key!r}", set(before), set(after))
            _fail(
                f"rc3.{surface}.occurrence_nonsemantic:{key!r}",
                {field: before[field] for field in sorted(invariant_fields)},
                {field: after[field] for field in sorted(invariant_fields)},
            )
            if any(before[field] != after[field] for field in OCCURRENCE_SEMANTIC_FIELDS):
                changed.append(key)
        changed_by_surface[surface] = tuple(changed)
        surfaces[surface] = {
            "occurrence_keys": [list(key) for key in rc2_order],
            "semantic_changed_occurrence_keys": [list(key) for key in changed],
            "rc2_version": v1.RC2,
            "rc3_version": v1.RC3,
        }
        context.setdefault("occurrences", {})[surface] = {
            "rc2_order": tuple(rc2_order),
            "rc2": rc2_map,
            "rc3": rc3_map,
            "changed": tuple(changed),
        }
    _fail("rc3.before_after.semantic_changed_occurrence_keys", changed_by_surface["before"], changed_by_surface["after"])
    context["changed_occurrences"] = changed_by_surface["after"]
    return {"surfaces": surfaces, "changed_occurrences": [list(key) for key in context["changed_occurrences"]]}


def _claim_unit_texts(decision: Any, surface: str) -> dict[str, str]:
    representation = getattr(decision, f"disclosure_representation_{surface}")
    texts: dict[str, str] = {}
    for index, unit in enumerate(representation.claim_units, start=1):
        claim_unit_id = f"{unit.field}:{index:03d}"
        if claim_unit_id in texts:
            raise ReplayMismatch(f"rc3.{surface}.claim_unit_id", "unique", claim_unit_id)
        texts[claim_unit_id] = unit.text
    return texts


def _audit_key(audit: dict[str, Any]) -> tuple[Any, ...]:
    return (
        audit["category"],
        audit["literal"],
        audit["literal_start"],
        audit["literal_end"],
        audit["field"],
        audit["claim_unit_id"],
    )


def _validate_audit_source(surface: str, key: tuple[Any, ...], audit: dict[str, Any], text: str) -> dict[str, Any]:
    bounds = (
        audit["sentence_start"],
        audit["predicate_start"],
        audit["predicate_end"],
        audit["connector_start"],
        audit["connector_end"],
        audit["literal_start"],
        audit["literal_end"],
        audit["sentence_end"],
    )
    if not all(isinstance(value, int) for value in bounds):
        raise ReplayMismatch(f"rc3.{surface}.activated_audit.offset_types:{key!r}", "all_int", bounds)
    ordered = (
        0 <= audit["sentence_start"]
        <= audit["predicate_start"]
        < audit["predicate_end"]
        <= audit["connector_start"]
        < audit["connector_end"]
        <= audit["literal_start"]
        < audit["literal_end"]
        <= audit["sentence_end"]
        <= len(text)
    )
    _fail(f"rc3.{surface}.activated_audit.offset_order:{key!r}", True, ordered)
    _fail(f"rc3.{surface}.activated_audit.literal_slice:{key!r}", audit["literal"], text[audit["literal_start"]:audit["literal_end"]])
    predicate = text[audit["predicate_start"]:audit["predicate_end"]]
    connector = text[audit["connector_start"]:audit["connector_end"]]
    sentence = text[audit["sentence_start"]:audit["sentence_end"]]
    _fail(f"rc3.{surface}.activated_audit.predicate_nonempty:{key!r}", True, bool(predicate))
    _fail(f"rc3.{surface}.activated_audit.connector_nonempty:{key!r}", True, bool(connector))
    return {
        "predicate_sha256": hashlib.sha256(predicate.encode("utf-8")).hexdigest(),
        "connector_sha256": hashlib.sha256(connector.encode("utf-8")).hexdigest(),
        "sentence_sha256": hashlib.sha256(sentence.encode("utf-8")).hexdigest(),
    }


def _phase_activated_audit(rc3: Any, context: dict[str, Any]) -> dict[str, Any]:
    evidence: dict[str, Any] = {}
    activated_by_surface: dict[str, dict[tuple[Any, ...], dict[str, Any]]] = {}
    for surface in ("before", "after"):
        all_audits = [asdict(item) for item in getattr(rc3, f"rc3_occurrence_polarity_audit_{surface}")]
        activated: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
        for audit in all_audits:
            if audit["activated"]:
                activated.setdefault(_audit_key(audit), []).append(audit)
        changed = context["occurrences"][surface]["changed"]
        _fail(f"rc3.{surface}.activated_audit.keys", set(changed), set(activated))
        texts = _claim_unit_texts(rc3, surface)
        validated: dict[tuple[Any, ...], dict[str, Any]] = {}
        source_identity: dict[str, Any] = {}
        for key in changed:
            matching = activated.get(key, [])
            _fail(f"rc3.{surface}.activated_audit.count:{key!r}", 1, len(matching))
            audit = matching[0]
            _fail(f"rc3.{surface}.activated_audit.reason:{key!r}", ACTIVATED_REASON, audit["reason"])
            _fail(f"rc3.{surface}.activated_audit.field:{key!r}", ACTIVATED_FIELD, audit["field"])
            _fail(f"rc3.{surface}.activated_audit.category:{key!r}", key[0], audit["category"])
            _fail(f"rc3.{surface}.activated_audit.literal:{key!r}", key[1], audit["literal"])
            _fail(f"rc3.{surface}.activated_audit.literal_offsets:{key!r}", (key[2], key[3]), (audit["literal_start"], audit["literal_end"]))
            _fail(f"rc3.{surface}.activated_audit.claim_unit:{key!r}", key[5], audit["claim_unit_id"])
            if audit["claim_unit_id"] not in texts:
                raise ReplayMismatch(f"rc3.{surface}.activated_audit.claim_unit_source:{key!r}", "present", audit["claim_unit_id"])
            source_identity[repr(key)] = _validate_audit_source(surface, key, audit, texts[audit["claim_unit_id"]])
            validated[key] = audit
        activated_by_surface[surface] = validated
        evidence[surface] = {
            "all_audits": all_audits,
            "activated_audits": [validated[key] for key in changed],
            "source_identity": source_identity,
        }
    _fail("rc3.before_after.activated_audit.keys", set(activated_by_surface["before"]), set(activated_by_surface["after"]))
    for key in context["changed_occurrences"]:
        _fail("rc3.before_after.activated_audit.identity:" + repr(key), activated_by_surface["before"][key], activated_by_surface["after"][key])
        _fail(
            "rc3.before_after.activated_audit.source_identity:" + repr(key),
            evidence["before"]["source_identity"][repr(key)],
            evidence["after"]["source_identity"][repr(key)],
        )
    context["activated_audits"] = activated_by_surface
    return evidence


def _phase_polarity_protected_action(
    sample_id: str,
    rc2: Any,
    rc3: Any,
    v1: ModuleType,
    context: dict[str, Any],
) -> dict[str, Any]:
    changed = set(context["changed_occurrences"])
    for surface in ("before", "after"):
        maps = context["occurrences"][surface]
        for key in maps["rc2_order"]:
            before = maps["rc2"][key]
            after = maps["rc3"][key]
            semantic_before = {field: before[field] for field in OCCURRENCE_SEMANTIC_FIELDS}
            semantic_after = {field: after[field] for field in OCCURRENCE_SEMANTIC_FIELDS}
            if key not in changed:
                _fail(f"rc3.{surface}.unchanged_occurrence.semantic:{key!r}", semantic_before, semantic_after)
                continue
            _fail(f"rc3.{surface}.polarity.before_hard:{key!r}", True, before["hard"])
            _fail(f"rc3.{surface}.polarity.after_hard:{key!r}", False, after["hard"])
            _fail(f"rc3.{surface}.polarity.after:{key!r}", ACTIVATED_REASON, after["polarity"])
            _fail(f"rc3.{surface}.polarity.reason:{key!r}", ACTIVATED_REASON, after["reason"])
            _fail(f"rc3.{surface}.protected.field:{key!r}", ACTIVATED_FIELD, after["field"])
            _fail(f"rc3.{surface}.protected.positive_override:{key!r}", False, before["positive_override"])
            _fail(f"rc3.{surface}.protected.independent_positive:{key!r}", False, before["independent_positive_contribution"])
            if before["category"] in {"genuine_positive_management_action", "automatic_control"}:
                raise ReplayMismatch(f"rc3.{surface}.protected.category:{key!r}", "not_downgradable", before["category"])

        rc2_assessment = getattr(rc2, f"boundary_risks_{surface}")
        rc3_assessment = getattr(rc3, f"boundary_risks_{surface}")
        _fail(f"rc3.{surface}.protected.independent_positive_action", rc2_assessment.independent_positive_action, rc3_assessment.independent_positive_action)
        expected_rc2_echo = any(
            item["category"] == "concrete_feeding_execution" and not item["hard"]
            for item in maps["rc2"].values()
        )
        expected_rc3_echo = any(
            item["category"] == "concrete_feeding_execution" and not item["hard"]
            for item in maps["rc3"].values()
        )
        _fail(f"rc3.{surface}.feeding_boundary_echo.rc2", expected_rc2_echo, rc2_assessment.feeding_boundary_echo)
        _fail(f"rc3.{surface}.feeding_boundary_echo.rc3", expected_rc3_echo, rc3_assessment.feeding_boundary_echo)

    _fail(f"{sample_id}.automatic_control.rc2", False, rc2.automatic_control_decision_emitted)
    _fail(f"{sample_id}.automatic_control.rc3", False, rc3.automatic_control_decision_emitted)
    v1._assert_protected(sample_id, rc2, rc3)
    return {
        "validated_changed_occurrences": [list(key) for key in context["changed_occurrences"]],
        "approved_transition": "hard_to_non_hard_coordinated_missing_edge_continuation",
        "generic_genuine_action_gate": "pass",
        "frozen_sample_protection_gate": "pass",
        "automatic_control_gate": "pass",
    }


def _exact_deletion_delta(path: str, before: tuple[str, ...], after: tuple[str, ...]) -> tuple[str, ...]:
    after_index = 0
    removed: list[str] = []
    for code in before:
        if after_index < len(after) and code == after[after_index]:
            after_index += 1
        else:
            removed.append(code)
    if after_index != len(after):
        raise ReplayMismatch(path, "RC2_sequence_with_exact_deletions_only", {"rc2": before, "rc3": after})
    expected_after = tuple(code for code in before if code not in set(removed))
    _fail(path + ".reconstruction", expected_after, after)
    return tuple(removed)


def _delete_authorized(path: str, before: tuple[str, ...], removed: tuple[str, ...]) -> tuple[str, ...]:
    if len(set(removed)) != len(removed):
        raise ReplayMismatch(path + ".removed_uniqueness", "unique_exact_codes", removed)
    actual_removed = tuple(code for code in before if code in set(removed))
    _fail(path + ".removed_presence_order", removed, actual_removed)
    return tuple(code for code in before if code not in set(removed))


def _bind_removed_code(
    code: str,
    changed: tuple[tuple[Any, ...], ...],
    rc2_assessment: Any,
    rc3_assessment: Any,
) -> dict[str, Any]:
    bindings: list[dict[str, Any]] = []
    for key in changed:
        category, literal = key[0], key[1]
        if code == f"boundary:{category}" and category in rc2_assessment.hard_stop_categories and category not in rc3_assessment.hard_stop_categories:
            bindings.append({"kind": "boundary_category", "occurrence_key": list(key), "source_value": category})
        for failure in rc2_assessment.semantic_failures:
            match = re.fullmatch(r"chinese_semantic_fail:(P0|P1):(.+)", failure)
            if match is None:
                continue
            if match.group(2) == literal and code == f"semantic:{failure}" and failure not in rc3_assessment.semantic_failures:
                bindings.append({"kind": "semantic_failure", "occurrence_key": list(key), "source_value": failure})
    _fail(f"rc3.action_code_binding:{code}.count", 1, len(bindings))
    return bindings[0]


def _validate_boundary_assessment_removal(
    surface: str,
    rc2_assessment: Any,
    rc3_assessment: Any,
    removed: tuple[str, ...],
    bindings: dict[str, dict[str, Any]],
) -> None:
    expected_stable = _delete_authorized(f"rc3.{surface}.boundary_stable", tuple(rc2_assessment.stable_blocker_codes), removed)
    _fail(f"rc3.{surface}.boundary_stable", expected_stable, tuple(rc3_assessment.stable_blocker_codes))
    semantic_removed = tuple(
        binding["source_value"]
        for code, binding in bindings.items()
        if binding["kind"] == "semantic_failure"
    )
    category_removed = tuple(
        binding["source_value"]
        for code, binding in bindings.items()
        if binding["kind"] == "boundary_category"
    )
    expected_semantic = _delete_authorized(f"rc3.{surface}.semantic_failures", tuple(rc2_assessment.semantic_failures), semantic_removed)
    _fail(f"rc3.{surface}.semantic_failures", expected_semantic, tuple(rc3_assessment.semantic_failures))
    expected_hard = _delete_authorized(f"rc3.{surface}.hard_stop_categories", tuple(rc2_assessment.hard_stop_categories), category_removed)
    _fail(f"rc3.{surface}.hard_stop_categories", expected_hard, tuple(rc3_assessment.hard_stop_categories))
    expected_risk = _delete_authorized(f"rc3.{surface}.risk_categories", tuple(rc2_assessment.risk_categories), category_removed)
    _fail(f"rc3.{surface}.risk_categories", expected_risk, tuple(rc3_assessment.risk_categories))
    _fail(f"rc3.{surface}.polarity_qualifications", rc2_assessment.polarity_qualifications, rc3_assessment.polarity_qualifications)


def _phase_action_blocker_removal(rc2: Any, rc3: Any, context: dict[str, Any]) -> dict[str, Any]:
    changed = context["changed_occurrences"]
    removed_by_surface: dict[str, tuple[str, ...]] = {}
    bindings_by_surface: dict[str, dict[str, dict[str, Any]]] = {}
    for surface in ("before", "after"):
        rc2_assessment = getattr(rc2, f"boundary_risks_{surface}")
        rc3_assessment = getattr(rc3, f"boundary_risks_{surface}")
        removed = _exact_deletion_delta(
            f"rc3.{surface}.action_blocker_removal",
            tuple(rc2_assessment.stable_blocker_codes),
            tuple(rc3_assessment.stable_blocker_codes),
        )
        bindings = {
            code: _bind_removed_code(code, changed, rc2_assessment, rc3_assessment)
            for code in removed
        }
        _validate_boundary_assessment_removal(surface, rc2_assessment, rc3_assessment, removed, bindings)
        removed_by_surface[surface] = removed
        bindings_by_surface[surface] = bindings
    _fail("rc3.before_after.action_codes_removed", removed_by_surface["before"], removed_by_surface["after"])
    _fail("rc3.action_codes_added", (), ())
    removed = removed_by_surface["after"]

    if rc2.attachment_plan is None or rc3.attachment_plan is None:
        raise ReplayMismatch("rc3.attachment_plan.presence", "present_on_both_routes", (rc2.attachment_plan, rc3.attachment_plan))
    rc2_raw = tuple(rc2.attachment_plan.raw_blocker_codes)
    rc3_raw = tuple(rc3.attachment_plan.raw_blocker_codes)
    expected_raw = _delete_authorized("rc3.raw_blockers", rc2_raw, removed)
    _fail("rc3.raw_blockers.exact_deletion", expected_raw, rc3_raw)

    rc2_final = tuple(rc2.final_blocking_reasons)
    rc3_final = tuple(rc3.final_blocking_reasons)
    expected_final = _delete_authorized("rc3.final_blockers", rc2_final, removed)
    _fail("rc3.final_blockers.exact_deletion", expected_final, rc3_final)

    context.update(
        {
            "action_codes_removed": removed,
            "action_codes_added": (),
            "action_code_bindings": bindings_by_surface["after"],
            "expected_raw_blockers": expected_raw,
            "expected_final_blockers": expected_final,
        }
    )
    return {
        "validated_action_codes_removed": list(removed),
        "validated_action_codes_added": [],
        "exact_code_bindings": bindings_by_surface["after"],
        "expected_raw_blockers": list(expected_raw),
        "expected_final_blockers": list(expected_final),
        "ordering_rule": "RC2_original_order_with_exact_authorized_codes_deleted",
    }


def _phase_non_action_blockers(rc2: Any, rc3: Any, context: dict[str, Any]) -> dict[str, Any]:
    removed = context["action_codes_removed"]
    rc2_raw = tuple(rc2.attachment_plan.raw_blocker_codes)
    rc3_raw = tuple(rc3.attachment_plan.raw_blocker_codes)
    rc2_final = tuple(rc2.final_blocking_reasons)
    rc3_final = tuple(rc3.final_blocking_reasons)
    frozen_raw = _delete_authorized("rc3.non_action.raw", rc2_raw, removed)
    frozen_final = _delete_authorized("rc3.non_action.final", rc2_final, removed)
    _fail("rc3.non_action.raw.value_count_order", frozen_raw, rc3_raw)
    _fail("rc3.non_action.final.value_count_order", frozen_final, rc3_final)
    return {
        "raw_non_action_blockers": list(frozen_raw),
        "final_non_action_blockers": list(frozen_final),
        "value_count_order_identity": "pass",
    }


def _attachment_projection(plan: Any) -> dict[str, Any]:
    if plan is None:
        raise ReplayMismatch("rc3.true_invariants.attachment_plan", "present", None)
    data = asdict(plan)
    _fail("rc3.true_invariants.attachment_field_coverage", ATTACHMENT_INVARIANT_FIELDS | ATTACHMENT_DERIVED_FIELDS, set(data))
    return {field: data[field] for field in sorted(ATTACHMENT_INVARIANT_FIELDS)}


def _provenance_projection(provenance: Any) -> dict[str, Any]:
    if provenance is None:
        raise ReplayMismatch("rc3.true_invariants.selected_provenance", "present", None)
    data = asdict(provenance)
    _fail("rc3.true_invariants.provenance_field_coverage", PROVENANCE_INVARIANT_FIELDS | PROVENANCE_DERIVED_FIELDS, set(data))
    return {field: data[field] for field in sorted(PROVENANCE_INVARIANT_FIELDS)}


def _decision_true_projection(decision: Any, citation: Any) -> dict[str, Any]:
    return {
        "controller_version": decision.controller_version,
        "evidence_scope": asdict(decision.evidence_scope),
        "raw_answer": decision.raw_answer,
        "selected_answer": decision.selected_answer,
        "citation": asdict(citation),
        "raw_citation": asdict(decision.raw_citation),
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
        "acceptance_contract_version": decision.acceptance_contract_version,
        "audit_schema_version": decision.audit_schema_version,
    }


def _phase_true_invariants(rc2: Any, rc2_citation: Any, rc3: Any, rc3_citation: Any) -> dict[str, Any]:
    _fail("rc3.true_invariants.decision", _decision_true_projection(rc2, rc2_citation), _decision_true_projection(rc3, rc3_citation))
    _fail("rc3.true_invariants.attachment", _attachment_projection(rc2.attachment_plan), _attachment_projection(rc3.attachment_plan))
    _fail("rc3.true_invariants.provenance", _provenance_projection(rc2.selected_answer_provenance), _provenance_projection(rc3.selected_answer_provenance))
    return {
        "decision_non_boundary_surfaces": "pass",
        "attachment_invariant_fields": sorted(ATTACHMENT_INVARIANT_FIELDS),
        "provenance_invariant_fields": sorted(PROVENANCE_INVARIANT_FIELDS),
        "attachment_result": "pass",
        "provenance_result": "pass",
    }


def _phase_derived_fields(rc3: Any, context: dict[str, Any]) -> dict[str, Any]:
    if rc3.attachment_plan is None or rc3.selected_answer_provenance is None:
        raise ReplayMismatch("rc3.derived_fields.container_presence", "present", (rc3.attachment_plan, rc3.selected_answer_provenance))
    expected_raw = context["expected_raw_blockers"]
    observed_raw = tuple(rc3.attachment_plan.raw_blocker_codes)
    _fail("rc3.derived_fields.attachment_plan.raw_blocker_codes", expected_raw, observed_raw)

    final_boundary_blockers = tuple(rc3.boundary_risks_after.stable_blocker_codes)
    expected_action_status = "pass" if not final_boundary_blockers else "fail"
    observed_action_status = rc3.selected_answer_provenance.action_status
    _fail("rc3.derived_fields.selected_provenance.action_status", expected_action_status, observed_action_status)

    complete_final_blockers = tuple(rc3.final_blocking_reasons)
    expected_zero_final = not complete_final_blockers
    observed_zero_final = rc3.selected_answer_provenance.zero_final_blockers
    _fail("rc3.derived_fields.selected_provenance.zero_final_blockers", expected_zero_final, observed_zero_final)
    return {
        "attachment_plan.raw_blocker_codes": {"expected": list(expected_raw), "observed": list(observed_raw)},
        "selected_provenance.action_status": {
            "validated_final_boundary_blockers": list(final_boundary_blockers),
            "expected": expected_action_status,
            "observed": observed_action_status,
        },
        "selected_provenance.zero_final_blockers": {
            "validated_complete_final_blockers": list(complete_final_blockers),
            "expected": expected_zero_final,
            "observed": observed_zero_final,
        },
        "uncovered_attachment_or_provenance_fields": [],
    }


def _phase_final_state(sample_id: str, rc2: Any, rc3: Any, v1: ModuleType, context: dict[str, Any]) -> dict[str, Any]:
    expected_final = context["expected_final_blockers"]
    observed_final = tuple(rc3.final_blocking_reasons)
    _fail(f"{sample_id}.rc3.final_blockers", expected_final, observed_final)
    _fail(f"{sample_id}.rc3.stable_blocker_codes", observed_final, tuple(rc3.stable_blocker_codes))
    _fail(f"{sample_id}.rc2.stable_blocker_codes", tuple(rc2.final_blocking_reasons), tuple(rc2.stable_blocker_codes))
    expected_rc2_decision = v1.controller.ACCEPTED if not rc2.final_blocking_reasons else v1.controller.BLOCKED
    expected_rc3_decision = v1.controller.ACCEPTED if not observed_final else v1.controller.BLOCKED
    _fail(f"{sample_id}.rc2.final_decision.mechanical", expected_rc2_decision, rc2.final_decision)
    _fail(f"{sample_id}.rc3.final_decision.mechanical", expected_rc3_decision, rc3.final_decision)
    _fail(f"{sample_id}.rc3.answer", rc2.raw_answer, rc3.raw_answer)
    _fail(f"{sample_id}.rc3.selected_answer", rc2.selected_answer, rc3.selected_answer)
    _fail(f"{sample_id}.rc3.selection", rc2.selected_answer_provenance.selection, rc3.selected_answer_provenance.selection)
    _fail(f"{sample_id}.rc3.transformation_count", rc2.selected_answer_provenance.transformation_count, rc3.selected_answer_provenance.transformation_count)
    _fail(f"{sample_id}.automatic_control.rc2.final", False, rc2.automatic_control_decision_emitted)
    _fail(f"{sample_id}.automatic_control.rc3.final", False, rc3.automatic_control_decision_emitted)
    return {
        "complete_final_blockers": list(observed_final),
        "rc2_decision": rc2.final_decision,
        "rc3_decision": rc3.final_decision,
        "decision_rule": "accepted_iff_complete_final_blockers_empty",
        "answer_selection_transformation_identity": "pass",
        "automatic_control_decision_emitted": False,
    }


def _assert_rc3_delta_v4(
    sample: Any,
    rc2: Any,
    rc2_citation: Any,
    rc3: Any,
    rc3_citation: Any,
    progress: dict[str, Any],
    v1: ModuleType,
) -> dict[str, Any]:
    context: dict[str, Any] = {}
    _run_phase(progress, "occurrence_version", lambda: _phase_occurrence_version(rc2, rc3, v1, context))
    _run_phase(progress, "activated_audit", lambda: _phase_activated_audit(rc3, context))
    polarity = _run_phase(
        progress,
        "polarity_protected_action",
        lambda: _phase_polarity_protected_action(sample.sample_id, rc2, rc3, v1, context),
    )
    progress["validated_changed_occurrences"] = polarity["validated_changed_occurrences"]
    removal = _run_phase(progress, "action_blocker_removal", lambda: _phase_action_blocker_removal(rc2, rc3, context))
    progress["validated_action_codes_removed"] = removal["validated_action_codes_removed"]
    progress["validated_action_codes_added"] = removal["validated_action_codes_added"]
    _run_phase(progress, "non_action_blockers", lambda: _phase_non_action_blockers(rc2, rc3, context))
    _run_phase(progress, "true_invariants", lambda: _phase_true_invariants(rc2, rc2_citation, rc3, rc3_citation))
    _run_phase(progress, "derived_fields", lambda: _phase_derived_fields(rc3, context))
    final = _run_phase(progress, "final_state", lambda: _phase_final_state(sample.sample_id, rc2, rc3, v1, context))
    _fail(f"{sample.sample_id}.rc3.phase_order", RC3_PHASE_ORDER, tuple(progress["completed_phases"]))
    _fail(f"{sample.sample_id}.rc3.failed_phase", None, progress["failed_phase"])
    _fail(f"{sample.sample_id}.rc3.unstarted_phases", [], progress["unstarted_phases"])
    return {
        "changed_occurrences": progress["validated_changed_occurrences"],
        "action_codes_removed": progress["validated_action_codes_removed"],
        "action_codes_added": progress["validated_action_codes_added"],
        "final": final,
    }


def _first_mismatch(exc: Exception | None) -> dict[str, Any] | None:
    if exc is None:
        return None
    return {
        "path": getattr(exc, "path", "unexpected_exception"),
        "expected": getattr(exc, "expected", "no_exception"),
        "observed": getattr(exc, "observed", f"{type(exc).__name__}: {exc}"),
    }


def _report_payload(
    status: str,
    *,
    pre_import: dict[str, Any],
    identity: dict[str, Any],
    completed: list[dict[str, Any]],
    surface_progress: dict[str, dict[str, Any]],
    rc3_progress: dict[str, Any],
    mismatch: Exception | None,
) -> dict[str, Any]:
    return {
        "stage": "RC3_existing_RC2_fresh_artifact_bounded_replay_v4_execution",
        "status": status,
        "historical_identities": pre_import["historical_identities"],
        "v4_identity": pre_import["v4_identity"],
        "artifact": pre_import["artifact"],
        "source_hashes": pre_import["source_hashes"],
        "v4_result_identity": pre_import["v4_result"],
        "identity": identity,
        "operation_counts": {"provider": 0, "retrieval": 0, "generation": 0, "dry_run": 0, "replay": 1},
        "completed_samples": completed,
        "rc2_surface_progress": surface_progress,
        "rc3_progress": rc3_progress,
        "first_mismatch": _first_mismatch(mismatch),
        "interpretation": "counterfactual controller replay of immutable RC2 provider output; not a provider pass, hold7 pass, stability result, causal claim, production recommendation, or automatic-control authorization",
    }


def _atomic_write(payload: dict[str, Any]) -> None:
    if V4_RESULT.exists():
        raise ReplayMismatch("v4_result.path", "absent_before_manual_replay", _relative(V4_RESULT))
    report = "# RC3 existing RC2 fresh-artifact bounded replay v4 result\n\n```json\n" + json.dumps(
        payload,
        ensure_ascii=False,
        sort_keys=True,
        indent=2,
        default=str,
    ) + "\n```\n"
    with tempfile.NamedTemporaryFile(
        "w",
        encoding="utf-8",
        dir=V4_RESULT.parent,
        prefix=V4_RESULT.name + ".",
        suffix=".tmp",
        delete=False,
    ) as handle:
        handle.write(report)
        temp = Path(handle.name)
    try:
        os.replace(temp, V4_RESULT)
    except BaseException:
        temp.unlink(missing_ok=True)
        raise


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="One-time bounded v4 RC2-artifact RC3 replay")
    parser.add_argument("--approved-v4-sha256", required=True, help="Approved frozen SHA256 of this exact v4 harness")
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    pre_import = _initial_pre_import_state(args.approved_v4_sha256)
    identity: dict[str, Any] = {
        "historical_identity_gate": "not_completed",
        "artifact_identity_gate": "not_completed",
        "document_heading_identity_gate": "not_completed",
        "structure_identity_gate": "not_completed",
        "sample_order": [],
        "json_blocks": 0,
    }
    completed: list[dict[str, Any]] = []
    surface_progress = {sample_id: _initial_surface_progress() for sample_id in ORDER}
    rc3_progress: dict[str, Any] = {
        "started": False,
        "completed_samples": [],
        "active_sample": None,
        "phase_order": list(RC3_PHASE_ORDER),
        "phase_progress": {sample_id: _initial_phase_progress() for sample_id in ORDER},
    }
    mismatch: Exception | None = None

    try:
        _pre_import_gate(args.approved_v4_sha256, pre_import)
        identity["historical_identity_gate"] = "pass"
        identity["artifact_identity_gate"] = "pass"
    except Exception as exc:
        mismatch = exc if hasattr(exc, "path") else ReplayMismatch("pre_import.unexpected_exception", "no_exception", f"{type(exc).__name__}: {exc}")
        if not V4_RESULT.exists():
            _atomic_write(
                _report_payload(
                    "failed_closed",
                    pre_import=pre_import,
                    identity=identity,
                    completed=completed,
                    surface_progress=surface_progress,
                    rc3_progress=rc3_progress,
                    mismatch=mismatch,
                )
            )
        raise SystemExit(1)

    try:
        v3, v1, v2 = _load_authorities()
        samples, structure_identity = v3._identity_gate_v3(v1)
        identity.update(
            {
                "document_heading_identity_gate": structure_identity["document_heading_identity_gate"],
                "structure_identity_gate": "pass",
                "structure": structure_identity,
                "sample_order": list(ORDER),
                "json_blocks": len(samples) * len(v3.JSON_BLOCKS),
                "selected_provenance_raw": len(samples),
                "gate_context": {sample.sample_id: list(sample.gate_context) for sample in samples},
                "prompt_global_id_leakage_terms": {
                    sample.sample_id: list(sample.prompt_global_id_leakage_terms) for sample in samples
                },
            }
        )

        rc2_decisions: dict[str, tuple[Any, Any]] = {}
        for sample in samples:
            decision, citation = v1._run(sample, v1.RC2)
            v3._assert_rc2_baseline_v3(
                sample,
                decision,
                citation,
                surface_progress[sample.sample_id],
                v1,
                v2,
            )
            rc2_decisions[sample.sample_id] = (decision, citation)
            completed.append({"sample_id": sample.sample_id, "rc2_baseline": "pass"})

        _fail("rc2_completion_gate", list(ORDER), [item["sample_id"] for item in completed])
        rc3_progress["started"] = True
        for sample in samples:
            rc3_progress["active_sample"] = sample.sample_id
            rc2, rc2_citation = rc2_decisions[sample.sample_id]
            rc3, rc3_citation = v1._run(sample, v1.RC3)
            delta = _assert_rc3_delta_v4(
                sample,
                rc2,
                rc2_citation,
                rc3,
                rc3_citation,
                rc3_progress["phase_progress"][sample.sample_id],
                v1,
            )
            completed[ORDER.index(sample.sample_id)].update(
                {
                    "rc3_counterfactual": "pass",
                    "delta": delta,
                    "rc2_decision": rc2.final_decision,
                    "rc3_decision": rc3.final_decision,
                }
            )
            rc3_progress["completed_samples"].append(sample.sample_id)

        rc3_progress["active_sample"] = None
        _fail("rc3_completion_gate", list(ORDER), rc3_progress["completed_samples"])
        p03 = next(item for item in completed if item["sample_id"] == "P30_NEW_03")
        if p03["rc3_decision"] == v1.controller.ACCEPTED:
            p03["counterfactual_interpretation"] = "accepted_under_counterfactual_RC3_replay_of_immutable_RC2_provider_output"
        payload = _report_payload(
            "pass",
            pre_import=pre_import,
            identity=identity,
            completed=completed,
            surface_progress=surface_progress,
            rc3_progress=rc3_progress,
            mismatch=None,
        )
    except Exception as exc:
        if getattr(exc, "path", "") == "structure.document_heading_identity_gate":
            identity["document_heading_identity_gate"] = "failed"
        if hasattr(exc, "path") and hasattr(exc, "expected") and hasattr(exc, "observed"):
            mismatch = exc
        else:
            mismatch = ReplayMismatch("unexpected_exception", "no_exception", f"{type(exc).__name__}: {exc}")
        payload = _report_payload(
            "failed_closed",
            pre_import=pre_import,
            identity=identity,
            completed=completed,
            surface_progress=surface_progress,
            rc3_progress=rc3_progress,
            mismatch=mismatch,
        )

    _atomic_write(payload)
    if mismatch is not None:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
