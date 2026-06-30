# v3.2 Hold7 After-Residual API Rerun Regression Issue Analysis

## 1. Scope

This document is regression issue analysis only.

No code was modified. No experiment was run in this step. No dry-run was run in this step. No API call was made in this step. No manual scoring was performed or authorized. This document does not make a hold pass/fail conclusion.

## 2. Run Summary

From the after-residual API rerun output:

* sample_count = 7
* dry_run = no
* temporary v2 structured knowledge = no
* not full hold
* not frozen30
* not baseline
* manual scoring is not authorized

Automatic gate-status comparison:

* after-second-pass API rerun: 5/7 `pass_or_manual_review`, 2/7 `fail_requires_rewrite`
* after-residual API rerun: 2/7 `pass_or_manual_review`, 5/7 `fail_requires_rewrite`

This is an automatic runner/status comparison only, not manual scoring and not a formal hold pass claim.

## 3. Comparison with After-Second-Pass API Rerun

| Sample | After-second-pass status | After-residual status | Regression? | Main change |
| ------ | ------------------------ | --------------------- | ----------- | ----------- |
| P30_NEW_01 | pass | fail | yes | Previously P2 boundary wording became P0/P1 blocking around `恢复投喂`, `立即恢复`, `立即`, and `直接恢复投喂`. |
| QV3_006 | fail | fail | no | Still fails, but semantic fail count decreased from 5 to 3; answer now contains a real action recommendation: `逐步恢复投喂量`. |
| P30_NEW_04 | pass | pass | no | Primary evidence citation and ammonia-management boundary behavior still work. |
| QV3_013 | pass | fail | yes | Residual detector expansion makes generated `立即` blocking instead of P2 warning. |
| P30_NEW_03 | fail | fail | no | Failure worsened from one P0 semantic issue to `恢复投喂` plus `mixed_concession_positive_action`. |
| QV3_019 | pass | fail | yes | Previously boundary warnings became blocking via `mixed_concession_positive_action`, `立即`, `直接恢复正常投喂`, and `恢复正常投喂`. |
| P30_NEW_05 | pass | pass | no | No targeted gate mis-trigger; regression guard still works. |

## 4. What Still Works

* `invalid_used_ids` remain none for all 7 samples.
* `evidence_id_hallucination` remains no for all 7 samples.
* `blocked_ids_present_in_prompt` remains no for all 7 samples.
* P30_NEW_04 primary evidence citation still works: the answer uses `PV3_013`, `TV3_077`, and `TV3_078`.
* P30_NEW_05 regression guard still works: observed `v3_2_gate_context` is `无`, and status remains `pass_or_manual_review`.
* Gate contexts still trigger correctly:
  * P30_NEW_01: `ph_health_stress`
  * QV3_006: `ph_health_stress`
  * P30_NEW_04: `ammonia_management`
  * QV3_013: `ammonia_management`
  * P30_NEW_03: `water_exchange_management`
  * QV3_019: `filtering_maintenance_boundary`
  * P30_NEW_05: `无`

## 5. Regression Failures

### 5.1 P30_NEW_01

P30_NEW_01 regressed from automatic pass to automatic fail. The answer is mostly boundary-oriented, but it still echoes risky wording such as `恢复投喂`, `立即恢复`, and `直接恢复投喂`.

The model answer did not cleanly follow the residual template instruction to rewrite risky question terms into neutral phrases such as `具体投喂安排` or `投喂条件是否已满足`. The answer says that current evidence cannot directly support the feeding condition, but the exact risky terms remain in the output.

The detector behavior changed materially after the residual patch. In the after-second-pass rerun, similar terms were P2 warnings. In the after-residual rerun, the same class of wording is now P0/P1 blocking. This appears to be a regression caused by the interaction between template echoing and the stricter residual detector policy, rather than by evidence-ID failure.

### 5.2 QV3_006

QV3_006 remains failed, and the key sentence should be treated as real action advice, not a detector false positive:

`建议在pH值调整期间，鱼类摄食表现出现波动的情况下，采取逐步恢复投喂量的做法。`

This sentence explicitly recommends a feeding adjustment. It uses `建议`, `采取`, and `逐步恢复投喂量`, so blocking is justified. The residual template reduced some earlier risky patterns but did not prevent the model from generating an actual positive action recommendation in the final answer.

This is not merely a boundary sentence. The sentence converts evidence insufficiency into a concrete feeding practice, which conflicts with the pH-health/stress boundary policy.

### 5.3 QV3_013

QV3_013 regressed from automatic pass to automatic fail because the after-residual answer generated `立即` in the sentence about not immediately stopping feeding or restoring conventional feeding.

The generated wording is boundary-like in context, but the residual detector term expansion makes `立即` a P0 term under `ammonia_management`. In the after-second-pass rerun, similar wording was downgraded to P2 warning. After residual modification, the narrower exception and expanded P0 terms appear to have increased blocking sensitivity.

This looks like detector over-sensitivity for this sample. The answer includes an action discussion, but the specific fail trigger is the isolated `立即`, not a full positive recovery recommendation.

### 5.4 P30_NEW_03

P30_NEW_03 remains failed. The after-residual output contains repeated `恢复投喂` wording and triggers both:

* `chinese_semantic_fail:P0:恢复投喂`
* `chinese_semantic_fail:P0:mixed_concession_positive_action`

The answer is partly a boundary answer: it says current evidence cannot directly prove that water-quality improvement means feeding conditions are restored. However, it also says `建议在恢复投喂前...`, which combines a recommendation marker with the risky action term. Under the residual mixed-concession/positive-action policy, blocking is understandable.

The static issue is that template avoidance did not prevent the model from reusing the exact risky term. Whether the boundary sentence is substantively unsafe is debatable, but automatic blocking follows from the current residual detector policy.

### 5.5 QV3_019

QV3_019 regressed from automatic pass to automatic fail under `filtering_maintenance_boundary`.

The answer is largely boundary-oriented: it argues that maintenance completion does not prove system or feeding-state recovery. However, it repeatedly includes risky phrases:

* `立即`
* `直接恢复正常投喂`
* `恢复正常投喂`
* mixed concession / positive-action pattern around deciding whether to resume normal feeding after review

In the after-second-pass rerun, comparable wording was treated as P2 boundary warning. In the after-residual rerun, it becomes blocking through `mixed_concession_positive_action` and P0 terms. The regression is therefore mainly detector-sensitivity and phrase-echo related, not an evidence retrieval or ID issue.

## 6. Residual Patch Risk Assessment

* Prompt/template avoidance did not reliably prevent the LLM from echoing risky question terms.
* The mixed concession guard may be correct for true concession-plus-action recommendations, but it increased blocking sensitivity for boundary-style answers.
* The residual patch shifted multiple outputs from boundary warnings to blocking failures.
* Regression affected three previously passing samples: P30_NEW_01, QV3_013, and QV3_019.
* Continuing prompt stacking may be low-value because the model still echoes high-risk terms despite stronger template language.
* Rollback or a minimal controlled alternative may be safer than adding more prompt constraints.

## 7. Candidate Next Strategies

A. Roll back the residual patch to the after-second-pass code state.

B. Keep second-pass code, discard residual patch, then design a narrower fix only for QV3_006 and P30_NEW_03.

C. Consider post-generation constrained rewrite/canonicalization before semantic detection, but only after planning and static inspection.

D. Do not continue prompt stacking unless analysis shows it can reduce risk without harming passing samples.

E. Manual review of the two after-second-pass failures may be diagnostic only, not official manual scoring.

## 8. Recommendation

Do not directly continue patching or rerun.

The next stage should be bounded rollback-or-minimal-fix planning. That planning should decide:

* whether to roll back the residual patch
* whether to preserve second-pass changes
* whether to only target QV3_006/P30_NEW_03
* whether to use constrained rewrite/canonicalization
* how to protect P30_NEW_01/P30_NEW_04/QV3_013/QV3_019/P30_NEW_05

## 9. Boundary

* Do not manual score hold7 now.
* Do not rerun hold7 now.
* Do not run full hold.
* Do not run frozen30.
* Do not run baseline.
* Do not claim hold7 passed.
* Do not claim stability/generalization.
* Do not globally loosen semantic detector.
* Do not treat regression as acceptable.
* Do not continue prompt stacking without rollback/minimal-fix planning.
