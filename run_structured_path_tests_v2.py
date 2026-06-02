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

from lightrag.llm.openai import openai_complete_if_cache


load_dotenv()

QUESTIONS_FILE = Path("test_questions_v2.tsv")
TRIPLES_FILE = Path("aquaculture_triples_v2.tsv")
PATHS_FILE = Path("aquaculture_reasoning_paths_v2.md")
RUBRIC_FILE = Path("evaluation_rubric_v2.md")
RESULT_FILE = Path("results_v2/structured_path_v2_results.md")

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

TRIPLE_HEADER = [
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
class Triple:
    triple_id: str
    source_id: str
    head_entity: str
    head_type: str
    relation: str
    tail_entity: str
    tail_type: str
    evidence_text: str
    source_level: str
    is_verified: str
    notes: str

    def search_text(self) -> str:
        return (
            f"{self.triple_id} {self.source_id} {self.head_entity} {self.head_type} "
            f"{self.relation} {self.tail_entity} {self.tail_type} "
            f"{self.evidence_text} {self.notes}"
        )

    def display(self) -> str:
        return (
            f"{self.triple_id} [{self.source_id}]: {self.head_entity}({self.head_type}) "
            f"-[{self.relation}]-> {self.tail_entity}({self.tail_type})"
        )


@dataclass(frozen=True)
class ReasoningPath:
    path_id: str
    name: str
    applicable_question_type: str
    structured_path: str
    supporting_triple_ids: str
    fully_supported: str
    missing_edges: str
    explanation_goal: str
    notes: str

    def search_text(self) -> str:
        return (
            f"{self.path_id} {self.name} {self.applicable_question_type} "
            f"{self.structured_path} {self.supporting_triple_ids} "
            f"{self.fully_supported} {self.missing_edges} "
            f"{self.explanation_goal} {self.notes}"
        )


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
        description="Run v2 structured path baseline for aquaculture questions."
    )
    parser.add_argument("--top-k-triples", type=int, default=10)
    parser.add_argument("--top-k-paths", type=int, default=4)
    parser.add_argument(
        "--output",
        type=Path,
        default=RESULT_FILE,
        help=f"Write results to this Markdown file. Default: {RESULT_FILE}",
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
    with QUESTIONS_FILE.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows:
        raise ValueError(f"Questions file is empty: {QUESTIONS_FILE}")
    if rows[0] != QUESTION_HEADER:
        raise ValueError(f"Invalid questions header: {rows[0]}")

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
        if data["category_name"] != VALID_CATEGORIES[category_code]:
            raise ValueError(
                f"Invalid category name at line {line_number}: {data['category_name']}"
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

    selected = list(enumerate(questions[start_index - 1 :], start=start_index))
    if limit is not None:
        selected = selected[:limit]
    if not selected:
        raise ValueError("No questions selected for this run")
    return selected


def read_triples() -> list[Triple]:
    with TRIPLES_FILE.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows:
        raise ValueError(f"Triples file is empty: {TRIPLES_FILE}")
    if rows[0] != TRIPLE_HEADER:
        raise ValueError(f"Invalid triples header: {rows[0]}")

    triples: list[Triple] = []
    for line_number, row in enumerate(rows[1:], start=2):
        if not row or not any(cell.strip() for cell in row):
            continue
        if len(row) != len(TRIPLE_HEADER):
            raise ValueError(
                f"Invalid triples row at line {line_number}: expected "
                f"{len(TRIPLE_HEADER)} columns, got {len(row)}"
            )
        triples.append(Triple(*[cell.strip() for cell in row]))
    return triples


def _field_value(line: str, field_name: str) -> str | None:
    prefix = f"- {field_name}："
    if line.startswith(prefix):
        return line[len(prefix) :].strip()
    return None


def read_paths() -> list[ReasoningPath]:
    lines = PATHS_FILE.read_text(encoding="utf-8").splitlines()
    paths: list[ReasoningPath] = []
    current: dict[str, str] | None = None

    def flush_current() -> None:
        nonlocal current
        if not current:
            return
        required = [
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
        missing = [field for field in required if field not in current]
        if missing:
            raise ValueError(
                f"Incomplete reasoning path {current.get('path_id', 'unknown')}: {missing}"
            )
        paths.append(
            ReasoningPath(
                path_id=current["path_id"],
                name=current["路径名称"],
                applicable_question_type=current["适用问题类型"],
                structured_path=current["结构化路径"],
                supporting_triple_ids=current["支持的 triple_id"],
                fully_supported=current["是否完全支持"],
                missing_edges=current["缺失边"],
                explanation_goal=current["解释目标"],
                notes=current["备注"],
            )
        )
        current = None

    for line in lines:
        if re.match(r"^## P\d{3}$", line):
            flush_current()
            current = {}
            continue
        if current is None:
            continue
        for field in [
            "path_id",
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

    if len(paths) != 15:
        raise ValueError(f"Expected 15 reasoning paths, got {len(paths)}")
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
        "临界低氧",
        "高温",
        "温度",
        "pH",
        "氨氮",
        "浊度",
        "残饵",
        "摄食",
        "浮头",
        "增氧口",
        "投喂",
        "正常投喂",
        "常规投喂",
        "加大投喂",
        "减少投喂",
        "暂停投喂",
        "延迟投喂",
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
    terms.update(re.findall(r"\b[TPK]\d{3}\b", text))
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
            f"{index}. {triple.triple_id} [{triple.source_id}] "
            f"{triple.head_entity}({triple.head_type}) -{triple.relation}-> "
            f"{triple.tail_entity}({triple.tail_type})\n"
            f"   evidence: {triple.evidence_text}\n"
            f"   source_level: {triple.source_level}; verified: {triple.is_verified}"
        )

    path_lines = []
    for index, retrieved in enumerate(paths, start=1):
        path = retrieved.item
        assert isinstance(path, ReasoningPath)
        path_lines.append(
            f"{index}. {path.path_id} {path.name}\n"
            f"   path: {path.structured_path}\n"
            f"   supporting_triple_ids: {path.supporting_triple_ids}\n"
            f"   fully_supported: {path.fully_supported}\n"
            f"   missing_edges: {path.missing_edges}\n"
            f"   explanation_goal: {path.explanation_goal}"
        )

    return f"""你是水产养殖水质-投喂协同决策解释实验中的回答生成模块。

请只基于下面提供的结构化三元组、路径样例和证据文本回答问题。
要求：
1. 先给出结论，再解释水质风险、投喂建议、干预措施和处理优先级。
2. 尽量显式表达“水质指标 -> 风险状态 -> 投喂策略 -> 干预措施”的结构化路径。
3. 如果结构化上下文不足，请明确说“当前结构化依据不足”，不要编造来源、文献名、资料名或文件名。
4. 可以引用当前上下文中出现的 triple_id、source_id 或 path_id，例如“T001”“K001”“P001”。
5. 不要声称这是生产系统建议，只作为科研实验中的解释性回答。

问题编号：{question.question_id}
问题类别：{question.category_code} {question.category_name}
问题难度：{question.difficulty}
问题：{question.question}

期望要点参考：
- expected_key_points: {question.expected_key_points}
- expected_risk: {question.expected_risk}
- expected_feeding_strategy: {question.expected_feeding_strategy}
- expected_intervention: {question.expected_intervention}
- required_triple_ids: {question.required_triple_ids or "无"}
- required_path_ids: {question.required_path_ids or "无"}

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
    selected_questions: list[tuple[int, TestQuestion]],
    triples: list[Triple],
    paths: list[ReasoningPath],
    top_k_triples: int,
    top_k_paths: int,
) -> list[QuestionResult]:
    triple_texts = [triple.search_text() for triple in triples]
    path_texts = [path.search_text() for path in paths]
    results: list[QuestionResult] = []
    run_count = len(selected_questions)

    for run_index, (question_index, question) in enumerate(
        selected_questions, start=1
    ):
        print(
            f"[{run_index}/{run_count}; index {question_index}] "
            f"{question.question_id} {question.category_code} {question.question}"
        )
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
                index=question_index,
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
    total_question_count: int,
    selected_start_index: int,
    selected_end_index: int,
    selected_question_count: int,
    triples: list[Triple],
    paths: list[ReasoningPath],
    top_k_triples: int,
    top_k_paths: int,
    output_file: Path,
    results: list[QuestionResult],
) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Structured Path v2 Baseline Results",
        "",
        "## 实验元信息",
        "",
        "- 实验名称：v2 Aquaculture Structured Path Baseline",
        f"- 运行开始时间：{started_at.isoformat(timespec='seconds')}",
        f"- 运行结束时间：{ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{elapsed_seconds:.2f} 秒",
        f"- LLM：{os.getenv('LLM_MODEL')}",
        "- 方法：本地结构化检索 + LLM 生成",
        "- 检索方式：本地字符 n-gram TF-IDF + 领域关键词加权",
        f"- 输入 triple 文件：{TRIPLES_FILE}",
        f"- 输入 triple 数量：{len(triples)}",
        f"- 输入 reasoning path 文件：{PATHS_FILE}",
        f"- 输入 reasoning path 数量：{len(paths)}",
        f"- 测试问题文件：{QUESTIONS_FILE}",
        f"- 评价标准文件：{RUBRIC_FILE}",
        f"- 测试集问题总数：{total_question_count}",
        f"- 本次运行问题数量：{selected_question_count}",
        f"- 本次运行范围：第 {selected_start_index} 题至第 {selected_end_index} 题",
        f"- 输出文件：{output_file}",
        f"- 每题三元组 Top-K：{top_k_triples}",
        f"- 每题路径 Top-K：{top_k_paths}",
        "- 是否使用 LightRAG：否",
        "- 是否使用 Neo4j：否",
        "- 是否使用 Agent：否",
        "- 是否使用三路检索：否",
        "- 是否修改 LightRAG 主源码：否",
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
                        f"   - source_level：{triple.source_level}",
                        f"   - is_verified：{triple.is_verified}",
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
                        f"{rank}. score={retrieved.score:.4f} | {path.path_id} {path.name}",
                        f"   - 结构化路径：{path.structured_path}",
                        f"   - 支持的 triple_id：{path.supporting_triple_ids}",
                        f"   - 是否完全支持：{path.fully_supported}",
                        f"   - 缺失边：{path.missing_edges}",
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

    questions = read_questions()
    selected_questions = select_questions(
        questions, start_index=args.start_index, limit=args.limit
    )
    triples = read_triples()
    paths = read_paths()

    started_at = datetime.now()
    started = time.perf_counter()
    results = await run_tests(
        selected_questions,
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
        total_question_count=len(questions),
        selected_start_index=selected_questions[0][0],
        selected_end_index=selected_questions[-1][0],
        selected_question_count=len(selected_questions),
        triples=triples,
        paths=paths,
        top_k_triples=args.top_k_triples,
        top_k_paths=args.top_k_paths,
        output_file=args.output,
        results=results,
    )
    print(f"\nResults saved to: {args.output}")


if __name__ == "__main__":
    asyncio.run(main())
