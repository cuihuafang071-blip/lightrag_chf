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
from lightrag import QueryParam

from run_aquaculture_tests_v2 import (
    WORKING_DIR,
    build_rag,
    count_knowledge_items,
    prepare_storage,
    read_knowledge,
)
from run_evidence_constrained_path_tests_v2 import (
    IdValidation,
    ids_from_retrieved_paths,
    ids_from_retrieved_triples,
)
from run_structured_path_tests_v2 import (
    ReasoningPath,
    RetrievedItem,
    Triple,
    llm_complete,
    read_paths,
    read_triples,
    retrieve,
)


load_dotenv()

CASES_FILE = Path("water_quality_feeding_cases_v2.tsv")
KNOWLEDGE_FILE = Path("aquaculture_knowledge_v2.txt")
TRIPLES_FILE = Path("aquaculture_triples_v2.tsv")
PATHS_FILE = Path("aquaculture_reasoning_paths_v2.md")
RUBRIC_FILE = Path("evaluation_rubric_v2.md")
PLAN_FILE = Path("state_case_explanation_experiment_plan.md")
RESULTS_DIR = Path("results_v2")

METHODS = {
    "naive_rag",
    "structured_path",
    "evidence_constrained_path",
    "evidence_constrained_path_strict",
}

CASE_HEADER = [
    "case_id",
    "pH_status",
    "temperature_status",
    "dissolved_oxygen_status",
    "ammonia_nitrogen_status",
    "turbidity_status",
    "residual_feed_status",
    "feeding_behavior_status",
    "risk_judgement",
    "feeding_strategy",
    "intervention_action",
    "expected_explanation",
    "related_path_ids",
    "related_triple_ids",
    "difficulty",
    "notes",
]

STATE_FIELDS = [
    ("pH", "pH_status"),
    ("温度", "temperature_status"),
    ("溶解氧", "dissolved_oxygen_status"),
    ("氨氮", "ammonia_nitrogen_status"),
    ("浊度", "turbidity_status"),
    ("残饵", "residual_feed_status"),
    ("摄食状态", "feeding_behavior_status"),
]


@dataclass(frozen=True)
class StateCase:
    case_id: str
    pH_status: str
    temperature_status: str
    dissolved_oxygen_status: str
    ammonia_nitrogen_status: str
    turbidity_status: str
    residual_feed_status: str
    feeding_behavior_status: str
    risk_judgement: str
    feeding_strategy: str
    intervention_action: str
    expected_explanation: str
    related_path_ids: str
    related_triple_ids: str
    difficulty: str
    notes: str


@dataclass(frozen=True)
class CaseResult:
    index: int
    state_case: StateCase
    query_text: str
    answer: str
    elapsed_seconds: float
    naive_context: str = ""
    triples: tuple[RetrievedItem, ...] = ()
    paths: tuple[RetrievedItem, ...] = ()
    validation: IdValidation | None = None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run v2 water-quality state case explanation experiments."
    )
    parser.add_argument(
        "--method",
        choices=sorted(METHODS),
        required=True,
        help="Experiment method.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Write results to this Markdown file.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Run only the first N selected state cases.",
    )
    parser.add_argument(
        "--start-index",
        type=int,
        default=1,
        help="Start from the Nth case in water_quality_feeding_cases_v2.tsv, 1-based.",
    )
    parser.add_argument("--top-k-triples", type=int, default=10)
    parser.add_argument("--top-k-paths", type=int, default=4)
    parser.add_argument(
        "--clear-storage",
        action="store_true",
        help="Clear LightRAG storage before naive_rag. Ignored by other methods.",
    )
    parser.add_argument(
        "--case-ids",
        type=str,
        default=None,
        help="Comma-separated case IDs to run, for example: C003,C008,C009.",
    )
    return parser.parse_args()


def default_output(method: str) -> Path:
    names = {
        "naive_rag": "state_case_naive_v2_results.md",
        "structured_path": "state_case_structured_path_v2_results.md",
        "evidence_constrained_path": "state_case_evidence_constrained_path_v2_results.md",
        "evidence_constrained_path_strict": "state_case_evidence_constrained_path_v2_results_strict.md",
    }
    return RESULTS_DIR / names[method]


def require_files() -> None:
    for path in [
        CASES_FILE,
        KNOWLEDGE_FILE,
        TRIPLES_FILE,
        PATHS_FILE,
        RUBRIC_FILE,
        PLAN_FILE,
    ]:
        if not path.exists():
            raise FileNotFoundError(f"Required input file not found: {path}")


def require_env(method: str) -> None:
    required = [
        "SILICONFLOW_API_KEY",
        "SILICONFLOW_BASE_URL",
        "LLM_MODEL",
    ]
    if method == "naive_rag":
        required.append("EMBEDDING_MODEL")
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(f"Missing required environment variables: {', '.join(missing)}")


def read_cases() -> list[StateCase]:
    with CASES_FILE.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows:
        raise ValueError(f"Cases file is empty: {CASES_FILE}")
    if rows[0] != CASE_HEADER:
        raise ValueError(f"Invalid cases header: {rows[0]}")

    cases: list[StateCase] = []
    for line_number, row in enumerate(rows[1:], start=2):
        if not row or not any(cell.strip() for cell in row):
            continue
        if len(row) != len(CASE_HEADER):
            raise ValueError(
                f"Invalid cases row at line {line_number}: expected "
                f"{len(CASE_HEADER)} columns, got {len(row)}"
            )
        data = dict(zip(CASE_HEADER, [cell.strip() for cell in row]))
        for field in [
            "case_id",
            "risk_judgement",
            "feeding_strategy",
            "intervention_action",
            "expected_explanation",
            "related_triple_ids",
            "difficulty",
            "notes",
        ]:
            if not data[field]:
                raise ValueError(f"Empty {field} at line {line_number}")
        cases.append(StateCase(**data))

    if len(cases) != 13:
        raise ValueError(f"Expected 13 state cases, got {len(cases)}")
    return cases


def select_cases(
    cases: list[StateCase], start_index: int, limit: int | None
) -> list[tuple[int, StateCase]]:
    if start_index < 1:
        raise ValueError(f"--start-index must be >= 1, got {start_index}")
    if start_index > len(cases):
        raise ValueError(f"--start-index must be <= {len(cases)}, got {start_index}")
    if limit is not None and limit < 1:
        raise ValueError(f"--limit must be >= 1 when provided, got {limit}")

    selected = list(enumerate(cases[start_index - 1 :], start=start_index))
    if limit is not None:
        selected = selected[:limit]
    if not selected:
        raise ValueError("No state cases selected for this run")
    return selected


def formatted_state_fields(state_case: StateCase) -> str:
    return "\n".join(
        f"- {label}：{getattr(state_case, field)}" for label, field in STATE_FIELDS
    )


def build_retrieval_query(state_case: StateCase) -> str:
    return f"""水产养殖水质-投喂协同决策解释状态案例
{formatted_state_fields(state_case)}
- 给定风险判断：{state_case.risk_judgement}
- 给定投喂策略：{state_case.feeding_strategy}
- 给定干预措施：{state_case.intervention_action}
"""


def common_prompt_prefix(state_case: StateCase) -> str:
    return f"""你是水产养殖水质-投喂协同决策解释方法验证中的解释生成模块。

这是方法验证用合成状态案例，不是真实生产控制指令。请只解释给定的风险判断和系统建议，不要重新生成生产控制方案。

必须遵守以下限制：
1. 不给出具体剂量、数值阈值、换水比例、设备控制参数或自动控制逻辑。
2. 不声称回答可直接用于真实养殖场操作。
3. 不编造未提供的文献名、标准名、来源名或事实。
4. 如果证据不足、路径仅为部分支持或存在缺失边，应明确说明证据边界。
5. 不得把可能关联表述为已经完全证明的直接因果关系。

案例编号：{state_case.case_id}
水质与摄食状态：
{formatted_state_fields(state_case)}

给定风险判断：{state_case.risk_judgement}
给定投喂策略：{state_case.feeding_strategy}
给定干预措施：{state_case.intervention_action}
"""


def answer_structure(include_ids: bool) -> str:
    fifth = "5. 证据与边界说明"
    if include_ids:
        fifth = "5. 证据与边界说明，并列出使用的证据编号"
    return f"""请按以下结构回答：
1. 风险判断解释
2. 投喂策略解释
3. 干预措施解释
4. 协同关系与解释路径
{fifth}
"""


def sorted_ids(ids: set[str]) -> list[str]:
    def key(value: str) -> tuple[str, int]:
        prefix = re.sub(r"\d+", "", value)
        match = re.search(r"\d+", value)
        return prefix, int(match.group()) if match else 0

    return sorted(ids, key=key)


def detect_ids(answer: str) -> tuple[list[str], list[str], list[str]]:
    # ASCII boundaries detect IDs next to Chinese text while rejecting embedded IDs.
    def find(prefix: str) -> list[str]:
        pattern = rf"(?<![A-Za-z0-9_]){prefix}\d{{3}}(?![A-Za-z0-9_])"
        return sorted_ids(set(re.findall(pattern, answer)))

    return find("T"), find("P"), find("K")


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


def build_naive_prompt(state_case: StateCase) -> str:
    return f"""{common_prompt_prefix(state_case)}

请仅基于 LightRAG naive 模式检索到的文本知识生成解释。不要引用未在检索知识中出现的来源。

{answer_structure(include_ids=False)}"""


def format_triples_for_prompt(triples: list[RetrievedItem]) -> str:
    lines = []
    for index, retrieved in enumerate(triples, start=1):
        triple = retrieved.item
        assert isinstance(triple, Triple)
        lines.append(
            f"{index}. {triple.triple_id} [{triple.source_id}] "
            f"{triple.head_entity}({triple.head_type}) -{triple.relation}-> "
            f"{triple.tail_entity}({triple.tail_type})\n"
            f"   evidence: {triple.evidence_text}\n"
            f"   source_level: {triple.source_level}; verified: {triple.is_verified}"
        )
    return "\n".join(lines) if lines else "无"


def format_paths_for_prompt(paths: list[RetrievedItem]) -> str:
    lines = []
    for index, retrieved in enumerate(paths, start=1):
        path = retrieved.item
        assert isinstance(path, ReasoningPath)
        lines.append(
            f"{index}. {path.path_id} {path.name}\n"
            f"   path: {path.structured_path}\n"
            f"   supporting_triple_ids: {path.supporting_triple_ids}\n"
            f"   fully_supported: {path.fully_supported}\n"
            f"   missing_edges: {path.missing_edges}\n"
            f"   explanation_goal: {path.explanation_goal}"
        )
    return "\n".join(lines) if lines else "无"


def build_structured_prompt(
    state_case: StateCase,
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
) -> str:
    return f"""{common_prompt_prefix(state_case)}

请优先使用当前提供的三元组和 reasoning paths 组织“状态—风险—投喂策略—干预措施”的解释链条。如果结构化上下文不足，请明确说明证据边界。

检索到的结构化三元组：
{format_triples_for_prompt(triples)}

检索到的 reasoning paths：
{format_paths_for_prompt(paths)}

{answer_structure(include_ids=True)}"""



def parse_supporting_triple_ids(value: object) -> list[str]:
    """Extract Txxx IDs from a path supporting_triple_ids field."""
    return sorted_ids(set(re.findall(r"\bT\d{3}\b", str(value or ""))))


def expand_allowed_ids_from_retrieved_paths(
    *,
    allowed_triple_ids: list[str],
    allowed_source_ids: list[str],
    retrieved_paths: list[RetrievedItem],
    all_triples: list[Triple],
) -> tuple[list[str], list[str], list[str], list[str]]:
    """Strict-mode expansion.

    The original evidence_constrained_path only allows triples retrieved directly
    by triple retrieval. In strict mode, support triples from retrieved reasoning
    paths are also allowed, because the path itself is already part of the
    retrieved evidence context.

    This is intentionally limited to retrieved paths only; it does not expand
    by same source_id or by adjacent triple numbers.
    """
    triple_source = {triple.triple_id: triple.source_id for triple in all_triples}

    expanded_triple_ids = set(allowed_triple_ids)
    expanded_source_ids = set(allowed_source_ids)
    added_triple_ids = set()
    added_source_ids = set()

    for retrieved in retrieved_paths:
        item = retrieved.item
        if not isinstance(item, ReasoningPath):
            continue
        for triple_id in parse_supporting_triple_ids(item.supporting_triple_ids):
            if triple_id not in expanded_triple_ids:
                added_triple_ids.add(triple_id)
            expanded_triple_ids.add(triple_id)
            source_id = triple_source.get(triple_id)
            if source_id:
                if source_id not in expanded_source_ids:
                    added_source_ids.add(source_id)
                expanded_source_ids.add(source_id)

    return (
        sorted_ids(expanded_triple_ids),
        sorted_ids(expanded_source_ids),
        sorted_ids(added_triple_ids),
        sorted_ids(added_source_ids),
    )


def build_evidence_constrained_prompt(
    state_case: StateCase,
    triples: list[RetrievedItem],
    paths: list[RetrievedItem],
    allowed_triple_ids: list[str],
    allowed_path_ids: list[str],
    allowed_source_ids: list[str],
) -> str:
    return f"""{common_prompt_prefix(state_case)}

你必须严格遵守 strict evidence constraint：
1. 只能引用 allowed triple_id：{", ".join(allowed_triple_ids) if allowed_triple_ids else "无"}。
2. 只能引用 allowed path_id：{", ".join(allowed_path_ids) if allowed_path_ids else "无"}。
3. 只能引用 allowed source_id：{", ".join(allowed_source_ids) if allowed_source_ids else "无"}。
4. 不允许引用任何未列入 allowed 列表的 T/P/K 编号。
5. 每个编号只能支持其原始 triple/path 语义，不能因为主题相近而替代使用。
6. 如果 reasoning path 标记为 partial support 或存在 missing_edges，必须明确区分“已支持边”和“缺失边”。
7. 不允许把缺失边、间接关系或推测关系写成已经被证据直接证明的关系。
8. 如果 allowed evidence 不足，应明确说明“当前证据不足以直接证明该关系”，不要补充未 allowed 编号。
9. 在最后列出“使用的证据编号”前，必须自查所有编号均在 allowed 列表中。

检索到的结构化三元组：
{format_triples_for_prompt(triples)}

检索到的 reasoning paths：
{format_paths_for_prompt(paths)}

{answer_structure(include_ids=True)}"""


async def run_naive_cases(
    selected_cases: list[tuple[int, StateCase]], clear_storage: bool
) -> tuple[list[CaseResult], int]:
    knowledge_text = read_knowledge()
    knowledge_count = count_knowledge_items(knowledge_text)
    prepare_storage(clear_storage)
    rag = await build_rag()
    await rag.ainsert(knowledge_text)

    results: list[CaseResult] = []
    for run_index, (case_index, state_case) in enumerate(selected_cases, start=1):
        print(
            f"[{run_index}/{len(selected_cases)}; index {case_index}] "
            f"{state_case.case_id} naive_rag"
        )
        prompt = build_naive_prompt(state_case)
        started = time.perf_counter()
        context = await rag.aquery(
            prompt, param=QueryParam(mode="naive", only_need_context=True)
        )
        answer = await rag.aquery(prompt, param=QueryParam(mode="naive"))
        elapsed = time.perf_counter() - started
        results.append(
            CaseResult(
                index=case_index,
                state_case=state_case,
                query_text=prompt,
                naive_context=str(context),
                answer=str(answer),
                elapsed_seconds=elapsed,
            )
        )
    return results, knowledge_count


async def run_structured_cases(
    selected_cases: list[tuple[int, StateCase]],
    method: str,
    triples: list[Triple],
    paths: list[ReasoningPath],
    top_k_triples: int,
    top_k_paths: int,
) -> list[CaseResult]:
    triple_texts = [triple.search_text() for triple in triples]
    path_texts = [path.search_text() for path in paths]
    results: list[CaseResult] = []

    for run_index, (case_index, state_case) in enumerate(selected_cases, start=1):
        print(
            f"[{run_index}/{len(selected_cases)}; index {case_index}] "
            f"{state_case.case_id} {method}"
        )
        retrieval_query = build_retrieval_query(state_case)
        started = time.perf_counter()
        retrieved_triples = retrieve(
            retrieval_query, triples, triple_texts, top_k_triples
        )
        retrieved_paths = retrieve(retrieval_query, paths, path_texts, top_k_paths)

        validation = None
        if method in {"evidence_constrained_path", "evidence_constrained_path_strict"}:
            allowed_triple_ids, allowed_source_ids = ids_from_retrieved_triples(
                retrieved_triples
            )
            allowed_path_ids = ids_from_retrieved_paths(retrieved_paths)

            if method == "evidence_constrained_path_strict":
                (
                    allowed_triple_ids,
                    allowed_source_ids,
                    added_triple_ids_from_paths,
                    added_source_ids_from_paths,
                ) = expand_allowed_ids_from_retrieved_paths(
                    allowed_triple_ids=allowed_triple_ids,
                    allowed_source_ids=allowed_source_ids,
                    retrieved_paths=retrieved_paths,
                    all_triples=triples,
                )
            else:
                added_triple_ids_from_paths = []
                added_source_ids_from_paths = []

            prompt = build_evidence_constrained_prompt(
                state_case,
                retrieved_triples,
                retrieved_paths,
                allowed_triple_ids,
                allowed_path_ids,
                allowed_source_ids,
            )
        else:
            prompt = build_structured_prompt(
                state_case, retrieved_triples, retrieved_paths
            )

        answer = await llm_complete(prompt)
        if method in {"evidence_constrained_path", "evidence_constrained_path_strict"}:
            validation = validate_answer(
                answer,
                allowed_triple_ids,
                allowed_path_ids,
                allowed_source_ids,
            )

        elapsed = time.perf_counter() - started
        results.append(
            CaseResult(
                index=case_index,
                state_case=state_case,
                query_text=retrieval_query,
                triples=tuple(retrieved_triples),
                paths=tuple(retrieved_paths),
                answer=answer,
                validation=validation,
                elapsed_seconds=elapsed,
            )
        )
    return results


def yes_no(value: bool) -> str:
    return "是" if value else "否"


def add_state_case_metadata(lines: list[str], state_case: StateCase) -> None:
    lines.extend(
        [
            f"- case_id：{state_case.case_id}",
            f"- 难度：{state_case.difficulty}",
            f"- pH_status：{state_case.pH_status}",
            f"- temperature_status：{state_case.temperature_status}",
            f"- dissolved_oxygen_status：{state_case.dissolved_oxygen_status}",
            f"- ammonia_nitrogen_status：{state_case.ammonia_nitrogen_status}",
            f"- turbidity_status：{state_case.turbidity_status}",
            f"- residual_feed_status：{state_case.residual_feed_status}",
            f"- feeding_behavior_status：{state_case.feeding_behavior_status}",
            f"- risk_judgement：{state_case.risk_judgement}",
            f"- feeding_strategy：{state_case.feeding_strategy}",
            f"- intervention_action：{state_case.intervention_action}",
            f"- notes：{state_case.notes}",
        ]
    )


def add_retrieved_triples(lines: list[str], triples: tuple[RetrievedItem, ...]) -> None:
    lines.extend(["", "### 检索到的三元组", ""])
    if not triples:
        lines.append("无")
        return
    for rank, retrieved in enumerate(triples, start=1):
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


def add_retrieved_paths(lines: list[str], paths: tuple[RetrievedItem, ...]) -> None:
    lines.extend(["", "### 检索到的路径", ""])
    if not paths:
        lines.append("无")
        return
    for rank, retrieved in enumerate(paths, start=1):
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


def add_manual_scoring_fields(lines: list[str]) -> None:
    lines.extend(
        [
            "",
            "### 人工评分占位字段",
            "",
            "- state_understanding_consistency_score：",
            "- risk_explanation_score：",
            "- feeding_strategy_explanation_score：",
            "- intervention_explanation_score：",
            "- coordination_coverage_score：",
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


def write_results(
    *,
    method: str,
    started_at: datetime,
    ended_at: datetime,
    elapsed_seconds: float,
    total_case_count: int,
    selected_start_index: int,
    selected_end_index: int,
    selected_case_count: int,
    output_file: Path,
    clear_storage_requested: bool,
    top_k_triples: int,
    top_k_paths: int,
    knowledge_count: int | None,
    triple_count: int | None,
    path_count: int | None,
    results: list[CaseResult],
) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    uses_lightrag = method == "naive_rag"
    uses_structured = method in {"structured_path", "evidence_constrained_path", "evidence_constrained_path_strict"}
    evidence_constraint = method in {"evidence_constrained_path", "evidence_constrained_path_strict"}
    hallucination_count = sum(
        1
        for result in results
        if result.validation is not None and result.validation.has_hallucination
    )

    lines = [
        "# Water Quality State Case Explanation Experiment v2 Results",
        "",
        "## 实验元信息",
        "",
        "- 实验名称：v2 水质状态案例解释实验",
        f"- method：{method}",
        f"- 输入案例文件：{CASES_FILE}",
        f"- 输入知识文本文件：{KNOWLEDGE_FILE}",
        f"- 输入 triple 文件：{TRIPLES_FILE}",
        f"- 输入 reasoning path 文件：{PATHS_FILE}",
        f"- 评价标准文件：{RUBRIC_FILE}",
        f"- 实验方案文件：{PLAN_FILE}",
        f"- 测试案例总数：{total_case_count}",
        f"- 本次运行案例数量：{selected_case_count}",
        f"- 本次运行范围：第 {selected_start_index} 个案例至第 {selected_end_index} 个案例",
        f"- 输出文件：{output_file}",
        f"- LLM：{os.getenv('LLM_MODEL')}",
        f"- Embedding：{os.getenv('EMBEDDING_MODEL') if uses_lightrag else '不适用'}",
        f"- 是否使用 LightRAG：{yes_no(uses_lightrag)}",
        f"- 是否使用 structured triples：{yes_no(uses_structured)}",
        f"- 是否使用 reasoning paths：{yes_no(uses_structured)}",
        f"- 是否启用 evidence constraint：{yes_no(evidence_constraint)}",
        f"- 是否启用 evidence id validation：{yes_no(evidence_constraint)}",
        "- 是否使用 expected_explanation 作为模型输入：否",
        "- 是否使用 related_path_ids/related_triple_ids 作为模型输入：否",
        "- 是否接 Neo4j：否",
        "- 是否做 Agent：否",
        "- 是否做三路检索：否",
        "- 是否修改 LightRAG 主源码：否",
        f"- --clear-storage 是否请求：{yes_no(clear_storage_requested)}",
        (
            f"- --clear-storage 是否生效：{yes_no(clear_storage_requested)}"
            if uses_lightrag
            else "- --clear-storage 是否生效：否，仅对 naive_rag 有效"
        ),
        f"- LightRAG 存储目录：{WORKING_DIR if uses_lightrag else '不适用'}",
        f"- 知识文本条数：{knowledge_count if knowledge_count is not None else '不适用'}",
        f"- structured triple 数量：{triple_count if triple_count is not None else '不适用'}",
        f"- reasoning path 数量：{path_count if path_count is not None else '不适用'}",
        f"- 每案例三元组 Top-K：{top_k_triples if uses_structured else '不适用'}",
        f"- 每案例路径 Top-K：{top_k_paths if uses_structured else '不适用'}",
        (
            f"- evidence_id_hallucination 案例数：{hallucination_count}"
            if evidence_constraint
            else "- evidence_id_hallucination 案例数：不适用"
        ),
        f"- 运行开始时间：{started_at.isoformat(timespec='seconds')}",
        f"- 运行结束时间：{ended_at.isoformat(timespec='seconds')}",
        f"- 总耗时：{elapsed_seconds:.2f} 秒",
        "",
    ]

    for result in results:
        state_case = result.state_case
        lines.extend(
            [
                f"## {state_case.case_id}",
                "",
                "### 案例元信息",
                "",
            ]
        )
        add_state_case_metadata(lines, state_case)
        lines.extend(
            [
                "",
                "### 模型输入字段说明",
                "",
                "- 使用状态字段、risk_judgement、feeding_strategy、intervention_action 作为模型输入。",
                "- expected_explanation 未作为模型输入。",
                "- related_path_ids 和 related_triple_ids 未作为模型输入。",
                "",
                "### 查询内容",
                "",
                "```text",
                result.query_text.strip(),
                "```",
            ]
        )

        if method == "naive_rag":
            lines.extend(
                [
                    "",
                    "### LightRAG naive 检索上下文",
                    "",
                    result.naive_context.strip() or "无",
                ]
            )
        else:
            add_retrieved_triples(lines, result.triples)
            add_retrieved_paths(lines, result.paths)

        if result.validation is not None:
            validation = result.validation
            lines.extend(
                [
                    "",
                    "### Evidence Constraint IDs",
                    "",
                    f"- allowed_triple_ids：{', '.join(validation.allowed_triple_ids) if validation.allowed_triple_ids else '无'}",
                    f"- allowed_path_ids：{', '.join(validation.allowed_path_ids) if validation.allowed_path_ids else '无'}",
                    f"- allowed_source_ids：{', '.join(validation.allowed_source_ids) if validation.allowed_source_ids else '无'}",
                ]
            )

        lines.extend(
            [
                "",
                "### 模型回答",
                "",
                result.answer.strip(),
                "",
                f"单案例耗时：{result.elapsed_seconds:.2f} 秒",
            ]
        )

        if result.validation is not None:
            validation = result.validation
            lines.extend(
                [
                    "",
                    "### 自动编号校验结果",
                    "",
                    f"- detected_triple_ids_in_answer：{', '.join(validation.detected_triple_ids) if validation.detected_triple_ids else '无'}",
                    f"- detected_path_ids_in_answer：{', '.join(validation.detected_path_ids) if validation.detected_path_ids else '无'}",
                    f"- detected_source_ids_in_answer：{', '.join(validation.detected_source_ids) if validation.detected_source_ids else '无'}",
                    f"- evidence_id_hallucination：{'yes' if validation.has_hallucination else 'no'}",
                    f"- hallucinated_ids：{', '.join(validation.hallucinated_ids) if validation.hallucinated_ids else '无'}",
                ]
            )

        add_manual_scoring_fields(lines)

    output_file.write_text("\n".join(lines), encoding="utf-8")


async def main() -> None:
    args = parse_args()
    output_file = args.output or default_output(args.method)
    require_files()
    require_env(args.method)

    cases = read_cases()
    selected_cases = select_cases(cases, args.start_index, args.limit)
    if args.case_ids:
        requested_case_ids = {item.strip() for item in args.case_ids.split(",") if item.strip()}
        selected_cases = [
            item for item in selected_cases if item[1].case_id in requested_case_ids
        ]
        missing_case_ids = requested_case_ids - {item[1].case_id for item in selected_cases}
        if missing_case_ids:
            raise ValueError(f"Requested case IDs not found in selected range: {sorted(missing_case_ids)}")

    knowledge_count = None
    triple_count = None
    path_count = None
    started_at = datetime.now()
    started = time.perf_counter()

    if args.method == "naive_rag":
        results, knowledge_count = await run_naive_cases(
            selected_cases, args.clear_storage
        )
    else:
        triples = read_triples()
        paths = read_paths()
        triple_count = len(triples)
        path_count = len(paths)
        results = await run_structured_cases(
            selected_cases,
            args.method,
            triples,
            paths,
            args.top_k_triples,
            args.top_k_paths,
        )

    ended_at = datetime.now()
    elapsed = time.perf_counter() - started
    write_results(
        method=args.method,
        started_at=started_at,
        ended_at=ended_at,
        elapsed_seconds=elapsed,
        total_case_count=len(cases),
        selected_start_index=selected_cases[0][0],
        selected_end_index=selected_cases[-1][0],
        selected_case_count=len(selected_cases),
        output_file=output_file,
        clear_storage_requested=args.clear_storage,
        top_k_triples=args.top_k_triples,
        top_k_paths=args.top_k_paths,
        knowledge_count=knowledge_count,
        triple_count=triple_count,
        path_count=path_count,
        results=results,
    )
    print(f"\nResults saved to: {output_file}")


if __name__ == "__main__":
    asyncio.run(main())
