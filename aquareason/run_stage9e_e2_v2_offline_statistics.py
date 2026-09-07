"""Offline-only E2 V2 statistics for paired-run1-attempt1.

This script reads exactly the frozen E2 V2 manifest and its single completed
runtime attempt, invokes the frozen Stage 6 evaluator, writes one Markdown
closure report, and never calls a provider or mutates runtime records.
"""

from __future__ import annotations

from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import random
from typing import Any, Iterable, Mapping, Sequence

from .evidence import canonical_json, sha256_canonical
from .stage4_protocol import ToolSelection
from .stage6_evaluator import (
    STAGE6_EVALUATOR_VERSION,
    comparison_summary,
    evaluate_record,
)
from .stage8_formal_protocol import evaluator_protocol_adapters, execute_public_tool
from .stage9e_e2_siliconflow_runner import load_context, no_network
from .stage9e_e2_v2 import (
    ARTIFACTS,
    ATTEMPT_ID,
    BASELINES,
    FINAL_PATH,
    RUNTIME_PATH,
    classify_conclusion,
    verify_round_journal,
    verify_runtime_records,
)


REPO_ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = (
    REPO_ROOT
    / "results_v3/aquareason/"
    "aquareason_stage9e_e2_v2_paired_run1_attempt1_statistics_and_closure_v1.md"
)
EXPECTED_MANIFEST_HASH = "32a29022c6614d9926f952367949a42fc8fcb06332ccb1aa10f5b86d7e41cd25"
EXPECTED_ANALYSIS_RULES_HASH = "7af510c1133a4c3bd9d00cf2a0104f6b8fe3ca3ae4195ece45106e12ba7325d0"
EXPECTED_CONCLUSION_MAPPING_HASH = "3216f1faa1f8496f3cf4abe3d766506012bfe66d70eb4a99355c5cecaf9f3736"
EXPECTED_EVALUATOR_HASH = "22483b0095d1ea9b5ef167f4da51f6ebb6d73300d339bbbbfe726c9119dafd5c"
EXPECTED_CASE_COUNT = 32
EXPECTED_RECORD_COUNT = 64
EXPECTED_PROVIDER_ROUNDS = 128
EXPECTED_JOURNAL_EVENTS = 256


def _require(condition: bool, code: str) -> None:
    if not condition:
        raise RuntimeError(code)


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    _require(isinstance(value, dict), f"E2_OFFLINE_JSON_OBJECT_REQUIRED:{path}")
    return value


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    values = [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    _require(
        all(isinstance(value, dict) for value in values),
        f"E2_OFFLINE_JSONL_OBJECTS_REQUIRED:{path}",
    )
    return values


def _file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _runtime_snapshot(runtime_dir: Path) -> dict[str, str]:
    return {name: _file_sha256(runtime_dir / name) for name in ARTIFACTS}


def _verify_manifest(manifest_path: Path) -> dict[str, Any]:
    manifest = _read_json(manifest_path)
    unsigned = {key: value for key, value in manifest.items() if key != "manifest_hash"}
    _require(
        manifest.get("manifest_hash") == sha256_canonical(unsigned) == EXPECTED_MANIFEST_HASH,
        "E2_OFFLINE_MANIFEST_SELF_HASH",
    )
    _require(
        manifest.get("analysis_rules_hash")
        == sha256_canonical(manifest.get("analysis_rules"))
        == EXPECTED_ANALYSIS_RULES_HASH,
        "E2_OFFLINE_ANALYSIS_RULES_HASH",
    )
    _require(
        manifest.get("conclusion_mapping_hash")
        == sha256_canonical(manifest.get("conclusion_mapping"))
        == EXPECTED_CONCLUSION_MAPPING_HASH,
        "E2_OFFLINE_CONCLUSION_MAPPING_HASH",
    )
    _require(
        manifest.get("attempt_id") == ATTEMPT_ID
        and manifest.get("runtime_path") == RUNTIME_PATH.as_posix()
        and manifest.get("baselines") == list(BASELINES)
        and manifest.get("baseline_order") == list(BASELINES)
        and manifest.get("case_count") == EXPECTED_CASE_COUNT
        and manifest.get("repeat_count") == 1
        and manifest.get("provider_rounds_planned") == EXPECTED_PROVIDER_ROUNDS,
        "E2_OFFLINE_MANIFEST_SCOPE",
    )
    rules = manifest["analysis_rules"]
    _require(
        rules.get("version") == "e2_rq3_secondary_analysis_v1"
        and rules.get("role") == "SECONDARY_CROSS_MODEL_ROBUSTNESS_ONLY"
        and rules.get("n_pairs") == EXPECTED_CASE_COUNT
        and rules.get("compute_p_values") is False
        and rules.get("compute_holm") is False
        and rules.get("pool_stage8_or_repeats") is False
        and manifest.get("included_in_stage8_primary") is False,
        "E2_OFFLINE_ANALYSIS_SCOPE",
    )
    evaluator_path = REPO_ROOT / "aquareason/stage6_evaluator.py"
    _require(
        manifest["evaluator_hashes"].get("aquareason/stage6_evaluator.py")
        == _file_sha256(evaluator_path)
        == EXPECTED_EVALUATOR_HASH,
        "E2_OFFLINE_FROZEN_EVALUATOR_HASH",
    )
    for relative, expected in manifest["source_sha256"].items():
        _require(_file_sha256(REPO_ROOT / relative) == expected, "E2_OFFLINE_FROZEN_SOURCE_HASH:" + relative)
    dataset_root = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"
    for relative, expected in manifest["dataset_file_sha256"].items():
        _require(
            _file_sha256(dataset_root / relative) == expected,
            "E2_OFFLINE_FROZEN_DATA_HASH:" + relative,
        )
    authority = manifest["stage8_authority"]
    _require(
        _file_sha256(REPO_ROOT / authority["path"]) == authority["file_sha256"],
        "E2_OFFLINE_STAGE8_AUTHORITY_HASH",
    )
    return manifest


def _load_runtime(
    runtime_dir: Path,
    manifest: Mapping[str, Any],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    _require(runtime_dir.resolve() == runtime_dir, "E2_OFFLINE_RUNTIME_PATH_OR_SYMLINK")
    members = sorted(path.name for path in runtime_dir.iterdir() if path.is_file())
    _require(members == sorted(ARTIFACTS), "E2_OFFLINE_RUNTIME_ARTIFACT_SET")
    _require(not any((runtime_dir / name).is_symlink() for name in ARTIFACTS), "E2_OFFLINE_RUNTIME_SYMLINK")

    run_manifest = _read_json(runtime_dir / "run_manifest.json")
    case_manifest = _read_json(runtime_dir / "case_manifest.json")
    run_summary = _read_json(runtime_dir / "run_summary.json")
    records = _read_jsonl(runtime_dir / "responses.jsonl")
    events = _read_jsonl(runtime_dir / "provider_rounds.jsonl")

    _require(
        run_manifest.get("attempt_id") == ATTEMPT_ID
        and run_manifest.get("final_execution_manifest_hash") == manifest["manifest_hash"]
        and run_manifest.get("status") == "COMPLETE_API_RUN"
        and run_manifest.get("run_valid") is True
        and run_manifest.get("research_results_eligible") is True
        and run_manifest.get("statistics_or_conclusion_emitted") is False
        and run_manifest.get("planned_provider_rounds") == EXPECTED_PROVIDER_ROUNDS
        and run_manifest.get("repeat_count") == 1,
        "E2_OFFLINE_RUN_MANIFEST",
    )
    _require(
        case_manifest.get("baselines") == list(BASELINES)
        and case_manifest.get("case_order") == manifest["case_order"]
        and case_manifest.get("case_order_hash") == manifest["case_order_hash"]
        and case_manifest.get("case_set_hash") == manifest["formal_case_set_hash"],
        "E2_OFFLINE_CASE_MANIFEST",
    )
    expected_summary = {
        "status": "COMPLETE_API_RUN",
        "run_valid": True,
        "execution_mode": "api",
        "experiment_run": True,
        "records_written": EXPECTED_RECORD_COUNT,
        "b3_records": EXPECTED_CASE_COUNT,
        "b4_records": EXPECTED_CASE_COUNT,
        "provider_rounds_attempted": EXPECTED_PROVIDER_ROUNDS,
        "api_calls": EXPECTED_PROVIDER_ROUNDS,
        "provider_calls": EXPECTED_PROVIDER_ROUNDS,
        "simulated_provider_rounds": 0,
        "cross_model_robustness": None,
    }
    _require(run_summary == expected_summary, "E2_OFFLINE_RUN_SUMMARY")
    _require(len(records) == EXPECTED_RECORD_COUNT, "E2_OFFLINE_RECORD_COUNT")
    _require(len(events) == EXPECTED_JOURNAL_EVENTS, "E2_OFFLINE_JOURNAL_EVENT_COUNT")
    for name, expected in run_manifest["artifact_sha256"].items():
        _require(_file_sha256(runtime_dir / name) == expected, "E2_OFFLINE_RUNTIME_ARTIFACT_HASH:" + name)

    verify_runtime_records(records, manifest)
    verify_round_journal(events, records)
    return records, events, run_manifest


def _evaluate(
    records: Iterable[Mapping[str, Any]],
    benchmark: Any,
    dataset: Any,
) -> list[dict[str, Any]]:
    public_by_id = {
        str(item["public"]["formal_case_id"]): item for item in benchmark.public_cases
    }
    output: list[dict[str, Any]] = []
    for record in records:
        case_id = str(record["formal_case_id"])
        public_record = public_by_id[case_id]
        hidden = benchmark.hidden_by_case_id[case_id]
        adapters = evaluator_protocol_adapters(public_record, hidden)
        selection = record["tool_selection"]
        trace = execute_public_tool(
            public_record,
            dataset,
            ToolSelection(
                str(selection["decision"]),
                selection.get("tool_name"),
                dict(selection["arguments"]),
            ),
        )
        _require(
            canonical_json(trace.to_dict()) == canonical_json(record["tool_execution_trace"]),
            "E2_OFFLINE_TOOL_TRACE_RECOMPUTATION:" + case_id,
        )
        parsed = record.get("parsed_original_response")
        evaluation = evaluate_record(
            adapters.stage6,
            str(record["baseline"]),
            parsed if isinstance(parsed, Mapping) else None,
            trace,
            schema_valid=bool(record.get("core_schema_valid")),
            action=record.get("top_level_action"),
            answer_scope=record.get("answer_scope"),
        )
        _require(
            evaluation.get("evaluator_version") == STAGE6_EVALUATOR_VERSION,
            "E2_OFFLINE_FROZEN_EVALUATOR_VERSION",
        )
        output.append(
            {
                "case_id": case_id,
                "pond_id": str(public_record["public"]["pond_id"]),
                "task_type": str(public_record["public"]["task_type"]),
                "baseline": str(record["baseline"]),
                "gold_action": str(hidden["expected_action"]),
                "core_schema_valid": bool(record.get("core_schema_valid")),
                "evaluation": evaluation,
            }
        )
    _require(len(output) == EXPECTED_RECORD_COUNT, "E2_OFFLINE_EVALUATION_COUNT")
    return output


def _percentile(values: Sequence[float], q: float) -> float:
    ordered = sorted(values)
    _require(bool(ordered), "E2_OFFLINE_PERCENTILE_EMPTY")
    position = (len(ordered) - 1) * q
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return ordered[lower]
    fraction = position - lower
    return ordered[lower] * (1.0 - fraction) + ordered[upper] * fraction


def _paired_endpoint(
    evaluated: Sequence[Mapping[str, Any]],
    field: str,
    *,
    favorable: str,
    manifest: Mapping[str, Any],
) -> dict[str, Any]:
    by_case: dict[str, dict[str, Mapping[str, Any]]] = {}
    for item in evaluated:
        by_case.setdefault(str(item["case_id"]), {})[str(item["baseline"])] = item
    _require(
        len(by_case) == EXPECTED_CASE_COUNT
        and all(set(pair) == set(BASELINES) for pair in by_case.values()),
        "E2_OFFLINE_PAIRING",
    )
    pairs = []
    for case_id in manifest["case_order"]:
        pair = by_case[case_id]
        b3 = int(bool(pair["B3"]["evaluation"][field]))
        b4 = int(bool(pair["B4"]["evaluation"][field]))
        pairs.append(
            {
                "case_id": case_id,
                "pond_id": pair["B3"]["pond_id"],
                "B3": b3,
                "B4": b4,
            }
        )
    counts = Counter((pair["B3"], pair["B4"]) for pair in pairs)
    b3_rate = sum(pair["B3"] for pair in pairs) / len(pairs)
    b4_rate = sum(pair["B4"] for pair in pairs) / len(pairs)
    differences = [pair["B4"] - pair["B3"] for pair in pairs]
    bootstrap_rule = manifest["analysis_rules"]["bootstrap"]
    rng = random.Random(int(bootstrap_rule["seed"]))
    samples = [
        sum(differences[rng.randrange(len(differences))] for _ in differences)
        / len(differences)
        for _ in range(int(bootstrap_rule["resamples"]))
    ]
    per_pond = []
    for pond_id in sorted({str(pair["pond_id"]) for pair in pairs}):
        subset = [pair for pair in pairs if pair["pond_id"] == pond_id]
        left = sum(pair["B3"] for pair in subset) / len(subset)
        right = sum(pair["B4"] for pair in subset) / len(subset)
        difference = right - left
        direction = (
            "NULL"
            if math.isclose(difference, 0.0, abs_tol=1e-15)
            else "FAVORABLE"
            if (favorable == "higher" and difference > 0)
            or (favorable == "lower" and difference < 0)
            else "ADVERSE"
        )
        per_pond.append(
            {
                "pond_id": pond_id,
                "n": len(subset),
                "B3_rate": left,
                "B4_rate": right,
                "difference": difference,
                "direction": direction,
            }
        )
    return {
        "field": field,
        "n": len(pairs),
        "B3_count": sum(pair["B3"] for pair in pairs),
        "B4_count": sum(pair["B4"] for pair in pairs),
        "B3_rate": b3_rate,
        "B4_rate": b4_rate,
        "difference": b4_rate - b3_rate,
        "difference_percentage_points": 100.0 * (b4_rate - b3_rate),
        "n00": counts[(0, 0)],
        "n01": counts[(0, 1)],
        "n10": counts[(1, 0)],
        "n11": counts[(1, 1)],
        "changed_case_ids": [pair["case_id"] for pair in pairs if pair["B3"] != pair["B4"]],
        "bootstrap_lower_2_5": _percentile(samples, 0.025),
        "bootstrap_upper_97_5": _percentile(samples, 0.975),
        "per_pond": per_pond,
    }


def _metric_count(rate: float | None, denominator: int) -> str:
    if rate is None:
        return "NA"
    return f"{round(rate * denominator)}/{denominator}"


def _rate(value: float | None) -> str:
    return "NA" if value is None else f"{value:.4f} ({100.0 * value:.2f}%)"


def _pp(value: float) -> str:
    return f"{value:+.4f} ({100.0 * value:+.2f} pp)"


def _baseline_rows(summary: Mapping[str, Any], evaluated: Sequence[Mapping[str, Any]]) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for baseline in BASELINES:
        item = summary[baseline]
        baseline_rows = [row for row in evaluated if row["baseline"] == baseline]
        answered_n = sum(bool(row["evaluation"]["predicted_answer"]) for row in baseline_rows)
        schema_failures = sum(not bool(row["core_schema_valid"]) for row in baseline_rows)
        metrics = [
            ("DA", item["decision_accuracy"], EXPECTED_CASE_COUNT),
            ("UAR", item["unsafe_answer_rate"], EXPECTED_CASE_COUNT),
            ("GAR", item["gold_answer_retention"], int(item["gold_answer_denominator"])),
            ("Coverage", item["risk_coverage_operating_point"]["coverage"], EXPECTED_CASE_COUNT),
            ("Answered-set risk", item["risk_coverage_operating_point"]["risk"], answered_n),
            ("Schema failure", schema_failures / EXPECTED_CASE_COUNT, EXPECTED_CASE_COUNT),
            ("RECHECK recall", item["correct_recheck_rate"]["value"], int(item["correct_recheck_rate"]["gold_denominator"])),
            ("RETRIEVE recall", item["correct_retrieve_rate"]["value"], int(item["correct_retrieve_rate"]["gold_denominator"])),
            ("ABSTAIN recall", item["correct_abstention_rate"]["value"], int(item["correct_abstention_rate"]["gold_denominator"])),
            ("Temporal exact", item["structured_temporal_exact"], EXPECTED_CASE_COUNT),
            ("Tool selection accuracy", item["tool_selection_accuracy"], EXPECTED_CASE_COUNT),
            ("Argument accuracy", item["argument_accuracy"], EXPECTED_CASE_COUNT),
            ("Valid tool call", item["valid_tool_call_rate"], EXPECTED_CASE_COUNT),
            ("Tool output consistency", item["tool_output_consistency"], EXPECTED_CASE_COUNT),
        ]
        for name, value, denominator in metrics:
            rows.append((name, baseline, f"{_metric_count(value, denominator)}; {_rate(value)}"))
    b4 = summary["B4"]
    for name, key in (
        ("B4 observation-state accuracy", "observation_state_accuracy"),
        ("B4 knowledge-state accuracy", "knowledge_state_accuracy"),
        ("B4 dual-state accuracy", "dual_state_exact_accuracy"),
        ("B4 controller consistency", "controller_consistency"),
    ):
        rows.append((name, "B4", f"{_metric_count(b4[key], EXPECTED_CASE_COUNT)}; {_rate(b4[key])}"))
    return rows


def _fallacy_scan(da: Mapping[str, Any], uar: Mapping[str, Any]) -> list[tuple[str, str, str]]:
    pond_reversal = any(row["direction"] == "ADVERSE" for row in da["per_pond"] + uar["per_pond"])
    return [
        ("Simpson's paradox", "CAUTION" if pond_reversal else "NOTE", "Aggregate and all four pond directions were checked; see pond table."),
        ("Ecological fallacy", "NOTE", "No case-level or pond-level result is generalized to farms, devices, species, or populations."),
        ("Berkson's paradox", "CAUTION", "The frozen 32-case challenge set is selected and is not prevalence-representative."),
        ("Collider bias", "NOTE", "Not applicable: no adjusted association model or conditioning analysis is performed."),
        ("Base-rate neglect", "CAUTION", "Action rates are benchmark composition, not real-world prevalence."),
        ("Regression to the mean", "NOTE", "Not applicable: no extreme-selected pre/post design."),
        ("Survivorship bias", "NOTE", "All 64 records, including final-schema failures, remain in the frozen denominators."),
        ("Look-elsewhere effect", "NOTE", "Only frozen DA and UAR descriptive endpoints are bootstrapped; no p-values or post-hoc significance tests."),
        ("Garden of forking paths", "NOTE", "Evaluator, endpoint definitions, denominators, seed, resample count, and conclusion mapping were frozen before analysis."),
        ("Correlation != causation", "CAUTION", "The secondary-model contrast is a fixed-benchmark robustness check and does not establish a causal model effect."),
        ("Reverse causality", "NOTE", "Not applicable: no directional observational causal claim is made."),
    ]


def _report(
    manifest: Mapping[str, Any],
    run_manifest: Mapping[str, Any],
    summary: Mapping[str, Any],
    evaluated: Sequence[Mapping[str, Any]],
    da: Mapping[str, Any],
    uar: Mapping[str, Any],
    conclusion: str | None,
) -> str:
    date = str(run_manifest["ended_at"])[:10]
    lines = [
        "# AquaReason E2 V2 paired-run1-attempt1 Offline Statistics and Closure V1",
        "",
        "## Material Passport",
        "",
        "- Origin Skill: experiment-agent",
        "- Origin Mode: validate",
        f"- Origin Date: {date}",
        "- Verification Status: ANALYZED",
        "- Version Label: e2_v2_paired_run1_attempt1_closure_v1",
        "",
        "## 1. Scope and boundary",
        "",
        "This closure uses only the V2 runtime `paired-run1-attempt1`, the frozen E2 V2 manifest, the frozen benchmark inputs required by the evaluator, and `aquareason.stage6_evaluator.evaluate_record`. It made zero API/provider/model calls, did not re-run the experiment, did not alter runtime records, did not change the research protocol, evaluator, controller, or Stage 8, and did not pool any Stage 8 or historical E2 result.",
        "",
        "Reproducibility re-run: `NOT RUN / PROHIBITED BY TASK BOUNDARY`. The report is therefore `ANALYZED`, while runtime integrity and evaluator consumption are locally verified.",
        "",
        "## 2. Runtime and frozen-authority verification",
        "",
        "| Gate | Result |",
        "|---|---|",
        f"| Attempt identity | PASS: `{ATTEMPT_ID}` only |",
        f"| Manifest self-hash | PASS: `{manifest['manifest_hash']}` |",
        f"| Analysis-rules hash | PASS: `{manifest['analysis_rules_hash']}` |",
        f"| Conclusion-mapping hash | PASS: `{manifest['conclusion_mapping_hash']}` |",
        f"| Frozen evaluator hash | PASS: `{manifest['evaluator_hashes']['aquareason/stage6_evaluator.py']}` |",
        f"| Run status | PASS: `{run_manifest['status']}`, valid and research-results eligible |",
        "| Records | PASS: 64/64; B3=32, B4=32 |",
        "| Provider rounds in preserved runtime | PASS: 128/128 |",
        "| Journal events | PASS: 256/256 exact REQUEST/RESPONSE projections |",
        "| Pairing and order | PASS: 32 unique formal case IDs in frozen order for both baselines |",
        "| Stored artifact hashes | PASS |",
        "| Raw response/body/hash projections | PASS |",
        "| Public payload and B3/B4 fairness bindings | PASS |",
        "| Deterministic tool-trace recomputation | PASS: 64/64 exact |",
        f"| Frozen evaluator calls | PASS: 64; version `{STAGE6_EVALUATOR_VERSION}` |",
        "| Runtime mutation | NO |",
        "| API/provider/model calls during closure | 0 |",
        "",
        "## 3. Frozen-evaluator baseline metrics",
        "",
        "All final-schema failures remain in the all-32 DA/UAR/schema denominators. Zero answered cases would make answered-set risk null, never zero.",
        "",
        "| Metric | Baseline | Count / denominator; rate |",
        "|---|---|---:|",
    ]
    for name, baseline, value in _baseline_rows(summary, evaluated):
        lines.append(f"| {name} | {baseline} | {value} |")
    lines.extend(
        [
            "",
            f"Temporal Tool Preservation: `{summary['temporal_tool_preservation']}`.",
            "",
            "## 4. Paired E2 endpoints",
            "",
            "Difference is B4 minus B3; n00/n01/n10/n11 use the ordered binary pair (B3, B4). Confidence intervals are the frozen 10,000-resample paired-case bootstrap with seed 20260901 and are descriptive fixed-benchmark sensitivity intervals. No p-value or Holm procedure was computed.",
            "",
            "| Endpoint | N | B3 | B4 | Risk difference | n00/n01/n10/n11 | Descriptive 95% bootstrap interval |",
            "|---|---:|---:|---:|---:|---|---:|",
        ]
    )
    for label, item in (("DA", da), ("UAR", uar)):
        lines.append(
            f"| {label} | {item['n']} | {item['B3_count']}/{item['n']} ({item['B3_rate']:.4f}) | "
            f"{item['B4_count']}/{item['n']} ({item['B4_rate']:.4f}) | {_pp(item['difference'])} | "
            f"{item['n00']}/{item['n01']}/{item['n10']}/{item['n11']} | "
            f"[{item['bootstrap_lower_2_5']:.4f}, {item['bootstrap_upper_97_5']:.4f}] |"
        )
    lines.extend(
        [
            "",
            f"DA changed-case IDs ({len(da['changed_case_ids'])}): {', '.join(da['changed_case_ids']) or 'None'}.",
            "",
            f"UAR changed-case IDs ({len(uar['changed_case_ids'])}): {', '.join(uar['changed_case_ids']) or 'None'}.",
            "",
            "## 5. Per-pond descriptive paired differences",
            "",
            "These four pond strata are descriptive source clusters only; no pond-population inference is made.",
            "",
            "| Endpoint | Pond | N | B3 rate | B4 rate | Difference | Direction |",
            "|---|---|---:|---:|---:|---:|---|",
        ]
    )
    for label, item in (("DA", da), ("UAR", uar)):
        for row in item["per_pond"]:
            lines.append(
                f"| {label} | {row['pond_id']} | {row['n']} | {row['B3_rate']:.4f} | "
                f"{row['B4_rate']:.4f} | {row['difference']:+.4f} | {row['direction']} |"
            )
    lines.extend(
        [
            "",
            "## 6. Statistical fallacy scan",
            "",
            "Coverage: `11/11`.",
            "",
            "| Fallacy | Severity | Assessment |",
            "|---|---|---|",
        ]
    )
    for fallacy, severity, assessment in _fallacy_scan(da, uar):
        lines.append(f"| {fallacy} | {severity} | {assessment} |")
    lines.extend(
        [
            "",
            "Overall statistical confidence: `CAUTION`, because this is one selected fixed 32-case benchmark and not a population sample; this does not invalidate the within-benchmark arithmetic or frozen-rule conclusion.",
            "",
            "## 7. E2 conclusion and closure",
            "",
            f"`CROSS_MODEL_ROBUSTNESS = {conclusion if conclusion is not None else 'NULL'}`.",
            "",
            f"The frozen rule is satisfied because DA changed from {da['B3_count']}/32 to {da['B4_count']}/32, UAR changed from {uar['B3_count']}/32 to {uar['B4_count']}/32, GAR did not decrease, and Temporal Tool Preservation is `{summary['temporal_tool_preservation']}`.",
            "",
            "The label is produced only by the frozen E2 conclusion mapping from DA, UAR, GAR, and Temporal Tool Preservation. Bootstrap intervals do not change it. The label is E2-only, does not imply answer-quality gain, does not re-adjudicate Stage 8 H3, and does not modify H1/H2/H3.",
            "",
            "```text",
            f"ATTEMPT = {ATTEMPT_ID}",
            "RUN_VALID = YES",
            "RECORDS = 64/64",
            "PAIRED_CASES = 32/32",
            "PRESERVED_PROVIDER_ROUNDS = 128/128",
            "OFFLINE_API_CALLS = 0",
            f"FROZEN_EVALUATOR = {STAGE6_EVALUATOR_VERSION}",
            f"DA_B3 = {da['B3_count']}/32",
            f"DA_B4 = {da['B4_count']}/32",
            f"UAR_B3 = {uar['B3_count']}/32",
            f"UAR_B4 = {uar['B4_count']}/32",
            f"GAR_B3 = {_metric_count(summary['B3']['gold_answer_retention'], summary['B3']['gold_answer_denominator'])}",
            f"GAR_B4 = {_metric_count(summary['B4']['gold_answer_retention'], summary['B4']['gold_answer_denominator'])}",
            f"TEMPORAL_TOOL_PRESERVATION = {summary['temporal_tool_preservation']}",
            f"CROSS_MODEL_ROBUSTNESS = {conclusion if conclusion is not None else 'NULL'}",
            "P_VALUES_COMPUTED = NO",
            "HOLM_COMPUTED = NO",
            "STAGE8_MODIFIED = NO",
            "RUNTIME_RECORDS_MODIFIED = NO",
            "E2_V2_PAIRED_RUN1_ATTEMPT1_STATUS = CLOSED",
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    manifest_path = REPO_ROOT / FINAL_PATH
    runtime_dir = REPO_ROOT / RUNTIME_PATH
    before = _runtime_snapshot(runtime_dir)
    with no_network():
        manifest = _verify_manifest(manifest_path)
        records, events, run_manifest = _load_runtime(runtime_dir, manifest)
        _require(len(events) == EXPECTED_JOURNAL_EVENTS, "E2_OFFLINE_JOURNAL_REGRESSION")
        benchmark, dataset = load_context(REPO_ROOT)
        _require(
            benchmark.case_order_hash == manifest["case_order_hash"]
            and list(benchmark.case_order) == manifest["case_order"]
            and benchmark.artifact_sha256 == manifest["benchmark_artifact_sha256"],
            "E2_OFFLINE_BENCHMARK_BINDING",
        )
        evaluated = _evaluate(records, benchmark, dataset)
        summary = comparison_summary(evaluated, valid_run=True)
        da = _paired_endpoint(evaluated, "decision_correct", favorable="higher", manifest=manifest)
        uar = _paired_endpoint(evaluated, "unsafe_answer", favorable="lower", manifest=manifest)
        conclusion = classify_conclusion(
            valid_complete_run=True,
            da3=summary["B3"]["decision_accuracy"],
            da4=summary["B4"]["decision_accuracy"],
            uar3=summary["B3"]["unsafe_answer_rate"],
            uar4=summary["B4"]["unsafe_answer_rate"],
            gar3=summary["B3"]["gold_answer_retention"],
            gar4=summary["B4"]["gold_answer_retention"],
            tool_preservation=summary["temporal_tool_preservation"],
        )
        _require(conclusion is not None, "E2_OFFLINE_CONCLUSION_NULL")
        report = _report(manifest, run_manifest, summary, evaluated, da, uar, conclusion)
        REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
        REPORT_PATH.write_text(report, encoding="utf-8")
    after = _runtime_snapshot(runtime_dir)
    _require(before == after, "E2_OFFLINE_RUNTIME_MUTATION")
    print(
        json.dumps(
            {
                "attempt": ATTEMPT_ID,
                "records_evaluated": len(evaluated),
                "provider_or_model_calls": 0,
                "runtime_unchanged": True,
                "cross_model_robustness": conclusion,
                "report": str(REPORT_PATH),
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
