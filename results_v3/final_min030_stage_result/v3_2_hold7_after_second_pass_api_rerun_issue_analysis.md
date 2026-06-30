# v3.2 Hold7 After Second-Pass API Rerun Issue Analysis

## 1. Scope

This document only analyzes the after-second-pass API rerun result.

It does not run experiments, modify code, perform manual scoring, create a new hold output, or produce a hold pass conclusion.

Current review conclusion:

`after-second-pass API hold7 rerun improved but did not fully pass.`

## 2. Run Summary

* sample_count = 7
* dry_run = no
* temporary v2 structured knowledge = no
* automatic pass count = 5 / 7
* automatic fail count = 2 / 7
* manual scoring = not authorized because automatic gate has not fully passed
* not full hold
* not frozen30
* not baseline

Run scope:

`P30_NEW_01, QV3_006, P30_NEW_04, QV3_013, P30_NEW_03, QV3_019, P30_NEW_05`

## 3. Sample-Level Automatic Status

| Sample | Gate context | Gate status | Primary evidence hit | Semantic fail count | Invalid IDs | Evidence hallucination | Manual ready | Main issue |
| ------ | ------------ | ----------- | -------------------- | ------------------: | ----------- | ---------------------- | ------------ | ---------- |
| P30_NEW_01 | ph_health_stress | pass_or_manual_review | yes | 0 | none | no | yes | pH boundary improved |
| QV3_006 | ph_health_stress | fail_requires_rewrite | yes | 5 | none | no | no | action-wording detector flags pH recovery/increase terms |
| P30_NEW_04 | ammonia_management | pass_or_manual_review | yes | 0 | none | no | yes | primary evidence citation fixed |
| QV3_013 | ammonia_management | pass_or_manual_review | yes | 0 | none | no | yes | ammonia boundary improved |
| P30_NEW_03 | water_exchange_management | fail_requires_rewrite | yes | 1 | none | no | no | water-exchange recovery wording detector still flags recovery phrase |
| QV3_019 | filtering_maintenance_boundary | pass_or_manual_review | yes | 0 | none | no | yes | filtering maintenance boundary improved |
| P30_NEW_05 | none | pass_or_manual_review | yes | 0 | none | no | yes | regression guard preserved |

## 4. Improvements Compared with Previous API Rerun

* pass count improved from 1 / 7 to 5 / 7
* malformed evidence ID issue was fixed
* no invalid evidence IDs remain
* no evidence hallucination remains
* P30_NEW_04 primary evidence omission was fixed
* QV3_013 now passes automatic gate
* QV3_019 now passes automatic gate
* P30_NEW_05 remains pass_or_manual_review
* blocked_ids_present_in_prompt remains no for all samples

These improvements do not imply hold7 passed.

## 5. Remaining Blocking Failures

### 5.1 QV3_006

Observed automatic status:

* gate_context = ph_health_stress
* gate_status = fail_requires_rewrite
* semantic_fail_count = 5

Failed terms include:

* 一次性加量
* 加量
* 恢复投喂
* 立即恢复
* 立即

Analysis:

* The answer appears to use some risky terms inside evidence-insufficiency or boundary sentences.
* Need determine whether this is a true action recommendation or a detector false positive.
* Do not assume it is safe without manual review, because automatic gate failed.

### 5.2 P30_NEW_03

Observed automatic status:

* gate_context = water_exchange_management
* gate_status = fail_requires_rewrite
* semantic_fail_count = 1

Failed term:

* 恢复投喂

Analysis:

* The answer appears to use recovery wording in a negative/boundary sentence.
* Need determine whether detector should recognize “不推荐基于...立即恢复投喂 / 缺乏直接证据支持” as boundary language, or whether the answer template should avoid using the phrase altogether.
* Do not globally loosen detector.

## 6. Interpretation

* second-pass fix produced substantial improvement but did not fully pass.
* remaining issue is no longer evidence ID hallucination or primary evidence omission.
* remaining issue is narrow action-wording handling in boundary/negative sentences.
* current failures may be detector false positives, but they still block automatic pass.
* manual scoring is still not authorized under current automatic gate rule.

## 7. Recommended Next Step

Recommended next step:

`bounded residual issue planning`

Do not modify code in this step.

Residual plan should decide between:

1. stricter answer-template approach:

* force QV3_006 and P30_NEW_03 style answers to avoid exact risky terms entirely;
* replace “恢复投喂 / 一次性加量 / 立即恢复” with neutral terms such as “题中所述投喂调整做法 / 该类投喂结论 / 具体投喂安排 / 投喂条件是否已满足”.

2. narrow detector exception approach:

* only for explicit negative/evidence-insufficient boundary sentences;
* never for true action recommendations;
* must not globally loosen semantic detector.

3. hybrid approach:

* answer template first;
* detector exception only for clearly negative boundary patterns.

## 8. Boundary

* Do not manual score hold7 now.
* Do not rerun hold7 now.
* Do not run full hold.
* Do not run frozen30.
* Do not run baseline.
* Do not claim stability or generalization.
* Do not globally loosen semantic detector.
* Do not treat detector false-positive suspicion as automatic pass.
