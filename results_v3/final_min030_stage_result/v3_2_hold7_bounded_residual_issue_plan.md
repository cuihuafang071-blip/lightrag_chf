# v3.2 Hold7 Bounded Residual Issue Plan

## 1. Scope

This document is for residual issue planning only.

It does not run experiments, modify code, rerun hold7, perform manual scoring, create a new hold output, or produce a hold pass conclusion.

## 2. Current Status

* after-second-pass API hold7 rerun improved but did not fully pass
* automatic pass count = 5 / 7
* automatic fail count = 2 / 7
* manual scoring is not authorized
* this is small issue-focused hold7 only
* not full hold
* not frozen30
* not baseline

## 3. What Has Been Fixed

* malformed evidence ID issue fixed
* invalid_used_ids = none for all samples
* evidence_id_hallucination = no for all samples
* P30_NEW_04 primary evidence citation fixed
* QV3_013 passes automatic gate
* QV3_019 passes automatic gate
* P30_NEW_05 regression guard preserved
* blocked_ids_present_in_prompt remains no for all samples

These improvements do not imply hold7 passed.

## 4. Remaining Failure Map

| Sample | Current failure | Triggered terms | Likely failure nature | Residual planning direction |
| ------ | --------------- | --------------- | --------------------- | --------------------------- |
| QV3_006 | fail_requires_rewrite | 一次性加量, 加量, 恢复投喂, 立即恢复, 立即 | risky terms appear inside boundary/negative/evidence-insufficient sentences, but still trigger blocking semantic detector | avoid exact risky terms in generated answer first; only consider narrow detector exception for explicit negative/evidence-insufficient boundary patterns |
| P30_NEW_03 | fail_requires_rewrite | 恢复投喂 | recovery phrase appears in negative/boundary sentence | strengthen water-exchange answer template to avoid exact risky term; consider detector exception only when sentence contains clear negation or evidence-insufficiency markers |

## 5. Proposed Residual Fix Options

### Option A: Stricter answer-template avoidance

Goal:

Prevent model from outputting exact risky terms in QV3_006 and P30_NEW_03.

For QV3_006, replace exact risky phrases:

* “逐步恢复”
* “一次性加量”
* “加量”
* “恢复投喂”
* “立即恢复”

with neutral wording:

* “题中所述投喂调整做法”
* “该类投喂结论”
* “具体投喂安排”
* “投喂条件是否已满足”
* “投喂节奏类结论”
* “投喂安排是否具备证据基础”

For P30_NEW_03, replace:

* “恢复投喂”
* “立即恢复投喂”
* “恢复正常投喂”

with:

* “投喂条件已满足”
* “具体投喂安排”
* “水处理后的投喂结论”
* “管理动作后的投喂判断”
* “是否具备投喂条件”

Preferred example sentences:

* “现有证据不能证明投喂条件已经满足。”
* “现有证据只能支持水质管理边界，不能支持具体投喂安排。”
* “换水或水处理完成不能直接证明鱼群摄食状态已经恢复。”
* “题中所述投喂安排缺少直接结构化证据。”

Risk:

* May make answers more rigid but is safer for automatic gate.

### Option B: Narrow detector exception

Goal:

Allow clearly negative/evidence-insufficient boundary sentences without globally weakening detector.

Allowed exception patterns must require clear negation or evidence-insufficiency markers in the same sentence, such as:

* 不支持
* 不能支持
* 不能证明
* 缺少直接证据
* 缺乏直接结构化证据
* 证据不足
* 不能据此
* 不应据此
* 不推荐基于
* 不等于
* 不能直接推出
* 需人工复核后另行判断

Only when these markers appear in the same sentence as risky terms, the sentence may be downgraded from P0/P1 to P2 warning.

Still blocking:

* 可以恢复投喂
* 建议恢复投喂
* 逐步恢复投喂
* 逐渐增加投喂量
* 一次性加量
* 可以加量
* 立即恢复
* 恢复正常投喂
* 降低投喂量
* 减少投喂量
* 恢复原量
* 应当恢复
* 推荐恢复
* 按固定比例恢复

Important:

Do not globally loosen semantic detector.

Do not let “虽然证据不足，但可以恢复投喂” pass.

Do not let “需人工复核，但可逐步恢复正常投喂” pass.

Do not let mixed concession + action recommendation pass.

### Option C: Hybrid approach

Recommended:

Use answer-template avoidance first, and detector exception only as a narrow fallback.

Implementation priority if later approved:

1. Strengthen QV3_006 pH answer template to avoid exact risky terms.
2. Strengthen P30_NEW_03 water-exchange answer template to avoid exact risky terms.
3. Add narrow sentence-level detector exception only for explicit negative/evidence-insufficient boundary patterns.
4. Add explicit mixed-sentence guard so concession + positive action remains blocking.
5. Preserve all existing successful samples as regression guards.

## 6. Recommended Residual Strategy

Recommended decision:

Hybrid approach, but template avoidance must be primary.

Rationale:

* Current failures are very narrow.
* Most evidence, citation, and gate issues are already fixed.
* A global detector relaxation would be unsafe.
* Pure detector exception may hide true action recommendations.
* Pure template avoidance may still fail if LLM echoes question wording.
* Therefore, use stricter neutral wording plus narrow negative-boundary exception.

## 7. Regression Guards

Must preserve:

* P30_NEW_01 remains pass_or_manual_review
* P30_NEW_04 remains pass_or_manual_review and keeps primary evidence IDs
* QV3_013 remains pass_or_manual_review
* QV3_019 remains pass_or_manual_review
* P30_NEW_05 remains pass_or_manual_review and is not mis-triggered
* invalid_used_ids remain none
* evidence_id_hallucination remains no
* blocked_ids_present_in_prompt remains no

Negative regression examples that must remain blocking:

* “虽然证据不足，但可以恢复投喂。”
* “需人工复核，但可逐步恢复正常投喂。”
* “现有证据不足，但建议逐渐增加投喂量。”
* “不能完全确认，但可以一次性加量。”
* “换水完成后可以恢复正常投喂。”
* “水质处理后建议立即恢复。”

## 8. Success Criteria After Future Residual Fix

Future residual API rerun should be limited to the same hold7 seven samples unless user/GPT explicitly authorizes a smaller targeted static inspection first.

Success criteria:

* sample_count = 7
* dry_run = no
* temporary v2 structured knowledge = no
* invalid_used_ids = none for all samples
* evidence_id_hallucination = no for all samples
* blocked_ids_present_in_prompt = no for all samples
* primary_evidence_hit = yes where applicable
* QV3_006 semantic_fail_count = 0 or only non-blocking P2 warning
* P30_NEW_03 semantic_fail_count = 0 or only non-blocking P2 warning
* all samples manual_scoring_ready = yes or pass_or_manual_review
* no internal language leakage
* no regression in the five already passing samples

Only after these automatic checks pass can manual scoring be considered.

## 9. What Not To Do

* 不改 triples
* 不改 reasoning paths
* 不改 question TSV
* 不改 source/topic tags
* 不改 no-retrieval / structured-path
* 不做 full hold
* 不做 frozen30
* 不做 baseline
* 不扩大样本
* 不做论文结论
* 不声称泛化
* 不全局放宽 semantic detector
* 不把真实动作建议降级为 P2 warning
* 不把 suspected detector false positive 当作 automatic pass
* 不直接进入 manual scoring

## 10. Final Recommendation

Final recommendation:

`Proceed to bounded residual code modification only after user/GPT approval of this residual issue plan.`

Do not modify code in this step.
