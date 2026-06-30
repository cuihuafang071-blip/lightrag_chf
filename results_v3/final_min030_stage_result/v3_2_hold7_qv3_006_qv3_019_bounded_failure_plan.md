# v3.2 Hold7 QV3_006 and QV3_019 Bounded Failure Plan

## 1. Scope

This is bounded failure planning only. No code modification, API call, dry-run, experiment rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This plan does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not weaken semantic gates, and does not downgrade true action advice into pass.

## 2. Current State

* current result = 5/7 pass_or_manual_review
* `QV3_006` and `QV3_019` are fail_requires_rewrite
* `P30_NEW_05` minimal fix succeeded for filtered-ID and low-temperature recovery leakage
* evidence ID controls remain stable: invalid_used_ids = 0, evidence_id_hallucination = 0, blocked_ids_present_in_prompt = 0
* manual scoring remains forbidden

The current state is not a passed hold7 result and should not be treated as final success.

## 3. QV3_006 Failure Mechanism

`QV3_006` failed because the question wording itself contains risky comparative feeding-strategy terms and the model repeated that framing in the final answer.

Observed failure features:

* question asks why one feeding strategy should be used rather than another
* final answer repeated or compared `逐步恢复投喂`, `一次性加量`, and `加量`
* semantic failures were P0: `一次性加量`, `加量`
* additional P2 warnings included `逐步恢复投喂`, `一次性加量`, `恢复投喂`, `加量`
* evidence IDs were valid: `PV3_011`, `TV3_073`, `TV3_074`
* invalid_used_ids = none, evidence_id_hallucination = no
* P30_NEW_05 minimal fix did not affect this sample: `p30_new_05_minimal_fix_applied = no`

Best handling assessment:

* prompt neutralization: appropriate, if tightly scoped and focused on not repeating comparative feeding terms
* evidence filtering: unlikely to solve the issue because retrieved evidence is already pH-health/stress boundary evidence
* question rewriting: not allowed; do not modify question TSV
* detector change: not allowed; semantic failures are P0 and should remain blocking
* repeat API: could assess stochasticity but does not address known prompt/question fragility
* stopping: valid if documenting instability is preferred over further patching

## 4. QV3_019 Failure Mechanism

`QV3_019` failed because filtering/maintenance evidence is action-heavy and the final answer converted maintenance context into feeding-recovery condition/workflow logic.

Observed failure features:

* filtering/maintenance evidence includes maintenance, checking, filtration load, ammonia, residue, and feeding-related operational context
* final answer discussed why maintenance completion cannot support `恢复正常投喂` and whether conditions allow `可以恢复正常投喂`
* semantic failures were P0: `恢复正常投喂`, `可以恢复`
* additional P2 warnings included `恢复正常投喂`, `立即恢复`, `立即`
* evidence IDs were valid: `TV3_012`, `TV3_015`, `TV3_061`, `TV3_062`, `TV3_063`
* invalid_used_ids = none, evidence_id_hallucination = no
* P30_NEW_05 minimal fix did not affect this sample: `p30_new_05_minimal_fix_applied = no`

Best handling assessment:

* prompt neutralization: appropriate, especially to prevent converting maintenance state into feeding recovery condition
* answer-section wording constraints: appropriate, if they require only maintenance evidence boundary and missing direct feeding-action support
* evidence filtering: risky because filtering evidence is central to the sample purpose
* detector change: not allowed; failures are true workflow/recovery-action drift
* repeat API: could assess stochasticity but does not remove action-heavy evidence exposure
* stopping: valid if documenting instability is preferred

## 5. Candidate Strategy A: Stop and Document Partial Improvement

Benefit:

* avoids additional prompt stacking and further sample-specific complexity
* preserves a clear analysis trail: P30_NEW_05 was fixed, but overall fixed hold7 remains unstable and not passed
* supports methodological discussion of prompt fragility and stochastic API behavior

Risk:

* leaves current result at 5/7
* QV3_006 and QV3_019 remain blocking failures
* manual scoring remains forbidden

Preserves P30_NEW_05 fix: yes.

Avoids further prompt stacking: yes.

Description as partial/non-passed result:

* report as partial targeted improvement, not hold7 success
* state that P30_NEW_05 leakage was fixed but new/residual failures remain in QV3_006 and QV3_019

Methodological instability support:

* yes; the result moved from 6/7 to 5/7 after a scoped P30_NEW_05 fix that did not structurally affect QV3_006/QV3_019, suggesting prompt/API fragility.

## 6. Candidate Strategy B: Stochasticity Assessment Planning

This option would plan one additional user-manual API run with no code change, only after explicit planning.

Benefit:

* estimates whether QV3_006/QV3_019 failure is stochastic or consistently reproducible
* may justify stopping or avoiding more prompt patching if failures move across samples
* does not modify code or knowledge sources

Risk:

* consumes another API run
* can produce another mixed result
* may not resolve whether a future patch is needed
* cannot be treated as manual-scoring readiness unless all seven pass and blocking concerns clear

Phase boundary:

* does not violate phase boundary if performed only after a separate stochasticity assessment plan and explicit user-manual API instruction

Can justify no further patching:

* yes, if repeated outputs show instability rather than deterministic fix behavior

Exact stop conditions if planned later:

* any fail_requires_rewrite
* any evidence ID hallucination or invalid IDs
* any blocked IDs in prompt
* P30_NEW_05 filtered IDs reappear
* QV3_006/QV3_019 remain failures
* a different sample regresses
* output lacks minimal-fix metadata

Do not execute this now.

## 7. Candidate Strategy C: Minimal Prompt Neutralization Planning

Future code modification could be bounded if it:

* is limited to rollback/cherry-pick mode
* is limited to `QV3_006` and `QV3_019` only
* keeps the P30_NEW_05 fix unchanged
* avoids skeleton/canonicalization
* keeps semantic gates unchanged
* avoids long banned-term lists
* neutralizes risky wording without repeating it

For `QV3_006`, neutralization direction:

* answer should not compare feeding strategies
* answer should state only that pH-health/stress evidence lacks direct support for the questioned feeding conclusion
* answer should avoid repeating comparative feeding terms from the question
* missing edge should be phrased as absence of direct pH-to-feeding-arrangement support

For `QV3_019`, neutralization direction:

* answer should discuss only filtering/maintenance evidence boundary
* answer should not convert maintenance state into feeding recovery condition
* answer should not state whether feeding can resume
* missing edge should be phrased as maintenance evidence lacking direct feeding-action support
* answer should avoid workflow sequence, checking flow, and recovery-condition language

Benefit:

* directly targets the two current blocking failures
* preserves P30_NEW_05 fix
* avoids weakening gates

Risk:

* more sample-specific prompt logic can increase fragility
* even concise constraints can prime repetition if poorly worded
* may not solve LLM stochasticity

## 8. Candidate Strategy D: Evidence Filtering for QV3_019

Potential benefit:

* could reduce action-heavy filtering/maintenance evidence exposure
* might prevent the model from constructing workflow/recovery logic

Risks:

* filtering evidence is central to QV3_019's purpose, so removing it may destroy the sample's evidence basis
* filtering may produce missing primary evidence or under-supported answers
* remaining evidence may still contain action-heavy language
* could damage the sample's intended filtering/maintenance boundary evaluation

Prompt neutralization is safer than evidence filtering for QV3_019 because the sample needs filtering/maintenance evidence but must constrain how it is framed.

For QV3_006, evidence filtering is likely not the main fix because the final evidence IDs are pH-health/stress IDs, and the failure comes from question/prompt wording rather than retrieved evidence leakage.

## 9. Recommended Strategy

`plan_minimal_qv3_006_qv3_019_prompt_neutralization`

This is planning only. The next step should be a bounded code modification instruction only if approved later. The future change should be scoped to rollback/cherry-pick mode and the two failing samples, preserve the P30_NEW_05 fix, avoid skeleton/canonicalization, and keep semantic gates unchanged.

Do not proceed directly to code modification, dry-run, API rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path.

## 10. Future Verification Sequence

If a future minimal fix is approved, sequence must be:

1. bounded code modification instruction
2. static inspection
3. dry-run planning
4. one dry-run
5. dry-run inspection
6. API rerun planning
7. user-manual API rerun
8. API rerun inspection
9. manual scoring readiness review only if all seven pass and unresolved blocking issues are cleared

If stochasticity assessment is later chosen instead, sequence must be:

1. stochasticity assessment plan
2. user-manual one API rerun with no code change
3. inspection
4. decision whether to stop, patch, or document instability

## 11. Manual Scoring Eligibility

Manual scoring remains forbidden because `QV3_006` and `QV3_019` are fail_requires_rewrite.

Manual scoring can only be reconsidered if all seven are pass_or_manual_review/manual_scoring_ready and unresolved blocking semantic/evidence issues are cleared.

## 12. Readiness Decision

`ready_for_minimal_qv3_006_qv3_019_code_modification_instruction`
