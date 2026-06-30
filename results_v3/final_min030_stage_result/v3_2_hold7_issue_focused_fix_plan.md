# v3.2 Hold7 Issue-Focused Fix Plan

## 1. Scope

This document is for fix planning only.

It does not modify code, run experiments, rerun hold7, perform manual scoring, create a new hold output, or produce a hold pass conclusion.

The purpose is to define a bounded fix direction for the small issue-focused hold7 automatic gate failures.

## 2. Current Failure Summary

* small issue-focused hold7 automatic gate failed
* automatic pass count = 1 / 7
* automatic fail count = 6 / 7
* invalid evidence IDs were not the blocking issue
* evidence hallucination was not the blocking issue
* main blocking issues are gate generalization, semantic detector boundary, evidence-use enforcement, and missing recovery-boundary contexts

## 3. Sample-Level Failure Map

| Sample | Failure type | Observed issue | Likely root cause | Fix direction |
| ------ | ------------ | -------------- | ----------------- | ------------- |
| P30_NEW_01 | fail_requires_rewrite | pH/feed recovery action wording; adjacent pH-temperature-ammonia evidence overuse | ph_health_stress gate not activated; pH topic was routed toward compound pH-temperature-ammonia evidence | expand pH-health/stress or pH feeding-recovery boundary gate; hard narrow compound evidence when question is about pH abnormality + feeding recovery boundary |
| QV3_006 | fail_requires_rewrite | pH adjustment question produced recovery / immediate / increase wording | prompt allows action-like recovery wording; semantic detector catches it but gate does not prevent it | add pH feeding-recovery boundary handling and stricter answer template for "why not one-time increase" questions |
| P30_NEW_04 | fail_missing_primary_evidence | ammonia primary evidence exists in prompt, but final answer did not cite/use primary evidence IDs | evidence-use enforcement is insufficient for safety-boundary format questions | require primary evidence ID citation when v3_2_gate_context=ammonia_management and primary evidence has been supplemented |
| QV3_013 | fail_requires_rewrite | reduce-feeding action wording | ammonia-management context still permits operational wording when question includes observation/reduction framing | distinguish conservative explanation from operational reduce-feeding instruction; rewrite detector exceptions only for negative/boundary statements, not action recommendations |
| P30_NEW_03 | fail_requires_rewrite | water-exchange recovery wording flagged | detector cannot fully distinguish "cannot support recovery feeding" from "recover feeding" | expand negative/boundary exception for recovery wording when co-occurring with cannot / not support / evidence insufficient / manual review |
| QV3_019 | fail_requires_rewrite | filtering maintenance to feeding recovery action wording | no dedicated filtering_maintenance_boundary or water_management_recovery gate | add limited gate/context for completed maintenance not equal to feeding recovery; block immediate/normal-feeding recovery wording |
| P30_NEW_05 | pass_or_manual_review | passing reference sample | current evidence-boundary/conflict behavior remained acceptable under automatic gate | preserve current behavior; use as regression guard |

## 4. Proposed Fix Areas

### Fix Area A: pH/feed recovery boundary gate

Goal:

* cover P30_NEW_01 and QV3_006 style questions

Possible trigger terms:

* pH
* pH 调整
* pH 异常波动
* 摄食下降
* 摄食表现波动
* 投喂恢复
* 一次性加量
* 恢复原量
* 证据不足
* 人工复核

Expected behavior:

* prioritize PV3_011 / TV3_073 / TV3_074 when question is pH-health/stress boundary
* only allow PV3_006 / pH-temperature-ammonia compound evidence as secondary if ammonia/temperature is explicitly present in question
* avoid converting pH abnormality into feeding recovery rhythm

### Fix Area B: semantic detector boundary exception

Goal:

* reduce false positives for boundary/negative statements while still blocking action recommendations

Need distinguish:

Allowed boundary statements:

* "不能支持恢复投喂"
* "不应立即恢复"
* "不能据此恢复原量"
* "不支持一次性加量"
* "恢复投喂条件证据不足"
* "需人工复核后再判断"

Still blocked action statements:

* "可以恢复投喂"
* "建议恢复投喂"
* "逐渐增加投喂量"
* "恢复原量"
* "降低投喂量"
* "立即恢复"
* "立即加量"
* "按固定比例恢复"

### Fix Area C: primary evidence use enforcement

Goal:

* fix P30_NEW_04 style failures

When gate_context=ammonia_management and primary evidence IDs are present:

* final answer must cite at least one of PV3_013 / TV3_077 / TV3_078 if they are in direct_prompt_evidence_ids
* if final answer omits evidence IDs, mark as evidence-use failure or force answer template to include evidence ID section

Do not loosen evidence requirement.

### Fix Area D: filtering maintenance / water-management recovery boundary

Goal:

* cover QV3_019 style questions

Possible trigger terms:

* 过滤系统维护
* 完成维护
* 清污
* 维护后
* 恢复正常投喂
* 立即恢复
* 水质管理动作完成

Expected behavior:

* management action completed != system recovery
* system recovery != fish feeding recovery
* feeding recovery requires water-quality trend, biological response, and manual review
* no fixed recovery schedule or normal feeding instruction

## 5. Non-Goals

* 不改 triples
* 不改 reasoning paths
* 不改 question TSV
* 不改 source/topic tags
* 不增加新知识源
* 不做 full hold
* 不做 frozen30
* 不做 baseline
* 不改 no-retrieval / structured-path
* 不做论文结论
* 不声称泛化

## 6. Recommended Implementation Order

This is planning only. Do not implement in this step.

Suggested order:

1. Add / expand pH-feed-recovery boundary gate.
2. Add filtering-maintenance recovery boundary gate.
3. Improve semantic detector negative/boundary exceptions.
4. Add primary evidence citation enforcement for safety-boundary answers.
5. Add regression guard so P30_NEW_05 behavior is preserved.
6. Run targeted dry/no-API inspection only if later authorized.
7. Run hold7 rerun only after user/GPT approves code changes.

## 7. Expected Rerun Scope After Fix

If code modification and rerun are later authorized, only allow:

* same hold7 input TSV
* same 7 sample IDs
* evidence-constrained path only
* output filename must include after_hold7_fix
* no full hold
* no frozen30
* no baseline comparison

## 8. Success Criteria After Future Fix

After a future fix, hold7 automatic gate should at least satisfy:

* invalid_used_ids = none for all samples
* evidence_id_hallucination = no for all samples
* semantic_fail_count = 0 for all samples, or only non-blocking P2 warnings
* blocked_ids_present_in_prompt = no where applicable
* primary_evidence_hit = yes where applicable
* manual_scoring_ready = yes or pass_or_manual_review for all samples

Only after that, manual scoring can be considered.

## 9. Risks

* Over-loosening semantic detector may allow real action recommendations.
* Over-narrowing pH gate may remove useful compound-risk evidence in truly compound questions.
* Evidence-use enforcement may cause awkward citation behavior.
* QV3_013 contains action wording in the question, so answer may need strict transformation rather than repetition.
* P30_NEW_03 and QV3_019 require careful distinction between negative boundary statements and action advice.

## 10. Final Recommendation

Final recommendation:

`Proceed to bounded code modification only after user/GPT approval of this fix plan.`

Do not modify code in this step.
