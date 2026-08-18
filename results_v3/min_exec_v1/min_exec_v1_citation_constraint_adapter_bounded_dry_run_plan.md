# min_exec_v1 Citation Constraint + Adapter Bounded Dry-run Plan

## 1. Current stage and non-goals

Current stage:

```text
bounded_citation_constraint_and_adapter_dry_run_plan_only
```

Current readiness entering this stage:

```text
ready_for_bounded_citation_constraint_and_adapter_dry_run_plan_only
```

This document only plans a minimal bounded dry-run for citation constraint + validation adapter structural wiring.

It does not modify code, run Python/import/compile/test, execute runner/dry-run/API, run stability/manual scoring/baseline comparison, run full/frozen/benchmark sets, expand samples, modify runner/min-exec/validation/citation code, modify prompt/retrieval/data, or claim citation validation/stability/method superiority.

The dry-run objective is structural:

```text
verify that local_alias_canonical_v1 runner fields and citation_validation_adapter_v1 validation fields are emitted and wired consistently
```

It is not an answer-quality, API, stability, or baseline comparison stage.

## 2. Why full matrix is not appropriate now

A full min-exec matrix would run:

```text
3 paths x 2 datasets = no-retrieval + structured-path + evidence-constrained over hold7 + sanity25
```

That is not appropriate as the first post-static step because:

- the changed surface is evidence-constrained alias-v1 citation/validation wiring, not no-retrieval or structured retrieval behavior;
- no-retrieval and structured-path are protected baselines and should not be reintroduced as an execution comparison before evidence-constrained wiring is structurally checked;
- a full matrix creates baseline-comparison interpretation pressure, which is outside this stage;
- a full matrix increases artifact volume and review burden before confirming the citation adapter fields are even present;
- stability/manual scoring/API readiness are explicitly out of scope;
- current risk is structural wiring, so the smallest relevant execution unit is one evidence-constrained cell.

Therefore, the first dry-run should be a single evidence-constrained cell with an isolated output scope.

## 3. Dry-run scope options

### Option A: `hold7 | evidence-constrained`

Pros:

- smallest dataset in current min-exec scope;
- directly exercises evidence-constrained runner, alias map construction, dry-run placeholder handling, evaluation adapter, taxonomy, and protocol logging;
- includes protected historical cases where hold7 second-pass/P30-related behavior must remain structurally reachable;
- lower artifact volume and easier field-level inspection.

Cons:

- does not cover the larger sanity25 sample variety.

Assessment:

```text
best first dry-run scope
```

### Option B: `sanity25 | evidence-constrained`

Pros:

- broader sample coverage;
- more opportunities to expose alias-map construction or protocol field edge cases.

Cons:

- larger artifact set before first wiring verification;
- more difficult to distinguish structural wiring defect from sample-specific retrieval/prompt complexity;
- unnecessary as the first step if hold7 can already validate the cell-level wiring.

Assessment:

```text
good second bounded dry-run after hold7 passes
```

### Option C: two evidence-constrained cells sequentially

Scope:

```text
hold7 | evidence-constrained
then sanity25 | evidence-constrained
```

Pros:

- still avoids no-retrieval/structured baseline execution;
- provides broader evidence-constrained structural coverage than one cell.

Cons:

- should not be the first action because it doubles artifact volume before proving the first cell wiring is clean.

Assessment:

```text
recommended only after the first cell passes structural criteria
```

## 4. Recommended first cell

Recommended first dry-run cell:

```text
dataset = hold7
path = evidence-constrained
mode = dry-run
```

Rationale:

- it is the smallest bounded unit that uses the alias-v1 evidence-constrained runner and validation adapter;
- it exercises `minimal_execution_v1.py` cell-run wiring without invoking the full matrix;
- it avoids no-retrieval/structured baseline artifacts;
- it can reveal missing citation fields, protocol metadata mismatch, dry-run citation misclassification, and adapter blocking mistakes.

## 5. Exact command

Recommended command only; do not execute in this stage:

```bash
python minimal_execution_v1.py --dataset hold7 --path evidence-constrained --output-scope results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1 --dry-run --skip-dotenv --skip-stability
```

Why this command:

- `--dataset hold7 --path evidence-constrained` selects one cell;
- `--dry-run` avoids API calls and model answer evaluation;
- `--skip-dotenv` avoids reading `.env`;
- `--skip-stability` is required for cell-run and prevents stability execution;
- `--output-scope` isolates outputs from the main `results_v3/min_exec_v1` directory.

## 6. Output isolation

Required output scope:

```text
results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1
```

Isolation requirements:

- output scope must not equal `results_v3/min_exec_v1`;
- output scope must be a new directory for this dry-run;
- if the directory already exists, stop and choose a new versioned suffix before running;
- do not overwrite historical artifacts;
- do not write into prior recovery/API/stability/baseline result directories.

Expected files under the isolated scope:

```text
summary.json
hold7_evidence-constrained_scores.jsonl
hold7_evidence-constrained_semantic_boundary_taxonomy.jsonl
hold7_evidence-constrained_protocol_log.json
```

The exact filenames follow current `minimal_execution_v1.write_path_outputs(...)` and validation writers.

## 7. Citation field checklist

Inspect protocol records and/or result-derived protocol payloads for each hold7 record.

Required citation fields:

```text
citation_constraint_version
alias_map
alias_map.construction_errors
prompt_global_id_leakage_detected
citation_constraint_status
citation_constraint_blocking
raw_alias_answer
canonical_citations
```

Expected structural values:

- `citation_constraint_version == local_alias_canonical_v1`;
- `alias_map` is present and sample-specific;
- `alias_map.construction_errors` is empty for passable structural wiring;
- `prompt_global_id_leakage_detected == false`;
- `citation_constraint_status == not_evaluated_dry_run`;
- `citation_constraint_blocking == false`;
- `raw_alias_answer` is present as the dry-run placeholder/raw text surface;
- `canonical_citations` is present as an array, expected empty for placeholder dry-run unless structural logic produces deterministic citations without evaluating answer text.

Do not interpret absent model citations in the dry-run placeholder as model failure.

## 8. Adapter field checklist

Inspect evaluation JSONL and protocol embedded evaluation payloads.

Required adapter fields:

```text
validation_adapter_version
evaluation_answer_text_surface
evaluation_evidence_surface
citation_status
citation_blocking
clean_success_blocked
clean_success_blocking_reasons
dry_run_citation_evaluation
```

Expected values:

```text
validation_adapter_version = citation_validation_adapter_v1
evaluation_answer_text_surface = raw_alias_answer
evaluation_evidence_surface = canonical_citations
citation_status = not_evaluated_dry_run
citation_blocking = false
clean_success_blocked = false
clean_success_blocking_reasons = []
dry_run_citation_evaluation = not_evaluated_dry_run
```

Protocol metadata expected:

```text
taxonomy_text_surface = raw_alias_answer
protocol_record_surface_version = four_surface_alias_v1
```

## 9. Expected dry-run semantics

Dry-run expected semantics:

```text
citation status = not_evaluated_dry_run
citation blocking = false
dry_run_citation_evaluation = not_evaluated_dry_run
evaluation evidence surface = canonical_citations
taxonomy text surface = raw_alias_answer
```

Explicit non-goals:

- do not mark placeholder text as `fail_no_valid_alias`;
- do not count dry-run as citation pass;
- do not count dry-run as model citation fail;
- do not claim model compliance from dry-run;
- do not claim citation constraint validated or stable.

Structural blockers remain meaningful in dry-run:

- alias-map construction failure;
- prompt global-ID leakage;
- validation adapter missing required fields.

## 10. Structural stop conditions

Stop and do not proceed to API consideration if any record shows:

```text
alias_map.construction_errors is non-empty
prompt_global_id_leakage_detected == true
citation_constraint_status != not_evaluated_dry_run
citation_constraint_blocking == true
validation_adapter_version != citation_validation_adapter_v1
evaluation_answer_text_surface != raw_alias_answer
evaluation_evidence_surface != canonical_citations
citation_status == fail_validation_adapter_missing_fields
citation_blocking == true
clean_success_blocked == true
dry_run_citation_evaluation != not_evaluated_dry_run
taxonomy_text_surface != raw_alias_answer
protocol_record_surface_version != four_surface_alias_v1
```

Also stop if:

- output writes into a historical or non-isolated directory;
- evaluation/protocol disagree on adapter version or input surfaces;
- alias tokens appear in canonical/global `invalid_evidence_ids`;
- dry-run placeholder missing aliases is treated as model citation failure.

## 11. Baseline isolation

This dry-run should not require no-retrieval or structured-path execution.

Reason:

- adapter activation is path/version/required-field based;
- no-retrieval and structured-path do not emit `citation_constraint_version = local_alias_canonical_v1`;
- the dry-run objective is evidence-constrained citation/adapter wiring, not comparative score claims;
- baseline isolation was already protected by code scope: runner/min-exec/structured/no-retrieval behavior was not modified for the adapter;
- proving adapter wiring does not require executing protected baselines.

Running baselines at this stage would create unnecessary baseline-comparison artifacts and should be deferred until a separately authorized comparison stage.

## 12. Pass/fail criteria

Pass criteria for the first bounded dry-run:

- command completes and writes only to the isolated output scope;
- summary reports `run_scope = cell_run`, `dataset = hold7`, `path = evidence-constrained`, `dry_run = true`, and `stability_enabled = false`;
- all records have `citation_constraint_version = local_alias_canonical_v1`;
- no alias-map construction errors;
- no prompt global-ID leakage;
- all records have `citation_constraint_status = not_evaluated_dry_run`;
- all records have `citation_constraint_blocking = false`;
- evaluation records use `validation_adapter_version = citation_validation_adapter_v1`;
- evaluation records use `evaluation_answer_text_surface = raw_alias_answer`;
- evaluation records use `evaluation_evidence_surface = canonical_citations`;
- evaluation records have `dry_run_citation_evaluation = not_evaluated_dry_run`;
- evaluation records do not set `clean_success_blocked` due to missing placeholder citations;
- protocol records use `taxonomy_text_surface = raw_alias_answer`;
- protocol records use `protocol_record_surface_version = four_surface_alias_v1`.

Fail criteria:

- any structural stop condition in section 10 occurs;
- output scope collision or overwrite risk appears;
- dry-run is interpreted as model citation pass/fail;
- no-retrieval/structured artifacts are produced by the recommended first command.

## 13. Next-stage decision tree

If first cell fails structural criteria:

```text
next stage = bounded static diagnosis/revision only
```

Do not run API, stability, baseline, or a larger dry-run.

If first cell passes structural criteria:

```text
recommended next step = second bounded dry-run for sanity25 | evidence-constrained
```

Rationale:

- hold7 pass checks the smallest protected cell;
- sanity25 evidence-constrained dry-run gives broader structural coverage without baseline execution;
- two bounded evidence-constrained dry-runs are still narrower than a full 3-path x 2-dataset matrix;
- API consideration should occur only after dry-run wiring is clean across both evidence-constrained min-exec datasets, unless the owner explicitly authorizes a narrower risk acceptance.

If both evidence-constrained dry-run cells pass:

```text
next stage = API consideration plan only
```

Dry-run pass does not automatically authorize API execution.

## 14. Readiness decision

```text
ready_for_single_cell_citation_adapter_dry_run_only
```
