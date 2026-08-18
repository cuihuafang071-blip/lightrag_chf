#!/usr/bin/env python3
"""Read-only v3 RC2-artifact RC3 counterfactual replay; manual execution only."""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import re
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[2]
HARNESS_DIR = Path(__file__).resolve().parent
V3_HARNESS = Path(__file__).resolve()
V3_RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md"

V1_HARNESS = ROOT / "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py"
V1_RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md"
V2_HARNESS = ROOT / "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py"
V2_RESULT = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md"
ARTIFACT = ROOT / "results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md"

V1_HARNESS_SHA256 = "ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6"
V1_RESULT_SHA256 = "459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9"
V2_HARNESS_SHA256 = "a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8"
V2_RESULT_SHA256 = "d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1"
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

DOCUMENT_HEADING_GRAMMAR = (
    (1, "v3 Evidence-Constrained Path Results"),
    (2, "实验元信息"),
    (2, "字段泄露控制"),
    (2, "evidence ID 校验说明"),
    (2, "P30_NEW_01"),
    (2, "QV3_006"),
    (2, "P30_NEW_04"),
    (2, "QV3_013"),
    (2, "P30_NEW_03"),
    (2, "QV3_019"),
    (2, "P30_NEW_05"),
)

DOCUMENT_PREFIX_HEADINGS = DOCUMENT_HEADING_GRAMMAR[:4]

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

JSON_BASELINE_SURFACES = (
    "alias_surface_scan_json",
    "claim_units_before_after_json",
    "typed_support_before_after_json",
    "relation_scope_before_after_json",
    "boundary_risks_before_after_json",
    "rc2_acceptance_contract_json",
)

SAMPLE_GRAMMAR = (
    (3, "样本元信息"),
    (3, "模型可见字段"),
    (3, "已排除的 hidden/gold 字段"),
    (3, "Topic Rerank Diagnostics"),
    (3, "检索到的三元组"),
    (3, "检索到的 reasoning paths"),
    (3, "allowed IDs"),
    (3, "Citation Constraint v1"),
    (3, "Citation Format Recoverability Audit Only"),
    (4, "recoverable_citation_validation_answer"),
    (4, "alias_map"),
    (3, "Evidence-Constrained Explanation Method Controller"),
    (4, "alias_surface_scan_json"),
    (4, "typed_support_expectations_json"),
    (4, "relation_licenses_json"),
    (4, "claim_units_before_after_json"),
    (4, "typed_support_before_after_json"),
    (4, "relation_scope_before_after_json"),
    (4, "boundary_risks_before_after_json"),
    (4, "rc2_acceptance_contract_json"),
    (4, "method_raw_answer"),
    (4, "method_rewritten_answer"),
    (4, "method_selected_answer"),
    (3, "Prompt"),
    (3, "模型回答"),
    (4, "raw_alias_answer"),
    (4, "canonical_answer"),
    (4, "rendered_answer"),
    (3, "ID retry 后处理"),
    (4, "initial_answer"),
    (4, "initial evidence ID 校验"),
    (4, "final_answer"),
    (4, "final evidence ID 校验"),
    (3, "evidence ID 校验"),
    (3, "Skeleton Template Audit"),
    (3, "Canonicalization / Safe Rewrite Audit"),
    (4, "original_answer"),
    (4, "rewritten_answer"),
    (3, "非 evidence ID 风险检测提示"),
)

ANSWER_SUCCESSORS = {
    "method_raw_answer": (4, "method_rewritten_answer"),
    "method_rewritten_answer": (4, "method_selected_answer"),
    "method_selected_answer": (3, "Prompt"),
    "raw_alias_answer": (4, "canonical_answer"),
    "canonical_answer": (4, "rendered_answer"),
    "final_answer": (4, "final evidence ID 校验"),
}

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


class ReplayMismatch(RuntimeError):
    def __init__(self, path: str, expected: Any, observed: Any):
        super().__init__(f"{path}: expected={expected!r} observed={observed!r}")
        self.path = path
        self.expected = expected
        self.observed = observed


@dataclass(frozen=True)
class HeadingNode:
    level: int
    title: str
    start: int
    end: int
    line_number: int

    @property
    def signature(self) -> tuple[int, str]:
        return (self.level, self.title)


@dataclass(frozen=True)
class IndexedSample:
    sample_id: str
    section_text: str
    nodes: tuple[HeadingNode, ...]
    answers: dict[str, str]


@dataclass(frozen=True)
class FrozenSampleV3:
    sample_id: str
    raw_answer: str
    alias_map: Any
    evidence_check: Any
    scope: Any
    gate_context: tuple[str, ...]
    prompt_global_id_leakage_terms: tuple[str, ...]
    stored: dict[str, Any]
    structured_answers: dict[str, str]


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


def _initial_pre_import_state(approved_v3_sha256: str) -> dict[str, Any]:
    return {
        "historical_identities": {
            "v1_harness": _identity_record(V1_HARNESS, V1_HARNESS_SHA256),
            "v1_result": _identity_record(V1_RESULT, V1_RESULT_SHA256),
            "v2_harness": _identity_record(V2_HARNESS, V2_HARNESS_SHA256),
            "v2_result": _identity_record(V2_RESULT, V2_RESULT_SHA256),
        },
        "v3_identity": {
            "harness_path": _relative(V3_HARNESS),
            "approved_sha256": approved_v3_sha256,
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
        "v3_result": {
            "path": _relative(V3_RESULT),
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


def _pre_import_gate(approved_v3_sha256: str, state: dict[str, Any]) -> None:
    if re.fullmatch(r"[0-9a-f]{64}", approved_v3_sha256) is None:
        raise ReplayMismatch("pre_import.approved_v3_sha256.format", "64_lowercase_hex_characters", approved_v3_sha256)

    observed_v3 = _sha256(V3_HARNESS)
    state["v3_identity"]["observed_sha256"] = observed_v3
    if observed_v3 != approved_v3_sha256:
        state["v3_identity"]["pre_execution_status"] = "failed"
        raise ReplayMismatch("pre_import.v3_harness.sha256", approved_v3_sha256, observed_v3)
    state["v3_identity"]["pre_execution_status"] = "pass"

    for label, path in (
        ("v1_harness", V1_HARNESS),
        ("v1_result", V1_RESULT),
        ("v2_harness", V2_HARNESS),
        ("v2_result", V2_RESULT),
    ):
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

    result_exists = V3_RESULT.exists()
    state["v3_result"]["observed_exists"] = result_exists
    if result_exists:
        state["v3_result"]["status"] = "failed"
        raise ReplayMismatch("pre_import.v3_result.path", "absent_before_manual_replay", _relative(V3_RESULT))
    state["v3_result"]["status"] = "pass"


def _load_authorities() -> tuple[ModuleType, ModuleType]:
    if str(HARNESS_DIR) not in sys.path:
        sys.path.insert(0, str(HARNESS_DIR))
    v1 = importlib.import_module("validate_RC3_existing_RC2_fresh_artifact_replay")
    v2 = importlib.import_module("validate_RC3_existing_RC2_fresh_artifact_replay_v2")
    return v1, v2


def _validate_loaded_authorities(v1: ModuleType, v2: ModuleType) -> None:
    _fail("authority.v1.path", V1_HARNESS, Path(v1.__file__).resolve())
    _fail("authority.v2.path", V2_HARNESS, Path(v2.__file__).resolve())
    _fail("authority.order", ORDER, tuple(v1.ORDER))
    _fail("authority.json_blocks", JSON_BLOCKS, tuple(v1.JSON_BLOCKS))
    _fail("authority.v2_json_surfaces", JSON_BASELINE_SURFACES, tuple(v2.JSON_BASELINE_SURFACES))
    _fail("authority.artifact.path", ARTIFACT, Path(v1.ARTIFACT).resolve())
    _fail("authority.artifact.sha256", ARTIFACT_SHA256, v1.ARTIFACT_SHA256)
    _fail("authority.artifact.bytes", ARTIFACT_BYTES, v1.ARTIFACT_BYTES)
    _fail("authority.protocol.sha256", PROTOCOL_SHA256, v1.PROTOCOL_SHA256)

    loaded_sources = {
        Path(v1.taxonomy.__file__).resolve(): SOURCE_HASHES[ROOT / "semantic_boundary_taxonomy.py"],
        Path(v1.controller.__file__).resolve(): SOURCE_HASHES[ROOT / "evidence_constrained_explanation_controller_v1.py"],
        Path(v1.runner.__file__).resolve(): SOURCE_HASHES[ROOT / "run_evidence_constrained_path_tests_v3.py"],
    }
    _fail("authority.loaded_source_paths", set(SOURCE_HASHES), set(loaded_sources))
    for path, expected in loaded_sources.items():
        _fail(f"authority.loaded_source_sha256:{path.name}", expected, _sha256(path))


def _line_body(line: str) -> str:
    body = line[:-1] if line.endswith("\n") else line
    return body[:-1] if body.endswith("\r") else body


def _scan_headings(artifact: str) -> tuple[HeadingNode, ...]:
    headings: list[HeadingNode] = []
    offset = 0
    fence_char: str | None = None
    fence_length = 0
    fence_line = 0

    for line_number, line in enumerate(artifact.splitlines(keepends=True), start=1):
        body = _line_body(line)
        fence_match = re.fullmatch(r"[ \t]{0,3}([`~]{3,})(.*)", body)
        if fence_char is not None:
            if fence_match:
                token = fence_match.group(1)
                suffix = fence_match.group(2)
                if len(set(token)) != 1:
                    raise ReplayMismatch(f"structure.fence.line:{line_number}", "one_fence_character", token)
                if token[0] == fence_char and len(token) >= fence_length and suffix.strip() == "":
                    fence_char = None
                    fence_length = 0
                    fence_line = 0
            offset += len(line)
            continue

        if fence_match:
            token = fence_match.group(1)
            suffix = fence_match.group(2)
            if len(set(token)) != 1:
                raise ReplayMismatch(f"structure.fence.line:{line_number}", "one_fence_character", token)
            if token[0] == "`" and "`" in suffix:
                raise ReplayMismatch(f"structure.fence.line:{line_number}", "unambiguous_backtick_info_string", suffix)
            fence_char = token[0]
            fence_length = len(token)
            fence_line = line_number
            offset += len(line)
            continue

        heading_match = re.fullmatch(r"[ \t]{0,3}(#{1,6})(?:[ \t]+(.*)|[ \t]*)", body)
        if heading_match:
            hashes, title = heading_match.groups()
            title = title or ""
            canonical = f"{hashes} {title}" if title else hashes
            if body != canonical:
                raise ReplayMismatch(f"structure.heading_format.line:{line_number}", canonical, body)
            headings.append(
                HeadingNode(
                    level=len(hashes),
                    title=title,
                    start=offset,
                    end=offset + len(line),
                    line_number=line_number,
                )
            )
        offset += len(line)

    if fence_char is not None:
        raise ReplayMismatch("structure.fence.unclosed", "closed_fence", {"line": fence_line, "character": fence_char, "length": fence_length})
    return tuple(headings)


def _extract_answer(
    artifact: str,
    sample_id: str,
    nodes: tuple[HeadingNode, ...],
    field: str,
) -> str:
    field_signature = (4, field)
    matching = [index for index, node in enumerate(nodes) if node.signature == field_signature]
    _fail(f"{sample_id}.structure.{field}.heading_count", 1, len(matching))
    index = matching[0]
    if index + 1 >= len(nodes):
        raise ReplayMismatch(f"{sample_id}.structure.{field}.successor", ANSWER_SUCCESSORS[field], "sample_end")
    heading = nodes[index]
    successor = nodes[index + 1]
    _fail(f"{sample_id}.structure.{field}.immediate_successor", ANSWER_SUCCESSORS[field], successor.signature)

    if not artifact[heading.start:heading.end].endswith("\n"):
        raise ReplayMismatch(f"{sample_id}.structure.{field}.heading_line_ending", "newline", artifact[heading.start:heading.end])
    if artifact[heading.end:heading.end + 1] != "\n":
        raise ReplayMismatch(f"{sample_id}.structure.{field}.heading_payload_separator", "\\n\\n", artifact[heading.end - 1:heading.end + 1])
    if successor.start < 2 or artifact[successor.start - 2:successor.start] != "\n\n":
        raise ReplayMismatch(
            f"{sample_id}.structure.{field}.payload_successor_separator",
            "\\n\\n",
            artifact[max(0, successor.start - 2):successor.start],
        )

    payload_start = heading.end + 1
    payload_end = successor.start - 2
    if payload_end < payload_start:
        raise ReplayMismatch(f"{sample_id}.structure.{field}.payload_span", "ordered_nonempty_span", [payload_start, payload_end])
    payload = artifact[payload_start:payload_end]
    if payload == "" or payload.isspace():
        raise ReplayMismatch(f"{sample_id}.structure.{field}.payload", "nonempty", payload)
    return payload


def _index_artifact(artifact: str) -> tuple[dict[str, IndexedSample], dict[str, Any]]:
    headings = _scan_headings(artifact)
    document_headings = tuple(node for node in headings if node.level in {1, 2})
    _fail(
        "structure.document_heading_identity_gate",
        DOCUMENT_HEADING_GRAMMAR,
        tuple(node.signature for node in document_headings),
    )
    document_heading_by_signature = {node.signature: node for node in document_headings}
    sample_headings = tuple(document_heading_by_signature[(2, sample_id)] for sample_id in ORDER)
    _fail("structure.sample_heading_order", ORDER, tuple(node.title for node in sample_headings))
    _fail("structure.sample_heading_count", 7, len(sample_headings))

    indexed: dict[str, IndexedSample] = {}
    for sample_index, sample_heading in enumerate(sample_headings):
        sample_id = ORDER[sample_index]
        sample_end = sample_headings[sample_index + 1].start if sample_index + 1 < len(sample_headings) else len(artifact)
        nodes = tuple(node for node in headings if sample_heading.end <= node.start < sample_end)
        observed_grammar = tuple(node.signature for node in nodes)
        _fail(f"{sample_id}.structure.heading_grammar", SAMPLE_GRAMMAR, observed_grammar)
        answers = {
            field: _extract_answer(artifact, sample_id, nodes, field)
            for field in ANSWER_SUCCESSORS
        }
        indexed[sample_id] = IndexedSample(
            sample_id=sample_id,
            section_text=artifact[sample_heading.end:sample_end],
            nodes=nodes,
            answers=answers,
        )
    document_identity = {
        "document_heading_identity_gate": "pass",
        "document_prefix_headings": [list(signature) for signature in DOCUMENT_PREFIX_HEADINGS],
        "sample_heading_order": list(ORDER),
        "sample_heading_count": len(sample_headings),
    }
    return indexed, document_identity


def _frozen_sample_v3(indexed: IndexedSample, v1: ModuleType) -> FrozenSampleV3:
    sample_id = indexed.sample_id
    section = indexed.section_text
    generation = json.loads(v1._one_line(section, "rc1_generation_audit_json"))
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
        v1._fail(f"{sample_id}.generation.{key}", expected, generation.get(key))

    blocks = {heading: v1._json_block(section, heading) for heading in JSON_BLOCKS}
    rc2_payload = blocks["rc2_acceptance_contract_json"]
    v1._fail(f"{sample_id}.contract", v1.controller.RC2_ACCEPTANCE_CONTRACT_VERSION, rc2_payload.get("acceptance_contract_version"))
    v1._fail(f"{sample_id}.selected_provenance", "raw", rc2_payload.get("selected_answer_provenance", {}).get("selection"))
    alias_map, evidence = v1._aliases(section, sample_id)
    scope = v1._scope(section, alias_map, blocks["typed_support_expectations_json"], blocks["relation_licenses_json"])

    return FrozenSampleV3(
        sample_id=sample_id,
        raw_answer=indexed.answers["method_raw_answer"],
        alias_map=alias_map,
        evidence_check=evidence,
        scope=scope,
        gate_context=v1._alias_line(section, "v3_2_gate_context"),
        prompt_global_id_leakage_terms=v1._alias_line(section, "prompt_global_id_leakage_terms"),
        stored={**blocks, "section": section, "structured_answers": dict(indexed.answers)},
        structured_answers=dict(indexed.answers),
    )


def _identity_gate_v3(v1: ModuleType) -> tuple[list[FrozenSampleV3], dict[str, Any]]:
    artifact = ARTIFACT.read_text(encoding="utf-8")
    protocol = json.loads(v1._one_line(artifact, "rc1_generation_protocol_json"))
    v1._fail("protocol.sha256", PROTOCOL_SHA256, v1._one_line(artifact, "rc1_generation_protocol_sha256"))
    v1._fail("protocol.concurrency", 1, protocol.get("concurrency"))

    indexed, document_identity = _index_artifact(artifact)
    samples = [_frozen_sample_v3(indexed[sample_id], v1) for sample_id in ORDER]
    v1._fail(
        "prompt_global_id_leakage_terms.persisted_none",
        {sample.sample_id: () for sample in samples},
        {sample.sample_id: sample.prompt_global_id_leakage_terms for sample in samples},
    )
    structure = {
        "status": "pass",
        **document_identity,
        "sample_order": list(ORDER),
        "headings_per_sample": {sample_id: len(indexed[sample_id].nodes) for sample_id in ORDER},
        "validated_answer_fields": {sample_id: list(indexed[sample_id].answers) for sample_id in ORDER},
        "grammar_sha256": hashlib.sha256(
            json.dumps(SAMPLE_GRAMMAR, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        ).hexdigest(),
    }
    return samples, structure


def _stored_projection_v3(sample: FrozenSampleV3, v1: ModuleType) -> dict[str, Any]:
    stored = sample.stored
    return {
        **{key: stored[key] for key in JSON_BLOCKS if key not in {"typed_support_expectations_json", "relation_licenses_json"}},
        "raw_answer": sample.raw_answer,
        "selected_answer": sample.structured_answers["method_selected_answer"],
        "final_decision": v1._one_line(stored["section"], "final_decision"),
        "final_blocking_reasons": [
            part.strip()
            for part in v1._one_line(stored["section"], "final_blocking_reasons").split(",")
            if part.strip()
        ],
        "automatic_control_decision_emitted": v1._one_line(stored["section"], "automatic_control_decision_emitted") == "yes",
    }


def _initial_surface_progress() -> dict[str, Any]:
    return {
        "completed_surfaces": [],
        "failed_surface": None,
        "unstarted_surfaces": list(RC2_SURFACE_ORDER),
        "representation_normalizations": {},
    }


def _mismatch_record(surface: str, exc: Exception) -> dict[str, Any]:
    return {
        "surface": surface,
        "path": getattr(exc, "path", f"surface:{surface}"),
        "expected": getattr(exc, "expected", "surface_pass"),
        "observed": getattr(exc, "observed", f"{type(exc).__name__}: {exc}"),
    }


def _run_surface(
    progress: dict[str, Any],
    surface: str,
    action: Callable[[], Any],
    *,
    json_surface: bool = False,
) -> Any:
    if progress["failed_surface"] is not None:
        raise ReplayMismatch(f"surface_progress.{surface}", "no_prior_failed_surface", progress["failed_surface"])
    if not progress["unstarted_surfaces"] or progress["unstarted_surfaces"][0] != surface:
        raise ReplayMismatch(
            f"surface_progress.{surface}.order",
            progress["unstarted_surfaces"][0] if progress["unstarted_surfaces"] else "no_remaining_surface",
            surface,
        )
    try:
        result = action()
    except Exception as exc:
        progress["unstarted_surfaces"].pop(0)
        progress["failed_surface"] = _mismatch_record(surface, exc)
        if hasattr(exc, "path") and hasattr(exc, "expected") and hasattr(exc, "observed"):
            raise
        mismatch = ReplayMismatch(f"surface:{surface}", "surface_pass", f"{type(exc).__name__}: {exc}")
        progress["failed_surface"] = _mismatch_record(surface, mismatch)
        raise mismatch from exc

    progress["unstarted_surfaces"].pop(0)
    progress["completed_surfaces"].append(surface)
    if json_surface:
        progress["representation_normalizations"][surface] = result
    return result


def _compare_json_surface_v3(expected: Any, observed: Any, path: str, v2: ModuleType) -> list[dict[str, str]]:
    expected_audit: list[dict[str, str]] = []
    observed_audit: list[dict[str, str]] = []
    expected_normalized = v2._normalize_json_comparison_value(expected, path, expected_audit)
    observed_normalized = v2._normalize_json_comparison_value(observed, path, observed_audit)
    v2._compare_normalized_values(expected_normalized, observed_normalized, path, expected, observed)
    return [
        {**entry, "side": side}
        for side, entries in (("expected", expected_audit), ("observed", observed_audit))
        for entry in entries
    ]


def _assert_rc2_baseline_v3(
    sample: FrozenSampleV3,
    decision: Any,
    citation: Any,
    progress: dict[str, Any],
    v1: ModuleType,
    v2: ModuleType,
) -> None:
    expected = _stored_projection_v3(sample, v1)
    observed = v1._baseline_projection(decision, citation)

    for key in JSON_BASELINE_SURFACES:
        surface = f"rc2_baseline.{key}"
        path = f"{sample.sample_id}.{surface}"
        _run_surface(
            progress,
            surface,
            lambda key=key, path=path: _compare_json_surface_v3(expected[key], observed[key], path, v2),
            json_surface=True,
        )

    for key in (
        "raw_answer",
        "selected_answer",
        "final_decision",
        "final_blocking_reasons",
        "automatic_control_decision_emitted",
    ):
        surface = f"rc2_baseline.{key}"
        _run_surface(
            progress,
            surface,
            lambda key=key, surface=surface: v1._fail(f"{sample.sample_id}.{surface}", expected[key], observed[key]),
        )

    checks: tuple[tuple[str, Callable[[], Any]], ...] = (
        (
            "citation.status",
            lambda: v1._fail(
                f"{sample.sample_id}.citation.status",
                v1._one_line(sample.stored["section"], "citation_constraint_status"),
                citation.citation_constraint_status,
            ),
        ),
        (
            "structured.before",
            lambda: v1._fail(
                f"{sample.sample_id}.structured.before",
                v1._one_line(sample.stored["section"], "structured_contract_before"),
                decision.structured_contract_before.status,
            ),
        ),
        (
            "structured.after",
            lambda: v1._fail(
                f"{sample.sample_id}.structured.after",
                v1._one_line(sample.stored["section"], "structured_contract_after"),
                decision.structured_contract_after.status,
            ),
        ),
        (
            "trace.body_order",
            lambda: v1._fail(
                f"{sample.sample_id}.trace.body_order",
                v1._alias_line(sample.stored["section"], "body_first_use_alias_order"),
                decision.structured_contract_before.body_aliases,
            ),
        ),
        (
            "trace.order",
            lambda: v1._fail(
                f"{sample.sample_id}.trace.order",
                v1._alias_line(sample.stored["section"], "citation_trace_alias_order"),
                decision.structured_contract_before.citation_trace_alias_order,
            ),
        ),
        (
            "trace.missing",
            lambda: v1._fail(
                f"{sample.sample_id}.trace.missing",
                v1._alias_line(sample.stored["section"], "trace_missing_aliases"),
                decision.structured_contract_before.trace_missing_aliases,
            ),
        ),
        (
            "trace.extra",
            lambda: v1._fail(
                f"{sample.sample_id}.trace.extra",
                v1._alias_line(sample.stored["section"], "trace_extra_aliases"),
                decision.structured_contract_before.trace_extra_aliases,
            ),
        ),
        (
            "trace.duplicate",
            lambda: v1._fail(
                f"{sample.sample_id}.trace.duplicate",
                v1._alias_line(sample.stored["section"], "trace_duplicate_aliases"),
                decision.structured_contract_before.trace_duplicate_aliases,
            ),
        ),
        (
            "trace.order_mismatch",
            lambda: v1._fail(
                f"{sample.sample_id}.trace.order_mismatch",
                v1._one_line(sample.stored["section"], "trace_order_mismatch") == "yes",
                decision.structured_contract_before.trace_order_mismatch,
            ),
        ),
        (
            "scope.before",
            lambda: v1._fail(
                f"{sample.sample_id}.scope.before",
                v1._one_line(sample.stored["section"], "scope_compliance_before"),
                decision.scope_compliance_before.status,
            ),
        ),
        (
            "scope.after",
            lambda: v1._fail(
                f"{sample.sample_id}.scope.after",
                v1._one_line(sample.stored["section"], "scope_compliance_after"),
                decision.scope_compliance_after.status,
            ),
        ),
        (
            "canonicalization.eligible",
            lambda: v1._fail(
                f"{sample.sample_id}.canonicalization.eligible",
                v1._one_line(sample.stored["section"], "canonicalization_eligible") == "yes",
                decision.canonicalization.eligible,
            ),
        ),
        (
            "canonicalization.attempted",
            lambda: v1._fail(
                f"{sample.sample_id}.canonicalization.attempted",
                v1._one_line(sample.stored["section"], "canonicalization_attempted") == "yes",
                decision.canonicalization.attempted,
            ),
        ),
        (
            "canonicalization.accepted",
            lambda: v1._fail(
                f"{sample.sample_id}.canonicalization.accepted",
                v1._one_line(sample.stored["section"], "canonicalization_accepted") == "yes",
                decision.canonicalization.accepted,
            ),
        ),
        (
            "raw_provenance",
            lambda: v1._fail(
                f"{sample.sample_id}.raw_provenance",
                "raw",
                v1._rc2_payload(decision)["selected_answer_provenance"]["selection"],
            ),
        ),
    )
    for surface, check in checks:
        _run_surface(progress, surface, check)

    _fail(f"{sample.sample_id}.surface_progress.completed_order", RC2_SURFACE_ORDER, tuple(progress["completed_surfaces"]))
    _fail(f"{sample.sample_id}.surface_progress.failed_surface", None, progress["failed_surface"])
    _fail(f"{sample.sample_id}.surface_progress.unstarted_surfaces", [], progress["unstarted_surfaces"])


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
        "stage": "RC3_existing_RC2_fresh_artifact_bounded_replay_v3_execution",
        "status": status,
        "historical_identities": pre_import["historical_identities"],
        "v3_identity": pre_import["v3_identity"],
        "artifact": pre_import["artifact"],
        "source_hashes": pre_import["source_hashes"],
        "v3_result_identity": pre_import["v3_result"],
        "identity": identity,
        "operation_counts": {"provider": 0, "retrieval": 0, "generation": 0, "dry_run": 0, "replay": 1},
        "completed_samples": completed,
        "rc2_surface_progress": surface_progress,
        "rc3_progress": rc3_progress,
        "first_mismatch": _first_mismatch(mismatch),
        "interpretation": "counterfactual controller replay of immutable RC2 provider output; not a provider pass, hold7 pass, stability result, causal claim, production recommendation, or automatic-control authorization",
    }


def _atomic_write(payload: dict[str, Any]) -> None:
    if V3_RESULT.exists():
        raise ReplayMismatch("v3_result.path", "absent_before_manual_replay", _relative(V3_RESULT))
    report = "# RC3 existing RC2 fresh-artifact bounded replay v3 result\n\n```json\n" + json.dumps(
        payload,
        ensure_ascii=False,
        sort_keys=True,
        indent=2,
        default=str,
    ) + "\n```\n"
    with tempfile.NamedTemporaryFile(
        "w",
        encoding="utf-8",
        dir=V3_RESULT.parent,
        prefix=V3_RESULT.name + ".",
        suffix=".tmp",
        delete=False,
    ) as handle:
        handle.write(report)
        temp = Path(handle.name)
    try:
        os.replace(temp, V3_RESULT)
    except BaseException:
        temp.unlink(missing_ok=True)
        raise


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="One-time bounded v3 RC2-artifact RC3 replay")
    parser.add_argument("--approved-v3-sha256", required=True, help="Approved frozen SHA256 of this exact v3 harness")
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    pre_import = _initial_pre_import_state(args.approved_v3_sha256)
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
    rc3_progress: dict[str, Any] = {"started": False, "completed_samples": []}
    mismatch: Exception | None = None

    try:
        _pre_import_gate(args.approved_v3_sha256, pre_import)
        identity["historical_identity_gate"] = "pass"
        identity["artifact_identity_gate"] = "pass"
    except Exception as exc:
        mismatch = exc if hasattr(exc, "path") else ReplayMismatch("pre_import.unexpected_exception", "no_exception", f"{type(exc).__name__}: {exc}")
        if not V3_RESULT.exists():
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

    v1: ModuleType | None = None
    try:
        v1, v2 = _load_authorities()
        _validate_loaded_authorities(v1, v2)
        samples, structure_identity = _identity_gate_v3(v1)
        identity.update(
            {
                "document_heading_identity_gate": structure_identity["document_heading_identity_gate"],
                "structure_identity_gate": "pass",
                "structure": structure_identity,
                "sample_order": list(ORDER),
                "json_blocks": len(samples) * len(JSON_BLOCKS),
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
            _assert_rc2_baseline_v3(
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
            rc2, rc2_citation = rc2_decisions[sample.sample_id]
            rc3, rc3_citation = v1._run(sample, v1.RC3)
            delta = v1._assert_rc3_delta(sample, rc2, rc2_citation, rc3, rc3_citation)
            v1._assert_protected(sample.sample_id, rc2, rc3)
            completed[ORDER.index(sample.sample_id)].update(
                {
                    "rc3_counterfactual": "pass",
                    "delta": delta,
                    "rc2_decision": rc2.final_decision,
                    "rc3_decision": rc3.final_decision,
                }
            )
            rc3_progress["completed_samples"].append(sample.sample_id)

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
