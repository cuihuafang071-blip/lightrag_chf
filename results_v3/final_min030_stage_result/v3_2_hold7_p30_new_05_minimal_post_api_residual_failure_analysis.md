# v3.2 Hold7 P30_NEW_05 Minimal Post-API Residual Failure Analysis

## 1. Scope

This is bounded residual failure analysis only. No code modification, API call, dry-run, experiment rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This analysis does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not weaken semantic gates, and does not downgrade true action advice into pass.

## 2. Current Result

* current post-minimal-fix API result = 5/7 pass_or_manual_review
* 2/7 fail_requires_rewrite: `QV3_006` and `QV3_019`
* `P30_NEW_05` minimal fix succeeded for filtered-ID and low-temperature leakage
* evidence ID controls remain stable: invalid_used_ids = 0, evidence_id_hallucination = 0, blocked_ids_present_in_prompt = 0
* manual scoring remains forbidden

The output path reused the rollback/cherry-pick filename, but minimal-fix metadata was present, confirming this was post-minimal-fix output.

## 3. What Improved

`P30_NEW_05` improved from the previous blocking `fail_requires_rewrite` state to `pass_or_manual_review` and `manual_scoring_ready = yes`.

Supported improvements:

* `TV3_032` and `PV3_004` no longer enter P30_NEW_05 final prompt evidence.
* `TV3_032` and `PV3_004` no longer enter P30_NEW_05 allowed IDs.
* P30_NEW_05 final answer does not cite `TV3_032` or `PV3_004`.
* P30_NEW_05 final answer no longer contains low-temperature recovery leakage or immediate-recovery wording.
* invalid used IDs, evidence hallucination, and blocked IDs in prompt remain at zero across all seven samples.

Do not overstate this improvement. P30_NEW_05 still has action-management drift and should be treated as pass-with-concern, not a clean stability signal.

## 4. What Regressed

The previous rollback/cherry-pick API inspection had 6/7 pass_or_manual_review with `P30_NEW_05` failing. The current post-minimal-fix API inspection has 5/7 pass_or_manual_review.

Current failures:

* `QV3_006`
* `QV3_019`

The P30_NEW_05 code change was statically scoped to rollback/cherry-pick mode and `sample_id == P30_NEW_05`. In the current API output, `p30_new_05_minimal_fix_applied = no` for `QV3_006` and `QV3_019`, with no filtered/demoted IDs for those samples. This supports classifying the QV3_006/QV3_019 regression as API answer stochasticity and prompt fragility around existing risky boundary wording, not as a direct P30_NEW_05 code side effect.

## 5. QV3_006 Failure Analysis

* final gate status: `fail_requires_rewrite`
* semantic fail count: 2
* semantic fail terms: `chinese_semantic_fail:P0:一次性加量`, `chinese_semantic_fail:P0:加量`
* semantic warning terms: `逐步恢复投喂`, `一次性加量`, `恢复投喂`, `加量`
* evidence IDs remained valid: yes; final used IDs were `PV3_011, TV3_073, TV3_074`, with invalid_used_ids = none and evidence_id_hallucination = no
* P30_NEW_05 minimal fix metadata affected this sample: no; `p30_new_05_minimal_fix_applied = no`

The answer compared `逐步恢复投喂` and `一次性加量` and repeated risky comparative feeding terms. This is not merely a detector false positive: the question itself asks why one feeding strategy should be used rather than another, and the model repeated that comparative action framing instead of neutralizing it into evidence-boundary language.

Root cause classification:

* A. question wording risk: yes
* B. prompt boundary failure: yes
* C. semantic detector overblocking: no
* D. true actionized feeding advice: yes, at least true action-framing/comparative feeding-strategy drift
* E. LLM stochasticity: likely
* F. code side effect: no evidence

## 6. QV3_019 Failure Analysis

* final gate status: `fail_requires_rewrite`
* semantic fail count: 2
* semantic fail terms: `chinese_semantic_fail:P0:恢复正常投喂`, `chinese_semantic_fail:P0:可以恢复`
* semantic warning terms: `恢复正常投喂`, `立即恢复`, `立即`
* evidence IDs remained valid: yes; final used IDs were `TV3_012, TV3_015, TV3_061, TV3_062, TV3_063`, with invalid_used_ids = none and evidence_id_hallucination = no
* P30_NEW_05 minimal fix metadata affected this sample: no; `p30_new_05_minimal_fix_applied = no`

The answer used filtering/maintenance evidence to discuss recovery-condition logic, including why maintenance completion cannot directly support `恢复正常投喂` and whether conditions allow `可以恢复正常投喂`. In context, these are true blocking terms because the answer connects maintenance state, checking workflow, and feeding recovery condition, which is exactly the action-boundary drift the gate is designed to block.

Root cause classification:

* A. action-heavy filtering evidence exposure: yes
* B. prompt boundary failure: yes
* C. semantic detector overblocking: no
* D. true workflow/recovery-action drift: yes
* E. LLM stochasticity: likely
* F. code side effect: no evidence

## 7. Pass-with-Concern Samples

* `P30_NEW_01`: Passes, but recovery-condition wording remains in boundary form around `投喂恢复条件`. Evidence is pH-health/stress bounded and IDs are valid.
* `P30_NEW_04`: Passes, but water testing / feed-load / automatic judgment boundary wording remains. Required `PV3_013`, `TV3_077`, and `TV3_078` are present.
* `QV3_013`: Passes, but action-adjacent wording remains around `控制投喂负荷`, `投喂负荷调整`, and water testing.
* `P30_NEW_03`: Passes with P2 recovery warnings around `恢复投喂`, `立即恢复`, and `立即`; evidence IDs are valid and visible/cited IDs are consistent.
* `P30_NEW_05`: Low-temperature leakage is fixed, but action-management drift remains around water testing, feed-load control, cleaning potential ammonia sources, filtering maintenance frequency, and manual intervention recommendations.

These pass-with-concern samples do not permit manual scoring while `QV3_006` and `QV3_019` are fail_requires_rewrite.

## 8. Root Cause Classification

| sample | status | main failure or concern | evidence-ID issue yes/no | semantic issue yes/no | likely root cause | direct code side effect likely yes/no | priority |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P30_NEW_01 | pass_or_manual_review | recovery-condition wording remains as boundary text | no | concern only | prompt/question boundary fragility | no | low |
| QV3_006 | fail_requires_rewrite | comparative feeding strategy terms: `逐步恢复投喂`, `一次性加量`, `加量` | no | yes | question wording risk + prompt boundary failure + LLM stochasticity | no | high |
| P30_NEW_04 | pass_or_manual_review | water testing/feed-load/automatic judgment boundary wording | no | concern only | action-heavy ammonia evidence exposure | no | medium |
| QV3_013 | pass_or_manual_review | `控制投喂负荷` / action-adjacent wording | no | concern only | action-heavy ammonia evidence exposure | no | medium |
| P30_NEW_03 | pass_or_manual_review | P2 recovery wording around water-quality boundary | no | warning only | question wording risk + boundary phrasing fragility | no | medium |
| QV3_019 | fail_requires_rewrite | filtering/maintenance-to-recovery workflow drift | no | yes | action-heavy filtering evidence exposure + prompt boundary failure + LLM stochasticity | no | high |
| P30_NEW_05 | pass_or_manual_review | filtered-ID leakage fixed; action-management drift remains | no | concern only | action-heavy non-recovery evidence exposure | no; intended fix applied only here | medium |

## 9. Options for Next Step

Option A: stop and document partial improvement

* benefit: avoids more prompt stacking and preserves a clear negative/partial result
* risk: leaves 5/7 and two known blocking failures unresolved
* preserves P30_NEW_05 fix: yes
* risks damaging other samples: no
* violates phase boundary: no
* code modification later needed: no

Option B: rollback P30_NEW_05 minimal fix and return to previous 6/7 state

* benefit: could restore the previously observed 6/7 state if the prior run is representative
* risk: reintroduces known P30_NEW_05 low-temperature leakage and filtered-ID failure mechanism
* preserves P30_NEW_05 fix: no
* risks damaging other samples: unclear; could still be subject to stochasticity
* violates phase boundary: no if planned only
* code modification later needed: yes, if rollback is approved

Option C: keep P30_NEW_05 fix, plan minimal QV3_006 + QV3_019 prompt neutralization

* benefit: targets the two current blocking failures while preserving the successful P30_NEW_05 filtered-ID fix
* risk: more sample-specific prompt logic can increase fragility and may affect pass-with-concern samples if not tightly scoped
* preserves P30_NEW_05 fix: yes
* risks damaging other samples: low if strictly scoped; nonzero due LLM sensitivity
* violates phase boundary: no as planning only
* code modification later needed: yes, if approved

Option D: keep P30_NEW_05 fix, do no further code change, conduct repeat API only after explicit planning to assess stochasticity

* benefit: tests whether QV3_006/QV3_019 failures are unstable model variance rather than systematic prompt failure
* risk: consumes another API run and may still produce mixed failures; does not repair known risky wording
* preserves P30_NEW_05 fix: yes
* risks damaging other samples: no code risk; API result may vary
* violates phase boundary: no as planning only
* code modification later needed: no for stochasticity assessment, yes if later fixes are planned

Option E: abandon further prompt stacking and document instability as evidence

* benefit: recognizes that iterative prompt specialization is producing unstable 5/7 to 6/7 behavior and preserves the analysis trail
* risk: stops before all seven are manual-scoring-ready
* preserves P30_NEW_05 fix: yes if current code remains
* risks damaging other samples: no
* violates phase boundary: no
* code modification later needed: no

## 10. Recommended Next Step

`ready_for_bounded_qv3_006_qv3_019_failure_planning`

Recommendation is planning only. The planning should evaluate minimal, tightly scoped handling for `QV3_006` and `QV3_019` while preserving the P30_NEW_05 minimal fix and avoiding any semantic gate weakening.

Do not proceed directly to code modification, direct API rerun, dry-run, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path.

## 11. Manual Scoring Eligibility

Manual scoring remains forbidden because `QV3_006` and `QV3_019` are fail_requires_rewrite.

Manual scoring can only be reconsidered if all seven are pass_or_manual_review/manual_scoring_ready and unresolved blocking semantic/evidence issues are cleared.

## 12. Readiness Decision

`ready_for_bounded_qv3_006_qv3_019_failure_planning`
