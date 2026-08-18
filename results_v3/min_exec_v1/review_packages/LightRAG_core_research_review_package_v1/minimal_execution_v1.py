#!/usr/bin/env python3
"""LightRAG Minimal Execution v1 orchestration.

Scope:
- hold7 + sanity25
- 3 paths comparison
- evaluation_engine_v1 + taxonomy + protocol logging
- optional stability for P3/evidence-constrained only
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from evaluation_engine_v1 import evaluate_runner_result, write_evaluation_scores
from experimental_protocol_v1 import write_protocol_log
from run_evidence_constrained_path_tests_v3 import (
    parse_sample_ids_arg,
    run_evidence_constrained,
)
from run_no_retrieval_tests_v3 import run_no_retrieval
from run_stability_controller import run_stability_controller
from run_structured_path_tests_v3 import run_structured_path
from semantic_boundary_taxonomy import (
    classify_runner_results_with_records,
    write_taxonomy_results,
)


DATASETS = ["hold7", "sanity25"]
PATHS = ["no-retrieval", "structured-path", "evidence-constrained"]
OUTPUT_ROOT = Path("results_v3/min_exec_v1")
DEFINITION_LOCK_VERSION = "v3_2"
COMPLIANCE_STATUS_BEFORE_EXECUTION = "DEFINITION_COMPLIANT"
STRUCTURED_PATH_MODE = "clean_lexical_baseline"
CELL_RUN_INTENTS = ["fresh_bounded_cell", "failed_run_recovery"]


def run_path(
    dataset: str,
    path: str,
    *,
    dry_run: bool,
    skip_dotenv: bool,
    use_clean_structured_baseline: bool = True,
    sample_ids: list[str] | None = None,
) -> list[Any]:
    if sample_ids is not None and (dataset != "sanity25" or path != "evidence-constrained"):
        raise ValueError(
            "--sample-ids is only supported for sanity25 evidence-constrained cell-runs"
        )
    if path == "no-retrieval":
        return run_no_retrieval(dataset, dry_run=dry_run, skip_dotenv=skip_dotenv)
    if path == "structured-path":
        return run_structured_path(
            dataset,
            dry_run=dry_run,
            skip_dotenv=skip_dotenv,
            structured_lexical_baseline_lock=use_clean_structured_baseline,
        )
    if path == "evidence-constrained":
        return run_evidence_constrained(
            dataset,
            dry_run=dry_run,
            skip_dotenv=skip_dotenv,
            sample_ids=sample_ids,
        )
    raise ValueError(path)


def write_path_outputs(
    dataset: str,
    path: str,
    results: list[Any],
    *,
    output_root: Path,
) -> dict[str, str]:
    evals = [evaluate_runner_result(result, path_name=path) for result in results]
    eval_path_target = output_root / f"{dataset}_{path}_scores.jsonl"
    eval_path = write_evaluation_scores(
        evals,
        path_name=f"{dataset}_{path}",
        output_file=eval_path_target,
    )

    taxonomy_records, taxonomy_failures = classify_runner_results_with_records(
        results,
        path_name=f"{dataset}_{path}",
    )
    tax_path = write_taxonomy_results(
        taxonomy_records,
        path_name=f"{dataset}_{path}",
        output_dir=output_root,
    )

    protocol_path = write_protocol_log(
        path_name=f"{dataset}_{path}",
        results=results,
        evaluations=evals,
        taxonomy_failures=taxonomy_failures,
        output_dir=output_root,
    )

    return {
        "eval_path": str(eval_path),
        "taxonomy_path": str(tax_path),
        "protocol_path": str(protocol_path),
    }


def _result_sample_id(result: Any) -> str:
    record = getattr(result, "record", None)
    if record is not None:
        question_id = getattr(record, "question_id", "")
        if question_id:
            return str(question_id)
    sample_id = getattr(result, "sample_id", "")
    return str(sample_id or "unknown_sample")


def run_all(
    *,
    dry_run: bool = False,
    skip_dotenv: bool = False,
    run_stability: bool = True,
    use_clean_structured_baseline: bool = True,
    output_root: Path = OUTPUT_ROOT,
) -> dict[str, Any]:
    output_root.mkdir(parents=True, exist_ok=True)
    all_results: dict[str, dict[str, dict[str, str]]] = {}

    for dataset in DATASETS:
        all_results[dataset] = {}
        for path in PATHS:
            print(f"Running {dataset} | {path}")
            results = run_path(
                dataset,
                path,
                dry_run=dry_run,
                skip_dotenv=skip_dotenv,
                use_clean_structured_baseline=use_clean_structured_baseline,
            )
            all_results[dataset][path] = write_path_outputs(
                dataset,
                path,
                results=results,
                output_root=output_root,
            )

    stability_path = ""
    if run_stability:
        print("Running stability check for evidence-constrained only...")
        stability = run_stability_controller(
            dataset="hold7",
            path="evidence-constrained",
            N=3,
            dry_run=dry_run,
        )
        stability_path_obj = output_root / "stability_index.json"
        stability_path_obj.write_text(
            json.dumps(stability, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        stability_path = str(stability_path_obj)

    summary = {
        "datasets": DATASETS,
        "paths": PATHS,
        "outputs": all_results,
        "stability_path": stability_path,
        "dry_run": dry_run,
        "structured_path_mode": (
            STRUCTURED_PATH_MODE
            if use_clean_structured_baseline
            else "legacy_contaminated"
        ),
        "structured_lexical_baseline_lock": use_clean_structured_baseline,
        "legacy_structured_path_used": not use_clean_structured_baseline,
        "definition_lock_version": DEFINITION_LOCK_VERSION,
        "compliance_status_before_execution": COMPLIANCE_STATUS_BEFORE_EXECUTION,
        "note": "Minimal execution completed. No model modification or data modification performed.",
    }
    summary_path = output_root / "summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE: Minimal execution finished.")
    return summary


def run_cell(
    dataset: str,
    path: str,
    *,
    dry_run: bool = False,
    skip_dotenv: bool = False,
    output_root: Path,
    use_clean_structured_baseline: bool = True,
    cell_run_intent: str = "fresh_bounded_cell",
    recovery_from: str | None = None,
    source_failed_run_status: str | None = None,
    sample_ids: list[str] | None = None,
) -> dict[str, Any]:
    if cell_run_intent not in CELL_RUN_INTENTS:
        raise ValueError(f"Unsupported cell-run intent: {cell_run_intent}")
    if sample_ids is not None and (dataset != "sanity25" or path != "evidence-constrained"):
        raise ValueError(
            "--sample-ids is only supported for sanity25 evidence-constrained cell-runs"
        )
    if cell_run_intent == "failed_run_recovery" and (
        not recovery_from or not source_failed_run_status
    ):
        raise ValueError(
            "failed_run_recovery requires recovery_from and source_failed_run_status"
        )

    output_root.mkdir(parents=True, exist_ok=True)
    print(f"Running cell {dataset} | {path}")
    results = run_path(
        dataset,
        path,
        dry_run=dry_run,
        skip_dotenv=skip_dotenv,
        use_clean_structured_baseline=use_clean_structured_baseline,
        sample_ids=sample_ids,
    )
    executed_sample_ids = [_result_sample_id(result) for result in results]
    if sample_ids is not None and executed_sample_ids != sample_ids:
        raise ValueError(
            "executed sample IDs do not match requested order: "
            f"requested={sample_ids}; executed={executed_sample_ids}"
        )
    cell_outputs = write_path_outputs(
        dataset,
        path,
        results=results,
        output_root=output_root,
    )

    is_recovery = cell_run_intent == "failed_run_recovery"
    note = (
        "Cell-run recovery artifact. No stability or aggregation performed."
        if is_recovery
        else "Fresh bounded cell-run artifact. No stability or aggregation performed."
    )
    summary = {
        "run_scope": "cell_run",
        "cell_run_intent": cell_run_intent,
        "is_recovery": is_recovery,
        "dataset": dataset,
        "path": path,
        "outputs": {dataset: {path: cell_outputs}},
        "recovery_from": recovery_from if is_recovery else None,
        "source_failed_run_status": source_failed_run_status if is_recovery else None,
        "sample_selection_mode": "fixed_sample_ids" if sample_ids is not None else "full_dataset",
        "requested_sample_ids": sample_ids or [],
        "executed_sample_ids": executed_sample_ids,
        "sample_count": len(executed_sample_ids),
        "dry_run": dry_run,
        "stability_enabled": False,
        "stability_path": "",
        "structured_path_mode": (
            STRUCTURED_PATH_MODE
            if use_clean_structured_baseline
            else "legacy_contaminated"
        ),
        "structured_lexical_baseline_lock": use_clean_structured_baseline,
        "legacy_structured_path_used": not use_clean_structured_baseline,
        "definition_lock_version": DEFINITION_LOCK_VERSION,
        "compliance_status_before_execution": COMPLIANCE_STATUS_BEFORE_EXECUTION,
        "note": note,
    }
    summary_path = output_root / "summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE: Cell run finished.")
    return summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run LightRAG Minimal Execution v1.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skip-dotenv", action="store_true")
    parser.add_argument("--skip-stability", action="store_true")
    parser.add_argument("--dataset", choices=DATASETS, default=None)
    parser.add_argument("--path", choices=PATHS, default=None)
    parser.add_argument("--output-scope", type=Path, default=None)
    parser.add_argument(
        "--cell-run-intent",
        choices=CELL_RUN_INTENTS,
        default="fresh_bounded_cell",
    )
    parser.add_argument("--recovery-from", default=None)
    parser.add_argument("--source-failed-run-status", default=None)
    parser.add_argument(
        "--sample-ids",
        type=str,
        default=None,
        help="Comma-separated sample IDs for a fixed sanity25 evidence-constrained cell-run.",
    )
    args = parser.parse_args()

    cell_requested = args.dataset is not None or args.path is not None
    sample_ids_requested = args.sample_ids is not None
    if cell_requested:
        if args.dataset is None or args.path is None:
            parser.error("--dataset and --path must be provided together for cell-run.")
        if sample_ids_requested and (
            args.dataset != "sanity25" or args.path != "evidence-constrained"
        ):
            parser.error(
                "--sample-ids is only supported for --dataset sanity25 --path evidence-constrained."
            )
        if sample_ids_requested:
            try:
                args.sample_ids = parse_sample_ids_arg(args.sample_ids)
            except ValueError as exc:
                parser.error(str(exc))
        if args.output_scope is None:
            parser.error("--output-scope is required for cell-run.")
        if args.output_scope.resolve() == OUTPUT_ROOT.resolve():
            parser.error("--output-scope must not be the main results_v3/min_exec_v1 directory.")
        if not args.skip_stability:
            parser.error("cell-run requires --skip-stability.")
        if args.cell_run_intent == "failed_run_recovery" and (
            not args.recovery_from or not args.source_failed_run_status
        ):
            parser.error(
                "failed_run_recovery requires --recovery-from and --source-failed-run-status."
            )
    else:
        provenance_args = {
            "--cell-run-intent",
            "--recovery-from",
            "--source-failed-run-status",
            "--sample-ids",
        }
        if any(
            arg in provenance_args or any(arg.startswith(f"{flag}=") for flag in provenance_args)
            for arg in sys.argv[1:]
        ):
            parser.error("cell-run provenance arguments require --dataset and --path.")
        args.sample_ids = None

    return args


def main() -> None:
    args = parse_args()
    if args.dataset is not None and args.path is not None:
        run_cell(
            dataset=args.dataset,
            path=args.path,
            dry_run=args.dry_run,
            skip_dotenv=args.skip_dotenv,
            output_root=args.output_scope,
            cell_run_intent=args.cell_run_intent,
            recovery_from=args.recovery_from,
            source_failed_run_status=args.source_failed_run_status,
            sample_ids=args.sample_ids,
        )
        return

    run_all(
        dry_run=args.dry_run,
        skip_dotenv=args.skip_dotenv,
        run_stability=not args.skip_stability,
    )


if __name__ == "__main__":
    main()
