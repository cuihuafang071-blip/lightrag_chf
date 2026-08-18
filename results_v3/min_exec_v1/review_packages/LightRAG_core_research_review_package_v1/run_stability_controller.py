#!/usr/bin/env python3
"""N-run stability controller for existing v3 aquaculture runners.

The controller is a callable validation utility. It is not invoked by the
standard runners unless a user explicitly runs this script.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import random
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any


VALIDATION_OUTPUT_DIR = Path("results_v3/validation_layer_outputs")
STABILITY_OUTPUT_DIR = VALIDATION_OUTPUT_DIR / "stability_outputs"

MIN_EXEC_DATASET_INPUTS = {
    "hold7": Path("results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv"),
    "sanity25": Path("results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv"),
}


@dataclass(frozen=True)
class StabilitySampleResult:
    sample_id: str
    run_outputs: dict[str, str]
    consistency_index: float


def set_seed(seed: int) -> None:
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)


def consistency_index(outputs: list[str]) -> float:
    if len(outputs) <= 1:
        return 1.0
    scores = []
    for left_index in range(len(outputs)):
        for right_index in range(left_index + 1, len(outputs)):
            scores.append(SequenceMatcher(None, outputs[left_index], outputs[right_index]).ratio())
    return round(sum(scores) / max(1, len(scores)), 4)


def _sample_id(result: Any) -> str:
    record = getattr(result, "record", None)
    return str(
        getattr(record, "record_id", None)
        or getattr(record, "question_id", None)
        or getattr(record, "case_id", None)
        or "unknown_sample"
    )


async def run_no_retrieval(args: argparse.Namespace) -> list[Any]:
    import run_no_retrieval_tests_v3 as runner

    input_file = args.input or runner.DEFAULT_INPUTS[args.task]
    records = runner.read_input_records(
        task=args.task,
        input_file=input_file,
        start_index=args.start_index,
        limit=args.limit,
        dataset_split=args.dataset_split,
    )
    return await runner.run_records(task=args.task, records=records, dry_run=args.dry_run)


async def run_structured(args: argparse.Namespace) -> list[Any]:
    import run_structured_path_tests_v3 as runner

    records = runner.read_questions(
        args.questions,
        start_index=args.start_index,
        limit=args.limit,
        dataset_split=args.dataset_split,
    )
    triples = runner.read_triples(args.triples)
    paths = runner.read_paths(args.paths)
    return await runner.run_records(
        records=records,
        triples=triples,
        paths=paths,
        top_k_triples=args.top_k_triples,
        top_k_paths=args.top_k_paths,
        min_rerank_score=args.min_rerank_score,
        dry_run=args.dry_run,
    )


async def run_evidence(args: argparse.Namespace) -> list[Any]:
    import run_evidence_constrained_path_tests_v3 as runner

    records = runner.read_questions(
        args.questions,
        start_index=args.start_index,
        limit=args.limit,
        dataset_split=args.dataset_split,
    )
    triples = runner.read_triples(args.triples)
    paths = runner.read_paths(args.paths)
    return await runner.run_records(
        records=records,
        triples=triples,
        paths=paths,
        top_k_triples=args.top_k_triples,
        top_k_paths=args.top_k_paths,
        min_rerank_score=args.min_rerank_score,
        dry_run=args.dry_run,
        retry_on_invalid_ids=False,
        max_id_retry=0,
        promptfix_targeted_v3_1=False,
        promptfix_micro_v3_1=False,
        promptfix_micro_v3_1_v2=False,
        promptfix_micro_v3_1_v3=False,
        evidence_traceability_gate_v3_1=False,
        v3_2_canonicalize_semantic_fails=False,
        v3_2_use_bounded_skeleton_template=False,
        v3_2_rollback_cherry_pick=False,
        v3_3_boundary_aware_canonicalization=False,
        v3_4_use_conservative_skeleton_template=False,
    )


async def run_stability(args: argparse.Namespace) -> list[StabilitySampleResult]:
    runners = {
        "no-retrieval": run_no_retrieval,
        "structured-path": run_structured,
        "evidence-constrained": run_evidence,
    }
    collected: dict[str, dict[str, str]] = {}
    for run_number in range(1, args.runs + 1):
        set_seed(args.seed + run_number - 1)
        results = await runners[args.path](args)
        for result in results:
            collected.setdefault(_sample_id(result), {})[f"run_{run_number}_output"] = getattr(
                result, "answer", ""
            )
    return [
        StabilitySampleResult(
            sample_id=sample_id,
            run_outputs=outputs,
            consistency_index=consistency_index(list(outputs.values())),
        )
        for sample_id, outputs in collected.items()
    ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run N-run stability validation for v3 paths.")
    parser.add_argument("--path", choices=["no-retrieval", "structured-path", "evidence-constrained"], required=True)
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--task", choices=["questions", "state_cases"], default="questions")
    parser.add_argument("--input", type=Path, default=None)
    parser.add_argument("--questions", type=Path, default=Path("aquaculture_questions_v3.tsv"))
    parser.add_argument("--triples", type=Path, default=Path("aquaculture_triples_v3.tsv"))
    parser.add_argument("--paths", type=Path, default=Path("aquaculture_reasoning_paths_v3.md"))
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--start-index", type=int, default=1)
    parser.add_argument("--dataset-split", type=str, default=None)
    parser.add_argument("--top-k-triples", type=int, default=10)
    parser.add_argument("--top-k-paths", type=int, default=4)
    parser.add_argument("--min-rerank-score", type=float, default=None)
    parser.add_argument("--output", type=Path, default=None)
    return parser.parse_args()


def write_results(results: list[StabilitySampleResult], *, path_name: str, output: Path | None) -> Path:
    output_file = output or STABILITY_OUTPUT_DIR / f"{path_name.replace('-', '_')}_stability_results.json"
    output_file.parent.mkdir(parents=True, exist_ok=True)
    payload = []
    for result in results:
        record = {
            "sample_id": result.sample_id,
            **result.run_outputs,
            "consistency_index": result.consistency_index,
        }
        payload.append(record)
    output_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return output_file


def serialize_stability_results(results: list[StabilitySampleResult]) -> list[dict[str, Any]]:
    return [
        {
            "sample_id": result.sample_id,
            **result.run_outputs,
            "consistency_index": result.consistency_index,
        }
        for result in results
    ]


def _run_sync(coro):
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro)
    raise RuntimeError("Synchronous stability wrapper cannot run inside an active event loop.")


def run_stability_controller(
    *,
    dataset: str,
    path: str,
    N: int = 3,
    seed: int = 13,
    dry_run: bool = False,
    start_index: int = 1,
    limit: int | None = None,
    dataset_split: str | None = None,
) -> list[dict[str, Any]]:
    """Callable wrapper used by minimal execution orchestration."""

    if dataset not in MIN_EXEC_DATASET_INPUTS:
        raise ValueError(f"Unsupported stability dataset: {dataset}")
    if path not in {"no-retrieval", "structured-path", "evidence-constrained"}:
        raise ValueError(f"Unsupported stability path: {path}")
    args = argparse.Namespace(
        path=path,
        runs=N,
        seed=seed,
        dry_run=dry_run,
        task="questions",
        input=MIN_EXEC_DATASET_INPUTS[dataset],
        questions=MIN_EXEC_DATASET_INPUTS[dataset],
        triples=Path("aquaculture_triples_v3.tsv"),
        paths=Path("aquaculture_reasoning_paths_v3.md"),
        limit=limit,
        start_index=start_index,
        dataset_split=dataset_split,
        top_k_triples=10,
        top_k_paths=4,
        min_rerank_score=None,
        output=None,
    )
    if args.runs < 1:
        raise ValueError("N must be >= 1")
    return serialize_stability_results(_run_sync(run_stability(args)))


async def async_main() -> None:
    args = parse_args()
    if args.runs < 1:
        raise ValueError("--runs must be >= 1")
    results = await run_stability(args)
    output_file = write_results(results, path_name=args.path, output=args.output)
    print(f"Stability results saved to: {output_file}")


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
