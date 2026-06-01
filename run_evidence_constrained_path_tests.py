import argparse
import asyncio
import os
import re
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from lightrag.llm.openai import openai_complete_if_cache
from run_structured_path_tests import (
    PATHS_FILE,
    QUESTIONS_FILE,
    TRIPLES_FILE,
    ReasoningPath,
    RetrievedItem,
    TestQuestion,
    Triple,
    read_paths,
    read_questions,
    read_triples,
    retrieve,
)


load_dotenv()

RESULTS_DIR = Path("results")
RESULT_FILE = RESULTS_DIR / "evidence_constrained_path_results.md"
REPORT_FILE = RESULTS_DIR / "evidence_constrained_path_report.md"
NAIVE_RESULT_FILE = RESULTS_DIR / "aquaculture_baseline_results.md"
STRUCTURED_RESULT_FILE = RESULTS_DIR / "structured_path_baseline_results.md"
STRUCTURED_REPORT_FILE = RESULTS_DIR / "structured_path_baseline_report.md"
PHASE1_REPORT_FILE = Path("phase1_baseline_report.md")


@dataclass(frozen=True)
class IdValidation:
    allowed_evidence_ids: list[str]
    allowed_path_ids: list[str]
    used_evidence_ids: list[str]
    used_path_ids: list[str]
    illegal_evidence_ids: list[str]
    illegal_path_ids: list[str]

    @property
    def has_hallucination(self) -> bool:
        return bool(self.illegal_evidence_ids or self.illegal_path_ids)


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
        description="Run evidence-constrained structured path baseline."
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


def sorted_ids(ids: set[str]) -> list[str]:
    def key(value: str) -> tuple[str, int]:
        match = re.search(r"\d+", value)
        return (re.sub(r"\d+", "", value), int(match.group()) if match else 0)

    return sorted(ids, key=key)


def evidence_ids_from_triples(triples: list[RetrievedItem]) -> list[str]:
    ids = {
        retrieved.item.source_id
        for retrieved in triples
        if isinstance(retrieved.item, Triple)
    }
    return sorted_ids(ids)


def path_ids_from_paths(paths: list[RetrievedItem]) -> list[str]:
    ids = {
        retrieved.item.path_id
        for retrieved in paths
        if isinstance(retrieved.item, ReasoningPath)
    }
    return sorted(ids, key=int)


def validate_answer(
    answer: str,
    allowed_evidence_ids: list[str],
    allowed_path_ids: list[str],
) -> IdValidation:
    used_evidence_ids = sorted_ids(set(re.findall(r"\bK\d{2}\b", answer)))
    used_path_ids = sorted(set(re.findall(r"路径\s*(\d+)", answer)), key=int)
    allowed_evidence = set(allowed_evidence_ids)
    allowed_paths = set(allowed_path_ids)

    illegal_evidence_ids = [
        evidence_id
        for evidence_id in used_evidence_ids
        if evidence_id not in allowed_evidence
    ]
    illegal_path_ids = [
        path_id
        for path_id in used_path_ids
        if path_id not in allowed_paths
    ]

    return IdValidation(
        allowed_evidence_ids=allowed_evidence_ids,
        allowed_path_ids=allowed_path_ids,
        used_evidence_ids=used_evidence_ids,
        used_path_ids=used_path_ids,
        illegal_evidence_ids=illegal_evidence_ids,
        illegal_path_ids=illegal_path_ids,
    )


def build_prompt(
    question: TestQuestion,
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
    allowed_evidence_ids: list[str],
    allowed_path_ids: list[str],
) -> str:
    triple_lines = []
    for index, retrieved in enumerate(triples, start=1):
        triple = retrieved.item
        assert isinstance(triple, Triple)
        triple_lines.append(
            f"{index}. [{triple.source_id}] {triple.head_entity}({triple.head_type}) "
            f"-{triple.relation}-> {triple.tail_entity}({triple.tail_type})\n"
            f"   evidence_text: {triple.evidence_text}"
        )

    path_lines = []
    for index, retrieved in enumerate(paths, start=1):
        path = retrieved.item
        assert isinstance(path, ReasoningPath)
        path_lines.append(
            f"{index}. [路径 {path.path_id}] {path.path_text}\n"
            f"   适用问题: {path.question}\n"
            f"   解释目标: {path.explanation_goal}"
        )

    return f"""你是水产养殖水质-投喂协同决策解释实验中的回答生成模块。

你必须严格遵守证据约束：
- 只能引用“允许使用的证据编号”中的 K 编号：{", ".join(allowed_evidence_ids) if allowed_evidence_ids else "无"}。
- 只能引用“允许使用的路径编号”中的路径编号：{", ".join("路径 " + path_id for path_id in allowed_path_ids) if allowed_path_ids else "无"}。
- 不允许引用未提供的 K 编号、路径编号或证据编号。
- 不允许编造资料名、文件名、文献名、报告名或来源名。
- 如果当前结构化证据不足，必须写：“当前证据不足，不能确定”。
- 只能基于下方三元组、路径和 evidence_text 回答。

回答必须包含以下 5 个小标题：
1）风险判断
2）投喂建议
3）干预措施
4）依据路径
5）使用的证据编号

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
        system_prompt=(
            "你是严谨的科研实验助手。你必须只引用允许的证据编号和路径编号；"
            "不得编造来源；证据不足时必须明确说明。"
        ),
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
        allowed_evidence_ids = evidence_ids_from_triples(retrieved_triples)
        allowed_path_ids = path_ids_from_paths(retrieved_paths)
        prompt = build_prompt(
            question,
            retrieved_triples,
            retrieved_paths,
            allowed_evidence_ids,
            allowed_path_ids,
        )
        answer = await llm_complete(prompt)
        validation = validate_answer(answer, allowed_evidence_ids, allowed_path_ids)
        elapsed = time.perf_counter() - started
        results.append(
            QuestionResult(
                index=index,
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
    questions: list[TestQuestion],
    triples: list[Triple],
    paths: list[ReasoningPath],
    top_k_triples: int,
    top_k_paths: int,
    results: list[QuestionResult],
) -> None:
    RESULTS_DIR.mkdir(exist_ok=True)
    hallucination_count = sum(
        1 for result in results if result.validation.has_hallucination
    )
    lines = [
        "# Evidence-Constrained Structured Path Results",
        "",
        "## 实验元信息",
        "",
        f"- 运行时间：{started_at.isoformat(timespec='seconds')} 至 {ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{elapsed_seconds:.2f} 秒",
        f"- LLM：{os.getenv('LLM_MODEL')}",
        "- 检索方式：本地字符 n-gram TF-IDF + 领域关键词加权",
        "- 生成约束：只能引用当前检索上下文中的 K 编号和路径编号",
        f"- 问题文件：{QUESTIONS_FILE}",
        f"- 问题数量：{len(questions)}",
        f"- 三元组文件：{TRIPLES_FILE}",
        f"- 三元组数量：{len(triples)}",
        f"- 路径文件：{PATHS_FILE}",
        f"- 路径数量：{len(paths)}",
        f"- 每题三元组 Top-K：{top_k_triples}",
        f"- 每题路径 Top-K：{top_k_paths}",
        f"- 自动检测证据编号幻觉问题数：{hallucination_count}",
        "- 是否接入 Neo4j：否",
        "- 是否修改 LightRAG 主源码：否",
        "- 是否使用 Agent：否",
        "- 是否使用三路检索：否",
        "",
    ]

    for result in results:
        question = result.test_question
        validation = result.validation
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
        for rank, retrieved in enumerate(result.triples, start=1):
            triple = retrieved.item
            assert isinstance(triple, Triple)
            lines.extend(
                [
                    f"{rank}. score={retrieved.score:.4f} | {triple.display()}",
                    f"   - evidence_text：{triple.evidence_text}",
                ]
            )
        if not result.triples:
            lines.append("无")

        lines.extend(["", "### 检索到的路径", ""])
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
        if not result.paths:
            lines.append("无")

        lines.extend(
            [
                "",
                "### Allowed IDs",
                "",
                f"- allowed_evidence_ids：{', '.join(validation.allowed_evidence_ids) if validation.allowed_evidence_ids else '无'}",
                f"- allowed_path_ids：{', '.join('路径 ' + path_id for path_id in validation.allowed_path_ids) if validation.allowed_path_ids else '无'}",
                "",
                "### 模型回答",
                "",
                result.answer.strip(),
                "",
                "### 自动编号校验结果",
                "",
                f"- 回答中使用的 K 编号：{', '.join(validation.used_evidence_ids) if validation.used_evidence_ids else '无'}",
                f"- 回答中使用的路径编号：{', '.join('路径 ' + path_id for path_id in validation.used_path_ids) if validation.used_path_ids else '无'}",
                f"- 非法 K 编号：{', '.join(validation.illegal_evidence_ids) if validation.illegal_evidence_ids else '无'}",
                f"- 非法路径编号：{', '.join('路径 ' + path_id for path_id in validation.illegal_path_ids) if validation.illegal_path_ids else '无'}",
                f"- 证据编号幻觉：{'是' if validation.has_hallucination else '否'}",
                "",
                "### 人工评价",
                "",
                "- 是否包含可追溯依据：是 / 部分 / 否",
                "- 是否显式表达结构化路径：是 / 部分 / 否",
                "- 是否减少无依据扩展：是 / 部分 / 否",
                "- 是否给出安全建议：是 / 部分 / 否",
                "- 是否表达处理优先级：是 / 部分 / 否",
                "- 是否存在证据编号幻觉：是 / 否",
                "- 简短备注：",
                "",
            ]
        )

    RESULT_FILE.write_text("\n".join(lines), encoding="utf-8")


def count_hallucination_markers(path: Path) -> int | None:
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    return len(re.findall(r"是否存在证据编号幻觉：是", text))


def count_naive_untraceable_notes(path: Path) -> int | None:
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    count = 0
    for line in text.splitlines():
        if not re.match(r"^\| \d+ \|", line):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) >= 11 and cells[10] == "是":
            count += 1
    return count


def write_report(
    *,
    results: list[QuestionResult],
    top_k_triples: int,
    top_k_paths: int,
) -> None:
    hallucination_count = sum(
        1 for result in results if result.validation.has_hallucination
    )
    no_hallucination_count = len(results) - hallucination_count
    structured_hallucinations = count_hallucination_markers(STRUCTURED_RESULT_FILE)
    naive_untraceable = count_naive_untraceable_notes(PHASE1_REPORT_FILE)

    summary_rows = []
    for result in results:
        validation = result.validation
        summary_rows.append(
            "| {idx} | {cat} | {question} | {allowed_k} | {allowed_p} | {used_k} | {used_p} | {hallucination} |".format(
                idx=result.index,
                cat=f"{result.test_question.category_code} {result.test_question.category_name}",
                question=result.test_question.question,
                allowed_k=", ".join(validation.allowed_evidence_ids) or "无",
                allowed_p=", ".join("路径 " + p for p in validation.allowed_path_ids) or "无",
                used_k=", ".join(validation.used_evidence_ids) or "无",
                used_p=", ".join("路径 " + p for p in validation.used_path_ids) or "无",
                hallucination="是" if validation.has_hallucination else "否",
            )
        )

    report = f"""# Evidence-Constrained Structured Path Baseline Report

## 1. 实验目的

本实验用于验证“证据约束结构化路径生成”是否能减少结构化路径 baseline 中出现的证据编号幻觉。实验仍然只使用本地 TSV/Markdown 结构化知识、轻量检索和 LLM 生成，不接入 Neo4j，不使用 Agent，不实现三路检索，不修改 LightRAG 主源码。

该实验不能证明该方法适合真实水产养殖决策，只能观察证据约束是否可能改善依据引用、解释路径组织和回答安全性。

## 2. 实验设置

| 项目 | 设置 |
| --- | --- |
| LLM | {os.getenv('LLM_MODEL')} |
| 问题文件 | {QUESTIONS_FILE} |
| 三元组文件 | {TRIPLES_FILE} |
| 路径文件 | {PATHS_FILE} |
| 检索方式 | 本地字符 n-gram TF-IDF + 领域关键词加权 |
| 每题三元组 Top-K | {top_k_triples} |
| 每题路径 Top-K | {top_k_paths} |
| 生成约束 | 只能引用当前检索上下文中的 K 编号和路径编号 |
| 输出文件 | {RESULT_FILE} |
| 是否接入 Neo4j | 否 |
| 是否使用 Agent | 否 |
| 是否使用三路检索 | 否 |
| 是否修改 LightRAG 主源码 | 否 |

## 3. 10 个问题自动编号校验概览

| 编号 | 类别 | 问题 | allowed_evidence_ids | allowed_path_ids | 回答使用 K 编号 | 回答使用路径编号 | 证据编号幻觉 |
| --- | --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(summary_rows)}

## 4. 三类 Baseline 初步对比

| Baseline | 输入依据 | 主要观察 | 主要问题 |
| --- | --- | --- | --- |
| LightRAG naive baseline | 水产自然语言知识文本 | 能生成相关回答，建议总体偏保守 | 来源格式不稳定，存在不可追溯来源和无依据扩展 |
| Structured path baseline | 检索到的三元组和路径 | 可能改善解释链条，回答更常出现 K 编号和路径编号 | 问题 2、3、7、8 出现证据编号幻觉 |
| Evidence-constrained structured path baseline | 检索到的三元组、路径、allowed IDs 和显式引用约束 | 自动校验显示 {no_hallucination_count}/10 个问题未出现非法编号 | 仍需人工检查是否存在未编号的无依据扩展或过度推断 |

参考计数：

- structured path baseline 中人工标记的证据编号幻觉问题数：{structured_hallucinations if structured_hallucinations is not None else '未读取到'}
- evidence-constrained baseline 自动检测的证据编号幻觉问题数：{hallucination_count}
- phase1 报告中人工标记“无依据扩展：是”的问题数：{naive_untraceable if naive_untraceable is not None else '未读取到'}

## 5. 重点观察

### 证据编号幻觉是否减少

本实验通过 allowed_evidence_ids 和 allowed_path_ids 约束 prompt，并在生成后自动扫描回答中的 K 编号和路径编号。与 structured path baseline 中问题 2、3、7、8 出现编号幻觉相比，本轮自动校验记录了 {hallucination_count} 个问题存在非法编号。

需要注意：自动校验只能发现编号层面的幻觉，不能发现没有编号但内容超出证据的推断。

### 无依据扩展是否减少

显式证据约束有助于减少编造文件名、资料名或未检索编号，但是否减少所有无依据扩展仍需人工评价。尤其是“可能导致死亡”“毒害鱼类”“历史投喂背景解释”等内容，需要继续对照 evidence_text 判断。

### 解释路径是否仍然清楚

prompt 要求回答包含“依据路径”和“使用的证据编号”，因此多数回答应更容易呈现结构化路径。但路径是否真正完整，还要检查回答是否只列编号，还是明确表达了“指标 -> 风险 -> 投喂建议 -> 干预措施”的链条。

### 安全建议是否保持稳定

本轮仍以减少/延迟/暂停投喂、优先增氧、换水、过滤、清理残饵等保守建议为主。是否存在过度保守或场景不匹配建议，需要在人工评价字段中继续确认。

## 6. 初步结论

证据约束结构化路径生成可能缓解“证据编号幻觉”问题，并保持结构化路径解释的可读性。但当前实验仍是小规模、手工三元组和轻量检索条件下的 baseline 对比，不能证明该方法已经适合真实水产决策。

下一步如果继续推进，应优先做生成后证据校验和人工复核，而不是直接接入 Neo4j、Agent 或三路检索。
"""
    REPORT_FILE.write_text(report, encoding="utf-8")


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
    write_report(
        results=results,
        top_k_triples=args.top_k_triples,
        top_k_paths=args.top_k_paths,
    )
    print(f"\nResults saved to: {RESULT_FILE}")
    print(f"Report saved to: {REPORT_FILE}")


if __name__ == "__main__":
    asyncio.run(main())
