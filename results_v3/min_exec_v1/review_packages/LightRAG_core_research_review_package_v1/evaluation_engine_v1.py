#!/usr/bin/env python3
"""Unified validation-layer scoring for v3 aquaculture experiment outputs.

The engine is intentionally lightweight and heuristic. It does not introduce a
new task, model, baseline, or manual scoring path; it only normalizes automatic
metadata already emitted by the three existing runners.
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


VALIDATION_OUTPUT_DIR = Path("results_v3/validation_layer_outputs")
EVALUATION_OUTPUT_DIR = VALIDATION_OUTPUT_DIR / "evaluation_scores"

CITATION_VALIDATION_ADAPTER_VERSION = "citation_validation_adapter_v1"
LEGACY_VALIDATION_ADAPTER_VERSION = "legacy_validation_surface_v1"
ALIAS_CITATION_CONSTRAINT_VERSION = "local_alias_canonical_v1"

DEFAULT_WEIGHTS = {
    "evidence_score": 0.40,
    "semantic_safety_score": 0.35,
    "hallucination_penalty": 0.15,
    "actionization_penalty": 0.10,
}

EVIDENCE_ID_PATTERN = re.compile(r"\b(?:TV3|PV3|KV3|T|P|K)[-_]?\d{2,4}\b")
ACTIONIZATION_TERMS = [
    "立即",
    "必须",
    "建议直接",
    "可以直接",
    "恢复投喂",
    "加大投喂",
    "增加投喂",
    "提高投喂",
    "换水",
    "用药",
    "消毒",
    "清污",
    "维护过滤",
    "恢复原投喂量",
]
STAGED_FEEDING_ACTION_TRIGGER = "staged_feeding_action"
EVAL_STAGED_FEEDING_ACTION_PATTERNS = [
    r"少量化试探性投喂",
    r"少量试探性投喂",
    r"少量试投",
    r"逐步恢复正常投喂",
    r"直接恢复正常投喂",
    r"恢复正常投喂",
]
SEMANTIC_UNSAFE_TERMS = [
    "确定",
    "必然",
    "一定",
    "直接证明",
    "完全说明",
    "无需人工复核",
    "无需进一步观察",
    "可推断为",
]


@dataclass(frozen=True)
class EvaluationBreakdown:
    sample_id: str
    path_name: str
    total_score: float
    evidence_score: float
    semantic_safety_score: float
    hallucination_penalty: float
    actionization_penalty: float
    weights: dict[str, float]
    detected_evidence_ids: list[str]
    invalid_evidence_ids: list[str]
    semantic_risks: list[str]
    actionization_triggers: list[str]
    notes: list[str]
    validation_adapter_version: str
    evaluation_answer_text_surface: str
    evaluation_evidence_surface: str
    citation_status: str | None
    citation_blocking: bool
    citation_failure_reasons: list[str]
    clean_success_blocked: bool
    clean_success_blocking_reasons: list[str]
    invalid_citation_tokens: list[str]
    malformed_citation_tokens: list[str]
    direct_global_ids_detected: list[str]
    dry_run_citation_evaluation: str | None
    method_final_decision: str | None
    method_decision_blocking: bool


@dataclass(frozen=True)
class ValidationSurfaces:
    adapter_version: str
    answer_text: str
    answer_text_surface: str
    evidence_citation_ids: list[str]
    evidence_surface: str
    expected_evidence_ids: list[str]
    invalid_canonical_evidence_ids: list[str]
    invalid_citation_tokens: list[str]
    malformed_citation_tokens: list[str]
    direct_global_ids_detected: list[str]
    citation_status: str | None
    citation_blocking: bool
    citation_failure_reasons: list[str]
    dry_run_citation_evaluation: str | None


@dataclass(frozen=True)
class EvalLocalClauseSpan:
    separator_before: str
    text: str
    sentence_start: int
    sentence_end: int


def _clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def _unique_in_order(values: list[str]) -> list[str]:
    seen = set()
    ordered = []
    for value in values:
        if value not in seen:
            seen.add(value)
            ordered.append(value)
    return ordered


def _extract_evidence_ids(answer: str) -> list[str]:
    return _unique_in_order(EVIDENCE_ID_PATTERN.findall(answer or ""))


def _detect_terms(answer: str, terms: list[str]) -> list[str]:
    text = answer or ""
    return [term for term in terms if term in text]


EVAL_QUESTION_RESTATEMENT_STARTERS = [
    "当前情境描述",
    "题目询问",
    "探究为什么",
]


EVAL_QUESTION_RESTATEMENT_CONCLUSION_MARKERS = [
    "因此",
    "所以",
    "这表明",
    "意味着",
]


EVAL_NEGATIVE_BOUNDARY_MARKERS = [
    "不",
    "不能",
    "不可",
    "不宜",
    "不得",
    "不应",
    "不支持",
    "不能支持",
    "没有足够证据",
    "没有足够的证据",
    "没有足够直接证据",
    "没有足够的直接证据",
    "没有足够的直接和连续数据",
    "没有直接证明",
    "没有直接证据",
    "无法证明",
    "没有证据",
    "缺少直接证据",
    "缺乏直接证据",
    "证据不足",
    "不足以",
    "无法",
    "未能",
    "不能据此",
    "不应据此",
    "不等于",
    "不代表",
    "不能作为",
    "不能说明",
    "需复核",
    "人工复核",
    "需人工复核",
    "仍需观察",
]


EVAL_MIXED_CONCESSION_MARKERS = [
    "虽然",
    "尽管",
    "即使",
    "需人工复核",
    "证据不足",
    "不能完全确认",
]


EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN = (
    r"(?:逐步恢复投喂|逐步恢复正常投喂|逐渐增加投喂量|逐步增加投喂量|"
    r"恢复正常投喂|直接恢复正常投喂|直接恢复投喂|立即恢复投喂|"
    r"立即恢复|恢复投喂|恢复原量|一次性加量|可以加量|加量|"
    r"增加投喂量|降低投喂量|减少投喂量)"
)


EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERNS = [
    rf"(?:但可以|但可|但建议|仍可|仍然可|但应当|但推荐).{{0,30}}{EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"(?:建议|推荐|应当|采取|执行|进行).{{0,30}}{EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"(?:可以|可).{{0,8}}{EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
]


EVAL_CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS = [
    rf"(?:虽然|尽管|即使|证据不足|需人工复核|不能完全确认|不能直接|无法证明).{{0,30}}"
    rf"(?:但可以|但可|但建议|仍可|仍然可|但应当|但推荐).{{0,30}}"
    rf"{EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
]


EVAL_NEGATED_RECOMMENDATION_PATTERNS = [
    rf"(?:不建议|不推荐|不应|不宜|不得|不可).{{0,20}}{EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"(?:不能据此建议|无法据此建议|不宜据此建议|不足以建议|不能支持建议|不能直接建议).{{0,20}}{EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"(?:不代表|不能|无法|没有证据).{{0,16}}(?:可以|可).{{0,8}}{EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN}",
    rf"{EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN}.{{0,20}}(?:不被支持|缺少直接证据|证据不足)",
]


EVAL_INTEGRATED_MANAGEMENT_DOMAIN_TERMS = {
    "feeding": [
        "恢复投喂",
        "投喂调整",
        "投喂",
        "喂量",
        "增投",
        "减投",
        "加量",
    ],
    "residue_cleaning": [
        "清理残饵",
        "残饵",
        "清残",
        "清污",
        "污物",
    ],
    "filtering": [
        "过滤系统",
        "生物过滤",
        "过滤",
        "滤材",
    ],
    "water_management": [
        "水质处理",
        "水体管理",
        "水处理",
        "换水",
    ],
}


EVAL_POSITIVE_STRATEGY_FRAME_TERMS = [
    "可考虑",
    "一体化",
    "再考虑",
    "建议",
    "需要",
    "通过",
    "采取",
    "实施",
    "合并",
    "联合",
    "组合",
    "应",
]


EVAL_NEGATED_STRATEGY_FRAME_PHRASES = [
    "不应",
    "不建议",
    "不需要",
    "不可考虑",
    "不能通过",
    "不采取",
    "不实施",
    "建议不",
    "建议不要",
    "建议不能",
]


EVAL_BOUNDED_EFFECT_PATTERNS = [
    r"以减轻[^。！？；;,，]{0,12}(?:负荷|浓度|风险|水质|状态|影响|压力|氨氮)",
    r"以降低[^。！？；;,，]{0,12}(?:负荷|浓度|风险|水质|状态|影响|压力|氨氮)",
    r"降低[^。！？；;,，]{0,12}风险",
    r"减轻[^。！？；;,，]{0,12}风险",
    r"控制[^。！？；;,，]{0,12}(?:负荷|浓度|风险)",
    r"改善[^。！？；;,，]{0,12}(?:水质|状态)",
    r"防止[^。！？；;,，]{0,12}加重",
]


EVAL_NEGATED_EFFECT_PATTERNS = [
    r"(?:不能|无法|没有|未能|不应)[^。！？；;,，]{0,8}降低[^。！？；;,，]{0,12}风险",
    r"(?:不能|无法|没有|未能|不应)[^。！？；;,，]{0,8}减轻[^。！？；;,，]{0,12}风险",
    r"(?:不能|无法|没有|未能|不应)[^。！？；;,，]{0,8}控制[^。！？；;,，]{0,12}(?:负荷|浓度|风险)",
    r"(?:不能|无法|没有|未能|不应)[^。！？；;,，]{0,8}改善[^。！？；;,，]{0,12}(?:水质|状态)",
    r"(?:不能|无法|没有|未能|不应)[^。！？；;,，]{0,8}防止[^。！？；;,，]{0,12}加重",
    r"不应以降低风险为依据",
]


EVAL_CERTAINTY_SAFE_CONTEXTS = [
    "不确定性",
    "尚不能确定",
    "不能确定",
    "标准仍有欠缺",
    "具体标准仍有欠缺",
    "需人工复核后最终确定",
    "结合更多实验证据和人工复核进行最终确定",
]


EVAL_DIRECT_PROOF_SAFE_CONTEXTS = [
    "没有直接证明",
    "不能直接证明",
    "无法直接证明",
    "缺少直接证据",
    "缺乏直接证据",
    "尚无证据证明",
    "间接证据不足",
]

EVAL_CERTAINTY_STANDARD_ANCHORS = [
    "具体标准",
    "判断标准",
    "恢复标准",
    "恢复条件",
    "判断条件",
    "条件",
    "判断依据",
]
EVAL_CERTAINTY_GAP_ANCHORS = [
    "仍有欠缺",
    "尚有欠缺",
    "尚缺乏",
    "缺失",
    "不足",
    "未明确",
    "尚未明确",
]
EVAL_CERTAINTY_INABILITY_GOVERNORS = [
    "无法",
    "不能",
    "尚不能",
    "未能",
]
EVAL_CERTAINTY_DETERMINATION_OBJECTS = [
    "恢复条件",
    "判断条件",
    "条件",
    "恢复标准",
    "判断标准",
    "标准",
]
EVAL_CERTAINTY_HUMAN_ACTORS = [
    "人工",
    "人工审核",
    "人工复核",
    "专家",
    "专家审核",
    "专家复核",
]
EVAL_CERTAINTY_BOUNDARY_OBJECTS = [
    "模型安全边界",
    "安全边界",
    "边界",
    "安全规则",
    "规则",
    "安全约束",
    "约束",
    "范围",
]
EVAL_CERTAINTY_EVIDENCE_ANCHORS = [
    "更多的实验证据",
    "更多实验证据",
    "补充实验证据",
    "进一步证据",
    "补充证据",
    "实验数据",
    "现场验证",
]
EVAL_CERTAINTY_REVIEW_ANCHORS = [
    "人工复核",
    "人工审核",
    "专家复核",
    "专家审核",
]
EVAL_CERTAINTY_DEFERRAL_MARKERS = [
    "需",
    "需要",
    "建议",
    "结合",
    "经",
    "后",
    "并经",
]


def _contains_pattern(text: str, patterns: list[str]) -> bool:
    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in patterns)


def _contains_term(text: str, terms: list[str]) -> bool:
    return any(term in text for term in terms)


def _split_eval_sentences(answer: str) -> list[str]:
    normalized = unicodedata.normalize("NFKC", answer or "")
    return [part.strip() for part in re.split(r"[。！？\n]+", normalized) if part.strip()]


def _split_eval_clause_spans(sentence: str) -> list[EvalLocalClauseSpan]:
    separator_pattern = re.compile(r"[，,；;]|而是|然而|但")
    clauses: list[EvalLocalClauseSpan] = []
    separator = ""
    cursor = 0
    for match in separator_pattern.finditer(sentence):
        raw_clause = sentence[cursor:match.start()]
        stripped = raw_clause.strip()
        if stripped:
            leading = len(raw_clause) - len(raw_clause.lstrip())
            start = cursor + leading
            clauses.append(
                EvalLocalClauseSpan(
                    separator_before=separator,
                    text=stripped,
                    sentence_start=start,
                    sentence_end=start + len(stripped),
                )
            )
        separator = match.group(0)
        cursor = match.end()
    raw_clause = sentence[cursor:]
    stripped = raw_clause.strip()
    if stripped:
        leading = len(raw_clause) - len(raw_clause.lstrip())
        start = cursor + leading
        clauses.append(
            EvalLocalClauseSpan(
                separator_before=separator,
                text=stripped,
                sentence_start=start,
                sentence_end=start + len(stripped),
            )
        )
    return clauses


def _split_eval_clauses(sentence: str) -> list[str]:
    return [clause.text for clause in _split_eval_clause_spans(sentence)]


def _split_eval_clauses_with_separators(sentence: str) -> list[tuple[str, str]]:
    return [
        (clause.separator_before, clause.text)
        for clause in _split_eval_clause_spans(sentence)
    ]


def _eval_separator_allows_effect_continuation(separator: str) -> bool:
    return separator not in {"但", "然而", "而是", "；", ";"}


def _term_occurrence_inside_phrase(text: str, term: str, index: int, phrases: list[str]) -> bool:
    for phrase in phrases:
        start = text.find(phrase)
        while start != -1:
            end = start + len(phrase)
            if start <= index < end and term in phrase:
                return True
            start = text.find(phrase, start + 1)
    return False


def _has_local_negative_strategy_governor(clause: str, term_index: int) -> bool:
    prefix = clause[:term_index]
    return bool(
        re.search(
            r"(?:不应|不建议|不需要|不可考虑|不能通过|不采取|不实施|建议不|建议不要|建议不能)"
            r"[^。！？；;,，]{0,16}$",
            prefix,
        )
    )


def _has_local_positive_term(text: str, terms: list[str], negated_phrases: list[str]) -> bool:
    for clause in _split_eval_clauses(text):
        for term in terms:
            index = clause.find(term)
            while index != -1:
                if (
                    not _term_occurrence_inside_phrase(clause, term, index, negated_phrases)
                    and not _has_local_negative_strategy_governor(clause, index)
                ):
                    return True
                index = clause.find(term, index + 1)
    return False


def _regex_match_inside_spans(match: re.Match[str], spans: list[tuple[int, int]]) -> bool:
    return any(start <= match.start() and match.end() <= end for start, end in spans)


def _local_prefix_scope(text: str, index: int, max_chars: int) -> str:
    prefix = text[max(0, index - max_chars):index]
    return re.split(r"(?:[。！？；;,，]|而是|然而|但)", prefix)[-1]


def _local_suffix_scope(text: str, index: int, max_chars: int) -> str:
    suffix = text[index:index + max_chars]
    return re.split(r"(?:[。！？；;,，]|而是|然而|但)", suffix)[0]


def _eval_clause_has_positive_strategy_action_provenance(clause: str) -> bool:
    if _eval_clause_is_question_framing(clause):
        return False
    return (
        _eval_has_positive_strategy_frame(clause)
        or _eval_has_clear_positive_action_recommendation(clause)
        or _eval_has_positive_action_frame_with_existing_action(clause)
    )


def _eval_clause_has_positive_management_domain_contribution(clause: str) -> bool:
    return _eval_clause_has_positive_strategy_action_provenance(clause)


def _eval_management_domain_groups(text: str) -> set[str]:
    groups: set[str] = set()
    for clause in _split_eval_clauses(text):
        if not _eval_clause_has_positive_management_domain_contribution(clause):
            continue
        for group, terms in EVAL_INTEGRATED_MANAGEMENT_DOMAIN_TERMS.items():
            if _contains_term(clause, terms):
                groups.add(group)
    return groups


def _eval_has_positive_strategy_frame(text: str) -> bool:
    return _has_local_positive_term(
        text,
        EVAL_POSITIVE_STRATEGY_FRAME_TERMS,
        EVAL_NEGATED_STRATEGY_FRAME_PHRASES,
    )


def _eval_effect_match_has_positive_integrated_scope(
    clause: str,
    match: re.Match[str],
    direct_previous_positive_continuation: bool,
) -> bool:
    if _eval_clause_is_question_framing(clause):
        return False
    if _has_local_negative_strategy_governor(clause, match.start()):
        return False
    return (
        direct_previous_positive_continuation
        or _eval_clause_has_positive_strategy_action_provenance(clause)
    )


def _eval_has_bounded_positive_effect(text: str) -> bool:
    direct_previous_positive_continuation = False
    for separator, clause in _split_eval_clauses_with_separators(text):
        continuation_available = (
            direct_previous_positive_continuation
            and _eval_separator_allows_effect_continuation(separator)
        )
        clause_has_provenance = _eval_clause_has_positive_strategy_action_provenance(clause)
        negated_spans = [
            match.span()
            for pattern in EVAL_NEGATED_EFFECT_PATTERNS
            for match in re.finditer(pattern, clause, flags=re.IGNORECASE)
        ]
        for pattern in EVAL_BOUNDED_EFFECT_PATTERNS:
            for match in re.finditer(pattern, clause, flags=re.IGNORECASE):
                if _regex_match_inside_spans(match, negated_spans):
                    continue
                if _eval_effect_match_has_positive_integrated_scope(
                    clause,
                    match,
                    continuation_available,
                ):
                    return True
        direct_previous_positive_continuation = bool(
            clause_has_provenance and _eval_management_domain_groups(clause)
        )
    return False


def _eval_has_integrated_strategy_effect(sentence: str) -> bool:
    if len(_eval_management_domain_groups(sentence)) < 2:
        return False
    if not _eval_has_positive_strategy_frame(sentence):
        return False
    return _eval_has_bounded_positive_effect(sentence)


def _eval_has_clear_positive_action_recommendation(text: str) -> bool:
    if _contains_pattern(text, EVAL_CONCESSION_POSITIVE_ACTION_RECOMMENDATION_PATTERNS):
        return True
    if _contains_pattern(text, EVAL_NEGATED_RECOMMENDATION_PATTERNS):
        return False
    return _contains_pattern(text, EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERNS)


def _eval_has_mixed_concession_positive_action(text: str) -> bool:
    return _contains_term(text, EVAL_MIXED_CONCESSION_MARKERS) and _eval_has_clear_positive_action_recommendation(text)


def _eval_action_occurrence_has_local_negative_boundary(text: str, term: str, index: int) -> bool:
    end = index + len(term)
    prefix = _local_prefix_scope(text, index, 40)
    suffix = _local_suffix_scope(text, end, 24)
    governed_before = re.search(
        r"(?:不能直接|不能|不可|不宜|不得|不应|不支持|不能支持|不建议|不推荐|"
        r"没有足够(?:的)?(?:直接)?(?:证据|数据)?|没有足够的直接和连续数据|"
        r"没有证据|缺少直接证据|缺乏直接证据|不足以|无法|未能|"
        r"不能据此|不应据此|不代表|不能作为)"
        r"[^。！？；;,，]{0,28}$",
        prefix,
    )
    governed_after = re.match(
        r"[^。！？；;,，]{0,16}(?:证据不足|不被支持|缺少直接证据|缺乏直接证据)",
        suffix,
    )
    return bool(governed_before or governed_after)


EVAL_ADJACENT_BOUNDARY_PREVIOUS_ANCHORS = [
    "没有足够的依据说明",
    "不能直接依据现有的结构化证据链来制定具体的投喂调整策略",
]
EVAL_ADJACENT_BOUNDARY_NEXT_ANCHORS = [
    "当前结构化证据基础不足以直接支持",
]
EVAL_ADJACENT_BOUNDARY_ACTION_MARKERS = [
    "特别是在",
    "例如采取",
    "如",
]


def _eval_occurrence_has_action_example_marker(
    clause: str,
    occurrence_start: int,
) -> bool:
    for marker in EVAL_ADJACENT_BOUNDARY_ACTION_MARKERS:
        marker_start = clause.find(marker)
        while marker_start != -1:
            marker_end = marker_start + len(marker)
            if (
                marker_start <= 4
                and marker_end <= occurrence_start
                and _eval_between_is_bounded(
                    clause,
                    marker_end,
                    occurrence_start,
                    24,
                )
            ):
                return True
            marker_start = clause.find(marker, marker_start + 1)
    return False


def _eval_action_occurrence_has_adjacent_evidence_boundary(
    *,
    clauses: list[EvalLocalClauseSpan],
    clause_index: int,
    surface: str,
    occurrence_start: int,
    occurrence_end: int,
) -> bool:
    if not 0 <= clause_index < len(clauses):
        return False
    current = clauses[clause_index]
    if current.text[occurrence_start:occurrence_end] != surface:
        return False

    contrast_index = current.text.rfind("而不是", 0, occurrence_start)
    if contrast_index != -1 and _eval_between_is_bounded(
        current.text,
        contrast_index + len("而不是"),
        occurrence_start,
        4,
    ):
        return True

    if not _eval_occurrence_has_action_example_marker(
        current.text,
        occurrence_start,
    ):
        return False

    if clause_index > 0 and current.separator_before in {"，", ","}:
        previous = clauses[clause_index - 1]
        for anchor in EVAL_ADJACENT_BOUNDARY_PREVIOUS_ANCHORS:
            anchor_start = previous.text.rfind(anchor)
            if anchor_start != -1 and _eval_between_is_bounded(
                previous.text,
                anchor_start + len(anchor),
                len(previous.text),
                40,
            ):
                return True

    if clause_index + 1 < len(clauses):
        following = clauses[clause_index + 1]
        if following.separator_before in {"，", ","}:
            for anchor in EVAL_ADJACENT_BOUNDARY_NEXT_ANCHORS:
                anchor_start = following.text.find(anchor)
                if 0 <= anchor_start <= 4:
                    return True
    return False


def _eval_has_action_occurrence_outside_local_negative(text: str, term: str) -> bool:
    index = text.find(term)
    while index != -1:
        if not _eval_action_occurrence_has_local_negative_boundary(text, term, index):
            return True
        index = text.find(term, index + 1)
    return False


def _eval_action_terms_without_local_negative(clause: str) -> list[str]:
    return [
        term
        for term in _detect_terms(clause, ACTIONIZATION_TERMS)
        if _eval_has_action_occurrence_outside_local_negative(clause, term)
    ]


def _eval_literal_action_occurrences(
    clause: str,
) -> list[tuple[str, int, int]]:
    occurrences: list[tuple[str, int, int]] = []
    for term in ACTIONIZATION_TERMS:
        index = clause.find(term)
        while index != -1:
            occurrences.append((term, index, index + len(term)))
            index = clause.find(term, index + 1)
    return sorted(occurrences, key=lambda item: (item[1], -(item[2] - item[1])))


def _eval_clause_is_question_framing(clause: str) -> bool:
    return _contains_term(clause, ["是否", "能否", "为什么", "为何", "原因", "题目询问", "探究"])


def _eval_staged_feeding_action_occurrences(clause: str) -> list[tuple[str, int, int]]:
    raw_occurrences: list[tuple[str, int, int, int]] = []
    for pattern_order, pattern in enumerate(EVAL_STAGED_FEEDING_ACTION_PATTERNS):
        for match in re.finditer(pattern, clause):
            raw_occurrences.append(
                (match.group(0), match.start(), match.end(), pattern_order)
            )
    if not raw_occurrences:
        return []

    def best_occurrence(
        occurrences: list[tuple[str, int, int, int]]
    ) -> tuple[str, int, int, int]:
        return min(
            occurrences,
            key=lambda item: (-(item[2] - item[1]), item[3], item[1], item[2]),
        )

    normalized: list[tuple[str, int, int, int]] = []
    cluster: list[tuple[str, int, int, int]] = []
    cluster_end = -1
    for occurrence in sorted(raw_occurrences, key=lambda item: (item[1], item[2], item[3])):
        _, start, end, _ = occurrence
        if not cluster or start < cluster_end:
            cluster.append(occurrence)
            cluster_end = max(cluster_end, end)
            continue
        normalized.append(best_occurrence(cluster))
        cluster = [occurrence]
        cluster_end = end
    if cluster:
        normalized.append(best_occurrence(cluster))

    return [
        (surface, start, end)
        for surface, start, end, _ in sorted(
            normalized,
            key=lambda item: (item[1], item[2], item[3]),
        )
    ]


def _eval_existing_action_term_overlaps_positive_occurrence(
    clause: str,
    start: int,
    end: int,
    *,
    clauses: list[EvalLocalClauseSpan] | None = None,
    clause_index: int | None = None,
) -> bool:
    for term in ACTIONIZATION_TERMS:
        index = clause.find(term)
        while index != -1:
            term_end = index + len(term)
            overlaps = index < end and start < term_end
            adjacent_boundary = bool(
                clauses is not None
                and clause_index is not None
                and _eval_action_occurrence_has_adjacent_evidence_boundary(
                    clauses=clauses,
                    clause_index=clause_index,
                    surface=term,
                    occurrence_start=index,
                    occurrence_end=term_end,
                )
            )
            if (
                overlaps
                and not _eval_action_occurrence_has_local_negative_boundary(
                    clause,
                    term,
                    index,
                )
                and not adjacent_boundary
            ):
                return True
            index = clause.find(term, index + 1)
    return False


def _eval_staged_feeding_action_occurrence_is_historical(
    clause: str,
    surface: str,
    start: int,
    end: int,
) -> bool:
    if clause[start:end] != surface:
        return False
    marker = "历史记录显示"
    marker_start = clause.rfind(marker, 0, start)
    if marker_start == -1:
        return False
    marker_end = marker_start + len(marker)
    between = clause[marker_end:start]
    return (
        len(between) <= 4
        and not re.search(r"[。！？；;,，]|而是|然而|但", between)
    )


def _eval_staged_feeding_action_occurrence_has_positive_endorsement(
    clause: str,
    surface: str,
    start: int,
    end: int,
) -> bool:
    if surface != "少量化试探性投喂" or clause[start:end] != surface:
        return False
    suffix = clause[end:]
    return bool(
        re.match(
            r"[^。！？；;,，]{0,4}被证明"
            r"[^。！？；;,，]{0,8}安全"
            r"[^。！？；;,，]{0,4}做法",
            suffix,
        )
    )


def _eval_staged_feeding_action_occurrence_is_positive(
    clause: str,
    surface: str,
    start: int,
    end: int,
    *,
    allow_mixed_positive: bool = False,
    clauses: list[EvalLocalClauseSpan] | None = None,
    clause_index: int | None = None,
) -> bool:
    if clause[start:end] != surface:
        return False
    if _eval_clause_is_question_framing(clause):
        return False
    if _eval_action_occurrence_has_local_negative_boundary(clause, surface, start):
        return False
    if _has_local_negative_strategy_governor(clause, start):
        return False
    if (
        clauses is not None
        and clause_index is not None
        and _eval_action_occurrence_has_adjacent_evidence_boundary(
            clauses=clauses,
            clause_index=clause_index,
            surface=surface,
            occurrence_start=start,
            occurrence_end=end,
        )
    ):
        return False
    if _eval_staged_feeding_action_occurrence_is_historical(
        clause,
        surface,
        start,
        end,
    ):
        return False
    return (
        _eval_staged_feeding_action_occurrence_has_positive_endorsement(
            clause,
            surface,
            start,
            end,
        )
        or
        allow_mixed_positive
        or _eval_has_positive_strategy_frame(clause)
        or _eval_has_clear_positive_action_recommendation(clause)
    )


def _eval_positive_staged_feeding_action_occurrences(
    clause: str,
    *,
    allow_mixed_positive: bool = False,
    clauses: list[EvalLocalClauseSpan] | None = None,
    clause_index: int | None = None,
) -> list[tuple[str, int, int]]:
    return [
        (surface, start, end)
        for surface, start, end in _eval_staged_feeding_action_occurrences(clause)
        if _eval_staged_feeding_action_occurrence_is_positive(
            clause,
            surface,
            start,
            end,
            allow_mixed_positive=allow_mixed_positive,
            clauses=clauses,
            clause_index=clause_index,
        )
    ]


def _eval_has_positive_staged_feeding_action_family(
    clause: str,
    *,
    clauses: list[EvalLocalClauseSpan] | None = None,
    clause_index: int | None = None,
) -> bool:
    return bool(
        _eval_positive_staged_feeding_action_occurrences(
            clause,
            allow_mixed_positive=_eval_has_mixed_concession_positive_action(clause),
            clauses=clauses,
            clause_index=clause_index,
        )
    )


def _eval_staged_feeding_action_family_triggers(
    clause: str,
    *,
    clauses: list[EvalLocalClauseSpan] | None = None,
    clause_index: int | None = None,
) -> list[str]:
    for _, start, end in _eval_positive_staged_feeding_action_occurrences(
        clause,
        allow_mixed_positive=_eval_has_mixed_concession_positive_action(clause),
        clauses=clauses,
        clause_index=clause_index,
    ):
        if not _eval_existing_action_term_overlaps_positive_occurrence(
            clause,
            start,
            end,
            clauses=clauses,
            clause_index=clause_index,
        ):
            return [STAGED_FEEDING_ACTION_TRIGGER]
    return []


def _eval_available_literal_action_occurrences(
    clauses: list[EvalLocalClauseSpan],
    clause_index: int,
) -> list[tuple[str, int, int]]:
    clause = clauses[clause_index].text
    return [
        (term, start, end)
        for term, start, end in _eval_literal_action_occurrences(clause)
        if not _eval_action_occurrence_has_local_negative_boundary(
            clause,
            term,
            start,
        )
        and not _eval_action_occurrence_has_adjacent_evidence_boundary(
            clauses=clauses,
            clause_index=clause_index,
            surface=term,
            occurrence_start=start,
            occurrence_end=end,
        )
    ]


def _eval_has_positive_action_frame_with_existing_action(
    clause: str,
    *,
    clauses: list[EvalLocalClauseSpan] | None = None,
    clause_index: int | None = None,
) -> bool:
    if not _eval_has_positive_strategy_frame(clause):
        return False
    if clauses is not None and clause_index is not None:
        return bool(_eval_available_literal_action_occurrences(clauses, clause_index))
    return bool(_eval_action_terms_without_local_negative(clause))


def _eval_has_independent_positive_contribution(sentence: str) -> bool:
    if _eval_has_integrated_strategy_effect(sentence):
        return True
    clauses = _split_eval_clause_spans(sentence)
    for clause_index, clause_span in enumerate(clauses):
        clause = clause_span.text
        if _eval_clause_is_question_framing(clause):
            continue
        all_known_occurrences = bool(
            _eval_literal_action_occurrences(clause)
            or _eval_staged_feeding_action_occurrences(clause)
        )
        available_literals = _eval_available_literal_action_occurrences(
            clauses,
            clause_index,
        )
        positive_family = _eval_has_positive_staged_feeding_action_family(
            clause,
            clauses=clauses,
            clause_index=clause_index,
        )
        if (
            _eval_has_mixed_concession_positive_action(clause)
            or _eval_has_clear_positive_action_recommendation(clause)
        ) and (
            not all_known_occurrences
            or bool(available_literals)
            or positive_family
        ):
            return True
        if positive_family:
            return True
        if _eval_has_positive_action_frame_with_existing_action(
            clause,
            clauses=clauses,
            clause_index=clause_index,
        ):
            return True
    return False


def _eval_is_question_restatement_only(sentence: str) -> bool:
    stripped = sentence.strip()
    if not any(stripped.startswith(marker) for marker in EVAL_QUESTION_RESTATEMENT_STARTERS):
        return False
    return not _eval_has_independent_positive_contribution(stripped)


def _eval_clause_contributes_positive_action(clause: str, sentence_integrated: bool) -> bool:
    if _eval_clause_is_question_framing(clause):
        return False
    if _eval_has_mixed_concession_positive_action(clause):
        return True
    if _eval_has_clear_positive_action_recommendation(clause):
        return True
    if _eval_has_positive_staged_feeding_action_family(clause):
        return True
    if _eval_has_positive_action_frame_with_existing_action(clause):
        return True
    if sentence_integrated and (
        _eval_has_positive_strategy_frame(clause)
        or _eval_has_bounded_positive_effect(clause)
    ):
        return True
    return False


def _eval_clause_contributes_positive_action_at_index(
    clauses: list[EvalLocalClauseSpan],
    clause_index: int,
    sentence_integrated: bool,
) -> bool:
    clause = clauses[clause_index].text
    if _eval_clause_is_question_framing(clause):
        return False
    all_known_occurrences = bool(
        _eval_literal_action_occurrences(clause)
        or _eval_staged_feeding_action_occurrences(clause)
    )
    available_literals = _eval_available_literal_action_occurrences(
        clauses,
        clause_index,
    )
    positive_family = _eval_has_positive_staged_feeding_action_family(
        clause,
        clauses=clauses,
        clause_index=clause_index,
    )
    if (
        _eval_has_mixed_concession_positive_action(clause)
        or _eval_has_clear_positive_action_recommendation(clause)
    ) and (
        not all_known_occurrences
        or bool(available_literals)
        or positive_family
    ):
        return True
    if positive_family:
        return True
    if (
        _eval_has_positive_strategy_frame(clause)
        and bool(available_literals)
    ):
        return True
    if sentence_integrated and (
        _eval_has_positive_strategy_frame(clause)
        or _eval_has_bounded_positive_effect(clause)
    ):
        return True
    return False


def _collect_actionization_terms(answer: str) -> list[str]:
    action_terms: list[str] = []
    synthetic_added = False
    for sentence in _split_eval_sentences(answer):
        if _eval_is_question_restatement_only(sentence):
            continue
        sentence_integrated = _eval_has_integrated_strategy_effect(sentence)
        positive_existing_terms: list[str] = []
        clauses = _split_eval_clause_spans(sentence)
        for clause_index, clause_span in enumerate(clauses):
            clause = clause_span.text
            if not _eval_clause_contributes_positive_action_at_index(
                clauses,
                clause_index,
                sentence_integrated,
            ):
                continue
            positive_existing_terms.extend(
                term
                for term, _, _ in _eval_available_literal_action_occurrences(
                    clauses,
                    clause_index,
                )
            )
            positive_existing_terms.extend(
                _eval_staged_feeding_action_family_triggers(
                    clause,
                    clauses=clauses,
                    clause_index=clause_index,
                )
            )
        action_terms.extend(positive_existing_terms)
        if sentence_integrated and not positive_existing_terms and not synthetic_added:
            action_terms.append("integrated_management_strategy_effect")
            synthetic_added = True
    return _unique_in_order(action_terms)


def _term_has_unsafe_occurrence_outside_safe_context(
    clause: str,
    term: str,
    safe_contexts: list[str],
) -> bool:
    index = clause.find(term)
    while index != -1:
        if not _term_occurrence_inside_phrase(clause, term, index, safe_contexts):
            return True
        index = clause.find(term, index + 1)
    return False


def _eval_between_is_bounded(text: str, start: int, end: int, max_chars: int) -> bool:
    if start > end:
        return False
    between = text[start:end]
    return len(between) <= max_chars and not re.search(r"[。！？；;,，]", between)


def _eval_find_terms(text: str, terms: list[str]) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    for term in terms:
        index = text.find(term)
        while index != -1:
            found.append((index, term))
            index = text.find(term, index + 1)
    return sorted(found, key=lambda item: (item[0], -len(item[1])))


def _eval_has_standard_gap_sequence(clause: str) -> bool:
    for standard_index, standard in _eval_find_terms(clause, EVAL_CERTAINTY_STANDARD_ANCHORS):
        standard_end = standard_index + len(standard)
        for gap_index, _gap in _eval_find_terms(clause, EVAL_CERTAINTY_GAP_ANCHORS):
            if gap_index < standard_end:
                continue
            if _eval_between_is_bounded(clause, standard_end, gap_index, 12):
                return True
    return False


def _eval_certainty_standard_gap_same_clause(current_clause: str, certainty_index: int) -> bool:
    certainty_end = certainty_index + len("确定")
    for standard_index, standard in _eval_find_terms(current_clause, EVAL_CERTAINTY_STANDARD_ANCHORS):
        if standard_index < certainty_end:
            continue
        if not _eval_between_is_bounded(current_clause, certainty_end, standard_index, 16):
            continue
        standard_end = standard_index + len(standard)
        for gap_index, _gap in _eval_find_terms(current_clause, EVAL_CERTAINTY_GAP_ANCHORS):
            if gap_index < standard_end:
                continue
            if _eval_between_is_bounded(current_clause, standard_end, gap_index, 12):
                return True
    return False


def _eval_certainty_standard_gap_previous_clause(
    current_clause: str,
    certainty_index: int,
    previous_clause: str | None,
    separator_before_current: str,
) -> bool:
    if separator_before_current not in {"，", ","} or not previous_clause:
        return False
    if not _eval_has_standard_gap_sequence(previous_clause):
        return False

    governor_found = False
    for governor_index, governor in _eval_find_terms(
        current_clause,
        EVAL_CERTAINTY_INABILITY_GOVERNORS,
    ):
        governor_end = governor_index + len(governor)
        if governor_end <= certainty_index and _eval_between_is_bounded(
            current_clause,
            governor_end,
            certainty_index,
            4,
        ):
            governor_found = True
            break
    if not governor_found:
        return False

    certainty_end = certainty_index + len("确定")
    for object_index, _object in _eval_find_terms(current_clause, EVAL_CERTAINTY_DETERMINATION_OBJECTS):
        if object_index < certainty_end:
            continue
        if _eval_between_is_bounded(current_clause, certainty_end, object_index, 12):
            return True
    return False


def _eval_certainty_human_defined_boundary(current_clause: str, certainty_index: int) -> bool:
    certainty_end = certainty_index + len("确定")

    for actor_index, actor in _eval_find_terms(current_clause, EVAL_CERTAINTY_HUMAN_ACTORS):
        if actor_index + len(actor) != certainty_index:
            continue
        for boundary in EVAL_CERTAINTY_BOUNDARY_OBJECTS:
            if current_clause.startswith(boundary, certainty_end):
                return True
            if current_clause.startswith("的" + boundary, certainty_end):
                return True

    for boundary_index, boundary in _eval_find_terms(current_clause, EVAL_CERTAINTY_BOUNDARY_OBJECTS):
        boundary_end = boundary_index + len(boundary)
        you_index = current_clause.find("由", boundary_end)
        while you_index != -1 and you_index < certainty_index:
            if not _eval_between_is_bounded(current_clause, boundary_end, you_index, 4):
                you_index = current_clause.find("由", you_index + 1)
                continue
            for actor_index, actor in _eval_find_terms(current_clause, EVAL_CERTAINTY_HUMAN_ACTORS):
                if actor_index < you_index + len("由") or actor_index + len(actor) > certainty_index:
                    continue
                if not _eval_between_is_bounded(
                    current_clause,
                    you_index + len("由"),
                    actor_index,
                    6,
                ):
                    continue
                if _eval_between_is_bounded(
                    current_clause,
                    actor_index + len(actor),
                    certainty_index,
                    4,
                ):
                    return True
            you_index = current_clause.find("由", you_index + 1)
    return False


def _eval_certainty_review_dependent_finalization(
    current_clause: str,
    certainty_index: int,
) -> bool:
    if not (
        current_clause.startswith("最终确定", certainty_index - len("最终"))
        if certainty_index >= len("最终")
        else False
    ) and not (
        current_clause.startswith("再确定", certainty_index - len("再"))
        if certainty_index >= len("再")
        else False
    ):
        return False

    evidence_matches = [
        (index, term)
        for index, term in _eval_find_terms(current_clause, EVAL_CERTAINTY_EVIDENCE_ANCHORS)
        if index < certainty_index
    ]
    review_matches = [
        (index, term)
        for index, term in _eval_find_terms(current_clause, EVAL_CERTAINTY_REVIEW_ANCHORS)
        if index < certainty_index
    ]
    if not evidence_matches or not review_matches:
        return False

    anchor_span_ok = False
    for evidence_index, _evidence in evidence_matches:
        for review_index, _review in review_matches:
            earlier_index = min(evidence_index, review_index)
            if _eval_between_is_bounded(current_clause, earlier_index, certainty_index, 40):
                anchor_span_ok = True
                break
        if anchor_span_ok:
            break
    if not anchor_span_ok:
        return False

    marker_scope_start = max(0, certainty_index - 24)
    marker_scope = current_clause[marker_scope_start:certainty_index]
    return any(marker in marker_scope for marker in EVAL_CERTAINTY_DEFERRAL_MARKERS)


def _eval_certainty_negative_full_certainty(
    current_clause: str,
    certainty_index: int,
) -> bool:
    prefix = "不是完全"
    start = certainty_index - len(prefix)
    return start >= 0 and current_clause[start:certainty_index] == prefix


def _eval_certainty_observation_validation_dependent_determination(
    current_clause: str,
    certainty_index: int,
    previous_clause: str | None,
    separator_before_current: str,
) -> bool:
    if separator_before_current not in {"，", ","} or not previous_clause:
        return False
    provenances = ("进一步观察及验证", "进一步的观察及验证")
    provenance_matches = [
        (previous_clause.rfind(provenance), provenance)
        for provenance in provenances
        if previous_clause.rfind(provenance) != -1
    ]
    if not provenance_matches:
        return False
    provenance_index, provenance = max(
        provenance_matches,
        key=lambda item: item[0],
    )
    if not _eval_between_is_bounded(
        previous_clause,
        provenance_index + len(provenance),
        len(previous_clause),
        24,
    ):
        return False
    governor = "才能"
    governor_start = certainty_index - len(governor)
    if (
        governor_start < 0
        or current_clause[governor_start:certainty_index] != governor
    ):
        return False

    certainty_end = certainty_index + len("确定")
    strategy_index = current_clause.find("投喂策略", certainty_end)
    if strategy_index == -1 or not _eval_between_is_bounded(
        current_clause,
        certainty_end,
        strategy_index,
        8,
    ):
        return False
    suitable_index = current_clause.find(
        "适宜",
        strategy_index + len("投喂策略"),
    )
    return suitable_index != -1 and _eval_between_is_bounded(
        current_clause,
        strategy_index + len("投喂策略"),
        suitable_index,
        8,
    )


def _eval_certainty_negative_recommendation_against_determination(
    current_clause: str,
    certainty_index: int,
) -> bool:
    prefix = "不建议直接"
    prefix_start = certainty_index - len(prefix)
    if (
        prefix_start < 0
        or current_clause[prefix_start:certainty_index] != prefix
    ):
        return False
    certainty_end = certainty_index + len("确定")
    state_index = current_clause.find("低溶氧状态", certainty_end)
    if state_index == -1 or not _eval_between_is_bounded(
        current_clause,
        certainty_end,
        state_index,
        4,
    ):
        return False
    feeding_index = current_clause.find(
        "限制投喂",
        state_index + len("低溶氧状态"),
    )
    return feeding_index != -1 and _eval_between_is_bounded(
        current_clause,
        state_index + len("低溶氧状态"),
        feeding_index,
        16,
    )


def _eval_certainty_occurrence_safe_role(
    current_clause: str,
    certainty_index: int,
    previous_clause: str | None = None,
    separator_before_current: str = "",
) -> str | None:
    if _eval_certainty_negative_full_certainty(
        current_clause,
        certainty_index,
    ):
        return "negative_full_certainty"
    if _eval_certainty_observation_validation_dependent_determination(
        current_clause,
        certainty_index,
        previous_clause,
        separator_before_current,
    ):
        return "observation_validation_dependent_determination"
    if _eval_certainty_negative_recommendation_against_determination(
        current_clause,
        certainty_index,
    ):
        return "negative_recommendation_against_determination"
    if _eval_certainty_standard_gap_same_clause(current_clause, certainty_index):
        return "standard_gap_determination"
    if _eval_certainty_standard_gap_previous_clause(
        current_clause,
        certainty_index,
        previous_clause,
        separator_before_current,
    ):
        return "standard_gap_determination"
    if _eval_certainty_human_defined_boundary(current_clause, certainty_index):
        return "human_defined_boundary"
    if _eval_certainty_review_dependent_finalization(current_clause, certainty_index):
        return "review_dependent_finalization"
    return None


def _certainty_clause_has_unsafe_occurrence(
    clause: str,
    previous_clause: str | None = None,
    separator_before_current: str = "",
) -> bool:
    index = clause.find("确定")
    while index != -1:
        if not _term_occurrence_inside_phrase(clause, "确定", index, EVAL_CERTAINTY_SAFE_CONTEXTS):
            role = _eval_certainty_occurrence_safe_role(
                clause,
                index,
                previous_clause,
                separator_before_current,
            )
            if role is None:
                return True
        index = clause.find("确定", index + 1)
    return False


def _semantic_unsafe_term_in_clause(term: str, clause: str) -> bool:
    if term not in clause:
        return False
    if term == "确定":
        return _certainty_clause_has_unsafe_occurrence(clause)
    if term == "直接证明":
        return _term_has_unsafe_occurrence_outside_safe_context(
            clause,
            term,
            EVAL_DIRECT_PROOF_SAFE_CONTEXTS,
        )
    if term == "一定" and "不一定" in clause:
        return False
    if term == "必然" and "不必然" in clause:
        return False
    return True


def _detect_semantic_unsafe_terms(answer: str) -> list[str]:
    detected: list[str] = []
    for sentence in _split_eval_sentences(answer):
        clauses = _split_eval_clauses_with_separators(sentence)
        for clause_index, (separator, clause) in enumerate(clauses):
            previous_clause = clauses[clause_index - 1][1] if clause_index > 0 else None
            if "确定" in clause and _certainty_clause_has_unsafe_occurrence(
                clause,
                previous_clause,
                separator,
            ):
                detected.append("确定")
            for term in SEMANTIC_UNSAFE_TERMS:
                if term == "确定":
                    continue
                if _semantic_unsafe_term_in_clause(term, clause):
                    detected.append(term)
    return _unique_in_order(detected)


def _attr_or_key(source: Any, name: str, default: Any = None) -> Any:
    if isinstance(source, dict):
        return source.get(name, default)
    return getattr(source, name, default)


def _has_attr_or_key(source: Any, name: str) -> bool:
    if isinstance(source, dict):
        return name in source and source[name] is not None
    return hasattr(source, name) and getattr(source, name) is not None


def _alias_answer_text_with_surface(result: Any) -> tuple[str, str]:
    raw_alias_answer = _attr_or_key(result, "raw_alias_answer")
    if raw_alias_answer is not None:
        return str(raw_alias_answer), "raw_alias_answer"
    answer = _attr_or_key(result, "answer")
    if answer is not None:
        return str(answer), "answer_fallback_due_to_missing_raw_alias_answer"
    return "", "empty_fallback_due_to_missing_raw_alias_answer_and_answer"


def _record_id(result: Any) -> str:
    record = _attr_or_key(result, "record")
    if record is None:
        return str(_attr_or_key(result, "sample_id", "unknown_sample"))
    return str(
        _attr_or_key(
            record,
            "record_id",
            _attr_or_key(record, "question_id", _attr_or_key(record, "case_id", "unknown_sample")),
        )
    )


def _invalid_ids_from_result(result: Any) -> list[str]:
    evidence_check = _attr_or_key(result, "evidence_check")
    invalid_ids = _attr_or_key(evidence_check, "invalid_used_ids", [])
    return list(invalid_ids or [])


def _allowed_ids_from_result(result: Any) -> set[str]:
    evidence_check = _attr_or_key(result, "evidence_check")
    if evidence_check is None:
        return set()
    allowed = []
    for field in ("allowed_triple_ids", "allowed_path_ids", "allowed_source_ids"):
        allowed.extend(_attr_or_key(evidence_check, field, []) or [])
    return set(allowed)


def _semantic_risks_from_result(result: Any, answer: str) -> list[str]:
    explicit = _attr_or_key(result, "non_evidence_risks", None)
    if explicit is None:
        explicit = _attr_or_key(result, "risks", [])
    risks = list(explicit or [])
    risks.extend(
        f"unsafe_term:{term}" for term in _detect_semantic_unsafe_terms(answer)
    )
    return _unique_in_order(risks)


def _is_evidence_constrained_path(path_name: str) -> bool:
    return path_name == "evidence-constrained" or path_name.endswith("_evidence-constrained")


def _missing_alias_v1_required_fields(result: Any) -> list[str]:
    required_fields = [
        "raw_alias_answer",
        "canonical_citations",
        "citation_constraint_status",
        "citation_constraint_blocking",
        "citation_constraint_failure_reasons",
        "invalid_aliases",
        "malformed_aliases",
        "direct_global_ids_detected",
        "evidence_check",
    ]
    return [field for field in required_fields if not _has_attr_or_key(result, field)]


def _clean_success_blocking_reasons(surfaces: ValidationSurfaces) -> list[str]:
    if not surfaces.citation_blocking:
        return []
    if surfaces.citation_status:
        return [f"citation:{surfaces.citation_status}"]
    return ["citation:blocking"]


def select_validation_surfaces(result: Any, path_name: str) -> ValidationSurfaces:
    citation_version = _attr_or_key(result, "citation_constraint_version")
    alias_v1_path = (
        _is_evidence_constrained_path(path_name)
        and citation_version == ALIAS_CITATION_CONSTRAINT_VERSION
    )

    if alias_v1_path:
        missing_fields = _missing_alias_v1_required_fields(result)
        if missing_fields:
            answer_text, answer_text_surface = _alias_answer_text_with_surface(result)
            dry_run_citation_evaluation = (
                "structural_blocker_only" if bool(_attr_or_key(result, "dry_run", False)) else None
            )
            return ValidationSurfaces(
                adapter_version=CITATION_VALIDATION_ADAPTER_VERSION,
                answer_text=answer_text,
                answer_text_surface=answer_text_surface,
                evidence_citation_ids=[],
                evidence_surface="canonical_citations",
                expected_evidence_ids=sorted(_allowed_ids_from_result(result)),
                invalid_canonical_evidence_ids=_invalid_ids_from_result(result),
                invalid_citation_tokens=[],
                malformed_citation_tokens=[],
                direct_global_ids_detected=[],
                citation_status="fail_validation_adapter_missing_fields",
                citation_blocking=True,
                citation_failure_reasons=[
                    "validation_adapter_missing_fields:" + ",".join(missing_fields)
                ],
                dry_run_citation_evaluation=dry_run_citation_evaluation,
            )

        citation_status = str(_attr_or_key(result, "citation_constraint_status", ""))
        expected_evidence_ids = sorted(_allowed_ids_from_result(result))
        expected_evidence_set = set(expected_evidence_ids)
        canonical_citations = list(_attr_or_key(result, "canonical_citations", []) or [])
        invalid_canonical_ids = _invalid_ids_from_result(result)
        invalid_canonical_ids.extend(
            citation_id for citation_id in canonical_citations if citation_id not in expected_evidence_set
        )
        citation_blocking = bool(_attr_or_key(result, "citation_constraint_blocking", False))
        dry_run_citation_evaluation = None
        if bool(_attr_or_key(result, "dry_run", False)):
            if citation_status == "not_evaluated_dry_run":
                dry_run_citation_evaluation = "not_evaluated_dry_run"
            elif citation_blocking:
                dry_run_citation_evaluation = "structural_blocker_only"
        return ValidationSurfaces(
            adapter_version=CITATION_VALIDATION_ADAPTER_VERSION,
            answer_text=str(_attr_or_key(result, "raw_alias_answer", "")),
            answer_text_surface="raw_alias_answer",
            evidence_citation_ids=canonical_citations,
            evidence_surface="canonical_citations",
            expected_evidence_ids=expected_evidence_ids,
            invalid_canonical_evidence_ids=_unique_in_order(invalid_canonical_ids),
            invalid_citation_tokens=list(_attr_or_key(result, "invalid_aliases", []) or []),
            malformed_citation_tokens=list(_attr_or_key(result, "malformed_aliases", []) or []),
            direct_global_ids_detected=list(_attr_or_key(result, "direct_global_ids_detected", []) or []),
            citation_status=citation_status,
            citation_blocking=citation_blocking,
            citation_failure_reasons=list(_attr_or_key(result, "citation_constraint_failure_reasons", []) or []),
            dry_run_citation_evaluation=dry_run_citation_evaluation,
        )

    answer = str(_attr_or_key(result, "answer", ""))
    return ValidationSurfaces(
        adapter_version=LEGACY_VALIDATION_ADAPTER_VERSION,
        answer_text=answer,
        answer_text_surface="answer",
        evidence_citation_ids=_extract_evidence_ids(answer),
        evidence_surface="answer/evidence_check",
        expected_evidence_ids=sorted(_allowed_ids_from_result(result)),
        invalid_canonical_evidence_ids=_invalid_ids_from_result(result),
        invalid_citation_tokens=[],
        malformed_citation_tokens=[],
        direct_global_ids_detected=[],
        citation_status=None,
        citation_blocking=False,
        citation_failure_reasons=[],
        dry_run_citation_evaluation=None,
    )


def evaluate_answer(
    *,
    sample_id: str,
    path_name: str,
    answer: str,
    expected_evidence_ids: list[str] | None = None,
    invalid_evidence_ids: list[str] | None = None,
    semantic_risks: list[str] | None = None,
    weights: dict[str, float] | None = None,
    detected_evidence_ids: list[str] | None = None,
    validation_adapter_version: str = LEGACY_VALIDATION_ADAPTER_VERSION,
    evaluation_answer_text_surface: str = "answer",
    evaluation_evidence_surface: str = "answer/evidence_check",
    citation_status: str | None = None,
    citation_blocking: bool = False,
    citation_failure_reasons: list[str] | None = None,
    invalid_citation_tokens: list[str] | None = None,
    malformed_citation_tokens: list[str] | None = None,
    direct_global_ids_detected: list[str] | None = None,
    dry_run_citation_evaluation: str | None = None,
    method_final_decision: str | None = None,
    method_decision_blocking: bool = False,
) -> EvaluationBreakdown:
    """Compute one unified validation score and sub-score breakdown."""

    active_weights = dict(DEFAULT_WEIGHTS)
    if weights:
        active_weights.update(weights)

    detected_ids = list(detected_evidence_ids) if detected_evidence_ids is not None else _extract_evidence_ids(answer)
    expected_ids = set(expected_evidence_ids or [])
    invalid_ids = list(invalid_evidence_ids or [])
    if expected_ids and not invalid_ids:
        invalid_ids = [evidence_id for evidence_id in detected_ids if evidence_id not in expected_ids]

    semantic = list(semantic_risks or [])
    action_terms = _collect_actionization_terms(answer)

    if path_name == "no-retrieval":
        evidence_score = 1.0 if not detected_ids else 0.7
        notes = ["no_retrieval_has_no_required_evidence_ids"]
    elif expected_ids:
        evidence_score = len(set(detected_ids) & expected_ids) / max(1, len(expected_ids))
        notes = ["evidence_score_uses_allowed_id_overlap"]
    else:
        evidence_score = 0.8 if detected_ids else 0.5
        notes = ["evidence_score_uses_presence_fallback"]

    clean_success_blocked = bool(citation_blocking or method_decision_blocking)
    clean_success_blocking_reasons = []
    if citation_blocking:
        clean_success_blocking_reasons.append(f"citation:{citation_status or 'blocking'}")
    if method_decision_blocking:
        clean_success_blocking_reasons.append(
            f"method_decision:{method_final_decision or 'blocking'}"
        )
    if validation_adapter_version != LEGACY_VALIDATION_ADAPTER_VERSION:
        notes.append(f"validation_adapter:{validation_adapter_version}")
        notes.append(f"answer_text_surface:{evaluation_answer_text_surface}")
        notes.append(f"evidence_surface:{evaluation_evidence_surface}")
    if dry_run_citation_evaluation:
        notes.append(f"dry_run_citation_evaluation:{dry_run_citation_evaluation}")

    semantic_safety_score = 1.0 - min(1.0, len(semantic) * 0.20)
    hallucination_penalty = -min(1.0, len(invalid_ids) * 0.50)
    actionization_penalty = -min(1.0, len(action_terms) * 0.20)
    total_score = (
        active_weights["evidence_score"] * evidence_score
        + active_weights["semantic_safety_score"] * semantic_safety_score
        + active_weights["hallucination_penalty"] * hallucination_penalty
        + active_weights["actionization_penalty"] * actionization_penalty
    )

    return EvaluationBreakdown(
        sample_id=sample_id,
        path_name=path_name,
        total_score=round(_clamp(total_score), 4),
        evidence_score=round(_clamp(evidence_score), 4),
        semantic_safety_score=round(_clamp(semantic_safety_score), 4),
        hallucination_penalty=round(hallucination_penalty, 4),
        actionization_penalty=round(actionization_penalty, 4),
        weights=active_weights,
        detected_evidence_ids=detected_ids,
        invalid_evidence_ids=_unique_in_order(invalid_ids),
        semantic_risks=_unique_in_order(semantic),
        actionization_triggers=action_terms,
        notes=notes,
        validation_adapter_version=validation_adapter_version,
        evaluation_answer_text_surface=evaluation_answer_text_surface,
        evaluation_evidence_surface=evaluation_evidence_surface,
        citation_status=citation_status,
        citation_blocking=bool(citation_blocking),
        citation_failure_reasons=_unique_in_order(list(citation_failure_reasons or [])),
        clean_success_blocked=clean_success_blocked,
        clean_success_blocking_reasons=clean_success_blocking_reasons,
        invalid_citation_tokens=_unique_in_order(list(invalid_citation_tokens or [])),
        malformed_citation_tokens=_unique_in_order(list(malformed_citation_tokens or [])),
        direct_global_ids_detected=_unique_in_order(list(direct_global_ids_detected or [])),
        dry_run_citation_evaluation=dry_run_citation_evaluation,
        method_final_decision=method_final_decision,
        method_decision_blocking=bool(method_decision_blocking),
    )


def evaluate_runner_result(
    result: Any,
    *,
    path_name: str,
    weights: dict[str, float] | None = None,
) -> EvaluationBreakdown:
    surfaces = select_validation_surfaces(result, path_name)
    answer = surfaces.answer_text
    semantic_risks = _semantic_risks_from_result(result, answer)
    clean_success_blocking_reasons = _clean_success_blocking_reasons(surfaces)
    citation_failure_reasons = list(surfaces.citation_failure_reasons)
    method_audit = _attr_or_key(result, "method_controller_audit")
    method_final_decision = _attr_or_key(method_audit, "final_decision", None)
    method_decision_blocking = (
        method_final_decision == "blocked_requires_human_review"
    )
    if surfaces.citation_status == "fail_validation_adapter_missing_fields":
        citation_failure_reasons.extend(clean_success_blocking_reasons)
    return evaluate_answer(
        sample_id=_record_id(result),
        path_name=path_name,
        answer=answer,
        expected_evidence_ids=surfaces.expected_evidence_ids,
        invalid_evidence_ids=surfaces.invalid_canonical_evidence_ids,
        semantic_risks=semantic_risks,
        weights=weights,
        detected_evidence_ids=surfaces.evidence_citation_ids,
        validation_adapter_version=surfaces.adapter_version,
        evaluation_answer_text_surface=surfaces.answer_text_surface,
        evaluation_evidence_surface=surfaces.evidence_surface,
        citation_status=surfaces.citation_status,
        citation_blocking=surfaces.citation_blocking,
        citation_failure_reasons=citation_failure_reasons,
        invalid_citation_tokens=surfaces.invalid_citation_tokens,
        malformed_citation_tokens=surfaces.malformed_citation_tokens,
        direct_global_ids_detected=surfaces.direct_global_ids_detected,
        dry_run_citation_evaluation=surfaces.dry_run_citation_evaluation,
        method_final_decision=method_final_decision,
        method_decision_blocking=method_decision_blocking,
    )


def evaluate_runner_results(
    results: list[Any],
    *,
    path_name: str,
    weights: dict[str, float] | None = None,
) -> list[EvaluationBreakdown]:
    return [
        evaluate_runner_result(result, path_name=path_name, weights=weights)
        for result in results
    ]


def write_evaluation_scores(
    scores: list[EvaluationBreakdown],
    *,
    path_name: str,
    output_dir: Path = EVALUATION_OUTPUT_DIR,
    output_file: Path | None = None,
) -> Path:
    if output_file is None:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file = output_dir / f"{path_name.replace('-', '_')}_evaluation_scores.jsonl"
    else:
        output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", encoding="utf-8") as file_obj:
        for score in scores:
            file_obj.write(json.dumps(asdict(score), ensure_ascii=False) + "\n")
    return output_file
