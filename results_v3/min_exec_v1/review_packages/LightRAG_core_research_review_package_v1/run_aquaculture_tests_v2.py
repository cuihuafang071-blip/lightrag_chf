import argparse
import asyncio
import csv
import os
import re
import shutil
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

import numpy as np
from dotenv import load_dotenv

import lightrag
from lightrag import LightRAG, QueryParam
from lightrag.kg.json_doc_status_impl import JsonDocStatusStorage
from lightrag.llm.openai import openai_complete_if_cache, openai_embed
from lightrag.utils import EmbeddingFunc


load_dotenv()

WORKING_DIR = Path("rag_storage_aquaculture_v2")
KNOWLEDGE_FILE = Path("aquaculture_knowledge_v2.txt")
QUESTIONS_FILE = Path("test_questions_v2.tsv")
RUBRIC_FILE = Path("evaluation_rubric_v2.md")
RESULTS_DIR = Path("results_v2")
RESULT_FILE = RESULTS_DIR / "aquaculture_naive_v2_results.md"
QUERY_MODE = "naive"

QUESTION_HEADER = [
    "question_id",
    "category_code",
    "category_name",
    "question",
    "expected_key_points",
    "expected_risk",
    "expected_feeding_strategy",
    "expected_intervention",
    "required_triple_ids",
    "required_path_ids",
    "difficulty",
    "notes",
]

VALID_CATEGORIES = {
    "A": "单指标风险问题",
    "B": "多指标联动问题",
    "C": "摄食/残饵问题",
    "D": "冲突或临界问题",
    "E": "干预措施优先级问题",
    "F": "证据可追溯性问题",
}
VALID_DIFFICULTIES = {"easy", "medium", "hard"}


@dataclass(frozen=True)
class TestQuestion:
    question_id: str
    category_code: str
    category_name: str
    question: str
    expected_key_points: str
    expected_risk: str
    expected_feeding_strategy: str
    expected_intervention: str
    required_triple_ids: str
    required_path_ids: str
    difficulty: str
    notes: str


@dataclass(frozen=True)
class QuestionResult:
    index: int
    test_question: TestQuestion
    answer: str
    elapsed_seconds: float


async def llm_model_func(prompt, system_prompt=None, history_messages=None, **kwargs):
    if history_messages is None:
        history_messages = []
    return await openai_complete_if_cache(
        os.getenv("LLM_MODEL"),
        prompt,
        system_prompt=system_prompt,
        history_messages=history_messages,
        api_key=os.getenv("SILICONFLOW_API_KEY"),
        base_url=os.getenv("SILICONFLOW_BASE_URL"),
        **kwargs,
    )


async def embedding_func(texts: list[str]) -> np.ndarray:
    return await openai_embed(
        texts,
        model=os.getenv("EMBEDDING_MODEL"),
        api_key=os.getenv("SILICONFLOW_API_KEY"),
        base_url=os.getenv("SILICONFLOW_BASE_URL"),
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run aquaculture v2 LightRAG naive baseline tests."
    )
    parser.add_argument(
        "--clear-storage",
        action="store_true",
        help="Clear rag_storage_aquaculture_v2 before inserting the v2 knowledge base.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Run only the first N selected questions.",
    )
    parser.add_argument(
        "--start-index",
        type=int,
        default=1,
        help="Start from the Nth question in test_questions_v2.tsv, 1-based.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=RESULT_FILE,
        help=f"Write results to this Markdown file. Default: {RESULT_FILE}",
    )
    return parser.parse_args()


def require_env() -> None:
    missing = [
        key
        for key in [
            "SILICONFLOW_API_KEY",
            "SILICONFLOW_BASE_URL",
            "LLM_MODEL",
            "EMBEDDING_MODEL",
        ]
        if not os.getenv(key)
    ]
    if missing:
        raise RuntimeError(f"Missing required environment variables: {', '.join(missing)}")


def read_knowledge() -> str:
    if not KNOWLEDGE_FILE.exists():
        raise FileNotFoundError(f"Knowledge file not found: {KNOWLEDGE_FILE}")
    text = KNOWLEDGE_FILE.read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError(f"Knowledge file is empty: {KNOWLEDGE_FILE}")
    return text


def count_knowledge_items(knowledge_text: str) -> int:
    return len(re.findall(r"(?m)^K\d{3}\s+", knowledge_text))


def read_questions() -> list[TestQuestion]:
    if not QUESTIONS_FILE.exists():
        raise FileNotFoundError(f"Questions file not found: {QUESTIONS_FILE}")

    with QUESTIONS_FILE.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))

    if not rows:
        raise ValueError(f"Questions file is empty: {QUESTIONS_FILE}")
    if rows[0] != QUESTION_HEADER:
        raise ValueError(
            f"Invalid questions header. Expected TSV header: {' TAB '.join(QUESTION_HEADER)}"
        )

    questions: list[TestQuestion] = []
    for line_number, row in enumerate(rows[1:], start=2):
        if not row or not any(cell.strip() for cell in row):
            continue
        if len(row) != len(QUESTION_HEADER):
            raise ValueError(
                f"Invalid TSV row at line {line_number}: expected "
                f"{len(QUESTION_HEADER)} columns, got {len(row)}"
            )
        data = dict(zip(QUESTION_HEADER, [cell.strip() for cell in row]))
        category_code = data["category_code"]
        if category_code not in VALID_CATEGORIES:
            raise ValueError(
                f"Invalid category code at line {line_number}: {category_code}"
            )
        expected_name = VALID_CATEGORIES[category_code]
        if data["category_name"] != expected_name:
            raise ValueError(
                f"Invalid category name at line {line_number}: "
                f"expected {expected_name}, got {data['category_name']}"
            )
        if data["difficulty"] not in VALID_DIFFICULTIES:
            raise ValueError(
                f"Invalid difficulty at line {line_number}: {data['difficulty']}"
            )
        for field in [
            "question_id",
            "question",
            "expected_key_points",
            "expected_risk",
            "expected_feeding_strategy",
            "expected_intervention",
        ]:
            if not data[field]:
                raise ValueError(f"Empty {field} at line {line_number}")
        questions.append(TestQuestion(**data))

    if len(questions) != 30:
        raise ValueError(f"Expected 30 questions, got {len(questions)}")
    return questions


def select_questions(
    questions: list[TestQuestion], start_index: int, limit: int | None
) -> list[tuple[int, TestQuestion]]:
    if start_index < 1:
        raise ValueError(f"--start-index must be >= 1, got {start_index}")
    if start_index > len(questions):
        raise ValueError(
            f"--start-index must be <= {len(questions)}, got {start_index}"
        )
    if limit is not None and limit < 1:
        raise ValueError(f"--limit must be >= 1 when provided, got {limit}")

    start_offset = start_index - 1
    selected = list(enumerate(questions[start_offset:], start=start_index))
    if limit is not None:
        selected = selected[:limit]
    if not selected:
        raise ValueError("No questions selected for this run")
    return selected


def newest_storage_mtime() -> float | None:
    if not WORKING_DIR.exists():
        return None
    mtimes = [path.stat().st_mtime for path in WORKING_DIR.rglob("*")]
    if not mtimes:
        return None
    return max(mtimes)


def storage_is_stale() -> bool:
    storage_mtime = newest_storage_mtime()
    if storage_mtime is None:
        return False
    return KNOWLEDGE_FILE.stat().st_mtime > storage_mtime


def prepare_storage(clear_storage: bool) -> None:
    if clear_storage and WORKING_DIR.exists():
        shutil.rmtree(WORKING_DIR)
    if storage_is_stale() and not clear_storage:
        raise RuntimeError(
            f"{KNOWLEDGE_FILE} is newer than {WORKING_DIR}. "
            "Run with --clear-storage to rebuild the v2 aquaculture RAG storage."
        )
    WORKING_DIR.mkdir(exist_ok=True)


async def build_rag() -> LightRAG:
    rag = LightRAG(
        working_dir=str(WORKING_DIR),
        llm_model_func=llm_model_func,
        embedding_func=EmbeddingFunc(
            embedding_dim=1024,
            max_token_size=8192,
            func=embedding_func,
        ),
    )

    rag.doc_status = JsonDocStatusStorage(
        global_config={"working_dir": str(WORKING_DIR)},
        embedding_func=embedding_func,
        namespace="default",
    )
    await rag.doc_status.initialize()
    return rag


async def run_questions(
    rag: LightRAG, selected_questions: list[tuple[int, TestQuestion]]
) -> list[QuestionResult]:
    results: list[QuestionResult] = []
    run_count = len(selected_questions)
    for run_index, (question_index, test_question) in enumerate(
        selected_questions, start=1
    ):
        print(
            f"[{run_index}/{run_count}; index {question_index}] "
            f"{test_question.question_id} "
            f"{test_question.category_code} {test_question.question}"
        )
        question_start = time.perf_counter()
        answer = await rag.aquery(
            test_question.question, param=QueryParam(mode=QUERY_MODE)
        )
        elapsed_seconds = time.perf_counter() - question_start
        results.append(
            QuestionResult(question_index, test_question, answer, elapsed_seconds)
        )
    return results


def write_results(
    *,
    started_at: datetime,
    ended_at: datetime,
    total_elapsed_seconds: float,
    clear_storage: bool,
    knowledge_count: int,
    total_question_count: int,
    selected_start_index: int,
    selected_end_index: int,
    selected_question_count: int,
    output_file: Path,
    results: list[QuestionResult],
) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Aquaculture Naive RAG v2 Results",
        "",
        "## 实验元信息",
        "",
        "- 实验名称：v2 Aquaculture LightRAG Naive Baseline",
        f"- LightRAG版本：{getattr(lightrag, '__version__', 'unknown')}",
        f"- LLM：{os.getenv('LLM_MODEL')}",
        f"- Embedding：{os.getenv('EMBEDDING_MODEL')}",
        f"- 检索模式：{QUERY_MODE}",
        f"- 知识库文件：{KNOWLEDGE_FILE}",
        f"- 知识条数：{knowledge_count}",
        f"- 测试问题文件：{QUESTIONS_FILE}",
        f"- 评价标准文件：{RUBRIC_FILE}",
        f"- 测试集问题总数：{total_question_count}",
        f"- 本次运行问题数量：{selected_question_count}",
        f"- 本次运行问题范围：第 {selected_start_index} 题至第 {selected_end_index} 题",
        f"- 输出文件：{output_file}",
        f"- 存储目录：{WORKING_DIR}",
        f"- 是否清空存储：{'是' if clear_storage else '否'}",
        f"- 开始时间：{started_at.isoformat(timespec='seconds')}",
        f"- 结束时间：{ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{total_elapsed_seconds:.2f} 秒",
        "",
    ]

    for result in results:
        question = result.test_question
        lines.extend(
            [
                f"## {question.question_id}",
                "",
                "### 问题元信息",
                "",
                f"- 问题编号：{question.question_id}",
                f"- 类别代码：{question.category_code}",
                f"- 类别名称：{question.category_name}",
                f"- 难度：{question.difficulty}",
                f"- 问题：{question.question}",
                f"- 备注：{question.notes}",
                "",
                "### Expected 字段",
                "",
                f"- expected_key_points：{question.expected_key_points}",
                f"- expected_risk：{question.expected_risk}",
                f"- expected_feeding_strategy：{question.expected_feeding_strategy}",
                f"- expected_intervention：{question.expected_intervention}",
                f"- required_triple_ids：{question.required_triple_ids or '无'}",
                f"- required_path_ids：{question.required_path_ids or '无'}",
                "",
                "### 模型回答",
                "",
                result.answer.strip(),
                "",
                f"单题耗时：{result.elapsed_seconds:.2f} 秒",
                "",
                "### 人工评分字段",
                "",
                "- risk_explanation_score：",
                "- feeding_strategy_score：",
                "- intervention_score：",
                "- path_completeness_score：",
                "- evidence_traceability_score：",
                "- unsupported_expansion_control_score：",
                "- total_score：",
                "- dangerous_suggestion：是 / 否",
                "- evidence_id_hallucination：是 / 否",
                "- untraceable_source：是 / 否",
                "- comments：",
                "",
            ]
        )

    output_file.write_text("\n".join(lines), encoding="utf-8")


async def main() -> None:
    args = parse_args()
    require_env()
    if not RUBRIC_FILE.exists():
        raise FileNotFoundError(f"Evaluation rubric file not found: {RUBRIC_FILE}")

    knowledge_text = read_knowledge()
    knowledge_count = count_knowledge_items(knowledge_text)
    questions = read_questions()
    selected_questions = select_questions(
        questions, start_index=args.start_index, limit=args.limit
    )
    selected_start_index = selected_questions[0][0]
    selected_end_index = selected_questions[-1][0]

    prepare_storage(args.clear_storage)
    started_at = datetime.now()
    total_start = time.perf_counter()

    rag = await build_rag()
    await rag.ainsert(knowledge_text)
    results = await run_questions(rag, selected_questions)

    ended_at = datetime.now()
    total_elapsed_seconds = time.perf_counter() - total_start
    write_results(
        started_at=started_at,
        ended_at=ended_at,
        total_elapsed_seconds=total_elapsed_seconds,
        clear_storage=args.clear_storage,
        knowledge_count=knowledge_count,
        total_question_count=len(questions),
        selected_start_index=selected_start_index,
        selected_end_index=selected_end_index,
        selected_question_count=len(selected_questions),
        output_file=args.output,
        results=results,
    )
    print(f"\nResults saved to: {args.output}")


if __name__ == "__main__":
    asyncio.run(main())
