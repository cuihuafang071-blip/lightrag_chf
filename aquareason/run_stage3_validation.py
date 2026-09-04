"""Run the bounded no-LLM Stage 3 end-to-end validation."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

from .benchmark import BuiltBenchmark, Stage3BenchmarkBuilder
from .data import FWIDataset
from .evaluator import IndependentEvaluator
from .evidence import build_observation_evidence, canonical_json
from .tools import (
    ANOMALY_TOOL_NAME,
    SENSOR_TOOL_NAME,
    anomaly_tool,
    run_tool,
    sensor_suspect_tool,
)


def _tool_for_task(task_type: str) -> str:
    mapping = {
        "T1_TREND": "stage3_endpoint_median_trend",
        "T2_CHANGE_POINT": "stage3_single_mean_shift",
        "T3_OBSERVATION_ANOMALY": ANOMALY_TOOL_NAME,
        "T4_SENSOR_SUSPECT": SENSOR_TOOL_NAME,
    }
    try:
        return mapping[task_type]
    except KeyError as exc:
        raise RuntimeError(f"T5 and unknown tasks are not implemented in Stage 3: {task_type}") from exc


def execute_benchmark(dataset: FWIDataset, benchmark: BuiltBenchmark) -> dict[str, Any]:
    evaluator = IndependentEvaluator(dataset)
    records: list[dict[str, Any]] = []
    for case in benchmark.cases:
        window = benchmark.windows[case.public.case_id]
        tool_name = _tool_for_task(case.public.task_type)
        primary = run_tool(tool_name, window, case.public.variable)
        anomaly = primary if tool_name == ANOMALY_TOOL_NAME else anomaly_tool(window, case.public.variable)
        sensor = primary if tool_name == SENSOR_TOOL_NAME else sensor_suspect_tool(window, case.public.variable)
        evidence = build_observation_evidence(window, case.public.variable, case.public.window_id, primary, anomaly, sensor)
        evaluation = evaluator.evaluate(case, evidence.to_dict())
        records.append(
            {
                "case_id": case.public.case_id,
                "task_type": case.public.task_type,
                "tool_name": primary.tool_name,
                "tool_status": primary.tool_status,
                "observation_state": evidence.qc_state["observation_state"],
                "source_hash": evidence.source_hash,
                "evidence_hash": evidence.evidence_hash,
                "evaluation_passed": evaluation.passed,
                "failed_checks": sorted(name for name, passed in evaluation.checks.items() if not passed),
            }
        )
    return {
        "pipeline": "FWI_CANONICAL_TO_TOOL_TO_OBSERVATION_EVIDENCE_TO_INDEPENDENT_EVALUATOR",
        "llm_used": False,
        "formal_benchmark_built": False,
        "formal_split_created": benchmark.formal_split_created,
        "benchmark_status": benchmark.benchmark_status,
        "case_count": len(records),
        "cases_passed": sum(record["evaluation_passed"] for record in records),
        "cases_failed": sum(not record["evaluation_passed"] for record in records),
        "state_coverage": dict(sorted(Counter(record["observation_state"] for record in records).items())),
        "tool_coverage": dict(sorted(Counter(record["tool_name"] for record in records).items())),
        "records": records,
    }


def validate(dataset_root: str | Path) -> dict[str, Any]:
    dataset = FWIDataset.load(dataset_root)
    first_benchmark = Stage3BenchmarkBuilder(dataset).build()
    second_benchmark = Stage3BenchmarkBuilder(dataset).build()
    first = execute_benchmark(dataset, first_benchmark)
    second = execute_benchmark(dataset, second_benchmark)
    determinism_passed = canonical_json(first) == canonical_json(second)
    case_identity_passed = [case.public.case_id for case in first_benchmark.cases] == [case.public.case_id for case in second_benchmark.cases]
    return {
        "stage": "STAGE3_MINIMAL_BENCHMARK_TOOLS_EVALUATOR",
        "stage3_status": "READY_FOR_GPT_STAGE3_REVIEW" if first["cases_failed"] == 0 and determinism_passed and case_identity_passed else "STAGE3_BLOCKED_REQUIRES_GPT_REVIEW",
        "dataset_id": "fwi_continuous_water_quality_monitoring",
        "dataset_version": "GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1",
        "continuous_ponds_loaded": len(dataset.pond_ids),
        "continuous_rows_loaded": dataset.row_count,
        "determinism_passed": determinism_passed,
        "case_identity_determinism_passed": case_identity_passed,
        "stage3_closed": False,
        "stage4_started": False,
        "validation": first,
    }


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--dataset-root",
        type=Path,
        default=repo_root / "inputs/aquareason_stage2_fwi/Data-Campaign-Data",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=repo_root / "results_v3/aquareason/aquareason_stage3_validation_summary_v1.json",
    )
    args = parser.parse_args()
    summary = validate(args.dataset_root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if summary["stage3_status"] == "READY_FOR_GPT_STAGE3_REVIEW" else 1


if __name__ == "__main__":
    raise SystemExit(main())
