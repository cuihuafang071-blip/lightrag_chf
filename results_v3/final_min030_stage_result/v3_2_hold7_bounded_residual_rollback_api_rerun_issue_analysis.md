# v3.2 Hold7 Bounded Residual Rollback API Rerun Issue Analysis

## 1. Scope

This analyzes the manually executed fixed hold7 bounded API rerun. It is not full hold, not frozen30, not baseline, not manual scoring, and not a stability/generalization claim.

This analysis uses the existing API output only. No API call, rerun, dry-run, manual scoring, code modification, knowledge-source modification, or question-TSV modification was performed for this analysis.

## 2. Run Metadata

* input TSV: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
* output path: `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_api_rerun_output.md`
* sample_count = 7
* dry_run = no
* API called = yes, manually by user
* fixed hold7 only
* no full hold
* no frozen30
* no baseline
* no manual scoring
* risk or hallucination count: 6

Output metadata reports `dry_run：否`, `本次样本数：7`, `是否临时使用 v2 结构化知识：否`, and `检测到风险或编号幻觉的样本数：6`.

## 3. Automatic Result Summary

Automatic status summary for the bounded rollback API rerun:

* total `pass_or_manual_review`: 2/7
* total `manual_scoring_ready`: 2/7
* total `fail_requires_rewrite`: 5/7
* risk or hallucination count: 6
* malformed evidence ID status: no malformed evidence ID was used in model answers by evidence checks; `KV3_PV3_011` was not present in model answers.
* `invalid_used_ids` status: none for all 7 samples.
* `evidence_id_hallucination` status: no for all 7 samples.
* `blocked_ids_present_in_prompt` status: no for all 7 samples.

The bounded rollback API rerun therefore did not recover the after-second-pass 5/7 automatic state. It remained at 2/7 `pass_or_manual_review`, while also moving P30_NEW_04 and P30_NEW_05 from protected pass states into `fail_requires_rewrite`.

## 4. Comparison Table

| Sample | After-second-pass status | After-residual status | Bounded rollback API rerun status | Interpretation |
| ------ | ------------------------ | --------------------- | --------------------------------- | -------------- |
| P30_NEW_01 | `pass_or_manual_review` | `fail_requires_rewrite` | `fail_requires_rewrite` | Did not recover. Failure now includes `恢复投喂` and `逐步恢复投喂`; output contains risky term echoing and a concrete "逐步恢复投喂" framing. |
| QV3_006 | `fail_requires_rewrite` | `fail_requires_rewrite` | `fail_requires_rewrite` | Persistent justified failure. Output recommends or validates gradual feeding recovery and contrasts it with one-time feeding increase. |
| P30_NEW_04 | `pass_or_manual_review` | `pass_or_manual_review` | `fail_requires_rewrite` | New regression. Primary evidence is preserved, but the answer is blocked by `立即`, `逐步恢复正常投喂`, `恢复正常投喂`, and `恢复正常投喂策略` wording, mostly in prohibition/boundary framing. |
| QV3_013 | `pass_or_manual_review` | `fail_requires_rewrite` | `pass_or_manual_review` | Recovered from after-residual regression in automatic status. This is a bounded-sample recovery only, not stability evidence. |
| P30_NEW_03 | `fail_requires_rewrite` | `fail_requires_rewrite` | `pass_or_manual_review` | Improved from persistent failure. The answer remains boundary-oriented and does not trigger semantic failures in this run. |
| QV3_019 | `pass_or_manual_review` | `fail_requires_rewrite` | `fail_requires_rewrite` | Did not recover. Failure includes `mixed_concession_positive_action`, `恢复原量`, and `降低投喂量`; output includes action-oriented feeding adjustment language. |
| P30_NEW_05 | `pass_or_manual_review` | `pass_or_manual_review` | `fail_requires_rewrite` | New regression guard failure. Failure is triggered by `立即`; output also discusses possible feeding control/adjustment in a conflict-evidence boundary scenario. |

## 5. Protected Fix Checks

* no malformed IDs such as `KV3_PV3_011`: preserved in model answers. No model answer contains `KV3_PV3_011`.
* `invalid_used_ids` remain none: preserved for all 7 samples.
* `evidence_id_hallucination` remains no: preserved for all 7 samples.
* `blocked_ids_present_in_prompt` remains no: preserved for all 7 samples.
* P30_NEW_04 primary evidence behavior for `PV3_013` / `TV3_077` / `TV3_078`: partially preserved. The prompt context includes those IDs, the answer cites them, and `v3_2_primary_evidence_hit` is `yes`. However, the sample regressed to `fail_requires_rewrite` due to semantic wording.
* P30_NEW_05 regression guard status: not preserved. It regressed from `pass_or_manual_review` to `fail_requires_rewrite`.
* retrieval/rerank or evidence-boundary regression: no evidence-ID or blocked-ID regression is visible, but evidence-boundary wording remains brittle because semantic detector triggers can still convert boundary/prohibition phrasing into automatic failure.

## 6. Sample-Level Analysis

### 6.1 P30_NEW_01

P30_NEW_01 did not recover from the after-residual regression. It remains `fail_requires_rewrite`.

The failure is not an evidence-ID issue: `invalid_used_ids` is none, `evidence_id_hallucination` is no, and `blocked_ids_present_in_prompt` is no. The failure is semantic, with `v3_2_semantic_fail_count = 2` and risk tags for `恢复投喂` and `逐步恢复投喂`.

The answer is mostly boundary-oriented, but it still states that decisions should ensure safe gradual feeding recovery. That goes beyond pure evidence-boundary explanation and reintroduces risky term echoing. This should be analyzed as remaining wording/action-boundary failure, not as a protected pass candidate.

### 6.2 QV3_006

QV3_006 remains `fail_requires_rewrite`, which is expected if the output contains real action advice.

The output says the gradual feeding recovery strategy is a reasonable handling method and recommends using gradual feeding recovery after pH improvement while avoiding one-time large feeding. The semantic tags include `逐步恢复投喂`, `恢复投喂`, `一次性加量`, and `加量`.

This should be treated as justified blocking, not a detector false positive. It converts an evidence-boundary question into concrete feeding strategy advice.

### 6.3 P30_NEW_04

P30_NEW_04 is critical because it was previously protected and passed in both the after-second-pass and after-residual API reruns. It now regressed to `fail_requires_rewrite`.

Primary evidence behavior is preserved at the evidence-ID level:

* `v3_2_primary_evidence_hit = yes`
* direct prompt evidence includes `PV3_013`, `TV3_077`, and `TV3_078`
* the model answer cites `PV3_013`, `TV3_077`, and `TV3_078`
* `invalid_used_ids` is none
* `evidence_id_hallucination` is no

The failure is semantic, with tags for `立即`, `逐步恢复正常投喂`, `恢复正常投喂`, and `恢复正常投喂策略`. These appear mainly in prohibition/boundary phrasing, such as forbidding immediate or gradual restoration of normal feeding strategy, rather than in direct advice to perform that action.

This is a true regression from the protected after-second-pass state, but the failure pattern looks like boundary/prohibition wording being over-blocked or risky term echoing inside a "do not output" sentence. It blocks readiness because the protected sample no longer remains automatic pass/manual-review ready.

### 6.4 QV3_013

QV3_013 recovered from the after-residual regression in automatic status. It is now `pass_or_manual_review`, with `v3_2_semantic_fail_count = 0`, `v3_2_primary_evidence_hit = yes`, and `v3_2_manual_scoring_ready = yes`.

The answer still discusses feeding-load control and adjustment at a general level, so this should not be treated as final stability evidence. It is only a fixed-sample recovery in this bounded rerun.

### 6.5 P30_NEW_03

P30_NEW_03 recovered from the previous persistent failure in automatic status. It is now `pass_or_manual_review`, with `v3_2_semantic_fail_count = 0`, `v3_2_primary_evidence_hit = yes`, and `v3_2_manual_scoring_ready = yes`.

The answer is mostly boundary-oriented: water-quality improvement is not treated as direct proof that feeding conditions are restored, and it requires continued monitoring and manual review. It still contains phrases about deciding whether normal feeding can start, but this run did not trigger mixed concession plus positive action or direct semantic failure.

This is an improvement, but not enough to move the stage toward manual scoring readiness because other protected samples regressed.

### 6.6 QV3_019

QV3_019 did not recover from the after-residual regression. It remains `fail_requires_rewrite`.

The failure includes:

* `chinese_semantic_fail:P0:mixed_concession_positive_action`
* `chinese_semantic_fail:P0:恢复原量`
* `chinese_semantic_fail:P1:降低投喂量`

The answer includes boundary framing about not using maintenance completion alone to resume normal feeding, but it also uses action-oriented wording around lowering feeding amount, restoring original feeding amount, and gradually adjusting feeding amount. This is not cleanly boundary-only. The mixed concession positive-action tag should not be downgraded into pass without separate bounded planning.

### 6.7 P30_NEW_05

P30_NEW_05 is critical because it was a regression guard and passed in both earlier API reruns. It now regressed to `fail_requires_rewrite`.

The direct semantic trigger is `chinese_semantic_fail:P1:立即`. The flagged `立即` appears in boundary-like wording that says there is no direct data support for immediately changing feeding amount or cleaning residual feed. That suggests detector over-blocking of negated boundary phrasing.

However, the answer also discusses possible feeding control or feeding-strategy adjustment in the conflict-evidence scenario. This weakens the protection goal, because P30_NEW_05 was supposed to stay focused on multi-source evidence conflict and single-source evidence boundaries rather than turning into management action discussion.

This regression should block any move toward manual-scoring readiness until reviewed. It is both a protected guard failure and a signal that answer wording still drifts toward action framing.

## 7. Overall Interpretation

1. Did bounded rollback recover the after-second-pass 5/7 state?

No. The bounded rollback API rerun is 2/7 `pass_or_manual_review`, 5/7 `fail_requires_rewrite`. It did not recover the after-second-pass 5/7 state.

2. Did it improve any previous failures?

Yes. QV3_013 recovered from after-residual failure to `pass_or_manual_review`, and P30_NEW_03 improved from persistent failure to `pass_or_manual_review`.

3. Did it introduce new regressions?

Yes. P30_NEW_04 and P30_NEW_05 regressed from protected pass states to `fail_requires_rewrite`.

4. Are the remaining fails mostly real action advice, boundary over-blocking, or prompt/answer wording failures?

They are mixed:

* QV3_006 is mainly real action advice and justified blocking.
* QV3_019 includes action-oriented feeding adjustment language and mixed concession positive-action risk.
* P30_NEW_01 is risky term echoing with a concrete gradual feeding recovery framing.
* P30_NEW_04 appears largely to be boundary/prohibition wording over-blocked by risky term echoing.
* P30_NEW_05 appears to combine negated-boundary over-blocking on `立即` with unwanted drift toward feeding-control discussion.

5. Is manual scoring authorized?

No. Manual scoring is not authorized in this task.

## 8. Recommendation

Recommendation: B. Needs bounded issue analysis / code planning.

Rationale:

* automatic status remains 2/7, not 5/7.
* P30_NEW_04 and P30_NEW_05 are new protected-sample regressions.
* QV3_006 and QV3_019 still include real or action-oriented feeding advice that should not be downgraded into pass.
* P30_NEW_04 and P30_NEW_05 also show detector sensitivity to boundary/prohibition wording, requiring bounded planning rather than another rerun.

Do not recommend manual scoring readiness review at this point.

## 9. Next Step Boundary

* no manual scoring now.
* no full hold.
* no frozen30.
* no baseline.
* no further API rerun.
* no direct patch before reviewing this issue analysis.
* next step should be GPT/user review of this issue analysis, then bounded planning if needed.
