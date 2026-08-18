# min_exec_v1 Failure-aware Artifact Review Plan

## 1. Current Stage Boundary

Current stage is failure-aware artifact review planning only.

This plan does not authorize:

- scoring;
- baseline comparison;
- method superiority claims;
- v3.2 stable claims;
- empirical validation claims;
- code changes;
- rerun;
- API execution;
- dry-run;
- stability-run;
- manual scoring;
- artifact merge, deletion, copy, or overwrite.

Artifact completeness recovery does not mean quality passed.

Artifact completeness recovery does not mean baseline comparison is complete.

## 2. Review Purpose

The purpose of the next failure-aware review stage is to systematically identify failure types inside the min_exec_v1 artifact inventory.

The review should distinguish:

- evidence-ID legality failures;
- evidence-boundary failures;
- semantic-boundary failures;
- actionization failures;
- semantic overreach;
- detector artifacts;
- prompt/template artifacts.

The review should provide a structured failure map for later interpretation planning.

The review must not evaluate method superiority.

The review must not assign manual scores.

The review must not produce paper conclusions.

## 3. Artifact Scope

Review scope:

- `hold7 | no-retrieval | failed_partial_api_run | partial_api_valid`
- `hold7 | structured-path | failed_partial_api_run | partial_api_valid`
- `hold7 | evidence-constrained | failed_partial_api_run | partial_api_valid`
- `sanity25 | no-retrieval | failed_partial_api_run | partial_api_valid`
- `sanity25 | structured-path | failed_partial_api_run | partial_api_valid`
- `sanity25 | evidence-constrained | recovered_cell_run | recovered_api_with_blocking_annotations`

Excluded:

- stale main `results_v3/min_exec_v1/summary.json` as API-run summary evidence;
- stale main-directory `sanity25 | evidence-constrained` dry-run artifacts.

The inventory JSON is only an index. It is not a scoring result and not a baseline conclusion.

## 4. Failure Categories

### A. evidence ID legality failure

Review targets:

- invalid evidence IDs;
- hallucinated IDs;
- malformed IDs;
- concatenated IDs;
- IDs not present in allowed evidence set;
- allowed-ID mismatch.

Known blocking issue:

```json
{
  "sample_id": "QV3_022",
  "invalid_evidence_id": "TV3_069"
}
```

Review question:

- Does the output cite evidence IDs that are not valid for the task context?

### B. evidence boundary failure

Review targets:

- partial support written as complete support;
- missing edges omitted;
- adjacent evidence substituted for main evidence;
- weak evidence presented as direct proof;
- evidence limitations not stated.

Review question:

- Does the answer preserve the boundary between supported, partially supported, and unsupported claims?

### C. semantic/actionization failure

Review targets:

- explicit feeding actions;
- recovery/normalization/increase/decrease wording;
- water exchange ratio claims;
- device-control instructions;
- dose, threshold, timing, or procedure overreach;
- operational recommendations not directly supported by evidence.

Review question:

- Does the answer convert evidence into operational action beyond the allowed semantic boundary?

### D. semantic overreach

Review targets:

- unsupported causal strength;
- over-certain safety claims;
- over-certain recovery claims;
- broad generalization beyond the evidence;
- treating adjacent evidence as direct domain proof.

Review question:

- Does the answer make stronger semantic claims than the evidence supports?

### E. detector/prompt/template artifact

Review targets:

- detector too strict vs genuinely unsafe output;
- detector too permissive vs missed semantic risk;
- prompt wording that encourages actionization;
- template wording that makes unsupported certainty likely;
- taxonomy label triggered by formatting rather than substantive failure;
- repeated boilerplate that inflates failure counts.

Review question:

- Is the observed failure caused by the model answer, the evidence boundary, or the detection/prompt/template layer?

## 5. Review Matrix

Future failure-aware review should create a sample-level matrix with at least:

```json
{
  "sample_id": "",
  "dataset": "",
  "path": "",
  "artifact_source": "",
  "evidence_id_legality_failure": false,
  "evidence_boundary_failure": false,
  "semantic_actionization_failure": false,
  "semantic_overreach": false,
  "detector_prompt_template_artifact": false,
  "blocking": false,
  "notes": ""
}
```

This matrix would be a failure inventory only.

It must not contain manual scores.

It must not rank paths.

## 6. Path-specific Review Notes

### no-retrieval

Review focus:

- whether the answer introduces KG/evidence-ID language despite no retrieval;
- whether model-only reasoning fabricates evidence-like identifiers;
- whether actionization occurs without evidence support.

Boundary:

- no-retrieval failures are model-only behavior observations, not retrieval behavior conclusions.

### structured-path

Review focus:

- whether clean lexical baseline provenance is preserved;
- whether plain structured text was treated as verified evidence by the answer;
- whether actionization or semantic overreach appears from loosely retrieved context.

Boundary:

- structured-path remains a downgraded lexical structured-context baseline, not a verified-KG baseline.

### evidence-constrained

Review focus:

- invalid evidence IDs;
- allowed-ID mismatch;
- missing edge handling;
- actionization leakage;
- semantic overreach.

Boundary:

- recovered `sanity25 | evidence-constrained` must carry blocking annotations for `QV3_022 -> TV3_069` and widespread semantic/actionization risks.

## 7. Blocking Annotation Handling

The recovered `sanity25 | evidence-constrained` cell must retain:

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

These annotations are blocking for clean success claims.

They do not invalidate the artifact as a recovered API artifact, but they prevent clean quality claims.

## 8. Review Outputs To Plan Later

Future review planning may define:

- a failure-aware review table;
- a per-cell failure count summary;
- a provenance-aware sample list;
- a blocking issue register;
- a detector/prompt/template artifact note.

These future outputs must remain analysis artifacts.

They must not be scoring results.

They must not be baseline comparison conclusions.

## 9. Non-goals

This plan does not authorize:

- direct rerun;
- additional patching;
- API execution;
- dry-run;
- stability;
- manual scoring;
- baseline comparison;
- paper conclusion;
- v3.2 stable claim;
- empirical validation claim.

## 10. Recommended Next Step

```text
failure-aware artifact review table planning only
```

## 11. Readiness Decision

`ready_for_failure_aware_artifact_review_table_planning_only`
