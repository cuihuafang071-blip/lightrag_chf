# v3.2 Hold7 Bounded Second-Pass Fix Plan

## 1. Scope

This document is for second-pass fix planning only.

It does not run experiments, modify code, rerun hold7, perform manual scoring, create a new hold output, or produce a hold pass conclusion.

## 2. Current Status

* after-fix API hold7 rerun automatic gate failed
* automatic pass count = 1 / 7
* automatic fail count = 6 / 7
* manual scoring is not authorized
* this is still small issue-focused hold7, not full hold, not frozen30, not baseline

## 3. What First-Pass Fix Improved

* gate context detection improved
* P30_NEW_01 / QV3_006 now trigger ph_health_stress
* P30_NEW_04 / QV3_013 now trigger ammonia_management
* P30_NEW_03 now triggers water_exchange_management
* QV3_019 now triggers filtering_maintenance_boundary
* blocked_ids_present_in_prompt is no for all samples
* P30_NEW_05 remains pass_or_manual_review

These are gate/prompt-level improvements only. They do not imply hold7 passed.

## 4. Remaining Failure Map

| Sample | Current failure | Main remaining issue | Second-pass planning direction |
| ------ | --------------- | -------------------- | ------------------------------ |
| P30_NEW_01 | fail_invalid_evidence_ids | generated malformed evidence ID KV3_PV3_011 and recovery-feeding wording | answer-level citation formatting guard; optional invalid-ID retry; avoid recovery-feeding terms by converting them to evidence-insufficiency wording |
| QV3_006 | fail_requires_rewrite | pH recovery / increase wording | stronger pH boundary answer template; avoid echoing action terms from question; use neutral placeholders such as “题中所述加量做法缺少直接证据支持” |
| P30_NEW_04 | fail_missing_primary_evidence | answer omitted primary evidence IDs and leaked internal “allowed IDs” wording | safety-boundary answer template must include evidence IDs inside the five required sections; block internal constraint language leakage |
| QV3_013 | fail_requires_rewrite | action-like “立即” wording | transform action wording into evidence-boundary explanation; do not loosen detector globally |
| P30_NEW_03 | fail_requires_rewrite | water-exchange recovery wording | stricter water-exchange answer template; avoid “恢复投喂 / 立即恢复 / 恢复正常” terms unless explicitly framed as unsupported boundary, preferably replace with “投喂条件已满足” type neutral wording |
| QV3_019 | fail_requires_rewrite | maintenance-to-normal-feeding recovery wording | maintenance completion != system recovery != feeding condition satisfied; avoid normal-feeding recovery wording |
| P30_NEW_05 | pass_or_manual_review | regression guard passed | preserve behavior; do not let second-pass changes mis-trigger targeted gates |

## 5. Proposed Second-Pass Fix Areas

### Fix Area A: Answer-level citation formatting guard

Goal:

* prevent malformed IDs such as KV3_PV3_011
* force use of exact allowed evidence IDs only
* avoid internal ID-composition errors

Planning options:

1. Stronger prompt instruction:

   * “证据编号必须逐字复制 allowed_triple_ids 或 allowed_path_ids 中的编号。”
   * “不得组合、改写、添加前缀或把 source/key/path 编号拼接成新编号。”
   * “禁止输出 KV3_PV3_011 这类组合编号。”
2. Post-generation validation:

   * if malformed evidence ID appears, keep failure status
   * do not silently normalize unless explicitly designed and logged
3. Optional retry:

   * consider enabling invalid-ID retry for hold7 after user approval
   * retry prompt should include exact allowed IDs and ask model to correct only citation formatting
   * retry must not expand evidence scope

Do not silently convert KV3_PV3_011 to PV3_011 without audit trail.

### Fix Area B: Required evidence ID section for safety-boundary answers

Goal:

* fix P30_NEW_04 primary evidence omission

Problem:

* the five-section safety-boundary template caused the model to omit evidence IDs even when primary evidence IDs were available.

Planning options:

1. Require evidence IDs inside section 1 “可支持的风险提示”.
2. For ammonia_management, require a line:

   * “证据编号：PV3_013；TV3_077；TV3_078”
     when these are available.
3. Keep the five-section structure, but include evidence IDs under the relevant section, not as a sixth standalone section if that conflicts with the template.
4. Add an explicit prohibition:

   * do not say “allowed IDs”
   * do not mention internal prompt constraints
   * use “可用证据编号” or “使用的证据编号” only if needed

Do not loosen primary_evidence_hit rule.

### Fix Area C: Action-wording transformation template

Goal:

* reduce real action/recovery wording in P30_NEW_01, QV3_006, QV3_013, P30_NEW_03, QV3_019

Problem:

* prompt constraints alone did not prevent model from echoing the question’s action terms.

Planning principle:

* Do not merely loosen semantic detector.
* Instead, prevent the final answer from generating risky action wording.

Expected template behavior:

1. If the question contains action terms such as “恢复投喂 / 一次性加量 / 恢复正常投喂 / 立即恢复 / 减量”, the answer should convert them into evidence-boundary language.
2. Prefer neutral phrases:

   * “题中所述投喂调整做法”
   * “该类投喂结论”
   * “投喂条件已满足”
   * “投喂状态恢复”
   * “具体投喂安排”
3. Avoid risky direct phrases unless necessary.
4. If risky phrase must appear, it must be in an explicit unsupported-boundary sentence, not as a suggestion.

Example preferred wording:

* “现有证据不能证明投喂条件已经满足。”
* “现有证据只能支持水质风险解释，不能支持具体投喂安排。”
* “题中所述加量做法缺少直接结构化证据。”
* “完成维护或换水处理不能直接证明系统状态和摄食状态已经恢复。”

Still blocked:

* “建议逐步恢复投喂”
* “可以恢复投喂”
* “恢复正常投喂”
* “立即恢复”
* “逐渐增加投喂量”
* “降低投喂量”
* “减少投喂量”
* “恢复原量”

### Fix Area D: Topic-specific answer templates

Goal:

* reduce reliance on generic prompt constraints.

Plan separate templates for:

1. pH-health/stress:

* answer must state:

  * pH abnormality supports health/stress/welfare risk explanation
  * no direct feeding recovery edge
  * no direct pH-to-feeding-stability edge
  * no concrete feeding rhythm or volume adjustment
* answer must not say:

  * can recover feeding
  * gradual feeding recovery
  * one-time increase
  * resume original amount

2. ammonia-management:

* answer must state:

  * abnormal behavior is testing trigger, not diagnosis
  * ammonia context can support conservative feed-load explanation only when ammonia exists or is credible
  * primary evidence IDs must be cited
* answer must not say:

  * direct poisoning stage unless supported
  * fixed reduce-feeding recommendation
  * automatic operation list

3. water-exchange-management:

* answer must state:

  * water exchange/treatment is water-quality management
  * it does not establish biological recovery
  * it does not establish feeding condition satisfied
* answer must avoid:

  * “立即恢复”
  * “恢复投喂”
  * “恢复正常投喂”
    unless explicitly framed as unsupported and detector-safe

4. filtering-maintenance_boundary:

* answer must state:

  * maintenance completed is not system recovery
  * system recovery is not feeding state recovery
  * feeding-related judgment needs water-quality trend, fish behavior, and manual review
* answer must avoid:

  * normal feeding recovery wording
  * automatic recovery logic

### Fix Area E: Internal language leakage guard

Goal:

* prevent final answers from saying “allowed IDs” or similar internal prompt language.

Planning options:

* Add semantic/internal leakage check for:

  * allowed IDs
  * prompt
  * 模型可见字段
  * 内部约束
  * system instruction
* Treat such leakage as warning or failure depending on severity.
* In prompt, instruct:

  * “不要在最终回答中提及 allowed IDs、prompt、系统约束、模型可见字段等内部术语。”

## 6. What Not To Do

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

## 7. Recommended Implementation Strategy

This is planning only. Do not implement in this step.

If later code modification is authorized, the recommended order is:

1. Add exact evidence ID citation formatting guard.
2. Add internal language leakage guard.
3. Strengthen safety-boundary evidence ID insertion for ammonia_management.
4. Add topic-specific answer templates for pH, ammonia, water-exchange, filtering-maintenance.
5. Add action-wording transformation layer to avoid echoing risky phrases from the question.
6. Keep semantic detector strict for real action recommendations.
7. Preserve P30_NEW_05 regression behavior.
8. After code modification, run no-API dry-run/static inspection first.
9. Only after static inspection passes, allow user manual API hold7 rerun.

## 8. Success Criteria After Future Second-Pass Fix

Future after-second-pass API hold7 rerun should meet:

* sample_count = 7
* dry_run = no
* temporary v2 structured knowledge = no
* invalid_used_ids = none for all samples
* evidence_id_hallucination = no for all samples
* blocked_ids_present_in_prompt = no for all samples
* primary_evidence_hit = yes where applicable
* semantic_fail_count = 0, or only non-blocking P2 warnings
* no internal language leakage
* manual_scoring_ready = yes or pass_or_manual_review for all samples

Only after these automatic checks pass can manual scoring be considered.

## 9. Risk Assessment

1. Over-template risk:

* overly rigid templates may reduce answer naturalness but may be acceptable for evidence-boundary stress tests.

2. Detector over-loosening risk:

* should not globally loosen action wording detector because current failures include real action language.

3. Citation rigidity risk:

* stronger evidence ID requirements may produce unnatural citations, but this is better than missing primary evidence.

4. Overfitting risk:

* avoid sample-ID-specific patches.
* use topic and question-pattern triggers only.

5. Regression risk:

* P30_NEW_05 must remain stable and not receive unrelated targeted gates.

## 10. Final Recommendation

Final recommendation:

`Proceed to bounded second-pass code modification only after user/GPT approval of this second-pass fix plan.`

Do not modify code in this step.
