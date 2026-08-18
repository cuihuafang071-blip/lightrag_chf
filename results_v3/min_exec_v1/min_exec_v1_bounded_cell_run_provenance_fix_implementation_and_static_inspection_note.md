# min_exec_v1 Bounded Cell-run Provenance Fix Implementation and Static Inspection Note

## 1. Current stage

Current stage:

```text
bounded_cell_run_provenance_fix_implementation_and_static_inspection
```

Current readiness entering this stage:

```text
ready_for_bounded_cell_run_provenance_fix_plan_only
```

This stage implemented the minimal cell-run provenance fix and performed static inspection only. No code was executed.

## 2. Confirmed root cause

Confirmed root cause:

```text
minimal_execution_v1.py::run_cell(...)
```

previously wrote recovery metadata unconditionally for every cell-run:

```text
recovery_from = failed_partial_api_run
source_failed_run_status = exit_130
note = Cell-run recovery artifact. No stability or aggregation performed.
```

This conflated:

```text
run_scope = cell_run
```

with:

```text
failed-run recovery intent
```

and mislabeled fresh bounded dry-run cells.

## 3. Files modified

Modified code file:

- `minimal_execution_v1.py`

New note file:

- `results_v3/min_exec_v1/min_exec_v1_bounded_cell_run_provenance_fix_implementation_and_static_inspection_note.md`

No evidence-constrained runner, citation constraint, validation adapter, semantic taxonomy/detector, protocol, prompt/retrieval/data, or historical artifact file was modified.

## 4. Frozen intent model

Implemented the bounded two-value intent model:

```text
fresh_bounded_cell
failed_run_recovery
```

No exploratory, diagnostic, other, or additional intent enum was added.

## 5. CLI changes

Added cell-run provenance CLI arguments:

```text
--cell-run-intent
--recovery-from
--source-failed-run-status
```

`--cell-run-intent` choices:

```text
fresh_bounded_cell
failed_run_recovery
```

Default:

```text
fresh_bounded_cell
```

The provenance arguments are allowed only in cell-run mode, meaning `--dataset` and `--path` are both provided.

For non-cell `run_all` mode, explicit cell-run provenance arguments are rejected rather than ignored.

## 6. run_cell changes

`run_cell(...)` now explicitly accepts:

```text
cell_run_intent
recovery_from
source_failed_run_status
```

The function validates the intent and recovery metadata before:

```text
output_root.mkdir(...)
run_path(...)
```

so missing recovery metadata fails before the runner is called.

## 7. Fresh bounded cell contract

For:

```text
cell_run_intent = fresh_bounded_cell
```

summary writes:

```text
run_scope = cell_run
cell_run_intent = fresh_bounded_cell
is_recovery = false
recovery_from = null
source_failed_run_status = null
note = Fresh bounded cell-run artifact. No stability or aggregation performed.
```

The fresh branch note contains no recovery wording.

## 8. Failed-run recovery contract

For:

```text
cell_run_intent = failed_run_recovery
```

summary writes:

```text
run_scope = cell_run
cell_run_intent = failed_run_recovery
is_recovery = true
recovery_from = <explicit --recovery-from value>
source_failed_run_status = <explicit --source-failed-run-status value>
note = Cell-run recovery artifact. No stability or aggregation performed.
```

Recovery metadata is not guessed from dataset, path, dry-run/API mode, or output directory.

## 9. Fail-fast behavior

When:

```text
--cell-run-intent failed_run_recovery
```

both are required:

```text
--recovery-from
--source-failed-run-status
```

Missing either parameter causes parser failure in CLI mode before dispatch. `run_cell(...)` also has a defensive pre-run validation for direct calls.

The code no longer defaults recovery metadata to:

```text
failed_partial_api_run
exit_130
```

## 10. Legacy constants disposition

Removed the legacy constants:

```text
RECOVERY_FROM
SOURCE_FAILED_RUN_STATUS
```

Reason:

- they only supported the old unconditional recovery labeling;
- keeping them would invite implicit recovery defaults;
- recovery provenance must now be explicit per failed-run recovery cell.

Historical artifacts remain unchanged and retain their original recorded metadata.

## 11. Full-run behavior preservation

`run_all(...)` dispatch remains behaviorally unchanged when no cell-run provenance arguments are supplied.

The full run still uses:

```text
dry_run
skip_dotenv
run_stability = not skip_stability
```

Cell-run provenance arguments do not redefine full-run semantics. If they are explicitly supplied without `--dataset` and `--path`, the parser rejects them to avoid misleading metadata.

Dry-run/API status remains orthogonal to fresh/recovery intent.

## 12. Protected citation/adapter behavior

Protected:

- evidence-constrained runner unchanged;
- citation constraint unchanged;
- validation adapter unchanged;
- semantic taxonomy/detector unchanged;
- protocol unchanged;
- prompt/retrieval/data unchanged;
- scoring/adapter/taxonomy behavior unchanged.

The hold7 dry-run citation/adapter result remains a structural wiring result, not a validation/stability/method-superiority claim.

## 13. Historical artifact policy

No historical artifact was modified, rewritten, deleted, or reinterpreted.

The previous real recovery cell summary remains historical recovery evidence.

The provenance-defective hold7 dry-run artifact remains preserved as evidence of the old summary bug and should not be overwritten. Future validation should use a new output scope.

## 14. Static inspection findings

Static inspection checklist:

1. Parser has exactly two intent choices: `fresh_bounded_cell`, `failed_run_recovery`. Confirmed.
2. Default intent is `fresh_bounded_cell`. Confirmed.
3. `run_cell(...)` explicitly receives intent and recovery metadata. Confirmed.
4. Fresh branch sets `is_recovery = false`. Confirmed.
5. Fresh branch writes `recovery_from = null` and `source_failed_run_status = null`. Confirmed.
6. Fresh branch note has no recovery wording. Confirmed.
7. Recovery branch sets `is_recovery = true`. Confirmed.
8. Recovery metadata comes from explicit parameters. Confirmed.
9. Missing recovery metadata fails before runner call. Confirmed in parser and `run_cell(...)`.
10. Dataset/path do not infer recovery. Confirmed.
11. `dry_run` does not infer recovery. Confirmed.
12. Output scope name does not infer recovery. Confirmed.
13. Full run dispatch remains unchanged unless invalid cell-run provenance args are supplied. Confirmed.
14. Citation/adapter/taxonomy/protocol code was not modified. Confirmed by edit scope.
15. Historical artifacts were not modified. Confirmed by edit scope.
16. No extra intent enum was added. Confirmed.
17. No code execution was performed. Confirmed.

Static inspection result:

```text
pass_static_inspection_for_bounded_provenance_contract
```

## 15. Remaining risks

No runtime verification was performed by instruction.

The next allowed verification must use a new output scope and should not overwrite prior v1/v2 provenance-defective artifacts.

## 16. Execution performed

Execution performed:

```text
no
```

No Python/import/compile/test, runner, dry-run, API, sanity25, stability, manual scoring, baseline/full/frozen/benchmark execution was performed.

## 17. Readiness decision

```text
ready_for_hold7_fresh_bounded_dry_run_v3_only
```
