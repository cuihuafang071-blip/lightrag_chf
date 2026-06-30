# v3.2 Hold7 Rollback/Cherry-Pick Plan

## 1. Scope

This is rollback/cherry-pick planning only. No code modification, API call, rerun, dry-run, experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This plan does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not recommend direct rerun, and does not recommend manual scoring.

## 2. Why Rollback/Cherry-Pick Is Needed

Rollback/cherry-pick is needed because the best known historical state is still after-second-pass at 5/7 pass_or_manual_review. Later bounded lines did not recover that level:

* after-second-pass reached 5/7 pass_or_manual_review.
* residual patch regressed from the after-second-pass state.
* bounded rollback remained 2/7 pass_or_manual_review.
* canonicalization API rerun reached 0/7 pass_or_manual_review.
* bounded skeleton API rerun reached 2/7 pass_or_manual_review.
* current evidence ID controls are stable, but semantic/action-boundary failures remain.

Continuing prompt stacking is not justified because the skeleton improved answer shape but repeated risky lexical material and did not improve over bounded rollback. The stronger direction is to conceptually start from after-second-pass, then preserve only durable later gains that do not harm that 5/7 baseline.

## 3. Historical State Comparison

| state | pass_or_manual_review count | fail count | dominant failure type | durable gains | harmful changes | use as rollback base? |
| --- | ---: | ---: | --- | --- | --- | --- |
| initial hold7 API | not available in inspected files | not available in inspected files | not available in inspected files | not available in inspected files | not available in inspected files | no; insufficient inspected evidence |
| after-fix API | not available in inspected files | not available in inspected files | not available in inspected files | not available in inspected files | not available in inspected files | no; insufficient inspected evidence |
| after-second-pass API | 5/7 | 2/7 | residual semantic/action-boundary issues | best known pass_or_manual_review count | not available in inspected files | yes |
| after-residual API | not available in inspected files | not available in inspected files | regression from after-second-pass reported, exact breakdown not available in inspected files | not available in inspected files | residual patch elements caused regression | no |
| bounded rollback API | 2/7 | 5/7 | semantic/action-boundary failures | some bounded evidence controls preserved | did not recover after-second-pass behavior | no |
| canonicalization API | 0/7 | 7/7 | canonicalization did not recover failures | analysis clarified that post-generation canonicalization line was ineffective | zero pass_or_manual_review; no usable recovery | no |
| bounded skeleton API | 2/7 | 5/7 | action-management drift plus lexical recovery/action term reuse | stable evidence ID controls, skeleton labels, `使用的证据编号`, two bounded pass patterns | prompt stacking and visible banned terms induced risky wording | no |

Prior after-second-pass / bounded rollback / residual analysis files beyond the files named in the current task were not inspected in this planning turn. Exact data not present in the inspected/currently provided materials is marked as not available in inspected files.

## 4. Rollback Base Recommendation

Recommended conceptual rollback base: after-second-pass state.

Justification:

* after-second-pass is the best known historical state at 5/7 pass_or_manual_review.
* bounded rollback and bounded skeleton both stayed at 2/7.
* canonicalization dropped to 0/7.
* later work preserved evidence ID controls but did not solve semantic/action-boundary failures.
* skeleton prompt stacking introduced repeated risky lexical material and did not justify replacing the better after-second-pass baseline.

The rollback base should not be current skeleton state or canonicalization state. Bounded rollback is also not a better base because it did not outperform the current skeleton result and remains below after-second-pass.

## 5. Changes to Preserve

| item | source stage | reason to preserve | risk | implementation caution |
| --- | --- | --- | --- | --- |
| malformed evidence ID fix | later bounded evidence-ID control line | Prevents invalid combined IDs such as `KV3_PV3_011` from appearing as answer evidence | Over-constraining prompts can expose internal rules | Preserve validation and final checks, not verbose prompt leakage |
| no evidence hallucination behavior | bounded rollback / skeleton inspections | All seven current skeleton samples had no evidence hallucination | Aggressive rewrites can introduce or drop IDs | Any future rewrite/finalizer must be no-new-ID and ID-preserving |
| blocked IDs excluded from prompt | bounded v3.2 controls | Current skeleton output had `blocked_ids_present_in_prompt: no` for all seven | Hard narrowing can remove useful evidence if overapplied | Preserve only known fixed hold7 blocked-ID exclusion behavior |
| P30_NEW_04 primary evidence behavior with `PV3_013`, `TV3_077`, `TV3_078` | bounded skeleton / prior bounded controls | These IDs were preserved and primary evidence hit stayed yes | These sources are action-heavy and can induce testing/control language | Preserve evidence access while neutralizing action-list wording |
| P30_NEW_05 explicit evidence ID requirement | bounded skeleton | P30_NEW_05 used explicit evidence IDs with no hallucination | Visible evidence section can mismatch extracted IDs, as with `PV3_004` cited in text but omitted from visible list | Require visible evidence list to match extracted final used IDs |
| field leakage control | v3 evidence-constrained output controls | Prevents hidden/gold/scoring fields and internal terms from entering final answer | Repeated internal prohibitions can prime leakage or awkward phrasing | Keep field filtering in code; minimize internal-label prompt repetition |
| section label `使用的证据编号` | bounded skeleton | Gives clear user-facing citation slot without exposing `allowed IDs` | Section can become incomplete or inconsistent with cited IDs | Enforce consistency with final answer used IDs |
| QV3_006 bounded phrasing pattern | bounded skeleton | It passed safely as evidence-bound pH health/welfare risk without recovery advice | Pattern may repeat recovery terms if copied too broadly | Use only the neutral boundary style, not banned-term lists |
| QV3_013 bounded phrasing pattern | bounded skeleton | It passed as a manual-review candidate with reduction/recovery terms mostly negated/prohibited | Still contains operational-adjacent wording | Keep bounded as manual-review candidate; avoid action instructions |

These gains should be preserved only if they do not reduce or destabilize the after-second-pass 5/7 behavior.

## 6. Changes to Drop or Avoid

| item | source stage | reason to drop | risk if retained |
| --- | --- | --- | --- |
| residual patch elements that caused regression | after-residual | Reported regression from after-second-pass | Losing the 5/7 baseline again |
| skeleton prompt stacking that repeats banned terms | bounded skeleton | It reduced openness but induced lexical reuse of recovery/action terms | More detector hits and model repetition of prohibited terms |
| post-generation canonicalization structure that did not trigger | canonicalization | Canonicalization API rerun reached 0/7 and did not recover failures | Added complexity without recovery |
| visible banned-term lists | bounded skeleton | Negative examples can still prime the model to repeat risky terms | False positives and continued fail_requires_rewrite |
| manual-review sections that become operational checks | bounded skeleton | The model converted review information into testing, monitoring, cleaning, and control language | Action-management drift inside "manual review" sections |
| detector weakening | any future line | Semantic gates are protected and correctly catch true action advice | Unsafe pass conversion and loss of failure signal |
| direct rerun without planning | any future line | Would not address known failure mechanisms | Wastes API run and risks another uninterpretable regression |

## 7. Sample-Specific Cherry-Pick Strategy

### P30_NEW_01

Protect the pH-health/stress evidence boundary. Preserve evidence-bound explanation of pH as health, physiological, stress, or welfare risk. Avoid recovery wording such as feeding recovery, recovery timing, or whether water quality is suitable to resume feeding. Use neutral language such as unsupported feeding-condition conclusion instead of recovery-action phrasing.

### QV3_006

Preserve the bounded pass pattern from skeleton only if it does not introduce risky lexical terms. Keep it as pH-health/welfare risk plus missing pH-to-feeding evidence. Do not copy banned-term lists into the prompt or final answer. Treat it as a bounded recovery candidate, not a final stability proof.

### P30_NEW_04

Preserve primary evidence behavior with `PV3_013`, `TV3_077`, and `TV3_078`, but avoid action-list and intervention wording. The answer should not recommend testing, controlling feeding load, cleaning residue, executing steps, or presenting candidate interventions. It should only state where automated judgment must stop and what evidence is insufficient.

### QV3_013

Preserve the bounded pass pattern but keep it as a manual-review candidate. Reduction, gradual adjustment, and normal feeding language must remain absent or strictly neutralized. Avoid converting water-quality boundary evidence into operational recommendations.

### P30_NEW_03

Avoid water-exchange-to-feeding recovery wording. This likely needs neutral boundary language that does not use recovery terms even in negated form. State that water exchange or water treatment evidence supports water-quality management only and does not establish feeding-condition sufficiency.

### QV3_019

Avoid workflow/recovery sequence and mixed concession plus positive action. Do not frame maintenance/checking as necessary next steps, workflow stages, or conditions before production decisions. Keep the answer at evidence-boundary level: filtering/maintenance evidence can explain possible water-quality context but cannot establish system or feeding-condition sufficiency.

### P30_NEW_05

Preserve explicit evidence IDs and ensure visible evidence IDs match cited/extracted IDs. Avoid monitoring/testing action drift and avoid low-temperature recovery path wording leakage. If a low-temperature path is relevant only as missing evidence, describe it without repeating gradual recovery terms.

## 8. Future Implementation Boundary

Do not implement now. Plan a future bounded code modification only after this plan is reviewed.

Future code modification, if later approved, must:

* modify only `run_evidence_constrained_path_tests_v3.py`
* default off or restore safe default behavior as appropriate
* not touch knowledge sources or TSVs
* not alter retrieval/rerank unless specifically authorized
* not weaken semantic gates
* not alter manual scoring logic
* not remove evidence ID checks

## 9. Future Verification Plan

Future sequence:

1. bounded code modification instruction
2. static inspection
3. dry-run planning
4. one bounded dry-run
5. dry-run inspection
6. user-manual fixed hold7 API rerun planning
7. user-manual fixed hold7 API rerun
8. API rerun inspection

Manual scoring is allowed only if all seven samples are `pass_or_manual_review` and `manual_scoring_ready`. If any sample is `fail_requires_rewrite`, manual scoring remains blocked.

## 10. Decision Options

Decision: `ready_for_rollback_cherry_pick_code_modification_instruction`

This does not authorize direct code execution, dry-run, API rerun, manual scoring, full hold, frozen30, or baseline. It only means the next allowed step is to write a bounded code modification instruction for later review.

## 11. Readiness Decision

Final readiness: `ready_for_rollback_cherry_pick_code_modification_instruction`

Allowed next step: prepare a bounded rollback/cherry-pick code modification instruction for review, starting conceptually from the after-second-pass behavior and preserving only the durable later gains that do not harm that baseline.
