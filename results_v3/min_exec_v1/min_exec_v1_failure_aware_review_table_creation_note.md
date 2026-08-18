# min_exec_v1 Failure-aware Review Table Creation Note

## 1. created files

- `results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table.jsonl`
- `results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table_creation_note.md`

## 2. files modified

- `results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table.jsonl`
- `results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table_creation_note.md`

## 3. code modified

no

## 4. experiment/API/dry-run/stability/manual scoring performed

no

No command was run. No experiment, API call, dry-run, stability-run, 3-run, runner execution, manual scoring, new evaluation score generation, artifact copy, artifact merge, artifact deletion, artifact overwrite, or baseline comparison was performed.

## 5. protected data modified

no

No triples, reasoning paths, question TSV files, or protected data were modified.

## 6. row count

96

Rows by cell:

- `hold7 | no-retrieval`: 7
- `hold7 | structured-path`: 7
- `hold7 | evidence-constrained`: 7
- `sanity25 | no-retrieval`: 25
- `sanity25 | structured-path`: 25
- `sanity25 | evidence-constrained`: 25

## 7. cells covered

6

Covered cells:

- `hold7 | no-retrieval`
- `hold7 | structured-path`
- `hold7 | evidence-constrained`
- `sanity25 | no-retrieval`
- `sanity25 | structured-path`
- `sanity25 | evidence-constrained`

## 8. stale artifacts excluded

yes

Main-directory stale dry-run `sanity25 | evidence-constrained` artifacts were not used as row source.

Recovered `sanity25 | evidence-constrained` rows use:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api/sanity25_evidence-constrained_scores.jsonl
```

## 9. scoring fields included

no

No `manual_score`, `total_score`, `rank`, `method_winner`, `baseline_result`, or scoring/conclusion field was included.

## 10. baseline conclusion included

no

The table is a failure-aware artifact registration table only.

It is not a scoring result.

It is not a baseline comparison.

It is not a paper conclusion.

## 11. blocking rows count

1

Blocking row:

- `sanity25 | evidence-constrained | QV3_022`

## 12. QV3_022 invalid ID preserved

yes

The row records:

```json
{
  "sample_id": "QV3_022",
  "dataset": "sanity25",
  "path": "evidence-constrained",
  "artifact_source": "recovered_cell_run",
  "artifact_status": "recovered_api_with_blocking_annotations",
  "invalid_evidence_ids": ["TV3_069"],
  "blocking": true
}
```

## 13. readiness decision

`ready_for_failure_aware_review_table_artifact_review_only`
