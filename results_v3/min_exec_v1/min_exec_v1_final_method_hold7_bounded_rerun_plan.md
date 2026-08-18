# Final method hold7 bounded rerun plan

## Authorization boundary

This document is planning only. It does not authorize or execute API calls.

## Frozen execution

- Method: final evidence-constrained explanation controller version.
- Model: `Qwen/Qwen2.5-14B-Instruct`.
- Fixed samples, fixed order:
  1. `P30_NEW_01`
  2. `QV3_006`
  3. `P30_NEW_04`
  4. `QV3_013`
  5. `P30_NEW_03`
  6. `QV3_019`
  7. `P30_NEW_05`
- Generations: exactly one per sample.
- Retry/regeneration: disabled.
- Temperature/configuration: freeze and record the existing approved runner configuration.
- Retrieval and knowledge inputs: freeze current approved inputs and record hashes before execution.

## Required saved trace per sample

1. raw model answer;
2. frozen evidence scope and primary aliases;
3. alias-to-canonical mapping;
4. raw citation status and failure reasons;
5. structured-contract result;
6. semantic risks and high-risk categories;
7. canonicalization eligibility;
8. exact before/after rewrite and rule provenance;
9. typed canonical revalidation fields, ignored failures, and status;
10. citation/schema/scope/support/high-risk revalidation;
11. final two-state decision and blocking reasons;
12. `automatic_control_decision_emitted=false`.

## Stop and integrity rules

- No retry until pass.
- Do not edit raw answers.
- Do not relax citation or semantic contracts during execution.
- Stop on execution/configuration identity mismatch or missing trace data.
- Preserve blocked outputs as valid observations.
- Do not perform manual scoring, baseline comparison, or stability claims in this bounded run.

## Review gate before execution

Execution requires separate explicit authorization after review of:

- sample order;
- model and generation count;
- runner arguments;
- input/output paths;
- environment handling without secret disclosure;
- expected trace schema;
- stop rules.

Current status:

`ready_for_final_method_bounded_hold7_rerun_review_and_execution_authorization`
