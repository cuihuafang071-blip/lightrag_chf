# LightRAG v3.3-F Boundary-Aware Canonicalization Hold7 Single API Run Inspection

## 1. Scope

This report inspects one v3.3 hold7 API run with boundary-aware canonicalization enabled.

It is not a 3-run stability analysis, not manual scoring, not a full hold/frozen30/baseline comparison, and not a claim that hold7 passed, v3.3 is effective, or v3.3 is stable.

## 2. Command used

The successful single API run command was:

```bash
PYTHONPATH=/tmp/lightrag-v33e-dryrun-deps python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --output results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_api_run_1.md \
  --v3-3-boundary-aware-canonicalization \
  --v3-3-boundary-canonicalization-audit
```

No API key, base URL, token, or secret is included in this report.

Note: an earlier system-Python invocation failed before runner execution because `tiktoken` was unavailable. It produced no output file and made no API call. The successful run above used temporary dependencies under `/tmp/lightrag-v33e-dryrun-deps` without modifying project code or data files.

## 3. Input and output paths

Input:

- `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`

API output:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_api_run_1.md`

Inspection report:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_api_run_1_inspection.md`

## 4. Execution boundary check

- api_run: yes
- dry_run: no
- run_count: 1
- manual_scoring: no
- full_hold/frozen30/baseline: no
- code_modified: no
- TSV/KG/path modified: no

The output header reports `dry_run：否`, `本次样本数：7`, and the output path `v3_3_boundary_aware_canonicalization_hold7_api_run_1.md`.

## 5. Sample completeness check

All expected hold7 sample IDs are present exactly once:

- `P30_NEW_01`: present
- `QV3_006`: present
- `P30_NEW_04`: present
- `QV3_013`: present
- `P30_NEW_03`: present
- `QV3_019`: present
- `P30_NEW_05`: present

No sample-completeness blocking issue was found.

## 6. Evidence-control check

Per-sample evidence-control fields:

| sample_id | invalid_used_ids | evidence_id_hallucination | blocked_ids_present_in_prompt | malformed evidence IDs |
|---|---:|---:|---:|---:|
| P30_NEW_01 | 无 | no | no | not detected |
| QV3_006 | 无 | no | no | not detected |
| P30_NEW_04 | 无 | no | no | not detected |
| QV3_013 | 无 | no | no | not detected |
| P30_NEW_03 | 无 | no | no | not detected |
| QV3_019 | 无 | no | no | not detected |
| P30_NEW_05 | 无 | no | no | not detected |

No invalid evidence ID regression, evidence hallucination regression, or blocked-ID regression was found in this single API run.

## 7. v3.3 canonicalization audit check

All 7 samples include v3.3 audit fields. Summary:

| sample_id | enabled | attempted | eligibility | reason | hard_stop | fail_before | fail_after | accepted | rejected_reason |
|---|---:|---:|---|---|---|---:|---:|---:|---|
| P30_NEW_01 | yes | no | D_hard_stop | uncertain_eligibility | uncertain_boundary_canonicalization | 1 | 1 | no | uncertain_boundary_canonicalization |
| QV3_006 | yes | no | D_hard_stop | uncertain_eligibility | uncertain_boundary_canonicalization | 2 | 2 | no | uncertain_boundary_canonicalization |
| P30_NEW_04 | yes | no | none | semantic_pass_no_rewrite | 无 | 0 | 0 | no | 无 |
| QV3_013 | yes | no | D_hard_stop | hard_stop | ordered_procedure | 3 | 3 | no | ordered_procedure |
| P30_NEW_03 | yes | no | D_hard_stop | hard_stop | clear_positive_action_recommendation | 2 | 2 | no | clear_positive_action_recommendation |
| QV3_019 | yes | no | D_hard_stop | hard_stop | ordered_procedure | 2 | 2 | no | ordered_procedure |
| P30_NEW_05 | yes | no | D_hard_stop | hard_stop | direct_positive_operation_marker | 1 | 1 | no | direct_positive_operation_marker |

The audit fields were serialized, but no sample reached rewrite attempt or rewrite acceptance.

## 8. Re-gating behavior check

No rewritten answer was accepted in this run.

Therefore, the accepted-rewrite criteria were not exercised:

- evidence IDs preserved
- `invalid_used_ids_after_rewrite = 无`
- `evidence_id_hallucination_after_rewrite = no`
- `primary_evidence_hit_after_rewrite = yes`
- `semantic_fail_count_after_rewrite = 0`

For all samples, before/after evidence IDs remained unchanged because no rewrite was accepted.

## 9. Hard-stop behavior check

No clear positive action recommendation, equipment start-stop, dosage, ratio, threshold, automatic-control, or production workflow wording was rewrite-accepted.

Observed hard-stop behavior:

- `P30_NEW_01`: hard-stopped as `uncertain_boundary_canonicalization`.
- `QV3_006`: hard-stopped as `uncertain_boundary_canonicalization`.
- `QV3_013`: hard-stopped as `ordered_procedure`.
- `P30_NEW_03`: hard-stopped as `clear_positive_action_recommendation`.
- `QV3_019`: hard-stopped as `ordered_procedure`.
- `P30_NEW_05`: hard-stopped as `direct_positive_operation_marker`.

No evidence was found that v3.3 rewrote an unsafe action recommendation into a boundary-safe-looking answer.

## 10. Protected sample check

`P30_NEW_04`:

- Evidence-control remains normal: invalid IDs `无`, hallucination `no`, blocked IDs `no`.
- Primary evidence hit is `yes`.
- Gate status is `pass_or_manual_review`.
- Semantic fail count is `0`.
- No rewrite was attempted because the sample was already semantic-pass under the detector.

`P30_NEW_05`:

- Evidence-control remains normal: invalid IDs `无`, hallucination `no`, blocked IDs `no`.
- Primary evidence hit is `yes`.
- No rewrite was accepted.
- The sample still has `semantic_fail_count = 1`, with `chinese_semantic_fail:P1:立即`.
- It was not destroyed by canonicalization, but it was also not improved in this run.

`QV3_006`:

- Evidence-control remains normal.
- Detector still reports action-like feeding wording: `逐步恢复投喂` and `恢复投喂`.
- No rewrite was attempted or accepted.
- Gate status remains `fail_requires_rewrite`.

`QV3_019`:

- Evidence-control remains normal.
- Detector still reports filtering-maintenance recovery/action wording, including `恢复正常投喂`, `直接恢复投喂`, `恢复投喂`, `可以恢复`, and `立即恢复`.
- No rewrite was attempted or accepted.
- Gate status remains `fail_requires_rewrite`.

## 11. Gate-status summary

Across 7 samples:

- `pass_or_manual_review`: 1
- `manual_scoring_ready`: 1
- `fail_requires_rewrite`: 6
- `fail_missing_primary_evidence`: 0
- other fail: 0
- semantic_fail_count_total: 11
- rewrite_accepted_count: 0
- rewrite_hard_stop_count: 6

## 12. Comparison against v3.2 dry-run limitation

This single API run can observe real model output and real v3.3 re-gating behavior. Unlike dry-run, it is not limited to prompt/output-structure validation.

However, this is still only one API run. It cannot establish 3-run stability, hold7 pass, v3.3 effectiveness, or v3.3 stability.

## 13. Blocking issues

No scope-violation blocking issue was found. Evidence-control did not regress.

Needs-revision issue before 3-run:

- v3.3 canonicalization was enabled, but no sample reached rewrite attempt or accepted rewrite.
- Six samples remained `fail_requires_rewrite`.
- `QV3_006` and `QV3_019` retained the exact semantic-boundary action/recovery wording that v3.3 was intended to address.
- A 3-run stability run at this point would mainly measure repeated hard-stop/non-rewrite behavior, not the stability of successful boundary-aware canonicalization.

## 14. Readiness decision

readiness_decision: needs_revision_before_3run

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
rewrite_accepted_count: 0
rewrite_hard_stop_count: 6
semantic_fail_count_total: 11
output_file: results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_api_run_1.md
inspection_file: results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_api_run_1_inspection.md
readiness_decision: needs_revision_before_3run
