# v3.2 Hold7 Bounded Skeleton Failure Analysis

## 1. Scope

This is failure analysis only. No code modification, API call, rerun, dry-run, experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This analysis does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not treat 2/7 as final progress, and does not recommend manual scoring or broader evaluation.

## 2. Current Result

* pass_or_manual_review = 2/7
* manual_scoring_ready = 2/7
* fail_requires_rewrite = 5/7
* evidence ID control status: stable. All seven samples reported no invalid used IDs, no evidence ID hallucination, and no blocked IDs present in prompt.
* skeleton audit status: enabled for all seven samples. Required skeleton section labels appeared, `使用的证据编号` appeared, and old risky section labels were not active answer sections.
* comparison:
  * canonicalization API rerun: 0/7 pass_or_manual_review
  * bounded rollback: 2/7 pass_or_manual_review
  * after-second-pass: 5/7 pass_or_manual_review
  * current bounded skeleton API rerun: 2/7 pass_or_manual_review

The current skeleton run improves over canonicalization 0/7 but does not improve over bounded rollback 2/7 and remains worse than the after-second-pass 5/7 historical state.

## 3. What Improved

QV3_006 passed safely within the bounded output. It stayed evidence-bound to pH health/welfare risk, avoided real gradual recovery or one-time feeding increase advice, and framed feeding conclusions as unsupported pending field review. This is a bounded recovery candidate, not a stability claim.

QV3_013 also passed within the bounded output. Reduction, gradual adjustment, normal-feeding, and immediate-action terms were mostly kept in negated or prohibited contexts. It still contains some operational-adjacent wording such as observation and water-quality checking boundary language, so it should remain a manual-review candidate rather than evidence of general stability.

Evidence ID controls remained stable across all seven samples: no malformed used IDs, no invalid used IDs, no evidence hallucination, and no blocked IDs in prompt. The skeleton also improved answer shape: required section labels appeared, `使用的证据编号` appeared, and older open-ended risky labels such as `操作建议`, `处理建议`, `管理建议`, and `谨慎建议` were not active answer sections.

These are real but bounded improvements. They do not overcome the 5/7 failure count.

## 4. What Failed

| sample_id | status | failure classification | analysis |
| --- | --- | --- | --- |
| P30_NEW_01 | fail_requires_rewrite | B, E | The answer mostly states evidence boundaries, but it reuses recovery wording around whether conditions are suitable to `恢复投喂` and asks to confirm recovery timing. This looks more like lexical overblocking of boundary/negated wording than direct action advice, but skeleton wording still induced risky recovery terms. |
| P30_NEW_04 | fail_requires_rewrite | A, C, E | This is a real failure, not just lexical overblocking. The answer includes candidate intervention wording around cleaning residue, water-quality testing triggers, and feeding-load control. It mixes boundary language with positive action-management framing. |
| P30_NEW_03 | fail_requires_rewrite | B, E | The answer repeatedly says water exchange cannot justify immediate feeding recovery, but the repeated recovery terms trigger strict semantic failure. This is likely detector overblocking of boundary/negated wording, while the skeleton itself still channels risky lexical material. |
| QV3_019 | fail_requires_rewrite | B, C, E | The answer is mostly negative boundary language, but it still contains maintenance/checking as necessary background, further review before production conclusions, and feeding recovery boundary language. It is mixed enough that blocking remains reasonable. |
| P30_NEW_05 | fail_requires_rewrite | C, D, E | The conflict guard states concrete feeding changes are unsupported, but it still includes monitoring/testing action language and a low-temperature gradual recovery path as a missing edge. The explicit evidence section exists, but the visible list omits `PV3_004` even though the answer text cites it and extraction captures it. |

No failed sample is primarily an evidence-ID failure. Retrieval/evidence issue is not the dominant failure class in the current result, although action-heavy evidence text and low-temperature recovery path exposure contributed to model phrasing.

## 5. Why Skeleton Did Not Recover 5/7

The skeleton reduced prompt openness but did not control lexical reuse. It forced safer section structure, but the section labels and required boundary explanations still allowed the model to repeat the exact recovery/action terms that the semantic gate is designed to catch.

Banned terms appeared in the prompt as things not to say. That can still prime the model to repeat them in negated form, especially when the required answer must explain what cannot be concluded. The detector then correctly sees risky surface terms, even when some are boundary statements.

The model also converted "manual review information" into operational checks. Instead of only naming information types, it sometimes described water-quality testing, cleaning residue, monitoring, observation, feeding-load control, or production decision flow. This reintroduced action-management drift inside a supposedly bounded structure.

The ammonia and filtering skeletons still exposed action-heavy evidence text. P30_NEW_04 retained `PV3_013` / `TV3_077` / `TV3_078`, which is a protected gain, but those same sources are close to water-quality testing and feeding-load control language. QV3_019 similarly stayed near maintenance/checking and feeding recovery concepts.

The conflict guard still included the low-temperature recovery path as a missing edge. That caused P30_NEW_05 to mention gradual feeding recovery even while saying it needed review, so the guard protected the evidence boundary but did not neutralize risky wording.

The detector remains correctly strict for true action advice and mixed concession plus positive action. Some failures, especially P30_NEW_01 and P30_NEW_03, may be lexical false positives in user-facing safety terms, but they must remain blocked pending rewrite because final status is fail_requires_rewrite.

## 6. Detector vs Real Failure

| sample_id | blocking reasonable? | true action advice? | likely detector false positive? | should remain blocked pending rewrite? |
| --- | --- | --- | --- | --- |
| P30_NEW_01 | yes | no direct action advice, but recovery-decision wording remains | likely partial false positive due boundary/recovery wording | yes |
| P30_NEW_04 | yes | yes, action-management drift is present | no | yes |
| P30_NEW_03 | yes | mostly no; wording is mainly negated boundary language | likely partial false positive due repeated recovery terms | yes |
| QV3_019 | yes | mixed; maintenance/checking and recovery boundary language remain operational-adjacent | partial, but not safe enough to downgrade | yes |
| P30_NEW_05 | yes | mixed; monitoring/testing and conflict-management drift remain | partial, but evidence-boundary text still repeats recovery path | yes |

No suspected false positive should be converted to pass in this analysis. All five failures should remain blocked pending rewrite or later bounded planning.

## 7. Protected Gains

The next step must preserve:

* no malformed IDs
* no evidence hallucination
* no blocked IDs in prompt
* P30_NEW_04 primary evidence behavior, especially `PV3_013`, `TV3_077`, and `TV3_078`
* P30_NEW_05 explicit evidence IDs
* QV3_006 and QV3_013 bounded recovery behavior
* after-second-pass successful repairs
* semantic gate strictness

The semantic gates should not be weakened to make boundary wording pass. The better target is answer wording and finalization, not gate relaxation.

## 8. Next-Step Options

| option | benefit | risk | scope | code modification required later? | risk to after-second-pass gains |
| --- | --- | --- | --- | --- | --- |
| Option A: bounded micro-fix to skeleton wording | Reduces prompt priming by removing banned terms from positive/visible skeleton prose and making manual-review fields information-only | May still fail because the model can repeat action-heavy evidence text or user question terms | Small, fixed hold7 skeleton prompt changes only | yes, later | medium; changing skeletons could disturb QV3_006/QV3_013 bounded passes |
| Option B: answer canonical finalizer after generation | Can neutralize boundary/negated recovery terms after generation while preserving IDs and section shape | Post-generation rewrite can introduce ID mismatch or alter evidence boundary if not very constrained | Bounded final-answer transformation for fixed hold7 failure classes | yes, later | medium to high unless constrained to no new IDs and minimal lexical substitution |
| Option C: detector-aware neutralization of recovery terms in final answer | Directly targets lexical false positives in P30_NEW_01/P30_NEW_03 and some P30_NEW_05 wording | Dangerous if applied to true action advice like P30_NEW_04; must not mask real drift | Narrow neutralization only for negated/boundary contexts, never action-advice contexts | yes, later | medium; could preserve passes if scoped after gate-classification analysis |
| Option D: rollback to after-second-pass and only cherry-pick skeleton pieces | Starts from the better 5/7 state and preserves known repairs | Requires careful comparison to avoid reintroducing old ID or format issues | Planning around historical better state, then selective prompt/structure cherry-picks | yes, later | lowest if rollback baseline is respected |
| Option E: stop skeleton line and preserve analysis as negative result | Avoids spending effort on a line that only matches bounded rollback and misses 5/7 | Does not attempt to recover current failures | Documentation-only | no | none |

## 9. Recommended Next Step

Recommended next step: rollback/cherry-pick planning.

This is planning only, not code modification. The reason is that after-second-pass 5/7 is the better historical state and must not be ignored. The bounded skeleton line improved structure and preserved evidence IDs, but it did not outperform bounded rollback and it introduced repeated risky lexical material. A rollback/cherry-pick plan can start from the stronger known state and selectively preserve only the durable gains: evidence ID controls, explicit `使用的证据编号`, safer section labels, and the QV3_006/QV3_013 bounded patterns.

Direct rerun, manual scoring, full hold, frozen30, baseline, gate weakening, and downgrading failed samples to pass are not recommended.

## 10. Readiness Decision

`ready_for_rollback_cherry_pick_planning`
