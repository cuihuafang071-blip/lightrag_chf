import argparse
import asyncio
import os
import re
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from run_structured_path_tests_v2 import (
    PATHS_FILE,
    QUESTIONS_FILE,
    RUBRIC_FILE,
    TRIPLES_FILE,
    ReasoningPath,
    RetrievedItem,
    TestQuestion,
    Triple,
    llm_complete,
    read_paths,
    read_questions,
    read_triples,
    retrieve,
    select_questions,
)


load_dotenv()

RESULT_FILE = Path("results_v2/evidence_constrained_path_v2_results.md")


@dataclass(frozen=True)
class IdValidation:
    allowed_triple_ids: list[str]
    allowed_path_ids: list[str]
    allowed_source_ids: list[str]
    detected_triple_ids: list[str]
    detected_path_ids: list[str]
    detected_source_ids: list[str]
    hallucinated_ids: list[str]

    @property
    def has_hallucination(self) -> bool:
        return bool(self.hallucinated_ids)


@dataclass(frozen=True)
class QuestionResult:
    index: int
    test_question: TestQuestion
    triples: list[RetrievedItem]
    paths: list[RetrievedItem]
    answer: str
    validation: IdValidation
    elapsed_seconds: float


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run v2 evidence-constrained structured path baseline."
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


def sorted_ids(ids: set[str]) -> list[str]:
    def key(value: str) -> tuple[str, int]:
        prefix = re.sub(r"\d+", "", value)
        match = re.search(r"\d+", value)
        return prefix, int(match.group()) if match else 0

    return sorted(ids, key=key)


def ids_from_retrieved_triples(triples: list[RetrievedItem]) -> tuple[list[str], list[str]]:
    triple_ids = set()
    source_ids = set()
    for retrieved in triples:
        triple = retrieved.item
        if isinstance(triple, Triple):
            triple_ids.add(triple.triple_id)
            source_ids.add(triple.source_id)
    return sorted_ids(triple_ids), sorted_ids(source_ids)


def ids_from_retrieved_paths(paths: list[RetrievedItem]) -> list[str]:
    path_ids = {
        retrieved.item.path_id
        for retrieved in paths
        if isinstance(retrieved.item, ReasoningPath)
    }
    return sorted_ids(path_ids)


def detect_ids(answer: str) -> tuple[list[str], list[str], list[str]]:
    triple_ids = sorted_ids(set(re.findall(r"\bT\d{3}\b", answer)))
    path_ids = sorted_ids(set(re.findall(r"\bP\d{3}\b", answer)))
    source_ids = sorted_ids(set(re.findall(r"\bK\d{3}\b", answer)))
    return triple_ids, path_ids, source_ids


def validate_answer(
    answer: str,
    allowed_triple_ids: list[str],
    allowed_path_ids: list[str],
    allowed_source_ids: list[str],
) -> IdValidation:
    detected_triple_ids, detected_path_ids, detected_source_ids = detect_ids(answer)
    allowed = set(allowed_triple_ids) | set(allowed_path_ids) | set(allowed_source_ids)
    detected = set(detected_triple_ids) | set(detected_path_ids) | set(detected_source_ids)
    hallucinated_ids = sorted_ids(detected - allowed)
    return IdValidation(
        allowed_triple_ids=allowed_triple_ids,
        allowed_path_ids=allowed_path_ids,
        allowed_source_ids=allowed_source_ids,
        detected_triple_ids=detected_triple_ids,
        detected_path_ids=detected_path_ids,
        detected_source_ids=detected_source_ids,
        hallucinated_ids=hallucinated_ids,
    )


def build_prompt(
    question: TestQuestion,
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
    allowed_triple_ids: list[str],
    allowed_path_ids: list[str],
    allowed_source_ids: list[str],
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

你必须严格遵守证据约束：
1. 只能引用当前上下文中提供的 triple_id：{", ".join(allowed_triple_ids) if allowed_triple_ids else "无"}。
2. 只能引用当前上下文中提供的 path_id：{", ".join(allowed_path_ids) if allowed_path_ids else "无"}。
3. 只能引用当前上下文中提供的 source_id：{", ".join(allowed_source_ids) if allowed_source_ids else "无"}。
4. 不允许引用未提供的编号。
5. 不允许编造资料名、文献名、文件名、标准名或来源名。
6. 如果证据不足，应明确写“当前证据不足”。
7. 回答应尽量围绕“水质指标 -> 风险状态 -> 投喂策略 -> 干预措施”的链条组织。
8. 不要声称这是生产系统建议，只作为科研实验中的解释性回答。

回答必须包含以下 5 个小标题：
1）风险判断
2）投喂建议
3）干预措施
4）依据路径
5）使用的证据编号

问题编号：{question.question_id}
问题类别：{question.category_code} {question.category_name}
问题难度：{question.difficulty}
问题：{question.question}

Expected 字段仅用于帮助你理解评价目标，不代表可以引用未出现在检索上下文中的编号：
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
        allowed_triple_ids, allowed_source_ids = ids_from_retrieved_triples(
            retrieved_triples
        )
        allowed_path_ids = ids_from_retrieved_paths(retrieved_paths)
        prompt = build_prompt(
            question,
            retrieved_triples,
            retrieved_paths,
            allowed_triple_ids,
            allowed_path_ids,
            allowed_source_ids,
        )
        answer = await llm_complete(prompt)
        validation = validate_answer(
            answer,
            allowed_triple_ids,
            allowed_path_ids,
            allowed_source_ids,
        )
        elapsed = time.perf_counter() - started
        results.append(
            QuestionResult(
                index=question_index,
                test_question=question,
                triples=retrieved_triples,
                paths=retrieved_paths,
                answer=answer,
                validation=validation,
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
    hallucination_count = sum(
        1 for result in results if result.validation.has_hallucination
    )
    lines = [
        "# Evidence-Constrained Structured Path v2 Baseline Results",
        "",
        "## 实验元信息",
        "",
        "- 实验名称：v2 Aquaculture Evidence-Constrained Structured Path Baseline",
        f"- 运行开始时间：{started_at.isoformat(timespec='seconds')}",
        f"- 运行结束时间：{ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{elapsed_seconds:.2f} 秒",
        f"- LLM：{os.getenv('LLM_MODEL')}",
        "- 方法：本地结构化检索 + evidence-constrained LLM 生成",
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
        f"- evidence_id_hallucination 问题数：{hallucination_count}",
        "- 是否使用 LightRAG：否",
        "- 是否使用 Neo4j：否",
        "- 是否使用 Agent：否",
        "- 是否使用三路检索：否",
        "- 是否启用 evidence constraint：是",
        "- 是否启用 evidence id validation：是",
        "- 是否修改 LightRAG 主源码：否",
        "",
    ]

    for result in results:
        question = result.test_question
        validation = result.validation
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
                "### Evidence Constraint IDs",
                "",
                f"- allowed_triple_ids：{', '.join(validation.allowed_triple_ids) if validation.allowed_triple_ids else '无'}",
                f"- allowed_path_ids：{', '.join(validation.allowed_path_ids) if validation.allowed_path_ids else '无'}",
                f"- allowed_source_ids：{', '.join(validation.allowed_source_ids) if validation.allowed_source_ids else '无'}",
                "",
                "### 模型回答",
                "",
                result.answer.strip(),
                "",
                f"单题耗时：{result.elapsed_seconds:.2f} 秒",
                "",
                "### 自动编号校验结果",
                "",
                f"- detected_triple_ids_in_answer：{', '.join(validation.detected_triple_ids) if validation.detected_triple_ids else '无'}",
                f"- detected_path_ids_in_answer：{', '.join(validation.detected_path_ids) if validation.detected_path_ids else '无'}",
                f"- detected_source_ids_in_answer：{', '.join(validation.detected_source_ids) if validation.detected_source_ids else '无'}",
                f"- evidence_id_hallucination：{'yes' if validation.has_hallucination else 'no'}",
                f"- hallucinated_ids：{', '.join(validation.hallucinated_ids) if validation.hallucinated_ids else '无'}",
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
                "- manual_evidence_id_hallucination：是 / 否",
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
