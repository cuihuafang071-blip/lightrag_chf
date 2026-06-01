import argparse
import asyncio
import math
import os
import re
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from lightrag.llm.openai import openai_complete_if_cache


load_dotenv()

QUESTIONS_FILE = Path("test_questions.txt")
TRIPLES_FILE = Path("aquaculture_triples_draft.tsv")
PATHS_FILE = Path("aquaculture_reasoning_paths.md")
RESULTS_DIR = Path("results")
RESULT_FILE = RESULTS_DIR / "structured_path_baseline_results.md"

QUESTION_HEADER = ["类别代码", "类别名称", "问题"]
VALID_CATEGORIES = {
    "A": "单指标风险问题",
    "B": "多指标联动问题",
    "C": "摄食/残饵问题",
    "D": "冲突或临界问题",
}
TRIPLE_HEADER = [
    "source_id",
    "head_entity",
    "head_type",
    "relation",
    "tail_entity",
    "tail_type",
    "evidence_text",
]


@dataclass(frozen=True)
class TestQuestion:
    category_code: str
    category_name: str
    question: str


@dataclass(frozen=True)
class Triple:
    source_id: str
    head_entity: str
    head_type: str
    relation: str
    tail_entity: str
    tail_type: str
    evidence_text: str

    def search_text(self) -> str:
        return (
            f"{self.source_id} {self.head_entity} {self.head_type} {self.relation} "
            f"{self.tail_entity} {self.tail_type} {self.evidence_text}"
        )

    def display(self) -> str:
        return (
            f"{self.source_id}: {self.head_entity}({self.head_type}) "
            f"-[{self.relation}]-> {self.tail_entity}({self.tail_type})"
        )


@dataclass(frozen=True)
class ReasoningPath:
    path_id: str
    path_text: str
    question: str
    explanation_goal: str

    def search_text(self) -> str:
        return f"{self.path_id} {self.path_text} {self.question} {self.explanation_goal}"


@dataclass(frozen=True)
class RetrievedItem:
    item: object
    score: float


@dataclass(frozen=True)
class QuestionResult:
    index: int
    test_question: TestQuestion
    triples: list[RetrievedItem]
    paths: list[RetrievedItem]
    answer: str
    elapsed_seconds: float


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run structured path baseline for aquaculture questions."
    )
    parser.add_argument("--top-k-triples", type=int, default=8)
    parser.add_argument("--top-k-paths", type=int, default=3)
    return parser.parse_args()


def require_env() -> None:
    missing = [
        key
        for key in [
            "SILICONFLOW_API_KEY",
            "SILICONFLOW_BASE_URL",
            "LLM_MODEL",
        ]
        if not os.getenv(key)
    ]
    if missing:
        raise RuntimeError(f"Missing required environment variables: {', '.join(missing)}")


def read_questions() -> list[TestQuestion]:
    lines = QUESTIONS_FILE.read_text(encoding="utf-8").splitlines()
    if not lines:
        raise ValueError(f"Questions file is empty: {QUESTIONS_FILE}")
    header = lines[0].split("\t")
    if header != QUESTION_HEADER:
        raise ValueError(f"Invalid questions header: {header}")

    questions: list[TestQuestion] = []
    for line_number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        parts = [part.strip() for part in line.split("\t")]
        if len(parts) != 3:
            raise ValueError(
                f"Invalid TSV row at line {line_number}: expected 3 columns, got {len(parts)}"
            )
        category_code, category_name, question = parts
        if category_code not in VALID_CATEGORIES:
            raise ValueError(f"Invalid category code at line {line_number}: {category_code}")
        if category_name != VALID_CATEGORIES[category_code]:
            raise ValueError(
                f"Invalid category name at line {line_number}: {category_name}"
            )
        questions.append(TestQuestion(category_code, category_name, question))

    if len(questions) != 10:
        raise ValueError(f"Expected 10 questions, got {len(questions)}")
    return questions


def read_triples() -> list[Triple]:
    lines = TRIPLES_FILE.read_text(encoding="utf-8").splitlines()
    if not lines:
        raise ValueError(f"Triples file is empty: {TRIPLES_FILE}")
    header = lines[0].split("\t")
    if header != TRIPLE_HEADER:
        raise ValueError(f"Invalid triples header: {header}")

    triples: list[Triple] = []
    for line_number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        parts = [part.strip() for part in line.split("\t")]
        if len(parts) != 7:
            raise ValueError(
                f"Invalid triples row at line {line_number}: expected 7 columns, got {len(parts)}"
            )
        triples.append(Triple(*parts))
    return triples


def read_paths() -> list[ReasoningPath]:
    lines = PATHS_FILE.read_text(encoding="utf-8").splitlines()
    paths: list[ReasoningPath] = []
    in_table = False
    for line in lines:
        if line.startswith("| 编号 | 结构化路径 | 适用问题 | 解释目标 |"):
            in_table = True
            continue
        if not in_table:
            continue
        if line.startswith("| ---"):
            continue
        if not line.startswith("|"):
            if paths:
                break
            continue
        parts = [part.strip() for part in line.strip("|").split("|")]
        if len(parts) != 4:
            continue
        path_id, path_text, question, explanation_goal = parts
        if path_id.isdigit():
            paths.append(ReasoningPath(path_id, path_text, question, explanation_goal))

    if len(paths) != 10:
        raise ValueError(f"Expected 10 reasoning paths, got {len(paths)}")
    return paths


def char_ngrams(text: str, n: int = 2) -> list[str]:
    cleaned = re.sub(r"\s+", "", text.lower())
    if not cleaned:
        return []
    chars = list(cleaned)
    grams = chars[:]
    if len(cleaned) >= n:
        grams.extend(cleaned[i : i + n] for i in range(len(cleaned) - n + 1))
    return grams


def keyword_terms(text: str) -> set[str]:
    terms = set()
    domain_terms = [
        "溶解氧",
        "溶氧",
        "低氧",
        "高温",
        "温度",
        "pH",
        "氨氮",
        "浊度",
        "残饵",
        "摄食",
        "投喂",
        "增氧",
        "换水",
        "过滤",
        "清污",
        "暂停",
        "减少",
        "延迟",
        "临界",
        "下限",
        "正常",
        "风险",
    ]
    for term in domain_terms:
        if term.lower() in text.lower():
            terms.add(term)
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


def retrieve(
    query: str,
    items: list[object],
    item_texts: list[str],
    top_k: int,
) -> list[RetrievedItem]:
    idf = build_idf([query, *item_texts])
    query_vector = tfidf_vector(query, idf)
    query_keywords = keyword_terms(query)

    scored: list[RetrievedItem] = []
    for item, text in zip(items, item_texts):
        score = cosine(query_vector, tfidf_vector(text, idf))
        overlap = len(query_keywords & keyword_terms(text))
        score += overlap * 0.08
        if query in text:
            score += 0.25
        scored.append(RetrievedItem(item, score))

    scored.sort(key=lambda item: item.score, reverse=True)
    return [item for item in scored[:top_k] if item.score > 0]


def build_prompt(
    question: TestQuestion,
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
) -> str:
    triple_lines = []
    for index, retrieved in enumerate(triples, start=1):
        triple = retrieved.item
        assert isinstance(triple, Triple)
        triple_lines.append(
            f"{index}. [{triple.source_id}] {triple.head_entity}({triple.head_type}) "
            f"-{triple.relation}-> {triple.tail_entity}({triple.tail_type})\n"
            f"   evidence: {triple.evidence_text}"
        )

    path_lines = []
    for index, retrieved in enumerate(paths, start=1):
        path = retrieved.item
        assert isinstance(path, ReasoningPath)
        path_lines.append(
            f"{index}. 路径{path.path_id}: {path.path_text}\n"
            f"   适用问题: {path.question}\n"
            f"   解释目标: {path.explanation_goal}"
        )

    return f"""你是水产养殖水质-投喂协同决策解释实验中的回答生成模块。

请只基于下面提供的结构化三元组、路径样例和证据文本回答问题。
要求：
1. 先给出结论，再解释水质风险、投喂建议、干预措施和处理优先级。
2. 如果结构化上下文不足，请明确说“当前结构化依据不足”，不要编造来源。
3. 回答中引用三元组 source_id 或路径编号，例如“依据 K01”或“路径 1”。
4. 不要声称这是生产系统建议，只作为实验性解释。

问题类别：{question.category_code} {question.category_name}
问题：{question.question}

检索到的结构化三元组：
{chr(10).join(triple_lines) if triple_lines else "无"}

检索到的结构化路径：
{chr(10).join(path_lines) if path_lines else "无"}
"""


async def llm_complete(prompt: str) -> str:
    return await openai_complete_if_cache(
        os.getenv("LLM_MODEL"),
        prompt,
        system_prompt="你是严谨的科研实验助手，必须基于给定结构化依据回答，不编造来源。",
        history_messages=[],
        api_key=os.getenv("SILICONFLOW_API_KEY"),
        base_url=os.getenv("SILICONFLOW_BASE_URL"),
    )


async def run_tests(
    questions: list[TestQuestion],
    triples: list[Triple],
    paths: list[ReasoningPath],
    top_k_triples: int,
    top_k_paths: int,
) -> list[QuestionResult]:
    triple_texts = [triple.search_text() for triple in triples]
    path_texts = [path.search_text() for path in paths]
    results: list[QuestionResult] = []

    for index, question in enumerate(questions, start=1):
        print(f"[{index}/{len(questions)}] {question.category_code} {question.question}")
        started = time.perf_counter()
        retrieved_triples = retrieve(
            question.question, triples, triple_texts, top_k_triples
        )
        retrieved_paths = retrieve(question.question, paths, path_texts, top_k_paths)
        prompt = build_prompt(question, retrieved_triples, retrieved_paths)
        answer = await llm_complete(prompt)
        elapsed = time.perf_counter() - started
        results.append(
            QuestionResult(
                index=index,
                test_question=question,
                triples=retrieved_triples,
                paths=retrieved_paths,
                answer=answer,
                elapsed_seconds=elapsed,
            )
        )
    return results


def write_results(
    *,
    started_at: datetime,
    ended_at: datetime,
    elapsed_seconds: float,
    questions: list[TestQuestion],
    triples: list[Triple],
    paths: list[ReasoningPath],
    top_k_triples: int,
    top_k_paths: int,
    results: list[QuestionResult],
) -> None:
    RESULTS_DIR.mkdir(exist_ok=True)
    lines = [
        "# Structured Path Baseline Results",
        "",
        "## 实验元信息",
        "",
        f"- 运行时间：{started_at.isoformat(timespec='seconds')} 至 {ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{elapsed_seconds:.2f} 秒",
        f"- LLM：{os.getenv('LLM_MODEL')}",
        "- 检索方式：本地字符 n-gram TF-IDF + 领域关键词加权",
        f"- 问题文件：{QUESTIONS_FILE}",
        f"- 问题数量：{len(questions)}",
        f"- 三元组文件：{TRIPLES_FILE}",
        f"- 三元组数量：{len(triples)}",
        f"- 路径文件：{PATHS_FILE}",
        f"- 路径数量：{len(paths)}",
        f"- 每题三元组 Top-K：{top_k_triples}",
        f"- 每题路径 Top-K：{top_k_paths}",
        "- 是否接入 Neo4j：否",
        "- 是否修改 LightRAG 主源码：否",
        "- 是否使用 Agent：否",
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
                "### 检索到的三元组",
                "",
            ]
        )
        if result.triples:
            for rank, retrieved in enumerate(result.triples, start=1):
                triple = retrieved.item
                assert isinstance(triple, Triple)
                lines.extend(
                    [
                        f"{rank}. score={retrieved.score:.4f} | {triple.display()}",
                        f"   - evidence_text：{triple.evidence_text}",
                    ]
                )
        else:
            lines.append("无")

        lines.extend(["", "### 检索到的路径", ""])
        if result.paths:
            for rank, retrieved in enumerate(result.paths, start=1):
                path = retrieved.item
                assert isinstance(path, ReasoningPath)
                lines.extend(
                    [
                        f"{rank}. score={retrieved.score:.4f} | 路径 {path.path_id}",
                        f"   - 结构化路径：{path.path_text}",
                        f"   - 适用问题：{path.question}",
                        f"   - 解释目标：{path.explanation_goal}",
                    ]
                )
        else:
            lines.append("无")

        lines.extend(
            [
                "",
                "### 模型回答",
                "",
                result.answer.strip(),
                "",
                "### 人工评价",
                "",
                "- 是否包含可追溯依据：是 / 部分 / 否",
                "- 是否显式表达结构化路径：是 / 部分 / 否",
                "- 是否减少无依据扩展：是 / 部分 / 否",
                "- 是否给出安全建议：是 / 部分 / 否",
                "- 是否表达处理优先级：是 / 部分 / 否",
                "- 简短备注：",
                "",
            ]
        )

    RESULT_FILE.write_text("\n".join(lines), encoding="utf-8")


async def main() -> None:
    args = parse_args()
    require_env()
    questions = read_questions()
    triples = read_triples()
    paths = read_paths()

    started_at = datetime.now()
    started = time.perf_counter()
    results = await run_tests(
        questions,
        triples,
        paths,
        args.top_k_triples,
        args.top_k_paths,
    )
    ended_at = datetime.now()
    elapsed = time.perf_counter() - started
    write_results(
        started_at=started_at,
        ended_at=ended_at,
        elapsed_seconds=elapsed,
        questions=questions,
        triples=triples,
        paths=paths,
        top_k_triples=args.top_k_triples,
        top_k_paths=args.top_k_paths,
        results=results,
    )
    print(f"\nResults saved to: {RESULT_FILE}")


if __name__ == "__main__":
    asyncio.run(main())
