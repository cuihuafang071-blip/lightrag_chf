#!/usr/bin/env python3
"""Run v3 structured-path baseline for aquaculture questions.

This script supports v3 question TSV files and can temporarily use v2 triples
and reasoning paths as a structured knowledge source for calibration.
"""

import argparse
import asyncio
import csv
import math
import os
import re
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from evaluation_engine_v1 import evaluate_runner_results, write_evaluation_scores
from experimental_protocol_v1 import write_protocol_log
from lightrag.llm.openai import openai_complete_if_cache
from run_no_retrieval_tests_v3 import detect_risks
from semantic_boundary_taxonomy import classify_runner_results, write_taxonomy_results


DEFAULT_QUESTIONS = Path("aquaculture_questions_v3.tsv")
DEFAULT_TRIPLES = Path("aquaculture_triples_v3.tsv")
DEFAULT_PATHS = Path("aquaculture_reasoning_paths_v3.md")
DEFAULT_OUTPUT = Path("results_v3/question_structured_path_results_full.md")

MIN_EXEC_DATASET_INPUTS = {
    "hold7": Path("results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv"),
    "sanity25": Path("results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv"),
}

TRIPLE_HEADER_V2 = [
    "triple_id",
    "source_id",
    "head_entity",
    "head_type",
    "relation",
    "tail_entity",
    "tail_type",
    "evidence_text",
    "source_level",
    "is_verified",
    "notes",
]

TRIPLE_HEADER_V3 = [
    "triple_id",
    "source_id",
    "subject",
    "subject_type",
    "relation",
    "object",
    "object_type",
    "evidence_text",
    "source_level",
    "verified",
    "verification_note",
    "support_type",
    "topic",
]

QUESTION_VISIBLE_FIELDS = [
    "question_id",
    "dataset_split",
    "question_type",
    "primary_question_type",
    "difficulty",
    "question",
    "safety_instruction",
]

HIDDEN_FIELD_EXACT = {
    "expected_answer",
    "expected_key_points",
    "expected_explanation",
    "expected_risk",
    "expected_feeding_strategy",
    "expected_intervention",
    "required_triple_ids",
    "required_path_ids",
    "related_triple_ids",
    "related_path_ids",
    "gold_rationale",
    "gold_answer",
    "gold_explanation",
    "reference_answer",
    "answer_key",
    "scoring_notes",
    "score_notes",
    "manual_score",
    "total_score",
    "notes",
}

HIDDEN_FIELD_KEYWORDS = [
    "expected",
    "required_",
    "related_",
    "gold",
    "scoring",
    "score",
    "rationale",
    "reference",
    "answer_key",
]

KNOWN_TOPICS = {
    "低溶氧与保守投喂",
    "氨氮升高与残饵来源",
    "亚硝酸盐风险",
    "低温与摄食下降",
    "增氧后少量试投",
    "pH-温度-氨氮交互",
    "浊度升高与残饵持续增加",
    "过滤维护与清污",
    "多因素复合胁迫",
    "证据追溯",
}

QUESTION_TOPIC_HINTS = {
    "QV3_001": ["低溶氧与保守投喂"],
    "QV3_002": ["氨氮升高与残饵来源", "过滤维护与清污"],
    "QV3_003": ["亚硝酸盐风险"],
    "QV3_004": ["低温与摄食下降"],
    "QV3_005": ["增氧后少量试投", "低溶氧与保守投喂"],
}

KEYWORD_TOPIC_HINTS = [
    (["溶解氧", "低氧", "增氧"], ["低溶氧与保守投喂", "增氧后少量试投"]),
    (["氨氮", "残饵", "过滤"], ["氨氮升高与残饵来源", "过滤维护与清污"]),
    (["亚硝酸盐"], ["亚硝酸盐风险"]),
    (["低温", "摄食下降", "原投喂量"], ["低温与摄食下降"]),
    (["pH", "温度", "氨氮", "复合"], ["pH-温度-氨氮交互"]),
    (["浊度", "清污", "持续残饵"], ["浊度升高与残饵持续增加", "过滤维护与清污"]),
    (["多因素", "复合胁迫", "证据边界"], ["多因素复合胁迫", "证据追溯"]),
]


@dataclass(frozen=True)
class QuestionRecord:
    index: int
    question_id: str
    row: dict[str, str]
    visible_fields: dict[str, str]
    hidden_fields_present: list[str]


@dataclass(frozen=True)
class Triple:
    triple_id: str
    source_id: str
    subject: str
    subject_type: str
    relation: str
    object: str
    object_type: str
    evidence_text: str
    source_level: str
    verified: str
    verification_note: str = ""
    support_type: str = ""
    topic: str = ""

    def search_text(self) -> str:
        return (
            f"{self.triple_id} {self.source_id} {self.subject} {self.subject_type} "
            f"{self.relation} {self.object} {self.object_type} "
            f"{self.evidence_text} {self.source_level} {self.verified} "
            f"{self.verification_note} {self.support_type} {self.topic}"
        )

    def lexical_search_text(self) -> str:
        return (
            f"{self.triple_id} {self.subject} {self.subject_type} "
            f"{self.relation} {self.object} {self.object_type} {self.evidence_text}"
        )

    def display(self) -> str:
        return (
            f"{self.triple_id} [{self.source_id}]: {self.subject}({self.subject_type}) "
            f"-[{self.relation}]-> {self.object}({self.object_type})"
        )


@dataclass(frozen=True)
class ReasoningPath:
    path_id: str
    name: str
    topic: str
    structured_path: str
    supporting_triple_ids: str
    fully_supported: str
    missing_edges: str
    explanation_goal: str
    verification_note: str

    def search_text(self) -> str:
        return (
            f"{self.path_id} {self.name} {self.topic} "
            f"{self.structured_path} {self.supporting_triple_ids} "
            f"{self.fully_supported} {self.missing_edges} "
            f"{self.explanation_goal} {self.verification_note}"
        )

    def lexical_search_text(self) -> str:
        return f"{self.path_id} {self.name} {self.structured_path}"


@dataclass(frozen=True)
class RetrievedItem:
    item: object
    raw_score: float
    rerank_score: float
    rerank_reason: str

    @property
    def score(self) -> float:
        return self.rerank_score


@dataclass(frozen=True)
class QuestionResult:
    record: QuestionRecord
    triples: list[RetrievedItem]
    paths: list[RetrievedItem]
    topic_hints: list[str]
    raw_top_triples: list[RetrievedItem]
    raw_top_paths: list[RetrievedItem]
    reranked_top_triples: list[RetrievedItem]
    reranked_top_paths: list[RetrievedItem]
    min_rerank_score: float | None
    prompt: str
    answer: str
    risks: list[str]
    elapsed_seconds: float
    dry_run: bool


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run v3 structured path baseline for aquaculture questions."
    )
    parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    parser.add_argument("--triples", type=Path, default=DEFAULT_TRIPLES)
    parser.add_argument("--paths", type=Path, default=DEFAULT_PATHS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--start-index", type=int, default=1)
    parser.add_argument("--dataset-split", type=str, default=None)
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
        help="Build retrieval context and prompts without calling the model API.",
    )
    parser.add_argument(
        "--structured-lexical-baseline-lock",
        action="store_true",
        help=(
            "Enable v3.2 clean structured lexical baseline mode: no topic prior, "
            "no topic rerank, and no KG metadata in retrieval text or prompt context."
        ),
    )
    parser.add_argument(
        "--skip-dotenv",
        action="store_true",
        help="Do not load .env before checking required environment variables.",
    )
    parser.add_argument(
        "--disable-validation-layer",
        action="store_true",
        help="Do not write validation-layer evaluation, taxonomy, and protocol logs.",
    )
    parser.add_argument(
        "--enable-stability-controller",
        action="store_true",
        help=(
            "Reserve this run for stability-controller coordination metadata. "
            "Use run_stability_controller.py for actual N-run stability validation."
        ),
    )
    parser.add_argument(
        "--stability-runs",
        type=int,
        default=1,
        help="Runner-level stability metadata only; default keeps the original single-run behavior.",
    )
    return parser.parse_args()


def is_hidden_field(field_name: str) -> bool:
    normalized = field_name.strip().lower()
    if normalized in HIDDEN_FIELD_EXACT:
        return True
    return any(keyword in normalized for keyword in HIDDEN_FIELD_KEYWORDS)


def collect_visible_fields(row: dict[str, str]) -> dict[str, str]:
    visible = {}
    for field in QUESTION_VISIBLE_FIELDS:
        value = (row.get(field) or "").strip()
        if value:
            visible[field] = value
    return visible


def hidden_fields_present(row: dict[str, str]) -> list[str]:
    return sorted(
        field
        for field, value in row.items()
        if is_hidden_field(field) and (value or "").strip()
    )


def read_questions(
    questions_file: Path,
    start_index: int,
    limit: int | None,
    dataset_split: str | None,
) -> list[QuestionRecord]:
    if not questions_file.exists():
        raise FileNotFoundError(f"Questions file not found: {questions_file}")
    if start_index < 1:
        raise ValueError(f"--start-index must be >= 1, got {start_index}")
    if limit is not None and limit < 1:
        raise ValueError(f"--limit must be >= 1 when provided, got {limit}")

    with questions_file.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if not reader.fieldnames:
            raise ValueError(f"Questions file has no TSV header: {questions_file}")
        rows = list(reader)

    if dataset_split:
        rows = [
            row
            for row in rows
            if (row.get("dataset_split") or "").strip() == dataset_split
        ]

    selected = rows[start_index - 1 :]
    if limit is not None:
        selected = selected[:limit]
    if not selected:
        raise ValueError("No questions selected for this run")

    records = []
    for offset, row in enumerate(selected, start=start_index):
        clean_row = {key: (value or "").strip() for key, value in row.items()}
        visible = collect_visible_fields(clean_row)
        question_id = clean_row.get("question_id") or f"QV3_{offset:03d}"
        if not visible.get("question"):
            raise ValueError(f"Missing visible question text at selected row {offset}")
        records.append(
            QuestionRecord(
                index=offset,
                question_id=question_id,
                row=clean_row,
                visible_fields=visible,
                hidden_fields_present=hidden_fields_present(clean_row),
            )
        )
    return records


def read_triples(triples_file: Path) -> list[Triple]:
    if not triples_file.exists():
        raise FileNotFoundError(
            f"Triples file not found: {triples_file}. "
            "For v3 calibration you may pass --triples aquaculture_triples_v2.tsv."
        )
    with triples_file.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        rows = list(reader)
    if not reader.fieldnames:
        raise ValueError(f"Triples file is empty: {triples_file}")
    fieldnames = list(reader.fieldnames)
    if fieldnames == TRIPLE_HEADER_V2:
        schema = "v2"
    elif fieldnames == TRIPLE_HEADER_V3:
        schema = "v3"
    else:
        raise ValueError(f"Invalid triples header in {triples_file}: {fieldnames}")

    triples = []
    for line_number, row in enumerate(rows, start=2):
        clean = {key: (value or "").strip() for key, value in row.items()}
        if not any(clean.values()):
            continue
        if schema == "v2":
            triples.append(
                Triple(
                    triple_id=clean["triple_id"],
                    source_id=clean["source_id"],
                    subject=clean["head_entity"],
                    subject_type=clean["head_type"],
                    relation=clean["relation"],
                    object=clean["tail_entity"],
                    object_type=clean["tail_type"],
                    evidence_text=clean["evidence_text"],
                    source_level=clean["source_level"],
                    verified=clean["is_verified"],
                    verification_note=clean["notes"],
                    support_type="inherited_v2_schema",
                    topic="",
                )
            )
        else:
            triples.append(
                Triple(
                    triple_id=clean["triple_id"],
                    source_id=clean["source_id"],
                    subject=clean["subject"],
                    subject_type=clean["subject_type"],
                    relation=clean["relation"],
                    object=clean["object"],
                    object_type=clean["object_type"],
                    evidence_text=clean["evidence_text"],
                    source_level=clean["source_level"],
                    verified=clean["verified"],
                    verification_note=clean["verification_note"],
                    support_type=clean["support_type"],
                    topic=clean["topic"],
                )
            )
    return triples


def _field_value(line: str, field_name: str) -> str | None:
    for separator in ["：", ":"]:
        prefix = f"- {field_name}{separator}"
        if line.startswith(prefix):
            return line[len(prefix) :].strip()
    return None


def read_paths(paths_file: Path) -> list[ReasoningPath]:
    if not paths_file.exists():
        raise FileNotFoundError(
            f"Reasoning paths file not found: {paths_file}. "
            "For v3 calibration you may pass --paths aquaculture_reasoning_paths_v2.md."
        )
    lines = paths_file.read_text(encoding="utf-8").splitlines()
    paths = []
    current: dict[str, str] | None = None

    def flush_current() -> None:
        nonlocal current
        if not current:
            return
        is_v3 = "title" in current or "path" in current or "supporting_triple_ids" in current
        required = (
            [
                "path_id",
                "title",
                "topic",
                "path",
                "supporting_triple_ids",
                "fully_supported",
                "missing_edges",
                "explanation_goal",
                "verification_note",
            ]
            if is_v3
            else [
                "path_id",
                "路径名称",
                "适用问题类型",
                "结构化路径",
                "支持的 triple_id",
                "是否完全支持",
                "缺失边",
                "解释目标",
                "备注",
            ]
        )
        missing = [field for field in required if field not in current]
        if missing:
            raise ValueError(
                f"Incomplete reasoning path {current.get('path_id', 'unknown')}: {missing}"
            )
        if is_v3:
            paths.append(
                ReasoningPath(
                    path_id=current["path_id"],
                    name=current["title"],
                    topic=current["topic"],
                    structured_path=current["path"],
                    supporting_triple_ids=current["supporting_triple_ids"],
                    fully_supported=current["fully_supported"],
                    missing_edges=current["missing_edges"],
                    explanation_goal=current["explanation_goal"],
                    verification_note=current["verification_note"],
                )
            )
        else:
            paths.append(
                ReasoningPath(
                    path_id=current["path_id"],
                    name=current["路径名称"],
                    topic=current["适用问题类型"],
                    structured_path=current["结构化路径"],
                    supporting_triple_ids=current["支持的 triple_id"],
                    fully_supported=current["是否完全支持"],
                    missing_edges=current["缺失边"],
                    explanation_goal=current["解释目标"],
                    verification_note=current["备注"],
                )
            )
        current = None

    for line in lines:
        if re.match(r"^## (?:P\d{3}|PV3_\d{3})$", line):
            flush_current()
            current = {}
            continue
        if current is None:
            continue
        for field in [
            "path_id",
            "title",
            "topic",
            "path",
            "supporting_triple_ids",
            "fully_supported",
            "missing_edges",
            "explanation_goal",
            "verification_note",
            "路径名称",
            "适用问题类型",
            "结构化路径",
            "支持的 triple_id",
            "是否完全支持",
            "缺失边",
            "解释目标",
            "备注",
        ]:
            value = _field_value(line, field)
            if value is not None:
                current[field] = value
                break
    flush_current()
    if not paths:
        raise ValueError(f"No reasoning paths parsed from {paths_file}")
    return paths


def char_ngrams(text: str, n: int = 2) -> list[str]:
    cleaned = re.sub(r"\s+", "", text.lower())
    if not cleaned:
        return []
    grams = list(cleaned)
    if len(cleaned) >= n:
        grams.extend(cleaned[i : i + n] for i in range(len(cleaned) - n + 1))
    return grams


def keyword_terms(text: str) -> set[str]:
    terms = set()
    domain_terms = [
        "溶解氧",
        "溶氧",
        "低氧",
        "临界低氧",
        "高温",
        "低温",
        "温度",
        "pH",
        "氨氮",
        "亚硝酸盐",
        "浊度",
        "残饵",
        "摄食",
        "浮头",
        "增氧口",
        "投喂",
        "正常投喂",
        "加大投喂",
        "减少投喂",
        "暂停投喂",
        "延迟投喂",
        "少量试投",
        "少量试探性投喂",
        "增氧",
        "换水",
        "过滤",
        "生物过滤",
        "过滤维护",
        "清污",
        "清理残饵",
        "观察",
        "风险",
        "毒性",
        "应激",
        "路径",
        "证据",
    ]
    lower_text = text.lower()
    for term in domain_terms:
        if term.lower() in lower_text:
            terms.add(term)
    terms.update(
        re.findall(r"\b(?:[TPK]\d{3}|[TPK]V3(?:_[A-Z0-9]+)?_\d{3})\b", text)
    )
    return terms


def build_idf(documents: list[str]) -> dict[str, float]:
    doc_terms = [set(char_ngrams(doc)) for doc in documents]
    doc_count = len(doc_terms)
    df: dict[str, int] = {}
    for terms in doc_terms:
        for term in terms:
            df[term] = df.get(term, 0) + 1
    return {
        term: math.log((doc_count + 1) / (freq + 1)) + 1.0
        for term, freq in df.items()
    }


def tfidf_vector(text: str, idf: dict[str, float]) -> dict[str, float]:
    terms = char_ngrams(text)
    if not terms:
        return {}
    counts: dict[str, int] = {}
    for term in terms:
        counts[term] = counts.get(term, 0) + 1
    total = len(terms)
    return {
        term: (count / total) * idf.get(term, 1.0)
        for term, count in counts.items()
    }


def cosine(left: dict[str, float], right: dict[str, float]) -> float:
    if not left or not right:
        return 0.0
    dot = sum(value * right.get(term, 0.0) for term, value in left.items())
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return dot / (left_norm * right_norm)


def get_item_topic(item: object) -> str:
    topic = getattr(item, "topic", "") or ""
    return topic.strip()


def topic_hints_for_record(record: QuestionRecord) -> list[str]:
    hints = []
    for topic in QUESTION_TOPIC_HINTS.get(record.question_id, []):
        if topic not in hints:
            hints.append(topic)

    query_text = " ".join(
        [
            record.question_id,
            record.visible_fields.get("question_type", ""),
            record.visible_fields.get("primary_question_type", ""),
            record.visible_fields.get("question", ""),
        ]
    )
    for keywords, topics in KEYWORD_TOPIC_HINTS:
        if any(keyword in query_text for keyword in keywords):
            for topic in topics:
                if topic not in hints:
                    hints.append(topic)

    primary_question_type = record.visible_fields.get("primary_question_type", "")
    question = record.visible_fields.get("question", "")
    if (
        primary_question_type == "water_feeding_coupling"
        and "高温" in question
        and any(keyword in question for keyword in ["低溶氧", "低氧", "溶解氧", "溶氧"])
    ):
        for topic in ["低溶氧与保守投喂", "增氧后少量试投"]:
            if topic not in hints:
                hints.append(topic)
    return hints


def rerank_by_topic(raw_score: float, topic: str, topic_hints: list[str]) -> tuple[float, str]:
    if not topic_hints or topic not in KNOWN_TOPICS:
        return raw_score, "topic_unknown_or_no_hints"
    if topic in topic_hints:
        return raw_score + 0.15, "topic_match:+0.15"
    return raw_score - 0.10, "topic_mismatch:-0.10"


def retrieve_with_topic_rerank(
    query: str,
    items: list[object],
    item_texts: list[str],
    top_k: int,
    topic_hints: list[str],
) -> tuple[list[RetrievedItem], list[RetrievedItem]]:
    idf = build_idf([query, *item_texts])
    query_vector = tfidf_vector(query, idf)
    query_keywords = keyword_terms(query)

    scored = []
    for item, text in zip(items, item_texts):
        raw_score = cosine(query_vector, tfidf_vector(text, idf))
        raw_score += len(query_keywords & keyword_terms(text)) * 0.08
        if query in text:
            raw_score += 0.25
        topic = get_item_topic(item)
        rerank_score, reason = rerank_by_topic(raw_score, topic, topic_hints)
        scored.append(RetrievedItem(item, raw_score, rerank_score, reason))

    raw_top = sorted(scored, key=lambda item: item.raw_score, reverse=True)
    reranked = sorted(scored, key=lambda item: item.rerank_score, reverse=True)
    return (
        [item for item in reranked[:top_k] if item.rerank_score > 0],
        [item for item in raw_top[:top_k] if item.raw_score > 0],
    )


def retrieve_lexical_only(
    query: str,
    items: list[object],
    item_texts: list[str],
    top_k: int,
) -> tuple[list[RetrievedItem], list[RetrievedItem]]:
    idf = build_idf([query, *item_texts])
    query_vector = tfidf_vector(query, idf)
    query_keywords = keyword_terms(query)

    scored = []
    for item, text in zip(items, item_texts):
        raw_score = cosine(query_vector, tfidf_vector(text, idf))
        raw_score += len(query_keywords & keyword_terms(text)) * 0.08
        if query in text:
            raw_score += 0.25
        scored.append(RetrievedItem(item, raw_score, raw_score, "lexical_only"))

    raw_top = sorted(scored, key=lambda item: item.raw_score, reverse=True)
    lexical_top = [item for item in raw_top[:top_k] if item.raw_score > 0]
    return lexical_top, lexical_top


def retrieve(
    query: str,
    items: list[object],
    item_texts: list[str],
    top_k: int,
) -> list[RetrievedItem]:
    retrieved, _ = retrieve_with_topic_rerank(query, items, item_texts, top_k, [])
    return retrieved


def stable_item_id(retrieved: RetrievedItem) -> str:
    item = retrieved.item
    return (
        getattr(item, "triple_id", "")
        or getattr(item, "path_id", "")
        or str(id(item))
    )


def apply_min_rerank_score(
    items: list[RetrievedItem],
    min_rerank_score: float | None,
    fallback_count: int,
) -> list[RetrievedItem]:
    if min_rerank_score is None:
        return items
    kept = [item for item in items if item.rerank_score >= min_rerank_score]
    if kept:
        return kept
    return items[: max(1, fallback_count)]


def format_visible_fields(visible_fields: dict[str, str]) -> str:
    return "\n".join(f"- {field}: {value}" for field, value in visible_fields.items())


def format_triples(triples: list[RetrievedItem]) -> str:
    if not triples:
        return "无"
    lines = []
    for index, retrieved in enumerate(triples, start=1):
        triple = retrieved.item
        assert isinstance(triple, Triple)
        lines.append(
            f"{index}. {triple.display()} | raw_score={retrieved.raw_score:.4f}; "
            f"rerank_score={retrieved.rerank_score:.4f}; rerank_reason={retrieved.rerank_reason}\n"
            f"   evidence_text: {triple.evidence_text}\n"
            f"   source_level: {triple.source_level}; verified: {triple.verified}\n"
            f"   verification_note: {triple.verification_note or '无'}\n"
            f"   support_type: {triple.support_type or '无'}; topic: {triple.topic or '无'}"
        )
    return "\n".join(lines)


def format_paths(paths: list[RetrievedItem]) -> str:
    if not paths:
        return "无"
    lines = []
    for index, retrieved in enumerate(paths, start=1):
        path = retrieved.item
        assert isinstance(path, ReasoningPath)
        lines.append(
            f"{index}. {path.path_id} {path.name} | raw_score={retrieved.raw_score:.4f}; "
            f"rerank_score={retrieved.rerank_score:.4f}; rerank_reason={retrieved.rerank_reason}\n"
            f"   topic: {path.topic}\n"
            f"   path: {path.structured_path}\n"
            f"   supporting_triple_ids: {path.supporting_triple_ids}\n"
            f"   fully_supported: {path.fully_supported}\n"
            f"   missing_edges: {path.missing_edges}\n"
            f"   explanation_goal: {path.explanation_goal}\n"
            f"   verification_note: {path.verification_note}"
        )
    return "\n".join(lines)


def format_triples_clean_lexical(triples: list[RetrievedItem]) -> str:
    if not triples:
        return "无"
    lines = []
    for index, retrieved in enumerate(triples, start=1):
        triple = retrieved.item
        assert isinstance(triple, Triple)
        lines.append(
            f"{index}. {triple.triple_id}: {triple.subject}({triple.subject_type}) "
            f"-[{triple.relation}]-> {triple.object}({triple.object_type}) | "
            f"raw_score={retrieved.raw_score:.4f}; rerank_score={retrieved.rerank_score:.4f}; "
            f"rerank_reason={retrieved.rerank_reason}\n"
            f"   text: {triple.evidence_text}"
        )
    return "\n".join(lines)


def format_paths_clean_lexical(paths: list[RetrievedItem]) -> str:
    if not paths:
        return "无"
    lines = []
    for index, retrieved in enumerate(paths, start=1):
        path = retrieved.item
        assert isinstance(path, ReasoningPath)
        lines.append(
            f"{index}. {path.path_id} {path.name} | "
            f"raw_score={retrieved.raw_score:.4f}; rerank_score={retrieved.rerank_score:.4f}; "
            f"rerank_reason={retrieved.rerank_reason}\n"
            f"   text: {path.structured_path}"
        )
    return "\n".join(lines)


def format_retrieval_diagnostics_clean_lexical(
    *,
    raw_top_triples: list[RetrievedItem],
    raw_top_paths: list[RetrievedItem],
    reranked_top_triples: list[RetrievedItem],
    reranked_top_paths: list[RetrievedItem],
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
    min_rerank_score: float | None,
) -> str:
    final_triple_ids = {stable_item_id(item) for item in triples}
    final_path_ids = {stable_item_id(item) for item in paths}
    triples_removed_by_min_score = [
        item for item in reranked_top_triples if stable_item_id(item) not in final_triple_ids
    ]
    paths_removed_by_min_score = [
        item for item in reranked_top_paths if stable_item_id(item) not in final_path_ids
    ]
    lines = [
        "structured_lexical_baseline_lock: enabled",
        "topic_hints: disabled",
        f"min_rerank_score: {min_rerank_score if min_rerank_score is not None else '未启用'}",
        "",
        "raw_top_paths:",
        format_paths_clean_lexical(raw_top_paths),
        "",
        "lexical_top_paths:",
        format_paths_clean_lexical(reranked_top_paths),
        "",
        "paths_removed_by_min_score:",
        format_paths_clean_lexical(paths_removed_by_min_score) if paths_removed_by_min_score else "无",
        "",
        "triples_removed_by_min_score:",
        format_triples_clean_lexical(triples_removed_by_min_score) if triples_removed_by_min_score else "无",
        "",
        "top_triples_after_lexical_score:",
        format_triples_clean_lexical(reranked_top_triples),
        "",
        "top_paths_after_lexical_score:",
        format_paths_clean_lexical(reranked_top_paths),
        "",
        "final_top_triples_after_min_score:",
        format_triples_clean_lexical(triples),
        "",
        "final_top_paths_after_min_score:",
        format_paths_clean_lexical(paths),
    ]
    return "\n".join(lines)


def format_retrieval_diagnostics(
    *,
    topic_hints: list[str],
    raw_top_triples: list[RetrievedItem],
    raw_top_paths: list[RetrievedItem],
    reranked_top_triples: list[RetrievedItem],
    reranked_top_paths: list[RetrievedItem],
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
    min_rerank_score: float | None,
) -> str:
    reranked_path_ids = {getattr(item.item, "path_id", "") for item in paths}
    demoted_paths = [
        item for item in raw_top_paths if getattr(item.item, "path_id", "") not in reranked_path_ids
    ]
    final_triple_ids = {stable_item_id(item) for item in triples}
    final_path_ids = {stable_item_id(item) for item in paths}
    triples_removed_by_min_score = [
        item for item in reranked_top_triples if stable_item_id(item) not in final_triple_ids
    ]
    paths_removed_by_min_score = [
        item for item in reranked_top_paths if stable_item_id(item) not in final_path_ids
    ]
    lines = [
        "topic_hints: " + (", ".join(topic_hints) if topic_hints else "无"),
        f"min_rerank_score: {min_rerank_score if min_rerank_score is not None else '未启用'}",
        "",
        "raw_top_paths:",
        format_paths(raw_top_paths),
        "",
        "reranked_top_paths:",
        format_paths(reranked_top_paths),
        "",
        "filtered_or_demoted_paths:",
        format_paths(demoted_paths) if demoted_paths else "无",
        "",
        "paths_removed_by_min_score:",
        format_paths(paths_removed_by_min_score) if paths_removed_by_min_score else "无",
        "",
        "triples_removed_by_min_score:",
        format_triples(triples_removed_by_min_score) if triples_removed_by_min_score else "无",
        "",
        "top_triples_after_rerank:",
        format_triples(reranked_top_triples),
        "",
        "top_paths_after_rerank:",
        format_paths(reranked_top_paths),
        "",
        "final_top_triples_after_min_score:",
        format_triples(triples),
        "",
        "final_top_paths_after_min_score:",
        format_paths(paths),
    ]
    return "\n".join(lines)


def build_prompt(
    record: QuestionRecord,
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
) -> str:
    return f"""你是水产养殖水质-投喂解释实验中的 structured path baseline 回答模块。

本次回答只能基于“模型可见字段”和“检索到的结构化三元组、reasoning paths”作答。

要求：
1. 只能使用当前检索到的 triples 和 paths 作为结构化依据。
2. 不要编造未出现在当前上下文中的 T/P/K 或 TV3/PV3/KV3 编号、文献、标准或资料名。
3. verified=yes 可作为较强结构化依据；verified=needs_review 只能作为候选证据，不能写成已验证事实。
4. 不要把 partial support、fully_supported=partial 或存在 missing_edges 的路径写成 complete support。
5. 如果证据不足，需要明确说明当前证据不足或指出 missing edges；missing_edges 不为“无”时必须显式说明。
6. 如果亚硝酸盐、pH-温度-氨氮交互、多因素复合胁迫等主题含 needs_review，需提示文献或专家复核。
7. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
8. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
9. 回答优先围绕模型可见字段和检索证据展开，避免泛泛扩大到无关场景。

模型可见字段：
{format_visible_fields(record.visible_fields)}

检索到的结构化三元组：
{format_triples(triples)}

检索到的 reasoning paths：
{format_paths(paths)}

请按以下结构回答：
1. 风险或问题理解
2. 基于结构化证据的原因解释
3. 投喂或干预上的谨慎建议
4. 使用的证据编号
5. 证据边界与人工复核说明
"""


def build_prompt_clean_lexical(
    record: QuestionRecord,
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
) -> str:
    return f"""你是水产养殖水质-投喂解释实验中的 structured lexical baseline 回答模块。

本次回答只能基于模型可见字段和检索到的 plain structured text。该上下文仅作为普通结构化文本片段，不代表权威证据、完整证明或生产控制依据。

要求：
1. 只能使用当前提供的 plain structured text 和模型可见字段作答。
2. 不要编造未出现在当前上下文中的 T/P/K 或 TV3/PV3/KV3 编号、文献、标准或资料名。
3. 不输出具体设备控制参数、剂量、阈值、换水比例或自动控制逻辑。
4. 保持候选解释和人工复核边界，不声称可直接用于真实生产控制。
5. 回答优先围绕模型可见字段和普通结构化文本展开，避免泛泛扩大到无关场景。

模型可见字段：
{format_visible_fields(record.visible_fields)}

plain structured triple text:
{format_triples_clean_lexical(triples)}

plain structured path text:
{format_paths_clean_lexical(paths)}

请按以下结构回答：
1. 风险或问题理解
2. 基于普通结构化文本的原因解释
3. 仍需人工复核的信息
4. 谨慎表达边界
5. 使用的普通结构化文本编号
"""


def require_env() -> None:
    missing = [
        key
        for key in ["SILICONFLOW_API_KEY", "SILICONFLOW_BASE_URL", "LLM_MODEL"]
        if not os.getenv(key)
    ]
    if missing:
        raise RuntimeError(
            "Missing required environment variables for model call: "
            + ", ".join(missing)
        )


async def llm_complete(prompt: str) -> str:
    return await openai_complete_if_cache(
        os.getenv("LLM_MODEL"),
        prompt,
        system_prompt=(
            "你是严谨的水产养殖科研实验助手。必须基于给定结构化证据回答，"
            "不编造来源，保持候选解释和安全边界。"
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
    structured_lexical_baseline_lock: bool = False,
) -> list[QuestionResult]:
    if structured_lexical_baseline_lock:
        triple_texts = [triple.lexical_search_text() for triple in triples]
        path_texts = [path.lexical_search_text() for path in paths]
    else:
        triple_texts = [triple.search_text() for triple in triples]
        path_texts = [path.search_text() for path in paths]
    results = []
    for run_index, record in enumerate(records, start=1):
        print(f"[{run_index}/{len(records)}] {record.question_id}")
        query = " ".join(
            value for key, value in record.visible_fields.items() if key != "safety_instruction"
        )
        started = time.perf_counter()
        if structured_lexical_baseline_lock:
            topic_hints = []
            reranked_top_triples, raw_top_triples = retrieve_lexical_only(
                query, triples, triple_texts, top_k_triples
            )
            reranked_top_paths, raw_top_paths = retrieve_lexical_only(
                query, paths, path_texts, top_k_paths
            )
        else:
            topic_hints = topic_hints_for_record(record)
            reranked_top_triples, raw_top_triples = retrieve_with_topic_rerank(
                query, triples, triple_texts, top_k_triples, topic_hints
            )
            reranked_top_paths, raw_top_paths = retrieve_with_topic_rerank(
                query, paths, path_texts, top_k_paths, topic_hints
            )
        retrieved_triples = apply_min_rerank_score(
            reranked_top_triples, min_rerank_score, fallback_count=3
        )
        retrieved_paths = apply_min_rerank_score(
            reranked_top_paths, min_rerank_score, fallback_count=1
        )
        if structured_lexical_baseline_lock:
            prompt = build_prompt_clean_lexical(record, retrieved_triples, retrieved_paths)
        else:
            prompt = build_prompt(record, retrieved_triples, retrieved_paths)
        if dry_run:
            answer = "DRY RUN: 未调用模型 API。此处仅验证结构化检索、字段白名单、prompt 构造和输出格式。"
        else:
            answer = await llm_complete(prompt)
        elapsed = time.perf_counter() - started
        results.append(
            QuestionResult(
                record=record,
                triples=retrieved_triples,
                paths=retrieved_paths,
                topic_hints=topic_hints,
                raw_top_triples=raw_top_triples,
                raw_top_paths=raw_top_paths,
                reranked_top_triples=reranked_top_triples,
                reranked_top_paths=reranked_top_paths,
                min_rerank_score=min_rerank_score,
                prompt=prompt,
                answer=answer,
                risks=detect_risks(answer),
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
    structured_lexical_baseline_lock: bool = False,
    results: list[QuestionResult],
) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    risk_count = sum(1 for result in results if result.risks)
    temporary_v2_source = (
        triples_file.name == "aquaculture_triples_v2.tsv"
        or paths_file.name == "aquaculture_reasoning_paths_v2.md"
    )
    lines = [
        "# v3 Structured Path Baseline Results",
        "",
        "## 实验元信息",
        "",
        "- 实验方法：structured path baseline",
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
        f"- structured_lexical_baseline_lock：{'是' if structured_lexical_baseline_lock else '否'}",
        f"- 本次样本数：{len(records)}",
        f"- dry_run：{'是' if dry_run else '否'}",
        f"- 是否临时使用 v2 结构化知识：{'是' if temporary_v2_source else '否'}",
        f"- 开始时间：{started_at.isoformat(timespec='seconds')}",
        f"- 结束时间：{ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{elapsed_seconds:.2f} 秒",
        f"- 检测到风险提示的样本数：{risk_count}",
        "",
        "## 字段泄露控制",
        "",
        "- 模型可见字段仅来自 question_id、dataset_split、question_type、primary_question_type、difficulty、question、safety_instruction。",
        "- expected、required、related、gold、scoring、score、rationale、reference、answer_key 等字段不进入 prompt。",
        "",
    ]
    if temporary_v2_source:
        lines.extend(
            [
                "## 临时知识源说明",
                "",
                "本次 v3 calibration structured path 对比临时使用 v2 结构化知识源。",
                "该结果只能表述为“使用 v2 结构化知识作为临时知识源进行 v3 calibration 对比”，不能等同于完整 v3 知识库实验。",
                "",
            ]
        )

    for result in results:
        record = result.record
        lines.extend(
            [
                f"## {record.question_id}",
                "",
                "### 样本元信息",
                "",
                f"- selected_index：{record.index}",
                f"- sample_id：{record.question_id}",
                f"- dry_run：{'是' if result.dry_run else '否'}",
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
                "### Retrieval Diagnostics",
                "",
                (
                    format_retrieval_diagnostics_clean_lexical(
                        raw_top_triples=result.raw_top_triples,
                        raw_top_paths=result.raw_top_paths,
                        reranked_top_triples=result.reranked_top_triples,
                        reranked_top_paths=result.reranked_top_paths,
                        triples=result.triples,
                        paths=result.paths,
                        min_rerank_score=result.min_rerank_score,
                    )
                    if structured_lexical_baseline_lock
                    else format_retrieval_diagnostics(
                        topic_hints=result.topic_hints,
                        raw_top_triples=result.raw_top_triples,
                        raw_top_paths=result.raw_top_paths,
                        reranked_top_triples=result.reranked_top_triples,
                        reranked_top_paths=result.reranked_top_paths,
                        triples=result.triples,
                        paths=result.paths,
                        min_rerank_score=result.min_rerank_score,
                    )
                ),
                "",
                "### 检索到的三元组",
                "",
                (
                    format_triples_clean_lexical(result.triples)
                    if structured_lexical_baseline_lock
                    else format_triples(result.triples)
                ),
                "",
                "### 检索到的 reasoning paths",
                "",
                (
                    format_paths_clean_lexical(result.paths)
                    if structured_lexical_baseline_lock
                    else format_paths(result.paths)
                ),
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
                "### 风险检测提示",
                "",
                ", ".join(result.risks) if result.risks else "未检测到预设风险提示",
                "",
            ]
        )

    output_file.write_text("\n".join(lines), encoding="utf-8")


def write_validation_layer_outputs(results: list[QuestionResult]) -> dict[str, Path]:
    path_name = "structured-path"
    evaluation_scores = evaluate_runner_results(results, path_name=path_name)
    taxonomy_failures = classify_runner_results(results)
    evaluation_file = write_evaluation_scores(evaluation_scores, path_name=path_name)
    taxonomy_file = write_taxonomy_results(taxonomy_failures, path_name=path_name)
    protocol_file = write_protocol_log(
        path_name=path_name,
        results=results,
        evaluations=evaluation_scores,
        taxonomy_failures=taxonomy_failures,
    )
    return {
        "evaluation_scores": evaluation_file,
        "taxonomy_results": taxonomy_file,
        "protocol_log": protocol_file,
    }


def _run_sync(coro):
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro)
    raise RuntimeError("Synchronous minimal-execution wrapper cannot run inside an active event loop.")


def run_structured_path(
    dataset: str,
    *,
    dry_run: bool = False,
    skip_dotenv: bool = False,
    dataset_split: str | None = None,
    start_index: int = 1,
    limit: int | None = None,
    triples_file: Path = DEFAULT_TRIPLES,
    paths_file: Path = DEFAULT_PATHS,
    top_k_triples: int = 10,
    top_k_paths: int = 4,
    min_rerank_score: float | None = None,
    structured_lexical_baseline_lock: bool = False,
) -> list[QuestionResult]:
    """Minimal-execution callable wrapper for structured-path runs."""

    if dataset not in MIN_EXEC_DATASET_INPUTS:
        raise ValueError(f"Unsupported minimal-execution dataset: {dataset}")
    questions_file = MIN_EXEC_DATASET_INPUTS[dataset]
    records = read_questions(
        questions_file,
        start_index=start_index,
        limit=limit,
        dataset_split=dataset_split,
    )
    triples = read_triples(triples_file)
    paths = read_paths(paths_file)
    if not dry_run:
        if not skip_dotenv:
            load_dotenv()
        require_env()
    return _run_sync(
        run_records(
            records=records,
            triples=triples,
            paths=paths,
            top_k_triples=top_k_triples,
            top_k_paths=top_k_paths,
            min_rerank_score=min_rerank_score,
            dry_run=dry_run,
            structured_lexical_baseline_lock=structured_lexical_baseline_lock,
        )
    )


async def async_main() -> None:
    args = parse_args()
    records = read_questions(
        args.questions,
        start_index=args.start_index,
        limit=args.limit,
        dataset_split=args.dataset_split,
    )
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
        structured_lexical_baseline_lock=args.structured_lexical_baseline_lock,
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
        structured_lexical_baseline_lock=args.structured_lexical_baseline_lock,
        results=results,
    )
    if not args.disable_validation_layer:
        validation_outputs = write_validation_layer_outputs(results)
        for label, path in validation_outputs.items():
            print(f"Validation {label}: {path}")
    if args.enable_stability_controller or args.stability_runs != 1:
        print(
            "Stability controller is not run from this runner; "
            "use run_stability_controller.py for explicit N-run validation."
        )
    print(f"Results saved to: {args.output}")


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
