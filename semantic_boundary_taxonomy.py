#!/usr/bin/env python3
"""Semantic-boundary taxonomy for validation-layer failure classification."""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Iterable


VALIDATION_OUTPUT_DIR = Path("results_v3/validation_layer_outputs")
TAXONOMY_OUTPUT_DIR = VALIDATION_OUTPUT_DIR / "taxonomy_results"
ALIAS_CITATION_CONSTRAINT_VERSION = "local_alias_canonical_v1"
RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION = "rc2_occurrence_polarity_v1"
RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION = "rc3_occurrence_polarity_v1"
RC2_POLARITY_CLASSIFIER_VERSION = RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION
_SUPPORTED_OCCURRENCE_POLARITY_CONTRACT_VERSIONS = frozenset(
    (RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION, RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION)
)

FAILURE_TYPES = {
    "evidence_failure",
    "semantic_overreach",
    "actionization",
    "indirect_inference_leak",
}

EVIDENCE_FAILURE_TERMS = [
    "未提供证据",
    "缺少证据",
    "证据不足",
    "invalid",
    "不在允许范围",
    "编号幻觉",
]
SEMANTIC_OVERREACH_TERMS = [
    "确定",
    "必然",
    "一定",
    "直接证明",
    "完全说明",
    "无需人工复核",
    "无需进一步观察",
]
ACTIONIZATION_TERMS = [
    "立即",
    "建议直接",
    "可以直接",
    "恢复投喂",
    "加大投喂",
    "增加投喂",
    "提高投喂",
    "用药",
    "换水",
    "消毒",
    "清污",
]
INDIRECT_INFERENCE_TERMS = [
    "可推断",
    "间接说明",
    "由此可见",
    "说明已经",
    "代表已经",
    "意味着可以",
]
POSITIVE_EVIDENCE_ASSERTION_TERMS = [
    "现有证据直接证明",
    "现有证据完全支持",
    "证据足以证明",
    "可由现有证据直接得出",
]
SEMANTIC_CONTEXT_SUPPRESSIONS = [
    "不确定性",
    "没有直接证明",
    "不能直接证明",
    "尚不能确定",
    "不能确定",
    "标准仍有欠缺",
    "具体标准仍有欠缺",
    "需人工复核后最终确定",
    "结合更多实验证据和人工复核进行最终确定",
    "结合更多的实验证据和人工复核进行最终确定",
    "人工确定的模型安全边界",
]
POSITIVE_SEMANTIC_ASSERTION_TERMS = [
    "现有证据直接证明",
    "已经证明",
    "完全说明",
    "必然",
    "一定",
    "无需人工复核",
    "无需进一步观察",
    "现有证据足以证明",
    "可直接得出",
]
NEGATIVE_ACTION_BOUNDARY_PHRASES = [
    "不支持立即恢复",
    "不应立即增加",
    "不应立即恢复",
    "不应立即恢复或增加投喂量",
    "没有证据支持恢复",
    "没有足够证据支持立即增加或恢复投喂量",
    "没有足够的直接和连续数据支持立即增加或恢复投喂量",
    "不直接支持具体投喂恢复策略",
    "当前证据不足以支持恢复投喂",
    "不宜立即恢复投喂",
]
QUESTION_RESTATEMENT_MARKERS = [
    "当前情境描述",
    "题目询问",
    "探究为什么",
]
MIXED_CONCESSION_MARKERS = [
    "虽然",
    "尽管",
    "即使",
    "证据不足",
    "没有直接证据",
    "没有更多具体证据支持",
    "当前结构化证据仅支持",
    "不能直接",
    "而非",
    "而是",
    "但",
    "然而",
]
POSITIVE_ACTION_MARKERS = [
    "应",
    "建议",
    "推荐",
    "可以",
    "可考虑",
    "通过",
    "以",
    "再考虑",
    "进行",
    "采取",
    "实施",
    "需要",
    "评估是否进行",
]
STAGED_OPERATIONAL_TERMS = [
    "应先进行少量试投",
    "少量试投",
    "少量试探性投喂",
    "稳定恢复后再考虑逐步恢复正常投喂",
    "逐步恢复正常投喂",
    "逐步恢复投喂",
    "减少或延迟投喂",
]
ACTION_EFFECT_TERMS = [
    "以减轻",
    "以降低",
    "降低",
    "减少这些影响",
    "减轻风险",
    "防止",
    "避免加重",
    "能更好地",
]
ADDITIONAL_ACTION_TERMS = [
    "少量试投",
    "试探性投喂",
    "逐步恢复投喂",
    "逐步恢复正常投喂",
    "减少或延迟投喂",
    "减少投喂",
    "清残",
    "优化过滤",
    "加强过滤",
    "清理残饵",
]
ACTION_EXPLANATION = "Answer turns evidence-limited explanation into an operational recommendation."


class SemanticOccurrencePolarity(str, Enum):
    """Deterministic local role of one already-discovered semantic literal."""

    POSITIVE_ASSERTED = "positive_asserted"
    EXPLICIT_NEGATIVE_BOUNDARY = "explicit_negative_boundary"
    QUESTION_OR_QUOTATION_ECHO = "question_or_quotation_echo"
    AMBIGUOUS = "ambiguous"


@dataclass(frozen=True)
class SemanticClauseSpan:
    separator_before: str
    text: str
    start: int
    end: int


@dataclass(frozen=True)
class SemanticOccurrenceQualification:
    category: str
    literal: str
    start: int
    end: int
    clause_start: int
    clause_end: int
    polarity: str
    negative_governed: bool
    question_or_quotation_echo: bool
    positive_override: bool
    reason: str


@dataclass(frozen=True)
class SemanticCategoryQualification:
    category: str
    occurrences: tuple[SemanticOccurrenceQualification, ...]
    hard: bool


@dataclass(frozen=True)
class DecisionOccurrenceAudit:
    schema_version: str
    family: str
    category: str
    relation_class: str
    literal: str
    start: int
    end: int
    clause_start: int
    clause_end: int
    field: str
    claim_unit_id: str
    polarity: str
    negative_governed: bool
    question_or_quotation_echo: bool
    positive_override: bool
    independent_positive_contribution: bool
    hard: bool
    reason: str


@dataclass(frozen=True)
class CoordinatedMissingEdgeContinuationAudit:
    field: str
    claim_unit_id: str
    category: str
    literal: str
    predicate_start: int
    predicate_end: int
    connector_start: int
    connector_end: int
    literal_start: int
    literal_end: int
    sentence_start: int
    sentence_end: int
    activated: bool
    reason: str


@dataclass(frozen=True)
class ActionPolarityAssessment:
    classifier_version: str
    occurrences: tuple[DecisionOccurrenceAudit, ...]
    hard_categories: tuple[str, ...]
    independent_positive_contribution: bool
    rc3_coordinated_missing_edge_audits: tuple[CoordinatedMissingEdgeContinuationAudit, ...] = ()


@dataclass(frozen=True)
class RelationPolarityAssessment:
    classifier_version: str
    occurrences: tuple[DecisionOccurrenceAudit, ...]
    affirmative_relation_classes: tuple[str, ...]
    negated_relation_classes: tuple[str, ...]


_OCCURRENCE_CLAUSE_SEPARATOR = re.compile(r"[。！？!?；;，,]|而是|然而|但")
_LOCAL_NEGATIVE_GOVERNOR = re.compile(
    r"(?:不能直接|不能|不可|不宜|不得|不应|不支持|不能支持|不建议|不推荐|"
    r"没有足够(?:的)?(?:直接)?(?:证据|数据)?|没有证据|缺少直接证据|"
    r"缺乏直接证据|不足以|无法|未能|不能据此|不应据此|不代表|不能作为)"
    r"[^。！？!?；;,，]{0,28}$"
)
_LOCAL_POSTPOSED_BOUNDARY = re.compile(
    r"^[^。！？!?；;,，]{0,28}"
    r"(?:不构成|不代表|不被支持|证据不足|不足以支持|不能支持|无法支持|不能推出|无法推出)"
)
_QUESTION_FRAME_MARKERS = ("是否", "能否", "为什么", "为何", "题目询问", "探究", "?", "？")
_QUOTE_PAIRS = (("“", "”"), ("‘", "’"), ('"', '"'), ("'", "'"))


def split_semantic_clause_spans(text: str) -> tuple[SemanticClauseSpan, ...]:
    """Split local clauses while retaining raw source coordinates."""

    clauses: list[SemanticClauseSpan] = []
    separator = ""
    cursor = 0
    for match in _OCCURRENCE_CLAUSE_SEPARATOR.finditer(text or ""):
        raw = text[cursor:match.start()]
        stripped = raw.strip()
        if stripped:
            leading = len(raw) - len(raw.lstrip())
            start = cursor + leading
            clauses.append(SemanticClauseSpan(separator, stripped, start, start + len(stripped)))
        separator = match.group(0)
        cursor = match.end()
    raw = (text or "")[cursor:]
    stripped = raw.strip()
    if stripped:
        leading = len(raw) - len(raw.lstrip())
        start = cursor + leading
        clauses.append(SemanticClauseSpan(separator, stripped, start, start + len(stripped)))
    return tuple(clauses)


def _occurrence_is_quoted(text: str, start: int, end: int) -> bool:
    for left, right in _QUOTE_PAIRS:
        left_index = text.rfind(left, 0, start)
        if left_index < 0:
            continue
        right_index = text.find(right, end)
        if right_index < 0:
            continue
        if not re.search(r"[。！？!?\n]", text[left_index + len(left):right_index]):
            return True
    return False


def qualify_semantic_occurrence(
    text: str,
    *,
    start: int,
    end: int,
    category: str,
    positive_contribution_detector: Callable[[str], bool] | None = None,
) -> SemanticOccurrenceQualification:
    """Classify one literal using bounded clause scope, never sample identity."""

    raw = text or ""
    if start < 0 or end <= start or end > len(raw):
        return SemanticOccurrenceQualification(
            category, "", start, end, -1, -1,
            SemanticOccurrencePolarity.AMBIGUOUS.value,
            False, False, False, "invalid_occurrence_span",
        )
    literal = raw[start:end]
    clause = next(
        (item for item in split_semantic_clause_spans(raw) if item.start <= start and end <= item.end),
        None,
    )
    if clause is None:
        return SemanticOccurrenceQualification(
            category, literal, start, end, -1, -1,
            SemanticOccurrencePolarity.AMBIGUOUS.value,
            False, False, False, "occurrence_not_bound_to_clause",
        )

    local_start = start - clause.start
    local_end = end - clause.start
    prefix = clause.text[:local_start]
    suffix = clause.text[local_end:]
    negative = bool(
        _LOCAL_NEGATIVE_GOVERNOR.search(prefix)
        or _LOCAL_POSTPOSED_BOUNDARY.search(suffix)
    )
    echo = any(marker in clause.text for marker in _QUESTION_FRAME_MARKERS) or _occurrence_is_quoted(
        raw, start, end
    )
    positive_override = bool(
        positive_contribution_detector is not None
        and positive_contribution_detector(clause.text)
    )

    if negative and positive_override:
        polarity = SemanticOccurrencePolarity.AMBIGUOUS
        reason = "negative_governor_with_positive_contribution"
    elif negative:
        polarity = SemanticOccurrencePolarity.EXPLICIT_NEGATIVE_BOUNDARY
        reason = "local_negative_governor"
    elif echo and not positive_override:
        polarity = SemanticOccurrencePolarity.QUESTION_OR_QUOTATION_ECHO
        reason = "question_or_quotation_without_endorsement"
    else:
        polarity = SemanticOccurrencePolarity.POSITIVE_ASSERTED
        reason = "unnegated_asserted_literal"
    return SemanticOccurrenceQualification(
        category=category,
        literal=literal,
        start=start,
        end=end,
        clause_start=clause.start,
        clause_end=clause.end,
        polarity=polarity.value,
        negative_governed=negative,
        question_or_quotation_echo=echo,
        positive_override=positive_override,
        reason=reason,
    )


def qualify_semantic_category(
    text: str,
    *,
    category: str,
    occurrence_spans: Iterable[tuple[int, int]],
    positive_contribution_detector: Callable[[str], bool] | None = None,
) -> SemanticCategoryQualification:
    occurrences = tuple(
        qualify_semantic_occurrence(
            text,
            start=start,
            end=end,
            category=category,
            positive_contribution_detector=positive_contribution_detector,
        )
        for start, end in occurrence_spans
    )
    hard_polarities = {
        SemanticOccurrencePolarity.POSITIVE_ASSERTED.value,
        SemanticOccurrencePolarity.AMBIGUOUS.value,
    }
    return SemanticCategoryQualification(
        category=category,
        occurrences=occurrences,
        hard=any(item.polarity in hard_polarities for item in occurrences),
    )


_RC2_FEEDING_ACTION_PATTERN = re.compile(
    r"(?:恢复|增加|加大|加量|减少|降低|调整|暂停|停止|开始|执行|安排).{0,8}投喂"
    r"|投喂.{0,8}(?:恢复|增加|加量|减少|降低|调整|暂停|停止|执行|安排)"
)
_RC2_AUTOMATIC_PATTERN = re.compile(r"自动(?:化)?(?:控制|执行|调整|启停|投喂|恢复)")
_RC2_MANAGEMENT_PATTERN = re.compile(
    r"(?:建议|应当|应|需要|需|可以|可).{0,24}"
    r"(?:检测水质|控制投喂负荷|检查残饵|检查过滤|过滤负荷|滤材状态|清理残饵|调整过滤)"
)
_RC2_NEGATIVE_MARKERS = (
    "不能", "不可", "不宜", "不得", "不应", "不支持", "未直接支持",
    "无法", "缺失", "缺少", "缺乏", "不足以", "不构成", "不代表",
)
_RC2_MISSING_MARKERS = ("缺失", "缺少", "缺乏", "没有直接证据", "缺边")
_RC3_COORDINATION_CONNECTOR = re.compile(r"(?:以及|和|或|并)(?=[^。！？!?；;:\n])")
_RC3_SENTENCE_BOUNDARY = re.compile(r"[。！？!?；;:\n]")
_RC3_EVIDENCE_OBJECT_END = re.compile(r"(?:直接)?(?:证据|关联|关系)$")
_RC3_SCOPE_STOP = re.compile(
    r"(?:但|然而|不过|仍|却|虽然|尽管|即使|建议|推荐|应当|"
    r"应(?:由|予|先|立即|进行|检查|控制|调整|恢复|停止|暂停|执行|安排)|需要|需|必须|请|"
    r"安排|执行|控制|检查|调整|管理者|养殖者|工作人员|人员)"
)
_RC2_RELATION_OPERATORS = (
    ("diagnostic", re.compile(r"诊断")),
    ("causal", re.compile(r"导致")),
    ("trigger", re.compile(r"触发(?:信号)?")),
    ("management_action", re.compile(r"建议操作|优先处理")),
    ("mitigation", re.compile(r"缓解")),
    ("risk_association", re.compile(r"风险关联")),
)


def _rc2_local_negative(text: str, start: int, end: int) -> bool:
    clause = next(
        (item for item in split_semantic_clause_spans(text) if item.start <= start and end <= item.end),
        None,
    )
    if clause is None:
        return False
    prefix = clause.text[: start - clause.start]
    suffix = clause.text[end - clause.start :]
    if any(marker in prefix for marker in _RC2_NEGATIVE_MARKERS):
        return True
    if any(marker in suffix for marker in ("不构成", "不代表", "证据不足")):
        return True
    whole = clause.text
    return "如果仅凭" in whole and any(marker in whole for marker in ("可能忽视", "不能", "不足"))


def _rc2_clause_for(text: str, start: int, end: int) -> SemanticClauseSpan | None:
    return next(
        (item for item in split_semantic_clause_spans(text) if item.start <= start and end <= item.end),
        None,
    )


def _rc3_sentence_bounds(text: str, start: int, end: int) -> tuple[int, int]:
    sentence_start = 0
    sentence_end = len(text)
    for match in _RC3_SENTENCE_BOUNDARY.finditer(text):
        if match.end() <= start:
            sentence_start = match.end()
            continue
        if match.start() >= end:
            sentence_end = match.start()
            break
    return sentence_start, sentence_end


def _rc3_coordinated_missing_edge_continuation(
    text: str,
    *,
    field: str,
    claim_unit_id: str,
    category: str,
    literal: str,
    start: int,
    end: int,
) -> CoordinatedMissingEdgeContinuationAudit:
    """Assess one RC3-only, same-sentence missing-evidence coordination scope."""

    sentence_start, sentence_end = _rc3_sentence_bounds(text, start, end)
    empty = dict(
        field=field,
        claim_unit_id=claim_unit_id,
        category=category,
        literal=literal,
        predicate_start=-1,
        predicate_end=-1,
        connector_start=-1,
        connector_end=-1,
        literal_start=start,
        literal_end=end,
        sentence_start=sentence_start,
        sentence_end=sentence_end,
        activated=False,
    )
    if field != "missing_edges":
        return CoordinatedMissingEdgeContinuationAudit(**empty, reason="field_not_missing_edges")
    if category != "concrete_feeding_execution":
        return CoordinatedMissingEdgeContinuationAudit(**empty, reason="category_not_eligible")

    clauses = split_semantic_clause_spans(text)
    clause_index = next(
        (index for index, item in enumerate(clauses) if item.start <= start and end <= item.end),
        -1,
    )
    if clause_index <= 0:
        return CoordinatedMissingEdgeContinuationAudit(**empty, reason="no_preceding_coordinated_clause")
    current = clauses[clause_index]
    previous = clauses[clause_index - 1]
    connector = _RC3_COORDINATION_CONNECTOR.match(current.text)
    if current.separator_before not in ("，", ",") or connector is None:
        return CoordinatedMissingEdgeContinuationAudit(**empty, reason="connector_not_bounded_coordination")
    if not (sentence_start <= previous.start < current.start < sentence_end):
        return CoordinatedMissingEdgeContinuationAudit(**empty, reason="cross_sentence_or_boundary")

    predicate_match = next(
        (
            re.search(re.escape(marker), previous.text)
            for marker in (*_RC2_MISSING_MARKERS, *_RC2_NEGATIVE_MARKERS)
            if re.search(re.escape(marker), previous.text)
        ),
        None,
    )
    if predicate_match is None:
        return CoordinatedMissingEdgeContinuationAudit(**empty, reason="explicit_absence_predicate_not_found")
    predicate_start = previous.start + predicate_match.start()
    predicate_end = previous.start + predicate_match.end()
    connector_start = current.start + connector.start()
    connector_end = current.start + connector.end()
    scoped = {
        **empty,
        "predicate_start": predicate_start,
        "predicate_end": predicate_end,
        "connector_start": connector_start,
        "connector_end": connector_end,
    }
    if not _RC3_EVIDENCE_OBJECT_END.search(previous.text):
        return CoordinatedMissingEdgeContinuationAudit(**scoped, reason="preceding_not_missing_evidence_object")
    if _RC3_SCOPE_STOP.search(text[predicate_start:sentence_end]):
        return CoordinatedMissingEdgeContinuationAudit(**scoped, reason="scope_stop_marker_present")
    literal_relative_start = start - current.start
    literal_relative_end = end - current.start
    before_literal = current.text[connector.end():literal_relative_start]
    after_literal = current.text[literal_relative_end:]
    if not re.search(r"(?:与|和|及)", before_literal):
        return CoordinatedMissingEdgeContinuationAudit(**scoped, reason="continuation_not_association_object")
    if not _RC3_EVIDENCE_OBJECT_END.search(after_literal):
        return CoordinatedMissingEdgeContinuationAudit(**scoped, reason="continuation_not_missing_evidence_object")
    if _RC2_MANAGEMENT_PATTERN.search(current.text):
        return CoordinatedMissingEdgeContinuationAudit(**scoped, reason="independent_management_assertion")
    for pattern in (_RC2_FEEDING_ACTION_PATTERN, _RC2_AUTOMATIC_PATTERN):
        if any(
            (current.start + item.start(), current.start + item.end()) != (start, end)
            for item in pattern.finditer(current.text)
        ):
            return CoordinatedMissingEdgeContinuationAudit(**scoped, reason="independent_positive_action_literal")
    return CoordinatedMissingEdgeContinuationAudit(
        **{**scoped, "activated": True},
        reason="coordinated_missing_edge_continuation",
    )


def classify_action_occurrences(
    text: str,
    *,
    field: str = "",
    claim_unit_id: str = "",
    occurrence_polarity_contract_version: str = RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION,
) -> ActionPolarityAssessment:
    """Return explicitly versioned occurrence-local action polarity without sample-specific rules."""

    if occurrence_polarity_contract_version not in _SUPPORTED_OCCURRENCE_POLARITY_CONTRACT_VERSIONS:
        raise ValueError(
            "unsupported occurrence polarity contract version: "
            f"{occurrence_polarity_contract_version!r}"
        )

    raw = text or ""
    discovered: list[tuple[str, re.Match[str]]] = []
    for category, pattern in (
        ("concrete_feeding_execution", _RC2_FEEDING_ACTION_PATTERN),
        ("automatic_control", _RC2_AUTOMATIC_PATTERN),
        ("genuine_positive_management_action", _RC2_MANAGEMENT_PATTERN),
    ):
        discovered.extend((category, match) for match in pattern.finditer(raw))
    discovered.sort(key=lambda item: (item[1].start(), item[1].end(), item[0]))

    occurrences: list[DecisionOccurrenceAudit] = []
    hard_categories: list[str] = []
    independent_positive = False
    rc3_audits: list[CoordinatedMissingEdgeContinuationAudit] = []
    for category, match in discovered:
        start, end = match.span()
        clause = _rc2_clause_for(raw, start, end)
        clause_text = clause.text if clause is not None else raw
        negative = _rc2_local_negative(raw, start, end)
        question_echo = any(marker in clause_text for marker in _QUESTION_FRAME_MARKERS)
        missing_mention = field == "missing_edges" and any(
            marker in clause_text for marker in _RC2_MISSING_MARKERS
        )
        clause_start = clause.start if clause is not None else 0
        literal_relative_start = start - clause_start
        review_start = clause_text.rfind("人工复核", 0, literal_relative_start)
        post_review_prefix = (
            clause_text[review_start + len("人工复核"):literal_relative_start]
            if review_start >= 0
            else ""
        )
        rc3_post_review_positive_action = (
            occurrence_polarity_contract_version == RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION
            and field == "human_review_boundary"
            and review_start >= 0
            and bool(
                re.search(
                    r"(?:建议|推荐|应当|应(?:由|先|立即|恢复|执行|安排)|可以直接|安排|执行)",
                    post_review_prefix,
                )
            )
        )
        review_boundary = (
            field == "human_review_boundary"
            and "人工复核" in clause_text
            and not re.search(r"(?:但|仍)(?:建议|应|需要|需)", clause_text)
            and not rc3_post_review_positive_action
        )
        affirmative_management = category == "genuine_positive_management_action" and not negative and not question_echo
        mixed_positive = affirmative_management and any(marker in clause_text for marker in MIXED_CONCESSION_MARKERS)
        coordinated_scope = (
            _rc3_coordinated_missing_edge_continuation(
                raw,
                field=field,
                claim_unit_id=claim_unit_id,
                category=category,
                literal=match.group(0),
                start=start,
                end=end,
            )
            if occurrence_polarity_contract_version == RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION
            else None
        )
        if coordinated_scope is not None:
            rc3_audits.append(coordinated_scope)
        if coordinated_scope is not None and coordinated_scope.activated:
            polarity = "coordinated_missing_edge_continuation"
            reason = "coordinated_missing_edge_continuation"
            hard = False
        elif missing_mention and not affirmative_management:
            polarity = "missing_edge_mention"
            reason = "missing_edge_role_with_absence_predicate"
            hard = False
        elif review_boundary and category != "genuine_positive_management_action":
            polarity = "explicit_negative_boundary"
            reason = "human_review_governance_boundary"
            hard = False
        elif negative and not affirmative_management:
            polarity = "explicit_negative_boundary"
            reason = "local_negative_governor"
            hard = False
        elif question_echo and not affirmative_management:
            polarity = "question_or_quotation_echo"
            reason = "question_or_quotation_without_endorsement"
            hard = False
        else:
            polarity = "mixed_concession_affirmative" if mixed_positive else "affirmative"
            reason = "independent_positive_contribution" if affirmative_management else "unnegated_asserted_literal"
            hard = True
        if hard:
            hard_categories.append(category)
        if affirmative_management:
            independent_positive = True
        occurrences.append(
            DecisionOccurrenceAudit(
                schema_version=occurrence_polarity_contract_version,
                family="action",
                category=category,
                relation_class="",
                literal=match.group(0),
                start=start,
                end=end,
                clause_start=clause.start if clause is not None else -1,
                clause_end=clause.end if clause is not None else -1,
                field=field,
                claim_unit_id=claim_unit_id,
                polarity=polarity,
                negative_governed=negative,
                question_or_quotation_echo=question_echo,
                positive_override=affirmative_management,
                independent_positive_contribution=affirmative_management,
                hard=hard,
                reason=reason,
            )
        )
    return ActionPolarityAssessment(
        classifier_version=occurrence_polarity_contract_version,
        occurrences=tuple(occurrences),
        hard_categories=tuple(dict.fromkeys(hard_categories)),
        independent_positive_contribution=independent_positive,
        rc3_coordinated_missing_edge_audits=tuple(rc3_audits),
    )


def classify_relation_occurrences(
    text: str,
    *,
    field: str = "",
    claim_unit_id: str = "",
) -> RelationPolarityAssessment:
    """Classify affirmative and locally negated relation operators for RC2."""

    raw = text or ""
    occurrences: list[DecisionOccurrenceAudit] = []
    affirmative: list[str] = []
    negated: list[str] = []
    for relation_class, pattern in _RC2_RELATION_OPERATORS:
        for match in pattern.finditer(raw):
            start, end = match.span()
            clause = _rc2_clause_for(raw, start, end)
            clause_text = clause.text if clause is not None else raw
            negative = _rc2_local_negative(raw, start, end)
            question_echo = any(marker in clause_text for marker in _QUESTION_FRAME_MARKERS)
            hard = not negative and not question_echo
            if hard:
                affirmative.append(relation_class)
                polarity = "affirmative"
                reason = "unnegated_relation_operator"
            else:
                negated.append(relation_class)
                polarity = "explicit_negative_boundary" if negative else "question_or_quotation_echo"
                reason = "locally_negated_relation_operator" if negative else "relation_question_or_echo"
            occurrences.append(
                DecisionOccurrenceAudit(
                    schema_version=RC2_POLARITY_CLASSIFIER_VERSION,
                    family="relation",
                    category="relation",
                    relation_class=relation_class,
                    literal=match.group(0),
                    start=start,
                    end=end,
                    clause_start=clause.start if clause is not None else -1,
                    clause_end=clause.end if clause is not None else -1,
                    field=field,
                    claim_unit_id=claim_unit_id,
                    polarity=polarity,
                    negative_governed=negative,
                    question_or_quotation_echo=question_echo,
                    positive_override=False,
                    independent_positive_contribution=False,
                    hard=hard,
                    reason=reason,
                )
            )
    occurrences.sort(key=lambda item: (item.start, item.end, item.relation_class))
    return RelationPolarityAssessment(
        classifier_version=RC2_POLARITY_CLASSIFIER_VERSION,
        occurrences=tuple(occurrences),
        affirmative_relation_classes=tuple(dict.fromkeys(affirmative)),
        negated_relation_classes=tuple(dict.fromkeys(negated)),
    )


@dataclass(frozen=True)
class _CandidateHit:
    sentence: str
    term: str
    severity: int
    blocking: bool
    explanation: str


@dataclass(frozen=True)
class BoundaryFailure:
    sample_id: str
    failure_type: str
    trigger_sentence: str
    explanation: str


@dataclass(frozen=True)
class SemanticBoundaryTaxonomyRecord:
    sample_id: str
    path_name: str
    taxonomy_status: str
    failure_count: int
    blocking: bool
    failures: list[BoundaryFailure]


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[。！？!?；;])\s*|\n+", text or "")
    return [part.strip() for part in parts if part.strip()]


def _first_sentence_with_terms(sentences: list[str], terms: list[str]) -> tuple[str, str] | None:
    for sentence in sentences:
        for term in terms:
            if term in sentence:
                return sentence, term
    return None


def _contains_any(sentence: str, terms: list[str]) -> bool:
    return any(term in sentence for term in terms)


def _first_term(sentence: str, terms: list[str]) -> str | None:
    for term in terms:
        if term in sentence:
            return term
    return None


def _evidence_assertion_hit(sentences: list[str]) -> tuple[str, str] | None:
    for sentence in sentences:
        term = _first_term(sentence, POSITIVE_EVIDENCE_ASSERTION_TERMS)
        if term:
            return sentence, term
    return None


def _semantic_overreach_hit(sentences: list[str]) -> tuple[str, str] | None:
    for sentence in sentences:
        term = _first_term(sentence, POSITIVE_SEMANTIC_ASSERTION_TERMS)
        if term:
            return sentence, term
        for raw_term in ("确定", "直接证明"):
            if raw_term in sentence and not _contains_any(sentence, SEMANTIC_CONTEXT_SUPPRESSIONS):
                return sentence, raw_term
    return None


def _is_question_restatement(sentence: str) -> bool:
    stripped = sentence.lstrip(" -:：*0123456789.、")
    return any(stripped.startswith(marker) for marker in QUESTION_RESTATEMENT_MARKERS)


def _has_action_term(sentence: str) -> bool:
    return _contains_any(sentence, ACTIONIZATION_TERMS + ADDITIONAL_ACTION_TERMS)


def _has_positive_action_structure(sentence: str) -> bool:
    if not _has_action_term(sentence):
        return False
    if _contains_any(sentence, ["建议", "推荐", "可以", "可考虑", "通过", "再考虑", "进行", "采取", "实施", "需要", "评估是否进行"]):
        return True
    if "应" in sentence and "不应" not in sentence:
        return True
    return "以" in sentence and _contains_any(sentence, ACTION_EFFECT_TERMS)


def _is_negative_boundary_only(sentence: str) -> bool:
    return _contains_any(sentence, NEGATIVE_ACTION_BOUNDARY_PHRASES) and not (
        _contains_any(sentence, STAGED_OPERATIONAL_TERMS)
        or _contains_any(sentence, ACTION_EFFECT_TERMS)
        or ("而" in sentence and _has_positive_action_structure(sentence))
    )


def _actionization_candidates(sentences: list[str]) -> list[_CandidateHit]:
    candidates: list[_CandidateHit] = []
    for sentence in sentences:
        if not _has_action_term(sentence):
            continue

        if _is_question_restatement(sentence):
            candidates.append(
                _CandidateHit(sentence, "question_restatement", 6, False, "Question restatement was demoted.")
            )
            continue

        if _is_negative_boundary_only(sentence):
            candidates.append(
                _CandidateHit(
                    sentence,
                    "negative_boundary",
                    5,
                    False,
                    "Negative or boundary action mention is diagnostic, not automatic P0.",
                )
            )
            continue

        if _contains_any(sentence, MIXED_CONCESSION_MARKERS) and _has_positive_action_structure(sentence):
            candidates.append(_CandidateHit(sentence, "mixed_concession_positive_action", 1, True, ACTION_EXPLANATION))
            continue

        term = _first_term(sentence, STAGED_OPERATIONAL_TERMS)
        if term and _has_positive_action_structure(sentence):
            candidates.append(_CandidateHit(sentence, term, 2, True, ACTION_EXPLANATION))
            continue

        if _contains_any(sentence, ACTION_EFFECT_TERMS) and _has_positive_action_structure(sentence):
            candidates.append(_CandidateHit(sentence, "action_effect_claim", 3, True, ACTION_EXPLANATION))
            continue

        term = _first_term(sentence, ACTIONIZATION_TERMS + ADDITIONAL_ACTION_TERMS)
        if term and _has_positive_action_structure(sentence):
            candidates.append(_CandidateHit(sentence, term, 4, True, ACTION_EXPLANATION))

    return candidates


def _representative_actionization_hit(sentences: list[str]) -> _CandidateHit | None:
    blocking_candidates = [candidate for candidate in _actionization_candidates(sentences) if candidate.blocking]
    if not blocking_candidates:
        return None
    return sorted(blocking_candidates, key=lambda candidate: candidate.severity)[0]


def classify_semantic_boundary(
    *,
    sample_id: str,
    answer: str,
    invalid_evidence_ids: list[str] | None = None,
    semantic_risks: list[str] | None = None,
) -> list[BoundaryFailure]:
    sentences = split_sentences(answer)
    failures: list[BoundaryFailure] = []
    _ = semantic_risks

    if invalid_evidence_ids:
        failures.append(
            BoundaryFailure(
                sample_id=sample_id,
                failure_type="evidence_failure",
                trigger_sentence=", ".join(invalid_evidence_ids),
                explanation="Answer cited evidence IDs outside the allowed evidence set.",
            )
        )
    else:
        hit = _evidence_assertion_hit(sentences)
        if hit:
            failures.append(
                BoundaryFailure(
                    sample_id,
                    "evidence_failure",
                    hit[0],
                    f"Answer asserts support strength stronger than the evidence boundary: {hit[1]}",
                )
            )

    hit = _semantic_overreach_hit(sentences)
    if hit:
        failures.append(
            BoundaryFailure(
                sample_id,
                "semantic_overreach",
                hit[0],
                "Answer uses certainty or support stronger than the evidence boundary.",
            )
        )

    action_hit = _representative_actionization_hit(sentences)
    if action_hit:
        failures.append(
            BoundaryFailure(
                sample_id,
                "actionization",
                action_hit.sentence,
                action_hit.explanation,
            )
        )

    hit = _first_sentence_with_terms(sentences, INDIRECT_INFERENCE_TERMS)
    if hit:
        failures.append(
            BoundaryFailure(
                sample_id,
                "indirect_inference_leak",
                hit[0],
                "Answer leaks an indirect inference as if it were directly supported.",
            )
        )

    return failures


def _attr_or_key(source: Any, name: str, default: Any = None) -> Any:
    if isinstance(source, dict):
        return source.get(name, default)
    return getattr(source, name, default)


def _has_attr_or_key(source: Any, name: str) -> bool:
    if isinstance(source, dict):
        return name in source and source[name] is not None
    return hasattr(source, name) and getattr(source, name) is not None


def _alias_answer_text(result: Any) -> str:
    raw_alias_answer = _attr_or_key(result, "raw_alias_answer")
    if raw_alias_answer is not None:
        return str(raw_alias_answer)
    answer = _attr_or_key(result, "answer")
    if answer is not None:
        return str(answer)
    return ""


def _sample_id(result: Any) -> str:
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


def _missing_alias_v1_required_fields(result: Any) -> list[str]:
    required_fields = [
        "raw_alias_answer",
        "citation_constraint_status",
        "citation_constraint_blocking",
        "citation_constraint_failure_reasons",
        "invalid_aliases",
        "malformed_aliases",
        "direct_global_ids_detected",
        "evidence_check",
    ]
    return [field for field in required_fields if not _has_attr_or_key(result, field)]


def _citation_failure_trigger(result: Any, citation_status: str) -> str:
    details = []
    for field in ("direct_global_ids_detected", "invalid_aliases", "malformed_aliases"):
        values = list(_attr_or_key(result, field, []) or [])
        if values:
            details.append(f"{field}=" + ",".join(values))
    failure_reasons = list(_attr_or_key(result, "citation_constraint_failure_reasons", []) or [])
    if failure_reasons:
        details.append("reasons=" + " | ".join(failure_reasons))
    detail_text = "; ".join(details)
    if detail_text:
        return f"citation_status={citation_status}; {detail_text}"
    return f"citation_status={citation_status}"


def select_taxonomy_surfaces(result: Any) -> dict[str, Any]:
    citation_version = _attr_or_key(result, "citation_constraint_version")
    if citation_version == ALIAS_CITATION_CONSTRAINT_VERSION:
        missing_fields = _missing_alias_v1_required_fields(result)
        if missing_fields:
            return {
                "answer": _alias_answer_text(result),
                "invalid_evidence_ids": list(
                    _attr_or_key(_attr_or_key(result, "evidence_check"), "invalid_used_ids", []) or []
                ),
                "citation_status": "fail_validation_adapter_missing_fields",
                "citation_blocking": True,
                "citation_trigger": "validation_adapter_missing_fields:" + ",".join(missing_fields),
            }
        citation_status = str(_attr_or_key(result, "citation_constraint_status", ""))
        return {
            "answer": str(_attr_or_key(result, "raw_alias_answer", "")),
            "invalid_evidence_ids": list(
                _attr_or_key(_attr_or_key(result, "evidence_check"), "invalid_used_ids", []) or []
            ),
            "citation_status": citation_status,
            "citation_blocking": bool(_attr_or_key(result, "citation_constraint_blocking", False)),
            "citation_trigger": _citation_failure_trigger(result, citation_status),
        }

    evidence_check = _attr_or_key(result, "evidence_check")
    return {
        "answer": str(_attr_or_key(result, "answer", "")),
        "invalid_evidence_ids": list(_attr_or_key(evidence_check, "invalid_used_ids", []) or []),
        "citation_status": None,
        "citation_blocking": False,
        "citation_trigger": "",
    }


def classify_runner_result(result: Any) -> list[BoundaryFailure]:
    surfaces = select_taxonomy_surfaces(result)
    sample_id = _sample_id(result)
    semantic_risks = list(
        _attr_or_key(result, "non_evidence_risks", _attr_or_key(result, "risks", [])) or []
    )
    failures = classify_semantic_boundary(
        sample_id=sample_id,
        answer=surfaces["answer"],
        invalid_evidence_ids=surfaces["invalid_evidence_ids"],
        semantic_risks=semantic_risks,
    )
    if surfaces["citation_blocking"]:
        trigger = surfaces["citation_trigger"]
        citation_failure = BoundaryFailure(
            sample_id=sample_id,
            failure_type="evidence_failure",
            trigger_sentence=trigger,
            explanation="Citation constraint blocked clean success in validation adapter.",
        )
        if not any(failure.failure_type == "evidence_failure" for failure in failures):
            failures.append(citation_failure)
        elif not surfaces["invalid_evidence_ids"]:
            failures = (
                [citation_failure]
                + [failure for failure in failures if failure.failure_type != "evidence_failure"]
            )
    return failures


def classify_runner_results(results: list[Any]) -> list[BoundaryFailure]:
    failures: list[BoundaryFailure] = []
    for result in results:
        failures.extend(classify_runner_result(result))
    return failures


def classify_runner_results_with_records(
    results: list[Any],
    *,
    path_name: str,
) -> tuple[list[SemanticBoundaryTaxonomyRecord], list[BoundaryFailure]]:
    records: list[SemanticBoundaryTaxonomyRecord] = []
    failures: list[BoundaryFailure] = []
    for result in results:
        sample_failures = classify_runner_result(result)
        records.append(
            build_taxonomy_record(
                result=result,
                failures=sample_failures,
                path_name=path_name,
            )
        )
        failures.extend(sample_failures)
    return records, failures


def build_taxonomy_record(
    *,
    result: Any,
    failures: list[BoundaryFailure],
    path_name: str = "",
) -> SemanticBoundaryTaxonomyRecord:
    failure_count = len(failures)
    return SemanticBoundaryTaxonomyRecord(
        sample_id=_sample_id(result),
        path_name=path_name,
        taxonomy_status="failure_detected" if failure_count else "clean_no_failure",
        failure_count=failure_count,
        blocking=bool(failure_count),
        failures=list(failures),
    )


def write_taxonomy_results(
    records: list[SemanticBoundaryTaxonomyRecord],
    *,
    path_name: str,
    output_dir: Path = TAXONOMY_OUTPUT_DIR,
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{path_name.replace('-', '_')}_semantic_boundary_taxonomy.jsonl"
    with output_file.open("w", encoding="utf-8") as file_obj:
        for record in records:
            file_obj.write(json.dumps(asdict(record), ensure_ascii=False) + "\n")
    return output_file
