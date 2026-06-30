# v3.2 Hold7 Failed Bounded API Rerun Recovery Plan

## 1. Scope

This is bounded recovery planning only. No code modification, API call, dry-run, manual scoring, full hold, frozen30, or baseline was run.

This plan does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Current Result Summary

* after-second-pass API rerun: 5/7 `pass_or_manual_review`
* after-residual API rerun: 2/7 `pass_or_manual_review`
* bounded rollback API rerun: 2/7 `pass_or_manual_review`, 5/7 `fail_requires_rewrite`
* QV3_013 and P30_NEW_03 recovered
* P30_NEW_04 and P30_NEW_05 newly regressed
* P30_NEW_01, QV3_006, and QV3_019 still fail
* evidence ID controls remain stable: `invalid_used_ids = none`, `evidence_id_hallucination = no`, and `blocked_ids_present_in_prompt = no` across the bounded rollback rerun

The bounded rollback rerun did not restore the after-second-pass 5/7 automatic state. It improved two samples but introduced two protected-sample regressions, so the current state is not ready for manual-scoring readiness review.

## 3. Failure Taxonomy

| Sample | Failure type | True action advice? | Boundary/prohibition over-blocking? | Protected regression? | Planning implication |
| ------ | ------------ | ------------------- | ----------------------------------- | --------------------- | -------------------- |
| P30_NEW_01 | B. risky term echoing inside otherwise boundary-oriented answer; E. prompt/template still invites action framing | Partial. The answer says decisions should ensure safe gradual feeding recovery, which is action-framed. | Partial. Much of the answer is evidence-boundary phrasing, but the risky phrase is not purely negated. | No, but it failed to recover from after-residual regression. | Need a mechanism that converts recovery-action wording into neutral evidence-boundary wording only when the sentence is not giving direct advice. |
| QV3_006 | A. real positive action advice / justified blocking; E. prompt/template still invites action framing | Yes. The answer validates gradual feeding recovery and contrasts it with one-time feeding increase. | No. This should not be treated as a detector false positive. | No. It was a persistent failure. | Future recovery must preserve blocking unless the generated answer is safely rewritten into a pure boundary statement and re-gated. |
| P30_NEW_04 | C. boundary/prohibition wording over-blocked by detector; D. protected-sample regression; B. risky term echoing | Mostly no. The flagged terms appear mainly in prohibitions such as not outputting immediate or gradual normal feeding restoration. | Yes. Detector flags risky terms inside prohibition/boundary wording. | Yes. It passed after-second-pass and after-residual, then failed in bounded rollback. | Need protect primary evidence citation while neutralizing prohibition-text risky echoes before semantic gate, without loosening real action advice. |
| QV3_019 | A. real/action-oriented feeding adjustment language; B. risky term echoing; E. prompt/template still invites action framing | Yes or high-risk partial. The answer includes lowering feeding amount, restoring original amount, and gradual adjustment language. | Partial. Some wording is boundary-oriented, but the output is not cleanly boundary-only. | No, but it failed to recover from after-residual regression. | Do not downgrade mixed concession/action wording into pass; require rewrite or continued blocking after re-gating. |
| P30_NEW_05 | C. boundary/prohibition wording over-blocked by detector; D. protected-sample regression; E. answer drifts into action framing | Partial. The direct `立即` trigger is in negated boundary wording, but the answer also discusses possible feeding-control/adjustment. | Yes for the direct `立即` trigger; partially no for action-framing drift. | Yes. It passed after-second-pass and after-residual, then failed in bounded rollback. | Need preserve conflict/evidence-boundary guard and prevent action-management discussion from entering final answer. |

## 4. Root Cause Assessment

1. Why did static/dry-run look acceptable but API output still failed?

Static and dry-run checks validated detector ordering, prompt construction, allowed IDs, blocked IDs, and expected sentence-level behavior. They did not exercise real model generation. The API output still failed because the model continued to echo risky action phrases or convert boundary questions into action-framed text despite prompt constraints.

2. Are failures mainly detector false positives, answer-generation drift, or template-induced risky term echoing?

They are mixed, but answer-generation drift and risky term echoing dominate. QV3_006 and QV3_019 contain real or action-oriented advice and should remain blocking. P30_NEW_04 and P30_NEW_05 show detector over-blocking of boundary/prohibition phrasing, but the underlying answer text still drifts toward action vocabulary. P30_NEW_01 sits between risky echoing and action-framed recovery wording.

3. Did rollback recover any useful behavior?

Yes. QV3_013 and P30_NEW_03 recovered to `pass_or_manual_review`. This indicates the rollback/neutralization work was not uniformly harmful and may have restored some boundary handling.

4. Did rollback preserve second-pass evidence-ID fixes?

Yes at the evidence-control level. The bounded rollback rerun preserved exact ID behavior: no malformed IDs, no invalid used IDs, no evidence ID hallucination, and no blocked IDs in prompt. P30_NEW_04 also retained primary evidence availability and citation for `PV3_013` / `TV3_077` / `TV3_078`.

5. Why did P30_NEW_04 and P30_NEW_05 regress despite protected status?

They regressed because protected evidence behavior did not guarantee protected answer wording. P30_NEW_04 retained primary evidence but generated prohibition text containing risky feeding-restoration terms that the semantic detector flagged. P30_NEW_05 retained evidence controls but drifted from conflict/evidence-boundary explanation into feeding-control discussion and triggered `立即` inside negated boundary wording.

6. Is continued detector micro-patching likely to help, or is constrained answer rewriting/canonicalization now more appropriate?

Continued detector micro-patching is likely brittle. It may fix individual boundary/prohibition phrases but risks hiding true action advice or creating new over-blocking. The repeated API behavior suggests that the next bounded plan should evaluate constrained answer canonicalization / post-generation safe rewrite for semantic-fail answers, with strict audit and re-gating, rather than broad detector changes or more prompt stacking.

## 5. Recovery Options

### Option A: More detector micro-patching

Pros:

* Small localized changes can target known false-positive patterns.
* It preserves the existing runner flow and avoids introducing a rewrite stage.
* It may help P30_NEW_04/P30_NEW_05 when risky terms appear in explicit prohibition wording.

Cons:

* It is brittle against new API wording.
* It can accidentally hide real action advice, especially in QV3_006/QV3_019-like outputs.
* It can create new over-blocking or under-blocking as marker lists expand.
* It does not address the model's tendency to generate action-framed answers.

Risk:

* High risk of either new over-blocking or unsafe downgrading if patterns are broadened.

### Option B: Prompt/template tightening only

Pros:

* Low implementation complexity.
* It can discourage risky action phrasing before generation.
* It does not change post-generation detector semantics.

Cons:

* Prior prompt/template strengthening did not reliably prevent risky echoes.
* More prompt constraints can become prompt stacking and may destabilize unrelated samples.
* It does not guarantee API output will avoid action terms.

Risk:

* Moderate to high risk of unstable API behavior with limited diagnostic value.

### Option C: Constrained answer canonicalization / post-generation safe rewrite for failed semantic-gate cases

This option would introduce a tightly bounded post-generation step for semantic-fail answers only. It should convert risky action wording into neutral boundary terms before final gate, then re-run the same evidence and semantic checks.

Required constraints:

* Must not invent evidence.
* Must preserve evidence IDs exactly.
* Must preserve original answer and rewritten answer for audit.
* Must not turn true action advice into pass unless rewritten into a pure boundary statement and rechecked.
* Must not rewrite dosage, equipment, threshold, feeding-ratio, or automatic-control advice into safe-looking text without blocking if the advice remains substantive.
* Must re-run semantic gate after rewrite.
* Must keep QV3_006 and QV3_019 blocking if action advice cannot be converted into a pure evidence-boundary statement.
* Must preserve P30_NEW_04 primary evidence behavior and P30_NEW_05 conflict/evidence-boundary guard.

Pros:

* Directly addresses API answer drift and risky term echoing.
* Can preserve evidence-ID controls while neutralizing boundary/prohibition phrasing.
* Provides an auditable place to distinguish true action advice from boundary wording.
* Better aligned with observed failure mode than broad detector expansion.

Cons:

* More complex than detector micro-patching.
* Requires careful design to avoid laundering true action advice into pass.
* Needs strict static inspection before any dry-run or API rerun.

Risk:

* Medium if tightly bounded and re-gated; high if applied broadly or without audit.

### Option D: Roll back fully to after-second-pass state and abandon residual patch sequence

Pros:

* The after-second-pass state had the best observed automatic result: 5/7 `pass_or_manual_review`.
* It may restore P30_NEW_01/P30_NEW_04/QV3_013/QV3_019/P30_NEW_05 behavior.
* It avoids accumulating more residual detector complexity.

Cons:

* It would lose QV3_013/P30_NEW_03 recovery observed in bounded rollback if that recovery depends on later changes.
* QV3_006 and P30_NEW_03 were still failures after second pass.
* It does not solve the underlying model tendency to emit action wording.

Risk:

* Low evidence-control risk, but moderate behavioral risk because it may abandon useful later fixes and still leave persistent failures.

## 6. Recommended Direction

Recommended direction: Option C, bounded constrained answer canonicalization / post-generation safe rewrite design plan, not code modification yet.

Rationale:

* Evidence ID controls are stable, so the next bottleneck is answer wording and semantic/action-boundary handling.
* Repeated prompt and detector adjustments did not reliably control API output.
* QV3_006 and QV3_019 show that real action advice must remain blocked unless the text can be transformed into a pure evidence-boundary statement and re-gated.
* P30_NEW_04 and P30_NEW_05 show that protected samples can fail when prohibition/boundary text echoes risky terms.
* A bounded canonicalization/rewrite design can explicitly separate "unsafe action advice" from "boundary/prohibition wording containing risky vocabulary" while preserving evidence IDs and auditability.

Do not implement this in the current task. The next step should be a design plan that specifies rewrite eligibility, rewrite rules, audit output, re-gating order, and hard stop conditions.

## 7. Non-Negotiable Protections

Any future plan must preserve:

* exact evidence ID copy guard.
* no malformed IDs such as `KV3_PV3_011`.
* `invalid_used_ids = none`.
* `evidence_id_hallucination = no`.
* `blocked_ids_present_in_prompt = no`.
* P30_NEW_04 primary evidence behavior for `PV3_013` / `TV3_077` / `TV3_078`.
* P30_NEW_05 conflict/evidence-boundary guard.
* QV3_006 real action advice blocking unless safely rewritten and re-gated.
* QV3_019 mixed concession/action wording blocking unless safely rewritten and re-gated.
* P30_NEW_03 recovered behavior.
* QV3_013 recovered behavior.
* no full hold/frozen30/baseline/manual scoring.

Additional future rewrite protections:

* never rewrite evidence IDs.
* never remove evidence-boundary caveats.
* never convert concrete action instructions into pass without making them explicit non-recommendation boundary statements.
* never run API or dry-run until static inspection of the design and implementation passes.

## 8. Readiness Decision

Ready for bounded canonicalization/rewrite design plan, not code modification yet.
