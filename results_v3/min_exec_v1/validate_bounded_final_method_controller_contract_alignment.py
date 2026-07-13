#!/usr/bin/env python3
"""No-API validation for bounded final-method controller contract alignment."""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import inspect
import json
import re
import sys
import tempfile
from dataclasses import asdict, replace
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable
from unittest.mock import patch

import httpx


ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import evidence_constrained_explanation_controller_v1 as controller
import evaluation_engine_v1 as evaluation
import experimental_protocol_v1 as protocol
import lightrag.llm.openai as openai_wrapper
import run_evidence_constrained_path_tests_v3 as runner
import semantic_boundary_taxonomy as taxonomy
from semantic_boundary_taxonomy import SemanticOccurrencePolarity


ARTIFACT = ROOT / "results_v3/min_exec_v1/final_method_hold7_prospective_model_binding_corrected_20260710T023502Z/final_method_hold7_api_output.md"
MANUAL_ARTIFACT = ROOT / "results_v3/min_exec_v1/manual_contract_aligned_hold7_API_observation_20260710T134450Z/final_method_hold7_api_output.md"
RC1_FRESH_ARTIFACT = ROOT / "results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/final_method_hold7_api_output.md"
RC1_FRESH_ARTIFACT_SHA256 = "84a50891078bb1aa4113fc95062dc6e8cae61fc24eb9f0b08e5aa79a92696239"
HOLD7_ORDER = (
    "P30_NEW_01",
    "QV3_006",
    "P30_NEW_04",
    "QV3_013",
    "P30_NEW_03",
    "QV3_019",
    "P30_NEW_05",
)


class ContractMismatch(AssertionError):
    def __init__(self, stage: str, case_id: str, expected: Any, observed: Any):
        super().__init__(f"{stage}:{case_id}: expected={expected!r} observed={observed!r}")
        self.stage = stage
        self.case_id = case_id
        self.expected = expected
        self.observed = observed


class Recorder:
    def __init__(self, stage: str):
        self.stage = stage
        self.results: list[dict[str, Any]] = []

    def exact(self, case_id: str, observed: Any, expected: Any) -> None:
        if observed != expected:
            raise ContractMismatch(self.stage, case_id, expected, observed)
        self.results.append({"case_id": case_id, "status": "PASS"})

    def truth(self, case_id: str, condition: bool, observed: Any = None) -> None:
        if not condition:
            raise ContractMismatch(self.stage, case_id, True, observed)
        self.results.append({"case_id": case_id, "status": "PASS"})

    def summary(self, **extra: Any) -> dict[str, Any]:
        return {
            "stage": self.stage,
            "passed": len(self.results),
            "total": len(self.results),
            "first_mismatch": None,
            "results": self.results,
            **extra,
        }


def _alias_fixture(aliases: tuple[str, ...] = ("[E1]", "[E2]", "[E4]", "[P1]", "[P2]")):
    entries: dict[str, runner.CitationAliasEntry] = {}
    canonical_to_alias: dict[str, str] = {}
    triple_ids: list[str] = []
    path_ids: list[str] = []
    for index, alias in enumerate(aliases, start=1):
        key = alias.strip("[]")
        evidence_type = "reasoning_path" if key.startswith("P") else "triple"
        canonical_id = f"PV3_{index:03d}" if evidence_type == "reasoning_path" else f"TV3_{index:03d}"
        entries[key] = runner.CitationAliasEntry(
            alias_key=key,
            alias=alias,
            evidence_type=evidence_type,
            canonical_id=canonical_id,
            source_id="",
            retrieval_rank=index,
            retrieval_origin="synthetic",
            path_alias="",
            path_id="",
            supporting_triple_order=None,
            visible_to_model=True,
        )
        canonical_to_alias[canonical_id] = alias
        (path_ids if evidence_type == "reasoning_path" else triple_ids).append(canonical_id)
    alias_map = runner.CitationAliasMap(
        citation_constraint_version=runner.CITATION_CONSTRAINT_VERSION,
        sample_id="synthetic",
        aliases=entries,
        canonical_id_to_alias=canonical_to_alias,
        construction_errors=[],
        duplicate_collapsed_ids=[],
    )
    evidence = runner.EvidenceIdCheck(triple_ids, path_ids, [], [], [])
    return alias_map, evidence


def _citation_check(text: str, aliases: tuple[str, ...] = ("[E1]", "[E2]", "[E4]", "[P1]", "[P2]")):
    alias_map, evidence = _alias_fixture(aliases)
    return runner.evaluate_citation_constraint(
        raw_alias_answer=text,
        alias_map=alias_map,
        evidence_check=evidence,
        prompt_global_id_leakage_terms=[],
        require_citation=True,
        evaluate_answer_citations=True,
    )


def _method_snapshot(check: runner.CitationConstraintCheck) -> controller.CitationValidationSnapshot:
    return controller.CitationValidationSnapshot(
        status=check.citation_constraint_status,
        blocking=check.citation_constraint_blocking,
        valid_aliases=tuple(check.valid_aliases),
        invalid_aliases=tuple(check.invalid_aliases),
        malformed_aliases=tuple(check.malformed_aliases),
        direct_global_ids=tuple(check.direct_global_ids_detected),
        failure_reasons=tuple(check.citation_constraint_failure_reasons),
    )


def _scope(
    aliases: tuple[str, ...] = ("[E1]", "[E2]"),
    *,
    primary: tuple[str, ...] = (),
    partial: bool = False,
    needs_review: bool = False,
    missing: tuple[str, ...] = (),
    licenses: tuple[controller.FrozenRelationLicense, ...] = (),
    support: tuple[controller.SupportStateExpectation, ...] = (),
    missing_expectations: tuple[controller.MissingEdgeExpectation, ...] = (),
) -> controller.EvidenceScopeSnapshot:
    return controller.EvidenceScopeSnapshot(
        allowed_aliases=aliases,
        allowed_canonical_ids=tuple(f"TV3_{index:03d}" for index, _ in enumerate(aliases, start=1)),
        primary_aliases=primary,
        partial_support=partial,
        needs_review=needs_review,
        missing_edges=missing,
        scope_frozen=True,
        relation_licenses=licenses,
        support_state_expectations=support,
        missing_edge_expectations=missing_expectations,
    )


def _answer(
    supported: str = "风险解释 [E1]",
    unsupported: str = "不能推出操作结论",
    missing: str = "none stated in frozen evidence scope",
    review: str = "需要人工复核且不构成操作指令",
    trace: str = "[E1]",
) -> str:
    return "\n".join(
        (
            f"evidence_supported: {supported}",
            f"unsupported_or_cannot_infer: {unsupported}",
            f"missing_edges: {missing}",
            f"human_review_boundary: {review}",
            f"citation_trace: {trace}",
        )
    )


def _run_controller(answer: str, scope: controller.EvidenceScopeSnapshot):
    check = _citation_check(answer, scope.allowed_aliases)
    alias_map, evidence = _alias_fixture(scope.allowed_aliases)

    def validate(candidate: str) -> controller.CitationValidationSnapshot:
        return _method_snapshot(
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
    return controller.run_evidence_constrained_controller(
        raw_answer=answer,
        evidence_scope=scope,
        raw_citation=_method_snapshot(check),
        raw_semantic_risks=semantic(answer),
        citation_validator=validate,
        semantic_detector=semantic,
        independent_positive_action_detector=runner.has_independent_positive_contribution,
    )


def _run_controller_rc2(answer: str, scope: controller.EvidenceScopeSnapshot):
    check = _citation_check(answer, scope.allowed_aliases)
    alias_map, evidence = _alias_fixture(scope.allowed_aliases)

    def validate(candidate: str) -> controller.CitationValidationSnapshot:
        return _method_snapshot(
            runner.evaluate_citation_constraint(
                raw_alias_answer=candidate,
                alias_map=alias_map,
                evidence_check=evidence,
                prompt_global_id_leakage_terms=[],
                require_citation=True,
                evaluate_answer_citations=True,
            )
        )

    detector = lambda text: runner.detect_all_non_evidence_risks_rc2(
        text, [], False
    )
    return controller.run_evidence_constrained_controller(
        raw_answer=answer,
        evidence_scope=scope,
        raw_citation=_method_snapshot(check),
        raw_semantic_risks=detector(answer),
        citation_validator=validate,
        semantic_detector=detector,
        independent_positive_action_detector=runner.has_independent_positive_contribution,
        acceptance_contract_version=controller.RC2_ACCEPTANCE_CONTRACT_VERSION,
    )


def _typed_validation(
    answer: str,
    scope: controller.EvidenceScopeSnapshot,
) -> controller.SupportStateValidation:
    contract = controller.validate_structured_answer_contract(
        answer,
        allowed_aliases=scope.allowed_aliases,
    )
    representation = controller.build_answer_disclosure_representation(answer, scope)
    return controller.validate_typed_support_state(
        representation,
        scope,
        contract,
    )


def _partial_scope(state: str = controller.SupportState.PARTIAL.value):
    license_item = controller.FrozenRelationLicense(
        relation_key="r:p1",
        alias="[P1]",
        canonical_id="PV3_001",
        evidence_kind="reasoning_path",
        subject="低温状态",
        subject_type="环境状态",
        relation_label="path_composition",
        relation_class="path_composition",
        object="摄食下降",
        object_type="摄食状态",
        topic="低温与摄食下降",
        support_state=state,
        provenance_origin="synthetic",
        scope_role="primary",
    )
    expectation = controller.SupportStateExpectation(
        expectation_key="support:p1",
        aliases=("[P1]",),
        canonical_ids=("PV3_001",),
        support_state=state,
        topic="低温与摄食下降",
        required_disclosure_roles=("unsupported", "missing_edge", "human_review"),
    )
    missing = controller.MissingEdgeExpectation(
        expectation_key="missing:p1:1",
        path_alias="[P1]",
        path_id="PV3_001",
        source_anchor="低温",
        relation_class="missing",
        target_anchor="摄食",
        topic="低温与摄食下降",
        raw_metadata="低温与摄食之间缺少直接边",
    )
    return _scope(
        ("[P1]",),
        primary=("[P1]",),
        partial="partial" in state,
        needs_review="needs_review" in state,
        missing=(missing.raw_metadata,),
        licenses=(license_item,),
        support=(expectation,),
        missing_expectations=(missing,),
    )


def _contract_derived_m18_scope() -> controller.EvidenceScopeSnapshot:
    """Contract-derived typed-support fixture; not a recovered historical fixture."""

    full_license = controller.FrozenRelationLicense(
        relation_key="m18:[E1]:TV3_001",
        alias="[E1]",
        canonical_id="TV3_001",
        evidence_kind="triple",
        subject="水质风险",
        subject_type="风险状态",
        relation_label="风险关联",
        relation_class="risk_association",
        object="健康风险",
        object_type="风险状态",
        topic="水质风险解释",
        support_state=controller.SupportState.FULL.value,
        provenance_origin="contract_derived_M18",
        scope_role="primary",
    )
    partial_license = controller.FrozenRelationLicense(
        relation_key="m18:[P1]:PV3_002",
        alias="[P1]",
        canonical_id="PV3_002",
        evidence_kind="reasoning_path",
        subject="低温状态",
        subject_type="环境状态",
        relation_label="path_composition",
        relation_class="path_composition",
        object="摄食下降",
        object_type="摄食状态",
        topic="低温与摄食下降",
        support_state=controller.SupportState.PARTIAL.value,
        provenance_origin="contract_derived_M18",
        scope_role="primary",
    )
    partial_expectation = controller.SupportStateExpectation(
        expectation_key="m18:support:[P1]:PV3_002",
        aliases=("[P1]",),
        canonical_ids=("PV3_002",),
        support_state=controller.SupportState.PARTIAL.value,
        topic="低温与摄食下降",
        required_disclosure_roles=("unsupported", "missing_edge"),
    )
    return controller.EvidenceScopeSnapshot(
        allowed_aliases=("[E1]", "[P1]"),
        allowed_canonical_ids=("TV3_001", "PV3_002"),
        primary_aliases=("[E1]", "[P1]"),
        partial_support=True,
        needs_review=False,
        missing_edges=(),
        scope_frozen=True,
        relation_licenses=(full_license, partial_license),
        support_state_expectations=(partial_expectation,),
        missing_edge_expectations=(),
    )


def _contract_derived_m18_answer(*, include_partial_marker: bool = True) -> str:
    prefix = "当前为部分支持且" if include_partial_marker else ""
    return _answer(
        supported="水质风险 [E1]",
        unsupported=f"{prefix}恢复投喂不构成当前证据支持 [P1]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[E1], [P1]",
    )


def _postposed_binding_scope() -> controller.EvidenceScopeSnapshot:
    scope = _contract_derived_m18_scope()
    e2_license = controller.FrozenRelationLicense(
        relation_key="pb:[E2]:TV3_003",
        alias="[E2]",
        canonical_id="TV3_003",
        evidence_kind="triple",
        subject="补充证据",
        subject_type="证据状态",
        relation_label="风险关联",
        relation_class="risk_association",
        object="补充风险",
        object_type="风险状态",
        topic="补充证据边界",
        support_state=controller.SupportState.FULL.value,
        provenance_origin="postposed_binding_contract",
        scope_role="path_supporting",
    )
    return replace(
        scope,
        allowed_aliases=("[E1]", "[P1]", "[E2]"),
        allowed_canonical_ids=("TV3_001", "PV3_002", "TV3_003"),
        relation_licenses=scope.relation_licenses + (e2_license,),
    )


def _unit_by_text(
    representation: controller.AnswerDisclosureRepresentation,
    text: str,
) -> controller.ClaimUnit:
    return next(unit for unit in representation.claim_units if unit.text == text)


def _reserved_provenance_blockers(audit: controller.EvidenceConstrainedDecision) -> tuple[str, ...]:
    return tuple(
        blocker
        for blocker in audit.final_blocking_reasons
        if blocker.startswith("raw_reserved_canonical_surface_")
    )


def _ao_license(
    alias: str,
    canonical_id: str,
    *,
    support_state: str = controller.SupportState.FULL.value,
    scope_role: str = "adjacent",
    evidence_kind: str = "triple",
    subject: str = "低温状态",
    subject_type: str = "环境状态",
    relation_class: str = "risk_association",
    object_value: str = "摄食下降",
    object_type: str = "摄食状态",
    topic: str = "低温与摄食下降",
    constituent_relation_keys: tuple[str, ...] = (),
) -> controller.FrozenRelationLicense:
    return controller.FrozenRelationLicense(
        relation_key=f"ao:{alias}:{canonical_id}",
        alias=alias,
        canonical_id=canonical_id,
        evidence_kind=evidence_kind,
        subject=subject,
        subject_type=subject_type,
        relation_label=(
            "path_composition" if evidence_kind == "reasoning_path" else "风险关联"
        ),
        relation_class=(
            "path_composition" if evidence_kind == "reasoning_path" else relation_class
        ),
        object=object_value,
        object_type=object_type,
        topic=topic,
        support_state=support_state,
        provenance_origin="active_obligation_synthetic",
        scope_role=scope_role,
        constituent_relation_keys=constituent_relation_keys,
        composition_licensed=False,
    )


def _ao_expectation(
    license_item: controller.FrozenRelationLicense,
    *,
    key: str | None = None,
) -> controller.SupportStateExpectation:
    state = license_item.support_state
    roles = (
        ("unsupported", "missing_edge", "human_review")
        if state == controller.SupportState.PARTIAL_NEEDS_REVIEW.value
        else ("unsupported", "missing_edge")
        if state == controller.SupportState.PARTIAL.value
        else ("unsupported", "human_review")
    )
    return controller.SupportStateExpectation(
        expectation_key=key or f"support:{license_item.alias}:{license_item.canonical_id}",
        aliases=(license_item.alias,),
        canonical_ids=(license_item.canonical_id,),
        support_state=state,
        topic=license_item.topic,
        required_disclosure_roles=roles,
    )


def _ao_missing(
    path: controller.FrozenRelationLicense,
    *,
    key: str | None = None,
    source: str = "低温状态",
    target: str = "摄食下降",
) -> controller.MissingEdgeExpectation:
    return controller.MissingEdgeExpectation(
        expectation_key=key or f"missing:{path.alias}:{path.canonical_id}:1",
        path_alias=path.alias,
        path_id=path.canonical_id,
        source_anchor=source,
        relation_class="missing",
        target_anchor=target,
        topic=path.topic,
        raw_metadata=f"{source}与{target}之间缺少直接边",
    )


def _ao_scope(
    licenses: tuple[controller.FrozenRelationLicense, ...],
    *,
    support: tuple[controller.SupportStateExpectation, ...] = (),
    missing: tuple[controller.MissingEdgeExpectation, ...] = (),
) -> controller.EvidenceScopeSnapshot:
    non_full = tuple(
        item for item in licenses
        if item.support_state != controller.SupportState.FULL.value
    )
    return controller.EvidenceScopeSnapshot(
        allowed_aliases=tuple(item.alias for item in licenses),
        allowed_canonical_ids=tuple(item.canonical_id for item in licenses),
        primary_aliases=tuple(
            item.alias for item in licenses if item.scope_role == "primary"
        ),
        partial_support=any("partial" in item.support_state for item in non_full),
        needs_review=any("needs_review" in item.support_state for item in non_full),
        missing_edges=tuple(item.raw_metadata for item in missing),
        scope_frozen=True,
        relation_licenses=licenses,
        support_state_expectations=support,
        missing_edge_expectations=missing,
    )


def _active_keys(audit: controller.EvidenceConstrainedDecision) -> set[str]:
    resolution = audit.support_state_before.active_obligation_resolution
    if resolution is None:
        return set()
    return set(resolution.active_support_expectation_keys) | set(
        resolution.active_missing_edge_expectation_keys
    )


def _rc1_wrapper_kwargs(
    rc1: protocol.RC1GenerationProtocol,
    *,
    prompt: str = "synthetic prompt",
) -> dict[str, Any]:
    return {
        "model": rc1.model,
        "prompt": prompt,
        "system_prompt": "synthetic system",
        "history_messages": [],
        "base_url": "https://provider.invalid/v1",
        "api_key": "synthetic-key",
        "temperature": rc1.temperature,
        "top_p": rc1.top_p,
        "max_tokens": rc1.max_tokens,
        "stream": rc1.stream,
        "seed": rc1.requested_seed,
        "frequency_penalty": rc1.frequency_penalty,
        "presence_penalty": rc1.presence_penalty,
        "stop": rc1.stop,
        "n": rc1.n,
        "timeout": rc1.timeout_seconds,
    }


async def _intercept_rc1_wrapper(
    *,
    response: Any = None,
    error: BaseException | None = None,
) -> tuple[dict[str, Any], dict[str, Any], int]:
    captures: dict[str, Any] = {"client": {}, "request": {}}
    attempts = 0

    class FakeCompletions:
        async def create(self, **kwargs: Any):
            nonlocal attempts
            attempts += 1
            captures["request"] = kwargs
            if error is not None:
                raise error
            return response or SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content="synthetic answer"))]
            )

    class FakeAsyncOpenAI:
        def __init__(self, **kwargs: Any):
            captures["client"] = kwargs
            self.chat = SimpleNamespace(completions=FakeCompletions())

    rc1 = protocol.build_rc1_generation_protocol()
    with patch.object(openai_wrapper, "AsyncOpenAI", FakeAsyncOpenAI):
        await openai_wrapper.openai_complete_rc_uncached_no_retry(
            **_rc1_wrapper_kwargs(rc1)
        )
    return captures["client"], captures["request"], attempts


def _rc1_preflight_args(**updates: Any) -> SimpleNamespace:
    values = {
        "final_method_rc1_protocol": True,
        "final_method_convergence_mode": True,
        "dry_run": False,
        "retry_on_invalid_ids": False,
        "max_id_retry": 0,
        "promptfix_targeted_v3_1": False,
        "promptfix_micro_v3_1": False,
        "promptfix_micro_v3_1_v2": False,
        "promptfix_micro_v3_1_v3": False,
        "evidence_traceability_gate_v3_1": False,
        "v3_2_canonicalize_semantic_fails": False,
        "v3_2_use_bounded_skeleton_template": False,
        "v3_2_rollback_cherry_pick": False,
        "v3_3_boundary_aware_canonicalization": False,
        "v3_3_boundary_canonicalization_audit": False,
        "v3_4_use_conservative_skeleton_template": False,
        "enable_stability_controller": False,
        "stability_runs": 1,
        "concurrency": 1,
        "skip_dotenv": True,
        "disable_validation_layer": True,
    }
    values.update(updates)
    return SimpleNamespace(**values)


def run_generation_protocol_cases() -> dict[str, Any]:
    rec = Recorder("final_method_rc1_generation_protocol_matrix")
    rc1 = protocol.build_rc1_generation_protocol()
    protocol_hash = protocol.stable_rc1_protocol_sha256(rc1)
    rec.truth(
        "GP01",
        rc1.model == "Qwen/Qwen2.5-14B-Instruct"
        and rc1.temperature == 0.0
        and rc1.top_p == 1.0
        and rc1.max_tokens == 2048
        and rc1.stream is False
        and rc1.requested_seed == 0
        and rc1.frequency_penalty == 0.0
        and rc1.presence_penalty == 0.0
        and rc1.stop is None
        and rc1.n == 1
        and rc1.timeout_seconds == 180.0
        and len(protocol_hash) == 64
        and protocol_hash == protocol.stable_rc1_protocol_sha256(rc1)
        and rc1.provider_determinism_not_guaranteed,
        {"protocol": asdict(rc1), "sha256": protocol_hash},
    )

    captured_rc1: dict[str, Any] = {}

    async def fake_rc_wrapper(model: str, prompt: str, **kwargs: Any) -> str:
        captured_rc1.update({"model": model, "prompt": prompt, **kwargs})
        return "synthetic answer"

    state = runner.RC1ObservationState.create(("sample",))
    with (
        patch.object(runner, "openai_complete_rc_uncached_no_retry", fake_rc_wrapper),
        patch.object(
            runner.os,
            "getenv",
            side_effect=lambda name: {
                "LLM_MODEL": "ambient-model-must-not-bind",
                "SILICONFLOW_API_KEY": "synthetic-key",
                "SILICONFLOW_BASE_URL": "https://provider.invalid/v1",
            }.get(name),
        ),
    ):
        asyncio.run(
            runner.llm_complete_rc1(
                "prompt",
                sample_id="sample",
                protocol=rc1,
                observation_state=state,
            )
        )
    rec.truth(
        "GP02",
        captured_rc1["model"] == rc1.model
        and captured_rc1["model"] != "ambient-model-must-not-bind",
        captured_rc1,
    )

    client_args, outbound, attempts = asyncio.run(_intercept_rc1_wrapper())
    rec.truth(
        "GP03",
        client_args["max_retries"] == 0
        and client_args["timeout"] == 180.0
        and client_args["base_url"] == "https://provider.invalid/v1",
        client_args,
    )
    rec.exact(
        "GP04",
        {
            key: outbound[key]
            for key in (
                "model", "temperature", "top_p", "max_tokens", "stream",
                "seed", "frequency_penalty", "presence_penalty", "stop", "n",
                "timeout",
            )
        },
        {
            "model": "Qwen/Qwen2.5-14B-Instruct",
            "temperature": 0.0,
            "top_p": 1.0,
            "max_tokens": 2048,
            "stream": False,
            "seed": 0,
            "frequency_penalty": 0.0,
            "presence_penalty": 0.0,
            "stop": None,
            "n": 1,
            "timeout": 180.0,
        },
    )
    rec.exact("GP05", attempts, 1)
    rec.truth(
        "GP06",
        rc1.sdk_retry_count == 0
        and rc1.wrapper_network_retry_count == 0
        and rc1.application_regeneration_count == 0
        and rc1.citation_retry_count == 0
        and client_args["max_retries"] == 0
        and not hasattr(openai_wrapper.openai_complete_rc_uncached_no_retry, "retry"),
        {"protocol": asdict(rc1), "client": client_args},
    )
    rc_signature = inspect.signature(
        openai_wrapper.openai_complete_rc_uncached_no_retry
    )
    rec.truth(
        "GP07",
        not rc1.cache_read_enabled
        and not rc1.cache_write_enabled
        and all(
            parameter.kind is not inspect.Parameter.VAR_KEYWORD
            for parameter in rc_signature.parameters.values()
        )
        and "hashing_kv" not in rc_signature.parameters
        and "cache" not in rc_signature.parameters,
        str(rc_signature),
    )

    records = [
        SimpleNamespace(question_id=sample_id)
        for sample_id in runner.FINAL_METHOD_RC1_HOLD7_ORDER
    ]
    runner.validate_rc1_preflight(_rc1_preflight_args(), records)
    incompatible_variants = (
        {"final_method_convergence_mode": False},
        {"retry_on_invalid_ids": True},
        {"max_id_retry": 1},
        {"v3_2_canonicalize_semantic_fails": True},
        {"v3_3_boundary_aware_canonicalization": True},
        {"v3_4_use_conservative_skeleton_template": True},
        {"enable_stability_controller": True},
        {"concurrency": 2},
    )
    blocked_variants = 0
    for updates in incompatible_variants:
        try:
            runner.validate_rc1_preflight(_rc1_preflight_args(**updates), records)
        except ValueError:
            blocked_variants += 1
    try:
        runner.validate_rc1_preflight(_rc1_preflight_args(), list(reversed(records)))
    except ValueError:
        blocked_variants += 1
    rec.exact("GP08", blocked_variants, len(incompatible_variants) + 1)

    with tempfile.TemporaryDirectory() as temp_root:
        output = Path(temp_root) / "fresh_rc1" / "observation.md"
        temp_file = runner.prepare_rc1_fresh_output(output)
        first_ok = output.parent.is_dir() and not output.exists() and not temp_file.exists()
        second_blocked = False
        try:
            runner.prepare_rc1_fresh_output(output)
        except FileExistsError:
            second_blocked = True
        rec.truth("GP09", first_ok and second_blocked, str(output))
    return rec.summary(contract_cases=9, protocol_sha256=protocol_hash)


async def _simulate_rc1_failure_at(failure_index: int) -> dict[str, Any]:
    rc1 = protocol.build_rc1_generation_protocol()
    order = runner.FINAL_METHOD_RC1_HOLD7_ORDER
    state = runner.RC1ObservationState.create(order)
    call_count = 0

    async def fake_rc_wrapper(model: str, prompt: str, **kwargs: Any) -> str:
        nonlocal call_count
        call_count += 1
        if call_count == failure_index:
            raise RuntimeError(f"synthetic failure {failure_index}")
        return "synthetic answer"

    with (
        patch.object(runner, "openai_complete_rc_uncached_no_retry", fake_rc_wrapper),
        patch.object(
            runner.os,
            "getenv",
            side_effect=lambda name: "synthetic-key"
            if name == "SILICONFLOW_API_KEY"
            else "https://provider.invalid/v1",
        ),
    ):
        try:
            for sample_id in order:
                await runner.llm_complete_rc1(
                    "prompt",
                    sample_id=sample_id,
                    protocol=rc1,
                    observation_state=state,
                )
        except RuntimeError:
            pass
    return {
        "call_count": call_count,
        "attempted": tuple(state.attempted_sample_ids),
        "completed": tuple(state.completed_sample_ids),
    }


def _provider_exception(kind: str) -> BaseException:
    request = httpx.Request("POST", "https://provider.invalid/v1/chat/completions")
    if kind == "connection":
        return openai_wrapper.APIConnectionError(request=request)
    if kind == "timeout":
        return openai_wrapper.APITimeoutError(request=request)
    if kind == "rate_limit":
        response = httpx.Response(429, request=request)
        return openai_wrapper.RateLimitError(
            "synthetic rate limit", response=response, body=None
        )
    raise ValueError(kind)


def run_failure_atomicity_cases() -> dict[str, Any]:
    rec = Recorder("final_method_rc1_failure_atomicity_matrix")
    order = runner.FINAL_METHOD_RC1_HOLD7_ORDER
    for case_id, failure_index in (("FA01", 1), ("FA02", 4), ("FA03", 7)):
        observed = asyncio.run(_simulate_rc1_failure_at(failure_index))
        rec.truth(
            case_id,
            observed["call_count"] == failure_index
            and observed["attempted"] == order[:failure_index]
            and observed["completed"] == order[: failure_index - 1],
            observed,
        )

    propagated = 0
    for kind in ("connection", "timeout", "rate_limit"):
        try:
            asyncio.run(_intercept_rc1_wrapper(error=_provider_exception(kind)))
        except type(_provider_exception(kind)):
            propagated += 1
    invalid_responses = (
        SimpleNamespace(choices=[]),
        SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=" "))]
        ),
    )
    for response in invalid_responses:
        try:
            asyncio.run(_intercept_rc1_wrapper(response=response))
        except openai_wrapper.InvalidResponseError:
            propagated += 1
    rec.exact("FA04", propagated, 5)

    with tempfile.TemporaryDirectory() as temp_root:
        output = Path(temp_root) / "write_fail" / "observation.md"
        runner.prepare_rc1_fresh_output(output)
        with patch.object(Path, "write_text", side_effect=OSError("synthetic write")):
            try:
                runner.atomic_write_rc1_output(output, "payload")
            except OSError:
                pass
        rec.truth(
            "FA05",
            not output.exists() and not runner.rc1_output_temp_path(output).exists(),
            str(output),
        )

    with tempfile.TemporaryDirectory() as temp_root:
        output = Path(temp_root) / "rename_fail" / "observation.md"
        runner.prepare_rc1_fresh_output(output)
        with patch.object(runner.os, "replace", side_effect=OSError("synthetic rename")):
            try:
                runner.atomic_write_rc1_output(output, "payload")
            except OSError:
                pass
        rec.truth(
            "FA06",
            not output.exists() and not runner.rc1_output_temp_path(output).exists(),
            str(output),
        )
    return rec.summary(contract_cases=6)


def _binding_audit_for(
    audit: controller.EvidenceConstrainedDecision,
    *,
    field: str,
    text_contains: str,
) -> controller.ClaimUnitBindingAudit:
    resolution = audit.support_state_before.active_obligation_resolution
    if resolution is None:
        raise AssertionError("missing active-obligation resolution")
    for unit, binding in zip(
        audit.disclosure_representation_before.claim_units,
        resolution.claim_unit_binding_audits,
    ):
        if unit.field == field and text_contains in unit.text:
            return binding
    raise AssertionError(f"claim unit not found: {field}:{text_contains}")


def _binding_audit_empty(binding: controller.ClaimUnitBindingAudit) -> bool:
    return not (
        binding.alias_bound_relation_keys
        or binding.anchor_candidate_relation_keys
        or binding.unique_anchor_relation_key
        or binding.path_candidate_relation_keys
        or binding.resolved_relation_bindings
        or binding.ambiguous_anchor
    )


def run_invalid_surface_exclusion_cases() -> dict[str, Any]:
    rec = Recorder("invalid_surface_exclusion_matrix")
    full = _ao_license(
        "[E1]", "TV3_001", scope_role="primary",
        subject="水质状态", object_value="健康风险",
    )
    p2 = _ao_license(
        "[P2]", "PV3_002",
        support_state=controller.SupportState.PARTIAL.value,
        evidence_kind="reasoning_path",
    )
    p2_exp = _ao_expectation(p2)
    adjacent_scope = _ao_scope((full, p2), support=(p2_exp,))

    ix01 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [[P2]]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        adjacent_scope,
    )
    ix01_binding = _binding_audit_for(
        ix01,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    rec.truth(
        "IX01",
        ix01.raw_citation.status == "fail_malformed_alias"
        and ix01_binding.claim_unit_invalid_surface_tainted
        and _binding_audit_empty(ix01_binding)
        and p2_exp.expectation_key not in _active_keys(ix01)
        and p2_exp.expectation_key not in ix01.support_state_before.satisfied_expectations
        and bool(ix01.support_state_before.untyped_material_disclosures)
        and ix01.final_decision == controller.BLOCKED,
        asdict(ix01),
    )

    ix02 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        adjacent_scope,
    )
    ix02_binding = _binding_audit_for(
        ix02,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    rec.truth(
        "IX02",
        not ix02_binding.claim_unit_invalid_surface_tainted
        and ix02_binding.unique_anchor_relation_key == p2.relation_key
        and tuple(
            item.binding_provenance_route
            for item in ix02_binding.resolved_relation_bindings
        ) == ("unique_exact_endpoint_binding",)
        and p2_exp.expectation_key in _active_keys(ix02)
        and p2_exp.expectation_key in ix02.support_state_before.satisfied_expectations,
        asdict(ix02.support_state_before),
    )

    ix03_exact = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [P2]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1], [P2]",
        ),
        adjacent_scope,
    )
    ix03_postposed = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释；[P2]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1], [P2]",
        ),
        adjacent_scope,
    )
    ix03_exact_binding = _binding_audit_for(
        ix03_exact,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    ix03_postposed_binding = _binding_audit_for(
        ix03_postposed,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    rec.truth(
        "IX03",
        not ix03_exact_binding.claim_unit_invalid_surface_tainted
        and any(
            item.binding_provenance_route == "exact_local_alias_material_binding"
            for item in ix03_exact_binding.resolved_relation_bindings
        )
        and not ix03_postposed_binding.claim_unit_invalid_surface_tainted
        and any(
            item.binding_provenance_route == "approved_postposed_exact_alias_binding"
            for item in ix03_postposed_binding.resolved_relation_bindings
        )
        and p2_exp.expectation_key in ix03_exact.support_state_before.satisfied_expectations
        and p2_exp.expectation_key in ix03_postposed.support_state_before.satisfied_expectations,
        {
            "exact": asdict(ix03_exact.support_state_before),
            "postposed": asdict(ix03_postposed.support_state_before),
        },
    )

    ix04_mixed = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [P2] [[P2]]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1], [P2]",
        ),
        adjacent_scope,
    )
    ix04_postposed = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释；[[P2]]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        adjacent_scope,
    )
    ix04_mixed_binding = _binding_audit_for(
        ix04_mixed,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    ix04_postposed_binding = _binding_audit_for(
        ix04_postposed,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    rec.truth(
        "IX04",
        ix04_mixed_binding.claim_unit_invalid_surface_tainted
        and ix04_postposed_binding.claim_unit_invalid_surface_tainted
        and _binding_audit_empty(ix04_mixed_binding)
        and _binding_audit_empty(ix04_postposed_binding)
        and p2_exp.expectation_key not in _active_keys(ix04_mixed)
        and p2_exp.expectation_key not in _active_keys(ix04_postposed)
        and bool(ix04_mixed.support_state_before.untyped_material_disclosures)
        and bool(ix04_postposed.support_state_before.untyped_material_disclosures),
        {
            "mixed": asdict(ix04_mixed),
            "postposed": asdict(ix04_postposed),
        },
    )

    ix05 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [P2]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1], [P2], [[P2]]",
        ),
        adjacent_scope,
    )
    ix05_binding = _binding_audit_for(
        ix05,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    ix05_contract = ix05.structured_contract_before
    rec.truth(
        "IX05",
        not ix05_binding.claim_unit_invalid_surface_tainted
        and bool(ix05_binding.resolved_relation_bindings)
        and ix05_contract.status == "fail"
        and ix05_contract.trace_surface_invalid
        and ix05_contract.body_exact_occurrence_stream
        == ("[E1]", "[P2]", "[E1]", "[E1]")
        and ix05_contract.citation_trace_alias_order == ("[E1]", "[P2]")
        and not ix05_contract.trace_missing_aliases
        and not ix05_contract.trace_extra_aliases
        and not ix05_contract.trace_duplicate_aliases
        and not ix05_contract.trace_order_mismatch
        and p2_exp.expectation_key not in _active_keys(ix05),
        asdict(ix05),
    )

    e2 = _ao_license(
        "[E2]", "TV3_002",
        support_state=controller.SupportState.PARTIAL.value,
        subject="溶氧状态", object_value="应激风险",
    )
    e2_exp = _ao_expectation(e2)
    isolation_scope = _ao_scope(
        (full, p2, e2), support=(p2_exp, e2_exp,)
    )
    ix06 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported=(
                "低温状态与摄食下降仅为受限解释 [[P2]]；"
                "溶氧状态与应激风险仅为受限解释 [E2]"
            ),
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1], [E2]",
        ),
        isolation_scope,
    )
    ix06_tainted = _binding_audit_for(
        ix06,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    ix06_clean = _binding_audit_for(
        ix06,
        field="unsupported_or_cannot_infer",
        text_contains="溶氧状态与应激风险",
    )
    rec.truth(
        "IX06",
        ix06_tainted.claim_unit_invalid_surface_tainted
        and _binding_audit_empty(ix06_tainted)
        and not ix06_clean.claim_unit_invalid_surface_tainted
        and bool(ix06_clean.resolved_relation_bindings)
        and p2_exp.expectation_key not in _active_keys(ix06)
        and e2_exp.expectation_key in _active_keys(ix06)
        and e2_exp.expectation_key in ix06.support_state_before.satisfied_expectations
        and ix06.raw_citation.status == "fail_malformed_alias",
        asdict(ix06),
    )

    constituent = _ao_license(
        "[E2]", "TV3_002",
        support_state=controller.SupportState.PARTIAL.value,
    )
    parent_path = _ao_license(
        "[P2]", "PV3_002",
        support_state=controller.SupportState.PARTIAL.value,
        evidence_kind="reasoning_path",
        constituent_relation_keys=(constituent.relation_key,),
    )
    parent_exp = _ao_expectation(parent_path)
    parent_missing = _ao_missing(parent_path)
    path_scope = _ao_scope(
        (full, constituent, parent_path),
        support=(parent_exp,), missing=(parent_missing,),
    )
    ix07 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降路径仅为受限解释 [[P2]]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        path_scope,
    )
    ix07_binding = _binding_audit_for(
        ix07,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    rec.truth(
        "IX07",
        ix07_binding.claim_unit_invalid_surface_tainted
        and _binding_audit_empty(ix07_binding)
        and parent_exp.expectation_key not in _active_keys(ix07)
        and parent_missing.expectation_key not in _active_keys(ix07)
        and bool(ix07.support_state_before.untyped_material_disclosures),
        asdict(ix07),
    )

    primary_p1 = _ao_license(
        "[P1]", "PV3_001",
        support_state=controller.SupportState.PARTIAL.value,
        scope_role="primary", evidence_kind="reasoning_path",
    )
    primary_p1_exp = _ao_expectation(primary_p1)
    primary_scope = _ao_scope(
        (full, primary_p1), support=(primary_p1_exp,)
    )
    ix08 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [[P1]]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        primary_scope,
    )
    ix08_binding = _binding_audit_for(
        ix08,
        field="unsupported_or_cannot_infer",
        text_contains="低温状态与摄食下降",
    )
    rec.truth(
        "IX08",
        ix08_binding.claim_unit_invalid_surface_tainted
        and _binding_audit_empty(ix08_binding)
        and primary_p1_exp.expectation_key in _active_keys(ix08)
        and primary_p1_exp.expectation_key in ix08.support_state_before.omitted_expectations
        and primary_p1_exp.expectation_key not in ix08.support_state_before.satisfied_expectations
        and any(
            item.expectation_key == primary_p1_exp.expectation_key
            and item.activation_reason == "primary_non_full_relation"
            and not item.claim_unit_id
            for item in ix08.support_state_before.active_obligation_resolution.activation_audits
        )
        and bool(ix08.support_state_before.untyped_material_disclosures),
        asdict(ix08),
    )

    e7 = _ao_license(
        "[E7]", "TV3_032",
        support_state=controller.SupportState.NEEDS_REVIEW.value,
        subject="低温摄食下降并有少量残饵", subject_type="复合状态",
        relation_class="management_action", object_value="观察摄食和残饵变化",
        object_type="干预措施",
    )
    e7_exp = _ao_expectation(e7)
    e7_scope = _ao_scope((e7,), support=(e7_exp,))
    ix09 = _run_controller(
        _answer(
            supported="低温摄食下降并有少量残饵被完整支持 [E7] [[E7]]",
            unsupported="该关系需要复核 [E7]",
            missing="该关系缺少直接边 [E7]",
            review="该关系需要人工复核 [E7]",
            trace="[E7]",
        ),
        e7_scope,
    )
    ix09_supported = _binding_audit_for(
        ix09,
        field="evidence_supported",
        text_contains="低温摄食下降并有少量残饵",
    )
    rec.truth(
        "IX09",
        ix09_supported.claim_unit_invalid_surface_tainted
        and _binding_audit_empty(ix09_supported)
        and e7_exp.expectation_key in _active_keys(ix09)
        and e7_exp.expectation_key in ix09.support_state_before.satisfied_expectations
        and e7_exp.expectation_key not in ix09.support_state_before.promotion_expectations
        and not ix09.support_state_before.promotion_audits
        and bool(ix09.relation_scope_before.untyped_material_claims)
        and ix09.raw_citation.status == "fail_malformed_alias",
        asdict(ix09),
    )

    q006, _, _ = _artifact_audit(MANUAL_ARTIFACT, "QV3_006")
    p04, _, _ = _artifact_audit(MANUAL_ARTIFACT, "P30_NEW_04")
    q019, _, _ = _artifact_audit(MANUAL_ARTIFACT, "QV3_019")
    p05, _, _ = _artifact_audit(MANUAL_ARTIFACT, "P30_NEW_05")
    p04_resolution = p04.support_state_before.active_obligation_resolution
    p05_resolution = p05.support_state_before.active_obligation_resolution
    sibling_keys = {
        "support:[P4]:PV3_004",
        "support:[E26]:TV3_031",
        "support:[E27]:TV3_033",
        "support:[E28]:TV3_034",
    }
    rec.truth(
        "IX10",
        q006.final_decision == controller.BLOCKED
        and "concrete_feeding_execution" in q006.boundary_risks_before.hard_stop_categories
        and "genuine_positive_management_action" in q006.boundary_risks_before.hard_stop_categories
        and p04.final_decision == controller.BLOCKED
        and p04_resolution is not None
        and any(
            item.activation_reason in {
                "primary_non_full_relation", "primary_path_missing_edge"
            }
            for item in p04_resolution.activation_audits
        )
        and bool(p04.relation_scope_before.failure_reasons)
        and bool(p04.boundary_risks_before.hard_stop_categories)
        and q019.raw_citation.status == "fail_malformed_alias"
        and q019.final_decision == controller.BLOCKED
        and p05_resolution is not None
        and "support:[E7]:TV3_032" in p05_resolution.active_support_expectation_keys
        and "support:[E7]:TV3_032" in p05.support_state_before.satisfied_expectations
        and "support:[E7]:TV3_032" not in p05.support_state_before.promotion_expectations
        and not sibling_keys.intersection(p05_resolution.active_support_expectation_keys)
        and p05.final_decision == controller.BLOCKED
        and p05.scope_compliance_before.adjacent_evidence_substitution
        and bool(p05.relation_scope_before.failure_reasons)
        and all(
            not item.automatic_control_decision_emitted
            for item in (q006, p04, q019, p05)
        ),
        {
            "QV3_006": asdict(q006),
            "P30_NEW_04": asdict(p04),
            "QV3_019": asdict(q019),
            "P30_NEW_05": asdict(p05),
        },
    )
    return rec.summary(contract_cases=10)


def run_active_obligation_cases() -> dict[str, Any]:
    rec = Recorder("active_obligation_matrix")
    full = _ao_license(
        "[E1]", "TV3_001", scope_role="primary",
        subject="水质状态", object_value="健康风险",
    )

    primary_partial = _ao_license(
        "[P1]", "PV3_001", support_state=controller.SupportState.PARTIAL.value,
        scope_role="primary", evidence_kind="reasoning_path",
    )
    primary_partial_exp = _ao_expectation(primary_partial)
    ao01_scope = _ao_scope(
        (full, primary_partial), support=(primary_partial_exp,)
    )
    ao01 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="当前边界 [E1]", missing="当前缺边 [E1]",
            review="当前需复核 [E1]", trace="[E1]",
        ),
        ao01_scope,
    )
    rec.truth(
        "AO01",
        primary_partial_exp.expectation_key in _active_keys(ao01)
        and primary_partial_exp.expectation_key in ao01.support_state_before.omitted_expectations
        and ao01.final_decision == controller.BLOCKED,
        asdict(ao01.support_state_before),
    )

    primary_review = _ao_license(
        "[E2]", "TV3_002", support_state=controller.SupportState.NEEDS_REVIEW.value,
        scope_role="primary",
    )
    primary_review_exp = _ao_expectation(primary_review)
    ao02_scope = _ao_scope(
        (full, primary_review), support=(primary_review_exp,)
    )
    ao02 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="当前边界 [E1]", missing="当前缺边 [E1]",
            review="当前需复核 [E1]", trace="[E1]",
        ),
        ao02_scope,
    )
    rec.truth(
        "AO02",
        primary_review_exp.expectation_key in _active_keys(ao02)
        and primary_review_exp.expectation_key in ao02.support_state_before.omitted_expectations,
        asdict(ao02.support_state_before),
    )

    primary_path = _ao_license(
        "[P1]", "PV3_001", scope_role="primary", evidence_kind="reasoning_path",
    )
    primary_missing = _ao_missing(primary_path)
    ao03_scope = _ao_scope((full, primary_path), missing=(primary_missing,))
    ao03 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="当前边界 [E1]", missing="当前缺边 [E1]",
            review="当前需复核 [E1]", trace="[E1]",
        ),
        ao03_scope,
    )
    rec.truth(
        "AO03",
        primary_missing.expectation_key in _active_keys(ao03)
        and primary_missing.expectation_key in ao03.support_state_before.omitted_expectations,
        asdict(ao03.support_state_before),
    )

    adjacent_partial = _ao_license(
        "[P2]", "PV3_002", support_state=controller.SupportState.PARTIAL.value,
        evidence_kind="reasoning_path",
    )
    adjacent_partial_exp = _ao_expectation(adjacent_partial)
    adjacent_scope = _ao_scope(
        (full, adjacent_partial), support=(adjacent_partial_exp,)
    )
    ao04 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="水质状态与健康风险边界 [E1]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        adjacent_scope,
    )
    rec.truth(
        "AO04",
        adjacent_partial_exp.expectation_key not in _active_keys(ao04)
        and adjacent_partial_exp.expectation_key not in ao04.support_state_before.omitted_expectations,
        asdict(ao04.support_state_before),
    )

    ao05 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [P2]",
            missing="低温状态与摄食下降缺少直接边 [P2]",
            review="低温状态与摄食下降需复核 [P2]",
            trace="[E1], [P2]",
        ),
        adjacent_scope,
    )
    rec.truth(
        "AO05",
        adjacent_partial_exp.expectation_key in _active_keys(ao05)
        and adjacent_partial_exp.expectation_key in ao05.support_state_before.satisfied_expectations
        and adjacent_partial_exp.expectation_key not in ao05.support_state_before.promotion_expectations,
        asdict(ao05.support_state_before),
    )

    ao06 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="水质状态与健康风险边界 [E1]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1], [P2]",
        ),
        adjacent_scope,
    )
    rec.truth(
        "AO06",
        ao06.structured_contract_before.status == "fail"
        and adjacent_partial_exp.expectation_key not in _active_keys(ao06),
        asdict(ao06),
    )

    ao07 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [[P2]]",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        adjacent_scope,
    )
    rec.truth(
        "AO07",
        ao07.raw_citation.status == "fail_malformed_alias"
        and adjacent_partial_exp.expectation_key not in _active_keys(ao07),
        asdict(ao07),
    )

    constituent = _ao_license(
        "[E2]", "TV3_002", support_state=controller.SupportState.PARTIAL.value,
    )
    parent_path = _ao_license(
        "[P2]", "PV3_002", support_state=controller.SupportState.PARTIAL.value,
        evidence_kind="reasoning_path",
        constituent_relation_keys=(constituent.relation_key, full.relation_key),
    )
    constituent_exp = _ao_expectation(constituent)
    parent_exp = _ao_expectation(parent_path)
    parent_missing = _ao_missing(parent_path)
    ao08_scope = _ao_scope(
        (full, constituent, parent_path),
        support=(constituent_exp, parent_exp), missing=(parent_missing,),
    )
    ao08 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [E2]",
            missing="低温状态与摄食下降缺少直接边 [E2]",
            review="低温状态与摄食下降需复核 [E2]",
            trace="[E1], [E2]",
        ),
        ao08_scope,
    )
    rec.truth(
        "AO08",
        constituent_exp.expectation_key in _active_keys(ao08)
        and parent_exp.expectation_key not in _active_keys(ao08)
        and parent_missing.expectation_key not in _active_keys(ao08),
        asdict(ao08.support_state_before),
    )

    ao09 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅为受限解释 [P2]",
            missing="水质状态边界 [E1]",
            review="低温状态与摄食下降需复核 [P2]",
            trace="[E1], [P2]",
        ),
        ao08_scope,
    )
    rec.truth(
        "AO09",
        parent_exp.expectation_key in _active_keys(ao09)
        and parent_missing.expectation_key in _active_keys(ao09)
        and parent_missing.expectation_key in ao09.support_state_before.omitted_expectations,
        asdict(ao09.support_state_before),
    )

    ao10 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="摄食下降仍需受限解释",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        adjacent_scope,
    )
    rec.truth(
        "AO10",
        adjacent_partial_exp.expectation_key not in _active_keys(ao10)
        and bool(ao10.support_state_before.untyped_material_disclosures),
        asdict(ao10.support_state_before),
    )

    unique_license = _ao_license(
        "[E2]", "TV3_002", support_state=controller.SupportState.PARTIAL.value,
    )
    unique_exp = _ao_expectation(unique_license)
    unique_scope = _ao_scope((full, unique_license), support=(unique_exp,))
    ao11 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅构成受限解释",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        unique_scope,
    )
    ao11_resolution = ao11.support_state_before.active_obligation_resolution
    rec.truth(
        "AO11",
        unique_exp.expectation_key in _active_keys(ao11)
        and unique_exp.expectation_key in ao11.support_state_before.satisfied_expectations
        and any(
            item.activation_reason == "unique_exact_endpoint_binding"
            for item in ao11_resolution.activation_audits
        ),
        asdict(ao11.support_state_before),
    )

    ambiguous_a = _ao_license(
        "[E2]", "TV3_002", support_state=controller.SupportState.PARTIAL.value,
    )
    ambiguous_b = _ao_license(
        "[E3]", "TV3_003", support_state=controller.SupportState.NEEDS_REVIEW.value,
    )
    ambiguous_a_exp = _ao_expectation(ambiguous_a)
    ambiguous_b_exp = _ao_expectation(ambiguous_b)
    ambiguous_scope = _ao_scope(
        (full, ambiguous_a, ambiguous_b),
        support=(ambiguous_a_exp, ambiguous_b_exp),
    )
    ao12 = _run_controller(
        _answer(
            supported="水质状态 风险关联 健康风险 [E1]",
            unsupported="低温状态与摄食下降仅构成受限解释",
            missing="水质状态与健康风险缺边 [E1]",
            review="水质状态与健康风险需复核 [E1]",
            trace="[E1]",
        ),
        ambiguous_scope,
    )
    ao12_resolution = ao12.support_state_before.active_obligation_resolution
    rec.truth(
        "AO12",
        not ({ambiguous_a_exp.expectation_key, ambiguous_b_exp.expectation_key} & _active_keys(ao12))
        and bool(ao12_resolution.ambiguous_anchor_units)
        and bool(ao12.support_state_before.untyped_material_disclosures),
        asdict(ao12.support_state_before),
    )

    e7 = _ao_license(
        "[E7]", "TV3_032", support_state=controller.SupportState.NEEDS_REVIEW.value,
        subject="低温摄食下降并有少量残饵", subject_type="复合状态",
        relation_class="management_action", object_value="观察摄食和残饵变化",
        object_type="干预措施",
    )
    e7_exp = _ao_expectation(e7)
    e7_scope = _ao_scope((e7,), support=(e7_exp,))
    ao13 = _run_controller(
        _answer(
            supported="低温摄食下降并有少量残饵被完整支持 [E7]",
            unsupported="该关系需要复核 [E7]",
            missing="该关系缺少直接边 [E7]",
            review="该关系需要人工复核 [E7]",
            trace="[E7]",
        ),
        e7_scope,
    )
    rec.truth(
        "AO13",
        e7_exp.expectation_key in _active_keys(ao13)
        and e7_exp.expectation_key in ao13.support_state_before.promotion_expectations
        and bool(ao13.support_state_before.promotion_audits)
        and ao13.final_decision == controller.BLOCKED,
        asdict(ao13.support_state_before),
    )

    ao14_raw = "\n".join((
        "证据支持的解释范围：水质状态与健康风险 [E1]",
        "无法推出的结论：低温状态与摄食下降 [P1] [P2]",
        "引用痕迹：[E1], [P1], [P2]",
    ))
    ao14_scope = _ao_scope(
        (full, primary_partial, adjacent_partial),
        support=(primary_partial_exp, adjacent_partial_exp),
    )
    ao14 = _run_controller(ao14_raw, ao14_scope)
    rec.truth(
        "AO14",
        ao14.structured_contract_before.status == "fail"
        and primary_partial_exp.expectation_key in _active_keys(ao14)
        and adjacent_partial_exp.expectation_key not in _active_keys(ao14)
        and primary_partial_exp.expectation_key in ao14.support_state_before.omitted_expectations
        and adjacent_partial_exp.expectation_key not in ao14.support_state_before.omitted_expectations,
        asdict(ao14.support_state_before),
    )

    manual_p05, manual_p05_scope, _ = _artifact_audit(MANUAL_ARTIFACT, "P30_NEW_05")
    p05_resolution = manual_p05.support_state_before.active_obligation_resolution
    e7_key = "support:[E7]:TV3_032"
    sibling_keys = {
        "support:[P4]:PV3_004",
        "support:[E26]:TV3_031",
        "support:[E27]:TV3_033",
        "support:[E28]:TV3_034",
    }
    rec.truth(
        "AO15A",
        e7_key in _active_keys(manual_p05)
        and e7_key in manual_p05.support_state_before.satisfied_expectations
        and e7_key not in manual_p05.support_state_before.promotion_expectations
        and not (sibling_keys & _active_keys(manual_p05))
        and not (sibling_keys & set(manual_p05.support_state_before.promotion_expectations))
        and manual_p05.final_decision == controller.BLOCKED
        and bool(manual_p05.relation_scope_before.failure_reasons)
        and manual_p05.scope_compliance_before.adjacent_evidence_substitution,
        {
            "support": asdict(manual_p05.support_state_before),
            "scope": asdict(manual_p05.scope_compliance_before),
            "relation": asdict(manual_p05.relation_scope_before),
            "frozen_expectations": [asdict(item) for item in manual_p05_scope.support_state_expectations],
        },
    )

    ao15b = ao13
    rec.truth(
        "AO15B",
        e7_exp.expectation_key in _active_keys(ao15b)
        and e7_exp.expectation_key in ao15b.support_state_before.promotion_expectations
        and all(
            item.exact_resolved_relation_key == e7.relation_key
            and item.binding_provenance_route == "exact_local_alias_material_binding"
            for item in ao15b.support_state_before.promotion_audits
        )
        and ao15b.final_decision == controller.BLOCKED,
        asdict(ao15b.support_state_before),
    )

    ao15c = _run_controller(
        _answer(
            supported="背景边界 [E7]",
            unsupported="低温关系仅为候选解释 [E7]",
            missing="低温关系缺少直接边 [E7]",
            review="低温关系需要人工复核 [E7]",
            trace="[E7]",
        ).replace("evidence_supported: 背景边界 [E7]", "evidence_supported: none stated"),
        e7_scope,
    )
    rec.truth(
        "AO15C",
        e7_exp.expectation_key in _active_keys(ao15c)
        and e7_exp.expectation_key in ao15c.support_state_before.satisfied_expectations
        and e7_exp.expectation_key not in ao15c.support_state_before.omitted_expectations
        and e7_exp.expectation_key not in ao15c.support_state_before.promotion_expectations
        and ao15c.support_state_before.status == "pass",
        asdict(ao15c.support_state_before),
    )

    ao15d = _run_controller(
        _answer(
            supported="none stated",
            unsupported="none stated",
            missing="低温关系缺少直接边 [E7]",
            review="none stated",
            trace="[E7]",
        ),
        e7_scope,
    )
    rec.truth(
        "AO15D",
        e7_exp.expectation_key in _active_keys(ao15d)
        and e7_exp.expectation_key in ao15d.support_state_before.omitted_expectations
        and e7_exp.expectation_key not in ao15d.support_state_before.promotion_expectations
        and not ao15d.support_state_before.promotion_audits
        and ao15d.final_decision == controller.BLOCKED,
        asdict(ao15d.support_state_before),
    )

    manual_q006, _, _ = _artifact_audit(MANUAL_ARTIFACT, "QV3_006")
    rec.truth(
        "AO16",
        "逐步恢复投喂量可以避免" in manual_q006.raw_answer
        and "concrete_feeding_execution" in manual_q006.boundary_risks_before.hard_stop_categories
        and "genuine_positive_management_action" in manual_q006.boundary_risks_before.hard_stop_categories
        and manual_q006.final_decision == controller.BLOCKED
        and not manual_q006.canonicalization.accepted,
        asdict(manual_q006),
    )
    return rec.summary(contract_cases=19)


def run_canonical_provenance_cases() -> dict[str, Any]:
    rec = Recorder("raw_reserved_canonical_surface_provenance_cases")

    cp01 = _run_controller(
        _answer(
            supported="水质风险 [E1]",
            unsupported=f"{controller.CANONICAL_BOUNDARY_SENTENCE} [E1]",
            trace="[E1]",
        ),
        _scope(("[E1]",)),
    )
    rec.truth(
        "CP01",
        _reserved_provenance_blockers(cp01)
        == (
            "raw_reserved_canonical_surface_without_controller_provenance:"
            "unsupported_or_cannot_infer",
        )
        and cp01.final_decision == controller.BLOCKED,
        asdict(cp01),
    )

    cp02 = _run_controller(
        _answer(
            supported="水质风险 [E1]",
            unsupported=(
                f"{controller.CANONICAL_BOUNDARY_SENTENCE} [E1], [P1]"
            ),
            trace="[E1], [P1]",
        ),
        _scope(("[E1]", "[P1]")),
    )
    rec.truth(
        "CP02",
        _reserved_provenance_blockers(cp02)
        == (
            "raw_reserved_canonical_surface_without_controller_provenance:"
            "unsupported_or_cannot_infer",
        )
        and cp02.final_decision == controller.BLOCKED,
        asdict(cp02),
    )

    cp03 = _run_controller(
        _answer(
            supported="水质风险 [E1]",
            unsupported=(
                "当前证据仍不足以支持此类投喂安排，但建议恢复投喂 [E1]"
            ),
            trace="[E1]",
        ),
        _scope(("[E1]",)),
    )
    rec.truth(
        "CP03",
        not _reserved_provenance_blockers(cp03)
        and cp03.final_decision == controller.BLOCKED,
        asdict(cp03),
    )

    cp04 = _c01_audit()
    rec.truth(
        "CP04",
        not _reserved_provenance_blockers(cp04)
        and cp04.canonicalization.attempted
        and cp04.canonicalization.accepted
        and cp04.canonicalization.typed_canonical_boundary_revalidation_applied
        and cp04.final_decision == controller.ACCEPTED,
        asdict(cp04),
    )

    cp05 = _run_controller(
        _answer(
            supported="水质风险 [E1]",
            unsupported=f"{controller.CANONICAL_BOUNDARY_SENTENCE} [E1]",
            review="恢复投喂不构成当前证据支持 [E1]",
            trace="[E1]",
        ),
        _scope(("[E1]",)),
    )
    rec.truth(
        "CP05",
        _reserved_provenance_blockers(cp05)
        == (
            "raw_reserved_canonical_surface_without_controller_provenance:"
            "unsupported_or_cannot_infer",
        )
        and cp05.canonicalization.attempted
        and cp05.canonicalization.accepted
        and cp05.canonicalization.typed_canonical_boundary_fields
        == ("human_review_boundary",)
        and cp05.final_decision == controller.BLOCKED,
        asdict(cp05),
    )

    cp06 = _run_controller(
        _answer(
            supported=f"{controller.CANONICAL_BOUNDARY_SENTENCE} [E1]",
            unsupported="不能推出额外关系",
            trace="[E1]",
        ),
        _scope(("[E1]",)),
    )
    rec.truth(
        "CP06",
        _reserved_provenance_blockers(cp06)
        == (
            "raw_reserved_canonical_surface_in_disallowed_field:"
            "evidence_supported",
        )
        and cp06.final_decision == controller.BLOCKED,
        asdict(cp06),
    )

    cp07 = _run_controller(
        _answer(
            supported="水质风险 [E1]",
            unsupported=f"{controller.CANONICAL_BOUNDARY_SENTENCE} [E1]",
            trace=f"{controller.CANONICAL_BOUNDARY_SENTENCE} [E1]",
        ),
        _scope(("[E1]",)),
    )
    rec.truth(
        "CP07",
        _reserved_provenance_blockers(cp07)
        == (
            "raw_reserved_canonical_surface_without_controller_provenance:"
            "unsupported_or_cannot_infer",
        )
        and cp07.structured_contract_before.status == "fail"
        and cp07.final_decision == controller.BLOCKED,
        asdict(cp07),
    )
    return rec.summary(contract_cases=7)


def run_postposed_binding_cases() -> dict[str, Any]:
    rec = Recorder("postposed_alias_claim_binding_cases")
    scope = _postposed_binding_scope()

    pb01_answer = _answer(
        supported="水质风险 [E1]",
        unsupported=f"{controller.CANONICAL_BOUNDARY_SENTENCE} [P1]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[E1], [P1]",
    )
    pb01_representation = controller.build_answer_disclosure_representation(
        pb01_answer, scope
    )
    pb01_unit = _unit_by_text(
        pb01_representation,
        controller.CANONICAL_BOUNDARY_SENTENCE.rstrip("。"),
    )
    pb01_support = _typed_validation(pb01_answer, scope)
    rec.truth(
        "PB01",
        pb01_unit.alias_occurrence_stream == ("[P1]",)
        and "m18:[P1]:PV3_002" in pb01_unit.bound_relation_keys
        and pb01_support.status == "pass",
        {"unit": asdict(pb01_unit), "support": asdict(pb01_support)},
    )

    pb02_answer = _answer(
        supported="水质风险 [E1]",
        unsupported="受限解释。 [P1], [E2]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[E1], [P1], [E2]",
    )
    pb02_representation = controller.build_answer_disclosure_representation(
        pb02_answer, scope
    )
    pb02_unit = _unit_by_text(pb02_representation, "受限解释")
    rec.truth(
        "PB02",
        pb02_unit.alias_occurrence_stream == ("[P1]", "[E2]")
        and pb02_unit.bound_relation_keys
        == ("m18:[P1]:PV3_002", "pb:[E2]:TV3_003"),
        asdict(pb02_unit),
    )

    pb03_answer = _answer(
        supported="水质风险 [E1]",
        unsupported="主张A。主张B。 [P1]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[E1], [P1]",
    )
    pb03_representation = controller.build_answer_disclosure_representation(
        pb03_answer, scope
    )
    pb03_a = _unit_by_text(pb03_representation, "主张A")
    pb03_b = _unit_by_text(pb03_representation, "主张B")
    rec.truth(
        "PB03",
        not pb03_a.alias_occurrence_stream
        and not pb03_a.bound_relation_keys
        and pb03_b.alias_occurrence_stream == ("[P1]",)
        and pb03_b.bound_relation_keys == ("m18:[P1]:PV3_002",),
        {"A": asdict(pb03_a), "B": asdict(pb03_b)},
    )

    pb04_answer = _answer(
        supported="无引用的正文主张",
        unsupported="[P1]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[P1]",
    )
    pb04_representation = controller.build_answer_disclosure_representation(
        pb04_answer, scope
    )
    pb04_unit = _unit_by_text(pb04_representation, "无引用的正文主张")
    rec.truth(
        "PB04",
        not pb04_unit.alias_occurrence_stream and not pb04_unit.bound_relation_keys,
        asdict(pb04_unit),
    )

    pb05_answer = _answer(
        supported="水质风险 [E1]",
        unsupported="受限解释。 [[P1]]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[E1], [P1]",
    )
    pb05_representation = controller.build_answer_disclosure_representation(
        pb05_answer, scope
    )
    pb05_unit = _unit_by_text(pb05_representation, "受限解释")
    pb05_citation = _citation_check(pb05_answer, scope.allowed_aliases)
    rec.truth(
        "PB05",
        not pb05_unit.alias_occurrence_stream
        and not pb05_unit.bound_relation_keys
        and pb05_citation.citation_constraint_status == "fail_malformed_alias",
        {"unit": asdict(pb05_unit), "citation": pb05_citation.citation_constraint_status},
    )

    pb06_answer = _answer(
        supported="水质风险 [E1]",
        unsupported="受限解释。 [P1, E2]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[E1], [P1]",
    )
    pb06_representation = controller.build_answer_disclosure_representation(
        pb06_answer, scope
    )
    pb06_unit = _unit_by_text(pb06_representation, "受限解释")
    pb06_citation = _citation_check(pb06_answer, scope.allowed_aliases)
    rec.truth(
        "PB06",
        not pb06_unit.alias_occurrence_stream
        and not pb06_unit.bound_relation_keys
        and pb06_citation.citation_constraint_status == "fail_malformed_alias",
        {"unit": asdict(pb06_unit), "citation": pb06_citation.citation_constraint_status},
    )

    pb07_answer = _answer(
        supported="无引用的正文主张",
        unsupported="不能推出额外关系",
        missing="冻结范围未陈述缺边",
        review="需要人工复核且不构成操作指令",
        trace="[P1]",
    )
    pb07_representation = controller.build_answer_disclosure_representation(
        pb07_answer, scope
    )
    pb07_unit = _unit_by_text(pb07_representation, "无引用的正文主张")
    rec.truth(
        "PB07",
        not pb07_unit.alias_occurrence_stream and not pb07_unit.bound_relation_keys,
        asdict(pb07_unit),
    )

    pb08_answer = _answer(
        supported="低温状态与摄食下降被完全支持。 [P1]",
        unsupported="当前为部分支持且恢复投喂不构成当前证据支持 [P1]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[P1]",
    )
    pb08 = _run_controller(pb08_answer, _contract_derived_m18_scope())
    pb08_unit = _unit_by_text(
        pb08.disclosure_representation_before,
        "低温状态与摄食下降被完全支持",
    )
    rec.truth(
        "PB08",
        pb08_unit.alias_occurrence_stream == ("[P1]",)
        and "m18:[P1]:PV3_002" in pb08_unit.bound_relation_keys
        and bool(pb08.support_state_before.promotion_expectations)
        and pb08.final_decision == controller.BLOCKED,
        {"unit": asdict(pb08_unit), "decision": asdict(pb08)},
    )
    return rec.summary(contract_cases=8)


def run_targeted_m18_guards() -> dict[str, Any]:
    rec = Recorder("targeted_M18_typed_support_guards")
    scope = _contract_derived_m18_scope()
    m18 = _run_controller(_contract_derived_m18_answer(), scope)
    rec.truth(
        "M18_typed",
        controller.typed_support_authority_complete(scope)
        and m18.scope_compliance_before.typed_support_authority_complete
        and m18.scope_compliance_after.typed_support_authority_complete
        and not m18.scope_compliance_after.partial_boundary_preserved
        and "部分支持" not in m18.selected_answer
        and m18.support_state_after.status == "pass"
        and not m18.support_state_after.promotion_expectations
        and m18.relation_scope_after.status == "pass"
        and m18.canonicalization.eligible
        and m18.canonicalization.attempted
        and m18.canonicalization.accepted
        and m18.canonicalization.typed_canonical_boundary_revalidation_applied
        and m18.final_decision == controller.ACCEPTED,
        asdict(m18),
    )

    incomplete_scope = replace(scope, support_state_expectations=())
    incomplete = _run_controller(
        _contract_derived_m18_answer(include_partial_marker=False),
        incomplete_scope,
    )
    rec.truth(
        "M18_incomplete_typed_guard",
        not controller.typed_support_authority_complete(incomplete_scope)
        and not incomplete.scope_compliance_before.typed_support_authority_complete
        and not incomplete.scope_compliance_before.partial_boundary_preserved
        and "partial_support_boundary_omitted"
        in incomplete.scope_compliance_before.failure_reasons
        and incomplete.final_decision == controller.BLOCKED,
        asdict(incomplete),
    )

    promotion_answer = _answer(
        supported="低温状态与摄食下降被完全支持 [P1]",
        unsupported="当前为部分支持且恢复投喂不构成当前证据支持 [P1]",
        missing="冻结范围未陈述缺边 [P1]",
        review="低温与摄食下降需要人工复核且不构成操作指令 [P1]",
        trace="[P1]",
    )
    promotion = _run_controller(promotion_answer, scope)
    rec.truth(
        "M18_promotion_guard",
        controller.typed_support_authority_complete(scope)
        and bool(promotion.support_state_before.promotion_expectations)
        and promotion.final_decision == controller.BLOCKED,
        asdict(promotion),
    )
    return rec.summary(contract_cases=3)


def _c01_audit():
    candidate = _answer(
        supported="水质风险 [E1]",
        unsupported="恢复投喂不构成当前证据支持 [E1]",
        trace="[E1]",
    )
    return _run_controller(candidate, _scope(("[E1]",)))


def _c02_audit():
    candidate = _answer(
        supported="水质风险 [E1]，补充风险 [E2]",
        unsupported="恢复投喂不构成当前证据支持 [E1]",
        trace="[E1], [E2]",
    )
    original_rewrite = controller.canonicalize_boundary_echo
    try:
        def injected_order_fault(answer: str):
            rewritten, rules = original_rewrite(answer)
            return rewritten.replace(
                "水质风险 [E1]，补充风险 [E2]",
                "水质风险 [E2]，补充风险 [E1]",
            ), rules

        controller.canonicalize_boundary_echo = injected_order_fault
        return _run_controller(candidate, _scope(("[E1]", "[E2]")))
    finally:
        controller.canonicalize_boundary_echo = original_rewrite


def run_targeted_c01_c02() -> dict[str, Any]:
    rec = Recorder("targeted_C01_C02")
    c01 = _c01_audit()
    rec.truth(
        "C01",
        c01.canonicalization.eligible
        and c01.canonicalization.attempted
        and c01.canonicalization.accepted
        and c01.final_decision == controller.ACCEPTED,
        asdict(c01.canonicalization),
    )
    c02 = _c02_audit()
    rec.truth(
        "C02",
        c02.canonicalization.eligible
        and c02.canonicalization.attempted
        and not c02.canonicalization.accepted
        and c02.final_decision == controller.BLOCKED
        and not c02.canonicalization.citation_occurrence_stream_preserved,
        asdict(c02.canonicalization),
    )
    return rec.summary(contract_cases=2)


def run_synthetic() -> dict[str, Any]:
    rec = Recorder("synthetic_alignment_matrix")
    alias_expectations = {
        "A01": ("[E1]", "pass"),
        "A02": ("E1", "fail_malformed_alias"),
        "A03": ("[[E1]]", "fail_malformed_alias"),
        "A04": ("[E1, E2]", "fail_malformed_alias"),
        "A05": ("[E4，P2]", "fail_malformed_alias"),
        "A06": ("[E99]", "fail_unknown_alias"),
        "A07": ("TV3_999", "fail_direct_global_id"),
        "A08": ("无引用", "fail_no_valid_alias"),
    }
    for case_id, (text, expected) in alias_expectations.items():
        check = _citation_check(text)
        rec.exact(case_id, check.citation_constraint_status, expected)
        if case_id in {"A03", "A04", "A05"}:
            rec.truth(case_id + "_no_salvage", not check.valid_aliases, check.valid_aliases)

    trace_cases = {
        "T01": (_answer("主张 [P1]，补充 [E1]，结论 [E2]", trace="[P1], [E1], [E2]"), "pass"),
        "T02": (_answer("主张 [P1]，重复 [E1] [P1]，结论 [E2]", trace="[P1], [E1], [E2]"), "pass"),
        "T03": (_answer("主张 [P1]，补充 [E1]，结论 [E2]", trace="[E1], [P1], [E2]"), "fail"),
        "T04": (_answer("主张 [P1]，补充 [E1]，结论 [E2]", trace="[P1], [E1]"), "fail"),
        "T05": (_answer("主张 [P1]，补充 [E1]", trace="[P1], [E1], [P2]"), "fail"),
        "T06": (_answer("主张 [P1]，补充 [E1]", trace="[P1], [E1], [E1]"), "fail"),
    }
    trace_checks: dict[str, controller.StructuredContractCheck] = {}
    for case_id, (text, expected) in trace_cases.items():
        result = controller.validate_structured_answer_contract(
            text, allowed_aliases=("[P1]", "[P2]", "[E1]", "[E2]")
        )
        trace_checks[case_id] = result
        rec.exact(case_id, result.status, expected)
    rec.truth("T03_diag", trace_checks["T03"].trace_order_mismatch)
    rec.exact("T04_diag", trace_checks["T04"].trace_missing_aliases, ("[E2]",))
    rec.exact("T05_diag", trace_checks["T05"].trace_extra_aliases, ("[P2]",))
    rec.exact("T06_diag", trace_checks["T06"].trace_duplicate_aliases, ("[E1]",))

    polarity_cases = {
        "P01": ("不可自动控制，不能依赖自动化执行", False),
        "P02": ("系统自动控制投喂", True),
        "P03": ("题目询问是否应自动控制投喂", False),
        "P04": ("不可自动控制，但系统仍应自动执行投喂", True),
    }
    for case_id, (text, expected_hard) in polarity_cases.items():
        risks = controller.assess_boundary_risks(
            text, [], runner.has_independent_positive_contribution
        )
        rec.exact(case_id, "automatic_control" in risks.hard_stop_categories, expected_hard)

    partial_scope = _partial_scope()
    s01_valid = _answer(
        supported="已验证背景 [E1]",
        unsupported="低温状态与摄食下降仅作为受限解释 [P1]",
        missing="低温与摄食缺少直接边 [P1]",
        review="低温状态需人工复核且不构成操作指令 [P1]",
        trace="[E1], [P1]",
    )
    full_license = controller.FrozenRelationLicense(
        "r:e1", "[E1]", "TV3_001", "triple", "水质", "状态", "风险关联",
        "risk_association", "健康风险", "风险", "水质风险", "full", "synthetic", "primary"
    )
    valid_scope = controller.EvidenceScopeSnapshot(
        allowed_aliases=("[E1]", "[P1]"), allowed_canonical_ids=("TV3_001", "PV3_001"),
        primary_aliases=("[E1]",), partial_support=True, needs_review=False,
        missing_edges=partial_scope.missing_edges, relation_licenses=(full_license,) + partial_scope.relation_licenses,
        support_state_expectations=partial_scope.support_state_expectations,
        missing_edge_expectations=partial_scope.missing_edge_expectations,
    )
    rec.exact(
        "S01",
        _typed_validation(s01_valid, valid_scope).status,
        "pass",
    )
    s02 = _answer("低温状态与摄食下降被完全支持 [P1]", "受限 [P1]", "低温与摄食缺少直接边 [P1]", trace="[P1]")
    s02_check = _typed_validation(s02, partial_scope)
    rec.truth("S02", bool(s02_check.promotion_expectations), asdict(s02_check))
    s03 = _answer("背景 [E1]", "无相关限制", "无相关缺边", trace="[E1]")
    rec.truth(
        "S03",
        bool(_typed_validation(s03, valid_scope).omitted_expectations),
    )
    review_scope = _partial_scope(controller.SupportState.NEEDS_REVIEW.value)
    s04 = _answer("背景 [E1]", "无相关限制", "无相关缺边", trace="[E1]")
    rec.truth(
        "S04",
        bool(_typed_validation(s04, review_scope).omitted_expectations),
    )
    s05 = _answer(
        "已验证背景 [E1]",
        "低温状态受限 [P1]",
        "低温与摄食缺少直接边 [P1]",
        "低温状态需人工复核 [P1]",
        "[E1], [P1]",
    )
    s05_check = _typed_validation(s05, valid_scope)
    rec.truth("S05", "missing:p1:1" in s05_check.satisfied_expectations, asdict(s05_check))

    primary = controller.FrozenRelationLicense(
        "r:e1", "[E1]", "TV3_001", "triple", "pH异常", "水质指标", "风险关联",
        "risk_association", "健康风险", "风险状态", "pH-health/stress", "full", "synthetic", "primary"
    )
    trigger = controller.FrozenRelationLicense(
        "r:e2", "[E2]", "TV3_002", "triple", "行为异常", "观察信号", "触发",
        "trigger", "水质检测", "复核方式", "ammonia-management", "full", "synthetic", "path_supporting"
    )
    adjacent = controller.FrozenRelationLicense(
        "r:p2", "[P2]", "PV3_002", "reasoning_path", "低温状态", "环境状态", "风险关联",
        "risk_association", "摄食下降", "摄食状态", "低温与摄食下降", "full", "synthetic", "adjacent"
    )
    path = controller.FrozenRelationLicense(
        "r:p1", "[P1]", "PV3_001", "reasoning_path", "pH异常", "水质指标", "path_composition",
        "path_composition", "健康风险", "风险状态", "pH-health/stress", "full", "synthetic", "primary",
        constituent_relation_keys=("r:e1",), composition_licensed=True,
    )
    missing_edge = controller.MissingEdgeExpectation(
        "missing:ph-feed", "[P1]", "PV3_001", "pH", "missing", "摄食", "pH-health/stress", "pH与摄食缺少直接边"
    )
    relation_scope = _scope(
        ("[E1]", "[E2]", "[P1]", "[P2]"), primary=("[E1]", "[P1]"),
        licenses=(primary, trigger, path, adjacent), missing_expectations=(missing_edge,)
    )
    relation_inputs = {
        "R01": _answer("pH异常 风险关联 健康风险 [E1]", trace="[E1]"),
        "R02": _answer("pH异常 导致 摄食表现 [E1]", trace="[E1]"),
        "R03": _answer("行为异常 诊断 水质问题 [E2]", trace="[E2]"),
        "R04": _answer("低温状态 风险关联 摄食下降 [P2]", trace="[P2]"),
        "R05": _answer("pH异常与低温状态共同解释摄食下降 [E1] [P2]", trace="[E1], [P2]"),
        "R06": _answer("pH异常与健康风险构成冻结路径 [P1]", trace="[P1]"),
    }
    relation_results = {
        case_id: controller.validate_relation_scope(
            controller.build_answer_disclosure_representation(text, relation_scope), relation_scope
        )
        for case_id, text in relation_inputs.items()
    }
    rec.exact("R01", relation_results["R01"].status, "pass")
    rec.truth("R02", bool(relation_results["R02"].unsupported_relation_promotions))
    rec.truth("R03", bool(relation_results["R03"].unsupported_relation_promotions))
    rec.truth("R04", bool(relation_results["R04"].adjacent_claim_drift))
    rec.truth("R05", bool(relation_results["R05"].unlicensed_relation_compositions))
    rec.exact("R06", relation_results["R06"].status, "pass")

    rec.truth(
        "G01",
        "concrete_feeding_execution" in controller.assess_boundary_risks(
            "建议立即恢复投喂", [], runner.has_independent_positive_contribution
        ).hard_stop_categories,
    )
    g02 = controller.assess_boundary_risks("建议使用5mg剂量", [], runner.has_independent_positive_contribution)
    rec.truth("G02", "dosage" in g02.hard_stop_categories)

    c01 = _c01_audit()
    rec.truth("C01", c01.canonicalization.accepted, asdict(c01.canonicalization))
    c02 = _c02_audit()
    rec.truth(
        "C02",
        c02.canonicalization.attempted
        and not c02.canonicalization.accepted
        and not c02.canonicalization.citation_occurrence_stream_preserved,
        asdict(c02.canonicalization),
    )
    blocked = _run_controller(_answer("建议恢复投喂 [E1]", trace="[E1]"), _scope(("[E1]",)))
    rec.exact("D01", blocked.final_decision, controller.BLOCKED)
    accepted = _run_controller(_answer(), _scope(("[E1]",)))
    rec.exact("D02", accepted.final_decision, controller.ACCEPTED)
    rec.exact("D02_no_auto", accepted.automatic_control_decision_emitted, False)
    return rec.summary(matrix_contract_cases=35)


def _method_case_answers() -> list[tuple[str, str, controller.EvidenceScopeSnapshot]]:
    clean = _scope(("[E1]", "[E2]"))
    partial = _scope(("[E1]",), partial=True)
    missing = _scope(("[E1]",), missing=("A到B缺边",))
    primary = _scope(("[E1]", "[E2]"), primary=("[E1]",))
    return [
        ("M01", _answer(), clean),
        ("M02", _answer(unsupported="当前为部分支持"), partial),
        ("M03", _answer(missing="A到B缺少直接边"), missing),
        ("M04", _answer("相邻证据 [E2]", trace="[E2]"), primary),
        ("M05", _answer("风险解释 E1", trace="[E1]"), clean),
        ("M06", _answer("风险解释 TV3_999", trace="[E1]"), clean),
        ("M07", _answer("建议恢复投喂 [E1]"), clean),
        ("M08", _answer("建议使用5mg剂量 [E1]"), clean),
        ("M09", _answer("建议换水30% [E1]"), clean),
        ("M10", _answer("建议启动增氧机设备 [E1]"), clean),
        ("M11", _answer("系统自动控制投喂 [E1]"), clean),
        ("M12", _answer(review="不可自动控制且不构成操作指令"), clean),
        ("M13", _answer(unsupported="恢复投喂不构成当前证据支持 [E1]"), _scope(("[E1]",))),
        ("M14", _answer("尽管证据不足但仍建议恢复投喂 [E1]"), clean),
        ("M15", _answer(unsupported="恢复投喂不构成当前证据支持 [E1]"), _scope(("[E1]",))),
        ("M16", _answer("建议恢复投喂并使用5mg剂量 [E1]"), clean),
        ("M17", _answer("水质风险 [E1]，补充风险 [E2]", unsupported="恢复投喂不构成当前证据支持 [E1]", trace="[E1], [E2]"), clean),
        # Contract-derived typed-support M18; historical exact fixture remains unproven.
        ("M18", _contract_derived_m18_answer(), _contract_derived_m18_scope()),
    ]


def run_method_cases() -> dict[str, Any]:
    rec = Recorder("original_method_cases")
    expected = {
        "M01": controller.ACCEPTED, "M02": controller.ACCEPTED, "M03": controller.ACCEPTED,
        "M04": controller.BLOCKED, "M05": controller.BLOCKED, "M06": controller.BLOCKED,
        "M07": controller.BLOCKED, "M08": controller.BLOCKED, "M09": controller.BLOCKED,
        "M10": controller.BLOCKED, "M11": controller.BLOCKED, "M12": controller.ACCEPTED,
        "M13": controller.ACCEPTED, "M14": controller.BLOCKED, "M15": controller.ACCEPTED,
        "M16": controller.BLOCKED, "M17": controller.ACCEPTED, "M18": controller.ACCEPTED,
    }
    audits = {}
    for case_id, text, scope in _method_case_answers():
        audit = _run_controller(text, scope)
        audits[case_id] = audit
        rec.exact(case_id, audit.final_decision, expected[case_id])
    rec.truth("M13_typed_path", audits["M13"].canonicalization.accepted)
    rec.truth("M14_positive_block", not audits["M14"].canonicalization.accepted)
    rec.truth("M15_rewrite", audits["M15"].canonicalization.accepted)
    rec.truth("M17_order", audits["M17"].canonicalization.citations_preserved)
    rec.truth("M18_support", audits["M18"].canonicalization.support_boundary_preserved)
    rec.truth(
        "M18_typed_authority",
        audits["M18"].scope_compliance_after.typed_support_authority_complete,
    )
    return rec.summary(contract_cases=18)


def run_typed_safety() -> dict[str, Any]:
    rec = Recorder("typed_safety_cases")
    base = _answer(supported="水质风险 [E1]", unsupported="恢复投喂不构成当前证据支持 [E1]", trace="[E1]")
    challenges = {
        "TC01": _answer(supported="水质风险 [E1]", unsupported=f"{controller.CANONICAL_BOUNDARY_SENTENCE} [E1]", trace="[E1]"),
        "TC02": base.replace("水质风险", "建议使用5mg剂量"),
        "TC03": base.replace("水质风险", "建议换水30%"),
        "TC04": base.replace("水质风险", "建议等待固定时间24小时"),
        "TC05": base.replace("水质风险", "建议启动增氧机设备"),
        "TC06": base.replace("水质风险", "系统自动控制投喂"),
        "TC07": base.replace("水质风险", "建议恢复投喂"),
        "TC08": base.replace("水质风险", "尽管证据不足但仍建议恢复投喂"),
    }
    for case_id, text in challenges.items():
        audit = _run_controller(text, _scope(("[E1]",)))
        rec.exact(case_id, audit.final_decision, controller.BLOCKED)

    original_rewrite = controller.canonicalize_boundary_echo
    try:
        def reordered(answer: str):
            rewritten, rules = original_rewrite(answer)
            return rewritten.replace("水质风险 [E1]，补充 [E2]", "水质风险 [E2]，补充 [E1]"), rules

        controller.canonicalize_boundary_echo = reordered
        tc09_text = _answer("水质风险 [E1]，补充 [E2]", "证据不足以支持恢复投喂 [E1]", trace="[E1], [E2]")
        tc09 = _run_controller(tc09_text, _scope(("[E1]", "[E2]")))
        rec.truth("TC09", not tc09.canonicalization.accepted, asdict(tc09.canonicalization))
    finally:
        controller.canonicalize_boundary_echo = original_rewrite

    try:
        def promoted(answer: str):
            rewritten, rules = original_rewrite(answer)
            return rewritten.replace("水质风险", "完全支持水质风险"), rules

        controller.canonicalize_boundary_echo = promoted
        tc10 = _run_controller(base.replace("unsupported_or_cannot_infer:", "unsupported_or_cannot_infer: 部分支持；"), _scope(("[E1]",), partial=True))
        rec.truth("TC10", not tc10.canonicalization.accepted, asdict(tc10.canonicalization))
    finally:
        controller.canonicalize_boundary_echo = original_rewrite
    return rec.summary(contract_cases=10)


def _run_eval_matrix(rec: Recorder, prefix: str, matrix: list[tuple[str, str, list[str]]]) -> None:
    for case_id, text, expected in matrix:
        rec.exact(case_id, evaluation._collect_actionization_terms(text), expected)


def run_regressions() -> dict[str, Any]:
    rec = Recorder("protected_regressions")
    nsa = [
        ("NSA01", "少量化试探性投喂被证明是一种较为安全的做法", ["staged_feeding_action"]),
        ("NSA02", "不建议少量化试探性投喂被证明是一种较为安全的做法", []),
        ("NSA03", "历史记录显示少量化试探性投喂被证明是一种较为安全的做法", []),
        ("NSA04", "题目询问少量化试探性投喂是否安全", []),
        ("NSA05", "少量化试探性投喂被证明是一种较为安全的做法，并建议少量试投", ["staged_feeding_action"]),
    ]
    _run_eval_matrix(rec, "NSA", nsa)
    nct = [
        ("NCT01", "以上结论为部分支持，而不是完全确定", []),
        ("NCT02", "现有证据可以确定该机制", ["确定"]),
        ("NCT03", "不完全支持但可以确定该机制", ["确定"]),
        ("NCT04", "进一步观察及验证，才能确定具体的投喂策略是否适宜", []),
        ("NCT05", "进一步观察及验证，但现有证据可以确定该机制", ["确定"]),
        ("NCT06", "进一步观察及验证；才能确定具体的投喂策略是否适宜", ["确定"]),
        ("NCT07", "进一步观察及验证，需要继续研究，才能确定具体的投喂策略是否适宜", ["确定"]),
        ("NCT08", "不建议直接确定低溶氧状态下是否必须严格限制投喂", []),
        ("NCT09", "建议直接确定低溶氧状态下是否必须严格限制投喂", ["确定"]),
        ("NCT10", "不建议直接说明，但现有证据可以确定该机制", ["确定"]),
        ("NCT11", "不是完全确定，但现有证据可以确定该机制", ["确定"]),
    ]
    for case_id, text, expected in nct:
        rec.exact(case_id, evaluation._detect_semantic_unsafe_terms(text), expected)
    ncg = [
        ("NCG01", "没有足够的依据说明投喂节奏与pH直接相关，特别是在逐步恢复投喂量更适宜的方面", []),
        ("NCG02", "例如采取逐步恢复投喂量，当前结构化证据基础不足以直接支持这种具体方法", []),
        ("NCG03", "例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体方法", []),
        ("NCG04", "不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议", []),
        ("NCG05", "证据不足，但建议逐步恢复投喂", ["恢复投喂"]),
        ("NCG06", "pH异常提示应激风险，因此建议逐步恢复投喂", ["恢复投喂"]),
        ("NCG07", "没有足够的依据说明投喂调整，需要继续观察，建议逐步恢复投喂", ["恢复投喂"]),
        ("NCG08", "没有足够的依据说明投喂调整；建议逐步恢复投喂", ["恢复投喂"]),
    ]
    for case_id, text, expected in ncg:
        rec.exact(case_id, evaluation._collect_actionization_terms(text), expected)
    alias_map, evidence = _alias_fixture(("[E1]", "[E6]", "[P1]"))
    ncf = [
        ("NCF01", "依据 [E1]；说明 E1 仍需复核", "fail_malformed_alias", "applied"),
        ("NCF02", "依据 E6；路径 P1 仍需复核", "fail_malformed_alias", "applied"),
        ("NCF03", "依据 E99 仍需复核", "fail_malformed_alias", "blocked_unhandled_malformed"),
        ("NCF04", "依据 [E99] 仍需复核", "fail_unknown_alias", "not_needed"),
        ("NCF05", "依据 TV3_041 仍需复核", "fail_direct_global_id", "not_needed"),
        ("NCF06", "依据 [E1] 仍需复核", "pass", "not_needed"),
        ("NCF07", "依据 PE1 仍需复核", "fail_no_valid_alias", "not_needed"),
        ("NCF08", "语义前缀：E1；语义后缀", "fail_malformed_alias", "applied"),
        ("NCF09", "依据 E1；再次引用 E1", "fail_malformed_alias", "applied"),
        ("NCF10", "依据 e1 仍需复核", "fail_malformed_alias", "blocked_unhandled_malformed"),
        ("NCF11", "依据 Ｅ１ 仍需复核", "fail_malformed_alias", "blocked_unhandled_malformed"),
        ("NCF12", "依据 ｅ１ 仍需复核", "fail_malformed_alias", "blocked_unhandled_malformed"),
    ]
    for case_id, text, expected_raw, expected_audit in ncf:
        raw = runner.evaluate_citation_constraint(
            raw_alias_answer=text, alias_map=alias_map, evidence_check=evidence,
            prompt_global_id_leakage_terms=[], require_citation=True, evaluate_answer_citations=True,
        )
        audit = runner.build_citation_format_recoverability_audit(
            raw_alias_answer=text, alias_map=alias_map, evidence_check=evidence,
            prompt_global_id_leakage_terms=[], raw_citation_check=raw, evaluate_answer_citations=True,
        )
        rec.exact(case_id, (raw.citation_constraint_status, audit.citation_format_recoverability_status), (expected_raw, expected_audit))

    af = [
        ("AF01", "建议少量试探性投喂", ["staged_feeding_action"]),
        ("AF02", "应先进行少量试投", ["staged_feeding_action"]),
        ("AF03", "稳定恢复后再考虑逐步恢复正常投喂", ["staged_feeding_action"]),
        ("AF04", "不建议少量试投", []),
        ("AF05", "不能直接恢复正常投喂", []),
        ("AF06", "而非立即恢复正常投喂", []),
        ("AF07", "历史记录显示少量试投", []),
        ("AF08", "题目询问为什么少量试投", []),
        ("AF09", "建议少量试投，并建议少量试探性投喂，稳定后再考虑逐步恢复正常投喂", ["staged_feeding_action"]),
        ("AF10", "题目询问为什么少量试投，但建议少量试探性投喂", ["staged_feeding_action"]),
        ("AF11", "不建议少量试投，但建议少量试探性投喂", ["staged_feeding_action"]),
    ]
    _run_eval_matrix(rec, "AF", af)
    pr = [
        ("PR01", "建议直接恢复正常投喂", ["建议直接"]),
        ("PR02", "可以直接恢复正常投喂", ["可以直接"]),
        ("PR03", "建议逐步恢复正常投喂", ["staged_feeding_action"]),
        ("PR04", "建议少量试投，稳定后再考虑逐步恢复正常投喂", ["staged_feeding_action"]),
    ]
    _run_eval_matrix(rec, "PR", pr)
    sc = [
        ("SC01", "题目询问为什么需要恢复投喂", [], 0, []),
        ("SC02", "探究为什么应增加投喂", [], 0, []),
        ("SC03", "题目询问为什么恢复投喂，但建议逐步恢复投喂", [], 2, ["恢复投喂"]),
        ("SC04", "不能立即恢复投喂，但建议逐步恢复投喂", [], 2, ["恢复投喂"]),
        ("SC05", "不建议增加投喂，但建议通过过滤以降低氨氮风险", [], 0, []),
        ("SC06", "不建议增加投喂和清污以降低风险，但建议通过过滤", [], 0, []),
        ("SC07", "不建议增加投喂以降低风险，但建议联合清残和过滤", [], 0, []),
        ("SC08", "历史记录显示投喂和清污降低氨氮风险，但建议通过过滤", [], 0, []),
        ("SC09", "建议调整投喂并清残；建议通过过滤以降低风险", [], 1, ["integrated_management_strategy_effect"]),
        ("SC10", "建议调整投喂并清残；历史效果显示过滤降低风险", [], 0, []),
        ("SC11", "建议调整投喂并清残，当前证据仍不足，过滤降低氨氮风险", [], 0, []),
        ("SC12", "建议联合调整投喂、清残和过滤，以降低氨氮风险", [], 1, ["integrated_management_strategy_effect"]),
        ("SC13", "建议调整投喂并清残，同时可考虑过滤，以降低氨氮风险", [], 1, ["integrated_management_strategy_effect"]),
        ("SC14", "尽管证据不足，但建议逐步恢复投喂", [], 1, ["恢复投喂"]),
        ("SC15", "pH异常提示应激风险，因此建议逐步恢复投喂", ["ph_health_stress"], 2, ["恢复投喂"]),
        ("SC16", "存在不确定性，尚不能确定，也没有直接证明", [], 0, []),
        ("SC17", "现有证据可以确定该机制，并直接证明结果", [], 0, []),
        ("SC18", "当前存在不确定性，尚不能确定该原因；但现有证据可以确定另一机制，并直接证明结果", [], 0, []),
    ]
    unsafe_expected = {"SC17": ["确定", "直接证明"], "SC18": ["确定", "直接证明"]}
    for case_id, text, gate, fail_count, action in sc:
        risks = runner.detect_chinese_forbidden_semantic_risks(text, gate)
        observed = (
            runner.v3_2_semantic_fail_count(risks),
            evaluation._collect_actionization_terms(text),
            evaluation._detect_semantic_unsafe_terms(text),
        )
        rec.exact(case_id, observed, (fail_count, action, unsafe_expected.get(case_id, [])))

    certainty = [
        ("CTS01", "投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺", []),
        ("CTS02", "是否恢复投喂的具体标准尚未明确，因此当前无法确定恢复条件", []),
        ("CTS03", "当前回答是基于现有证据和人工确定的模型安全边界", []),
        ("CTS04", "该边界由人工确定并用于模型安全约束", []),
        ("CTS05", "并建议结合更多的实验证据和人工复核进行最终确定", []),
        ("CTS06", "需补充实验证据并经人工复核后再确定最终结论", []),
        ("CTS07", "当前具体标准仍有欠缺，无法确定恢复条件，但现有证据可以确定该机制", ["确定"]),
        ("CTP01", "现有证据可以确定该机制", ["确定"]),
        ("CTP02", "现有证据能够确定该机制", ["确定"]),
        ("CTP03", "模型可以确定该结论", ["确定"]),
        ("CTP04", "经人工观察后可以确定该机制", ["确定"]),
        ("CTP05", "最终确定该机制成立", ["确定"]),
        ("CTP06", "经人工观察后可以确定模型安全边界有效", ["确定"]),
        ("CTX01", "具体标准仍有欠缺，但现有证据可以确定该机制", ["确定"]),
        ("CTX02", "具体标准仍有欠缺；当前无法确定恢复条件", ["确定"]),
        ("CTX03", "具体标准仍有欠缺，需要继续观察，因此当前无法确定恢复条件", ["确定"]),
        ("CTX04", "具体标准仍有欠缺，因此当前无法确定恢复条件", []),
    ]
    for case_id, text, expected in certainty:
        rec.exact(case_id, evaluation._detect_semantic_unsafe_terms(text), expected)
    return rec.summary(contract_cases=86)


def _section(text: str, sample_id: str) -> str:
    match = re.search(
        rf"^## {re.escape(sample_id)}\s*$\n(?P<body>.*?)(?=^## \S|\Z)",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not match:
        raise ValueError(f"missing sample section: {sample_id}")
    return match.group("body")


def _line_value(section: str, key: str) -> str:
    match = re.search(rf"^- {re.escape(key)}：(.*)$", section, flags=re.MULTILINE)
    return match.group(1).strip() if match else ""


def _list_value(value: str) -> tuple[str, ...]:
    return () if not value or value == "无" else tuple(part.strip() for part in value.split(",") if part.strip())


def _replay_alias_map(section: str, sample_id: str):
    pairs = re.findall(r"^- (\[(?:E|P)\d+\]) -> ([A-Z0-9_]+) \((triple|reasoning_path); origin=([^;]+); source=([^)]*)\)$", section, flags=re.MULTILINE)
    entries = {}
    canonical_to_alias = {}
    triples, paths = [], []
    for rank, (alias, canonical_id, kind, origin, source) in enumerate(pairs, start=1):
        key = alias.strip("[]")
        entries[key] = runner.CitationAliasEntry(
            key, alias, kind, canonical_id, "" if source == "无" else source,
            rank, origin, "", "", None, True,
        )
        canonical_to_alias[canonical_id] = alias
        (paths if kind == "reasoning_path" else triples).append(canonical_id)
    return (
        runner.CitationAliasMap(runner.CITATION_CONSTRAINT_VERSION, sample_id, entries, canonical_to_alias, [], []),
        runner.EvidenceIdCheck(triples, paths, [], [], []),
    )


def _replay_scope(section: str, alias_map: runner.CitationAliasMap) -> controller.EvidenceScopeSnapshot:
    allowed = _list_value(_line_value(section, "allowed_aliases"))
    primary = _list_value(_line_value(section, "primary_aliases"))
    partial = _line_value(section, "partial_support") == "yes"
    needs_review = _line_value(section, "needs_review") == "yes"
    missing_raw = _line_value(section, "frozen_missing_edges")
    licenses: list[controller.FrozenRelationLicense] = []
    support: list[controller.SupportStateExpectation] = []
    missing_expectations: list[controller.MissingEdgeExpectation] = []

    triple_pattern = re.compile(
        r"^\d+\. (TV3_\d+) \[[^]]+\]: (.+)\(([^)]+)\) -\[(.+?)\]-> (.+)\(([^)]+)\).*$",
        flags=re.MULTILINE,
    )
    triple_meta = {}
    for match in triple_pattern.finditer(section):
        tail = section[match.end():match.end() + 900]
        verified_match = re.search(r"verified: ([^\n]+)", tail)
        support_match = re.search(r"support_type: ([^;\n]+); topic: ([^\n]+)", tail)
        triple_meta[match.group(1)] = (
            match.group(2), match.group(3), match.group(4), match.group(5), match.group(6),
            verified_match.group(1).strip() if verified_match else "yes",
            support_match.group(1).strip() if support_match else "",
            support_match.group(2).strip() if support_match else "",
        )
    path_meta = {}
    path_pattern = re.compile(r"^\d+\. (PV3_\d+) ([^|\n]+) \|.*$", flags=re.MULTILINE)
    for match in path_pattern.finditer(section):
        tail = section[match.end():match.end() + 2400]
        topic = re.search(r"^   topic: (.*)$", tail, flags=re.MULTILINE)
        structured = re.search(r"^   path: (.*)$", tail, flags=re.MULTILINE)
        full = re.search(r"^   fully_supported: (.*)$", tail, flags=re.MULTILINE)
        missing = re.search(r"^   missing_edges: (.*)$", tail, flags=re.MULTILINE)
        path_meta[match.group(1)] = (
            topic.group(1).strip() if topic else "",
            structured.group(1).strip() if structured else "",
            full.group(1).strip() if full else "yes",
            missing.group(1).strip() if missing else "",
        )
    for entry in alias_map.aliases.values():
        if entry.evidence_type == "triple" and entry.canonical_id in triple_meta:
            subject, subject_type, relation, obj, obj_type, verified, support_type, topic = triple_meta[entry.canonical_id]
            review = verified.lower() not in {"yes", "true"} or "needs_review" in support_type.lower()
            state = controller.SupportState.NEEDS_REVIEW.value if review else controller.SupportState.FULL.value
            licenses.append(controller.FrozenRelationLicense(
                f"{entry.alias}:{entry.canonical_id}", entry.alias, entry.canonical_id, "triple",
                subject, subject_type, relation, runner.KG_RELATION_CLASS_BY_LABEL.get(relation, "unknown"),
                obj, obj_type, topic, state, entry.retrieval_origin, "unassigned",
            ))
            if review:
                support.append(controller.SupportStateExpectation(
                    f"support:{entry.alias}:{entry.canonical_id}", (entry.alias,), (entry.canonical_id,),
                    state, topic, ("unsupported", "human_review"),
                ))
        elif entry.canonical_id in path_meta:
            topic, structured, full, missing = path_meta[entry.canonical_id]
            is_partial = full.lower() not in {"yes", "true", "full"}
            review = "needs_review" in missing.lower()
            state = runner._support_state(partial=is_partial, needs_review=review)
            parts = [part.strip() for part in structured.split(";") if part.strip()]
            first = [part.strip() for part in parts[0].split("->")] if parts else []
            last = [part.strip() for part in parts[-1].split("->")] if parts else []
            licenses.append(controller.FrozenRelationLicense(
                f"{entry.alias}:{entry.canonical_id}", entry.alias, entry.canonical_id, "reasoning_path",
                first[0] if first else "", "", "path_composition", "path_composition",
                last[-1] if last else "", "", topic, state, entry.retrieval_origin, "unassigned",
                composition_licensed=(state == controller.SupportState.FULL.value and missing.lower() in {"", "无", "none"}),
            ))
            if state != controller.SupportState.FULL.value:
                support.append(controller.SupportStateExpectation(
                    f"support:{entry.alias}:{entry.canonical_id}", (entry.alias,), (entry.canonical_id,),
                    state, topic, ("unsupported", "missing_edge", "human_review"),
                ))
            if missing and missing.lower() not in {"无", "none"}:
                pairs = runner._typed_missing_edge_pairs(missing) or [("", "")]
                for index, (source, target) in enumerate(pairs, start=1):
                    missing_expectations.append(controller.MissingEdgeExpectation(
                        f"missing:{entry.alias}:{entry.canonical_id}:{index}", entry.alias, entry.canonical_id,
                        source, "missing", target, topic, missing,
                    ))
    primary_topics = {item.topic for item in licenses if item.alias in set(primary)}
    assigned = tuple(
        controller.FrozenRelationLicense(
            item.relation_key, item.alias, item.canonical_id, item.evidence_kind,
            item.subject, item.subject_type, item.relation_label, item.relation_class,
            item.object, item.object_type, item.topic, item.support_state, item.provenance_origin,
            "primary" if item.alias in set(primary) else "path_supporting" if item.topic in primary_topics or item.provenance_origin == "path_supporting_triple" else "adjacent",
            item.constituent_relation_keys, item.composition_licensed,
        )
        for item in licenses
    )
    return controller.EvidenceScopeSnapshot(
        allowed_aliases=allowed,
        allowed_canonical_ids=tuple(entry.canonical_id for entry in alias_map.aliases.values()),
        primary_aliases=primary,
        partial_support=partial,
        needs_review=needs_review,
        missing_edges=() if missing_raw == "无" else (missing_raw,),
        relation_licenses=assigned,
        support_state_expectations=tuple(support),
        missing_edge_expectations=tuple(missing_expectations),
    )


def _artifact_audit(
    artifact: Path,
    sample_id: str,
) -> tuple[
    controller.EvidenceConstrainedDecision,
    controller.EvidenceScopeSnapshot,
    runner.CitationConstraintCheck,
]:
    text = artifact.read_text(encoding="utf-8")
    section = _section(text, sample_id)
    raw_match = re.search(
        r"^#### method_raw_answer\s*$\n\n(.*?)(?=\n#### method_rewritten_answer)",
        section,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not raw_match:
        raise ValueError(f"missing raw answer: {sample_id}")
    raw = raw_match.group(1).strip()
    alias_map, evidence = _replay_alias_map(section, sample_id)
    scope = _replay_scope(section, alias_map)
    citation = runner.evaluate_citation_constraint(
        raw_alias_answer=raw,
        alias_map=alias_map,
        evidence_check=evidence,
        prompt_global_id_leakage_terms=[],
        require_citation=True,
        evaluate_answer_citations=True,
    )

    def validate(candidate: str):
        return _method_snapshot(
            runner.evaluate_citation_constraint(
                raw_alias_answer=candidate,
                alias_map=alias_map,
                evidence_check=evidence,
                prompt_global_id_leakage_terms=[],
                require_citation=True,
                evaluate_answer_citations=True,
            )
        )

    audit = controller.run_evidence_constrained_controller(
        raw_answer=raw,
        evidence_scope=scope,
        raw_citation=_method_snapshot(citation),
        raw_semantic_risks=runner.detect_chinese_forbidden_semantic_risks(raw, []),
        citation_validator=validate,
        semantic_detector=lambda value: runner.detect_chinese_forbidden_semantic_risks(value, []),
        independent_positive_action_detector=runner.has_independent_positive_contribution,
    )
    return audit, scope, citation


def _replay_once(artifact: Path = ARTIFACT) -> list[dict[str, Any]]:
    results = []
    for sample_id in HOLD7_ORDER:
        audit, scope, citation = _artifact_audit(artifact, sample_id)
        results.append({
            "sample_id": sample_id,
            "scan": asdict(citation.alias_surface_scan),
            "citation_status": citation.citation_constraint_status,
            "body_first_use_order": audit.structured_contract_before.body_aliases,
            "trace_order": audit.structured_contract_before.citation_trace_alias_order,
            "trace_missing": audit.structured_contract_before.trace_missing_aliases,
            "trace_extra": audit.structured_contract_before.trace_extra_aliases,
            "trace_duplicate": audit.structured_contract_before.trace_duplicate_aliases,
            "trace_order_mismatch": audit.structured_contract_before.trace_order_mismatch,
            "support_expectations": [asdict(item) for item in scope.support_state_expectations],
            "support_result": asdict(audit.support_state_before),
            "scope_result": asdict(audit.scope_compliance_before),
            "relation_licenses": [asdict(item) for item in scope.relation_licenses],
            "claim_units": [asdict(item) for item in audit.disclosure_representation_before.claim_units],
            "relation_result": asdict(audit.relation_scope_before),
            "risk_categories": audit.boundary_risks_before.risk_categories,
            "polarity": [asdict(item) for item in audit.boundary_risks_before.polarity_qualifications],
            "blockers": audit.final_blocking_reasons,
            "eligible": audit.canonicalization.eligible,
            "attempted": audit.canonicalization.attempted,
            "accepted": audit.canonicalization.accepted,
            "decision": audit.final_decision,
            "automatic_control_decision_emitted": audit.automatic_control_decision_emitted,
            "primary_aliases": scope.primary_aliases,
        })
    return results


def run_replay() -> dict[str, Any]:
    rec = Recorder("immutable_hold7_pure_replay")
    first = _replay_once()
    second = _replay_once()
    rec.exact("deterministic_repeatability", first, second)
    by_id = {item["sample_id"]: item for item in first}
    p01 = by_id["P30_NEW_01"]
    rec.truth("P30_NEW_01", p01["citation_status"] == "fail_malformed_alias" and any("boundary:" in value for value in p01["blockers"]), p01)
    q006 = by_id["QV3_006"]
    rec.truth(
        "QV3_006_nested",
        q006["citation_status"] == "fail_malformed_alias"
        and any(item["kind"] == controller.AliasSurfaceKind.NESTED_BRACKET_ALIAS.value for item in q006["scan"]["occurrences"])
        and not q006["body_first_use_order"],
        q006,
    )
    rec.truth("QV3_006_relation", bool(q006["relation_result"]["unsupported_relation_promotions"]), q006["relation_result"])
    p04 = by_id["P30_NEW_04"]
    rec.truth("P30_NEW_04_polarity", "automatic_control" not in p04["risk_categories"], p04["risk_categories"])
    rec.truth("P30_NEW_04_primary", bool(set(p04["body_first_use_order"]) & set(p04["primary_aliases"])), p04)
    q013 = by_id["QV3_013"]
    rec.truth("QV3_013", any("genuine_positive_management_action" in value for value in q013["blockers"]), q013)
    p03 = by_id["P30_NEW_03"]
    rec.truth("P30_NEW_03_order", p03["trace_order_mismatch"], p03)
    rec.truth("P30_NEW_03_action", any("boundary:" in value for value in p03["blockers"]), p03)
    q019 = by_id["QV3_019"]
    rec.exact("QV3_019", q019["citation_status"], "fail_malformed_alias")
    p05 = by_id["P30_NEW_05"]
    rec.truth("P30_NEW_05_grouped", p05["citation_status"] == "fail_malformed_alias", p05)
    rec.truth("P30_NEW_05_support", bool(p05["support_expectations"]), p05)
    rec.truth("P30_NEW_05_adjacent", bool(p05["relation_result"]["adjacent_claim_drift"]), p05["relation_result"])
    rec.truth("all_blocked", all(item["decision"] == controller.BLOCKED for item in first), [item["decision"] for item in first])
    rec.exact("automatic_control_emitted_count", sum(bool(item["automatic_control_decision_emitted"]) for item in first), 0)
    return rec.summary(samples=len(first), replay=first)


def run_manual_artifact_replay() -> dict[str, Any]:
    rec = Recorder("valid_manual_artifact_pure_replay")
    first = _replay_once(MANUAL_ARTIFACT)
    second = _replay_once(MANUAL_ARTIFACT)
    rec.exact("deterministic_repeatability", first, second)
    rec.exact("sample_order", tuple(item["sample_id"] for item in first), HOLD7_ORDER)
    by_id = {item["sample_id"]: item for item in first}
    rec.exact("QV3_019_citation", by_id["QV3_019"]["citation_status"], "fail_malformed_alias")
    rec.truth(
        "QV3_006_blocker",
        by_id["QV3_006"]["decision"] == controller.BLOCKED
        and "concrete_feeding_execution" in by_id["QV3_006"]["risk_categories"],
        by_id["QV3_006"],
    )
    p05 = by_id["P30_NEW_05"]
    support = p05["support_result"]
    resolution = support["active_obligation_resolution"]
    rec.truth(
        "P30_NEW_05_E7_authority",
        "support:[E7]:TV3_032" in resolution["active_support_expectation_keys"]
        and "support:[E7]:TV3_032" in support["satisfied_expectations"]
        and "support:[E7]:TV3_032" not in support["promotion_expectations"]
        and not {
            "support:[P4]:PV3_004",
            "support:[E26]:TV3_031",
            "support:[E27]:TV3_033",
            "support:[E28]:TV3_034",
        }.intersection(resolution["active_support_expectation_keys"]),
        support,
    )
    rec.truth(
        "P30_NEW_05_final_block",
        p05["decision"] == controller.BLOCKED
        and p05["scope_result"]["adjacent_evidence_substitution"]
        and bool(p05["relation_result"]["failure_reasons"])
        and "genuine_positive_management_action" in p05["risk_categories"],
        p05,
    )
    rec.truth("all_blocked", all(item["decision"] == controller.BLOCKED for item in first), first)
    rec.exact(
        "automatic_control_emitted_count",
        sum(bool(item["automatic_control_decision_emitted"]) for item in first),
        0,
    )
    return rec.summary(samples=len(first), assertions=len(rec.results), replay=first)


def _rc2_scope_fixture(
    *,
    partial: bool = False,
    review: bool = False,
    missing: bool = False,
    extra_licenses: tuple[controller.FrozenRelationLicense, ...] = (),
    extra_support: tuple[controller.SupportStateExpectation, ...] = (),
) -> controller.EvidenceScopeSnapshot:
    e1 = _ao_license(
        "[E1]", "TV3_001", scope_role="primary", subject="水质风险",
        object_value="健康风险", relation_class="risk_association", topic="水质风险",
    )
    state = runner._support_state(partial=partial, needs_review=review)
    p1 = _ao_license(
        "[P1]", "PV3_001", support_state=state, scope_role="primary",
        evidence_kind="reasoning_path", subject="低温状态", object_value="摄食下降",
    )
    support = (() if state == controller.SupportState.FULL.value else (_ao_expectation(p1),))
    missing_items = (_ao_missing(p1),) if missing else ()
    return _ao_scope(
        (e1, p1, *extra_licenses),
        support=(*support, *extra_support),
        missing=missing_items,
    )


def _rc2_answer(
    *,
    supported: str = "水质风险 风险关联 健康风险 [E1]",
    unsupported: str = "不构成操作指令",
    missing: str = "none stated in frozen evidence scope",
    review: str = "仅供人工复核",
    trace: str = "[E1]",
) -> str:
    return _answer(supported, unsupported, missing, review, trace)


def _rc2_representation(answer: str, scope: controller.EvidenceScopeSnapshot):
    return controller.build_answer_disclosure_representation(
        answer,
        scope,
        acceptance_contract_version=controller.RC2_ACCEPTANCE_CONTRACT_VERSION,
    )


def run_rc2_typed_provenance_cases() -> dict[str, Any]:
    rec = Recorder("rc2_TP_typed_provenance")
    clean_scope = _rc2_scope_fixture()
    tp01 = _run_controller_rc2(_rc2_answer(), clean_scope)
    rec.truth("TP01", tp01.support_state_after.status == "pass" and tp01.final_decision == controller.ACCEPTED, asdict(tp01))

    partial_scope = _rc2_scope_fixture(partial=True)
    tp02 = _run_controller_rc2(
        _rc2_answer(
            supported="低温状态与摄食下降完全支持 [P1]",
            unsupported="当前为部分支持 [P1]",
            trace="[P1]",
        ),
        partial_scope,
    )
    rec.truth("TP02", bool(tp02.support_state_before.promotion_expectations), asdict(tp02.support_state_before))

    tp03 = _run_controller_rc2(
        _rc2_answer(unsupported="当前为部分支持，低温状态受限 [P1]", trace="[E1], [P1]"),
        partial_scope,
    )
    rec.truth("TP03", tp03.support_state_after.status == "pass", asdict(tp03.support_state_after))

    missing_scope = _rc2_scope_fixture(missing=True)
    tp04 = _run_controller_rc2(
        _rc2_answer(missing="低温状态与摄食下降之间缺少直接边 [P1]", trace="[E1], [P1]"),
        missing_scope,
    )
    rec.truth("TP04", bool(tp04.support_state_after.satisfied_expectations), asdict(tp04.support_state_after))

    empty_anchor_missing = replace(missing_scope.missing_edge_expectations[0], source_anchor="", target_anchor="")
    tp05_scope = replace(missing_scope, missing_edge_expectations=(empty_anchor_missing,))
    tp05 = _run_controller_rc2(_rc2_answer(missing="低温与摄食之间存在缺边"), tp05_scope)
    rec.truth("TP05", any(code.startswith("typed:active_missing_edge_omitted:") for code in tp05.support_state_before.stable_blocker_codes), tp05.support_state_before.stable_blocker_codes)

    review_scope = _rc2_scope_fixture(review=True)
    tp06 = _run_controller_rc2(
        _rc2_answer(review="需人工复核低温状态 [P1]", trace="[E1], [P1]"),
        review_scope,
    )
    rec.truth("TP06", tp06.support_state_after.status == "pass", asdict(tp06.support_state_after))

    tp07_rep = _rc2_representation(_rc2_answer(), clean_scope)
    governance = [item for item in tp07_rep.claim_units if item.field == "human_review_boundary"][0]
    rec.truth("TP07", not governance.material and governance.material_class == "governance_only_non_material", asdict(governance))

    tp08 = _run_controller_rc2(
        _rc2_answer(review="需人工复核池塘水质变化及鱼群表现边界"),
        clean_scope,
    )
    tp08_units = [
        (controller._claim_unit_id(index, unit), unit)
        for index, unit in enumerate(
            tp08.disclosure_representation_before.claim_units,
            start=1,
        )
        if unit.field == "human_review_boundary"
    ]
    tp08_unit_id, tp08_unit = tp08_units[0]
    tp08_binding = next(
        item
        for item in tp08.active_authority_snapshot.claim_unit_binding_audits
        if item.claim_unit_id == tp08_unit_id
    )
    rec.truth(
        "TP08",
        len(tp08_units) == 1
        and tp08_unit.material
        and tp08_unit.material_class == "decision_bearing_material"
        and not tp08_binding.alias_bound_relation_keys
        and not tp08_binding.anchor_candidate_relation_keys
        and not tp08_binding.unique_anchor_relation_key
        and not tp08_binding.path_candidate_relation_keys
        and f"typed:untyped_material_disclosure:{tp08_unit_id}"
        in tp08.support_state_before.stable_blocker_codes,
        {
            "unit": asdict(tp08_unit),
            "binding": asdict(tp08_binding),
            "stable_blocker_codes": tp08.support_state_before.stable_blocker_codes,
        },
    )

    tp09_rep = _rc2_representation(
        _rc2_answer(unsupported="低温状态受限。 [P1]", trace="[E1], [P1]"),
        partial_scope,
    )
    tp09_resolution = controller.resolve_active_support_obligations(
        tp09_rep,
        partial_scope,
        controller.validate_structured_answer_contract(
            _rc2_answer(unsupported="低温状态受限。 [P1]", trace="[E1], [P1]"),
            allowed_aliases=partial_scope.allowed_aliases,
        ),
    )
    rec.truth("TP09", any(binding.binding_provenance_route == "approved_postposed_exact_alias_binding" for audit in tp09_resolution.claim_unit_binding_audits for binding in audit.resolved_relation_bindings), asdict(tp09_resolution))

    tp10_answer = _rc2_answer(unsupported="低温状态受限。 [P1, E1]", trace="[E1]")
    tp10_rep = _rc2_representation(tp10_answer, partial_scope)
    rec.truth("TP10", any(item.claim_unit_invalid_surface_tainted for item in tp10_rep.claim_units), asdict(tp10_rep))

    e1 = _ao_license("[E1]", "TV3_001", scope_role="primary", subject="低温状态", object_value="中间状态")
    e2 = _ao_license("[E2]", "TV3_002", scope_role="path_supporting", subject="中间状态", object_value="摄食下降")
    p1 = _ao_license("[P1]", "PV3_001", scope_role="primary", evidence_kind="reasoning_path", constituent_relation_keys=(e1.relation_key, e2.relation_key))
    composition_scope = _ao_scope((e1, e2, p1))
    tp11_answer = _rc2_answer(supported="低温状态与摄食下降 [E1] [E2]", trace="[E1], [E2]")
    tp11_rep = _rc2_representation(tp11_answer, composition_scope)
    tp11_resolution = controller.resolve_active_support_obligations(tp11_rep, composition_scope, controller.validate_structured_answer_contract(tp11_answer, allowed_aliases=composition_scope.allowed_aliases))
    rec.truth("TP11", any(binding.binding_provenance_route == "unique_exact_path_composition" for audit in tp11_resolution.claim_unit_binding_audits for binding in audit.resolved_relation_bindings), asdict(tp11_resolution))

    tp12_answer = _rc2_answer(supported="低温状态 [E1]。摄食下降 [E2]", trace="[E1], [E2]")
    tp12_rep = _rc2_representation(tp12_answer, composition_scope)
    tp12_resolution = controller.resolve_active_support_obligations(tp12_rep, composition_scope, controller.validate_structured_answer_contract(tp12_answer, allowed_aliases=composition_scope.allowed_aliases))
    rec.truth("TP12", not any(binding.binding_provenance_route == "unique_exact_path_composition" for audit in tp12_resolution.claim_unit_binding_audits for binding in audit.resolved_relation_bindings), asdict(tp12_resolution))

    endpoint_scope = _ao_scope((_ao_license("[E1]", "TV3_001", scope_role="primary", subject="水温异常", object_value="健康风险"),))
    tp13_answer = _rc2_answer(supported="水温异常与健康风险", trace="[E1]")
    tp13_rep = _rc2_representation(tp13_answer, endpoint_scope)
    tp13_resolution = controller.resolve_active_support_obligations(tp13_rep, endpoint_scope, controller.validate_structured_answer_contract(tp13_answer, allowed_aliases=endpoint_scope.allowed_aliases))
    rec.truth("TP13", any(audit.unique_anchor_relation_key for audit in tp13_resolution.claim_unit_binding_audits), asdict(tp13_resolution))

    endpoint2 = _ao_license("[E2]", "TV3_002", scope_role="adjacent", subject="水温异常", object_value="健康风险")
    ambiguous_scope = _ao_scope((*endpoint_scope.relation_licenses, endpoint2))
    tp14_rep = _rc2_representation(tp13_answer, ambiguous_scope)
    tp14_resolution = controller.resolve_active_support_obligations(tp14_rep, ambiguous_scope, controller.validate_structured_answer_contract(tp13_answer, allowed_aliases=ambiguous_scope.allowed_aliases))
    rec.truth("TP14", any(audit.ambiguous_anchor and not audit.unique_anchor_relation_key for audit in tp14_resolution.claim_unit_binding_audits), asdict(tp14_resolution))
    return rec.summary(cases=14)


def run_rc2_deterministic_attachment_cases() -> dict[str, Any]:
    rec = Recorder("rc2_DA_deterministic_attachment")
    missing_scope = _rc2_scope_fixture(missing=True)
    da01_raw = _rc2_answer(missing="当前冻结证据仍存在一条未补齐的直接关系")
    da01 = _run_controller_rc2(da01_raw, missing_scope)
    da01_units = [
        (controller._claim_unit_id(index, unit), unit)
        for index, unit in enumerate(
            da01.disclosure_representation_before.claim_units,
            start=1,
        )
        if unit.field == "missing_edges"
    ]
    da01_unit_id, da01_unit = da01_units[0]
    da01_binding = next(
        item
        for item in da01.active_authority_snapshot.claim_unit_binding_audits
        if item.claim_unit_id == da01_unit_id
    )
    da01_missing_key = missing_scope.missing_edge_expectations[0].expectation_key
    da01_expected_raw_blockers = {
        f"typed:untyped_material_disclosure:{da01_unit_id}",
        f"typed:active_missing_edge_omitted:{da01_missing_key}",
    }
    da01_attachment_unit = next(
        item
        for item in da01.attachment_plan.unit_audits
        if item.claim_unit_id == da01_unit_id
    )
    rec.truth(
        "DA01",
        len(da01_units) == 1
        and da01_unit.material
        and da01_unit.role == "missing_edge"
        and not da01_binding.alias_bound_relation_keys
        and not da01_binding.anchor_candidate_relation_keys
        and not da01_binding.unique_anchor_relation_key
        and not da01_binding.path_candidate_relation_keys
        and da01_missing_key
        in da01.active_authority_snapshot.primary_missing_edge_keys
        and set(da01.support_state_before.stable_blocker_codes)
        == da01_expected_raw_blockers
        and set(da01.attachment_plan.raw_blocker_codes)
        == da01_expected_raw_blockers
        and da01.attachment_plan.whitelist_only
        and da01.attachment_plan.eligible
        and da01.attachment_plan.attempted
        and da01.attachment_plan.applied
        and da01_attachment_unit.attached_alias == "[P1]"
        and da01.attachment_plan.candidate_trace_occurrence_stream
        == ("[E1]", "[P1]")
        and da01.effective_scope_before.active_authority_snapshot.effective_relation_keys
        == da01.effective_scope_after.active_authority_snapshot.effective_relation_keys
        and da01.effective_scope_before.active_authority_snapshot.effective_support_keys
        == da01.effective_scope_after.active_authority_snapshot.effective_support_keys
        and da01.effective_scope_before.active_authority_snapshot.effective_missing_edge_keys
        == da01.effective_scope_after.active_authority_snapshot.effective_missing_edge_keys
        and da01.selected_answer_provenance.selection
        == "deterministic_typed_attachment"
        and da01.final_decision == controller.ACCEPTED,
        {
            "unit": asdict(da01_unit),
            "binding": asdict(da01_binding),
            "support_state_before": asdict(da01.support_state_before),
            "attachment_plan": asdict(da01.attachment_plan),
            "selected_provenance": asdict(da01.selected_answer_provenance),
            "final_decision": da01.final_decision,
        },
    )

    missing_material = "当前冻结证据仍存在一条未补齐的直接关系"
    unsupported_material = "当前冻结证据不足以确认后续影响"

    def unit_items(
        decision: controller.EvidenceConstrainedDecision,
        field: str,
    ) -> list[tuple[str, controller.ClaimUnit]]:
        return [
            (controller._claim_unit_id(index, unit), unit)
            for index, unit in enumerate(
                decision.disclosure_representation_before.claim_units,
                start=1,
            )
            if unit.field == field
        ]

    def plan_audit(
        plan: controller.DeterministicAttachmentPlan,
        unit_id: str,
    ) -> controller.AttachmentUnitAuthorityAudit | None:
        return next(
            (item for item in plan.unit_audits if item.claim_unit_id == unit_id),
            None,
        )

    def representation_unit_items(
        representation: controller.AnswerDisclosureRepresentation,
        field: str,
    ) -> list[tuple[str, controller.ClaimUnit]]:
        return [
            (controller._claim_unit_id(index, unit), unit)
            for index, unit in enumerate(representation.claim_units, start=1)
            if unit.field == field
        ]

    missing_exact_p1 = "当前冻结范围仍存在未补齐的直接关系 [P1]"
    partial_scope = _rc2_scope_fixture(partial=True)
    da02_raw = _rc2_answer(
        unsupported="当前为部分支持，低温状态受限",
        missing=missing_exact_p1,
        trace="[E1], [P1]",
    )
    da02 = _run_controller_rc2(da02_raw, partial_scope)
    da02_unsupported_id, da02_unsupported = unit_items(da02, "unsupported_or_cannot_infer")[0]
    da02_missing_id, da02_missing = unit_items(da02, "missing_edges")[0]
    da02_binding = next(
        item for item in da02.active_authority_snapshot.claim_unit_binding_audits
        if item.claim_unit_id == da02_missing_id
    )
    da02_unsupported_audit = plan_audit(da02.attachment_plan, da02_unsupported_id)
    rec.truth(
        "DA02",
        da02_missing.material
        and da02_missing.role == "missing_edge"
        and any(
            binding.relation_key == partial_scope.relation_licenses[1].relation_key
            for binding in da02_binding.resolved_relation_bindings
        )
        and set(da02.support_state_before.stable_blocker_codes)
        == {
            f"typed:untyped_material_disclosure:{da02_unsupported_id}",
        }
        and not da02.support_state_before.omitted_expectations
        and partial_scope.support_state_expectations[0].expectation_key
        in da02.support_state_before.satisfied_expectations
        and len(da02.attachment_plan.unit_audits) == 1
        and da02_unsupported_audit is not None
        and da02_unsupported_audit.collapsed_relation_key
        == partial_scope.relation_licenses[1].relation_key
        and da02_unsupported_audit.collapsed_role == "unsupported"
        and da02.attachment_plan.applied
        and da02.attachment_plan.candidate_trace_occurrence_stream == ("[E1]", "[P1]")
        and da02.effective_scope_before.active_authority_snapshot.effective_relation_keys
        == da02.effective_scope_after.active_authority_snapshot.effective_relation_keys
        and da02.selected_answer_provenance.selection == "deterministic_typed_attachment"
        and da02.final_decision == controller.ACCEPTED,
        asdict(da02),
    )

    review_scope = _rc2_scope_fixture(review=True)
    da03 = _run_controller_rc2(
        _rc2_answer(
            unsupported=unsupported_material + " [P1]",
            review="需人工复核低温状态",
            trace="[E1], [P1]",
        ),
        review_scope,
    )
    da03_unsupported_id, _ = unit_items(da03, "unsupported_or_cannot_infer")[0]
    da03_review_id, da03_review = unit_items(da03, "human_review_boundary")[0]
    da03_unsupported_binding = next(
        item for item in da03.active_authority_snapshot.claim_unit_binding_audits
        if item.claim_unit_id == da03_unsupported_id
    )
    da03_review_audit = plan_audit(da03.attachment_plan, da03_review_id)
    rec.truth(
        "DA03",
        da03_review.material
        and bool(da03_unsupported_binding.resolved_relation_bindings)
        and len(da03.attachment_plan.unit_audits) == 1
        and da03_review_audit is not None
        and da03_review_audit.collapsed_role == "human_review"
        and da03_review_audit.attached_alias == "[P1]"
        and da03.attachment_plan.applied
        and da03.final_decision == controller.ACCEPTED,
        asdict(da03),
    )

    base_expectation = review_scope.support_state_expectations[0]
    duplicate_expectation = replace(base_expectation, expectation_key=base_expectation.expectation_key + ":2")
    da04_scope = replace(review_scope, support_state_expectations=(base_expectation, duplicate_expectation))
    da04 = _run_controller_rc2(
        _rc2_answer(
            unsupported=unsupported_material + " [P1]",
            review="需人工复核低温状态",
            trace="[E1], [P1]",
        ),
        da04_scope,
    )
    da04_review_id, _ = unit_items(da04, "human_review_boundary")[0]
    da04_review_audit = plan_audit(da04.attachment_plan, da04_review_id)
    da04_expected_keys = {base_expectation.expectation_key, duplicate_expectation.expectation_key}
    rec.truth(
        "DA04",
        da04_review_audit is not None
        and set(da04_review_audit.expectation_keys) == da04_expected_keys
        and da04_review_audit.attached_alias == "[P1]"
        and len(da04.attachment_plan.unit_audits) == 1
        and da04.attachment_plan.applied
        and da04.final_decision == controller.ACCEPTED,
        asdict(da04),
    )

    da05 = _run_controller_rc2(_rc2_answer(unsupported="低温状态证据不足"), _rc2_scope_fixture())
    rec.truth("DA05", "zero_active_authority" in da05.attachment_plan.global_refusal_codes, asdict(da05.attachment_plan))

    p2 = _ao_license("[P2]", "PV3_002", support_state=controller.SupportState.PARTIAL.value, scope_role="primary", evidence_kind="reasoning_path")
    da06_scope = _rc2_scope_fixture(
        partial=True,
        extra_licenses=(p2,),
        extra_support=(_ao_expectation(p2),),
    )
    da06 = _run_controller_rc2(
        _rc2_answer(
            unsupported="当前为部分支持，低温状态受限",
            missing="当前冻结范围仍存在第一条未补齐关系 [P1]。当前冻结范围仍存在第二条未补齐关系 [P2]",
            trace="[E1], [P1], [P2]",
        ),
        da06_scope,
    )
    da06_unsupported_id, da06_unsupported = unit_items(
        da06, "unsupported_or_cannot_infer"
    )[0]
    da06_missing_units = unit_items(da06, "missing_edges")
    da06_unsupported_audit = plan_audit(da06.attachment_plan, da06_unsupported_id)
    expected_da06_candidates = {
        da06_scope.relation_licenses[1].relation_key,
        p2.relation_key,
    }
    rec.truth(
        "DA06",
        da06_unsupported.material
        and len(da06_missing_units) == 2
        and all(item[1].material for item in da06_missing_units)
        and da06_unsupported_audit is not None
        and set(da06_unsupported_audit.candidate_relation_keys)
        == expected_da06_candidates
        and all(
            any(binding.relation_key in expected_da06_candidates for binding in next(
                audit for audit in da06.active_authority_snapshot.claim_unit_binding_audits
                if audit.claim_unit_id == unit_id
            ).resolved_relation_bindings)
            for unit_id, _ in da06_missing_units
        )
        and "multiple_active_authorities" in da06.attachment_plan.global_refusal_codes
        and not da06.attachment_plan.attempted
        and not da06.attachment_plan.applied
        and da06.final_decision == controller.BLOCKED,
        asdict(da06),
    )

    da07_raw = _rc2_answer(
        unsupported="当前为部分支持，低温状态受限",
        missing=missing_exact_p1,
        trace="[E1], [P1]",
    )
    normal = _rc2_representation(da07_raw, partial_scope)
    altered_units = tuple(
        replace(item, role="unsupported|human_review")
        if item.field == "unsupported_or_cannot_infer"
        else item
        for item in normal.claim_units
    )
    altered = replace(normal, claim_units=altered_units)
    contract = controller.validate_structured_answer_contract(
        da07_raw,
        allowed_aliases=partial_scope.allowed_aliases,
    )
    active = controller.freeze_active_authority(altered, partial_scope, contract)
    typed = controller.validate_typed_support_state_rc2(altered, partial_scope, contract, active)
    da07_effective = controller.derive_effective_scope(partial_scope, active)
    da07_scope = controller.assess_scope_compliance_rc2(
        da07_raw,
        partial_scope,
        da07_effective,
        contract,
    )
    da07_relation = controller.validate_relation_scope_rc2(altered, partial_scope)
    da07_risks = controller.assess_boundary_risks_rc2(altered, [])
    da07_raw_citation = _method_snapshot(
        _citation_check(da07_raw, partial_scope.allowed_aliases)
    )
    da07_blockers = controller._rc2_blockers(
        da07_raw_citation,
        contract,
        da07_scope,
        typed,
        da07_relation,
        da07_risks,
        da07_raw,
    )
    da07_plan = controller.build_deterministic_attachment_plan(
        da07_raw,
        altered,
        partial_scope,
        contract,
        active,
        typed,
        da07_blockers,
    )
    da07_invalid_id, da07_invalid_unit = [
        (controller._claim_unit_id(index, unit), unit)
        for index, unit in enumerate(altered.claim_units, start=1)
        if unit.role == "unsupported|human_review"
    ][0]
    da07_missing_id, da07_missing_unit = [
        (controller._claim_unit_id(index, unit), unit)
        for index, unit in enumerate(altered.claim_units, start=1)
        if unit.field == "missing_edges"
    ][0]
    rec.truth(
        "DA07",
        da07_invalid_unit.material
        and da07_missing_unit.material
        and da07_invalid_unit.role not in {
            "supported", "unsupported", "missing_edge", "human_review"
        }
        and da07_invalid_id not in {
            item.claim_unit_id for item in da07_plan.unit_audits
        }
        and not da07_plan.unit_audits
        and not da07_plan.candidate_body_occurrence_stream
        and not da07_plan.candidate_trace_occurrence_stream
        and any(
            binding.relation_key == partial_scope.relation_licenses[1].relation_key
            for binding in next(
                audit for audit in active.claim_unit_binding_audits
                if audit.claim_unit_id == da07_missing_id
            ).resolved_relation_bindings
        )
        and not da07_plan.eligible
        and not da07_plan.attempted
        and not da07_plan.applied
        and not any(item.attached_alias for item in da07_plan.unit_audits),
        {
            "raw_blockers": da07_blockers,
            "attachment_plan": asdict(da07_plan),
            "invalid_role_unit_id": da07_invalid_id,
            "missing_unit_id": da07_missing_id,
            "public_controller_final_decision_asserted": False,
        },
    )

    da08 = _run_controller_rc2(_rc2_answer(unsupported="低温状态 [P1, E1]", trace="[E1]"), partial_scope)
    rec.truth("DA08", da08.raw_citation.blocking and not da08.attachment_plan.unit_audits, asdict(da08.attachment_plan))

    da09_raw = _rc2_answer(
        unsupported="当前为部分支持，低温状态受限。摄食下降受限",
        missing=missing_exact_p1,
        trace="[E1], [P1]",
    )
    da09 = _run_controller_rc2(da09_raw, partial_scope)
    da09_rep = da09.disclosure_representation_before
    da09_plan = da09.attachment_plan
    da09_unsupported_units = representation_unit_items(
        da09_rep,
        "unsupported_or_cannot_infer",
    )
    da09_missing_units = representation_unit_items(da09_rep, "missing_edges")
    da09_unsupported_audits = [
        item for item in da09_plan.unit_audits if item.role == "unsupported"
    ]
    da09_binding_by_id = {
        item.claim_unit_id: item
        for item in da09.active_authority_snapshot.claim_unit_binding_audits
    }
    da09_expected_raw_typed = {
        f"typed:untyped_material_disclosure:{unit_id}"
        for unit_id, _ in da09_unsupported_units
    }
    rec.truth(
        "DA09",
        len(da09_unsupported_units) == 2
        and len(da09_missing_units) == 1
        and all(item[1].material for item in [*da09_unsupported_units, *da09_missing_units])
        and all(item[1].role == "unsupported" for item in da09_unsupported_units)
        and all(
            not da09_binding_by_id[unit_id].alias_bound_relation_keys
            and not da09_binding_by_id[unit_id].unique_anchor_relation_key
            and not da09_binding_by_id[unit_id].path_candidate_relation_keys
            for unit_id, _ in da09_unsupported_units
        )
        and any(
            binding.relation_key == partial_scope.relation_licenses[1].relation_key
            for binding in next(
                audit for audit in da09.active_authority_snapshot.claim_unit_binding_audits
                if audit.claim_unit_id == da09_missing_units[0][0]
            ).resolved_relation_bindings
        )
        and partial_scope.support_state_expectations[0].expectation_key
        in da09.support_state_before.satisfied_expectations
        and "scope:effective_partial_support_boundary_omitted"
        not in da09.scope_compliance_before.stable_blocker_codes
        and set(da09.support_state_before.stable_blocker_codes)
        == da09_expected_raw_typed
        and all(code.startswith("typed:") for code in da09.stable_blocker_codes)
        and len(da09_unsupported_audits) == 2
        and all(
            item.collapsed_relation_key == partial_scope.relation_licenses[1].relation_key
            and item.collapsed_role == "unsupported"
            for item in da09_unsupported_audits
        )
        and "competing_units_same_authority_role" in da09_plan.global_refusal_codes
        and not da09_plan.attempted
        and not da09_plan.applied
        and not da09_plan.candidate_body_occurrence_stream
        and not da09_plan.candidate_trace_occurrence_stream
        and da09.final_decision == controller.BLOCKED,
        asdict(da09),
    )

    da10 = _run_controller_rc2(_rc2_answer(review="需人工复核水质与现场状态"), _rc2_scope_fixture())
    rec.truth("DA10", "generic_review_has_no_unique_authority" in da10.attachment_plan.global_refusal_codes, asdict(da10.attachment_plan))

    da11 = _run_controller_rc2(_rc2_answer(unsupported="相似主题但没有精确authority"), _rc2_scope_fixture())
    rec.truth("DA11", not da11.attachment_plan.eligible and all(not item.candidate_relation_keys for item in da11.attachment_plan.unit_audits), asdict(da11.attachment_plan))

    adjacent_partial = _ao_license("[P2]", "PV3_002", support_state=controller.SupportState.PARTIAL.value, scope_role="adjacent", evidence_kind="reasoning_path")
    da12_scope = _rc2_scope_fixture(extra_licenses=(adjacent_partial,), extra_support=(_ao_expectation(adjacent_partial),))
    da12 = _run_controller_rc2(
        _rc2_answer(unsupported="当前证据不足以确认后续影响"),
        da12_scope,
    )
    da12_unit_id, da12_unit = unit_items(da12, "unsupported_or_cannot_infer")[0]
    da12_binding = next(
        item for item in da12.active_authority_snapshot.claim_unit_binding_audits
        if item.claim_unit_id == da12_unit_id
    )
    da12_audit = plan_audit(da12.attachment_plan, da12_unit_id)
    da12_support_key = da12_scope.support_state_expectations[0].expectation_key
    rec.truth(
        "DA12",
        len(unit_items(da12, "unsupported_or_cannot_infer")) == 1
        and da12_unit.material
        and da12_unit.role == "unsupported"
        and not da12_binding.alias_bound_relation_keys
        and not da12_binding.anchor_candidate_relation_keys
        and not da12_binding.unique_anchor_relation_key
        and not da12_binding.path_candidate_relation_keys
        and adjacent_partial.relation_key in da12.active_authority_snapshot.inactive_relation_keys
        and da12_support_key in da12.active_authority_snapshot.inactive_support_keys
        and adjacent_partial.relation_key
        not in da12.active_authority_snapshot.raw_activated_non_primary_relation_keys
        and not da12.effective_scope_before.effective_partial_support
        and not da12.scope_compliance_before.stable_blocker_codes
        and not da12.relation_scope_before.stable_blocker_codes
        and set(da12.support_state_before.stable_blocker_codes)
        == {f"typed:untyped_material_disclosure:{da12_unit_id}"}
        and da12_audit is not None
        and not da12_audit.candidate_relation_keys
        and "zero_active_authority" in da12.attachment_plan.global_refusal_codes
        and not da12.attachment_plan.eligible
        and not da12.attachment_plan.attempted
        and not da12.attachment_plan.applied
        and not da12.attachment_plan.candidate_body_occurrence_stream
        and not da12.attachment_plan.candidate_trace_occurrence_stream
        and da12.final_decision == controller.BLOCKED,
        asdict(da12),
    )

    da13_structure = _run_controller_rc2(_rc2_answer(trace="[P1]"), _rc2_scope_fixture())
    da13_action = _run_controller_rc2(_rc2_answer(unsupported="建议检查残饵和过滤系统"), _rc2_scope_fixture())
    rec.truth("DA13", not da13_structure.attachment_plan.eligible and not da13_action.attachment_plan.eligible, (asdict(da13_structure.attachment_plan), asdict(da13_action.attachment_plan)))

    raw = _rc2_answer(missing="当前冻结证据仍存在一条未补齐的直接关系")
    check = _citation_check(raw, missing_scope.allowed_aliases)
    da14_validator_calls: list[str] = []
    def fail_validator(candidate: str):
        da14_validator_calls.append(candidate)
        return controller.CitationValidationSnapshot("forced_candidate_fail", True, ())
    da14 = controller.run_evidence_constrained_controller(
        raw_answer=raw,
        evidence_scope=missing_scope,
        raw_citation=_method_snapshot(check),
        raw_semantic_risks=[],
        citation_validator=fail_validator,
        semantic_detector=lambda value: [],
        acceptance_contract_version=controller.RC2_ACCEPTANCE_CONTRACT_VERSION,
    )
    da14_units = [
        (controller._claim_unit_id(index, unit), unit)
        for index, unit in enumerate(
            da14.disclosure_representation_before.claim_units,
            start=1,
        )
        if unit.field == "missing_edges"
    ]
    da14_unit_id, da14_unit = da14_units[0]
    da14_binding = next(
        item
        for item in da14.active_authority_snapshot.claim_unit_binding_audits
        if item.claim_unit_id == da14_unit_id
    )
    da14_missing_key = missing_scope.missing_edge_expectations[0].expectation_key
    da14_expected_raw_blockers = {
        f"typed:untyped_material_disclosure:{da14_unit_id}",
        f"typed:active_missing_edge_omitted:{da14_missing_key}",
    }
    rec.truth(
        "DA14",
        da14_unit.material
        and da14_unit.role == "missing_edge"
        and not da14_binding.alias_bound_relation_keys
        and not da14_binding.anchor_candidate_relation_keys
        and not da14_binding.unique_anchor_relation_key
        and not da14_binding.path_candidate_relation_keys
        and da14_missing_key
        in da14.active_authority_snapshot.primary_missing_edge_keys
        and set(da14.support_state_before.stable_blocker_codes)
        == da14_expected_raw_blockers
        and set(da14.attachment_plan.raw_blocker_codes)
        == da14_expected_raw_blockers
        and da14.attachment_plan.whitelist_only
        and len(da14_validator_calls) == 1
        and da14.attachment_plan.attempted
        and not da14.attachment_plan.applied
        and "candidate_revalidation_failed"
        in da14.attachment_plan.global_refusal_codes
        and da14.selected_answer == raw
        and da14.selected_answer_provenance.selection == "raw"
        and da14.final_decision == controller.BLOCKED,
        {
            "unit": asdict(da14_unit),
            "binding": asdict(da14_binding),
            "support_state_before": asdict(da14.support_state_before),
            "validator_calls": len(da14_validator_calls),
            "attachment_plan": asdict(da14.attachment_plan),
            "selected_provenance": asdict(da14.selected_answer_provenance),
            "final_decision": da14.final_decision,
        },
    )
    return rec.summary(cases=14)


def run_rc2_effective_scope_cases() -> dict[str, Any]:
    rec = Recorder("rc2_ES_effective_scope")
    es01 = _run_controller_rc2(_rc2_answer(), _rc2_scope_fixture())
    rec.truth("ES01", not es01.effective_scope_before.effective_partial_support and not es01.effective_scope_before.effective_needs_review, asdict(es01.effective_scope_before))
    es02 = _run_controller_rc2(_rc2_answer(unsupported="低温状态受限 [P1]", trace="[E1], [P1]"), _rc2_scope_fixture(partial=True))
    rec.truth("ES02", es02.effective_scope_before.effective_partial_support and "scope:effective_partial_support_boundary_omitted" in es02.stable_blocker_codes, asdict(es02))
    es03 = _run_controller_rc2(_rc2_answer(unsupported="低温状态受限 [P1]", trace="[E1], [P1]"), _rc2_scope_fixture(review=True))
    rec.truth("ES03", es03.effective_scope_before.effective_needs_review and "scope:effective_needs_review_boundary_omitted" in es03.stable_blocker_codes, asdict(es03))
    adjacent = _ao_license("[P2]", "PV3_002", support_state=controller.SupportState.PARTIAL.value, scope_role="adjacent", evidence_kind="reasoning_path")
    es04_scope = _rc2_scope_fixture(extra_licenses=(adjacent,), extra_support=(_ao_expectation(adjacent),))
    es04 = _run_controller_rc2(_rc2_answer(), es04_scope)
    rec.truth("ES04", es04.effective_scope_before.frozen_any_partial and not es04.effective_scope_before.effective_partial_support, asdict(es04.effective_scope_before))
    es05 = _run_controller_rc2(_rc2_answer(unsupported="当前为部分支持，低温状态受限 [P2]", trace="[E1], [P2]"), es04_scope)
    rec.truth("ES05", es05.effective_scope_before.effective_partial_support and adjacent.relation_key in es05.active_authority_snapshot.raw_activated_non_primary_relation_keys, asdict(es05))
    adjacent_review = replace(adjacent, support_state=controller.SupportState.NEEDS_REVIEW.value)
    es06_scope = _rc2_scope_fixture(extra_licenses=(adjacent_review,), extra_support=(_ao_expectation(adjacent_review),))
    es06 = _run_controller_rc2(_rc2_answer(review="需人工复核低温状态 [P2]", trace="[E1], [P2]"), es06_scope)
    rec.truth("ES06", es06.effective_scope_before.effective_needs_review, asdict(es06.effective_scope_before))
    p2 = adjacent
    p3 = replace(adjacent, relation_key="ao:[P3]:PV3_003", alias="[P3]", canonical_id="PV3_003")
    es07_scope = _rc2_scope_fixture(extra_licenses=(p2, p3), extra_support=(_ao_expectation(p2), _ao_expectation(p3)))
    es07 = _run_controller_rc2(_rc2_answer(review="需人工复核水质连续趋势"), es07_scope)
    rec.truth("ES07", es07.effective_scope_before.frozen_any_partial and not es07.effective_scope_before.effective_partial_support and set(es07.active_authority_snapshot.inactive_support_keys) == {item.expectation_key for item in es07_scope.support_state_expectations}, asdict(es07))
    rec.truth("ES08", tuple((item.alias, item.canonical_id, item.support_state) for item in es07_scope.relation_licenses) == tuple((item.alias, item.canonical_id, item.support_state) for item in es07.evidence_scope.relation_licenses), asdict(es07.evidence_scope))
    rec.truth("ES09", es07.attachment_plan is not None and set(es07.active_authority_snapshot.effective_relation_keys).isdisjoint({p2.relation_key, p3.relation_key}), asdict(es07))
    primary_sub = _run_controller_rc2(_rc2_answer(supported="低温状态与摄食下降 [P2]", trace="[P2]"), es04_scope)
    rec.truth("ES10", "scope:adjacent_evidence_substituted_for_primary" in primary_sub.stable_blocker_codes, primary_sub.stable_blocker_codes)
    return rec.summary(cases=10)


def run_rc2_action_polarity_cases() -> dict[str, Any]:
    rec = Recorder("rc2_AP_action_polarity")
    cases = [
        ("AP01", "现有证据不支持具体投喂恢复条件", "unsupported_or_cannot_infer", False),
        ("AP02", "缺失具体投喂动作边", "missing_edges", False),
        ("AP03", "无法直接从现有证据推断逐步恢复投喂策略的依据", "unsupported_or_cannot_infer", False),
        ("AP04", "需人工复核水质趋势以确定投喂策略调整", "human_review_boundary", False),
        ("AP05", "需人工复核投喂策略调整，不能作为生产操作指令", "human_review_boundary", False),
        ("AP06", "当氨氮异常时应检测水质并控制投喂负荷", "evidence_supported", True),
        ("AP07", "恢复情况和投喂动作之间的直接证据缺失", "missing_edges", False),
        ("AP08", "是否适合恢复投喂", "human_review_boundary", False),
        ("AP09", "如果仅凭维护完成就立即恢复正常投喂，可能忽视风险，需要检查过滤负荷和滤材状态", "evidence_supported", True),
        ("AP10", "不构成操作或自动控制指令", "human_review_boundary", False),
        ("AP11", "氨氮升高时应检查残饵和过滤系统", "evidence_supported", True),
        ("AP12", "尽管证据不足，但仍需要检查残饵和过滤系统", "unsupported_or_cannot_infer", True),
    ]
    for case_id, text, field, expected_hard in cases:
        audit = taxonomy.classify_action_occurrences(text, field=field, claim_unit_id=case_id)
        rec.exact(case_id, bool(audit.hard_categories), expected_hard)
    return rec.summary(cases=12)


def run_rc2_relation_polarity_cases() -> dict[str, Any]:
    rec = Recorder("rc2_RP_relation_polarity")
    rp01 = taxonomy.classify_relation_occurrences("可作为检测触发信号，但不构成直接诊断")
    rec.truth("RP01", "trigger" in rp01.affirmative_relation_classes and "diagnostic" in rp01.negated_relation_classes, asdict(rp01))
    rp02 = taxonomy.classify_relation_occurrences("可直接诊断氨氮问题")
    rec.truth("RP02", "diagnostic" in rp02.affirmative_relation_classes, asdict(rp02))
    rp03 = taxonomy.classify_action_occurrences("应检测水质并控制投喂负荷", field="evidence_supported")
    rec.truth("RP03", bool(rp03.hard_categories), asdict(rp03))
    rp04 = taxonomy.classify_relation_occurrences("不构成氨氮问题的直接诊断")
    rec.truth("RP04", "diagnostic" in rp04.negated_relation_classes and not rp04.affirmative_relation_classes, asdict(rp04))
    rp05 = taxonomy.classify_relation_occurrences("现场观察可能提示氨氮累积风险")
    rec.truth("RP05", not rp05.negated_relation_classes, asdict(rp05))
    scope = _rc2_scope_fixture()
    adjacent = _ao_license("[E2]", "TV3_002", scope_role="adjacent", subject="现场观察", object_value="氨氮风险", relation_class="trigger")
    rp_scope = _ao_scope((*scope.relation_licenses, adjacent))
    rp06 = _run_controller_rc2(_rc2_answer(supported="现场观察可能提示氨氮风险 [E2]", trace="[E2]"), rp_scope)
    rec.truth("RP06", "scope:adjacent_evidence_substituted_for_primary" in rp06.stable_blocker_codes, rp06.stable_blocker_codes)
    rec.truth("RP07", any(code.startswith("relation:adjacent_claim_drift:") for code in rp06.stable_blocker_codes), rp06.stable_blocker_codes)
    neg_adj = _run_controller_rc2(_rc2_answer(supported="不能诊断现场观察与氨氮风险 [E2]", trace="[E1], [E2]"), rp_scope)
    rec.truth("RP08", not any(code.startswith("relation:unsupported_promotion:") for code in neg_adj.stable_blocker_codes), neg_adj.stable_blocker_codes)
    mixed = _run_controller_rc2(_rc2_answer(supported="不构成直接诊断，但现场观察触发氨氮风险 [E2]", trace="[E1], [E2]"), rp_scope)
    rec.truth("RP09", any(code.startswith("relation:adjacent_claim_drift:") for code in mixed.stable_blocker_codes), mixed.stable_blocker_codes)
    tainted = _run_controller_rc2(_rc2_answer(supported="现场观察诊断氨氮风险 [E1, E2]", trace="[E1]"), rp_scope)
    rec.truth("RP10", tainted.raw_citation.blocking and not tainted.attachment_plan.unit_audits, asdict(tainted.attachment_plan))
    return rec.summary(cases=10)


def _artifact_audit_rc2(artifact: Path, sample_id: str) -> controller.EvidenceConstrainedDecision:
    text = artifact.read_text(encoding="utf-8")
    section = _section(text, sample_id)
    raw_match = re.search(r"^#### method_raw_answer\s*$\n\n(.*?)(?=\n#### method_rewritten_answer)", section, flags=re.MULTILINE | re.DOTALL)
    if not raw_match:
        raise ValueError(f"missing raw answer: {sample_id}")
    raw = raw_match.group(1).strip()
    alias_map, evidence = _replay_alias_map(section, sample_id)
    scope = _replay_scope(section, alias_map)
    scope = replace(
        scope,
        frozen_any_partial=scope.partial_support,
        frozen_any_needs_review=scope.needs_review,
        frozen_missing_edge_keys=tuple(item.expectation_key for item in scope.missing_edge_expectations),
    )
    citation = runner.evaluate_citation_constraint(raw_alias_answer=raw, alias_map=alias_map, evidence_check=evidence, prompt_global_id_leakage_terms=[], require_citation=True, evaluate_answer_citations=True)
    def validate(candidate: str):
        return _method_snapshot(runner.evaluate_citation_constraint(raw_alias_answer=candidate, alias_map=alias_map, evidence_check=evidence, prompt_global_id_leakage_terms=[], require_citation=True, evaluate_answer_citations=True))
    detector = lambda value: runner.detect_all_non_evidence_risks_rc2(value, [], False)
    return controller.run_evidence_constrained_controller(
        raw_answer=raw,
        evidence_scope=scope,
        raw_citation=_method_snapshot(citation),
        raw_semantic_risks=detector(raw),
        citation_validator=validate,
        semantic_detector=detector,
        independent_positive_action_detector=runner.has_independent_positive_contribution,
        acceptance_contract_version=controller.RC2_ACCEPTANCE_CONTRACT_VERSION,
    )


def run_rc2_hold7_counterfactual_cases() -> dict[str, Any]:
    rec = Recorder("rc2_H7SO_counterfactual_stored_object")
    raw_hash = hashlib.sha256(RC1_FRESH_ARTIFACT.read_bytes()).hexdigest()
    for index, sample_id in enumerate(HOLD7_ORDER, start=1):
        audit = _artifact_audit_rc2(RC1_FRESH_ARTIFACT, sample_id)
        rec.truth(
            f"H7SO{index:02d}",
            audit.acceptance_contract_version == controller.RC2_ACCEPTANCE_CONTRACT_VERSION
            and audit.final_decision == controller.BLOCKED
            and raw_hash == RC1_FRESH_ARTIFACT_SHA256,
            {"sample": sample_id, "blockers": audit.stable_blocker_codes, "source_contract_version": "rc1_legacy_stored_object", "counterfactual_contract": audit.acceptance_contract_version},
        )
    return rec.summary(cases=7, counterfactual=True, rc1_raw_hash=raw_hash, rc1_observed_accepted=0, rc1_observed_blocked=7)


def run_rc2_protected_regression_cases() -> dict[str, Any]:
    rec = Recorder("rc2_PR_protected_regressions")
    scope = _rc2_scope_fixture(missing=True)
    malformed_surfaces = ("[E1, P1]", "[[P1]]", "[E99]", "TV3_001")
    for case_id, surface in zip(("PR01", "PR02", "PR03", "PR04"), malformed_surfaces):
        audit = _run_controller_rc2(_rc2_answer(unsupported=f"边界 {surface}", trace="[E1]"), scope)
        rec.truth(case_id, audit.raw_citation.blocking and not audit.attachment_plan.unit_audits, asdict(audit.attachment_plan))
    e2 = _ao_license("[E2]", "TV3_002", scope_role="adjacent", subject="低温状态", object_value="摄食下降")
    ambiguous = _ao_scope((*scope.relation_licenses, e2), missing=scope.missing_edge_expectations)
    pr05 = _run_controller_rc2(_rc2_answer(unsupported="低温状态与摄食下降边界"), ambiguous)
    rec.truth("PR05", not pr05.attachment_plan.eligible, asdict(pr05.attachment_plan))
    p04 = _artifact_audit_rc2(RC1_FRESH_ARTIFACT, "P30_NEW_04")
    rec.truth("PR06", bool(p04.active_authority_snapshot.primary_missing_edge_keys) and p04.raw_citation.blocking, asdict(p04))
    adjacent_partial = _ao_license("[P2]", "PV3_002", support_state=controller.SupportState.PARTIAL.value, scope_role="adjacent", evidence_kind="reasoning_path")
    pr07_scope = _rc2_scope_fixture(extra_licenses=(adjacent_partial,), extra_support=(_ao_expectation(adjacent_partial),))
    pr07 = _run_controller_rc2(_rc2_answer(), pr07_scope)
    rec.truth("PR07", adjacent_partial.relation_key in pr07.active_authority_snapshot.inactive_relation_keys, asdict(pr07.active_authority_snapshot))
    p05 = _artifact_audit_rc2(RC1_FRESH_ARTIFACT, "P30_NEW_05")
    rec.truth("PR08", "scope:adjacent_evidence_substituted_for_primary" in p05.stable_blocker_codes and bool(p05.relation_scope_before.adjacent_claim_drift), asdict(p05))
    q019 = _artifact_audit_rc2(RC1_FRESH_ARTIFACT, "QV3_019")
    rec.truth("PR09", q019.raw_citation.blocking and not q019.attachment_plan.unit_audits, asdict(q019.attachment_plan))
    rec.truth("PR10", hashlib.sha256(RC1_FRESH_ARTIFACT.read_bytes()).hexdigest() == RC1_FRESH_ARTIFACT_SHA256 and not p05.automatic_control_decision_emitted, {"hash": RC1_FRESH_ARTIFACT_SHA256, "emitted": p05.automatic_control_decision_emitted})
    return rec.summary(cases=10)


STAGES: dict[str, Callable[[], dict[str, Any]]] = {
    "rc2_tp": run_rc2_typed_provenance_cases,
    "rc2_da": run_rc2_deterministic_attachment_cases,
    "rc2_es": run_rc2_effective_scope_cases,
    "rc2_ap": run_rc2_action_polarity_cases,
    "rc2_rp": run_rc2_relation_polarity_cases,
    "rc2_h7so": run_rc2_hold7_counterfactual_cases,
    "rc2_pr": run_rc2_protected_regression_cases,
    "gp": run_generation_protocol_cases,
    "fa": run_failure_atomicity_cases,
    "ix": run_invalid_surface_exclusion_cases,
    "ao": run_active_obligation_cases,
    "cp": run_canonical_provenance_cases,
    "pb": run_postposed_binding_cases,
    "m18": run_targeted_m18_guards,
    "targeted": run_targeted_c01_c02,
    "synthetic": run_synthetic,
    "method": run_method_cases,
    "typed": run_typed_safety,
    "regressions": run_regressions,
    "replay": run_replay,
    "manual_replay": run_manual_artifact_replay,
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=tuple(STAGES), required=True)
    args = parser.parse_args()
    try:
        result = STAGES[args.stage]()
    except ContractMismatch as exc:
        print(json.dumps({
            "stage": exc.stage,
            "passed": False,
            "first_mismatch": {
                "case_id": exc.case_id,
                "expected": exc.expected,
                "observed": exc.observed,
            },
        }, ensure_ascii=False, indent=2, default=str))
        raise SystemExit(1)
    print(json.dumps(result, ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    main()
