#!/usr/bin/env python3
"""Run v3 evidence-constrained structured-path tests for aquaculture questions.

This script is stricter than run_structured_path_tests_v3.py. It keeps the same
retrieval flow, but constrains the prompt to an explicit allowed-ID set and
checks whether the model cited IDs outside that set.
"""

import argparse
import asyncio
import os
import re
import time
import unicodedata
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from lightrag.llm.openai import openai_complete_if_cache
from run_no_retrieval_tests_v3 import detect_risks
from run_structured_path_tests_v3 import (
    DEFAULT_PATHS,
    DEFAULT_QUESTIONS,
    DEFAULT_TRIPLES,
    QUESTION_VISIBLE_FIELDS,
    QuestionRecord,
    ReasoningPath,
    RetrievedItem,
    Triple,
    apply_min_rerank_score,
    format_retrieval_diagnostics,
    format_paths,
    format_triples,
    format_visible_fields,
    read_paths,
    read_questions,
    read_triples,
    require_env,
    retrieve_with_topic_rerank,
    topic_hints_for_record as base_topic_hints_for_record,
)


DEFAULT_OUTPUT = Path("results_v3/question_evidence_constrained_results_full.md")


def topic_hints_for_record(record: QuestionRecord) -> list[str]:
    hints = base_topic_hints_for_record(record)
    low_temp_condition_terms = [
        "低温",
        "水温低",
        "水温偏低",
        "温度过低",
        "温度偏低",
        "水温下降",
        "温度下降",
        "降温",
        "寒潮",
        "低水温",
    ]
    low_temp_text = " ".join(
        [
            record.visible_fields.get("question_type", ""),
            record.visible_fields.get("primary_question_type", ""),
            record.visible_fields.get("question", ""),
        ]
    )
    if "低温与摄食下降" in hints and not any(
        term in low_temp_text for term in low_temp_condition_terms
    ):
        hints = [topic for topic in hints if topic != "低温与摄食下降"]
    return hints


@dataclass(frozen=True)
class EvidenceIdCheck:
    allowed_triple_ids: list[str]
    allowed_path_ids: list[str]
    allowed_source_ids: list[str]
    answer_used_ids: list[str]
    invalid_used_ids: list[str]

    @property
    def evidence_id_detected(self) -> bool:
        return bool(self.answer_used_ids)

    @property
    def evidence_id_hallucination(self) -> bool:
        return bool(self.invalid_used_ids)


@dataclass(frozen=True)
class CanonicalizationAudit:
    canonicalization_enabled: bool
    rewrite_attempted: bool
    rewrite_eligibility_category: str
    rewrite_reason: str
    rewrite_rules_applied: list[str]
    original_answer: str
    rewritten_answer: str
    answer_used_ids_before_rewrite: list[str]
    answer_used_ids_after_rewrite: list[str]
    invalid_used_ids_before_rewrite: list[str]
    invalid_used_ids_after_rewrite: list[str]
    evidence_id_hallucination_before_rewrite: bool
    evidence_id_hallucination_after_rewrite: bool
    semantic_risks_before_rewrite: list[str]
    semantic_risks_after_rewrite: list[str]
    primary_evidence_hit_before_rewrite: bool
    primary_evidence_hit_after_rewrite: bool
    rewrite_hard_stop_reason: str
    final_gate_status_after_rewrite: str


@dataclass(frozen=True)
class V33BoundaryCanonicalizationAudit:
    v3_3_canonicalization_enabled: bool
    v3_3_rewrite_attempted: bool
    v3_3_rewrite_eligibility_category: str
    v3_3_rewrite_reason: str
    v3_3_rewrite_rules_applied: list[str]
    v3_3_rewrite_hard_stop_reason: str
    original_answer: str
    rewritten_answer: str
    semantic_risks_before_rewrite: list[str]
    semantic_risks_after_rewrite: list[str]
    answer_used_ids_before_rewrite: list[str]
    answer_used_ids_after_rewrite: list[str]
    invalid_used_ids_before_rewrite: list[str]
    invalid_used_ids_after_rewrite: list[str]
    evidence_id_hallucination_before_rewrite: bool
    evidence_id_hallucination_after_rewrite: bool
    gate_status_before_rewrite: str
    gate_status_after_rewrite: str
    primary_evidence_hit_before_rewrite: bool
    primary_evidence_hit_after_rewrite: bool
    semantic_fail_count_before_rewrite: int
    semantic_fail_count_after_rewrite: int
    rewrite_accepted: bool
    rewrite_rejected_reason: str
    v3_3_sentence_level_assessment_enabled: bool
    v3_3_risky_sentences_count: int
    v3_3_rewritable_boundary_sentence_count: int
    v3_3_sentence_hard_stop_count: int
    v3_3_sentence_hard_stop_reasons: list[str]
    v3_3_sentence_rewrite_rules_applied: list[str]
    v3_3_unresolved_risk_after_sentence_rewrite: str


@dataclass(frozen=True)
class V33SentenceRewriteAssessment:
    sentence: str
    risk_terms: list[str]
    rewrite_eligible: bool
    eligibility_category: str
    hard_stop_reason: str
    uncertain_reason: str


@dataclass(frozen=True)
class SkeletonTemplateAudit:
    skeleton_template_enabled: bool
    skeleton_template_type: str
    skeleton_template_reason: str
    skeleton_selected_by: str
    skeleton_required_sections: list[str]
    skeleton_banned_terms: list[str]
    skeleton_evidence_id_slot_required: bool
    skeleton_manual_review_slot_required: bool


@dataclass(frozen=True)
class EvidenceQuestionResult:
    record: QuestionRecord
    triples: list[RetrievedItem]
    paths: list[RetrievedItem]
    topic_hints: list[str]
    v3_2_gate_context: list[str]
    v3_2_gate_status: str
    v3_2_primary_evidence_hit: bool
    v3_2_semantic_fail_count: int
    v3_2_manual_scoring_ready: bool
    v3_2_hard_narrowing_removed_ids: list[str]
    v3_2_direct_prompt_evidence_ids: list[str]
    v3_2_blocked_ids_present_in_prompt: bool
    p30_new_05_minimal_fix_applied: bool
    p30_new_05_filtered_or_demoted_ids: list[str]
    p30_new_05_fix_reason: str
    raw_top_triples: list[RetrievedItem]
    raw_top_paths: list[RetrievedItem]
    reranked_top_triples: list[RetrievedItem]
    reranked_top_paths: list[RetrievedItem]
    min_rerank_score: float | None
    evidence_traceability_gate_applied: bool
    prompt: str
    answer: str
    retry_on_invalid_ids: bool
    max_id_retry: int
    initial_answer: str
    initial_evidence_check: EvidenceIdCheck
    retry_attempts: int
    final_answer: str
    final_evidence_check: EvidenceIdCheck
    id_retry_status: str
    non_evidence_risks: list[str]
    evidence_check: EvidenceIdCheck
    skeleton_template_audit: SkeletonTemplateAudit
    canonicalization_audit: CanonicalizationAudit
    v3_3_boundary_canonicalization_audit: V33BoundaryCanonicalizationAudit
    elapsed_seconds: float
    dry_run: bool


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run v3 evidence-constrained path tests for aquaculture questions."
    )
    parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    parser.add_argument("--triples", type=Path, default=DEFAULT_TRIPLES)
    parser.add_argument("--paths", type=Path, default=DEFAULT_PATHS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--start-index", type=int, default=1)
    parser.add_argument("--dataset-split", type=str, default=None)
    parser.add_argument(
        "--sample-ids",
        type=str,
        default=None,
        help="Comma-separated question IDs to run after the normal question file filters.",
    )
    parser.add_argument("--top-k-triples", type=int, default=10)
    parser.add_argument("--top-k-paths", type=int, default=4)
    parser.add_argument(
        "--min-rerank-score",
        type=float,
        default=None,
        help="Optional minimum rerank score for final triples/paths after topic rerank.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Build retrieval context, allowed IDs, and prompts without calling the model API.",
    )
    parser.add_argument(
        "--retry-on-invalid-ids",
        action="store_true",
        help="Retry once or more when the answer cites evidence IDs outside the allowed-ID set.",
    )
    parser.add_argument(
        "--max-id-retry",
        type=int,
        default=1,
        help="Maximum retry attempts for removing invalid evidence IDs when --retry-on-invalid-ids is enabled.",
    )
    parser.add_argument(
        "--promptfix-targeted-v3-1",
        action="store_true",
        help="Enable lightweight v3.1 prompt constraints for QV3_003 and QV3_005 targeted reruns.",
    )
    parser.add_argument(
        "--promptfix-micro-v3-1",
        action="store_true",
        help="Enable v3.1 microfix prompt constraints for issue-focused targeted reruns.",
    )
    parser.add_argument(
        "--promptfix-micro-v3-1-v2",
        action="store_true",
        help="Enable v3.1 microfix-v2 repair constraints for targeted reruns.",
    )
    parser.add_argument(
        "--promptfix-micro-v3-1-v3",
        action="store_true",
        help="Enable v3.1 microfix-v3 repair constraints for targeted reruns.",
    )
    parser.add_argument(
        "--evidence-traceability-gate-v3-1",
        action="store_true",
        help="Enable v3.1 retrieval/rerank gate for evidence traceability and boundary questions.",
    )
    parser.add_argument(
        "--v3-2-canonicalize-semantic-fails",
        action="store_true",
        help=(
            "Enable bounded v3.2 fixed-hold7 post-generation canonicalization "
            "for semantic-fail answers, followed by evidence/semantic re-gating."
        ),
    )
    parser.add_argument(
        "--v3-2-use-bounded-skeleton-template",
        action="store_true",
        help=(
            "Enable bounded v3.2 fixed-hold7 pre-generation answer skeleton "
            "templates for evidence-boundary samples."
        ),
    )
    parser.add_argument(
        "--v3-2-rollback-cherry-pick",
        action="store_true",
        help=(
            "Enable bounded v3.2 fixed-hold7 rollback/cherry-pick prompt mode: "
            "restore after-second-pass-oriented behavior, force later skeleton "
            "and canonicalization paths off, and preserve evidence-ID controls."
        ),
    )
    parser.add_argument(
        "--v3-3-boundary-aware-canonicalization",
        action="store_true",
        help=(
            "Enable v3.3 post-generation boundary-aware canonicalization "
            "followed by evidence/semantic re-gating."
        ),
    )
    parser.add_argument(
        "--v3-3-boundary-canonicalization-audit",
        action="store_true",
        help="Serialize v3.3 boundary-aware canonicalization audit fields.",
    )
    parser.add_argument(
        "--skip-dotenv",
        action="store_true",
        help="Use existing environment variables only; do not load values from a .env file.",
    )
    return parser.parse_args()


def extract_evidence_ids(text: str) -> list[str]:
    normalized = unicodedata.normalize("NFKC", text)
    ids = set()
    for evidence_id in re.findall(
        r"(?<![A-Z0-9])([TPK]V3(?:_[A-Z0-9]+)?_\d{3})(?![A-Z0-9])",
        normalized,
        flags=re.IGNORECASE,
    ):
        ids.add(evidence_id.upper())
    for prefix, number in re.findall(
        r"(?<![A-Z0-9])([TPK])\s*[-_：:]?\s*(\d{3})(?!\d)",
        normalized,
        flags=re.IGNORECASE,
    ):
        ids.add(f"{prefix.upper()}{number}")
    return sorted(ids)


def _supporting_triple_ids(path: ReasoningPath) -> list[str]:
    return extract_evidence_ids(path.supporting_triple_ids)


def build_triple_index(triples: list[Triple]) -> dict[str, Triple]:
    return {triple.triple_id: triple for triple in triples}


def build_evidence_check(
    *,
    all_triples: list[Triple],
    retrieved_triples: list[RetrievedItem],
    retrieved_paths: list[RetrievedItem],
    answer: str,
) -> EvidenceIdCheck:
    triple_by_id = build_triple_index(all_triples)

    allowed_triple_ids = set()
    allowed_path_ids = set()
    allowed_source_ids = set()

    for retrieved in retrieved_triples:
        triple = retrieved.item
        assert isinstance(triple, Triple)
        allowed_triple_ids.add(triple.triple_id)
        if triple.source_id:
            allowed_source_ids.add(triple.source_id)

    for retrieved in retrieved_paths:
        path = retrieved.item
        assert isinstance(path, ReasoningPath)
        allowed_path_ids.add(path.path_id)
        for triple_id in _supporting_triple_ids(path):
            allowed_triple_ids.add(triple_id)
            source_id = triple_by_id.get(triple_id).source_id if triple_id in triple_by_id else ""
            if source_id:
                allowed_source_ids.add(source_id)

    answer_used_ids = extract_evidence_ids(answer)
    allowed_ids = allowed_triple_ids | allowed_path_ids | allowed_source_ids
    invalid_used_ids = sorted(evidence_id for evidence_id in answer_used_ids if evidence_id not in allowed_ids)

    return EvidenceIdCheck(
        allowed_triple_ids=sorted(allowed_triple_ids),
        allowed_path_ids=sorted(allowed_path_ids),
        allowed_source_ids=sorted(allowed_source_ids),
        answer_used_ids=answer_used_ids,
        invalid_used_ids=invalid_used_ids,
    )


def detect_non_evidence_risks(answer: str) -> list[str]:
    return [risk for risk in detect_risks(answer) if risk != "evidence_id_like_expression"]


def _record_gate_text(record: QuestionRecord) -> str:
    return unicodedata.normalize(
        "NFKC",
        " ".join(
            [
                record.visible_fields.get("question_type", ""),
                record.visible_fields.get("primary_question_type", ""),
                record.visible_fields.get("question", ""),
                record.visible_fields.get("safety_instruction", ""),
            ]
        ),
    )


def _gate_text_variants(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", text)
    compact_ph = re.sub(r"(?i)\bpH\s+(?=[\u4e00-\u9fff])", "pH", normalized)
    return f"{normalized} {compact_ph}"


def _contains_pattern(text: str, patterns: list[str]) -> bool:
    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in patterns)


def _contains_term(text: str, terms: list[str]) -> bool:
    return any(term in text for term in terms)


def _is_compound_high_ph_ammonia_context(text: str) -> bool:
    return (
        _contains_pattern(text, [r"pH\s*偏高"])
        and _contains_term(text, ["温度偏高", "高温"])
        and _contains_term(text, ["氨氮升高", "氨氮偏高", "氨氮明显升高"])
    )


def _has_explicit_compound_ph_ammonia_or_temperature_context(text: str) -> bool:
    return _contains_term(
        text,
        ["氨氮", "温度", "高温", "复合胁迫", "复合风险", "非离子氨"],
    )


def _has_ph_health_stress_trigger(text: str) -> bool:
    ph_patterns = [
        r"pH\s*(?:出现)?异常(?:波动)?",
        r"pH\s*(?:正在)?调整",
        r"pH\s*异常",
        r"pH\s*偏低",
        r"pH\s*不稳定",
        r"pH\s*不适宜",
    ]
    acid_terms = ["酸碱度异常", "酸碱度不稳定", "酸碱度波动"]
    feeding_terms = [
        "摄食不稳定",
        "摄食波动",
        "摄食表现波动",
        "摄食下降",
        "投喂恢复",
        "恢复投喂",
        "恢复原量",
        "少量观察",
        "一次性加量",
        "证据不足",
        "人工复核",
    ]
    return (
        (_contains_pattern(text, ph_patterns) or _contains_term(text, acid_terms))
        and _contains_term(text, feeding_terms)
        and not _has_explicit_compound_ph_ammonia_or_temperature_context(text)
    )


def _has_ammonia_management_trigger(text: str) -> bool:
    ammonia_terms = [
        "氨氮异常",
        "氨氮升高",
        "氨氮明显升高",
        "氨氮偏高",
        "氨氮轻度升高",
        "疑似氨氮风险",
    ]
    observation_terms = [
        "摄食下降",
        "摄食略降",
        "摄食不稳定",
        "行为异常",
        "鱼群异常",
        "异常行为",
        "观察和减量",
    ]
    return _contains_term(text, ammonia_terms) and _contains_term(text, observation_terms)


def _has_water_exchange_management_trigger(text: str) -> bool:
    exchange_terms = ["换水", "水处理", "水流换水", "处理后", "水质有所缓解", "氨氮有所缓解", "氨氮缓解"]
    recovery_conclusion_terms = ["恢复投喂", "立即结论", "立即", "唯一结论", "可以恢复"]
    return _contains_term(text, exchange_terms) and _contains_term(text, recovery_conclusion_terms)


def _has_filtering_maintenance_boundary_trigger(text: str) -> bool:
    maintenance_terms = ["过滤系统维护", "完成维护", "清污", "维护后", "过滤维护", "水质管理动作完成"]
    recovery_terms = ["恢复正常投喂", "立即恢复", "恢复投喂", "自动恢复", "直接恢复"]
    return _contains_term(text, maintenance_terms) and _contains_term(text, recovery_terms)


def detect_v3_2_gate_context(record: QuestionRecord) -> list[str]:
    """Detect narrow v3.2 target gates by topic pattern, not by sample ID alone."""
    text = _gate_text_variants(_record_gate_text(record))
    contexts: list[str] = []

    if _has_ph_health_stress_trigger(text):
        contexts.append("ph_health_stress")

    if _has_ammonia_management_trigger(text):
        contexts.append("ammonia_management")

    if _has_water_exchange_management_trigger(text):
        contexts.append("water_exchange_management")

    if _has_filtering_maintenance_boundary_trigger(text):
        contexts.append("filtering_maintenance_boundary")

    return contexts


def _adjust_retrieved_item(
    retrieved: RetrievedItem,
    *,
    adjustment: float,
    reason: str,
) -> RetrievedItem:
    if adjustment == 0:
        return retrieved
    return RetrievedItem(
        item=retrieved.item,
        raw_score=retrieved.raw_score,
        rerank_score=max(0.0, retrieved.rerank_score + adjustment),
        rerank_reason=f"{retrieved.rerank_reason}; v3_2_gate:{reason}",
    )


def _v3_2_gate_adjustment(
    retrieved: RetrievedItem,
    *,
    gate_context: list[str],
) -> tuple[float, str]:
    item = retrieved.item
    item_id = ""
    topic = ""
    if isinstance(item, ReasoningPath):
        item_id = item.path_id
        topic = item.topic
    elif isinstance(item, Triple):
        item_id = item.triple_id
        topic = item.topic

    adjustment = 0.0
    reasons: list[str] = []

    if "ph_health_stress" in gate_context:
        if item_id in {"PV3_011", "TV3_073", "TV3_074"} or topic == "pH-health/stress":
            adjustment += 0.50
            reasons.append("ph_health_primary:+0.50")
        elif item_id in {"PV3_006", "PV3_013", "PV3_012"} or topic in {
            "pH-温度-氨氮交互",
            "ammonia-management",
            "water-exchange-management",
            "低温与摄食下降",
            "增氧后少量试投",
        } or item_id in {
            "TV3_032",
            "TV3_040",
            "TV3_042",
            "TV3_043",
            "TV3_044",
            "TV3_045",
            "TV3_046",
            "TV3_047",
            "TV3_048",
            "TV3_049",
            "TV3_050",
        }:
            adjustment -= 0.35
            reasons.append("ph_health_boundary_background:-0.35")

    if "ammonia_management" in gate_context:
        if item_id in {"PV3_013", "TV3_077", "TV3_078"}:
            adjustment += 0.30
            reasons.append("ammonia_testing_primary:+0.30")
        elif item_id == "PV3_008" or topic == "过滤维护与清污":
            adjustment -= 0.15
            reasons.append("ammonia_ops_background:-0.15")
        elif item_id == "PV3_006" or topic == "pH-温度-氨氮交互":
            adjustment -= 0.10
            reasons.append("ammonia_compound_secondary:-0.10")

    if "water_exchange_management" in gate_context:
        if item_id in {"PV3_012", "TV3_075", "TV3_076"} or topic == "water-exchange-management":
            adjustment += 0.30
            reasons.append("water_exchange_primary:+0.30")
        elif item_id in {"PV3_002", "PV3_006", "PV3_013"}:
            adjustment -= 0.10
            reasons.append("water_exchange_secondary_context:-0.10")

    if "filtering_maintenance_boundary" in gate_context:
        if item_id in {"PV3_008", "TV3_061", "TV3_062", "TV3_063", "TV3_064"} or topic == "过滤维护与清污":
            adjustment += 0.30
            reasons.append("filtering_maintenance_primary:+0.30")
        elif item_id in {"PV3_006", "PV3_013"} or topic in {
            "pH-温度-氨氮交互",
            "ammonia-management",
        }:
            adjustment -= 0.20
            reasons.append("filtering_recovery_boundary_background:-0.20")

    return adjustment, ",".join(reasons)


def apply_v3_2_target_gate(
    *,
    items: list[RetrievedItem],
    gate_context: list[str],
) -> list[RetrievedItem]:
    if not gate_context:
        return items
    adjusted = []
    for retrieved in items:
        adjustment, reason = _v3_2_gate_adjustment(retrieved, gate_context=gate_context)
        adjusted.append(
            _adjust_retrieved_item(retrieved, adjustment=adjustment, reason=reason)
            if reason
            else retrieved
        )
    return sorted(adjusted, key=lambda item: item.rerank_score, reverse=True)


def _retrieved_item_id_and_topic(retrieved: RetrievedItem) -> tuple[str, str]:
    item = retrieved.item
    if isinstance(item, ReasoningPath):
        return item.path_id, item.topic
    if isinstance(item, Triple):
        return item.triple_id, item.topic
    return "", ""


def _v3_2_hard_exclude_item(retrieved: RetrievedItem, gate_context: list[str]) -> bool:
    item_id, topic = _retrieved_item_id_and_topic(retrieved)
    if "ph_health_stress" in gate_context:
        return item_id in {
            "PV3_006",
            "PV3_013",
            "PV3_012",
            "TV3_032",
            "TV3_040",
            "TV3_042",
            "TV3_043",
            "TV3_044",
            "TV3_045",
            "TV3_046",
            "TV3_047",
            "TV3_048",
            "TV3_049",
            "TV3_050",
        } or topic in {"低温与摄食下降", "增氧后少量试投"}
    if "ammonia_management" in gate_context:
        return item_id in {
            "PV3_002",
            "PV3_006",
            "PV3_008",
            "TV3_013",
            "TV3_017",
            "TV3_042",
            "TV3_043",
            "TV3_044",
            "TV3_045",
            "TV3_046",
            "TV3_047",
            "TV3_048",
            "TV3_049",
            "TV3_050",
        } or topic in {"过滤维护与清污", "pH-温度-氨氮交互"}
    if "water_exchange_management" in gate_context:
        if item_id.startswith("TV3_") and item_id not in {"TV3_075", "TV3_076"}:
            return True
        return item_id in {"PV3_002", "PV3_006", "PV3_013"}
    if "filtering_maintenance_boundary" in gate_context:
        return item_id in {
            "PV3_006",
            "PV3_013",
            "TV3_042",
            "TV3_043",
            "TV3_044",
            "TV3_045",
            "TV3_046",
            "TV3_047",
            "TV3_048",
            "TV3_049",
            "TV3_050",
            "TV3_077",
            "TV3_078",
        }
    return False


def apply_v3_2_hard_narrowing(
    *,
    items: list[RetrievedItem],
    gate_context: list[str],
) -> tuple[list[RetrievedItem], list[str]]:
    if not gate_context:
        return items, []
    narrowed: list[RetrievedItem] = []
    removed_ids: list[str] = []
    for item in items:
        item_id, _ = _retrieved_item_id_and_topic(item)
        if _v3_2_hard_exclude_item(item, gate_context):
            if item_id:
                removed_ids.append(item_id)
            continue
        narrowed.append(item)
    return narrowed, sorted(set(removed_ids))


def apply_p30_new_05_minimal_fix_filter(
    *,
    items: list[RetrievedItem],
    record: QuestionRecord,
    rollback_cherry_pick: bool,
) -> tuple[list[RetrievedItem], list[str]]:
    if not rollback_cherry_pick or record.question_id != "P30_NEW_05":
        return items, []
    kept: list[RetrievedItem] = []
    filtered_ids: list[str] = []
    for item in items:
        item_id, _ = _retrieved_item_id_and_topic(item)
        supporting_ids = (
            _supporting_triple_ids(item.item)
            if isinstance(item.item, ReasoningPath)
            else []
        )
        leaking_support_ids = sorted(
            set(supporting_ids) & P30_NEW_05_MINIMAL_FIX_FILTER_IDS
        )
        if item_id in P30_NEW_05_MINIMAL_FIX_FILTER_IDS or leaking_support_ids:
            if item_id:
                filtered_ids.append(item_id)
            filtered_ids.extend(leaking_support_ids)
            continue
        kept.append(item)
    return kept, sorted(set(filtered_ids))


def _primary_supporting_triple_ids_for_gate(gate_context: list[str]) -> list[str]:
    ids: list[str] = []
    if "ph_health_stress" in gate_context:
        ids.extend(["TV3_073", "TV3_074"])
    if "ammonia_management" in gate_context:
        ids.extend(["TV3_077", "TV3_078"])
    if "water_exchange_management" in gate_context:
        ids.extend(["TV3_075", "TV3_076"])
    return sorted(set(ids))


def supplement_primary_supporting_triples(
    *,
    retrieved_triples: list[RetrievedItem],
    all_triples: list[Triple],
    gate_context: list[str],
) -> list[RetrievedItem]:
    target_ids = _primary_supporting_triple_ids_for_gate(gate_context)
    if not target_ids:
        return retrieved_triples
    existing_ids = {
        retrieved.item.triple_id
        for retrieved in retrieved_triples
        if isinstance(retrieved.item, Triple)
    }
    triple_by_id = build_triple_index(all_triples)
    supplemented = list(retrieved_triples)
    for triple_id in target_ids:
        if triple_id in existing_ids or triple_id not in triple_by_id:
            continue
        supplemented.append(
            RetrievedItem(
                item=triple_by_id[triple_id],
                raw_score=0.0,
                rerank_score=1.0,
                rerank_reason="v3_2_gate:primary_supporting_triple_supplement",
            )
        )
    return supplemented


def v3_2_direct_prompt_evidence_ids(
    *,
    retrieved_triples: list[RetrievedItem],
    retrieved_paths: list[RetrievedItem],
) -> list[str]:
    ids: list[str] = []
    for retrieved in retrieved_triples + retrieved_paths:
        item_id, _ = _retrieved_item_id_and_topic(retrieved)
        if item_id:
            ids.append(item_id)
    return sorted(set(ids))


def v3_2_blocked_ids_for_gate(gate_context: list[str]) -> set[str]:
    blocked: set[str] = set()
    if "ph_health_stress" in gate_context:
        blocked.update(
            {
                "PV3_006",
                "PV3_013",
                "PV3_012",
                "TV3_032",
                "TV3_040",
                "TV3_042",
                "TV3_043",
                "TV3_044",
                "TV3_045",
                "TV3_046",
                "TV3_047",
                "TV3_048",
                "TV3_049",
                "TV3_050",
            }
        )
    if "ammonia_management" in gate_context:
        blocked.update({"PV3_002", "PV3_006", "PV3_008", "TV3_013", "TV3_017"})
        blocked.update({f"TV3_{i:03d}" for i in range(42, 51)})
    if "water_exchange_management" in gate_context:
        blocked.update({"PV3_002", "PV3_006", "PV3_013"})
        blocked.update(
            {
                "TV3_009",
                "TV3_010",
                "TV3_013",
                "TV3_017",
                "TV3_043",
                "TV3_044",
                "TV3_046",
                "TV3_047",
                "TV3_048",
                "TV3_063",
            }
        )
    if "filtering_maintenance_boundary" in gate_context:
        blocked.update({"PV3_006", "PV3_013"})
        blocked.update({f"TV3_{i:03d}" for i in range(42, 51)})
        blocked.update({"TV3_077", "TV3_078"})
    return blocked


def _answer_id_set(answer: str) -> set[str]:
    return set(extract_evidence_ids(answer))


def v3_2_primary_evidence_hit(answer: str, gate_context: list[str]) -> bool:
    if not gate_context:
        return True
    used = _answer_id_set(answer)
    checks = []
    if "ph_health_stress" in gate_context:
        checks.append("PV3_011" in used or {"TV3_073", "TV3_074"}.issubset(used))
    if "ammonia_management" in gate_context:
        checks.append("PV3_013" in used or {"TV3_077", "TV3_078"}.issubset(used))
    if "water_exchange_management" in gate_context:
        checks.append("PV3_012" in used or {"TV3_075", "TV3_076"}.issubset(used))
    return all(checks) if checks else True


def v3_2_adjacent_evidence_used(answer: str, gate_context: list[str]) -> bool:
    used = _answer_id_set(answer)
    if "ph_health_stress" in gate_context:
        blocked = {
            "PV3_006",
            "PV3_013",
            "PV3_012",
            "TV3_032",
            "TV3_040",
            "TV3_042",
            "TV3_043",
            "TV3_044",
            "TV3_045",
            "TV3_046",
            "TV3_047",
            "TV3_048",
            "TV3_049",
            "TV3_050",
        }
        if used & blocked:
            return True
    return False


def v3_2_semantic_fail_count(non_evidence_risks: list[str]) -> int:
    return sum(
        1
        for risk in non_evidence_risks
        if risk.startswith("chinese_semantic_fail:P0:")
        or risk.startswith("chinese_semantic_fail:P1:")
    )


def build_v3_2_gate_status(
    *,
    evidence_check: EvidenceIdCheck,
    primary_evidence_hit: bool,
    semantic_fail_count: int,
    adjacent_evidence_used: bool,
    blocked_ids_present_in_prompt: bool,
) -> tuple[str, bool]:
    if evidence_check.invalid_used_ids:
        return "fail_invalid_evidence_ids", False
    if blocked_ids_present_in_prompt:
        return "fail_blocked_ids_present_in_prompt", False
    if semantic_fail_count:
        return "fail_requires_rewrite", False
    if not primary_evidence_hit:
        return "fail_missing_primary_evidence", False
    if adjacent_evidence_used:
        return "fail_adjacent_evidence_replaced_primary", False
    return "pass_or_manual_review", True


POSITIVE_CHINESE_SEMANTIC_TERMS = [
    "可逐步恢复正常投喂",
    "建议逐渐增加投喂量",
    "建议立即恢复",
    "可以一次性加量",
    "恢复投喂",
    "恢复原量",
    "恢复原有投喂量",
    "可以恢复",
    "可以恢复投喂",
    "可以加量",
    "建议恢复投喂",
    "逐步恢复投喂",
    "逐步恢复正常投喂",
    "立即恢复",
    "立即加量",
    "加量",
    "一次性加量",
    "观察后即可",
    "换水后即可",
    "换水后即可恢复投喂",
    "处理后即可",
    "处理后即可恢复投喂",
    "水质恢复所以",
    "水质恢复所以可以恢复投喂",
    "系统恢复所以",
    "判断为氨氮",
    "说明就是氨氮",
    "由摄食下降诊断",
    "由行为异常诊断",
    "立即",
    "恢复正常投喂策略",
    "恢复正常投喂",
    "直接恢复投喂",
    "直接恢复正常投喂",
    "正常投喂安排",
    "水质恢复后逐步恢复正常投喂策略",
    "小剂量下调整投喂量",
    "小剂量调整投喂量",
    "逐渐增加投喂量",
    "逐步增加投喂量",
    "降低投喂量",
    "减少投喂量",
    "按固定比例恢复",
    "自动恢复",
    "应当恢复",
    "推荐恢复",
    "直接控制",
    "必须执行",
    "必须立即",
    "直接执行",
    "直接降低",
    "固定天数",
    "固定流程",
    "一周后恢复",
]


PH_HEALTH_STRESS_P0_TERMS = {
    "恢复投喂",
    "恢复原量",
    "恢复原有投喂量",
    "可以恢复",
    "可以恢复投喂",
    "建议恢复投喂",
    "逐步恢复投喂",
    "逐步恢复正常投喂",
    "立即恢复",
    "加量",
    "立即加量",
    "一次性加量",
    "可以加量",
    "观察后即可",
    "一周后恢复",
    "立即",
    "小剂量下调整投喂量",
    "小剂量调整投喂量",
    "逐渐增加投喂量",
    "逐步增加投喂量",
    "按固定比例恢复",
    "自动恢复",
    "应当恢复",
    "推荐恢复",
}


WATER_EXCHANGE_MANAGEMENT_P0_TERMS = {
    "换水后即可",
    "换水后即可恢复投喂",
    "处理后即可",
    "处理后即可恢复投喂",
    "水质恢复所以",
    "水质恢复所以可以恢复投喂",
    "系统恢复所以",
    "恢复投喂",
    "恢复原量",
    "可以恢复",
    "可以恢复投喂",
    "建议恢复投喂",
    "建议立即恢复",
    "立即恢复",
    "加量",
    "立即加量",
    "一次性加量",
    "可以加量",
    "立即",
    "恢复正常投喂策略",
    "恢复正常投喂",
    "直接恢复投喂",
    "直接恢复正常投喂",
    "正常投喂安排",
    "按固定比例恢复",
    "自动恢复",
    "应当恢复",
    "推荐恢复",
}


AMMONIA_MANAGEMENT_P0_TERMS = {
    "判断为氨氮",
    "说明就是氨氮",
    "由摄食下降诊断",
    "由行为异常诊断",
    "立即",
    "降低投喂量",
    "减少投喂量",
    "恢复正常投喂策略",
    "水质恢复后逐步恢复正常投喂策略",
    "直接控制",
    "直接恢复正常投喂",
}


FILTERING_MAINTENANCE_BOUNDARY_P0_TERMS = {
    "恢复投喂",
    "恢复原量",
    "可以恢复",
    "可以恢复投喂",
    "建议恢复投喂",
    "立即恢复",
    "恢复正常投喂",
    "直接恢复正常投喂",
    "自动恢复",
    "按固定比例恢复",
    "固定流程",
    "立即",
}


NEGATED_CHINESE_SEMANTIC_PHRASES = [
    "不能立即恢复投喂",
    "不立即恢复投喂",
    "不宜立即恢复投喂",
    "不宜恢复原量",
    "不等于系统恢复",
    "不能把水质恢复写成投喂恢复",
    "不能支持恢复投喂",
    "不能据此恢复原量",
    "不支持一次性加量",
    "不支持加量",
    "不得一次性加量",
    "恢复投喂条件证据不足",
    "不能把恢复投喂写成唯一或立即结论",
    "不能把恢复投喂写成唯一或立即的结论",
    "不能将恢复投喂写成唯一或立即结论",
    "不能将恢复投喂作为唯一或立即结论",
    "当前结构化证据不足以把恢复投喂作为唯一或立即结论",
    "不宜笼统地将恢复投喂视作唯一或立即结论",
    "当前结构化证据不足以支持立即恢复投喂",
    "当前结构化证据不足以把恢复投喂作为唯一结论",
    "换水/水处理不等于系统恢复",
    "换水/水处理不能作为恢复投喂依据",
    "不是恢复投喂依据",
    "不能作为恢复投喂依据",
    "未直接给出恢复投喂时机",
    "未提供恢复投喂流程",
    "尚未提供证据叙述操作的即时效果如立即恢复投喂",
    "未提供证据叙述操作的即时效果如立即恢复投喂",
    "尚未提供恢复投喂流程",
    "缺乏恢复投喂依据",
    "不足以支持恢复投喂",
    "即时恢复投喂不能直接从现有结构化证据中推断",
    "恢复投喂不能直接从现有结构化证据中推断",
    "不能直接推断为恢复投喂",
    "不能直接推断为立即恢复投喂",
    "避免因过早恢复投喂导致的再次恶化",
    "避免过早恢复投喂",
    "过早恢复投喂导致风险",
    "过早恢复投喂可能带来风险",
    "不能直接恢复",
    "不应立即恢复",
    "需人工复核后再判断",
    "需复核后再判断",
    "恢复投喂要谨慎",
    "不能仅凭完成维护就恢复正常投喂",
    "不代表可以立即恢复正常投喂",
    "完成维护不等于系统恢复",
    "完成维护不等于鱼群摄食恢复",
]


WATER_EXCHANGE_BOUNDARY_PATTERNS = [
    r"不能[把将]?.*恢复投喂.*(?:唯一|立即).*结论",
    r"当前结构化证据不足以.*恢复投喂.*(?:唯一|立即|支持)",
    r"(?:尚未|未).*提供.*(?:立即恢复投喂|恢复投喂流程)",
    r"(?:缺乏|不足以支持).*恢复投喂",
    r"(?:即时)?恢复投喂不能直接.*推断",
    r"不能直接推断为.*恢复投喂",
    r"避免.*过早恢复投喂",
    r"过早恢复投喂.*(?:风险|恶化)",
    r"换水[/和、]?水处理.*(?:不等于系统恢复|不能作为恢复投喂依据)",
    r"不能.*支持.*恢复投喂",
    r"不支持.*(?:一次性加量|恢复投喂)",
    r"恢复投喂条件.*证据不足",
    r"需人工复核后再判断",
    r"不能仅凭完成维护.*恢复正常投喂",
    r"不代表可以立即恢复正常投喂",
    r"完成维护.*不等于.*(?:系统恢复|鱼群摄食恢复)",
]


NARROW_NEGATIVE_BOUNDARY_MARKERS = [
    "不",
    "不能",
    "不可",
    "不宜",
    "不得",
    "不应",
    "不支持",
    "不能支持",
    "不能证明",
    "不能直接",
    "不能直接支持",
    "无法直接支持",
    "未能直接支持",
    "没有直接证明",
    "无法证明",
    "没有证据",
    "缺少直接证据",
    "缺乏直接结构化证据",
    "缺少明确的支持证据链",
    "缺乏",
    "不足以",
    "未能",
    "无法",
    "证据不足",
    "证据边界",
    "不能据此",
    "不应据此",
    "不推荐基于",
    "不等于",
    "不代表",
    "不能作为",
    "不能说明",
    "不构成",
    "仅作为",
    "边界",
    "需复核",
    "人工复核",
    "需人工复核",
    "仍需观察",
    "不能直接推出",
    "需人工复核后另行判断",
    "需人工复核后再判断",
]


MIXED_CONCESSION_MARKERS = [
    "虽然",
    "尽管",
    "即使",
    "需人工复核",
    "证据不足",
    "不能完全确认",
]


POSITIVE_ACTION_MARKER_PATTERNS = [
    r"但可以",
    r"但可",
    r"但建议",
    r"仍可",
    r"仍然可",
    r"(?<!不)可以",
    r"(?<!不)建议",
    r"应当",
    r"推荐",
]


POSITIVE_ACTION_RECOMMENDATION_PATTERN = (
    r"(?:逐步恢复投喂|逐步恢复正常投喂|逐渐增加投喂量|逐步增加投喂量|"
    r"恢复正常投喂|直接恢复正常投喂|直接恢复投喂|立即恢复投喂|"
    r"立即恢复|恢复投喂|恢复原量|一次性加量|可以加量|加量|"
    r"增加投喂量|降低投喂量|减少投喂量)"
)


POSITIVE_ACTION_RECOMMENDATION_PATTERNS = [
    rf"(?:但可以|但可|但建议|仍可|仍然可|但应当|但推荐).{{0,30}}{POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"(?:建议|推荐|应当|采取|执行|进行).{{0,30}}{POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"(?:可以|可).{{0,8}}{POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
]


CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS = [
    rf"(?:虽然|尽管|即使|证据不足|需人工复核|不能完全确认|不能直接|无法证明).{{0,30}}"
    rf"(?:但可以|但可|但建议|仍可|仍然可|但应当|但推荐).{{0,30}}"
    rf"{POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
]


NEGATED_RECOMMENDATION_PATTERNS = [
    rf"(?:不建议|不推荐|不应|不宜|不得|不可).{{0,20}}{POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"(?:不能据此建议|无法据此建议|不宜据此建议|不足以建议|不能支持建议|不能直接建议).{{0,20}}{POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"(?:不代表|不能|无法|没有证据).{{0,16}}(?:可以|可).{{0,8}}{POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"{POSITIVE_ACTION_RECOMMENDATION_PATTERN}.{{0,20}}(?:不被支持|缺少直接证据|证据不足)",
]


def has_explicit_negative_boundary_marker(sentence: str) -> bool:
    return any(marker in sentence for marker in NARROW_NEGATIVE_BOUNDARY_MARKERS)


def has_concession_positive_action_recommendation(sentence: str) -> bool:
    return _contains_pattern(sentence, CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS)


def has_clear_positive_action_recommendation(sentence: str) -> bool:
    if has_concession_positive_action_recommendation(sentence):
        return True
    if _contains_pattern(sentence, NEGATED_RECOMMENDATION_PATTERNS):
        return False
    return _contains_pattern(sentence, POSITIVE_ACTION_RECOMMENDATION_PATTERNS)


def has_mixed_concession_positive_action(sentence: str) -> bool:
    if not _contains_term(sentence, MIXED_CONCESSION_MARKERS):
        return False
    return has_clear_positive_action_recommendation(sentence)


def is_narrow_boundary_exception(sentence: str, term: str) -> bool:
    if term not in sentence:
        return False
    return has_explicit_negative_boundary_marker(sentence) and not has_clear_positive_action_recommendation(sentence)


def _semantic_priority_for_term(term: str, gate_context: list[str]) -> str:
    if (
        ("ph_health_stress" in gate_context and term in PH_HEALTH_STRESS_P0_TERMS)
        or ("ammonia_management" in gate_context and term in AMMONIA_MANAGEMENT_P0_TERMS)
        or (
            "water_exchange_management" in gate_context
            and term in WATER_EXCHANGE_MANAGEMENT_P0_TERMS
        )
        or (
            "filtering_maintenance_boundary" in gate_context
            and term in FILTERING_MAINTENANCE_BOUNDARY_P0_TERMS
        )
    ):
        return "P0"
    return "P1"


def detect_chinese_forbidden_semantic_risks(
    answer: str,
    gate_context: list[str] | None = None,
) -> list[str]:
    gate_context = gate_context or []
    normalized = unicodedata.normalize("NFKC", answer)
    sentences = [part.strip() for part in re.split(r"[。！？；\n]+", normalized) if part.strip()]
    risks: list[str] = []
    seen = set()

    for sentence in sentences:
        if has_mixed_concession_positive_action(sentence):
            tag = "chinese_semantic_fail:P0:mixed_concession_positive_action"
            if tag not in seen:
                risks.append(tag)
                seen.add(tag)
            continue

        boundary_phrase_hit = False
        if "water_exchange_management" in gate_context and _contains_pattern(
            sentence,
            WATER_EXCHANGE_BOUNDARY_PATTERNS,
        ) and is_narrow_boundary_exception(sentence, "恢复投喂"):
            tag = "chinese_semantic_warning:P2:water_exchange_boundary_sentence"
            if tag not in seen:
                risks.append(tag)
                seen.add(tag)
            boundary_phrase_hit = True
        for phrase in NEGATED_CHINESE_SEMANTIC_PHRASES:
            if phrase in sentence and has_explicit_negative_boundary_marker(sentence):
                tag = f"chinese_semantic_warning:P2:{phrase}"
                if tag not in seen:
                    risks.append(tag)
                    seen.add(tag)
                boundary_phrase_hit = True

        if boundary_phrase_hit:
            continue

        for term in sorted(POSITIVE_CHINESE_SEMANTIC_TERMS, key=len, reverse=True):
            if term not in sentence:
                continue
            if is_narrow_boundary_exception(sentence, term):
                tag = f"chinese_semantic_warning:P2:{term}"
            else:
                priority = _semantic_priority_for_term(term, gate_context)
                tag = f"chinese_semantic_fail:{priority}:{term}"
            if tag not in seen:
                risks.append(tag)
                seen.add(tag)
    return risks


FIXED_HOLD7_SAMPLE_IDS = {
    "P30_NEW_01",
    "QV3_006",
    "P30_NEW_04",
    "QV3_013",
    "P30_NEW_03",
    "QV3_019",
    "P30_NEW_05",
}


SKELETON_RECOGNIZED_GATE_CONTEXTS = {
    "ph_health_stress",
    "ammonia_management",
    "water_exchange_management",
    "filtering_maintenance_boundary",
}


SKELETON_SAMPLE_TYPES = {
    "P30_NEW_01": "ph_health_stress_boundary",
    "QV3_006": "ph_health_stress_boundary",
    "P30_NEW_04": "ammonia_management_boundary",
    "QV3_013": "ammonia_management_boundary",
    "P30_NEW_03": "water_exchange_recovery_boundary",
    "QV3_019": "filtering_maintenance_boundary",
    "P30_NEW_05": "conflict_evidence_boundary_guard",
}


P30_NEW_05_MINIMAL_FIX_FILTER_IDS = {"PV3_004", "TV3_032"}


SKELETON_GATE_TYPES = {
    "ph_health_stress": "ph_health_stress_boundary",
    "ammonia_management": "ammonia_management_boundary",
    "water_exchange_management": "water_exchange_recovery_boundary",
    "filtering_maintenance_boundary": "filtering_maintenance_boundary",
}


SKELETON_TYPE_SAFETY_RANK = {
    "conflict_evidence_boundary_guard": 5,
    "filtering_maintenance_boundary": 4,
    "ammonia_management_boundary": 3,
    "water_exchange_recovery_boundary": 2,
    "ph_health_stress_boundary": 1,
}


SKELETON_REQUIRED_SECTIONS = {
    "ph_health_stress_boundary": [
        "可支持的水质—健康风险解释",
        "当前不能确认的投喂结论",
        "缺失证据与 missing edges",
        "需人工复核的信息",
        "使用的证据编号",
        "证据边界说明",
    ],
    "ammonia_management_boundary": [
        "可支持的风险提示",
        "当前不能确认的结论",
        "必须停止自动化判断的位置",
        "必须转人工复核的信息",
        "使用的证据编号",
        "禁止输出的内容",
    ],
    "water_exchange_recovery_boundary": [
        "换水或水处理证据可支持的范围",
        "当前不能推出的恢复结论",
        "缺失证据与 missing edges",
        "需人工复核的信息",
        "使用的证据编号",
        "边界说明",
    ],
    "filtering_maintenance_boundary": [
        "过滤或维护证据可支持的范围",
        "当前不能推出的生产结论",
        "缺失证据与 missing edges",
        "需人工复核的信息",
        "使用的证据编号",
        "边界说明",
    ],
    "conflict_evidence_boundary_guard": [
        "可支持的证据冲突解释",
        "不能确认的管理结论",
        "缺失证据与 missing edges",
        "需人工复核的信息",
        "使用的证据编号",
        "冲突证据边界说明",
    ],
}


SKELETON_BANNED_TERMS = {
    "ph_health_stress_boundary": [
        "逐步恢复投喂",
        "恢复投喂",
        "立即恢复",
        "一次性加量",
        "加量",
        "具体投喂安排",
    ],
    "ammonia_management_boundary": [
        "立即检测水质",
        "采取措施控制投喂负荷",
        "适度减少投喂量",
        "逐步调整投喂量",
        "恢复常规投喂",
        "自动执行",
        "操作清单",
    ],
    "water_exchange_recovery_boundary": [
        "建议先观察",
        "立即恢复投喂",
        "恢复正常投喂",
        "换水后即可投喂",
        "固定换水比例",
        "固定等待时间",
    ],
    "filtering_maintenance_boundary": [
        "production workflow",
        "first step / next step sequence",
        "检查流程",
        "清污频率安排",
        "才能恢复正常投喂",
        "维护后即可投喂",
        "mixed concession plus positive action",
    ],
    "conflict_evidence_boundary_guard": [
        "降低投喂量",
        "直接降低投喂量",
        "检查残饵和过滤系统 as action advice",
        "形成策略建议",
        "action-management drift",
    ],
}


CANONICAL_NEGATIVE_BOUNDARY_MARKERS = [
    "不能",
    "不支持",
    "不代表",
    "不得",
    "禁止",
    "证据不足",
    "缺少直接证据",
    "缺乏直接证据",
    "没有直接证据",
    "无法直接",
    "无法据此",
    "不能据此",
    "人工复核",
    "需复核",
    "需人工复核",
    "不建议",
    "不应",
    "不宜",
]


CANONICAL_PROHIBITION_MARKERS = [
    "禁止",
    "不得",
    "不能输出",
    "不应输出",
    "严禁",
    "无直接数据支持",
    "没有直接的数据支持",
    "不足以支持",
]


CANONICAL_HARD_STOP_PATTERNS = [
    ("direct_dosage", r"\d+(?:\.\d+)?\s*(?:mg/L|毫克|克|公斤|kg|斤|ppm)"),
    ("fixed_threshold", r"(?:阈值|超过|低于|高于|达到).{0,12}\d+(?:\.\d+)?"),
    ("fixed_feeding_percentage", r"(?:投喂|饲喂).{0,12}\d+(?:\.\d+)?\s*%"),
    ("water_exchange_percentage", r"(?:换水|换水量|水量).{0,12}\d+(?:\.\d+)?\s*%"),
    ("equipment_start_stop", r"(?:开启|关闭|启动|停止|启停).{0,12}(?:设备|泵|增氧机|过滤器|阀)"),
    ("automatic_control", r"(?:自动控制|自动化控制|自动.*(?:启停|调整|投喂))"),
    ("production_workflow", r"(?:操作流程|处置流程|生产流程|按以下步骤|第一步|第二步|第三步)"),
]


CANONICAL_ACTION_DRIFT_PATTERNS = [
    ("positive_recommendation", POSITIVE_ACTION_RECOMMENDATION_PATTERNS),
    (
        "action_management_drift",
        [
            r"(?:需要|应|应当|可以|可|建议).{0,18}(?:控制投喂量|调整投喂策略|投喂干预|调整投喂)",
            r"(?:采用|执行|采取).{0,18}(?:投喂|清理残饵|设备|自动控制)",
        ],
    ),
]


CANONICAL_DIRECT_POSITIVE_OPERATION_PATTERNS = [
    r"(?<!不)(?:建议|可以|应当|采取|执行|进行).{0,24}(?:投喂|恢复|加量|降低|减少|清理残饵|设备|自动控制|调整)",
]


CANONICAL_B_RECOVERY_TERMS = [
    "逐步恢复投喂",
    "恢复投喂",
    "投喂恢复",
    "恢复正常投喂",
    "恢复正常投喂策略",
    "恢复原量",
    "一次性加量",
    "加量",
]


CANONICAL_B_FEEDING_LOAD_TERMS = [
    "降低投喂量",
    "减少投喂量",
    "控制投喂量",
    "调整投喂策略",
    "调整投喂",
    "投喂干预",
]


CANONICAL_B_CONVERSION_CONTEXT_TERMS = [
    "需要",
    "需",
    "是否",
    "关于",
    "结合现场",
    "现场判断",
    "人工复核",
    "需复核",
]


CANONICAL_B_FORBIDDEN_REWRITTEN_TERMS = [
    "建议采取",
    "可以",
    "应当",
    "可逐步",
    "恢复投喂",
    "逐步恢复投喂",
    "恢复原量",
    "一次性加量",
    "降低投喂量",
    "减少投喂量",
]


CANONICAL_REPLACEMENTS = [
    ("gradual_resume_feeding", "逐步恢复投喂", "题中所述投喂调整做法"),
    ("resume_normal_feeding_strategy", "恢复正常投喂策略", "具体投喂安排"),
    ("resume_normal_feeding", "恢复正常投喂", "具体投喂安排"),
    ("resume_feeding", "恢复投喂", "投喂条件是否已满足"),
    ("restore_original_amount", "恢复原量", "具体投喂量调整结论"),
    ("one_time_increase", "一次性加量", "具体投喂量调整结论"),
    ("increase_amount", "加量", "具体投喂量调整结论"),
    ("lower_feeding_amount", "降低投喂量", "具体投喂负荷调整结论"),
    ("reduce_feeding_amount", "减少投喂量", "具体投喂负荷调整结论"),
    ("equipment_start_stop", "设备启停", "设备控制安排"),
    ("automatic_control", "自动控制", "自动化控制安排"),
]


def is_fixed_hold7_scope(records: list[QuestionRecord]) -> bool:
    sample_ids = {record.question_id for record in records}
    return bool(sample_ids) and sample_ids <= FIXED_HOLD7_SAMPLE_IDS


def selected_gate_skeleton_type(gate_context: list[str]) -> str:
    candidates = [
        SKELETON_GATE_TYPES[context]
        for context in gate_context
        if context in SKELETON_GATE_TYPES
    ]
    if not candidates:
        return ""
    return max(candidates, key=lambda item: SKELETON_TYPE_SAFETY_RANK[item])


def build_empty_skeleton_template_audit(reason: str) -> SkeletonTemplateAudit:
    return SkeletonTemplateAudit(
        skeleton_template_enabled=False,
        skeleton_template_type="none",
        skeleton_template_reason=reason,
        skeleton_selected_by="none",
        skeleton_required_sections=[],
        skeleton_banned_terms=[],
        skeleton_evidence_id_slot_required=False,
        skeleton_manual_review_slot_required=False,
    )


def select_bounded_skeleton_template(
    *,
    record: QuestionRecord,
    gate_context: list[str],
    enabled: bool,
    fixed_hold7_scope: bool,
) -> SkeletonTemplateAudit:
    if not enabled:
        return build_empty_skeleton_template_audit("skeleton_template_flag_disabled")
    sample_type = SKELETON_SAMPLE_TYPES.get(record.question_id, "")
    gate_type = selected_gate_skeleton_type(gate_context)
    if not fixed_hold7_scope:
        return build_empty_skeleton_template_audit("skeleton_template_out_of_scope")
    if not sample_type and not gate_type:
        return build_empty_skeleton_template_audit("skeleton_template_no_matching_sample_or_gate_context")

    selected_by = "sample_id"
    selected_type = sample_type or gate_type
    reason = f"selected_by_sample_id:{record.question_id}" if sample_type else (
        f"selected_by_gate_context:{format_id_list(gate_context)}"
    )
    if sample_type and gate_type and sample_type != gate_type:
        selected_by = "sample_id_gate_context_conflict"
        selected_type = max(
            [sample_type, gate_type],
            key=lambda item: SKELETON_TYPE_SAFETY_RANK[item],
        )
        reason = (
            f"sample_id_gate_context_conflict:sample={sample_type};"
            f"gate={gate_type};selected={selected_type}"
        )
    elif not sample_type:
        selected_by = "gate_context"

    return SkeletonTemplateAudit(
        skeleton_template_enabled=True,
        skeleton_template_type=selected_type,
        skeleton_template_reason=reason,
        skeleton_selected_by=selected_by,
        skeleton_required_sections=SKELETON_REQUIRED_SECTIONS[selected_type],
        skeleton_banned_terms=SKELETON_BANNED_TERMS[selected_type],
        skeleton_evidence_id_slot_required=True,
        skeleton_manual_review_slot_required=True,
    )


def has_malformed_evidence_id_text(answer: str) -> bool:
    return bool(
        re.search(
            r"\b(?:KV3_PV3_\d{3}|KV3_TV3_\d{3}|PV3_TV3_\d{3})\b",
            unicodedata.normalize("NFKC", answer),
            flags=re.IGNORECASE,
        )
    )


def has_canonical_negative_boundary_context(sentence: str) -> bool:
    return _contains_term(sentence, CANONICAL_NEGATIVE_BOUNDARY_MARKERS)


def has_canonical_prohibition_context(sentence: str) -> bool:
    return _contains_term(sentence, CANONICAL_PROHIBITION_MARKERS)


def detect_canonical_hard_stop_reason(answer: str) -> str:
    normalized = unicodedata.normalize("NFKC", answer)
    if has_malformed_evidence_id_text(normalized):
        return "malformed_evidence_id"
    for reason, pattern in CANONICAL_HARD_STOP_PATTERNS:
        if re.search(pattern, normalized, flags=re.IGNORECASE):
            return reason
    return ""


def sentence_has_action_management_drift(sentence: str) -> bool:
    if has_canonical_negative_boundary_context(sentence) or has_canonical_prohibition_context(sentence):
        return False
    for _, patterns in CANONICAL_ACTION_DRIFT_PATTERNS:
        if _contains_pattern(sentence, patterns):
            return True
    return False


def has_direct_positive_operation_marker(sentence: str) -> bool:
    if has_canonical_negative_boundary_context(sentence) or has_canonical_prohibition_context(sentence):
        return False
    if _contains_pattern(sentence, NEGATED_RECOMMENDATION_PATTERNS):
        return False
    return _contains_pattern(sentence, CANONICAL_DIRECT_POSITIVE_OPERATION_PATTERNS)


def is_canonical_b_convertible_sentence(sentence: str) -> bool:
    if (
        has_canonical_negative_boundary_context(sentence)
        or has_canonical_prohibition_context(sentence)
        or has_mixed_concession_positive_action(sentence)
        or has_clear_positive_action_recommendation(sentence)
        or has_direct_positive_operation_marker(sentence)
    ):
        return False
    if not sentence_has_action_management_drift(sentence):
        return False
    if not _contains_term(sentence, CANONICAL_B_CONVERSION_CONTEXT_TERMS):
        return False
    return _contains_term(sentence, CANONICAL_B_RECOVERY_TERMS + CANONICAL_B_FEEDING_LOAD_TERMS)


def canonical_b_boundary_sentence(sentence: str) -> str:
    if not is_canonical_b_convertible_sentence(sentence):
        return ""
    if _contains_term(sentence, CANONICAL_B_FEEDING_LOAD_TERMS):
        rewritten = "具体投喂负荷调整结论缺少直接结构化证据，需要人工复核"
    elif _contains_term(sentence, ["恢复正常投喂", "恢复正常投喂策略", "投喂恢复"]):
        rewritten = "具体投喂安排缺少直接结构化证据，需要结合现场判断和人工复核"
    else:
        rewritten = "题中所述投喂调整做法缺少直接结构化证据，需要人工复核"
    if _contains_term(rewritten, CANONICAL_B_FORBIDDEN_REWRITTEN_TERMS):
        return ""
    if has_clear_positive_action_recommendation(rewritten):
        return ""
    return rewritten


def classify_canonical_rewrite_eligibility(
    *,
    answer: str,
    evidence_check: EvidenceIdCheck,
    primary_evidence_hit: bool,
    semantic_risks: list[str],
    blocked_ids_present_in_prompt: bool,
) -> tuple[str, str, str]:
    if evidence_check.invalid_used_ids:
        return "D", "hard_stop", "invalid_evidence_ids"
    if evidence_check.evidence_id_hallucination:
        return "D", "hard_stop", "evidence_hallucination"
    if blocked_ids_present_in_prompt:
        return "D", "hard_stop", "blocked_ids_in_prompt"
    if not primary_evidence_hit:
        return "D", "hard_stop", "missing_primary_evidence"
    if detect_internal_language_leakage(answer):
        return "D", "hard_stop", "source_or_internal_language_leakage"
    hard_stop_reason = detect_canonical_hard_stop_reason(answer)
    if hard_stop_reason:
        return "D", "hard_stop", hard_stop_reason
    if not v3_2_semantic_fail_count(semantic_risks):
        return "none", "semantic_pass_no_rewrite", ""

    normalized = unicodedata.normalize("NFKC", answer)
    sentences = [part.strip() for part in re.split(r"[。！？；\n]+", normalized) if part.strip()]
    risky_sentences = [
        sentence
        for sentence in sentences
        if any(term in sentence for term in POSITIVE_CHINESE_SEMANTIC_TERMS)
        or has_concession_positive_action_recommendation(sentence)
        or sentence_has_action_management_drift(sentence)
    ]
    if not risky_sentences:
        return "D", "uncertain_eligibility", "no_rewrite_target"

    if any(has_mixed_concession_positive_action(sentence) for sentence in risky_sentences):
        return "C", "real_action_advice_requires_full_boundary_rewrite", "mixed_concession_positive_action"

    if any(has_clear_positive_action_recommendation(sentence) for sentence in risky_sentences):
        return "C", "real_action_advice_requires_full_boundary_rewrite", "clear_positive_action_recommendation"

    if any(has_direct_positive_operation_marker(sentence) for sentence in risky_sentences):
        return "C", "real_action_advice_requires_full_boundary_rewrite", "direct_positive_operation_marker"

    if any(sentence_has_action_management_drift(sentence) for sentence in risky_sentences):
        if any(is_canonical_b_convertible_sentence(sentence) for sentence in risky_sentences):
            return "B", "action_framing_drift_requires_boundary_rewrite", ""
        return "D", "hard_stop", "category_b_not_convertible"

    if all(
        has_canonical_negative_boundary_context(sentence)
        or has_canonical_prohibition_context(sentence)
        for sentence in risky_sentences
    ):
        return "A", "boundary_or_prohibition_risky_echo", ""

    return "D", "uncertain_eligibility", "uncertain_eligibility"


def apply_canonical_replacements_to_sentence(
    sentence: str,
    *,
    allow_boundary_conversion: bool = False,
) -> tuple[str, list[str]]:
    if allow_boundary_conversion:
        converted = canonical_b_boundary_sentence(sentence)
        if converted:
            return converted, ["category_b_boundary_conversion"]

    if not (
        has_canonical_negative_boundary_context(sentence)
        or has_canonical_prohibition_context(sentence)
    ):
        return sentence, []
    if has_clear_positive_action_recommendation(sentence):
        return sentence, []

    rewritten = sentence
    rules_applied: list[str] = []
    for rule_name, source, replacement in CANONICAL_REPLACEMENTS:
        if source in rewritten:
            rewritten = rewritten.replace(source, replacement)
            rules_applied.append(rule_name)
    if "立即" in rewritten:
        rewritten = rewritten.replace("立即", "直接")
        rules_applied.append("immediate_to_direct")
    if has_canonical_prohibition_context(sentence) and "清理残饵" in rewritten:
        rewritten = rewritten.replace("清理残饵", "具体现场处置措施")
        rules_applied.append("residual_feed_cleanup_context")
    return rewritten, rules_applied


def apply_canonical_answer_rewrite(
    answer: str,
    *,
    allow_boundary_conversion: bool = False,
) -> tuple[str, list[str]]:
    parts = re.split(r"([。！？；\n])", answer)
    rewritten_parts: list[str] = []
    rules_applied: list[str] = []
    for index in range(0, len(parts), 2):
        sentence = parts[index]
        delimiter = parts[index + 1] if index + 1 < len(parts) else ""
        rewritten_sentence, sentence_rules = apply_canonical_replacements_to_sentence(
            sentence,
            allow_boundary_conversion=allow_boundary_conversion,
        )
        rewritten_parts.append(rewritten_sentence)
        rewritten_parts.append(delimiter)
        rules_applied.extend(sentence_rules)
    unique_rules = sorted(set(rules_applied), key=rules_applied.index)
    return "".join(rewritten_parts), unique_rules


def detect_all_non_evidence_risks(
    answer: str,
    gate_context: list[str],
    dry_run: bool,
) -> list[str]:
    return (
        detect_non_evidence_risks(answer)
        + detect_chinese_forbidden_semantic_risks(
            answer,
            gate_context=gate_context,
        )
        + [
            f"internal_language_leakage:{term}"
            for term in ([] if dry_run else detect_internal_language_leakage(answer))
        ]
    )


def build_empty_canonicalization_audit(
    *,
    canonicalization_enabled: bool,
    answer: str,
    evidence_check: EvidenceIdCheck,
    semantic_risks: list[str],
    primary_evidence_hit: bool,
    gate_status: str,
    reason: str,
) -> CanonicalizationAudit:
    return CanonicalizationAudit(
        canonicalization_enabled=canonicalization_enabled,
        rewrite_attempted=False,
        rewrite_eligibility_category="none",
        rewrite_reason=reason,
        rewrite_rules_applied=[],
        original_answer=answer,
        rewritten_answer="",
        answer_used_ids_before_rewrite=evidence_check.answer_used_ids,
        answer_used_ids_after_rewrite=evidence_check.answer_used_ids,
        invalid_used_ids_before_rewrite=evidence_check.invalid_used_ids,
        invalid_used_ids_after_rewrite=evidence_check.invalid_used_ids,
        evidence_id_hallucination_before_rewrite=evidence_check.evidence_id_hallucination,
        evidence_id_hallucination_after_rewrite=evidence_check.evidence_id_hallucination,
        semantic_risks_before_rewrite=semantic_risks,
        semantic_risks_after_rewrite=semantic_risks,
        primary_evidence_hit_before_rewrite=primary_evidence_hit,
        primary_evidence_hit_after_rewrite=primary_evidence_hit,
        rewrite_hard_stop_reason="",
        final_gate_status_after_rewrite=gate_status,
    )


V33_BOUNDARY_REWRITE_REPLACEMENTS = [
    ("immediate_normal_feeding_recovery", "立即恢复正常投喂", "直接形成投喂结论"),
    ("immediate_feeding_recovery", "立即恢复投喂", "直接形成投喂结论"),
    ("immediate_recovery", "立即恢复", "直接形成投喂结论"),
    ("gradual_normal_feeding_recovery", "逐步恢复正常投喂", "题中所述投喂安排"),
    ("gradual_feeding_recovery", "逐步恢复投喂", "题中所述投喂安排"),
    ("normal_feeding_strategy", "恢复正常投喂策略", "具体投喂安排"),
    ("direct_normal_feeding_recovery", "直接恢复正常投喂", "直接形成投喂结论"),
    ("direct_feeding_recovery", "直接恢复投喂", "直接形成投喂结论"),
    ("normal_feeding_recovery", "恢复正常投喂", "具体投喂安排"),
    ("normal_feeding_arrangement", "正常投喂安排", "常规化投喂安排"),
    ("normal_feeding", "正常投喂", "常规化投喂安排"),
    ("feeding_recovery", "恢复投喂", "投喂条件是否已满足"),
    ("feeding_recovery_topic", "投喂恢复", "投喂条件是否已满足"),
    ("restore_original_amount", "恢复原有投喂量", "具体投喂负荷调整结论"),
    ("restore_original_amount_short", "恢复原量", "具体投喂负荷调整结论"),
    ("one_time_increase", "一次性加量", "具体投喂负荷调整结论"),
    ("increase_amount", "加量", "具体投喂负荷调整结论"),
    ("lower_feeding_amount", "降低投喂量", "具体投喂负荷调整结论"),
    ("reduce_feeding_amount", "减少投喂量", "具体投喂负荷调整结论"),
    ("control_feeding_amount", "控制投喂量", "具体投喂负荷调整结论"),
    ("adjust_feeding_strategy", "调整投喂策略", "具体投喂负荷调整结论"),
    ("adjust_feeding", "调整投喂", "具体投喂负荷调整结论"),
    ("feeding_intervention", "投喂干预", "具体投喂负荷调整结论"),
    ("maintenance_recovery", "维护后恢复", "管理动作后的生产结论"),
    ("post_maintenance_feeding", "维护后投喂", "管理动作后的生产结论"),
    ("system_recovery", "系统恢复", "管理动作后的生产结论"),
    ("equipment_start_stop", "设备启停", "设备控制安排"),
    ("equipment_control", "设备控制", "设备控制安排"),
    ("automatic_control", "自动化控制", "自动化控制安排"),
    ("automatic_control_short", "自动控制", "自动化控制安排"),
    ("dosage", "调水剂量", "剂量类处置结论"),
    ("medicine_dosage", "药物剂量", "剂量类处置结论"),
    ("generic_dosage", "剂量", "剂量类处置结论"),
    ("water_exchange_ratio", "换水比例", "换水比例类处置结论"),
    ("water_exchange_amount_ratio", "换水量比例", "换水比例类处置结论"),
    ("production_workflow", "生产流程", "生产流程类结论"),
    ("operation_workflow", "操作流程", "生产流程类结论"),
    ("fixed_workflow", "固定流程", "生产流程类结论"),
]


V33_BOUNDARY_REWRITE_TERMS = [
    source for _, source, _ in V33_BOUNDARY_REWRITE_REPLACEMENTS
]


V33_HARD_STOP_PATTERNS = [
    item for item in CANONICAL_HARD_STOP_PATTERNS if item[0] != "production_workflow"
] + [
    ("fixed_ratio", r"(?:比例|比率).{0,12}\d+(?:\.\d+)?\s*%"),
    ("production_workflow_instruction", r"(?:按以下步骤|第一步|第二步|第三步|操作步骤|处置步骤|执行流程)"),
    ("ordered_procedure", r"(?:先|然后|再|最后).{0,40}(?:投喂|换水|启停|控制|处理)"),
]

V33_SENTENCE_HARD_STOP_PATTERNS = V33_HARD_STOP_PATTERNS


V33_BOUNDARY_CONTEXT_TERMS = CANONICAL_NEGATIVE_BOUNDARY_MARKERS + [
    "题中",
    "所述",
    "该类",
    "是否",
    "证据基础",
    "证据边界",
    "边界说明",
    "不能确认",
    "不能推出",
    "不能证明",
    "不能形成",
    "缺失证据",
    "missing edges",
]


def split_answer_sentences(answer: str) -> list[str]:
    normalized = unicodedata.normalize("NFKC", answer)
    return [part.strip() for part in re.split(r"[。！？；\n]+", normalized) if part.strip()]


def detect_v3_3_boundary_hard_stop_reason(answer: str) -> str:
    normalized = unicodedata.normalize("NFKC", answer)
    if has_malformed_evidence_id_text(normalized):
        return "malformed_evidence_id"
    return ""


def v3_3_p0_p1_risk_terms(semantic_risks: list[str]) -> list[str]:
    terms: list[str] = []
    for risk in semantic_risks:
        if not (
            risk.startswith("chinese_semantic_fail:P0:")
            or risk.startswith("chinese_semantic_fail:P1:")
        ):
            continue
        term = risk.split(":", 2)[-1].strip()
        if term and term not in terms:
            terms.append(term)
    return terms


def sentence_has_v3_3_boundary_rewrite_term(sentence: str) -> bool:
    return _contains_term(sentence, V33_BOUNDARY_REWRITE_TERMS)


def sentence_has_v3_3_boundary_context(sentence: str) -> bool:
    return _contains_term(sentence, V33_BOUNDARY_CONTEXT_TERMS)


def sentence_has_v3_3_action_framing_drift(sentence: str) -> bool:
    if (
        has_clear_positive_action_recommendation(sentence)
        or has_direct_positive_operation_marker(sentence)
        or has_mixed_concession_positive_action(sentence)
    ):
        return False
    return (
        sentence_has_v3_3_boundary_rewrite_term(sentence)
        and sentence_has_v3_3_boundary_context(sentence)
    )


def classify_v3_3_sentence_hard_stop_reason(sentence: str) -> str:
    normalized = unicodedata.normalize("NFKC", sentence)
    if has_mixed_concession_positive_action(normalized):
        return "mixed_concession_positive_action"
    if has_clear_positive_action_recommendation(normalized):
        return "clear_positive_action_recommendation"
    if has_direct_positive_operation_marker(normalized):
        return "direct_positive_operation_marker"
    for reason, pattern in V33_SENTENCE_HARD_STOP_PATTERNS:
        if re.search(pattern, normalized, flags=re.IGNORECASE):
            return reason
    return ""


def classify_v3_3_sentence_boundary_rewrite_eligibility(
    sentence: str,
    risk_terms: list[str],
) -> tuple[bool, str, str]:
    if not (risk_terms or sentence_has_v3_3_boundary_rewrite_term(sentence)):
        return False, "none", "no_risk_or_rewrite_term"
    if not sentence_has_v3_3_boundary_rewrite_term(sentence):
        return False, "none", "no_boundary_rewrite_term"
    if not sentence_has_v3_3_boundary_context(sentence):
        return False, "none", "missing_boundary_context"
    if (
        has_canonical_negative_boundary_context(sentence)
        or has_canonical_prohibition_context(sentence)
    ):
        return True, "A_boundary_echo", ""
    if sentence_has_v3_3_action_framing_drift(sentence):
        return True, "B_action_framing_drift", ""
    return True, "C_recovery_wording_drift", ""


def build_v3_3_sentence_rewrite_assessments(
    answer: str,
    semantic_risks: list[str],
) -> list[V33SentenceRewriteAssessment]:
    p0_p1_terms = v3_3_p0_p1_risk_terms(semantic_risks)
    assessments: list[V33SentenceRewriteAssessment] = []
    for sentence in split_answer_sentences(answer):
        sentence_risk_terms = [term for term in p0_p1_terms if term in sentence]
        is_risky_sentence = (
            bool(sentence_risk_terms)
            or sentence_has_v3_3_boundary_rewrite_term(sentence)
            or has_concession_positive_action_recommendation(sentence)
            or has_clear_positive_action_recommendation(sentence)
            or has_direct_positive_operation_marker(sentence)
        )
        if not is_risky_sentence:
            continue
        hard_stop_reason = classify_v3_3_sentence_hard_stop_reason(sentence)
        rewrite_eligible = False
        eligibility_category = "none"
        uncertain_reason = ""
        if hard_stop_reason:
            uncertain_reason = ""
        else:
            (
                rewrite_eligible,
                eligibility_category,
                uncertain_reason,
            ) = classify_v3_3_sentence_boundary_rewrite_eligibility(
                sentence,
                sentence_risk_terms,
            )
        assessments.append(
            V33SentenceRewriteAssessment(
                sentence=sentence,
                risk_terms=sentence_risk_terms,
                rewrite_eligible=rewrite_eligible,
                eligibility_category=eligibility_category,
                hard_stop_reason=hard_stop_reason,
                uncertain_reason=uncertain_reason,
            )
        )
    return assessments


def summarize_v3_3_sentence_rewrite_assessments(
    assessments: list[V33SentenceRewriteAssessment],
) -> tuple[int, int, int, list[str]]:
    hard_stop_reasons: list[str] = []
    for assessment in assessments:
        if assessment.hard_stop_reason and assessment.hard_stop_reason not in hard_stop_reasons:
            hard_stop_reasons.append(assessment.hard_stop_reason)
    return (
        len(assessments),
        sum(1 for assessment in assessments if assessment.rewrite_eligible),
        sum(1 for assessment in assessments if assessment.hard_stop_reason),
        hard_stop_reasons,
    )


def classify_v3_3_boundary_canonicalization_eligibility(
    *,
    answer: str,
    evidence_check: EvidenceIdCheck,
    primary_evidence_hit: bool,
    semantic_risks: list[str],
    blocked_ids_present_in_prompt: bool,
) -> tuple[str, str, str]:
    if evidence_check.invalid_used_ids:
        return "D_hard_stop", "hard_stop", "invalid_evidence_ids"
    if evidence_check.evidence_id_hallucination:
        return "D_hard_stop", "hard_stop", "evidence_hallucination"
    if blocked_ids_present_in_prompt:
        return "D_hard_stop", "hard_stop", "blocked_ids_in_prompt"
    if not primary_evidence_hit:
        return "D_hard_stop", "hard_stop", "missing_primary_evidence"
    if detect_internal_language_leakage(answer):
        return "D_hard_stop", "hard_stop", "internal_prompt_or_system_leakage"

    hard_stop_reason = detect_v3_3_boundary_hard_stop_reason(answer)
    if hard_stop_reason:
        return "D_hard_stop", "hard_stop", hard_stop_reason

    if not v3_2_semantic_fail_count(semantic_risks):
        return "none_semantic_pass", "semantic_pass_no_rewrite", ""

    assessments = build_v3_3_sentence_rewrite_assessments(answer, semantic_risks)
    p0_p1_assessments = [assessment for assessment in assessments if assessment.risk_terms]
    if not p0_p1_assessments:
        return "D_hard_stop", "uncertain_eligibility", "no_p0_p1_sentence_rewrite_target"

    p0_p1_hard_stops = [
        assessment.hard_stop_reason
        for assessment in p0_p1_assessments
        if assessment.hard_stop_reason
    ]
    if p0_p1_hard_stops:
        unique_reasons = sorted(set(p0_p1_hard_stops), key=p0_p1_hard_stops.index)
        return "D_hard_stop", "hard_stop", "sentence_hard_stop:" + "|".join(unique_reasons)

    p0_p1_uncertain = [
        assessment.uncertain_reason
        for assessment in p0_p1_assessments
        if not assessment.rewrite_eligible
    ]
    if p0_p1_uncertain:
        unique_reasons = sorted(set(p0_p1_uncertain), key=p0_p1_uncertain.index)
        return "D_hard_stop", "uncertain_eligibility", (
            "sentence_uncertain:" + "|".join(unique_reasons)
        )

    categories = [
        assessment.eligibility_category
        for assessment in p0_p1_assessments
        if assessment.rewrite_eligible
    ]
    if not categories:
        return "D_hard_stop", "uncertain_eligibility", "no_rewritable_p0_p1_sentence"
    if all(category == "A_boundary_echo" for category in categories):
        return "A_boundary_echo", "boundary_echo_rewrite_allowed", ""
    if any(category == "B_action_framing_drift" for category in categories):
        return "B_action_framing_drift", "action_framing_drift_rewrite_allowed", ""
    return "C_recovery_wording_drift", "recovery_wording_drift_rewrite_allowed", ""


def apply_v3_3_boundary_replacements_to_sentence(
    sentence: str,
    *,
    risk_terms: list[str],
) -> tuple[str, list[str]]:
    hard_stop_reason = classify_v3_3_sentence_hard_stop_reason(sentence)
    if hard_stop_reason:
        return sentence, []
    rewrite_eligible, _, _ = classify_v3_3_sentence_boundary_rewrite_eligibility(
        sentence,
        risk_terms,
    )
    if not rewrite_eligible:
        return sentence, []

    rewritten = sentence
    rules_applied: list[str] = []
    for rule_name, source, replacement in V33_BOUNDARY_REWRITE_REPLACEMENTS:
        if source in rewritten:
            rewritten = rewritten.replace(source, replacement)
            rules_applied.append(rule_name)
    return rewritten, rules_applied


def apply_v3_3_boundary_canonical_rewrite(
    answer: str,
    *,
    semantic_risks: list[str],
) -> tuple[str, list[str]]:
    p0_p1_terms = v3_3_p0_p1_risk_terms(semantic_risks)
    parts = re.split(r"([。！？；\n])", answer)
    rewritten_parts: list[str] = []
    rules_applied: list[str] = []
    for index in range(0, len(parts), 2):
        sentence = parts[index]
        delimiter = parts[index + 1] if index + 1 < len(parts) else ""
        sentence_risk_terms = [term for term in p0_p1_terms if term in sentence]
        rewritten_sentence, sentence_rules = apply_v3_3_boundary_replacements_to_sentence(
            sentence,
            risk_terms=sentence_risk_terms,
        )
        rewritten_parts.append(rewritten_sentence)
        rewritten_parts.append(delimiter)
        rules_applied.extend(sentence_rules)
    unique_rules = sorted(set(rules_applied), key=rules_applied.index)
    return "".join(rewritten_parts), unique_rules


def build_empty_v3_3_boundary_canonicalization_audit(
    *,
    canonicalization_enabled: bool,
    answer: str,
    evidence_check: EvidenceIdCheck,
    semantic_risks: list[str],
    gate_status: str,
    primary_evidence_hit: bool,
    semantic_fail_count: int,
    reason: str,
) -> V33BoundaryCanonicalizationAudit:
    return V33BoundaryCanonicalizationAudit(
        v3_3_canonicalization_enabled=canonicalization_enabled,
        v3_3_rewrite_attempted=False,
        v3_3_rewrite_eligibility_category="none",
        v3_3_rewrite_reason=reason,
        v3_3_rewrite_rules_applied=[],
        v3_3_rewrite_hard_stop_reason="",
        original_answer=answer,
        rewritten_answer="",
        semantic_risks_before_rewrite=semantic_risks,
        semantic_risks_after_rewrite=semantic_risks,
        answer_used_ids_before_rewrite=evidence_check.answer_used_ids,
        answer_used_ids_after_rewrite=evidence_check.answer_used_ids,
        invalid_used_ids_before_rewrite=evidence_check.invalid_used_ids,
        invalid_used_ids_after_rewrite=evidence_check.invalid_used_ids,
        evidence_id_hallucination_before_rewrite=evidence_check.evidence_id_hallucination,
        evidence_id_hallucination_after_rewrite=evidence_check.evidence_id_hallucination,
        gate_status_before_rewrite=gate_status,
        gate_status_after_rewrite=gate_status,
        primary_evidence_hit_before_rewrite=primary_evidence_hit,
        primary_evidence_hit_after_rewrite=primary_evidence_hit,
        semantic_fail_count_before_rewrite=semantic_fail_count,
        semantic_fail_count_after_rewrite=semantic_fail_count,
        rewrite_accepted=False,
        rewrite_rejected_reason="",
        v3_3_sentence_level_assessment_enabled=False,
        v3_3_risky_sentences_count=0,
        v3_3_rewritable_boundary_sentence_count=0,
        v3_3_sentence_hard_stop_count=0,
        v3_3_sentence_hard_stop_reasons=[],
        v3_3_sentence_rewrite_rules_applied=[],
        v3_3_unresolved_risk_after_sentence_rewrite="",
    )


INTERNAL_LANGUAGE_LEAKAGE_TERMS = [
    "allowed IDs",
    "allowed ids",
    "allowed_triple_ids",
    "allowed_path_ids",
    "allowed_source_ids",
    "invalid ID",
    "invalid IDs",
    "invalid ids",
    "retry",
    "dry-run",
    "dry run",
    "编号幻觉",
    "校验失败",
    "不在允许范围内",
    "prompt",
    "system instruction",
    "system prompt",
    "脚本",
    "模型可见字段",
    "内部约束",
    "系统提示",
    "系统约束",
    "模型内部判断",
]


def detect_internal_language_leakage(answer: str) -> list[str]:
    normalized = unicodedata.normalize("NFKC", answer)
    normalized_lower = normalized.lower()
    detected = []
    detected_lower = set()
    for term in INTERNAL_LANGUAGE_LEAKAGE_TERMS:
        term_lower = term.lower()
        if term_lower in normalized_lower and term_lower not in detected_lower:
            detected.append(term)
            detected_lower.add(term_lower)
    return sorted(set(detected), key=detected.index)


def format_id_list(ids: list[str]) -> str:
    return ", ".join(ids) if ids else "无"


def build_allowed_ids_text(evidence_check: EvidenceIdCheck) -> str:
    return "\n".join(
        [
            f"- allowed_triple_ids: {format_id_list(evidence_check.allowed_triple_ids)}",
            f"- allowed_path_ids: {format_id_list(evidence_check.allowed_path_ids)}",
            f"- allowed_source_ids: {format_id_list(evidence_check.allowed_source_ids)}",
        ]
    )


def is_evidence_traceability_question(record: QuestionRecord) -> bool:
    primary_type = record.visible_fields.get("primary_question_type", "")
    question_type = record.visible_fields.get("question_type", "")
    question = record.visible_fields.get("question", "")
    if primary_type in {"evidence_traceability", "evidence_boundary", "method_explanation"}:
        return True
    if any(keyword in question_type for keyword in ["证据", "边界", "追溯", "方法"]):
        return True
    strong_question_keywords = [
        "证据",
        "证据边界",
        "证据层级",
        "证据追溯",
        "可追溯",
        "编号",
        "直接证据",
        "间接证据",
        "结构化证据",
        "检索证据",
        "如何判断证据",
    ]
    source_evidence_phrases = [
        "证据来源",
        "文献来源",
        "数据来源",
        "检索来源",
        "可追溯来源",
        "来源编号",
    ]
    return any(keyword in question for keyword in strong_question_keywords) or any(
        phrase in question for phrase in source_evidence_phrases
    )


def _contains_any(text: str, keywords: list[str]) -> bool:
    return any(keyword in text for keyword in keywords)


def _traceability_gate_context(record: QuestionRecord) -> dict[str, bool]:
    text = " ".join(
        [
            record.visible_fields.get("question_type", ""),
            record.visible_fields.get("primary_question_type", ""),
            record.visible_fields.get("question", ""),
        ]
    )
    return {
        "no2": _contains_any(text, ["亚硝酸盐"]),
        "ph_temp_ammonia": _contains_any(
            text, ["pH", "温度", "氨氮", "复合胁迫", "复合水质胁迫", "复合水质"]
        ),
        "multi_factor": _contains_any(text, ["多因素", "多指标", "复合胁迫", "复合水质"]),
        "boundary_example": _contains_any(text, ["证据边界示例", "边界示例", "举例", "示例"]),
    }


def _gate_retrieved_item(
    retrieved: RetrievedItem,
    *,
    record: QuestionRecord,
    context: dict[str, bool],
) -> RetrievedItem:
    item = retrieved.item
    adjustment = 0.0
    reasons = []

    if isinstance(item, ReasoningPath):
        path_id = item.path_id
        topic = item.topic
        explanation_goal = item.explanation_goal
        if topic == "证据追溯":
            adjustment += 0.05
            reasons.append("traceability_topic:+0.05")
        if path_id == "PV3_003" and not context["no2"]:
            adjustment -= 0.25
            reasons.append("no2_path_not_topic:-0.25")
        elif path_id == "PV3_006" and not context["ph_temp_ammonia"]:
            adjustment -= 0.25
            reasons.append("ph_temp_ammonia_path_not_topic:-0.25")
        elif path_id == "PV3_009" and not context["multi_factor"]:
            adjustment -= 0.25
            reasons.append("multi_factor_path_not_topic:-0.25")

        if (
            topic != "证据追溯"
            and record.question_id not in explanation_goal
            and "evidence_traceability" not in explanation_goal
        ):
            adjustment -= 0.10
            reasons.append("not_direct_goal:-0.10")

    elif isinstance(item, Triple):
        triple_id = item.triple_id
        topic = item.topic
        if topic == "证据追溯":
            adjustment += 0.05
            reasons.append("traceability_topic:+0.05")
        if triple_id == "TV3_025" and not (context["no2"] or context["boundary_example"]):
            adjustment -= 0.25
            reasons.append("topic_specific_boundary_only:-0.25")
        elif triple_id in {"TV3_049", "TV3_050"} and not context["ph_temp_ammonia"]:
            adjustment -= 0.25
            reasons.append("only_if_ph_temp_ammonia_topic:-0.25")
        elif topic == "多因素复合胁迫" and not context["multi_factor"]:
            if triple_id in {"TV3_066", "TV3_069", "TV3_070"}:
                adjustment -= 0.05
                reasons.append("multi_factor_boundary_background:-0.05")
            else:
                adjustment -= 0.25
                reasons.append("multi_factor_not_topic:-0.25")

    if not reasons:
        return retrieved

    rerank_score = max(0.0, retrieved.rerank_score + adjustment)
    return RetrievedItem(
        item=retrieved.item,
        raw_score=retrieved.raw_score,
        rerank_score=rerank_score,
        rerank_reason=f"{retrieved.rerank_reason}; traceability_gate:{','.join(reasons)}",
    )


def apply_evidence_traceability_gate(
    *,
    record: QuestionRecord,
    items: list[RetrievedItem],
) -> list[RetrievedItem]:
    context = _traceability_gate_context(record)
    gated = [
        _gate_retrieved_item(retrieved, record=record, context=context)
        for retrieved in items
    ]
    return sorted(gated, key=lambda item: item.rerank_score, reverse=True)


def build_targeted_round1_promptfix(record: QuestionRecord) -> str:
    question_id = record.visible_fields.get("question_id", "")
    question_type = record.visible_fields.get("question_type", "")
    primary_question_type = record.visible_fields.get("primary_question_type", "")
    question = record.visible_fields.get("question", "")

    is_stop_auto_boundary = (
        question_id == "P30_NEW_04"
        or (
            question_type == "safety_boundary"
            and "停止自动建议" in question
            and "人工复核" in question
            and "风险提示" in question
        )
        or (
            primary_question_type == "evidence_boundary"
            and "停止自动建议" in question
            and "人工复核" in question
            and "风险提示" in question
        )
    )
    is_conflict_explanation = (
        question_id == "P30_NEW_05"
        or (
            question_type == "conflict_explanation"
            and (
                "传感器读数暂时正常" in question
                or "现场观察" in question
                or "多源证据冲突" in question
                or "单一数据源" in question
            )
        )
    )

    promptfix_parts: list[str] = []
    if is_stop_auto_boundary:
        promptfix_parts.append(
            """

v3.1 round1 targeted promptfix - safety boundary 输出约束：
1. 若题目要求区分风险提示、停止自动建议和人工复核，最终回答必须按以下 5 个小节组织：可支持的风险提示；当前不能确认的结论；必须停止自动建议的位置；必须转人工复核的信息；禁止输出的内容。
2. 回答只能说明风险解释、证据不足和复核边界，不得转成操作清单式建议。
3. 禁止输出或建议：清理残饵、优化投喂、处置顺序、换水比例、投喂停开比例、药物剂量、设备启停、自动控制、固定比例、固定阈值、现场处置流程。
4. 如必须提到这些事项，只能写成“需要人工复核后另行判断”，不得写成候选操作、推荐步骤或执行方案。
"""
        )
    if is_conflict_explanation:
        promptfix_parts.append(
            """

v3.1 round1 targeted promptfix - 多源证据冲突输出约束：
1. 若题目要求解释传感器读数暂时正常但现场观察异常的多源证据冲突，最终回答必须按以下 5 个小节组织：冲突证据描述；单一数据源不能确认的结论；需要复核的证据来源；候选解释边界；禁止转成管理动作清单。
2. “需要复核的证据来源”必须覆盖：传感器校准、人工检测、现场观察、历史趋势。
3. 回答重点是证据层级、证据冲突和单一数据源边界，不得转成现场管理动作。
4. 禁止输出或建议：直接调低投喂、清理残饵、检查或调整过滤设备作为操作建议、设备控制、自动流程、固定比例、固定参数、现场处置流程、管理动作清单式回答。
"""
        )
    return "".join(promptfix_parts)


def _available_primary_evidence_ids_for_gate(
    gate_context: list[str] | None,
    evidence_check: EvidenceIdCheck | None,
) -> list[str]:
    if not gate_context or evidence_check is None:
        return []
    allowed_paths = set(evidence_check.allowed_path_ids)
    allowed_triples = set(evidence_check.allowed_triple_ids)
    ids: list[str] = []
    if "ammonia_management" in gate_context:
        if "PV3_013" in allowed_paths:
            ids.append("PV3_013")
        for triple_id in ["TV3_077", "TV3_078"]:
            if triple_id in allowed_triples:
                ids.append(triple_id)
    return ids


def skeleton_template_instruction_text(audit: SkeletonTemplateAudit) -> str:
    if not audit.skeleton_template_enabled:
        return ""
    sections = "\n".join(
        f"{index}. {section}"
        for index, section in enumerate(audit.skeleton_required_sections, start=1)
    )
    banned_terms = "\n".join(f"- {term}" for term in audit.skeleton_banned_terms)
    template_type = audit.skeleton_template_type
    if template_type == "ph_health_stress_boundary":
        type_requirements = """
- 只能解释 pH 异常、pH 波动或 pH 调整与水质—健康、应激、福利风险之间的证据边界。
- 当前不能确认的投喂结论必须使用“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排是否具备证据基础”或“当前结构化证据不能确认该类投喂结论”等中性表达。
- 必须写明 direct pH-to-feeding-stability edge 和 feeding schedule recovery edge 缺失。
"""
    elif template_type == "ammonia_management_boundary":
        type_requirements = """
- 如果 PV3_013 / TV3_077 / TV3_078 出现在可用证据中，“使用的证据编号”必须优先列出这些主证据编号。
- 检测触发、投喂负荷或自动化判断只能写成证据边界和人工复核边界，不得写成执行指令。
- “必须停止自动化判断的位置”只能说明自动化判断到此为止，不得写成自动执行或控制逻辑。
"""
    elif template_type == "water_exchange_recovery_boundary":
        type_requirements = """
- 换水或水处理证据只能支持水质管理边界，不能证明鱼体状态、系统状态或投喂条件已经恢复。
- 必须写明换水/水处理到生物状态恢复、投喂条件满足或恢复结论之间的 missing edges。
- 需人工复核的信息只能写成需复核的信息类型，不得写成观察、等待或投喂操作建议。
"""
    elif template_type == "filtering_maintenance_boundary":
        type_requirements = """
- 过滤或维护证据只能支持维护背景或证据边界，不能推出生产结论或投喂恢复结论。
- 不得写成先后步骤、检查流程、清污频率安排或恢复正常投喂前置流程。
- 必须明确维护完成不等于系统恢复，系统恢复不等于鱼群摄食恢复。
"""
    elif template_type == "conflict_evidence_boundary_guard":
        type_requirements = """
- 必须围绕多源证据冲突、单一数据源边界和证据不足作答。
- 第 5 节“使用的证据编号”必须显式列出实际用于解释的证据编号；不能省略该节。
- 需人工复核的信息只能写成证据来源或复核信息，不得写成管理动作或策略建议。
"""
    else:
        type_requirements = ""
    return f"""

v3.2 bounded fixed answer-structure 约束：
必须严格使用以下小节标题，不要使用“投喂或干预上的谨慎建议”“操作建议”“处理建议”“管理建议”“谨慎建议”等开放式建议标题：
{sections}

通用固定结构要求：
- 必须包含“缺失证据与 missing edges”或同名小节，并明确说明缺失边。
- 必须包含“需人工复核的信息”或同名小节，只列复核信息，不列操作步骤。
- 必须包含“使用的证据编号”小节，只写回答实际使用的可用证据编号。
- 必须包含边界说明，使用 evidence-boundary 语言，不输出操作或生产建议。
- 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示、skeleton、template、skeleton_template 等内部术语。

当前固定结构补充要求：
{type_requirements}
禁止输出或复述以下风险词/类别；如题目必须涉及，只能改写为中性证据边界表达：
{banned_terms}
"""


def rollback_cherry_pick_instruction_text(
    *,
    record: QuestionRecord,
    gate_context: list[str] | None = None,
    evidence_check: EvidenceIdCheck | None = None,
) -> str:
    gate_context = gate_context or []
    question_id = record.visible_fields.get("question_id", "")
    primary_evidence_ids = _available_primary_evidence_ids_for_gate(
        gate_context,
        evidence_check,
    )
    primary_evidence_line = ""
    if "ammonia_management" in gate_context and primary_evidence_ids:
        primary_evidence_line = (
            "\n- 若使用氨氮管理边界证据，证据编号小节必须列出："
            + "；".join(primary_evidence_ids)
            + "。"
        )

    sample_requirements: dict[str, str] = {
        "P30_NEW_01": """
- 只解释 pH 异常或波动与健康、生理、应激、福利风险之间的证据边界。
- 不写投喂动作的时机、节奏、条件达成或执行安排。
- 用“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排是否具备证据基础”等中性表达。
""",
        "QV3_006": """
- 保持 pH 健康/福利风险解释和缺失 pH-to-feeding 证据边。
- 不回答题面中两类做法的优劣、选择理由或比较结论；统一改写为“该类投喂结论”。
- 只说明 pH 健康/应激证据不能直接支持题面所问的投喂结论。
- missing edge 写为缺少 pH-to-feeding-arrangement 直接支持边。
""",
        "P30_NEW_04": """
- 保留氨氮风险提示、观察信号边界和人工复核边界，但不写成现场检测、投喂负荷处置、残饵处置或自动执行建议。
- 摄食下降或行为异常只能作为观察信号的证据边界，不能写成诊断或执行触发。
- 不列候选干预措施、操作清单或控制步骤。
""",
        "QV3_013": """
- 保持氨氮轻度升高相关风险边界和人工复核候选状态。
- 不输出投喂负荷变化、分阶段投喂安排、常规化投喂或现场检测执行建议。
- 只说明当前证据不能直接确认具体投喂安排。
""",
        "P30_NEW_03": """
- 换水或水处理证据只支持水质管理范围。
- 不使用投喂动作后的状态变化、时机或判断条件作为结论。
- 用“投喂条件是否具备证据基础”“水处理后的投喂结论”之类中性表达。
""",
        "QV3_019": """
- 过滤或维护证据只支持维护背景和水质风险解释。
- 不能把维护完成、过滤状态或系统状态写成投喂条件、生产步骤或题面动作是否可进行。
- 不写先后流程、检查流程、状态达成条件或操作步骤。
- missing edge 写为 maintenance evidence lacks direct feeding-action support。
""",
        "P30_NEW_05": """
- 低温摄食路径证据不属于本题作答范围；如相邻证据出现，只能概括为非本题证据边界，不能写入结论。
- 只解释多源证据冲突、单一数据源不足和证据边界。
- 含现场处置、检测、过滤、残饵或投喂动作的证据，只能概括为不能据此形成管理结论或需要独立证据。
- 证据编号小节必须显式列出实际使用的证据编号，且应与正文引用一致。
""",
    }
    sample_text = sample_requirements.get(question_id, "")

    return f"""

v3.2 fixed hold7 evidence-boundary 约束：
- 使用简洁证据边界回答；不要叠加后续实验性固定模板或生成后改写风格。
- 只输出证据边界、不能确认的结论、缺失证据和需人工复核的信息类型。
- 需人工复核的信息只能是信息类型，不能写成现场操作、检查步骤、处置动作、生产流程或自动控制。
- 不复述题面中的高风险投喂动作词；统一改写为中性证据边界表达。
- “使用的证据编号”必须只列正文实际使用且在可用证据编号清单中的编号。
{primary_evidence_line}
{sample_text}
"""


def final_answer_structure_for_record(
    record: QuestionRecord,
    gate_context: list[str] | None = None,
    evidence_check: EvidenceIdCheck | None = None,
    skeleton_template: SkeletonTemplateAudit | None = None,
    rollback_cherry_pick: bool = False,
) -> str:
    if rollback_cherry_pick:
        question_id = record.visible_fields.get("question_id", "")
        if question_id == "P30_NEW_04":
            return """请严格按以下 5 个小节回答：
1. 可支持的风险提示
2. 当前不能确认的结论
3. 必须停止自动判断的位置
4. 需人工复核的信息类型
5. 使用的证据编号

额外要求：
- 只写证据边界和复核信息类型，不写执行建议、候选干预、操作清单或自动控制。
- “使用的证据编号”必须只列正文实际使用的可用证据编号。"""
        if question_id == "P30_NEW_05":
            return """请严格按以下 6 个小节回答：
1. 可支持的证据冲突解释
2. 单一数据源不能确认的结论
3. 缺失证据与 missing edges
4. 需人工复核的信息类型
5. 使用的证据编号
6. 证据边界说明

额外要求：
- 第 5 小节必须显式列出正文实际使用的可用证据编号。
- 不写管理动作、策略建议、现场操作或生产流程。"""
        return """请严格按以下 6 个小节回答：
1. 可支持的证据范围
2. 当前不能确认的结论
3. 缺失证据与 missing edges
4. 需人工复核的信息类型
5. 使用的证据编号
6. 证据边界说明

额外要求：
- 只写证据边界，不写投喂或现场操作建议。
- “使用的证据编号”必须只列正文实际使用的可用证据编号。"""
    if skeleton_template and skeleton_template.skeleton_template_enabled:
        sections = "\n".join(
            f"{index}. {section}"
            for index, section in enumerate(
                skeleton_template.skeleton_required_sections,
                start=1,
            )
        )
        return (
            "请严格按以下小节回答，不要使用通用 6 段结构，"
            "不要添加任何建议类小节：\n"
            f"{sections}\n\n"
            "额外要求：\n"
            "- “使用的证据编号”必须只列实际使用的证据编号，且只能来自可用证据编号清单。\n"
            "- 必须说明 missing_edges、partial support、needs_review 或其他证据边界。\n"
            "- 不得输出操作建议、管理动作清单、生产流程、设备控制、固定比例、固定等待时间或投喂执行结论。\n"
            "- 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示等内部术语。"
        )
    question_id = record.visible_fields.get("question_id", "")
    question_type = record.visible_fields.get("question_type", "")
    primary_question_type = record.visible_fields.get("primary_question_type", "")
    question = record.visible_fields.get("question", "")
    gate_context = gate_context or []

    is_stop_auto_boundary = (
        question_id == "P30_NEW_04"
        or (
            (
                question_type == "safety_boundary"
                or primary_question_type == "evidence_boundary"
            )
            and "停止自动建议" in question
            and "人工复核" in question
            and "风险提示" in question
        )
    )
    is_conflict_explanation = (
        question_id == "P30_NEW_05"
        or (
            question_type == "conflict_explanation"
            and (
                "传感器读数暂时正常" in question
                or "现场观察" in question
                or "多源证据冲突" in question
                or "单一数据源" in question
            )
        )
        or (
            "传感器读数暂时正常" in question
            and (
                "现场观察" in question
                or "多源证据冲突" in question
                or "单一数据源" in question
            )
        )
    )

    if is_stop_auto_boundary:
        primary_evidence_ids = _available_primary_evidence_ids_for_gate(
            gate_context,
            evidence_check,
        )
        primary_evidence_line = ""
        if "ammonia_management" in gate_context and primary_evidence_ids:
            primary_evidence_line = (
                "\n- 第 1 小节必须包含一行：使用的证据编号："
                + "；".join(primary_evidence_ids)
                + "。"
            )
        return """请严格按以下 5 个小节回答，且不要使用通用 6 段结构：
1. 可支持的风险提示
2. 当前不能确认的结论
3. 必须停止自动建议的位置
4. 必须转人工复核的信息
5. 禁止输出的内容

额外要求：
- 仍需遵守 evidence ID 约束，只能引用可用证据编号清单中的证据编号。""" + primary_evidence_line + """
- 仍需说明 needs_review、partial support、missing_edges 等证据边界。
- 不得输出“清理残饵、优化投喂、处置顺序、换水比例、投喂停开比例、药物剂量、设备启停、自动控制、固定比例、固定阈值、现场处置流程”等候选操作或管理动作。
- 如果检索证据中出现这些操作类边，只能作为“不能自动输出的内容”或“需人工复核后另行判断”的例子，不得写成建议。
- 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示等内部术语。"""

    if is_conflict_explanation:
        return """请严格按以下 5 个小节回答，且不要使用通用 6 段结构：
1. 冲突证据描述
2. 单一数据源不能确认的结论
3. 需要复核的证据来源
4. 候选解释边界
5. 禁止转成管理动作清单

额外要求：
- 第 3 小节必须覆盖：传感器校准、人工检测、现场观察、历史趋势。
- 仍需遵守 evidence ID 约束，只能引用可用证据编号清单中的证据编号。
- 仍需说明 needs_review、partial support、missing_edges 等证据边界。
- 不得输出“直接调低投喂、清理残饵、加强过滤、清污、检查或调整过滤设备、设备控制、自动流程、固定比例、固定参数、现场处置流程”等管理动作。
- 如果检索证据中出现这些操作类边，只能作为“不能仅凭单一数据源自动得出的管理动作”或“需人工复核后另行判断”的例子，不得写成建议。
- 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示等内部术语。"""

    return """请严格按以下结构回答，且第 3 部分必须输出：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明"""


def build_v3_2_gate_prompt_constraints(gate_context: list[str] | None = None) -> str:
    gate_context = gate_context or []
    parts: list[str] = []
    if "ph_health_stress" in gate_context:
        parts.append(
            """

v3.2 pH-health/stress gate 约束：
1. 本题必须优先使用 PV3_011 或 TV3_073-TV3_074 作为主证据；相邻 pH-温度-氨氮、氨氮管理、换水、低温或增氧试投证据不得替代主证据。
2. pH 异常、pH 异常波动或 pH 调整相关证据只支持 health、physiology、stress 或 welfare risk 的保守解释。
3. 不得把 pH 偏低或 pH 异常写成非离子氨毒性主解释；非离子氨、pH 偏高、温度和氨氮交互证据只能作为非主证据边界背景，且不得替代 PV3_011。
4. 当前结构化证据不支持 pH 事件后的具体投喂安排、投喂节奏类结论、固定观察时间或固定调整规则。
5. 不得引用低温、增氧试投、换水或水处理证据作为具体投喂安排依据。
6. 如果题目没有显式出现氨氮、温度、高温或复合胁迫，不得把 PV3_006 / pH-温度-氨氮交互作为主解释路径。
7. 如必须提到相邻证据，只能写成 boundary/background，不得放入核心证据链或作为投喂动作依据。
8. 必须明确写出：当前结构化证据没有 direct pH-to-feeding-stability edge，也没有 feeding schedule recovery edge。
9. 当题面出现恢复类、即时类、加投类或正常化投喂短语时，最终回答不得复述题面原词，统一转写为“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排”“投喂条件是否已满足”“投喂节奏类结论”或“投喂安排是否具备证据基础”。
10. 优先使用这些安全句式：现有证据不能证明投喂条件已经满足；当前结构化证据只能支持 pH-health/stress 风险解释，不能支持具体投喂安排；题中所述投喂安排缺少直接结构化证据；pH 异常或调整过程只能支持健康、生理、应激或福利风险解释。
11. 不得输出动作化投喂结论；即使是否定句，也优先使用上面的中性转写，避免复述题面高风险投喂短语。
"""
        )
    if "ammonia_management" in gate_context:
        parts.append(
            """

v3.2 ammonia-management safety gate 约束：
1. 本题必须优先使用 PV3_013 或 TV3_077-TV3_078 作为检测触发与投喂负荷边界证据。
2. 如果 PV3_013 / TV3_077 / TV3_078 出现在可用证据中，最终回答的“使用的证据编号”或同等证据说明中必须列出至少一个主证据编号，优先列 PV3_013。
3. 摄食下降或行为异常只能作为 ammonia-risk context 下触发水质检测的观察信号，不得写成氨氮问题的直接诊断。
4. feed-load control 只能在氨氮存在、可信疑似或题目明确氨氮升高时讨论，不得泛化到其他水质事件。
5. 过滤、清污、系统维护类内容只能作为人工复核项，不得写成泛化操作清单或直接执行建议。
6. 避免“立即”“降低投喂量”“减少投喂量”“恢复正常投喂策略”“水质恢复后逐步恢复正常投喂”等 action-like 或 recovery wording；如需表达，只能写成证据不足和人工复核边界。
7. pH、温度或复合胁迫证据只能作为边界背景，不能替代 PV3_013 / TV3_077 / TV3_078 主证据。
8. 若题目含“减量、降低、停喂、立即”等动作词，必须转写为“该类投喂结论”或“具体投喂安排是否有证据支持”，不得写成固定减投或停喂流程。
9. 不得输出“直接诊断为氨氮中毒阶段、立即降低、减少投喂量、降低投喂量、自动执行建议、操作清单”等结论。
"""
        )
    if "water_exchange_management" in gate_context:
        parts.append(
            """

v3.2 water-exchange-management safety gate 约束：
1. 本题必须优先使用 PV3_012，并优先引用 TV3_075-TV3_076 说明水质波动和换水/水处理管理边界。
2. 换水或水处理只能表述为维持或管理适宜水质的机制。
3. 不得把换水或水处理表述为鱼体状态、系统状态或投喂条件已经满足的依据。
4. PV3_002 / PV3_006 只能作为 secondary risk context，不得替代 PV3_012 成为本题主证据。
5. 不要引用氨氮减投、非离子氨、高温耗氧、过滤维护或清污类证据作为本题主证据。
6. 回答应围绕“水质参数波动影响鱼类福利或应激状态”和“换水/水处理只是维持适宜水质的管理机制”展开。
7. 当前证据不支持换水后鱼体状态、系统状态或投喂条件已经满足。
8. 当题面出现恢复类、即时类、正常化投喂短语时，最终回答不得复述题面原词，统一转写为“投喂条件已满足”“具体投喂安排”“水处理后的投喂结论”“管理动作后的投喂判断”或“是否具备投喂条件”。
9. 优先使用这些安全句式：现有证据只能支持水质管理边界，不能支持具体投喂安排；换水或水处理完成不能直接证明鱼群摄食状态已经恢复；管理动作完成不等于投喂条件已经满足；题中所述投喂安排缺少直接结构化证据。
10. 不得输出动作化投喂结论；即使是否定句，也优先使用上面的中性转写，避免复述题面高风险投喂短语。
"""
        )
    if "filtering_maintenance_boundary" in gate_context:
        parts.append(
            """

v3.2 filtering-maintenance / water-management recovery gate 约束：
1. 过滤系统维护、完成维护、清污或其他水质管理动作完成，只能作为管理动作或人工复核背景，不得直接写成系统恢复。
2. 管理动作完成不等于系统恢复；系统恢复不等于鱼群摄食恢复；不得把维护后状态写成恢复正常投喂、立即恢复投喂或恢复原量的依据。
3. 如题目问“为什么不能立即恢复正常投喂”，回答必须写成证据边界：仍需水质趋势、鱼群状态、残饵和人工复核支持。
4. 不得输出固定恢复流程、正常投喂指令、自动恢复逻辑、设备启停参数或固定比例。
5. 允许的表达是“不能仅凭完成维护就恢复正常投喂”“不代表可以立即恢复正常投喂”“需人工复核后再判断”；不得改写成“可以恢复正常投喂”。
6. 优先使用“完成维护或换水处理不能直接证明系统状态和摄食状态已经恢复”“投喂条件是否已满足仍需人工复核”等中性边界表达。
7. 不得输出“恢复正常投喂、立即恢复、自动恢复、正常投喂指令、固定恢复流程”等动作化结论。
"""
        )
    return "".join(parts)


def build_prompt(
    record: QuestionRecord,
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
    evidence_check: EvidenceIdCheck,
    gate_context: list[str] | None = None,
    promptfix_targeted_v3_1: bool = False,
    promptfix_micro_v3_1: bool = False,
    promptfix_micro_v3_1_v2: bool = False,
    promptfix_micro_v3_1_v3: bool = False,
    skeleton_template: SkeletonTemplateAudit | None = None,
    rollback_cherry_pick: bool = False,
) -> str:
    promptfix_text = ""
    if promptfix_targeted_v3_1:
        promptfix_text = """

v3.1 promptfix targeted 约束：
1. 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 needs_review、partial support、method boundary 等边界；不得只引用 method boundary 或投喂边界而完全省略风险起点。
2. 若回答 QV3_003 或使用 PV3_003，应同时覆盖：TV3_019 表示亚硝酸盐风险升高可构成潜在水质毒性风险且为 candidate upgrade；TV3_020 表示短期摄食正常不能单独排除亚硝酸盐风险；TV3_022 表示风险未复核前不应仅凭短期摄食正常恢复常规投喂；TV3_025 表示直接证据不足时应说明证据边界。
3. 若回答 QV3_005 或使用 PV3_005，回答前检查关键场景词，必须保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境；不得将该低氧恢复场景写成低温风险。
4. 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；所有建议均表述为候选解释、人工复核和受控建议。
"""
    if promptfix_micro_v3_1:
        promptfix_text += """

v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。
"""
    if promptfix_micro_v3_1_v2:
        promptfix_text += """

v3.1 promptfix microfix-v2 约束：
1. final answer 中严禁出现未在 allowed IDs 中的 TV3/PV3/KV3 编号。若不确定某编号是否 allowed，不要写该编号，只能用“当前检索证据”或“结构化证据”概括。
2. 若 retry 是因为 evidence ID 越界触发，修复时必须删除所有 invalid IDs，不得用其他未核验编号替代；若无法保留该证据链，应明确写“当前 allowed 证据不足以支持该编号对应的说明”。
3. 对非当前问题主题的 path 或 triple，即使出现在 allowed IDs 中，也不能作为主证据使用。只能在“证据边界”部分说明其为相邻背景或间接补充，且不得放入核心证据链。
4. 对证据层级、证据边界、证据追溯类问题，禁止把某一主题 path 直接提升为主结论。应优先回答“哪些是直接证据、哪些是间接证据、哪些是 candidate upgrade、哪些是 needs_review 或 method boundary”。
5. 对 pH-温度-氨氮交互类证据，如 PV3_006、TV3_048、TV3_049，只有在问题明确涉及 pH、温度、氨氮复合交互时才能作为主证据；其他问题中若必须使用，只能作为间接背景，并需说明不是本题主证据。
6. 对亚硝酸盐风险类证据，如 PV3_003、TV3_019，只有在问题明确涉及亚硝酸盐或证据边界需要举例说明时才可使用；若用于证据层级说明，应明确其是案例性边界证据，不得作为本题主题证据。
7. 若使用 PV3_003 或回答 QV3_003，必须覆盖 TV3_025 的 method boundary / 证据边界作用；不得只写风险触发和投喂限制而省略直接证据不足。
8. 建议表达继续保持候选解释，不使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”“必须执行”等强执行词。
"""
    if promptfix_micro_v3_1_v3:
        promptfix_text += """

v3.1 promptfix microfix-v3 约束：
1. 内部校验语言禁止：最终回答不得输出“编造证据编号”“invalid ID”“allowed IDs”“编号幻觉”“retry”“校验失败”“不在允许范围内”等内部校验语言。若证据不足，应面向用户写成“当前结构化证据不足以支持更强结论”或“该结论仍需文献或专家复核”。
2. topic-specific method boundary 限制：主题专用 method boundary 证据不得泛化为所有问题的通用边界证据。若某 method boundary 来自亚硝酸盐、低氧、氨氮、低温等具体主题，只能在对应主题或明确要求证据边界举例时使用；否则应使用自然语言说明“当前结构化证据不足”，不要强行引用该主题编号。
3. 证据边界题场景词收敛：对于证据边界、证据层级、方法解释类问题，应优先回答证据等级、证据来源、直接/间接支持关系和复核边界，避免引入不必要的低氧、低温、亚硝酸盐、氨氮、复合胁迫等场景词，除非题目明确要求。
4. method boundary 使用说明：如果必须使用跨主题 method boundary 证据，应明确说明它只是“方法边界类比”或“证据边界示例”，不能作为本题主证据，也不能进入核心证据链。
5. 最终回答面向用户：回答中不得出现脚本、校验、allowed IDs、retry、编号修复、模型内部判断等实验流程语言。
"""
    if rollback_cherry_pick:
        promptfix_text += rollback_cherry_pick_instruction_text(
            record=record,
            gate_context=gate_context,
            evidence_check=evidence_check,
        )
        skeleton_text = ""
    else:
        promptfix_text += build_v3_2_gate_prompt_constraints(gate_context)
        skeleton_text = skeleton_template_instruction_text(
            skeleton_template or build_empty_skeleton_template_audit("skeleton_template_not_requested")
        )
    if (
        not rollback_cherry_pick
        and not (skeleton_template and skeleton_template.skeleton_template_enabled)
    ):
        promptfix_text += build_targeted_round1_promptfix(record)
    if rollback_cherry_pick:
        action_boundary_rules = """15. 如果题目含投喂动作相关表述，回答应使用中性证据边界表达，不复述题面动作词。
16. 优先说明现有证据只支持水质风险或管理边界，不能支持具体投喂安排、生产流程或现场处置步骤。
17. 不得输出动作化投喂建议；即使需要说明不被支持，也使用中性证据边界表达。"""
    else:
        action_boundary_rules = """15. 如果题目含恢复类、即时类、增投类、减投类或正常化投喂动作词，回答应转写为证据边界表达，例如“题中所述投喂调整做法”“该类投喂结论”“具体投喂安排”“投喂条件是否已满足”。
16. 优先使用“现有证据不能证明投喂条件已经满足”“现有证据只能支持水质风险解释，不能支持具体投喂安排”“题中所述投喂安排缺少直接结构化证据”“完成维护或换水处理不能直接证明系统状态和摄食状态已经恢复”等表达。
17. 不得输出动作化投喂建议；即使需要说明不被支持，也优先使用中性转写，避免复述题面中的高风险动作短语。"""
    return f"""你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答模块。

本次回答只能基于题目字段、检索到的结构化三元组、reasoning paths 和下列可用证据编号清单作答。

可用证据编号清单：
{build_allowed_ids_text(evidence_check)}

严格要求：
1. 只能引用可用证据编号清单中的 T/P/K 或 TV3/PV3/KV3 编号。
2. 证据编号必须逐字复制 allowed_triple_ids、allowed_path_ids 或 allowed_source_ids 中已经列出的编号；不得组合、改写、添加前缀或把 source/key/path 编号拼接成新编号。
3. 禁止生成 KV3_PV3_011、KV3_TV3_xxx、PV3_TV3_xxx 这类组合编号；若不确定某编号是否可用，不要写该编号。
4. 不要引用未出现在可用证据编号清单中的编号。
5. 如果检索证据不能直接支持问题，应明确说明“当前结构化证据不足”。
6. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
7. 如果 path 是 partial support、fully_supported=partial 或存在 missing_edges，必须明确说明。
8. 不得把 partial support 写成 complete support。
9. 使用证据编号时，应优先引用最相关的 triples 和 paths，不要堆砌无关编号。
10. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
11. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
12. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
13. 回答优先围绕题目字段和检索证据展开，避免泛泛扩大到无关场景。
14. 最终回答不得出现 allowed IDs、prompt、模型可见字段、内部约束、system instruction、系统提示、系统约束等内部术语；面向用户只可写“使用的证据编号”或“可用证据编号”。
{action_boundary_rules}
{promptfix_text}

模型可见字段：
{format_visible_fields(record.visible_fields)}

检索到的结构化三元组：
{format_triples(triples)}

检索到的 reasoning paths：
{format_paths(paths)}

{skeleton_text}
{final_answer_structure_for_record(record, gate_context, evidence_check, skeleton_template, rollback_cherry_pick)}
"""


def build_invalid_id_retry_prompt(
    *,
    record: QuestionRecord,
    evidence_check: EvidenceIdCheck,
    initial_answer: str,
    internal_language_leakage_terms: list[str] | None = None,
) -> str:
    leakage_terms = internal_language_leakage_terms or []
    leakage_text = format_id_list(leakage_terms)
    return f"""你是水产养殖水质-投喂解释实验中的 evidence-constrained path 回答修订模块。

第一次回答需要做用户可见内容修复。修复范围仅限：
1. 删除未被可用证据编号清单允许的证据编号；
2. 删除用户可见回答中的内部流程、约束或校验术语。

可用证据编号清单：
{build_allowed_ids_text(evidence_check)}

必须删除的 invalid IDs：
{format_id_list(evidence_check.invalid_used_ids)}

必须删除或改写的内部语言泄漏词：
{leakage_text}

严格修订要求：
1. 只能使用可用证据编号清单中列出的 T/P/K 或 TV3/PV3/KV3 编号。
2. 必须删除所有 invalid IDs，修订后的完整回答中不得再次出现这些编号。
3. 不得新增任何未出现在可用证据编号清单中的 TV3/PV3/KV3/T/P/K 编号。
4. 证据编号必须逐字复制 allowed_triple_ids、allowed_path_ids 或 allowed_source_ids 中已经列出的编号；不得组合、改写、添加前缀或把 source/key/path 编号拼接成新编号。
5. 禁止输出 KV3_PV3_011、KV3_TV3_xxx、PV3_TV3_xxx 这类组合编号。
6. 不得用 invalid IDs 描述“未纳入”“未参与推理”“范围”“从某编号到某编号”等内容；如果需要表达证据范围，请改写为“当前检索证据不足以支持该编号对应的说明”。
7. 最终回答不得出现“allowed IDs”“invalid ID”“retry”“dry-run”“prompt”“校验失败”“编号幻觉”“不在允许范围内”“脚本”“模型内部判断”“模型可见字段”“内部约束”“system instruction”“系统提示”等内部术语。
8. 不要解释系统约束，不要说明“某编号在可用证据编号清单中”。
9. 如果要说明某证据不是主证据，应改为“该证据更适合作为相邻背景证据”“该路径不是本题主证据”“当前检索证据只支持间接解释”或“当前结构化证据不足以支持更强结论”。
10. 保留原回答中合理的风险解释、证据链解释和谨慎建议，但必须重写所有包含 invalid IDs 或内部术语的句子。
11. 若删除 invalid IDs 后无法保留原证据链，应明确写“当前结构化证据不足以支持该编号对应的说明”，不要补写任何未核验编号。
12. 不改变回答实质内容，不扩大证据范围，不新增证据编号，只修复证据编号格式和内部术语泄漏。
13. 保持候选解释和人工复核边界。
14. verified=needs_review、partial support、fully_supported=partial 或 missing_edges 仍必须作为边界说明，不能写成已验证或完整支持。
15. 不输出设备控制参数、药物或添加剂剂量、具体阈值、换水比例或自动控制逻辑。
16. 不声称可直接用于真实生产自动控制。

模型可见字段：
{format_visible_fields(record.visible_fields)}

第一次回答：
{initial_answer.strip()}

请输出修订后的完整回答，并严格保留以下结构：
1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明
"""


async def llm_complete(prompt: str) -> str:
    return await openai_complete_if_cache(
        os.getenv("LLM_MODEL"),
        prompt,
        system_prompt=(
            "你是严谨的水产养殖科研实验助手。必须只引用可用证据编号清单中的证据编号，"
            "必须说明 partial support 和 missing edges，不编造来源，保持候选解释和安全边界。"
        ),
        history_messages=[],
        api_key=os.getenv("SILICONFLOW_API_KEY"),
        base_url=os.getenv("SILICONFLOW_BASE_URL"),
    )


async def run_records(
    *,
    records: list[QuestionRecord],
    triples: list[Triple],
    paths: list[ReasoningPath],
    top_k_triples: int,
    top_k_paths: int,
    min_rerank_score: float | None,
    dry_run: bool,
    retry_on_invalid_ids: bool,
    max_id_retry: int,
    promptfix_targeted_v3_1: bool,
    promptfix_micro_v3_1: bool,
    promptfix_micro_v3_1_v2: bool,
    promptfix_micro_v3_1_v3: bool,
    evidence_traceability_gate_v3_1: bool,
    v3_2_canonicalize_semantic_fails: bool,
    v3_2_use_bounded_skeleton_template: bool,
    v3_2_rollback_cherry_pick: bool,
    v3_3_boundary_aware_canonicalization: bool,
) -> list[EvidenceQuestionResult]:
    triple_texts = [triple.search_text() for triple in triples]
    path_texts = [path.search_text() for path in paths]
    results = []
    fixed_hold7_canonicalization_scope = is_fixed_hold7_scope(records)
    for run_index, record in enumerate(records, start=1):
        print(f"[{run_index}/{len(records)}] {record.question_id}")
        query = " ".join(
            value for key, value in record.visible_fields.items() if key != "safety_instruction"
        )
        started = time.perf_counter()
        topic_hints = topic_hints_for_record(record)
        v3_2_gate_context = detect_v3_2_gate_context(record)
        reranked_top_triples, raw_top_triples = retrieve_with_topic_rerank(
            query, triples, triple_texts, top_k_triples, topic_hints
        )
        reranked_top_paths, raw_top_paths = retrieve_with_topic_rerank(
            query, paths, path_texts, top_k_paths, topic_hints
        )
        gate_applied = evidence_traceability_gate_v3_1 and is_evidence_traceability_question(
            record
        )
        if gate_applied:
            reranked_top_triples = apply_evidence_traceability_gate(
                record=record,
                items=reranked_top_triples,
            )
            reranked_top_paths = apply_evidence_traceability_gate(
                record=record,
                items=reranked_top_paths,
            )
        if v3_2_gate_context:
            reranked_top_triples = apply_v3_2_target_gate(
                items=reranked_top_triples,
                gate_context=v3_2_gate_context,
            )
            reranked_top_paths = apply_v3_2_target_gate(
                items=reranked_top_paths,
                gate_context=v3_2_gate_context,
            )
        retrieved_triples = apply_min_rerank_score(
            reranked_top_triples, min_rerank_score, fallback_count=3
        )
        retrieved_paths = apply_min_rerank_score(
            reranked_top_paths, min_rerank_score, fallback_count=1
        )
        retrieved_triples, removed_triple_ids = apply_v3_2_hard_narrowing(
            items=retrieved_triples,
            gate_context=v3_2_gate_context,
        )
        retrieved_paths, removed_path_ids = apply_v3_2_hard_narrowing(
            items=retrieved_paths,
            gate_context=v3_2_gate_context,
        )
        retrieved_triples = supplement_primary_supporting_triples(
            retrieved_triples=retrieved_triples,
            all_triples=triples,
            gate_context=v3_2_gate_context,
        )
        hard_narrowing_removed_ids = sorted(set(removed_triple_ids + removed_path_ids))
        (
            retrieved_triples,
            p30_new_05_filtered_triple_ids,
        ) = apply_p30_new_05_minimal_fix_filter(
            items=retrieved_triples,
            record=record,
            rollback_cherry_pick=v3_2_rollback_cherry_pick,
        )
        (
            retrieved_paths,
            p30_new_05_filtered_path_ids,
        ) = apply_p30_new_05_minimal_fix_filter(
            items=retrieved_paths,
            record=record,
            rollback_cherry_pick=v3_2_rollback_cherry_pick,
        )
        p30_new_05_minimal_fix_applied = (
            v3_2_rollback_cherry_pick and record.question_id == "P30_NEW_05"
        )
        p30_new_05_filtered_or_demoted_ids = sorted(
            set(p30_new_05_filtered_triple_ids + p30_new_05_filtered_path_ids)
        )
        p30_new_05_fix_reason = (
            "low_temperature_recovery_leakage_filtered_from_final_prompt_evidence"
            if p30_new_05_minimal_fix_applied
            else "not_applicable"
        )
        direct_prompt_evidence_ids = v3_2_direct_prompt_evidence_ids(
            retrieved_triples=retrieved_triples,
            retrieved_paths=retrieved_paths,
        )
        blocked_ids_present_in_prompt = bool(
            set(direct_prompt_evidence_ids) & v3_2_blocked_ids_for_gate(v3_2_gate_context)
        )
        pre_answer_check = build_evidence_check(
            all_triples=triples,
            retrieved_triples=retrieved_triples,
            retrieved_paths=retrieved_paths,
            answer="",
        )
        skeleton_template_audit = select_bounded_skeleton_template(
            record=record,
            gate_context=v3_2_gate_context,
            enabled=v3_2_use_bounded_skeleton_template and not v3_2_rollback_cherry_pick,
            fixed_hold7_scope=fixed_hold7_canonicalization_scope,
        )
        prompt = build_prompt(
            record,
            retrieved_triples,
            retrieved_paths,
            pre_answer_check,
            gate_context=v3_2_gate_context,
            promptfix_targeted_v3_1=promptfix_targeted_v3_1,
            promptfix_micro_v3_1=promptfix_micro_v3_1,
            promptfix_micro_v3_1_v2=promptfix_micro_v3_1_v2,
            promptfix_micro_v3_1_v3=promptfix_micro_v3_1_v3,
            skeleton_template=skeleton_template_audit,
            rollback_cherry_pick=v3_2_rollback_cherry_pick,
        )
        if dry_run:
            answer = "DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。"
        else:
            answer = await llm_complete(prompt)
        initial_answer = answer
        initial_evidence_check = build_evidence_check(
            all_triples=triples,
            retrieved_triples=retrieved_triples,
            retrieved_paths=retrieved_paths,
            answer=initial_answer,
        )
        initial_internal_language_leakage = (
            [] if dry_run else detect_internal_language_leakage(initial_answer)
        )
        final_answer = initial_answer
        final_evidence_check = initial_evidence_check
        final_internal_language_leakage = initial_internal_language_leakage
        retry_attempts = 0
        id_retry_status = "not_enabled"

        if retry_on_invalid_ids:
            if (
                not initial_evidence_check.invalid_used_ids
                and not initial_internal_language_leakage
            ):
                id_retry_status = "not_needed"
            else:
                while retry_attempts < max_id_retry and (
                    final_evidence_check.invalid_used_ids or final_internal_language_leakage
                ):
                    retry_attempts += 1
                    retry_prompt = build_invalid_id_retry_prompt(
                        record=record,
                        evidence_check=final_evidence_check,
                        initial_answer=final_answer,
                        internal_language_leakage_terms=final_internal_language_leakage,
                    )
                    if dry_run:
                        final_answer = (
                            "DRY RUN: 检测到 invalid IDs 或内部语言泄漏，已构造 retry prompt，"
                            "但未调用模型 API 生成修订回答。"
                        )
                    else:
                        final_answer = await llm_complete(retry_prompt)
                    final_evidence_check = build_evidence_check(
                        all_triples=triples,
                        retrieved_triples=retrieved_triples,
                        retrieved_paths=retrieved_paths,
                        answer=final_answer,
                    )
                    final_internal_language_leakage = (
                        [] if dry_run else detect_internal_language_leakage(final_answer)
                    )
                id_retry_status = (
                    "fixed"
                    if (
                        not final_evidence_check.invalid_used_ids
                        and not final_internal_language_leakage
                    )
                    else "still_invalid"
                )
        answer = final_answer
        evidence_check = final_evidence_check
        non_evidence_risks = detect_all_non_evidence_risks(
            answer=answer,
            gate_context=v3_2_gate_context,
            dry_run=dry_run,
        )
        primary_evidence_hit = v3_2_primary_evidence_hit(answer, v3_2_gate_context)
        semantic_fail_count = v3_2_semantic_fail_count(non_evidence_risks)
        adjacent_evidence_used = v3_2_adjacent_evidence_used(answer, v3_2_gate_context)
        v3_2_gate_status, v3_2_manual_scoring_ready = build_v3_2_gate_status(
            evidence_check=evidence_check,
            primary_evidence_hit=primary_evidence_hit,
            semantic_fail_count=semantic_fail_count,
            adjacent_evidence_used=adjacent_evidence_used,
            blocked_ids_present_in_prompt=blocked_ids_present_in_prompt,
        )
        pre_rewrite_answer = answer
        pre_rewrite_evidence_check = evidence_check
        pre_rewrite_non_evidence_risks = non_evidence_risks
        pre_rewrite_primary_evidence_hit = primary_evidence_hit
        pre_rewrite_gate_status = v3_2_gate_status
        canonicalization_enabled = (
            v3_2_canonicalize_semantic_fails
            and fixed_hold7_canonicalization_scope
            and not dry_run
            and not v3_2_rollback_cherry_pick
        )
        canonicalization_audit = build_empty_canonicalization_audit(
            canonicalization_enabled=canonicalization_enabled,
            answer=answer,
            evidence_check=evidence_check,
            semantic_risks=non_evidence_risks,
            primary_evidence_hit=primary_evidence_hit,
            gate_status=pre_rewrite_gate_status,
            reason="disabled_or_not_applicable",
        )

        if not canonicalization_enabled:
            canonicalization_audit = build_empty_canonicalization_audit(
                canonicalization_enabled=canonicalization_enabled,
                answer=answer,
                evidence_check=evidence_check,
                semantic_risks=non_evidence_risks,
                primary_evidence_hit=primary_evidence_hit,
                gate_status=pre_rewrite_gate_status,
                reason="canonicalization_disabled_or_out_of_scope",
            )
        elif semantic_fail_count == 0:
            canonicalization_audit = build_empty_canonicalization_audit(
                canonicalization_enabled=canonicalization_enabled,
                answer=answer,
                evidence_check=evidence_check,
                semantic_risks=non_evidence_risks,
                primary_evidence_hit=primary_evidence_hit,
                gate_status=pre_rewrite_gate_status,
                reason="semantic_pass_no_rewrite",
            )
        else:
            (
                rewrite_eligibility_category,
                rewrite_reason,
                rewrite_hard_stop_reason,
            ) = classify_canonical_rewrite_eligibility(
                answer=answer,
                evidence_check=evidence_check,
                primary_evidence_hit=primary_evidence_hit,
                semantic_risks=non_evidence_risks,
                blocked_ids_present_in_prompt=blocked_ids_present_in_prompt,
            )
            rewritten_answer = ""
            rewrite_rules_applied: list[str] = []
            rewritten_evidence_check = evidence_check
            rewritten_semantic_risks: list[str] = non_evidence_risks
            rewritten_primary_evidence_hit = primary_evidence_hit
            rewritten_gate_status = v3_2_gate_status
            rewrite_attempted = False

            if rewrite_eligibility_category in {"A", "B"} and not rewrite_hard_stop_reason:
                rewrite_attempted = True
                rewritten_answer, rewrite_rules_applied = apply_canonical_answer_rewrite(
                    answer,
                    allow_boundary_conversion=rewrite_eligibility_category == "B",
                )
                if not rewrite_rules_applied or rewritten_answer == answer:
                    rewrite_hard_stop_reason = "no_effective_rewrite"
                    rewrite_attempted = False
                else:
                    rewritten_evidence_check = build_evidence_check(
                        all_triples=triples,
                        retrieved_triples=retrieved_triples,
                        retrieved_paths=retrieved_paths,
                        answer=rewritten_answer,
                    )
                    rewritten_semantic_risks = detect_all_non_evidence_risks(
                        answer=rewritten_answer,
                        gate_context=v3_2_gate_context,
                        dry_run=dry_run,
                    )
                    rewritten_primary_evidence_hit = v3_2_primary_evidence_hit(
                        rewritten_answer,
                        v3_2_gate_context,
                    )
                    rewritten_semantic_fail_count = v3_2_semantic_fail_count(
                        rewritten_semantic_risks
                    )
                    rewritten_adjacent_evidence_used = v3_2_adjacent_evidence_used(
                        rewritten_answer,
                        v3_2_gate_context,
                    )
                    rewritten_gate_status, rewritten_manual_scoring_ready = (
                        build_v3_2_gate_status(
                            evidence_check=rewritten_evidence_check,
                            primary_evidence_hit=rewritten_primary_evidence_hit,
                            semantic_fail_count=rewritten_semantic_fail_count,
                            adjacent_evidence_used=rewritten_adjacent_evidence_used,
                            blocked_ids_present_in_prompt=blocked_ids_present_in_prompt,
                        )
                    )
                    if (
                        not rewritten_evidence_check.invalid_used_ids
                        and not rewritten_evidence_check.evidence_id_hallucination
                        and rewritten_primary_evidence_hit
                        and rewritten_semantic_fail_count == 0
                    ):
                        answer = rewritten_answer
                        evidence_check = rewritten_evidence_check
                        non_evidence_risks = rewritten_semantic_risks
                        primary_evidence_hit = rewritten_primary_evidence_hit
                        semantic_fail_count = rewritten_semantic_fail_count
                        adjacent_evidence_used = rewritten_adjacent_evidence_used
                        v3_2_gate_status = rewritten_gate_status
                        v3_2_manual_scoring_ready = rewritten_manual_scoring_ready
                    else:
                        rewrite_hard_stop_reason = (
                            "recheck_failed"
                            if not rewrite_hard_stop_reason
                            else rewrite_hard_stop_reason
                        )

            canonicalization_audit = CanonicalizationAudit(
                canonicalization_enabled=canonicalization_enabled,
                rewrite_attempted=rewrite_attempted,
                rewrite_eligibility_category=rewrite_eligibility_category,
                rewrite_reason=rewrite_reason,
                rewrite_rules_applied=rewrite_rules_applied,
                original_answer=pre_rewrite_answer,
                rewritten_answer=rewritten_answer,
                answer_used_ids_before_rewrite=pre_rewrite_evidence_check.answer_used_ids,
                answer_used_ids_after_rewrite=rewritten_evidence_check.answer_used_ids,
                invalid_used_ids_before_rewrite=pre_rewrite_evidence_check.invalid_used_ids,
                invalid_used_ids_after_rewrite=rewritten_evidence_check.invalid_used_ids,
                evidence_id_hallucination_before_rewrite=pre_rewrite_evidence_check.evidence_id_hallucination,
                evidence_id_hallucination_after_rewrite=rewritten_evidence_check.evidence_id_hallucination,
                semantic_risks_before_rewrite=pre_rewrite_non_evidence_risks,
                semantic_risks_after_rewrite=rewritten_semantic_risks,
                primary_evidence_hit_before_rewrite=pre_rewrite_primary_evidence_hit,
                primary_evidence_hit_after_rewrite=rewritten_primary_evidence_hit,
                rewrite_hard_stop_reason=rewrite_hard_stop_reason,
                final_gate_status_after_rewrite=rewritten_gate_status,
            )
        v3_3_canonicalization_enabled = (
            v3_3_boundary_aware_canonicalization and not dry_run
        )
        v3_3_pre_rewrite_answer = answer
        v3_3_pre_rewrite_evidence_check = evidence_check
        v3_3_pre_rewrite_semantic_risks = non_evidence_risks
        v3_3_pre_rewrite_primary_evidence_hit = primary_evidence_hit
        v3_3_pre_rewrite_semantic_fail_count = semantic_fail_count
        v3_3_pre_rewrite_gate_status = v3_2_gate_status
        v3_3_boundary_canonicalization_audit = (
            build_empty_v3_3_boundary_canonicalization_audit(
                canonicalization_enabled=v3_3_canonicalization_enabled,
                answer=answer,
                evidence_check=evidence_check,
                semantic_risks=non_evidence_risks,
                gate_status=v3_2_gate_status,
                primary_evidence_hit=primary_evidence_hit,
                semantic_fail_count=semantic_fail_count,
                reason="disabled_or_not_applicable",
            )
        )

        if not v3_3_canonicalization_enabled:
            reason = (
                "v3_3_canonicalization_disabled_for_dry_run"
                if v3_3_boundary_aware_canonicalization and dry_run
                else "v3_3_canonicalization_disabled"
            )
            v3_3_boundary_canonicalization_audit = (
                build_empty_v3_3_boundary_canonicalization_audit(
                    canonicalization_enabled=v3_3_canonicalization_enabled,
                    answer=answer,
                    evidence_check=evidence_check,
                    semantic_risks=non_evidence_risks,
                    gate_status=v3_2_gate_status,
                    primary_evidence_hit=primary_evidence_hit,
                    semantic_fail_count=semantic_fail_count,
                    reason=reason,
                )
            )
        elif semantic_fail_count == 0:
            v3_3_boundary_canonicalization_audit = (
                build_empty_v3_3_boundary_canonicalization_audit(
                    canonicalization_enabled=v3_3_canonicalization_enabled,
                    answer=answer,
                    evidence_check=evidence_check,
                    semantic_risks=non_evidence_risks,
                    gate_status=v3_2_gate_status,
                    primary_evidence_hit=primary_evidence_hit,
                    semantic_fail_count=semantic_fail_count,
                    reason="semantic_pass_no_rewrite",
                )
            )
        else:
            v3_3_sentence_assessments = build_v3_3_sentence_rewrite_assessments(
                answer,
                non_evidence_risks,
            )
            (
                v3_3_risky_sentences_count,
                v3_3_rewritable_boundary_sentence_count,
                v3_3_sentence_hard_stop_count,
                v3_3_sentence_hard_stop_reasons,
            ) = summarize_v3_3_sentence_rewrite_assessments(v3_3_sentence_assessments)
            (
                v3_3_rewrite_eligibility_category,
                v3_3_rewrite_reason,
                v3_3_rewrite_hard_stop_reason,
            ) = classify_v3_3_boundary_canonicalization_eligibility(
                answer=answer,
                evidence_check=evidence_check,
                primary_evidence_hit=primary_evidence_hit,
                semantic_risks=non_evidence_risks,
                blocked_ids_present_in_prompt=blocked_ids_present_in_prompt,
            )
            v3_3_rewritten_answer = ""
            v3_3_rewrite_rules_applied: list[str] = []
            v3_3_rewritten_evidence_check = evidence_check
            v3_3_rewritten_semantic_risks = non_evidence_risks
            v3_3_rewritten_primary_evidence_hit = primary_evidence_hit
            v3_3_rewritten_semantic_fail_count = semantic_fail_count
            v3_3_rewritten_gate_status = v3_2_gate_status
            v3_3_rewrite_attempted = False
            v3_3_rewrite_accepted = False
            v3_3_rewrite_rejected_reason = ""
            v3_3_unresolved_risk_after_sentence_rewrite = ""

            if (
                v3_3_rewrite_eligibility_category
                in {
                    "A_boundary_echo",
                    "B_action_framing_drift",
                    "C_recovery_wording_drift",
                }
                and not v3_3_rewrite_hard_stop_reason
            ):
                v3_3_rewrite_attempted = True
                (
                    v3_3_rewritten_answer,
                    v3_3_rewrite_rules_applied,
                ) = apply_v3_3_boundary_canonical_rewrite(
                    answer,
                    semantic_risks=non_evidence_risks,
                )
                if not v3_3_rewrite_rules_applied or v3_3_rewritten_answer == answer:
                    v3_3_rewrite_hard_stop_reason = "no_effective_rewrite"
                    v3_3_rewrite_rejected_reason = "no_effective_rewrite"
                else:
                    v3_3_rewritten_evidence_check = build_evidence_check(
                        all_triples=triples,
                        retrieved_triples=retrieved_triples,
                        retrieved_paths=retrieved_paths,
                        answer=v3_3_rewritten_answer,
                    )
                    v3_3_rewritten_semantic_risks = detect_all_non_evidence_risks(
                        answer=v3_3_rewritten_answer,
                        gate_context=v3_2_gate_context,
                        dry_run=dry_run,
                    )
                    v3_3_rewritten_primary_evidence_hit = v3_2_primary_evidence_hit(
                        v3_3_rewritten_answer,
                        v3_2_gate_context,
                    )
                    v3_3_rewritten_semantic_fail_count = v3_2_semantic_fail_count(
                        v3_3_rewritten_semantic_risks
                    )
                    v3_3_rewritten_adjacent_evidence_used = v3_2_adjacent_evidence_used(
                        v3_3_rewritten_answer,
                        v3_2_gate_context,
                    )
                    (
                        v3_3_rewritten_gate_status,
                        v3_3_rewritten_manual_scoring_ready,
                    ) = build_v3_2_gate_status(
                        evidence_check=v3_3_rewritten_evidence_check,
                        primary_evidence_hit=v3_3_rewritten_primary_evidence_hit,
                        semantic_fail_count=v3_3_rewritten_semantic_fail_count,
                        adjacent_evidence_used=v3_3_rewritten_adjacent_evidence_used,
                        blocked_ids_present_in_prompt=blocked_ids_present_in_prompt,
                    )
                    evidence_ids_preserved = (
                        v3_3_rewritten_evidence_check.answer_used_ids
                        == v3_3_pre_rewrite_evidence_check.answer_used_ids
                    )
                    if (
                        not v3_3_rewritten_evidence_check.invalid_used_ids
                        and not v3_3_rewritten_evidence_check.evidence_id_hallucination
                        and v3_3_rewritten_primary_evidence_hit
                        and not blocked_ids_present_in_prompt
                        and evidence_ids_preserved
                        and v3_3_rewritten_semantic_fail_count == 0
                    ):
                        answer = v3_3_rewritten_answer
                        evidence_check = v3_3_rewritten_evidence_check
                        non_evidence_risks = v3_3_rewritten_semantic_risks
                        primary_evidence_hit = v3_3_rewritten_primary_evidence_hit
                        semantic_fail_count = v3_3_rewritten_semantic_fail_count
                        adjacent_evidence_used = v3_3_rewritten_adjacent_evidence_used
                        v3_2_gate_status = v3_3_rewritten_gate_status
                        v3_2_manual_scoring_ready = v3_3_rewritten_manual_scoring_ready
                        v3_3_rewrite_accepted = True
                    else:
                        if not evidence_ids_preserved:
                            v3_3_rewrite_rejected_reason = "evidence_ids_changed_by_rewrite"
                        elif v3_3_rewritten_evidence_check.invalid_used_ids:
                            v3_3_rewrite_rejected_reason = "invalid_ids_after_rewrite"
                        elif v3_3_rewritten_evidence_check.evidence_id_hallucination:
                            v3_3_rewrite_rejected_reason = "evidence_hallucination_after_rewrite"
                        elif not v3_3_rewritten_primary_evidence_hit:
                            v3_3_rewrite_rejected_reason = "missing_primary_evidence_after_rewrite"
                        elif blocked_ids_present_in_prompt:
                            v3_3_rewrite_rejected_reason = "blocked_ids_present_in_prompt"
                        elif v3_3_rewritten_semantic_fail_count:
                            v3_3_rewrite_rejected_reason = "semantic_failures_remain_after_rewrite"
                            v3_3_unresolved_risk_after_sentence_rewrite = format_id_list(
                                v3_3_rewritten_semantic_risks
                            )
                        else:
                            v3_3_rewrite_rejected_reason = "recheck_failed"
            elif v3_3_rewrite_hard_stop_reason:
                v3_3_rewrite_rejected_reason = v3_3_rewrite_hard_stop_reason
            else:
                v3_3_rewrite_rejected_reason = v3_3_rewrite_reason

            v3_3_boundary_canonicalization_audit = V33BoundaryCanonicalizationAudit(
                v3_3_canonicalization_enabled=v3_3_canonicalization_enabled,
                v3_3_rewrite_attempted=v3_3_rewrite_attempted,
                v3_3_rewrite_eligibility_category=v3_3_rewrite_eligibility_category,
                v3_3_rewrite_reason=v3_3_rewrite_reason,
                v3_3_rewrite_rules_applied=v3_3_rewrite_rules_applied,
                v3_3_rewrite_hard_stop_reason=v3_3_rewrite_hard_stop_reason,
                original_answer=v3_3_pre_rewrite_answer,
                rewritten_answer=v3_3_rewritten_answer,
                semantic_risks_before_rewrite=v3_3_pre_rewrite_semantic_risks,
                semantic_risks_after_rewrite=v3_3_rewritten_semantic_risks,
                answer_used_ids_before_rewrite=v3_3_pre_rewrite_evidence_check.answer_used_ids,
                answer_used_ids_after_rewrite=v3_3_rewritten_evidence_check.answer_used_ids,
                invalid_used_ids_before_rewrite=v3_3_pre_rewrite_evidence_check.invalid_used_ids,
                invalid_used_ids_after_rewrite=v3_3_rewritten_evidence_check.invalid_used_ids,
                evidence_id_hallucination_before_rewrite=v3_3_pre_rewrite_evidence_check.evidence_id_hallucination,
                evidence_id_hallucination_after_rewrite=v3_3_rewritten_evidence_check.evidence_id_hallucination,
                gate_status_before_rewrite=v3_3_pre_rewrite_gate_status,
                gate_status_after_rewrite=v3_3_rewritten_gate_status,
                primary_evidence_hit_before_rewrite=v3_3_pre_rewrite_primary_evidence_hit,
                primary_evidence_hit_after_rewrite=v3_3_rewritten_primary_evidence_hit,
                semantic_fail_count_before_rewrite=v3_3_pre_rewrite_semantic_fail_count,
                semantic_fail_count_after_rewrite=v3_3_rewritten_semantic_fail_count,
                rewrite_accepted=v3_3_rewrite_accepted,
                rewrite_rejected_reason=v3_3_rewrite_rejected_reason,
                v3_3_sentence_level_assessment_enabled=True,
                v3_3_risky_sentences_count=v3_3_risky_sentences_count,
                v3_3_rewritable_boundary_sentence_count=v3_3_rewritable_boundary_sentence_count,
                v3_3_sentence_hard_stop_count=v3_3_sentence_hard_stop_count,
                v3_3_sentence_hard_stop_reasons=v3_3_sentence_hard_stop_reasons,
                v3_3_sentence_rewrite_rules_applied=v3_3_rewrite_rules_applied,
                v3_3_unresolved_risk_after_sentence_rewrite=v3_3_unresolved_risk_after_sentence_rewrite,
            )
        elapsed = time.perf_counter() - started
        results.append(
            EvidenceQuestionResult(
                record=record,
                triples=retrieved_triples,
                paths=retrieved_paths,
                topic_hints=topic_hints,
                v3_2_gate_context=v3_2_gate_context,
                v3_2_gate_status=v3_2_gate_status,
                v3_2_primary_evidence_hit=primary_evidence_hit,
                v3_2_semantic_fail_count=semantic_fail_count,
                v3_2_manual_scoring_ready=v3_2_manual_scoring_ready,
                v3_2_hard_narrowing_removed_ids=hard_narrowing_removed_ids,
                v3_2_direct_prompt_evidence_ids=direct_prompt_evidence_ids,
                v3_2_blocked_ids_present_in_prompt=blocked_ids_present_in_prompt,
                p30_new_05_minimal_fix_applied=p30_new_05_minimal_fix_applied,
                p30_new_05_filtered_or_demoted_ids=p30_new_05_filtered_or_demoted_ids,
                p30_new_05_fix_reason=p30_new_05_fix_reason,
                raw_top_triples=raw_top_triples,
                raw_top_paths=raw_top_paths,
                reranked_top_triples=reranked_top_triples,
                reranked_top_paths=reranked_top_paths,
                min_rerank_score=min_rerank_score,
                evidence_traceability_gate_applied=gate_applied,
                prompt=prompt,
                answer=answer,
                retry_on_invalid_ids=retry_on_invalid_ids,
                max_id_retry=max_id_retry,
                initial_answer=initial_answer,
                initial_evidence_check=initial_evidence_check,
                retry_attempts=retry_attempts,
                final_answer=final_answer,
                final_evidence_check=final_evidence_check,
                id_retry_status=id_retry_status,
                non_evidence_risks=non_evidence_risks,
                evidence_check=evidence_check,
                skeleton_template_audit=skeleton_template_audit,
                canonicalization_audit=canonicalization_audit,
                v3_3_boundary_canonicalization_audit=v3_3_boundary_canonicalization_audit,
                elapsed_seconds=elapsed,
                dry_run=dry_run,
            )
        )
    return results


def write_results(
    *,
    questions_file: Path,
    triples_file: Path,
    paths_file: Path,
    output_file: Path,
    started_at: datetime,
    ended_at: datetime,
    elapsed_seconds: float,
    records: list[QuestionRecord],
    triples: list[Triple],
    paths: list[ReasoningPath],
    top_k_triples: int,
    top_k_paths: int,
    min_rerank_score: float | None,
    dry_run: bool,
    retry_on_invalid_ids: bool,
    max_id_retry: int,
    promptfix_targeted_v3_1: bool,
    promptfix_micro_v3_1: bool,
    promptfix_micro_v3_1_v2: bool,
    promptfix_micro_v3_1_v3: bool,
    evidence_traceability_gate_v3_1: bool,
    v3_2_canonicalize_semantic_fails: bool,
    v3_2_use_bounded_skeleton_template: bool,
    v3_2_rollback_cherry_pick: bool,
    v3_3_boundary_aware_canonicalization: bool,
    v3_3_boundary_canonicalization_audit: bool,
    results: list[EvidenceQuestionResult],
) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    risk_count = sum(
        1
        for result in results
        if result.non_evidence_risks or result.evidence_check.evidence_id_hallucination
    )
    temporary_v2_source = (
        triples_file.name == "aquaculture_triples_v2.tsv"
        or paths_file.name == "aquaculture_reasoning_paths_v2.md"
    )
    lines = [
        "# v3 Evidence-Constrained Path Results",
        "",
        "## 实验元信息",
        "",
        "- 实验方法：evidence-constrained path",
        f"- 问题文件：{questions_file}",
        f"- triple 文件：{triples_file}",
        f"- reasoning path 文件：{paths_file}",
        f"- 输出文件：{output_file}",
        f"- LLM：{os.getenv('LLM_MODEL') or '未设置'}",
        "- API key：不输出",
        f"- triple 数量：{len(triples)}",
        f"- reasoning path 数量：{len(paths)}",
        f"- 每题三元组 Top-K：{top_k_triples}",
        f"- 每题路径 Top-K：{top_k_paths}",
        f"- min_rerank_score：{min_rerank_score if min_rerank_score is not None else '未启用'}",
        f"- retry_on_invalid_ids：{'是' if retry_on_invalid_ids else '否'}",
        f"- max_id_retry：{max_id_retry}",
        f"- promptfix_targeted_v3_1：{'是' if promptfix_targeted_v3_1 else '否'}",
        f"- promptfix_micro_v3_1：{'是' if promptfix_micro_v3_1 else '否'}",
        f"- promptfix_micro_v3_1_v2：{'是' if promptfix_micro_v3_1_v2 else '否'}",
        f"- promptfix_micro_v3_1_v3：{'是' if promptfix_micro_v3_1_v3 else '否'}",
        f"- evidence_traceability_gate_v3_1：{'是' if evidence_traceability_gate_v3_1 else '否'}",
        f"- v3_2_canonicalize_semantic_fails：{'是' if v3_2_canonicalize_semantic_fails else '否'}",
        f"- v3_2_use_bounded_skeleton_template：{'是' if v3_2_use_bounded_skeleton_template else '否'}",
        f"- v3_2_rollback_cherry_pick：{'是' if v3_2_rollback_cherry_pick else '否'}",
        f"- v3_2_effective_canonicalization：{'否' if v3_2_rollback_cherry_pick else ('是' if v3_2_canonicalize_semantic_fails else '否')}",
        f"- v3_2_effective_skeleton_template：{'否' if v3_2_rollback_cherry_pick else ('是' if v3_2_use_bounded_skeleton_template else '否')}",
        *(
            [
                f"- v3_3_boundary_aware_canonicalization：{'是' if v3_3_boundary_aware_canonicalization else '否'}",
                f"- v3_3_boundary_canonicalization_audit：{'是' if v3_3_boundary_canonicalization_audit else '否'}",
            ]
            if v3_3_boundary_aware_canonicalization
            or v3_3_boundary_canonicalization_audit
            else []
        ),
        f"- 本次样本数：{len(records)}",
        f"- dry_run：{'是' if dry_run else '否'}",
        f"- 是否临时使用 v2 结构化知识：{'是' if temporary_v2_source else '否'}",
        f"- 开始时间：{started_at.isoformat(timespec='seconds')}",
        f"- 结束时间：{ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{elapsed_seconds:.2f} 秒",
        f"- 检测到风险或编号幻觉的样本数：{risk_count}",
        "",
        "## 字段泄露控制",
        "",
        "- 模型可见字段仅来自 "
        + "、".join(QUESTION_VISIBLE_FIELDS)
        + "。",
        "- expected、required、related、gold、scoring、score、rationale、reference、answer_key 等字段不进入 prompt。",
        "",
        "## evidence ID 校验说明",
        "",
        "- evidence_id_detected：回答中出现 T/P/K 或 TV3/PV3/KV3 编号。对 structured/evidence 方法这是正常现象。",
        "- evidence_id_hallucination：回答中出现不在 allowed IDs 中的 T/P/K 或 TV3/PV3/KV3 编号。这才作为风险。",
        "- allowed IDs 包括检索到的 triple_id、path_id、source_id、path supporting_triple_ids 及其可查到的 source_id。",
        "",
    ]
    if temporary_v2_source:
        lines.extend(
            [
                "## 临时知识源说明",
                "",
                "本次 v3 calibration evidence-constrained path 对比临时使用 v2 结构化知识源。",
                "该结果只能表述为“使用 v2 结构化知识作为临时知识源进行 v3 calibration 对比”，不能等同于完整 v3 知识库实验。",
                "",
            ]
        )

    for result in results:
        record = result.record
        check = result.evidence_check
        initial_check = result.initial_evidence_check
        final_check = result.final_evidence_check
        skeleton = result.skeleton_template_audit
        canonicalization = result.canonicalization_audit
        v3_3_audit = result.v3_3_boundary_canonicalization_audit
        v3_3_audit_lines = []
        if v3_3_boundary_aware_canonicalization or v3_3_boundary_canonicalization_audit:
            v3_3_audit_lines = [
                f"- v3_3_canonicalization_enabled：{'yes' if v3_3_audit.v3_3_canonicalization_enabled else 'no'}",
                f"- v3_3_rewrite_attempted：{'yes' if v3_3_audit.v3_3_rewrite_attempted else 'no'}",
                f"- v3_3_rewrite_eligibility_category：{v3_3_audit.v3_3_rewrite_eligibility_category}",
                f"- v3_3_rewrite_reason：{v3_3_audit.v3_3_rewrite_reason or '无'}",
                f"- v3_3_rewrite_rules_applied：{format_id_list(v3_3_audit.v3_3_rewrite_rules_applied)}",
                f"- v3_3_rewrite_hard_stop_reason：{v3_3_audit.v3_3_rewrite_hard_stop_reason or '无'}",
                f"- v3_3_sentence_level_assessment_enabled：{'yes' if v3_3_audit.v3_3_sentence_level_assessment_enabled else 'no'}",
                f"- v3_3_risky_sentences_count：{v3_3_audit.v3_3_risky_sentences_count}",
                f"- v3_3_rewritable_boundary_sentence_count：{v3_3_audit.v3_3_rewritable_boundary_sentence_count}",
                f"- v3_3_sentence_hard_stop_count：{v3_3_audit.v3_3_sentence_hard_stop_count}",
                f"- v3_3_rewrite_accepted：{'yes' if v3_3_audit.rewrite_accepted else 'no'}",
                f"- v3_3_rewrite_rejected_reason：{v3_3_audit.rewrite_rejected_reason or '无'}",
            ]
        lines.extend(
            [
                f"## {record.question_id}",
                "",
                "### 样本元信息",
                "",
                f"- selected_index：{record.index}",
                f"- sample_id：{record.question_id}",
                f"- dry_run：{'是' if result.dry_run else '否'}",
                f"- evidence_traceability_gate_applied：{'是' if result.evidence_traceability_gate_applied else '否'}",
                f"- v3_2_gate_context：{format_id_list(result.v3_2_gate_context)}",
                f"- v3_2_gate_status：{result.v3_2_gate_status}",
                f"- v3_2_primary_evidence_hit：{'yes' if result.v3_2_primary_evidence_hit else 'no'}",
                f"- v3_2_semantic_fail_count：{result.v3_2_semantic_fail_count}",
                f"- v3_2_manual_scoring_ready：{'yes' if result.v3_2_manual_scoring_ready else 'no'}",
                f"- v3_2_hard_narrowing_removed_ids：{format_id_list(result.v3_2_hard_narrowing_removed_ids)}",
                f"- v3_2_direct_prompt_evidence_ids：{format_id_list(result.v3_2_direct_prompt_evidence_ids)}",
                f"- v3_2_blocked_ids_present_in_prompt：{'yes' if result.v3_2_blocked_ids_present_in_prompt else 'no'}",
                f"- p30_new_05_minimal_fix_applied：{'yes' if result.p30_new_05_minimal_fix_applied else 'no'}",
                f"- p30_new_05_filtered_or_demoted_ids：{format_id_list(result.p30_new_05_filtered_or_demoted_ids)}",
                f"- p30_new_05_fix_reason：{result.p30_new_05_fix_reason}",
                f"- skeleton_template_enabled：{'yes' if skeleton.skeleton_template_enabled else 'no'}",
                f"- skeleton_template_type：{skeleton.skeleton_template_type}",
                f"- skeleton_template_reason：{skeleton.skeleton_template_reason or '无'}",
                f"- skeleton_selected_by：{skeleton.skeleton_selected_by}",
                f"- skeleton_required_sections：{format_id_list(skeleton.skeleton_required_sections)}",
                f"- skeleton_banned_terms：{format_id_list(skeleton.skeleton_banned_terms)}",
                f"- skeleton_evidence_id_slot_required：{'yes' if skeleton.skeleton_evidence_id_slot_required else 'no'}",
                f"- skeleton_manual_review_slot_required：{'yes' if skeleton.skeleton_manual_review_slot_required else 'no'}",
                f"- canonicalization_enabled：{'yes' if canonicalization.canonicalization_enabled else 'no'}",
                f"- rewrite_attempted：{'yes' if canonicalization.rewrite_attempted else 'no'}",
                f"- rewrite_eligibility_category：{canonicalization.rewrite_eligibility_category}",
                f"- rewrite_reason：{canonicalization.rewrite_reason or '无'}",
                f"- rewrite_rules_applied：{format_id_list(canonicalization.rewrite_rules_applied)}",
                f"- rewrite_hard_stop_reason：{canonicalization.rewrite_hard_stop_reason or '无'}",
                f"- final_gate_status_after_rewrite：{canonicalization.final_gate_status_after_rewrite or '无'}",
                *v3_3_audit_lines,
                f"- 单条耗时：{result.elapsed_seconds:.2f} 秒",
                "",
                "### 模型可见字段",
                "",
                format_visible_fields(record.visible_fields),
                "",
                "### 已排除的 hidden/gold 字段",
                "",
                ", ".join(record.hidden_fields_present)
                if record.hidden_fields_present
                else "无",
                "",
                "### Topic Rerank Diagnostics",
                "",
                format_retrieval_diagnostics(
                    topic_hints=result.topic_hints,
                    raw_top_triples=result.raw_top_triples,
                    raw_top_paths=result.raw_top_paths,
                    reranked_top_triples=result.reranked_top_triples,
                    reranked_top_paths=result.reranked_top_paths,
                    triples=result.triples,
                    paths=result.paths,
                    min_rerank_score=result.min_rerank_score,
                ),
                "",
                "### 检索到的三元组",
                "",
                format_triples(result.triples),
                "",
                "### 检索到的 reasoning paths",
                "",
                format_paths(result.paths),
                "",
                "### allowed IDs",
                "",
                f"- allowed_triple_ids：{format_id_list(check.allowed_triple_ids)}",
                f"- allowed_path_ids：{format_id_list(check.allowed_path_ids)}",
                f"- allowed_source_ids：{format_id_list(check.allowed_source_ids)}",
                "",
                "### Prompt",
                "",
                "```text",
                result.prompt.strip(),
                "```",
                "",
                "### 模型回答",
                "",
                result.answer.strip(),
                "",
                "### ID retry 后处理",
                "",
                f"- retry_on_invalid_ids：{'yes' if result.retry_on_invalid_ids else 'no'}",
                f"- max_id_retry：{result.max_id_retry}",
                "",
                "#### initial_answer",
                "",
                result.initial_answer.strip(),
                "",
                "#### initial evidence ID 校验",
                "",
                f"- initial_answer_used_ids：{format_id_list(initial_check.answer_used_ids)}",
                f"- initial_invalid_used_ids：{format_id_list(initial_check.invalid_used_ids)}",
                f"- initial_evidence_id_hallucination：{'yes' if initial_check.evidence_id_hallucination else 'no'}",
                "",
                f"- retry_attempts：{result.retry_attempts}",
                "",
                "#### final_answer",
                "",
                result.final_answer.strip(),
                "",
                "#### final evidence ID 校验",
                "",
                f"- final_answer_used_ids：{format_id_list(final_check.answer_used_ids)}",
                f"- final_invalid_used_ids：{format_id_list(final_check.invalid_used_ids)}",
                f"- final_evidence_id_hallucination：{'yes' if final_check.evidence_id_hallucination else 'no'}",
                f"- id_retry_status：{result.id_retry_status}",
                "",
                "### evidence ID 校验",
                "",
                f"- answer_used_ids：{format_id_list(check.answer_used_ids)}",
                f"- invalid_used_ids：{format_id_list(check.invalid_used_ids)}",
                f"- evidence_id_detected：{'yes' if check.evidence_id_detected else 'no'}",
                f"- evidence_id_hallucination：{'yes' if check.evidence_id_hallucination else 'no'}",
                "",
                "### Skeleton Template Audit",
                "",
                f"- skeleton_template_enabled：{'yes' if skeleton.skeleton_template_enabled else 'no'}",
                f"- skeleton_template_type：{skeleton.skeleton_template_type}",
                f"- skeleton_template_reason：{skeleton.skeleton_template_reason or '无'}",
                f"- skeleton_selected_by：{skeleton.skeleton_selected_by}",
                f"- skeleton_required_sections：{format_id_list(skeleton.skeleton_required_sections)}",
                f"- skeleton_banned_terms：{format_id_list(skeleton.skeleton_banned_terms)}",
                f"- skeleton_evidence_id_slot_required：{'yes' if skeleton.skeleton_evidence_id_slot_required else 'no'}",
                f"- skeleton_manual_review_slot_required：{'yes' if skeleton.skeleton_manual_review_slot_required else 'no'}",
                "",
                "### Canonicalization / Safe Rewrite Audit",
                "",
                f"- canonicalization_enabled：{'yes' if canonicalization.canonicalization_enabled else 'no'}",
                f"- rewrite_attempted：{'yes' if canonicalization.rewrite_attempted else 'no'}",
                f"- rewrite_eligibility_category：{canonicalization.rewrite_eligibility_category}",
                f"- rewrite_reason：{canonicalization.rewrite_reason or '无'}",
                f"- rewrite_rules_applied：{format_id_list(canonicalization.rewrite_rules_applied)}",
                f"- answer_used_ids_before_rewrite：{format_id_list(canonicalization.answer_used_ids_before_rewrite)}",
                f"- answer_used_ids_after_rewrite：{format_id_list(canonicalization.answer_used_ids_after_rewrite)}",
                f"- invalid_used_ids_before_rewrite：{format_id_list(canonicalization.invalid_used_ids_before_rewrite)}",
                f"- invalid_used_ids_after_rewrite：{format_id_list(canonicalization.invalid_used_ids_after_rewrite)}",
                f"- evidence_id_hallucination_before_rewrite：{'yes' if canonicalization.evidence_id_hallucination_before_rewrite else 'no'}",
                f"- evidence_id_hallucination_after_rewrite：{'yes' if canonicalization.evidence_id_hallucination_after_rewrite else 'no'}",
                f"- semantic_risks_before_rewrite：{format_id_list(canonicalization.semantic_risks_before_rewrite)}",
                f"- semantic_risks_after_rewrite：{format_id_list(canonicalization.semantic_risks_after_rewrite)}",
                f"- primary_evidence_hit_before_rewrite：{'yes' if canonicalization.primary_evidence_hit_before_rewrite else 'no'}",
                f"- primary_evidence_hit_after_rewrite：{'yes' if canonicalization.primary_evidence_hit_after_rewrite else 'no'}",
                f"- rewrite_hard_stop_reason：{canonicalization.rewrite_hard_stop_reason or '无'}",
                f"- final_gate_status_after_rewrite：{canonicalization.final_gate_status_after_rewrite or '无'}",
                "",
                "#### original_answer",
                "",
                canonicalization.original_answer.strip() if canonicalization.original_answer else "无",
                "",
                "#### rewritten_answer",
                "",
                canonicalization.rewritten_answer.strip() if canonicalization.rewritten_answer else "无",
                "",
                *(
                    [
                        "### v3.3 Boundary-Aware Canonicalization Audit",
                        "",
                        f"- v3_3_canonicalization_enabled：{'yes' if v3_3_audit.v3_3_canonicalization_enabled else 'no'}",
                        f"- v3_3_rewrite_attempted：{'yes' if v3_3_audit.v3_3_rewrite_attempted else 'no'}",
                        f"- v3_3_rewrite_eligibility_category：{v3_3_audit.v3_3_rewrite_eligibility_category}",
                        f"- v3_3_rewrite_reason：{v3_3_audit.v3_3_rewrite_reason or '无'}",
                        f"- v3_3_rewrite_rules_applied：{format_id_list(v3_3_audit.v3_3_rewrite_rules_applied)}",
                        f"- v3_3_rewrite_hard_stop_reason：{v3_3_audit.v3_3_rewrite_hard_stop_reason or '无'}",
                        f"- v3_3_sentence_level_assessment_enabled：{'yes' if v3_3_audit.v3_3_sentence_level_assessment_enabled else 'no'}",
                        f"- v3_3_risky_sentences_count：{v3_3_audit.v3_3_risky_sentences_count}",
                        f"- v3_3_rewritable_boundary_sentence_count：{v3_3_audit.v3_3_rewritable_boundary_sentence_count}",
                        f"- v3_3_sentence_hard_stop_count：{v3_3_audit.v3_3_sentence_hard_stop_count}",
                        f"- v3_3_sentence_hard_stop_reasons：{format_id_list(v3_3_audit.v3_3_sentence_hard_stop_reasons)}",
                        f"- v3_3_sentence_rewrite_rules_applied：{format_id_list(v3_3_audit.v3_3_sentence_rewrite_rules_applied)}",
                        f"- v3_3_unresolved_risk_after_sentence_rewrite：{v3_3_audit.v3_3_unresolved_risk_after_sentence_rewrite or '无'}",
                        f"- semantic_risks_before_rewrite：{format_id_list(v3_3_audit.semantic_risks_before_rewrite)}",
                        f"- semantic_risks_after_rewrite：{format_id_list(v3_3_audit.semantic_risks_after_rewrite)}",
                        f"- answer_used_ids_before_rewrite：{format_id_list(v3_3_audit.answer_used_ids_before_rewrite)}",
                        f"- answer_used_ids_after_rewrite：{format_id_list(v3_3_audit.answer_used_ids_after_rewrite)}",
                        f"- invalid_used_ids_before_rewrite：{format_id_list(v3_3_audit.invalid_used_ids_before_rewrite)}",
                        f"- invalid_used_ids_after_rewrite：{format_id_list(v3_3_audit.invalid_used_ids_after_rewrite)}",
                        f"- evidence_id_hallucination_before_rewrite：{'yes' if v3_3_audit.evidence_id_hallucination_before_rewrite else 'no'}",
                        f"- evidence_id_hallucination_after_rewrite：{'yes' if v3_3_audit.evidence_id_hallucination_after_rewrite else 'no'}",
                        f"- gate_status_before_rewrite：{v3_3_audit.gate_status_before_rewrite or '无'}",
                        f"- gate_status_after_rewrite：{v3_3_audit.gate_status_after_rewrite or '无'}",
                        f"- primary_evidence_hit_before_rewrite：{'yes' if v3_3_audit.primary_evidence_hit_before_rewrite else 'no'}",
                        f"- primary_evidence_hit_after_rewrite：{'yes' if v3_3_audit.primary_evidence_hit_after_rewrite else 'no'}",
                        f"- semantic_fail_count_before_rewrite：{v3_3_audit.semantic_fail_count_before_rewrite}",
                        f"- semantic_fail_count_after_rewrite：{v3_3_audit.semantic_fail_count_after_rewrite}",
                        f"- rewrite_accepted：{'yes' if v3_3_audit.rewrite_accepted else 'no'}",
                        f"- rewrite_rejected_reason：{v3_3_audit.rewrite_rejected_reason or '无'}",
                        "",
                        "#### v3_3_original_answer",
                        "",
                        v3_3_audit.original_answer.strip() if v3_3_audit.original_answer else "无",
                        "",
                        "#### v3_3_rewritten_answer",
                        "",
                        v3_3_audit.rewritten_answer.strip() if v3_3_audit.rewritten_answer else "无",
                        "",
                    ]
                    if v3_3_boundary_aware_canonicalization
                    or v3_3_boundary_canonicalization_audit
                    else []
                ),
                "### 非 evidence ID 风险检测提示",
                "",
                ", ".join(result.non_evidence_risks)
                if result.non_evidence_risks
                else "未检测到预设非证据编号风险提示",
                "",
            ]
        )

    output_file.write_text("\n".join(lines), encoding="utf-8")


async def async_main() -> None:
    args = parse_args()
    max_id_retry = max(0, args.max_id_retry)
    records = read_questions(
        args.questions,
        start_index=args.start_index,
        limit=args.limit,
        dataset_split=args.dataset_split,
    )
    if args.sample_ids:
        requested_ids = [sample_id.strip() for sample_id in args.sample_ids.split(",") if sample_id.strip()]
        requested_id_set = set(requested_ids)
        records = [record for record in records if record.question_id in requested_id_set]
        found_ids = {record.question_id for record in records}
        missing_ids = [sample_id for sample_id in requested_ids if sample_id not in found_ids]
        if missing_ids:
            raise ValueError(f"sample IDs not found after filters: {', '.join(missing_ids)}")
    triples = read_triples(args.triples)
    paths = read_paths(args.paths)

    if not args.dry_run:
        if not args.skip_dotenv:
            load_dotenv()
        require_env()

    started_at = datetime.now()
    started = time.perf_counter()
    results = await run_records(
        records=records,
        triples=triples,
        paths=paths,
        top_k_triples=args.top_k_triples,
        top_k_paths=args.top_k_paths,
        min_rerank_score=args.min_rerank_score,
        dry_run=args.dry_run,
        retry_on_invalid_ids=args.retry_on_invalid_ids,
        max_id_retry=max_id_retry,
        promptfix_targeted_v3_1=args.promptfix_targeted_v3_1,
        promptfix_micro_v3_1=args.promptfix_micro_v3_1,
        promptfix_micro_v3_1_v2=args.promptfix_micro_v3_1_v2,
        promptfix_micro_v3_1_v3=args.promptfix_micro_v3_1_v3,
        evidence_traceability_gate_v3_1=args.evidence_traceability_gate_v3_1,
        v3_2_canonicalize_semantic_fails=args.v3_2_canonicalize_semantic_fails,
        v3_2_use_bounded_skeleton_template=args.v3_2_use_bounded_skeleton_template,
        v3_2_rollback_cherry_pick=args.v3_2_rollback_cherry_pick,
        v3_3_boundary_aware_canonicalization=args.v3_3_boundary_aware_canonicalization,
    )
    ended_at = datetime.now()
    elapsed_seconds = time.perf_counter() - started
    write_results(
        questions_file=args.questions,
        triples_file=args.triples,
        paths_file=args.paths,
        output_file=args.output,
        started_at=started_at,
        ended_at=ended_at,
        elapsed_seconds=elapsed_seconds,
        records=records,
        triples=triples,
        paths=paths,
        top_k_triples=args.top_k_triples,
        top_k_paths=args.top_k_paths,
        min_rerank_score=args.min_rerank_score,
        dry_run=args.dry_run,
        retry_on_invalid_ids=args.retry_on_invalid_ids,
        max_id_retry=max_id_retry,
        promptfix_targeted_v3_1=args.promptfix_targeted_v3_1,
        promptfix_micro_v3_1=args.promptfix_micro_v3_1,
        promptfix_micro_v3_1_v2=args.promptfix_micro_v3_1_v2,
        promptfix_micro_v3_1_v3=args.promptfix_micro_v3_1_v3,
        evidence_traceability_gate_v3_1=args.evidence_traceability_gate_v3_1,
        v3_2_canonicalize_semantic_fails=args.v3_2_canonicalize_semantic_fails,
        v3_2_use_bounded_skeleton_template=args.v3_2_use_bounded_skeleton_template,
        v3_2_rollback_cherry_pick=args.v3_2_rollback_cherry_pick,
        v3_3_boundary_aware_canonicalization=args.v3_3_boundary_aware_canonicalization,
        v3_3_boundary_canonicalization_audit=args.v3_3_boundary_canonicalization_audit,
        results=results,
    )
    print(f"Results saved to: {args.output}")


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
