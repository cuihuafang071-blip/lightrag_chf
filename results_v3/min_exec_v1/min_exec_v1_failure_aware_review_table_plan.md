# min_exec_v1 Failure-aware Review Table Plan

## 1. Current Stage Boundary

Current stage is review table planning only.

This plan does not authorize:

- creating the sample-level review table;
- full-result statistics;
- scoring;
- manual scoring;
- baseline comparison;
- repair;
- rerun;
- API execution;
- dry-run;
- stability-run;
- code changes;
- artifact merge, copy, deletion, or overwrite.

The current work only defines the future table structure and review method.

## 2. Review Table Purpose

The future failure-aware review table should provide a sample-level structured index of artifact failures.

Primary purposes:

- register failure types per sample;
- preserve artifact provenance;
- distinguish evidence-ID failures;
- distinguish evidence-boundary failures;
- distinguish semantic/actionization failures;
- distinguish semantic overreach;
- distinguish detector/prompt/template artifacts;
- support later failure-aware artifact review.

The review table is not manual scoring.

The review table is not a baseline comparison.

The review table must not be used as a paper conclusion.

## 3. Proposed Table Scope

Future table scope should cover the six inventoried dataset × path cells:

- `hold7 | no-retrieval | failed_partial_api_run | partial_api_valid`
- `hold7 | structured-path | failed_partial_api_run | partial_api_valid`
- `hold7 | evidence-constrained | failed_partial_api_run | partial_api_valid`
- `sanity25 | no-retrieval | failed_partial_api_run | partial_api_valid`
- `sanity25 | structured-path | failed_partial_api_run | partial_api_valid`
- `sanity25 | evidence-constrained | recovered_cell_run | recovered_api_with_blocking_annotations`

Dataset scope:

- `hold7`
- `sanity25`

Path scope:

- `no-retrieval`
- `structured-path`
- `evidence-constrained`

Artifact scope:

- quarantined partial API artifacts;
- recovered cell API artifact;
- stale dry-run artifacts excluded.

## 4. Proposed Columns

Future table columns should include at least:

```text
sample_id
dataset
path
artifact_source
artifact_status
answer_present
invalid_evidence_ids
malformed_or_concatenated_ids
hallucinated_ids
allowed_id_mismatch
evidence_boundary_failure
partial_support_as_complete
missing_edges_omitted
adjacent_evidence_substitution
actionization_failure
actionization_trigger_terms
semantic_overreach
detector_prompt_template_artifact
blocking
blocking_reason
reviewer_note
next_review_need
```

Optional non-scoring metadata columns:

```text
inventory_source
artifact_file
taxonomy_failure_types
review_priority
needs_manual_review
```

No scoring columns should be added.

No baseline-conclusion columns should be added.

## 5. Coding Rules

Future table coding rules:

- true/false fields must remain boolean and must not be replaced by numeric scores;
- `blocking=true` must be supported by a concrete `blocking_reason`;
- detector/prompt/template artifact must not automatically override real actionization;
- invalid evidence ID is always blocking;
- widespread semantic risks define review priority only and are not manual scores;
- recovered cell rows must preserve `artifact_source=recovered_cell_run`;
- recovered cell rows must preserve `artifact_status=recovered_api_with_blocking_annotations`;
- partial API rows must preserve `artifact_source=failed_partial_api_run`;
- partial API rows must preserve `artifact_status=partial_api_valid`;
- stale dry-run artifacts must not be used as row sources.

The known recovered-cell issue must be represented as a blocking evidence-ID failure:

```json
{
  "sample_id": "QV3_022",
  "invalid_evidence_ids": "TV3_069",
  "blocking": true
}
```

## 6. Blocking Rules

Future review table blocking rules:

- invalid evidence ID = blocking;
- malformed or concatenated evidence ID = blocking;
- hallucinated evidence ID = blocking;
- allowed-ID mismatch = blocking;
- true actionization into feeding, water exchange, device, dose, timing, or threshold instruction = blocking;
- partial support written as complete support = blocking;
- key missing edges omitted from explanation = blocking;
- adjacent evidence substituted for main evidence = blocking when it changes the answer boundary;
- detector false positive should be marked `needs_manual_review`, not automatic pass;
- detector false negative should be marked `needs_manual_review`, not automatic pass.

Blocking does not mean manual score.

Blocking does not mean baseline conclusion.

## 7. Output Plan For Next Stage

Future output may be one of:

```text
results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table.jsonl
```

or:

```text
results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table.csv
```

Current stage must not create either file.

Future table creation should remain an artifact review index only, not a scoring result.

## 8. Review Stop Conditions

Future table creation must stop if any of the following occurs:

- secret leak is detected;
- protected data modification occurs;
- stale dry-run artifact is used as an API artifact;
- recovered cell provenance is lost;
- partial API artifact provenance is lost;
- scoring field is added;
- baseline conclusion field is added;
- paper-conclusion language appears;
- v3.2 stable or empirical validation claim appears.

## 9. Recommended Next Step

```text
failure-aware review table creation instruction only
```

## 10. Readiness Decision

`ready_for_failure_aware_review_table_creation_instruction_only`
