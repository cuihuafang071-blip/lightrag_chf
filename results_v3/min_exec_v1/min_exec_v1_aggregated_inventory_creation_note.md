# min_exec_v1 Aggregated Inventory Creation Note

## 1. created files

- `results_v3/min_exec_v1/min_exec_v1_aggregated_inventory_with_blocking_annotations.json`
- `results_v3/min_exec_v1/min_exec_v1_aggregated_inventory_creation_note.md`

## 2. files modified

- `results_v3/min_exec_v1/min_exec_v1_aggregated_inventory_with_blocking_annotations.json`
- `results_v3/min_exec_v1/min_exec_v1_aggregated_inventory_creation_note.md`

## 3. code modified

no

## 4. experiment/API/dry-run/stability/manual scoring performed

no

No experiment, API call, dry-run, stability-run, 3-run, runner execution, manual scoring, new evaluation score generation, artifact copy, artifact merge, artifact deletion, or baseline comparison was performed.

## 5. protected data modified

no

No triples, reasoning paths, question TSV files, or protected data were modified.

## 6. cells inventoried count

6

Inventoried cells:

- `hold7 | no-retrieval`
- `hold7 | structured-path`
- `hold7 | evidence-constrained`
- `sanity25 | no-retrieval`
- `sanity25 | structured-path`
- `sanity25 | evidence-constrained`

## 7. stale artifacts excluded

yes

Excluded stale artifacts include:

- main `results_v3/min_exec_v1/summary.json` as stale dry-run summary;
- main-directory `sanity25 | evidence-constrained` score, protocol, and taxonomy artifacts as stale dry-run output.

Only the recovered cell output under:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api/
```

may represent the `sanity25 | evidence-constrained` API artifact in this inventory.

## 8. blocking annotations preserved

yes

Preserved blocking annotations for recovered `sanity25 | evidence-constrained`:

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

## 9. readiness decision

`ready_for_aggregation_inventory_artifact_review_only`
