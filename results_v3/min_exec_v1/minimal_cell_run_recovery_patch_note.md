# Minimal Cell-run Recovery Patch Note

## 1. modified files

- `minimal_execution_v1.py`

## 2. created files

- `results_v3/min_exec_v1/minimal_cell_run_recovery_patch_note.md`

## 3. code modified

yes

## 4. experiment/API/dry-run/stability/manual scoring performed

no

No command was run. No `minimal_execution_v1.py` execution, runner execution, API call, dry-run, stability-run, 3-run, manual scoring, new evaluation score generation, aggregation, or baseline comparison was performed.

## 5. protected data modified

no

No triples, reasoning paths, or question TSV files were modified.

## 6. cell-run CLI added

yes

Added optional cell-run CLI parameters:

```text
--dataset
--path
--output-scope
```

Allowed `--dataset` choices:

```text
hold7
sanity25
```

Allowed `--path` choices:

```text
no-retrieval
structured-path
evidence-constrained
```

Cell-run validation rules:

- if `--dataset` or `--path` is provided, both must be provided;
- cell-run requires `--output-scope`;
- cell-run requires `--skip-stability`;
- cell-run rejects `results_v3/min_exec_v1/` as the exact output scope.

## 7. output-scope isolation enforced

yes

Cell-run refuses to write directly to the original main output directory:

```text
results_v3/min_exec_v1/
```

Recommended future recovery output scope:

```text
results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api
```

## 8. default full matrix behavior preserved

yes

When `--dataset` and `--path` are not provided, `minimal_execution_v1.py` keeps the existing full matrix behavior over:

```text
hold7 + sanity25
```

and:

```text
no-retrieval + structured-path + evidence-constrained
```

The full matrix default output root remains:

```text
results_v3/min_exec_v1/
```

## 9. structured clean baseline preserved

yes

Cell-run and full matrix both route through the same `run_path(...)` function.

`structured-path` continues to pass:

```python
structured_lexical_baseline_lock=use_clean_structured_baseline
```

The default value remains:

```python
use_clean_structured_baseline=True
```

Cell-run summary metadata also records:

```json
{
  "structured_path_mode": "clean_lexical_baseline",
  "structured_lexical_baseline_lock": true,
  "legacy_structured_path_used": false
}
```

These fields are recorded even when the selected cell path is not `structured-path`, for global definition-lock auditability.

## 10. future manual static check command

Future user-authorized static check command only. Not executed in this patch:

```text
python3 -m py_compile minimal_execution_v1.py
```

Optional future user-authorized CLI inspection command only. Not executed in this patch:

```text
python3 minimal_execution_v1.py --help
```

## 11. future manual recovery command candidate

Future user-authorized recovery command candidate only. Not executed in this patch:

```text
python3 minimal_execution_v1.py --dataset sanity25 --path evidence-constrained --output-scope results_v3/min_exec_v1/cell_runs/sanity25_evidence_constrained_api --skip-stability
```

This command is only a future candidate. The current patch does not authorize execution. It must first pass static review.

## 12. readiness decision

`ready_for_cell_run_patch_static_review`
