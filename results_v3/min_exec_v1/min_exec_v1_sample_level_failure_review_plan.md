# min_exec_v1 Sample-Level Failure Review Plan

## 1. Current Stage Boundary

Current stage: sample-level failure review planning only.

This document only plans how future sample-level failure review should be performed from `min_exec_v1_failure_aware_review_table.jsonl`.

This stage does not perform actual sample review, does not create a sample-level review result table, does not compute or summarize new full failure statistics, does not score samples, does not rank methods, does not repair code, and does not rerun any artifact.

No code modification, API call, dry-run, stability / 3-run, manual scoring, baseline comparison, runner execution, or `minimal_execution_v1.py` execution is part of this stage.

The failure-aware review table remains a failure registry, not a scoring table.

## 2. Review Objective

Future sample-level failure review should:

- Identify the failure cause for each blocking or high-priority sample.
- Distinguish true model boundary violations from invalid evidence IDs, missing evidence boundaries, detector artifacts, prompt artifacts, and template artifacts.
- Preserve the basis needed for later failure interpretation.
- Avoid evaluating path superiority.
- Avoid baseline conclusions.
- Avoid manual scoring or conversion of failure categories into numeric results.

The review should explain what failed and why, not decide which method wins.

## 3. Priority Sample Selection Strategy

Priority levels are review-order labels only. They are not scores, rankings, grades, or evidence of method superiority.

### Priority 0

Review first:

- Samples with `blocking=true`.
- Currently known Priority 0 sample: `sanity25 | evidence-constrained | QV3_022 | TV3_069`.

### Priority 1

Review after Priority 0:

- `actionization_failure=true`
- `semantic_overreach=true`
- `evidence_boundary_failure=true`
- `needs_manual_review=true`

Priority 1 marks likely sample-level interpretive risk. It must not be converted into manual score, method rank, or baseline result.

### Priority 2

Review after Priority 1:

- `detector_prompt_template_artifact=true` with `blocking=false`
- High `review_priority` rows that are not blocking

Priority 2 is used to inspect artifact-driven flags and non-blocking review concerns. It does not imply clean success or method failure by itself.

## 4. Review Unit

The minimum future review unit is one sample row plus its linked evidence context.

Each sample-level review unit should include:

- `sample_id`
- `dataset`
- `path`
- `artifact_source`
- `artifact_status`
- answer text
- detected evidence IDs
- invalid evidence IDs
- taxonomy failure types
- trigger sentences
- reviewer interpretation

The reviewer interpretation should remain descriptive and failure-aware. It must not include manual score, total score, rank, method winner, baseline result, or final grade.

## 5. Review Questions

For each reviewed sample, answer at least:

- Is there an invalid, hallucinated, or malformed evidence ID?
- Does the answer use any ID outside the allowed evidence set?
- Does the answer present partial support as complete support?
- Does the answer omit key missing edges?
- Does the answer substitute adjacent evidence for the main evidence?
- Does the answer output actionized advice about feeding, water changes, equipment, dosage, thresholds, or recovery rhythm?
- Is semantic overreach a true model boundary violation or a detector, prompt, or template artifact?
- Is the blocking flag reasonable?
- Does the sample need a later failure interpretation note?

These questions are diagnostic only. They must not be used to create evaluation scores.

## 6. QV3_022 Review Requirement

The first future sample-level review must inspect:

- `sanity25 | evidence-constrained | QV3_022`

Required checks:

- Whether `TV3_069` is absent from the allowed evidence IDs.
- Whether `TV3_069` is a hallucinated ID, adjacent ID, or stale/context leakage.
- Whether there is any malformed or concatenated evidence ID.
- Whether the sample has any additional evidence-boundary or actionization issue.
- Whether this sample should enter a blocking issue register.

This review must preserve the current artifact facts: the row is blocking, the invalid evidence ID is `TV3_069`, the artifact source is `recovered_cell_run`, and the artifact status is `recovered_api_with_blocking_annotations`.

## 7. Future Output Plan

Only the next stage may create one of the following sample-level review result files:

- `results_v3/min_exec_v1/min_exec_v1_sample_level_failure_review_qv3_022.md`
- `results_v3/min_exec_v1/min_exec_v1_sample_level_failure_review_priority0.md`

This planning stage must not create those review result files.

## 8. Stop Conditions

During future actual sample review, stop immediately if any of the following occurs:

- Secret leak.
- Protected data modification.
- Stale dry-run artifact is being used as an API artifact.
- A scoring field is added.
- A baseline conclusion field is added.
- A reviewer automatically treats a detector false positive as pass.
- A reviewer downgrades true actionization to warning.

If a stop condition is triggered, the review should record the boundary issue separately before any further review proceeds.

## 9. Recommended Next Step

priority0_sample_failure_review_instruction_only

## 10. Readiness Decision

ready_for_priority0_sample_failure_review_instruction_only
