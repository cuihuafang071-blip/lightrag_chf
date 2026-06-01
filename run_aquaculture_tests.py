import argparse
import asyncio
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

WORKING_DIR = Path("rag_storage_aquaculture")
KNOWLEDGE_FILE = Path("aquaculture_knowledge.txt")
QUESTIONS_FILE = Path("test_questions.txt")
RESULTS_DIR = Path("results")
RESULT_FILE = RESULTS_DIR / "aquaculture_baseline_results.md"
QUERY_MODE = "naive"
QUESTION_HEADER = ["类别代码", "类别名称", "问题"]
VALID_CATEGORIES = {
    "A": "单指标风险问题",
    "B": "多指标联动问题",
    "C": "摄食/残饵问题",
    "D": "冲突或临界问题",
}


@dataclass(frozen=True)
class TestQuestion:
    category_code: str
    category_name: str
    question: str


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
        description="Run aquaculture LightRAG naive baseline tests."
    )
    parser.add_argument(
        "--clear-storage",
        action="store_true",
        help="Clear rag_storage_aquaculture before inserting the knowledge base.",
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
    return len(re.findall(r"(?m)^\d+\.\s+", knowledge_text))


def read_questions() -> list[TestQuestion]:
    if not QUESTIONS_FILE.exists():
        raise FileNotFoundError(f"Questions file not found: {QUESTIONS_FILE}")

    lines = QUESTIONS_FILE.read_text(encoding="utf-8").splitlines()
    if not lines:
        raise ValueError(f"Questions file is empty: {QUESTIONS_FILE}")

    header = lines[0].split("\t")
    if header != QUESTION_HEADER:
        raise ValueError(
            f"Invalid questions header. Expected TSV header: {' TAB '.join(QUESTION_HEADER)}"
        )

    questions: list[TestQuestion] = []
    for line_number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) != 3:
            raise ValueError(
                f"Invalid TSV row at line {line_number}: expected 3 columns, got {len(parts)}"
            )
        category_code, category_name, question = [part.strip() for part in parts]
        if category_code not in VALID_CATEGORIES:
            raise ValueError(
                f"Invalid category code at line {line_number}: {category_code}"
            )
        expected_name = VALID_CATEGORIES[category_code]
        if category_name != expected_name:
            raise ValueError(
                f"Invalid category name at line {line_number}: expected {expected_name}, got {category_name}"
            )
        if not question:
            raise ValueError(f"Empty question at line {line_number}")
        questions.append(TestQuestion(category_code, category_name, question))

    if len(questions) != 10:
        raise ValueError(f"Expected 10 questions, got {len(questions)}")
    return questions


def storage_is_stale() -> bool:
    if not WORKING_DIR.exists():
        return False
    storage_mtime = max(path.stat().st_mtime for path in WORKING_DIR.rglob("*"))
    return KNOWLEDGE_FILE.stat().st_mtime > storage_mtime


def prepare_storage(clear_storage: bool) -> None:
    if clear_storage and WORKING_DIR.exists():
        shutil.rmtree(WORKING_DIR)
    if storage_is_stale() and not clear_storage:
        raise RuntimeError(
            f"{KNOWLEDGE_FILE} is newer than {WORKING_DIR}. "
            "Run with --clear-storage to rebuild the aquaculture RAG storage."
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
    rag: LightRAG, questions: list[TestQuestion]
) -> list[QuestionResult]:
    results: list[QuestionResult] = []
    for index, test_question in enumerate(questions, start=1):
        print(
            f"[{index}/{len(questions)}] {test_question.category_code} "
            f"{test_question.question}"
        )
        question_start = time.perf_counter()
        answer = await rag.aquery(
            test_question.question, param=QueryParam(mode=QUERY_MODE)
        )
        elapsed_seconds = time.perf_counter() - question_start
        results.append(
            QuestionResult(index, test_question, answer, elapsed_seconds)
        )
    return results


def write_results(
    *,
    started_at: datetime,
    ended_at: datetime,
    total_elapsed_seconds: float,
    clear_storage: bool,
    knowledge_count: int,
    question_count: int,
    results: list[QuestionResult],
) -> None:
    RESULTS_DIR.mkdir(exist_ok=True)

    lines = [
        "# Aquaculture Naive RAG Baseline Results",
        "",
        "## 实验元信息",
        "",
        f"- LightRAG版本：{getattr(lightrag, '__version__', 'unknown')}",
        f"- LLM：{os.getenv('LLM_MODEL')}",
        f"- embedding：{os.getenv('EMBEDDING_MODEL')}",
        f"- 检索模式：{QUERY_MODE}",
        f"- 知识库文件：{KNOWLEDGE_FILE}",
        f"- 知识条数：{knowledge_count}",
        f"- 问题数量：{question_count}",
        f"- 存储目录：{WORKING_DIR}",
        f"- 是否清空存储目录：{'是' if clear_storage else '否'}",
        f"- 运行开始时间：{started_at.isoformat(timespec='seconds')}",
        f"- 运行结束时间：{ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{total_elapsed_seconds:.2f} 秒",
        "",
    ]

    for result in results:
        question = result.test_question
        lines.extend(
            [
                f"## 问题 {result.index}",
                "",
                f"- 类别代码：{question.category_code}",
                f"- 类别名称：{question.category_name}",
                f"- 问题：{question.question}",
                f"- 单问题耗时：{result.elapsed_seconds:.2f} 秒",
                "",
                "### 模型回答",
                "",
                result.answer.strip(),
                "",
                "### 人工评价",
                "",
                "- 是否召回相关知识：是 / 部分 / 否",
                "- 是否解释水质风险：是 / 部分 / 否",
                "- 是否给出投喂建议：是 / 部分 / 否",
                "- 是否给出干预措施：是 / 部分 / 否",
                "- 是否包含知识库依据：是 / 部分 / 否",
                "- 是否存在危险建议：是 / 否",
                "- 是否存在无依据扩展：是 / 否",
                "- 简短备注：",
                "",
            ]
        )

    RESULT_FILE.write_text("\n".join(lines), encoding="utf-8")


async def main() -> None:
    args = parse_args()
    require_env()
    knowledge_text = read_knowledge()
    knowledge_count = count_knowledge_items(knowledge_text)
    questions = read_questions()

    prepare_storage(args.clear_storage)
    started_at = datetime.now()
    total_start = time.perf_counter()

    rag = await build_rag()
    await rag.ainsert(knowledge_text)
    results = await run_questions(rag, questions)

    ended_at = datetime.now()
    total_elapsed_seconds = time.perf_counter() - total_start
    write_results(
        started_at=started_at,
        ended_at=ended_at,
        total_elapsed_seconds=total_elapsed_seconds,
        clear_storage=args.clear_storage,
        knowledge_count=knowledge_count,
        question_count=len(questions),
        results=results,
    )
    print(f"\nResults saved to: {RESULT_FILE}")


if __name__ == "__main__":
    asyncio.run(main())
