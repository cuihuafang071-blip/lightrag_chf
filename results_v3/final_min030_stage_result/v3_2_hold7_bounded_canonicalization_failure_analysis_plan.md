# v3.2 Hold7 Bounded Canonicalization Failure Analysis Plan

## 1. Scope

This is failure analysis planning only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, or baseline was run.

This plan does not treat the failed API rerun as progress, does not recommend direct rerun, and does not recommend manual scoring, full hold, frozen30, or baseline.

## 2. Current Failure State

Current bounded canonicalization API rerun state:

* 0/7 `pass_or_manual_review`
* 0/7 `manual_scoring_ready`
* 7/7 `fail_requires_rewrite`
* `canonicalization_enabled = yes` for all samples
* `rewrite_attempted = no` for all samples
* Category B conversion was not exercised
* evidence ID controls remained stable
* this is worse than after-second-pass 5/7 and bounded rollback 2/7

The failure is therefore semantic/action-boundary dominant, not evidence-ID dominant.

## 3. Core Questions for Failure Analysis

The next analysis must answer:

1. Why did canonicalization not attempt any rewrite despite being enabled?
2. Why did all seven samples fall into Category C or D rather than A/B?
3. Is Category C classification too broad, or are the generated answers genuinely unsafe?
4. Did prompt wording continue to induce action-oriented answers despite neutralization instructions?
5. Did the prompt structure itself preserve risky action terms too strongly?
6. Is post-generation canonicalization insufficient because the model produces full action-management clauses rather than simple risky-term echoes?
7. Is detector/category logic over-conservative for prohibition/boundary wording, especially P30_NEW_04?
8. Why did QV3_013 and P30_NEW_03 regress from previous pass states?
9. Why did P30_NEW_05 regression guard fail again?
10. Should the next direction be:

* prompt/source question reframing within runner only,
* answer template hard canonicalization before generation,
* stricter answer skeleton with constrained slots,
* detector/category adjustment,
* rollback canonicalization,
* or stop and preserve after-second-pass as best current state?

## 4. Required Sample-Level Analysis Plan

For the next analysis, inspect the original answer, semantic risks, category decision, hard-stop reason, prompt context, and evidence/audit fields for each sample.

### P30_NEW_01

Inspect whether failure is true positive action advice or detector over-trigger on negated recovery wording.

Key checks:

* whether wording such as `可以恢复投喂`, `立即恢复`, or `恢复投喂` is used as a live action condition.
* whether the answer could have been safely boundary-rewritten or whether it contains a full action-management clause.
* whether the prompt/question wording pushes the model to repeat recovery terms.

### QV3_006

Inspect whether it is still a real action-advice case. It must not be downgraded into pass if it recommends gradual recovery.

Key checks:

* whether `逐步恢复投喂`, `一次性加量`, or `加量` are discussed as actual strategy choices.
* whether Category C blocking is correctly protecting against action advice.
* whether any future fix would risk washing a real feeding recommendation into pass.

### P30_NEW_04

Inspect whether `automatic_control` hard stop is caused by true automatic-control wording or by boundary/prohibition wording such as `停止自动建议`.

Key checks:

* whether `自动建议` is a prohibited automation instruction or a boundary label.
* whether `需要立即检测水质` and `采取措施控制投喂负荷` constitute real unsafe action wording.
* whether P30_NEW_04 can be recovered through prompt/skeleton wording without weakening automatic-control hard stops.
* whether primary evidence `PV3_013` / `TV3_077` / `TV3_078` remains preserved.

### QV3_013

Inspect why previous pass regressed. Determine whether action terms such as observation, reduction, gradual adjustment, normal feeding, or feed-load control are generated as advice rather than boundary explanation.

Key checks:

* whether `适度减少投喂量`, `逐步调整投喂量`, or `正常投喂条件` are action recommendations.
* whether prompt structure encouraged a “谨慎建议” section that became operational.
* whether a stricter answer skeleton would prevent the drift.

### P30_NEW_03

Inspect water-exchange/recovery language and determine whether it is actual action advice or boundary wording.

Key checks:

* whether `建议先观察`, `立即恢复投喂`, or water-treatment-to-feeding wording becomes action advice.
* whether recovery terms appear only to deny evidence sufficiency or as operational guidance.
* whether the previous pass state used a more neutral boundary formulation that can be recovered by template constraints.

### QV3_019

Inspect whether `production_workflow` and mixed concession/action blocking are justified.

Key checks:

* whether maintenance inspection, filter-state checks, cleaning frequency, and step-like wording constitute production workflow.
* whether `才能考虑恢复正常投喂` creates mixed concession/action advice.
* whether blocking should remain hard or whether only prohibition/boundary wording is being overblocked.

### P30_NEW_05

Inspect whether conflict/evidence-boundary answer drifted into action-management advice and why it cited no evidence IDs despite `primary_evidence_hit = yes`.

Key checks:

* whether `降低投喂量`, `检查残饵和过滤系统`, `直接降低投喂量`, and strategy wording are action-management drift.
* why the final answer had no answer-used evidence IDs while primary evidence hit was reported yes.
* whether evidence-ID citation requirements need a bounded prompt/skeleton correction rather than post-generation canonicalization.

## 5. Comparison Baselines for Analysis

The next analysis should compare against:

* after-second-pass 5/7 as the best recent state
* after-residual 2/7 regression
* bounded rollback 2/7
* current canonicalization 0/7

Do not treat current result as progress.

## 6. Candidate Decision Paths

Possible decisions after failure analysis:

A. Stop canonicalization path and rollback to after-second-pass-compatible state.

B. Keep evidence ID / primary evidence / anti-malformed-ID fixes, but remove or disable current canonicalization.

C. Replace post-generation canonicalization with pre-generation constrained answer skeleton.

D. Add sample-type-specific answer templates within runner, without modifying knowledge source or question TSV.

E. Plan a minimal detector/category correction only if inspection proves overblocking, especially for P30_NEW_04 boundary/prohibition wording.

F. Do not proceed if proposed fix would loosen safety gates or wash true action advice into pass.

## 7. Required Readiness Decision

`ready_for_bounded_failure_analysis`

The next task should be bounded failure analysis only, not code modification.
