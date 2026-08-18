# min_exec_v1 Sanity25 Dry-run v3 Empty Taxonomy Artifact Issue Analysis and Minimal Fix Plan

## 1. Current stage and stop boundary

Current stage:

```text
sanity25_dry_run_v3_empty_taxonomy_artifact_issue_analysis_and_minimal_fix_plan_only
```

Main model remains frozen for future execution:

```text
Qwen/Qwen2.5-14B-Instruct
```

Stop boundary:

```text
analysis and minimal fix plan only
no code modification
no Python/import/compile/test
no dry-run/API/rerun
no stability/manual scoring/baseline/full/frozen execution
```

## 2. Observed artifact facts

Latest bounded run:

```text
results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v3/
```

Actual counts:

```text
protocol records = 25
scores rows = 25
taxonomy rows = 0
taxonomy bytes = 0
```

Summary registers taxonomy path:

```text
taxonomy path registered = yes
results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v3/sanity25_evidence_constrained_semantic_boundary_taxonomy.jsonl
```

Prompt/citation structural facts from protocol:

```text
prompt_global_id_leakage_detected = false for 25/25
alias_map.construction_errors length = 0 for 25/25
citation_constraint_status = not_evaluated_dry_run for 25/25
citation_constraint_blocking = false for 25/25
```

Therefore alias prompt-surface structural contract passed, but full dry-run artifact closure did not pass because taxonomy artifact is empty.

## 3. Expected taxonomy artifact contract

For bounded dry-run artifact closure, taxonomy must be a per-record validation-layer artifact, not only a non-empty file when failures happen.

Expected v4 closure contract:

```text
protocol = 25
scores = 25
taxonomy = 25
prompt leakage = 0/25 remains true
```

Dry-run placeholder text alone is not a valid reason for 0 taxonomy rows. Hold7 citation-adapter dry-run v3 emits taxonomy rows under dry-run.

## 4. Normal hold7 control flow

Normal comparator:

```text
results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v3/
```

Observed counts:

```text
protocol records = 7
scores rows = 7
taxonomy rows = 7
```

Control flow:

```text
minimal_execution_v1.run_cell(...)
-> run_path(dataset="hold7", path="evidence-constrained", dry_run=true)
-> run_evidence_constrained(..., dataset="hold7")
-> run_records(...)
-> v3_4_use_conservative_skeleton_template = true for hold7
-> v3_4_dry_run_placeholder_answer(audit.skeleton_enabled=true)
-> raw_alias_answer contains forbidden_action_conclusion text:
   "无 API 结果，不能得出投喂、换水、剂量、设备或自动控制结论。"
-> minimal_execution_v1.write_path_outputs(...)
-> classify_runner_result(result)
-> classify_semantic_boundary(answer=raw_alias_answer, ...)
-> ACTIONIZATION_TERMS hits "换水"
-> one BoundaryFailure per record
-> write_taxonomy_results(7 failures)
-> taxonomy file has 7 jsonl rows
```

Hold7 normality is accidental under the current implementation: every dry-run placeholder answer triggers an actionization failure row.

## 5. Sanity25 v3 control-flow trace

Trace:

```text
runner result
-> evaluation adapter
-> taxonomy classify
-> protocol/cell record collection
-> taxonomy list
-> write_jsonl
-> taxonomy file
```

Step details:

1. Runner result

```text
input object = EvidenceQuestionResult
required fields present = answer, raw_alias_answer, citation_constraint_status,
  citation_constraint_blocking, citation_constraint_failure_reasons,
  invalid_aliases, malformed_aliases, direct_global_ids_detected, evidence_check
observed count = 25 result objects
divergence = no
```

2. Evaluation adapter

```text
function = evaluation_engine_v1.evaluate_runner_result(...)
input key = result.raw_alias_answer
branch = alias_v1_path because citation_constraint_version == local_alias_canonical_v1
observed count = 25 score rows
taxonomy row generation = no; evaluation_engine_v1 only writes scores
divergence = no for scores, not responsible for taxonomy rows
```

3. Taxonomy classify

```text
function = semantic_boundary_taxonomy.classify_runner_result(result)
input key = raw_alias_answer
branch = alias v1 select_taxonomy_surfaces(...)
citation_blocking = false
invalid_evidence_ids = []
answer = "DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。"
semantic_risks = []
classify_semantic_boundary(...) returns []
observed taxonomy failures per record = 0
divergence = yes
```

4. Protocol/cell record collection

```text
function = experimental_protocol_v1.write_protocol_log(...)
input = taxonomy_failures=[]
failures_by_id = {}
records = 25
semantic_boundary_failures = [] for every record
divergence = no; protocol faithfully records an empty failure list per record
```

5. Taxonomy list

```text
function = minimal_execution_v1.write_path_outputs(...)
code shape:
taxonomy = []
for result in results:
    taxonomy.extend(classify_runner_result(result))
observed taxonomy list length = 0
expected artifact-closure row count = 25
divergence = already present from classify step and failure-only list contract
```

6. write_jsonl

```text
function = semantic_boundary_taxonomy.write_taxonomy_results(failures, ...)
input = []
branch = no truthy/falsy guard; always opens output file with "w"
loop = for failure in failures
observed loop iterations = 0
divergence = no; writer creates empty file from empty input list
```

7. Taxonomy file

```text
path registered = yes
file created = yes, at write_taxonomy_results(...)
file rows = 0
file bytes = 0
```

## 6. First divergence point

First proven divergence:

```text
semantic_boundary_taxonomy.classify_runner_result(result)
```

Specifically:

```text
classify_semantic_boundary(...)
returns [] for a clean sanity25 dry-run placeholder answer
```

This is not a writer I/O failure. The taxonomy file is 0B because zero rows were generated, not because generated rows were dropped after generation.

## 7. Root-cause classification

Root cause:

```text
taxonomy adapter emits only failure rows, while bounded dry-run artifact closure now requires per-record taxonomy rows.
```

The issue is best classified as:

```text
taxonomy adapter / artifact emission contract mismatch
```

Not runner, not evaluation engine, not protocol serialization, and not minimal_execution path naming.

## 8. Citation-patch causality assessment

Citation patch causal status:

```text
no direct causal bug
```

The citation/prompt rendering fixes removed prompt leakage. Earlier sanity25 v1/v2 taxonomy files had 9 and 22 rows because citation blocking created evidence-failure taxonomy rows. Once those structural blockers were fixed, the existing failure-only taxonomy contract became visible as a 0-row artifact.

The citation patch is a trigger for exposing the latent artifact-closure issue, not the root cause.

## 9. Impact on prompt-surface PASS

Prompt-surface structural PASS is preserved:

```text
prompt leakage = 0/25
alias construction errors = 0/25
```

The empty taxonomy artifact does not invalidate the prompt leakage result. It invalidates full dry-run artifact closure.

## 10. Impact on API readiness

API readiness remains blocked.

Reason:

```text
full dry-run artifact closure did not pass because taxonomy rows = 0, expected 25
```

No API validation planning should proceed until a new bounded sanity25 evidence-constrained dry-run v4 has:

```text
protocol=25
scores=25
taxonomy=25
prompt leakage=0/25
```

## 11. Option comparison

Option A: Patch minimal_execution writer to synthesize rows from scores/protocol.

```text
Reject.
Reason: would create taxonomy rows outside taxonomy adapter and risks score/protocol-derived pseudo-taxonomy.
```

Option B: Patch experimental_protocol_v1 to fabricate semantic_boundary_failures.

```text
Reject.
Reason: protocol should serialize supplied taxonomy records, not invent taxonomy.
```

Option C: Patch evaluation_engine_v1 to generate taxonomy rows.

```text
Reject.
Reason: evaluation engine owns scores, not taxonomy classification.
```

Option D: Patch semantic_boundary_taxonomy.py to support per-record taxonomy emission with explicit no-failure rows.

```text
Recommend.
Reason: taxonomy adapter owns classification and can produce one record per runner result while preserving detector rules and failure semantics.
```

## 12. Recommended minimal fix

Minimal fix:

```text
Modify semantic_boundary_taxonomy.py only.
```

Required behavior:

```text
classify one runner result
-> always emit one primary taxonomy artifact row for the sample
-> include existing failure details when failures exist
-> include explicit no-failure / clean taxonomy status when no failures exist
```

Do not change:

```text
semantic detector term lists
failure matching rules
citation adapter
evaluation scoring
protocol schema unless a row dataclass needs serialization compatibility
minimal_execution orchestration
```

The clean row should be generated by the taxonomy adapter from the runner result, not from scores and not by copying protocol records.

## 13. Exact future code files

Expected future code file:

```text
semantic_boundary_taxonomy.py
```

Possible but not preferred:

```text
experimental_protocol_v1.py
```

Only needed if the new taxonomy row object cannot be serialized by existing `asdict` handling. Current protocol accepts dataclass-like failures and should tolerate taxonomy row dataclasses if `sample_id` is present.

Files that should not be modified for this fix:

```text
run_evidence_constrained_path_tests_v3.py
evaluation_engine_v1.py
minimal_execution_v1.py
citation adapter rendering code
semantic detector rules
question/triples/path source data
```

## 14. Static inspection checklist

Future static inspection must confirm:

1. Taxonomy adapter emits one row per input result.
2. Failure detection rules are unchanged.
3. Existing failure rows are preserved in meaning.
4. Clean/no-failure rows are explicit taxonomy status rows, not scores-derived rows.
5. No use of scores to fabricate taxonomy.
6. No protocol backfill from historical artifacts.
7. No overwrite of v3 0B historical artifact.
8. No dry-run skip branch.
9. No truthy/falsy row filter.
10. No `if taxonomy_row` drop of clean rows.
11. No exception swallowing.
12. No wrong path-name filter.
13. No empty-list overwrite after classification.
14. Citation adapter unchanged.
15. Prompt leakage detector unchanged.

## 15. Validation sequence

Only valid validation order:

```text
bounded minimal code modification
-> actual static inspection
-> new sanity25 evidence-constrained dry-run v4 scope
-> require protocol=25, scores=25, taxonomy=25
-> require prompt leakage=0/25 still preserved
-> only then bounded API validation planning
```

## 16. Stop conditions

Stop if any of the following occurs:

```text
taxonomy remains 0 rows
taxonomy row count differs from protocol/scores count
prompt leakage reappears
alias construction errors appear
semantic detector rules are changed
scores/protocol are used to fabricate taxonomy rows
v3 historical artifact is overwritten
```

## 17. Readiness decision

```text
ready_for_bounded_empty_taxonomy_emission_code_modification_only
```

