# min_exec_v1 Aggregation Plan with Blocking Annotations

## 1. Current Artifact State

The failed partial API-run has been quarantined.

Current artifact state:

- failed command: `python3 minimal_execution_v1.py --skip-stability`
- failed status: `exit_130`
- failed point: `sanity25 | evidence-constrained`
- partial API artifacts are quarantined and must not be treated as a complete baseline;
- recovered cell artifact has completed artifact review;
- recovered cell provenance is valid;
- recovered cell has blocking annotations;
- current stage cannot perform scoring, comparison, or conclusion.

Recovered cell provenance:

```json
{
  "run_scope": "cell_run",
  "dataset": "sanity25",
  "path": "evidence-constrained",
  "recovery_from": "failed_partial_api_run",
  "source_failed_run_status": "exit_130",
  "dry_run": false,
  "stability_enabled": false,
  "definition_lock_version": "v3_2",
  "compliance_status_before_execution": "DEFINITION_COMPLIANT"
}
```

Recovered cell blocking annotations:

```json
{
  "invalid_evidence_id_detected": true,
  "invalid_evidence_id_sample": "QV3_022",
  "invalid_evidence_id": "TV3_069",
  "semantic_boundary_risk": "widespread",
  "actionization_leakage": "widespread",
  "semantic_overreach_present": true,
  "taxonomy_failure_types_include": [
    "evidence_failure",
    "actionization",
    "semantic_overreach"
  ]
}
```

## 2. Aggregation Purpose

Future aggregation has one purpose only: to form a provenance-aware artifact inventory.

The inventory should:

- mark which cells come from the failed partial API-run;
- mark which cells come from the recovered cell-run;
- mark stale dry-run artifacts as excluded;
- preserve blocking annotations;
- make artifact provenance auditable before any downstream review.

Aggregation is not manual scoring.

Aggregation is not a baseline conclusion.

Aggregation is not evidence of v3.2 stability.

Aggregation is not empirical validation.

Aggregation must not be used as a paper conclusion.

## 3. Proposed Aggregation Inventory

Future inventory should contain exactly six dataset × path cells:

| dataset | path | source | status |
|---|---|---|---|
| hold7 | no-retrieval | failed_partial_api_run | partial_api_valid |
| hold7 | structured-path | failed_partial_api_run | partial_api_valid |
| hold7 | evidence-constrained | failed_partial_api_run | partial_api_valid |
| sanity25 | no-retrieval | failed_partial_api_run | partial_api_valid |
| sanity25 | structured-path | failed_partial_api_run | partial_api_valid |
| sanity25 | evidence-constrained | recovered_cell_run | recovered_api_with_blocking_annotations |

The `sanity25 | evidence-constrained` cell must reference only the recovered cell-run output under:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api/
```

It must not reference the stale main-directory dry-run artifact.

## 4. Blocking Annotation Schema

Future aggregation metadata must include the following fields:

```json
{
  "invalid_evidence_id_detected": true,
  "invalid_evidence_id_sample": "QV3_022",
  "invalid_evidence_id": "TV3_069",
  "semantic_boundary_risk": "widespread",
  "actionization_leakage": "widespread",
  "semantic_overreach_present": true,
  "taxonomy_failure_types_include": [
    "evidence_failure",
    "actionization",
    "semantic_overreach"
  ],
  "stale_dry_run_artifacts_excluded": true,
  "direct_manual_scoring_allowed": false,
  "baseline_conclusion_allowed": false
}
```

These fields must remain attached to the recovered `sanity25 | evidence-constrained` cell and to the top-level inventory-level warning metadata.

## 5. Stale Artifact Exclusion

The main summary file:

```text
results_v3/min_exec_v1/summary.json
```

is a stale dry-run summary because it records `dry_run=true`. It is not a valid API-run summary and must not be used as API-run completion evidence.

The main-directory `sanity25 | evidence-constrained` artifact is stale dry-run output and must not be used as the API artifact for that cell.

Future aggregation must exclude:

- stale main `summary.json` as API-run completion evidence;
- stale main `sanity25 | evidence-constrained` dry-run artifact;
- any artifact whose provenance cannot distinguish dry-run from API-run.

Only the recovered cell-run output under:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api/
```

may represent the `sanity25 | evidence-constrained` API artifact.

## 6. Proposed Future Output

Future output file, planning only:

```text
results_v3/min_exec_v1/min_exec_v1_aggregated_inventory_with_blocking_annotations.json
```

This future file must be an inventory only.

It must not be:

- a scoring result;
- a manual scoring file;
- a baseline comparison result;
- a paper result;
- a v3.2 stability claim;
- an empirical validation claim.

## 7. Risks and Limits

Aggregation cannot remove the invalid evidence ID.

Aggregation cannot remove semantic-boundary failures.

Aggregation cannot prove method superiority.

Aggregation cannot enter paper conclusions.

Aggregation cannot convert a failed partial API-run into a clean full API-run.

Aggregation can only support failure-aware artifact review.

Residual risks:

- recovered cell has a blocking invalid-ID issue: `QV3_022 -> TV3_069`;
- recovered cell has widespread semantic/actionization risks;
- provenance-aware aggregation may still be misread as a completed baseline unless warnings are explicit;
- any later review must preserve failed partial API-run and recovered cell-run provenance.

## 8. Recommended Next Step

```text
minimal aggregation inventory creation instruction only
```

## 9. Readiness Decision

`ready_for_minimal_aggregation_inventory_creation_instruction_only`
