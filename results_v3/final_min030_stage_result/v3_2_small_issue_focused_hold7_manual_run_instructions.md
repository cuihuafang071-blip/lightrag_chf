# v3.2 Small Issue-Focused Hold7 Manual Run Instructions

## Stage

`small issue-focused hold execution pending user authorization`

## Input TSV

`results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`

## Output File

Suggested output:

`results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_evidence_constrained_output.md`

## Scope

Samples:

`P30_NEW_01, QV3_006, P30_NEW_04, QV3_013, P30_NEW_03, QV3_019, P30_NEW_05`

This is a small issue-focused hold, not full hold, not frozen30, not baseline comparison.

## Manual command template

Command template only. Do not execute without explicit user authorization.

```zsh
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate

python run_evidence_constrained_path_tests_v3.py \
  --skip-dotenv \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --sample-ids P30_NEW_01,QV3_006,P30_NEW_04,QV3_013,P30_NEW_03,QV3_019,P30_NEW_05 \
  --output results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_evidence_constrained_output.md
```

## Required checks after run

* sample_count = 7
* sample IDs exactly match the hold7 set
* dry_run = no
* temporary v2 structured knowledge = no
* invalid_used_ids = none for all samples
* evidence_id_hallucination = no for all samples
* semantic_fail_count = 0 for all samples
* blocked_ids_present_in_prompt = no where applicable
* primary_evidence_hit = yes where applicable
* manual_scoring_ready = yes or pass_or_manual_review for all samples

## Manual scoring required

Manual scoring is required even if the automatic gate passes, because this hold mainly tests evidence boundary and action-wording behavior.

## Claim boundary

Allowed after successful small hold:

`The v3.2 targeted gate repair shows preliminary stability on a small issue-focused hold.`

Not allowed:

* full stability
* frozen30 success
* full hold success
* baseline superiority
* production readiness
* generalization to all question types
