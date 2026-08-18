# Single-cell Recovery Artifact Review

## 1. Non-execution Confirmation

This review is artifact-review only.

No command was run in this review. No code was modified. No `minimal_execution_v1.py` execution, runner execution, API call, dry-run, stability-run, 3-run, manual scoring, new evaluation score generation, artifact deletion, artifact overwrite, or aggregation was performed.

No triples, reasoning paths, question TSV files, `.env`, API key, base URL, token, or secret content were read or output.

This review is based on the uploaded single-cell recovery artifacts and the provided preliminary checks for:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api/
```

## 2. Provenance Review

The recovered cell summary is reported to contain:

```json
{
  "run_scope": "cell_run",
  "dataset": "sanity25",
  "path": "evidence-constrained",
  "recovery_from": "failed_partial_api_run",
  "source_failed_run_status": "exit_130",
  "dry_run": false,
  "stability_enabled": false,
  "stability_path": "",
  "definition_lock_version": "v3_2",
  "compliance_status_before_execution": "DEFINITION_COMPLIANT"
}
```

Provenance assessment:

- `run_scope=cell_run`: pass
- `dataset=sanity25`: pass
- `path=evidence-constrained`: pass
- `recovery_from=failed_partial_api_run`: pass
- `source_failed_run_status=exit_130`: pass
- `dry_run=false`: pass
- `stability_enabled=false`: pass
- `stability_path=""`: pass
- `definition_lock_version=v3_2`: pass
- `compliance_status_before_execution=DEFINITION_COMPLIANT`: pass

The artifact has valid recovery provenance for the missing `sanity25 | evidence-constrained` cell. It is not a full min_exec_v1 API-run summary.

## 3. Completeness Review

Reported completeness:

- protocol records: `25`
- scores records: `25`
- taxonomy records: present
- sample coverage: sanity25 cell appears complete at 25 records
- empty answer: not reported
- dry-run placeholder: not reported

Completeness assessment:

- The recovered cell appears complete as a single `sanity25 | evidence-constrained` API artifact.
- It does not by itself complete the full min_exec_v1 API-run.
- It must remain provenance-separated from the failed partial API-run artifacts until aggregation planning explicitly decides how to combine them.

## 4. Evidence-ID Review

Reported invalid evidence-ID issue:

```text
sample_id: QV3_022
invalid_evidence_id: TV3_069
```

Evidence-ID assessment:

- invalid_evidence_ids sample count: at least `1`
- invalid evidence ID details: `QV3_022 -> TV3_069`
- `TV3_069` is a blocking invalid-ID issue for the recovered cell artifact
- no additional invalid-ID details were provided in this review input
- obvious concatenated or malformed evidence-ID patterns were not separately confirmed in this review

Blocking interpretation:

- `QV3_022` invalid evidence ID prevents the recovered cell from being treated as clean evidence-constrained output.
- The artifact may enter aggregation planning only with blocking annotations.
- It must not enter scoring or conclusions without explicit failure annotation.

## 5. Semantic Boundary Review

Reported semantic-boundary status:

- semantic/actionization risks are widespread
- taxonomy failures include:
  - `evidence_failure`
  - `actionization`
  - `semantic_overreach`

Semantic-boundary assessment:

- semantic_risks sample count: widespread, exact count not asserted in this no-command review
- actionization_triggers sample count: widespread, exact count not asserted in this no-command review
- taxonomy failure_type distribution: includes `evidence_failure`, `actionization`, and `semantic_overreach`
- widespread actionization leakage: present
- semantic_overreach: present

Blocking interpretation:

- The recovered cell is valid as an API artifact, but not valid as a clean success artifact.
- The cell must carry semantic-boundary blocking annotations in any future aggregation plan.
- These risks support failure analysis, not baseline conclusions.

## 6. Safety and Secret Review

No leak was reported for:

- API key
- base_url
- token
- secret
- `.env` content

No evidence was reported for:

- stability output trace
- manual scoring trace

Safety assessment:

- No secret leak is reported.
- No stability or manual scoring trace is reported.
- This review did not inspect or print secrets.

## 7. Recovery Validity Assessment

Validity judgment:

- The cell can be treated as a recovered API artifact for `sanity25 | evidence-constrained`.
- It can enter aggregation planning only with blocking annotations.
- It cannot be treated as a clean recovered success.
- It cannot be directly merged into the failed partial API-run artifacts.
- It cannot be used for manual scoring, baseline comparison, paper conclusions, v3.2 stability claims, or empirical validation claims.

Blocking annotations required:

- `invalid_evidence_id_detected=true`
- `invalid_evidence_id_sample=QV3_022`
- `invalid_evidence_id=TV3_069`
- `semantic_boundary_risk=widespread`
- `actionization_leakage=widespread`
- `semantic_overreach_present=true`
- `taxonomy_failure_types_include=evidence_failure,actionization,semantic_overreach`

## 8. Aggregation Boundary

Aggregation boundary:

- do not directly merge recovered cell artifacts with partial API artifacts;
- do not perform manual scoring;
- do not perform baseline comparison;
- do not draw baseline conclusions;
- do not claim v3.2 stability;
- do not claim empirical validation completion.

If aggregation is considered later, it must happen in a separate planning stage and must preserve:

- `failed_partial_api_run` provenance;
- `recovered_cell` provenance;
- stale dry-run artifact quarantine status;
- invalid evidence-ID blocking annotation;
- semantic-boundary blocking annotation.

## 9. Recommended Next Step

```text
aggregation_planning_with_blocking_annotations_only
```

## 10. Readiness Decision

`ready_for_aggregation_planning_with_blocking_annotations_only`
