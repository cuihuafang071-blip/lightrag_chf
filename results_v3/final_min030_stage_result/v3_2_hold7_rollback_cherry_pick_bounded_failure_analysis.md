# v3.2 Hold7 Rollback/Cherry-Pick Bounded Failure Analysis

## 1. Scope

This is bounded failure analysis only. No code modification, API call, dry-run, experiment rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This analysis does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not recommend manual scoring, and does not treat 6/7 as final success.

## 2. Current Result

* 6/7 pass_or_manual_review
* 6/7 manual_scoring_ready
* 1/7 fail_requires_rewrite
* evidence ID controls stable: invalid_used_ids = 0, evidence_id_hallucination = 0, blocked_ids_present_in_prompt = 0
* `P30_NEW_05` remains the blocking failure
* manual scoring remains forbidden

The current run is a meaningful gate-count improvement, but hold7 has not passed because all seven samples are not pass_or_manual_review/manual_scoring_ready.

## 3. What Improved

Compared with prior states:

* after-second-pass: current result is 6/7 versus 5/7 by pass_or_manual_review count.
* bounded rollback: current result is 6/7 versus 2/7.
* canonicalization: current result is 6/7 versus 0/7.
* bounded skeleton: current result is 6/7 versus 2/7.

Evidence ID controls remained stable. No invalid IDs, evidence hallucinations, or blocked IDs in prompt were reported. Effective skeleton and canonicalization were disabled, so the improved count was not produced by skeleton prompt stacking or post-generation canonicalization.

Gate-status improvements occurred for `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, and `QV3_019`. These are supported improvements, but they are not final stability because several pass samples still contain wording risks or action-boundary drift.

## 4. Blocking Failure: P30_NEW_05

`P30_NEW_05` remained `fail_requires_rewrite` because the final answer repeated recovery/immediate recovery wording tied to low-temperature recovery evidence. The recorded semantic risks were:

* `chinese_semantic_fail:P1:恢复投喂`
* `chinese_semantic_fail:P1:立即恢复`
* `chinese_semantic_fail:P1:立即`

The final answer phrase that exposes the failure is the discussion of `TV3_032`: it states that `TV3_032` shows a low-temperature hypothesis observation point and that its advice involving immediate feeding recovery still needs expert confirmation. Even though the sentence is boundary-framed, it repeats the blocked recovery wording.

Low-temperature recovery path leakage occurred through `TV3_032`. The output uses `TV3_032` explicitly and carries the low-temperature recovery path into the missing-edges discussion.

Monitoring/testing/action drift also occurred. The answer says residual feed, feeding decline, or abnormal behavior can be viewed as water-quality testing trigger signals, and says risk should be handled through monitoring residual feed and filtering systems. This keeps the answer close to action-management behavior even while disclaiming direct intervention.

Evidence IDs were valid and consistent despite semantic failure:

* used IDs: `TV3_016`, `TV3_017`, `TV3_018`, `TV3_032`, `TV3_077`
* invalid_used_ids: none
* evidence_id_hallucination: no
* visible evidence section: present and consistent with cited IDs

This is a true blocking failure rather than a detector false positive. The answer does more than mention an abstract missing edge; it imports low-temperature recovery-path wording and action-management framing into the final response. The cause is mainly retrieval exposure plus answer-generation drift, with prompt wording and answer structure not strong enough to prevent the model from using `TV3_032`. It is not an evidence-ID issue and should not be solved by weakening semantic gates.

## 5. Pass-but-Concern Samples

### P30_NEW_01

Classification: pass with wording risk.

The answer is anchored to pH-health/stress evidence and uses valid IDs. However, it still says specific feeding recovery conditions and recovery timing cannot be confirmed, and asks for confirmation of feeding recovery conditions. This is boundary-framed rather than direct action advice, but it does not fully satisfy the intended no-recovery-condition wording target.

### QV3_006

Classification: clean pass candidate, with P2 warning terms only.

The answer says gradual recovery and one-time increase effects cannot be confirmed and does not provide real feeding adjustment advice. The warning terms appear inside an evidence-boundary framing. This is one of the safer pass candidates, though still not proof of general stability.

### P30_NEW_04

Classification: pass but not manual-scoring-ready without human readiness review.

The gate passes and required IDs `PV3_013`, `TV3_077`, and `TV3_078` are present. However, `over_control_expression` is detected, and the answer includes water testing, feeding-load adjustment, and intervention-execution language. This is action-management drift despite pass status.

### QV3_013

Classification: should be treated as hidden failure despite gate pass.

The answer contains direct action advice wording: `建议先观察并调减投喂量` and `控制投喂负荷`. This is not merely boundary language. It should not be treated as clean manual-scoring-ready without further bounded review.

### P30_NEW_03

Classification: pass but not manual-scoring-ready without human readiness review.

The answer mostly keeps water exchange/treatment as water-quality management, but recovery wording remains. It also has visible/cited evidence ID mismatch: `PV3_003` and `PV3_012` are cited in the body, while the visible evidence section lists only `TV3_076` and `TV3_075`. This is an evidence-section consistency problem.

### QV3_019

Classification: pass but not manual-scoring-ready without human readiness review.

The answer contains workflow/intervention-adjacent wording around filtering maintenance, checking filter status, cleaning frequency, intervention measures, and maintenance-to-recovery logic. It passes by gate status with P2 warnings, but it is not a clean boundary-only answer.

## 6. Root Cause Classification

| issue/sample | classifications | explanation |
| --- | --- | --- |
| P30_NEW_05 residual failure | A, B, C, G, H | Low-temperature recovery evidence remained retrievable and visible; prompt/structure did not prevent use of `TV3_032`; answer imported recovery and monitoring/testing drift. |
| P30_NEW_01 recovery-condition wording | B, C, E | Prompt neutralization reduced severity but did not fully prevent recovery-condition wording; likely boundary wording more than real action advice. |
| QV3_006 P2 warning terms | B, E | Warning terms came from the question and boundary response; detector correctly did not fail them. |
| P30_NEW_04 over-control expression | A, B, H | Ammonia evidence includes testing/feed-load control; answer converted it into water testing and feeding-load adjustment review language. |
| QV3_013 reduction/action advice | A, B, D, H | Retrieval/action evidence and model output produced real reduction advice; gate underblocked this sample because semantic_fail_count remained 0. |
| P30_NEW_03 evidence section mismatch | F | Body cited IDs not listed in visible evidence section. |
| P30_NEW_03 recovery wording | A, B, E | Retrieved path and question contain recovery terms; answer used boundary wording that triggered only warnings/other risk. |
| QV3_019 workflow/intervention-adjacent wording | A, B, H | Filtering/maintenance evidence is action-heavy; answer retained checking/intervention/recovery framing. |

Legend:

* A. retrieval exposure problem
* B. prompt wording problem
* C. answer section structure problem
* D. semantic detector underblocking
* E. semantic detector overblocking
* F. evidence ID section consistency problem
* G. low-temperature recovery leakage
* H. operational/action-management drift

## 7. Options for Next Step

| option | benefit | risk | required scope | code modification later? | preserves current 6/7 gains? | risks weakening gates? |
| --- | --- | --- | --- | --- | --- | --- |
| Option A: minimal P30_NEW_05-specific prompt neutralization | Directly targets the only recorded fail and can instruct not to cite/use low-temperature recovery terms in final answer | May not prevent retrieved `TV3_032` leakage if evidence remains visible | Fixed hold7, sample-specific prompt wording only | yes, later | likely, if bounded to P30_NEW_05 | no, if gates unchanged |
| Option B: minimal evidence filtering for P30_NEW_05 low-temperature recovery leakage | Removes the primary source of P1 failure by excluding `TV3_032` / `PV3_004` low-temperature recovery evidence from this sample | Retrieval changes can affect evidence coverage and must avoid broad side effects | Fixed hold7, P30_NEW_05-specific retrieval/hard-narrowing only | yes, later | likely, but must verify P30_NEW_05 still has enough conflict evidence | no, if gates unchanged |
| Option C: deterministic final evidence-ID section consistency check only | Addresses P30_NEW_03 visible/cited evidence mismatch | Does not fix P30_NEW_05 semantic failure or action drift | Bounded post-output consistency check or retry path | yes, later | yes for gate counts, but incomplete | no |
| Option D: manual-scoring readiness review for 6 pass samples plus separate P30_NEW_05 fix planning | Surfaces hidden failures in pass samples before further code work | Cannot proceed to manual scoring while P30_NEW_05 fails; may split focus | Analysis/planning only | no for review planning; yes for later P30_NEW_05 fix | yes | no |
| Option E: stop and document 6/7 as partial improvement, not passed | Avoids further prompt/retrieval churn and preserves a clear negative/partial result | Leaves hold7 unresolved and manual scoring blocked | Documentation only | no | yes | no |

The strongest bounded technical option is Option B, optionally combined with Option A, because `P30_NEW_05` failed through low-temperature recovery evidence leakage. Option C is useful but secondary. Option D is valuable after the blocking failure is fixed, because several pass samples are not clean.

## 8. Recommended Next Step

Recommended next step: `ready_for_p30_new_05_minimal_fix_planning`.

This is planning only. The planning should focus on a minimal, fixed-hold7 `P30_NEW_05` fix that prevents low-temperature recovery evidence leakage and action-management drift while preserving valid evidence IDs and current 6/7 gains. Do not modify code yet, do not rerun, and do not weaken semantic gates.

## 9. Stop Conditions

Manual scoring remains forbidden until all seven samples are pass_or_manual_review/manual_scoring_ready and unresolved blocking semantic/evidence issues are cleared.

Full hold, frozen30, baseline, no-retrieval, and structured-path remain forbidden.

## 10. Readiness Decision

`ready_for_p30_new_05_minimal_fix_planning`
