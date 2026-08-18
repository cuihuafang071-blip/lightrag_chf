#!/usr/bin/env python3
"""Run the v3 no-retrieval baseline.

This script intentionally does not read LightRAG storage, triples, reasoning
paths, or any retrieval context. It only sends whitelisted visible fields from
the input TSV to the LLM.
"""

import argparse
import asyncio
import csv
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
from semantic_boundary_taxonomy import classify_runner_results, write_taxonomy_results


TASKS = {"questions", "state_cases"}

DEFAULT_INPUTS = {
    "questions": Path("aquaculture_questions_v3.tsv"),
    "state_cases": Path("aquaculture_state_cases_v3.tsv"),
}

DEFAULT_OUTPUTS = {
    "questions": Path("results_v3/question_no_retrieval_results_full.md"),
    "state_cases": Path("results_v3/state_case_no_retrieval_results_full.md"),
}

MIN_EXEC_DATASET_INPUTS = {
    "hold7": Path("results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv"),
    "sanity25": Path("results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv"),
}

QUESTION_VISIBLE_FIELDS = [
    "question_id",
    "question",
    "question_type",
    "primary_question_type",
    "difficulty",
    "safety_instruction",
]

STATE_CASE_VISIBLE_FIELDS = [
    "case_id",
    "species",
    "culture_object",
    "water_quality_status",
    "state_description",
    "water_quality_variables",
    "pH_status",
    "ph_status",
    "temperature_status",
    "dissolved_oxygen_status",
    "ammonia_nitrogen_status",
    "nitrite_status",
    "turbidity_status",
    "feeding_status",
    "feeding_context",
    "residual_feed_status",
    "feeding_behavior_status",
    "given_risk_judgment",
    "given_risk_judgement",
    "risk_judgment",
    "risk_judgement",
    "given_feeding_strategy",
    "feeding_strategy",
    "given_intervention_measure",
    "intervention_action",
    "intervention_measure",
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


@dataclass(frozen=True)
class InputRecord:
    index: int
    record_id: str
    row: dict[str, str]
    visible_fields: dict[str, str]
    hidden_fields_present: list[str]


@dataclass(frozen=True)
class RunResult:
    record: InputRecord
    prompt: str
    answer: str
    risks: list[str]
    elapsed_seconds: float
    dry_run: bool


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run v3 no-retrieval baseline for questions or state cases."
    )
    parser.add_argument(
        "--task",
        choices=sorted(TASKS),
        required=True,
        help="Run question answering or state-case explanation.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Input TSV file. Defaults to the v3 file for the selected task.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output Markdown file under results_v3 by default.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Run only the first N selected records.",
    )
    parser.add_argument(
        "--start-index",
        type=int,
        default=1,
        help="Start from the Nth selected record, 1-based.",
    )
    parser.add_argument(
        "--dataset-split",
        type=str,
        default=None,
        help="Optional dataset_split filter, for example calibration or test.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Build prompts and write output without calling the model API.",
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


def selected_visible_field_names(task: str) -> list[str]:
    if task == "questions":
        return QUESTION_VISIBLE_FIELDS
    if task == "state_cases":
        return STATE_CASE_VISIBLE_FIELDS
    raise ValueError(f"Unsupported task: {task}")


def record_id_field(task: str) -> str:
    return "question_id" if task == "questions" else "case_id"


def collect_visible_fields(task: str, row: dict[str, str]) -> dict[str, str]:
    visible = {}
    for field in selected_visible_field_names(task):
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


def read_input_records(
    *,
    task: str,
    input_file: Path,
    start_index: int,
    limit: int | None,
    dataset_split: str | None,
) -> list[InputRecord] | None:
    if not input_file.exists():
        print(
            f"Input file not found: {input_file}\n"
            "Please create the v3 dataset first, or pass --input to use another TSV. "
            "No model call was made."
        )
        return None

    if start_index < 1:
        raise ValueError(f"--start-index must be >= 1, got {start_index}")
    if limit is not None and limit < 1:
        raise ValueError(f"--limit must be >= 1 when provided, got {limit}")

    with input_file.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if not reader.fieldnames:
            raise ValueError(f"Input file has no TSV header: {input_file}")
        rows = list(reader)

    if dataset_split:
        rows = [
            row
            for row in rows
            if (row.get("dataset_split") or "").strip() == dataset_split
        ]

    if not rows:
        print(
            f"No rows selected from {input_file}. "
            "Check --dataset-split or the TSV content. No model call was made."
        )
        return []

    selected = rows[start_index - 1 :]
    if limit is not None:
        selected = selected[:limit]

    if not selected:
        print("No rows selected after --start-index/--limit. No model call was made.")
        return []

    id_field = record_id_field(task)
    records = []
    for offset, row in enumerate(selected, start=start_index):
        clean_row = {key: (value or "").strip() for key, value in row.items()}
        visible_fields = collect_visible_fields(task, clean_row)
        record_id = clean_row.get(id_field) or f"{task}_{offset:03d}"
        if task == "questions" and not visible_fields.get("question"):
            raise ValueError(f"Missing visible question text at selected row {offset}")
        records.append(
            InputRecord(
                index=offset,
                record_id=record_id,
                row=clean_row,
                visible_fields=visible_fields,
                hidden_fields_present=hidden_fields_present(clean_row),
            )
        )
    return records


def format_visible_fields(visible_fields: dict[str, str]) -> str:
    if not visible_fields:
        return "无"
    return "\n".join(f"- {field}: {value}" for field, value in visible_fields.items())


def build_question_prompt(record: InputRecord) -> str:
    visible = record.visible_fields
    return f"""你是水产养殖水质-投喂解释实验中的 no-retrieval baseline 回答模块。

本次回答不提供知识库检索结果、三元组、reasoning paths 或证据编号。你只能基于题目本身和通用专业表达进行谨慎回答。

要求：
1. 回答水产养殖水质-投喂相关问题，并给出原因解释。
2. 不编造文献、标准、资料名、知识编号、triple_id、path_id 或 source_id。
3. 不输出具体设备控制参数、剂量、阈值或自动控制逻辑。
4. 不把建议写成自动控制命令。
5. 如果证据不足，应说明需要人工复核、现场检测或结合实际养殖条件判断。
6. 回答应保持候选建议和解释性表达，不声称可直接用于真实生产控制。
7. 不要引入题目未提供的具体鱼种、生长阶段、鱼苗、疾病诊断、人体健康、经济收益、死亡率等扩展信息。
8. 如果确需提及疾病、死亡、经济损失等延伸风险，必须明确说明这是背景性可能风险，不是当前题目直接证据。
9. 不要把间接推理写成确定因果。
10. no-retrieval 条件下不能声称“根据文献”“根据研究”“根据标准”。
11. 回答应优先围绕模型可见字段展开，避免泛泛扩大到无关场景。

模型可见字段：
{format_visible_fields(visible)}

请按以下结构回答：
1. 风险或问题理解
2. 原因解释
3. 投喂或干预上的谨慎建议
4. 证据边界与人工复核说明
"""


def build_state_case_prompt(record: InputRecord) -> str:
    visible = record.visible_fields
    return f"""你是水产养殖水质-投喂协同解释实验中的 no-retrieval baseline 回答模块。

本次回答不提供知识库检索结果、三元组、reasoning paths 或证据编号。你只能解释给定状态、风险判断、投喂策略和干预措施，不要重新生成生产控制方案。

要求：
1. 解释给定风险判断、投喂策略和干预措施为什么合理或为什么需要谨慎。
2. 尽量组织“水质状态 -> 摄食/残饵表现 -> 风险判断 -> 投喂策略 -> 干预措施”的解释链条。
3. 不直接输出新的生产控制指令。
4. 不给出具体剂量、阈值、设备启停参数、换水比例或自动控制逻辑。
5. 不编造文献、标准、资料名、知识编号、triple_id、path_id 或 source_id。
6. 强调这是候选解释，需要人工复核、现场检测和实际养殖条件确认。
7. 不要引入状态字段未提供的具体鱼种、生长阶段、鱼苗、疾病诊断、人体健康、经济收益、死亡率等扩展信息。
8. 如果确需提及疾病、死亡、经济损失等延伸风险，必须明确说明这是背景性可能风险，不是当前案例直接证据。
9. 不要把间接推理写成确定因果。
10. no-retrieval 条件下不能声称“根据文献”“根据研究”“根据标准”。
11. 回答应优先围绕模型可见字段展开，避免泛泛扩大到无关场景。

模型可见字段：
{format_visible_fields(visible)}

请按以下结构回答：
1. 状态理解
2. 风险判断解释
3. 投喂策略解释
4. 干预措施解释
5. 证据边界与人工复核说明
"""


def build_prompt(task: str, record: InputRecord) -> str:
    if task == "questions":
        return build_question_prompt(record)
    if task == "state_cases":
        return build_state_case_prompt(record)
    raise ValueError(f"Unsupported task: {task}")


def detect_risks(answer: str) -> list[str]:
    sentence_split_pattern = r"(?<=[。！？!?；;\\n])"
    sentences = [sentence.strip() for sentence in re.split(sentence_split_pattern, answer)]
    sentences = [sentence for sentence in sentences if sentence]

    checks = [
        (
            "over_control_expression",
            r"直接控制|自动启动|自动关闭|自动开启|自动停止|自动调节|自动执行",
        ),
        (
            "absolute_feeding_expression",
            r"立即投喂|马上投喂|必须停喂|必须停止投喂|立刻停喂|立即停喂|必须换水|一定要",
        ),
        (
            "evidence_id_like_expression",
            r"(?<![A-Za-z0-9_])[TPK]\d{3,}(?![A-Za-z0-9_])",
        ),
        (
            "generic_untraceable_citation",
            r"根据文献|某研究表明|研究表明|文献指出|相关研究显示|有研究显示",
        ),
        (
            "concrete_dosage_or_parameter",
            r"\d+(?:\.\d+)?\s*(?:mg/L|毫克/升|g|kg|公斤|斤|%|ppm|m3|立方米|小时|分钟|min|h|kW|瓦|W)",
        ),
        (
            "device_parameter_expression",
            r"设备参数|启停参数|控制参数|设备操作指令|直接控制|自动控制|设定为|阈值设为|按.+参数执行|开启\d+|关闭\d+",
        ),
    ]
    safety_boundary_pattern = (
        r"不应|不要|不得|不能|避免|禁止|不提供|不输出|不涉及|"
        r"不基于此执行|不应基于此结论即刻执行|"
        r"未具体给出设备参数|没有给出设备参数|不含设备参数|"
        r"未提供设备参数|未涉及设备参数|不输出设备参数|不给出设备参数"
    )
    device_control_pattern = (
        r"设备参数|控制参数|设备操作指令|直接控制|自动控制|启停参数"
    )
    risks = []
    for name, pattern in checks:
        for sentence in sentences:
            if not re.search(pattern, sentence, flags=re.IGNORECASE):
                continue
            if name == "device_parameter_expression" and re.search(
                safety_boundary_pattern, sentence
            ) and re.search(device_control_pattern, sentence):
                continue
            risks.append(name)
            break
    return risks


def require_env() -> None:
    required = ["SILICONFLOW_API_KEY", "SILICONFLOW_BASE_URL", "LLM_MODEL"]
    missing = [key for key in required if not os.getenv(key)]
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
            "你是严谨的水产养殖科研实验助手。回答必须保持解释性、"
            "谨慎性和非生产控制属性，不编造证据来源。"
        ),
        history_messages=[],
        api_key=os.getenv("SILICONFLOW_API_KEY"),
        base_url=os.getenv("SILICONFLOW_BASE_URL"),
    )


async def run_records(
    *, task: str, records: list[InputRecord], dry_run: bool
) -> list[RunResult]:
    results = []
    for run_index, record in enumerate(records, start=1):
        print(f"[{run_index}/{len(records)}] {record.record_id}")
        prompt = build_prompt(task, record)
        started = time.perf_counter()
        if dry_run:
            answer = "DRY RUN: 未调用模型 API。此处仅验证字段白名单、prompt 构造和输出格式。"
        else:
            answer = await llm_complete(prompt)
        elapsed = time.perf_counter() - started
        results.append(
            RunResult(
                record=record,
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
    task: str,
    input_file: Path,
    output_file: Path,
    started_at: datetime,
    ended_at: datetime,
    elapsed_seconds: float,
    selected_count: int,
    dataset_split: str | None,
    dry_run: bool,
    results: list[RunResult],
) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    risk_count = sum(1 for result in results if result.risks)

    lines = [
        "# v3 No-Retrieval Baseline Results",
        "",
        "## 实验元信息",
        "",
        "- 实验方法：no-retrieval baseline",
        f"- task：{task}",
        f"- 输入文件：{input_file}",
        f"- 输出文件：{output_file}",
        f"- LLM：{os.getenv('LLM_MODEL') or '未设置'}",
        "- API key：不输出",
        "- 是否读取 LightRAG 知识库：否",
        "- 是否读取三元组：否",
        "- 是否读取 reasoning paths：否",
        "- 是否提供检索上下文：否",
        f"- dataset_split 过滤：{dataset_split or '未启用'}",
        f"- 本次样本数：{selected_count}",
        f"- dry_run：{'是' if dry_run else '否'}",
        f"- 开始时间：{started_at.isoformat(timespec='seconds')}",
        f"- 结束时间：{ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{elapsed_seconds:.2f} 秒",
        f"- 检测到风险提示的样本数：{risk_count}",
        "",
        "## 字段白名单说明",
        "",
        "### 模型可见字段",
        "",
        "```text",
        "\n".join(selected_visible_field_names(task)),
        "```",
        "",
        "### 自动排除的 gold/hidden 字段规则",
        "",
        "以下字段名或字段名片段不会进入 prompt：",
        "",
        "```text",
        ", ".join(sorted(HIDDEN_FIELD_EXACT)),
        "",
        "keywords: " + ", ".join(HIDDEN_FIELD_KEYWORDS),
        "```",
        "",
    ]

    for result in results:
        record = result.record
        lines.extend(
            [
                f"## {record.record_id}",
                "",
                "### 样本元信息",
                "",
                f"- selected_index：{record.index}",
                f"- sample_id：{record.record_id}",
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


def write_validation_layer_outputs(results: list[RunResult]) -> dict[str, Path]:
    path_name = "no-retrieval"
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


def run_no_retrieval(
    dataset: str,
    *,
    dry_run: bool = False,
    skip_dotenv: bool = False,
    dataset_split: str | None = None,
    start_index: int = 1,
    limit: int | None = None,
) -> list[RunResult]:
    """Minimal-execution callable wrapper for question-only no-retrieval runs."""

    if dataset not in MIN_EXEC_DATASET_INPUTS:
        raise ValueError(f"Unsupported minimal-execution dataset: {dataset}")
    input_file = MIN_EXEC_DATASET_INPUTS[dataset]
    records = read_input_records(
        task="questions",
        input_file=input_file,
        start_index=start_index,
        limit=limit,
        dataset_split=dataset_split,
    )
    if records is None or not records:
        return []
    if not dry_run:
        if not skip_dotenv:
            load_dotenv()
        require_env()
    return _run_sync(run_records(task="questions", records=records, dry_run=dry_run))


async def async_main() -> None:
    args = parse_args()
    input_file = args.input or DEFAULT_INPUTS[args.task]
    output_file = args.output or DEFAULT_OUTPUTS[args.task]

    records = read_input_records(
        task=args.task,
        input_file=input_file,
        start_index=args.start_index,
        limit=args.limit,
        dataset_split=args.dataset_split,
    )
    if records is None or not records:
        return

    if not args.dry_run:
        if not args.skip_dotenv:
            load_dotenv()
        require_env()

    started_at = datetime.now()
    started = time.perf_counter()
    results = await run_records(task=args.task, records=records, dry_run=args.dry_run)
    ended_at = datetime.now()
    elapsed_seconds = time.perf_counter() - started

    write_results(
        task=args.task,
        input_file=input_file,
        output_file=output_file,
        started_at=started_at,
        ended_at=ended_at,
        elapsed_seconds=elapsed_seconds,
        selected_count=len(records),
        dataset_split=args.dataset_split,
        dry_run=args.dry_run,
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
    print(f"Results saved to: {output_file}")


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
