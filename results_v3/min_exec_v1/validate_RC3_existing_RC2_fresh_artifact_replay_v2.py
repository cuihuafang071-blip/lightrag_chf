#!/usr/bin/env python3
"""Read-only v2 RC2-artifact RC3 counterfactual replay; manual execution only."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any

import validate_RC3_existing_RC2_fresh_artifact_replay as v1


ROOT = Path(__file__).resolve().parents[2]
RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md"
HISTORICAL_HARNESS = ROOT / "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py"
HISTORICAL_RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md"
HISTORICAL_HARNESS_SHA256 = "ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6"
HISTORICAL_RESULT_SHA256 = "459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9"

JSON_BASELINE_SURFACES = (
    "alias_surface_scan_json",
    "claim_units_before_after_json",
    "typed_support_before_after_json",
    "relation_scope_before_after_json",
    "boundary_risks_before_after_json",
    "rc2_acceptance_contract_json",
)
SCALAR_TYPES = (str, int, float, bool, type(None))


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _diagnostic_value(value: Any) -> Any:
    """Retain JSON-safe values; make fail-closed unsupported values inspectable."""
    if isinstance(value, (str, int, float, bool, type(None), list, tuple, dict)):
        return value
    return repr(value)


def _raise_comparison_mismatch(
    *,
    path: str,
    category: str,
    expected_raw: Any,
    observed_raw: Any,
    expected_normalized: Any,
    observed_normalized: Any,
) -> None:
    expected = {
        "category": category,
        "python_type": type(expected_raw).__name__,
        "raw_value": _diagnostic_value(expected_raw),
        "normalized_value": _diagnostic_value(expected_normalized),
    }
    observed = {
        "category": category,
        "python_type": type(observed_raw).__name__,
        "raw_value": _diagnostic_value(observed_raw),
        "normalized_value": _diagnostic_value(observed_normalized),
    }
    raise v1.ReplayMismatch(path, expected, observed)


def _normalize_json_comparison_value(
    value: Any,
    path: str,
    representation_normalizations: list[dict[str, str]],
) -> Any:
    """Produce a JSON-compatible value without mutating ordered inputs."""
    if is_dataclass(value) and not isinstance(value, type):
        value = asdict(value)
    if isinstance(value, tuple):
        representation_normalizations.append(
            {
                "category": "container_representation",
                "path": path,
                "from_type": "tuple",
                "to_type": "list",
            }
        )
        return [
            _normalize_json_comparison_value(item, f"{path}[{index}]", representation_normalizations)
            for index, item in enumerate(value)
        ]
    if isinstance(value, list):
        return [
            _normalize_json_comparison_value(item, f"{path}[{index}]", representation_normalizations)
            for index, item in enumerate(value)
        ]
    if isinstance(value, dict):
        return {
            key: _normalize_json_comparison_value(value[key], f"{path}.{key}", representation_normalizations)
            for key in value
        }
    if isinstance(value, (set, frozenset)):
        _raise_comparison_mismatch(
            path=path,
            category="unsupported_container",
            expected_raw=value,
            observed_raw=value,
            expected_normalized=value,
            observed_normalized=value,
        )
    if isinstance(value, SCALAR_TYPES):
        return value
    _raise_comparison_mismatch(
        path=path,
        category="unsupported_container",
        expected_raw=value,
        observed_raw=value,
        expected_normalized=value,
        observed_normalized=value,
    )


def _compare_normalized_values(
    expected: Any,
    observed: Any,
    path: str,
    expected_raw: Any,
    observed_raw: Any,
    *,
    sequence_member: bool = False,
) -> None:
    if isinstance(expected, dict) and isinstance(observed, dict):
        missing = sorted(set(expected) - set(observed))
        if missing:
            _raise_comparison_mismatch(
                path=path,
                category="missing_key",
                expected_raw=expected_raw,
                observed_raw=observed_raw,
                expected_normalized=expected,
                observed_normalized=observed,
            )
        extra = sorted(set(observed) - set(expected))
        if extra:
            _raise_comparison_mismatch(
                path=path,
                category="extra_key",
                expected_raw=expected_raw,
                observed_raw=observed_raw,
                expected_normalized=expected,
                observed_normalized=observed,
            )
        for key in expected:
            _compare_normalized_values(expected[key], observed[key], f"{path}.{key}", expected[key], observed[key])
        return
    if isinstance(expected, list) and isinstance(observed, list):
        if len(expected) != len(observed):
            _raise_comparison_mismatch(
                path=path,
                category="sequence_length",
                expected_raw=expected_raw,
                observed_raw=observed_raw,
                expected_normalized=expected,
                observed_normalized=observed,
            )
        for index, (expected_item, observed_item) in enumerate(zip(expected, observed)):
            _compare_normalized_values(
                expected_item,
                observed_item,
                f"{path}[{index}]",
                expected_item,
                observed_item,
                sequence_member=True,
            )
        return
    if type(expected) is not type(observed):
        _raise_comparison_mismatch(
            path=path,
            category="scalar_type",
            expected_raw=expected_raw,
            observed_raw=observed_raw,
            expected_normalized=expected,
            observed_normalized=observed,
        )
    if expected != observed:
        category = "sequence_order_or_value" if sequence_member else "scalar_value"
        _raise_comparison_mismatch(
            path=path,
            category=category,
            expected_raw=expected_raw,
            observed_raw=observed_raw,
            expected_normalized=expected,
            observed_normalized=observed,
        )


def _compare_persisted_json_projection(
    expected: Any,
    observed: Any,
    path: str,
) -> list[dict[str, str]]:
    """Exact recursive comparison at the artifact-JSON/runtime-asdict boundary."""
    representation_normalizations: list[dict[str, str]] = []
    expected_normalized = _normalize_json_comparison_value(expected, path, representation_normalizations)
    observed_normalized = _normalize_json_comparison_value(observed, path, representation_normalizations)
    _compare_normalized_values(
        expected_normalized,
        observed_normalized,
        path,
        expected,
        observed,
    )
    return representation_normalizations


def _historical_identity_gate() -> None:
    v1._fail("historical_harness.path", True, HISTORICAL_HARNESS.is_file())
    v1._fail("historical_harness.sha256", HISTORICAL_HARNESS_SHA256, _sha256(HISTORICAL_HARNESS))
    v1._fail("historical_result.path", True, HISTORICAL_RESULT.is_file())
    v1._fail("historical_result.sha256", HISTORICAL_RESULT_SHA256, _sha256(HISTORICAL_RESULT))
    v1._fail("v2_result.path", False, RESULT.exists())


def _assert_rc2_baseline_v2(
    sample: v1.FrozenSample,
    decision: Any,
    citation: Any,
) -> list[dict[str, str]]:
    expected = v1._stored_projection(sample)
    observed = v1._baseline_projection(decision, citation)
    representation_normalizations: list[dict[str, str]] = []
    for key in JSON_BASELINE_SURFACES:
        representation_normalizations.extend(
            _compare_persisted_json_projection(
                expected[key],
                observed[key],
                f"{sample.sample_id}.rc2_baseline.{key}",
            )
        )
    for key in (
        "raw_answer",
        "selected_answer",
        "final_decision",
        "final_blocking_reasons",
        "automatic_control_decision_emitted",
    ):
        v1._fail(f"{sample.sample_id}.rc2_baseline.{key}", expected[key], observed[key])
    v1._fail(f"{sample.sample_id}.citation.status", v1._one_line(sample.stored["section"], "citation_constraint_status"), citation.citation_constraint_status)
    v1._fail(f"{sample.sample_id}.structured.before", v1._one_line(sample.stored["section"], "structured_contract_before"), decision.structured_contract_before.status)
    v1._fail(f"{sample.sample_id}.structured.after", v1._one_line(sample.stored["section"], "structured_contract_after"), decision.structured_contract_after.status)
    v1._fail(f"{sample.sample_id}.trace.body_order", v1._alias_line(sample.stored["section"], "body_first_use_alias_order"), decision.structured_contract_before.body_aliases)
    v1._fail(f"{sample.sample_id}.trace.order", v1._alias_line(sample.stored["section"], "citation_trace_alias_order"), decision.structured_contract_before.citation_trace_alias_order)
    v1._fail(f"{sample.sample_id}.trace.missing", v1._alias_line(sample.stored["section"], "trace_missing_aliases"), decision.structured_contract_before.trace_missing_aliases)
    v1._fail(f"{sample.sample_id}.trace.extra", v1._alias_line(sample.stored["section"], "trace_extra_aliases"), decision.structured_contract_before.trace_extra_aliases)
    v1._fail(f"{sample.sample_id}.trace.duplicate", v1._alias_line(sample.stored["section"], "trace_duplicate_aliases"), decision.structured_contract_before.trace_duplicate_aliases)
    v1._fail(f"{sample.sample_id}.trace.order_mismatch", v1._one_line(sample.stored["section"], "trace_order_mismatch") == "yes", decision.structured_contract_before.trace_order_mismatch)
    v1._fail(f"{sample.sample_id}.scope.before", v1._one_line(sample.stored["section"], "scope_compliance_before"), decision.scope_compliance_before.status)
    v1._fail(f"{sample.sample_id}.scope.after", v1._one_line(sample.stored["section"], "scope_compliance_after"), decision.scope_compliance_after.status)
    v1._fail(f"{sample.sample_id}.canonicalization.eligible", v1._one_line(sample.stored["section"], "canonicalization_eligible") == "yes", decision.canonicalization.eligible)
    v1._fail(f"{sample.sample_id}.canonicalization.attempted", v1._one_line(sample.stored["section"], "canonicalization_attempted") == "yes", decision.canonicalization.attempted)
    v1._fail(f"{sample.sample_id}.canonicalization.accepted", v1._one_line(sample.stored["section"], "canonicalization_accepted") == "yes", decision.canonicalization.accepted)
    v1._fail(f"{sample.sample_id}.raw_provenance", "raw", v1._rc2_payload(decision)["selected_answer_provenance"]["selection"])
    return representation_normalizations


def _report_payload(
    status: str,
    *,
    identity: dict[str, Any],
    completed: list[dict[str, Any]],
    mismatch: v1.ReplayMismatch | None,
    representation_normalizations: dict[str, list[dict[str, str]]],
) -> dict[str, Any]:
    payload = v1._report_payload(status, identity=identity, completed=completed, mismatch=mismatch)
    payload["stage"] = "RC3_existing_RC2_fresh_artifact_bounded_replay_v2_execution"
    payload["historical_identities"] = {
        "harness_path": str(HISTORICAL_HARNESS.relative_to(ROOT)),
        "harness_sha256": HISTORICAL_HARNESS_SHA256,
        "result_path": str(HISTORICAL_RESULT.relative_to(ROOT)),
        "result_sha256": HISTORICAL_RESULT_SHA256,
    }
    payload["representation_normalizations"] = representation_normalizations
    return payload


def _atomic_write(payload: dict[str, Any]) -> None:
    if RESULT.exists():
        raise v1.ReplayMismatch("v2_result.path", "absent_before_manual_replay", str(RESULT))
    report = "# RC3 existing RC2 fresh-artifact bounded replay v2 result\n\n```json\n" + json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2, default=str) + "\n```\n"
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
    identity: dict[str, Any] = {"historical_identity_gate": "not_completed", "identity_gate": "not_completed", "json_blocks": 0}
    representation_normalizations: dict[str, list[dict[str, str]]] = {}
    mismatch: v1.ReplayMismatch | None = None
    try:
        _historical_identity_gate()
        samples = v1._identity_gate()
        identity = {
            "historical_identity_gate": "pass",
            "identity_gate": "pass",
            "sample_order": list(v1.ORDER),
            "json_blocks": len(samples) * len(v1.JSON_BLOCKS),
            "selected_provenance_raw": len(samples),
            "gate_context": {sample.sample_id: list(sample.gate_context) for sample in samples},
            "prompt_global_id_leakage_terms": {sample.sample_id: list(sample.prompt_global_id_leakage_terms) for sample in samples},
        }
        rc2_decisions: dict[str, tuple[Any, Any]] = {}
        for sample in samples:
            decision, citation = v1._run(sample, v1.RC2)
            representation_normalizations[sample.sample_id] = _assert_rc2_baseline_v2(sample, decision, citation)
            rc2_decisions[sample.sample_id] = (decision, citation)
            completed.append({"sample_id": sample.sample_id, "rc2_baseline": "pass"})
        for sample in samples:
            rc2, rc2_citation = rc2_decisions[sample.sample_id]
            rc3, rc3_citation = v1._run(sample, v1.RC3)
            delta = v1._assert_rc3_delta(sample, rc2, rc2_citation, rc3, rc3_citation)
            v1._assert_protected(sample.sample_id, rc2, rc3)
            completed[v1.ORDER.index(sample.sample_id)].update({"rc3_counterfactual": "pass", "delta": delta, "rc2_decision": rc2.final_decision, "rc3_decision": rc3.final_decision})
        p03 = next(item for item in completed if item["sample_id"] == "P30_NEW_03")
        if p03["rc3_decision"] == v1.controller.ACCEPTED:
            p03["counterfactual_interpretation"] = "accepted_under_counterfactual_RC3_replay_of_immutable_RC2_provider_output"
        payload = _report_payload("pass", identity=identity, completed=completed, mismatch=None, representation_normalizations=representation_normalizations)
    except v1.ReplayMismatch as exc:
        mismatch = exc
        payload = _report_payload("failed_closed", identity=identity, completed=completed, mismatch=mismatch, representation_normalizations=representation_normalizations)
    except Exception as exc:
        mismatch = v1.ReplayMismatch("unexpected_exception", "no_exception", f"{type(exc).__name__}: {exc}")
        payload = _report_payload("failed_closed", identity=identity, completed=completed, mismatch=mismatch, representation_normalizations=representation_normalizations)
    _atomic_write(payload)
    if mismatch is not None:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
