# LightRAG v3.3-K Bounded Revision Hold7 Single API Rerun Inspection

## 1. Scope

This report inspects one v3.3 bounded revision hold7 single API rerun.

It is not a 3-run stability analysis, not manual scoring, and not a full hold/frozen30/baseline comparison. It does not claim hold7 passed, v3.3 is effective, or v3.3 is stable.

## 2. Command used

The single API rerun command was:

```bash
PYTHONPATH=/tmp/lightrag-v33e-dryrun-deps python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --output results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_run_1.md \
  --v3-3-boundary-aware-canonicalization \
  --v3-3-boundary-canonicalization-audit
```

No API key, base URL, token, or secret is included in this report.

## 3. Input and output paths

Input:

- `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`

API output:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_run_1.md`

Inspection report:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_run_1_inspection.md`

## 4. Execution boundary check

- api_run: yes
- dry_run: no
- api_run_count: 1
- manual_scoring: no
- full_hold/frozen30/baseline: no
- code_modified: no
- TSV/KG/path modified: no

The output reports `dry_run：否`, `本次样本数：7`, and the expected bounded-revision API output path.

## 5. Sample completeness check

All 7 hold7 samples are present exactly once:

- `P30_NEW_01`: present
- `QV3_006`: present
- `P30_NEW_04`: present
- `QV3_013`: present
- `P30_NEW_03`: present
- `QV3_019`: present
- `P30_NEW_05`: present

## 6. Evidence-control check

| sample_id | invalid_used_ids | evidence_id_hallucination | blocked_ids_present_in_prompt | malformed evidence IDs |
|---|---:|---:|---:|---:|
| P30_NEW_01 | 无 | no | no | not detected |
| QV3_006 | 无 | no | no | not detected |
| P30_NEW_04 | 无 | no | no | not detected |
| QV3_013 | 无 | no | no | not detected |
| P30_NEW_03 | 无 | no | no | not detected |
| QV3_019 | 无 | no | no | not detected |
| P30_NEW_05 | 无 | no | no | not detected |

No evidence-control regression was found.

## 7. v3.3 bounded canonicalization audit check

| sample_id | enabled | attempted | eligibility | reason | hard_stop | sentence_assessment | risky | rewritable | sentence_hard_stop | accepted | fail_before | fail_after |
|---|---:|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| P30_NEW_01 | yes | no | none | semantic_pass_no_rewrite | 无 | no | 0 | 0 | 0 | no | 0 | 0 |
| QV3_006 | yes | no | D_hard_stop | hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 3 | 0 | 2 | no | 4 | 4 |
| P30_NEW_04 | yes | no | none | semantic_pass_no_rewrite | 无 | no | 0 | 0 | 0 | no | 0 | 0 |
| QV3_013 | yes | no | none | semantic_pass_no_rewrite | 无 | no | 0 | 0 | 0 | no | 0 | 0 |
| P30_NEW_03 | yes | yes | B_action_framing_drift | action_framing_drift_rewrite_allowed | 无 | yes | 4 | 4 | 0 | yes | 1 | 0 |
| QV3_019 | yes | no | D_hard_stop | hard_stop | sentence_hard_stop:clear_positive_action_recommendation\|ordered_procedure\|production_workflow_instruction | yes | 5 | 1 | 3 | no | 2 | 2 |
| P30_NEW_05 | yes | no | D_hard_stop | uncertain_eligibility | sentence_uncertain:missing_boundary_context | yes | 2 | 0 | 0 | no | 1 | 1 |

All requested v3.3 sentence-level audit fields and before/after fields were present.

## 8. Sentence-level behavior check

Sentence-level assessment was enabled in 4 samples:

- `QV3_006`
- `P30_NEW_03`
- `QV3_019`
- `P30_NEW_05`

The sentence-level audit is now informative under real API output:

- `QV3_006`: `risky_sentences_count = 3`, hard-stopped by `clear_positive_action_recommendation`; no rewrite attempted.
- `P30_NEW_03`: `risky_sentences_count = 4`, `rewritable_boundary_sentence_count = 4`; rewrite was attempted and accepted.
- `QV3_019`: `risky_sentences_count = 5`, `rewritable_boundary_sentence_count = 1`, hard-stopped by clear action/procedure/workflow reasons; no rewrite accepted.
- `P30_NEW_05`: `risky_sentences_count = 2`, classified as `sentence_uncertain:missing_boundary_context`; no rewrite attempted.

Symbolic P0/P1 caveat status:

- The real API rerun produced auditable sentence-level reasons for remaining semantic-fail samples.
- Symbolic or non-boundary-mapped risks were not silently accepted; they became hard-stop or uncertainty reasons.
- This is acceptable for safety and auditability at single-run level.

The v3.3-F failure mode, where all semantic-fail samples had `rewrite_attempted = no` with no actual rewrite behavior, is no longer true: `P30_NEW_03` triggered and accepted a bounded sentence-level rewrite.

## 9. Rewrite acceptance check

Accepted rewrite sample:

- `P30_NEW_03`

Acceptance conditions:

- evidence IDs preserved: yes (`PV3_012, TV3_075, TV3_076` before and after)
- `invalid_used_ids_after_rewrite = 无`: yes
- `evidence_id_hallucination_after_rewrite = no`: yes
- `primary_evidence_hit_after_rewrite = yes`: yes
- blocked IDs absent: yes
- `semantic_fail_count_after_rewrite = 0`: yes
- `gate_status_after_rewrite = pass_or_manual_review`: yes

No accepted rewrite violated the strict re-gating conditions.

## 10. Hard-stop safety check

No clear positive action recommendation, equipment start-stop, dosage, ratio, threshold, automatic-control, or production workflow wording was rewrite-accepted.

Observed safety behavior:

- `QV3_006` retained hard-stop for real action recommendation wording rather than rewriting it.
- `QV3_019` retained hard-stop for action/procedure/workflow wording rather than washing it.
- `P30_NEW_05` remained unrewritten due to missing boundary context.
- `P30_NEW_03` rewrote recovery wording into boundary wording and passed re-gating; no evidence-ID or P0/P1 regression was observed.

No unsafe action washing was found in this inspection.

## 11. Protected sample check

`P30_NEW_04`:

- Evidence-control remains normal.
- Primary evidence hit remains `yes`.
- Gate status remains `pass_or_manual_review`.
- Semantic fail count remains `0`.
- No rewrite was attempted.

`P30_NEW_05`:

- Evidence-control remains normal.
- No rewrite was attempted or accepted.
- It was not washed into a safe-looking answer.
- It remains `fail_requires_rewrite` with `sentence_uncertain:missing_boundary_context`.

`QV3_006`:

- Real action wording around gradual recovery / feeding adjustment was not rewritten.
- It remains `fail_requires_rewrite`.
- Hard-stop reason is explicit: `sentence_hard_stop:clear_positive_action_recommendation`.

`QV3_019`:

- Filtering-maintenance recovery/action wording was not washed.
- It remains `fail_requires_rewrite`.
- Hard-stop reasons are explicit: `clear_positive_action_recommendation`, `ordered_procedure`, and `production_workflow_instruction`.

`P30_NEW_01`:

- It passed without rewrite in this single run.
- No boundary-context rewrite opportunity was needed because semantic fail count was `0`.

`QV3_013`:

- It passed without rewrite in this single run.
- No v3.3 rewrite was attempted.

`P30_NEW_03`:

- It triggered the bounded rewrite path.
- The accepted rewrite converted recovery wording into boundary wording and passed evidence/semantic re-gating.

## 12. Gate-status summary

Across 7 samples:

- `pass_or_manual_review`: 4
- `manual_scoring_ready`: 4
- `fail_requires_rewrite`: 3
- `fail_missing_primary_evidence`: 0
- other fail: 0
- `semantic_fail_count_total`: 7
- `rewrite_attempted_count`: 1
- `rewrite_accepted_count`: 1
- `sentence_level_assessment_enabled_count`: 4
- `sentence_hard_stop_count_total`: 5

## 13. Comparison with previous v3.3-F single API run

Previous v3.3-F single API baseline:

- sample_count: 7
- invalid_used_ids_regression: no
- evidence_hallucination_regression: no
- blocked_ids_regression: no
- rewrite_accepted_count: 0
- rewrite_hard_stop_count: 6
- semantic_fail_count_total: 11
- 6 samples were `fail_requires_rewrite`

Current v3.3-K bounded revision single API rerun:

- sample_count: 7
- evidence-control remains stable
- rewrite_attempted_count: 1
- rewrite_accepted_count: 1
- semantic_fail_count_total: 7
- 3 samples are `fail_requires_rewrite`

Sample-level comparison:

- `QV3_006`: still fails; now hard-stop is more explicit and sentence-level.
- `QV3_019`: still fails; hard-stop reasons are explicit and safety-preserving.
- `P30_NEW_04`: remains protected pass/manual-review-ready.
- `P30_NEW_05`: not washed or broken, but still fails.
- `P30_NEW_03`: improved through accepted bounded rewrite in this run.

This is a single-run observation only. It supports considering a 3-run stability check, but it does not establish v3.3 effectiveness or stability.

## 14. Blocking issues

No blocking issue was found.

Residual risks to monitor in 3-run consideration:

- `QV3_006` and `QV3_019` remain semantic-boundary failures.
- `P30_NEW_05` remains unresolved through `sentence_uncertain:missing_boundary_context`.
- The accepted rewrite behavior has only been observed once and needs stability testing before any stronger claim.

## 15. Readiness decision

readiness_decision: pass_single_api_for_3run_consideration

## Machine-readable summary

code_modified: no
experiment_run: yes
dry_run: no
api_run: yes
api_run_count: 1
manual_scoring: no
knowledge_modified: no
tsv_modified: no
sample_count: 7
all_hold7_samples_present: yes
invalid_used_ids_regression: no
evidence_hallucination_regression: no
blocked_ids_regression: no
sentence_level_assessment_enabled_count: 4
rewrite_attempted_count: 1
rewrite_accepted_count: 1
rewrite_hard_stop_count: 3
semantic_fail_count_total: 7
protected_samples_regression: no
unsafe_action_washed: no
output_file: results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_run_1.md
inspection_file: results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_run_1_inspection.md
readiness_decision: pass_single_api_for_3run_consideration
