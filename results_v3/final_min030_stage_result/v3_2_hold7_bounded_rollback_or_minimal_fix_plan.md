# v3.2 Hold7 Bounded Rollback-or-Minimal-Fix Plan

## 1. Scope

This document is planning only.

No code modification, experiment, dry-run, API call, manual scoring, full hold, frozen30, or baseline was run or authorized in this planning step.

## 2. Current Evidence

* After-second-pass API rerun: 5/7 automatic `pass_or_manual_review`, 2/7 automatic fail.
* After-residual API rerun: 2/7 automatic `pass_or_manual_review`, 5/7 automatic fail.
* Regression samples: P30_NEW_01, QV3_013, QV3_019.
* Persistent fail samples: QV3_006, P30_NEW_03.
* Still protected samples: P30_NEW_04, P30_NEW_05.
* Current issue is answer wording/action-boundary regression, not evidence ID hallucination, blocked IDs, or P30_NEW_04 primary evidence failure.
* Across the after-residual rerun, `invalid_used_ids` remain none, `evidence_id_hallucination` remains no, and `blocked_ids_present_in_prompt` remains no.

## 3. Decision Options

| Option | Expected benefit | Risk to previously passing samples | Risk of masking real action advice | Implementation complexity | Preserves evidence ID and P30_NEW_04/P30_NEW_05 gains? | Appropriate for next step? |
| ------ | ---------------- | ---------------------------------- | ---------------------------------- | ------------------------- | ------------------------------------------------------ | -------------------------- |
| A. Full rollback of residual patch to after-second-pass code state | Likely restores P30_NEW_01, QV3_013, and QV3_019 behavior to the 5/7 after-second-pass state. | Low for the three regressed samples; may reintroduce the two known residual failures. | Low, because QV3_006/P30_NEW_03 would remain failed under second-pass behavior instead of being hidden. | Moderate, depending on how cleanly residual changes can be isolated. | Should preserve gains if rollback only removes residual-stage changes and leaves second-pass code intact. | Appropriate as a conservative baseline option. |
| B. Partial rollback: keep second-pass changes, remove residual detector/template changes that caused regression | Targets the observed regression while preserving most successful second-pass behavior. | Lower than keeping residual patch; risk depends on whether detector/template edits can be separated cleanly. | Low to moderate; must ensure real action advice in QV3_006 remains blocking. | Moderate; requires careful diff review and static inspection. | Yes, if evidence ID validation, gate contexts, P30_NEW_04 primary evidence insertion, and P30_NEW_05 guard are untouched. | Recommended next direction. |
| C. Minimal targeted fix only for QV3_006 and P30_NEW_03 after returning to after-second-pass behavior | Keeps the known 5/7 state as the base and only addresses the two persistent failures. | Lowest if changes are limited to the two failing contexts and do not alter shared detector behavior. | Moderate; QV3_006 contains real action advice, so a fix must prevent or rewrite the answer, not downgrade it as P2. | Moderate to high if done through canonicalization; lower if limited to prompt, but prompt stacking has shown weak reliability. | Yes, if built on second-pass behavior and protected by static checks. | Appropriate after choosing rollback/neutralization boundary. |
| D. Add constrained rewrite / answer canonicalization layer before semantic detection | Could convert boundary-style risky wording into neutral canonical phrases before semantic detection, reducing false blocking without weakening detector rules. | Moderate; a rewrite layer can introduce new behavior across samples if not tightly scoped. | High if uncontrolled; it must never rewrite real positive action advice into safe-looking boundary text. | High; needs explicit rules, audit trail, and pre/post-risk comparison. | Possible, but only if scoped to boundary sentences and after evidence ID checks remain unchanged. | Candidate later mechanism, not immediate uncontrolled patch. |
| E. Continue prompt stacking | Easy to add and may reduce some risky wording. | High; residual prompt stacking already regressed P30_NEW_01, QV3_013, and QV3_019. | Moderate; the model may still produce action advice while prompt changes make failures harder to interpret. | Low superficially, but high debugging cost. | Uncertain; prompt changes can affect passing samples unpredictably. | Not recommended for next step. |

## 4. Recommended Strategy

Recommended bounded strategy: partial rollback / neutralization of residual changes, preserving second-pass successful fixes, followed by a separate minimal-fix plan for only QV3_006 and P30_NEW_03.

This means:

* preserve second-pass successful fixes and the 5/7 after-second-pass behavior as the target recovery baseline;
* rollback or neutralize residual changes that caused P30_NEW_01, QV3_013, and QV3_019 regressions;
* do not globally loosen the semantic detector;
* do not treat QV3_006 as a detector false positive, because it contains real action advice;
* focus future changes only on QV3_006 and P30_NEW_03 after the regression is removed;
* consider constrained rewrite/canonicalization as a planned and auditable mechanism, not as immediate uncontrolled patching.

## 5. Protected Fix Gains

The next code-modification plan must not regress:

* exact evidence ID copying
* no malformed IDs such as `KV3_PV3_011`
* `invalid_used_ids` remain none
* `evidence_id_hallucination` remains no
* `blocked_ids_present_in_prompt` remains no
* P30_NEW_04 uses `PV3_013` / `TV3_077` / `TV3_078`
* P30_NEW_05 remains `pass_or_manual_review`
* P30_NEW_01/QV3_013/QV3_019 should be restored to after-second-pass pass behavior if possible

## 6. Minimal Future Code-Change Boundary

Do not implement code now.

A future code modification task may be allowed to do only the following after this plan is reviewed:

* rollback or neutralize selected residual changes that caused regression;
* preserve second-pass modifications;
* avoid full semantic detector loosening;
* avoid turning real action advice into P2 warning;
* add constrained answer canonicalization only if narrowly scoped and auditable;
* avoid changes to triples, reasoning paths, question TSV, source/topic tags, or historical outputs.

Any future patch should explicitly protect P30_NEW_01, P30_NEW_04, QV3_013, QV3_019, and P30_NEW_05 before attempting to fix QV3_006 and P30_NEW_03.

## 7. Validation Plan for Later Stage

Planning only. Do not run this sequence now.

1. Static inspection only.
2. Dry-run only if static inspection passes.
3. API rerun only after explicit authorization.
4. Hold7 only, fixed 7 samples.
5. No full hold, no frozen30, no baseline.
6. Manual scoring only if automatic gates all reach `pass_or_manual_review` or `manual_scoring_ready`.

## 8. Readiness Decision

Ready for bounded code modification plan review, not code modification yet.
