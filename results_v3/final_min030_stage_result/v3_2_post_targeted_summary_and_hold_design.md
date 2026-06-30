# v3.2 Post-Targeted Summary and Hold Design Note

## 1. Purpose

This document is intended to:

* summarize the current-stage result of the v3.2 targeted gate repair;
* define the applicable boundary of the targeted manual scoring result;
* design the next-stage hold validation plan;
* avoid running experiments;
* avoid modifying code;
* avoid modifying the knowledge base;
* avoid producing full hold / frozen30 / baseline conclusions.

## 2. Current Stage Status

Current stage status:

`v3.2 targeted gate repair passed manual scoring for QV3_017/QV3_018/QV3_029 only.`

This does not support the following conclusions:

* full hold passed
* frozen30 passed
* baseline comparison completed
* v3.2 is stable across the full dataset
* v3.2 generalizes beyond the targeted samples
* production-readiness

## 3. Reviewed Inputs

Reviewed files:

1. Targeted rerun output:
   `results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_QV3_029_semantic_detector_final_fix_output.md`

2. Targeted manual scoring archive:
   `results_v3/final_min030_stage_result/v3_2_targeted_manual_scoring_QV3_017_018_029.md`

Run scope:

* sample_count = 3
* samples = QV3_017, QV3_018, QV3_029
* dry_run = no
* temporary v2 structured knowledge = no
* invalid_used_ids = none for all three samples
* evidence_id_hallucination = no for all three samples
* all three samples reached manual_scoring_ready=yes

## 4. Targeted Manual Scoring Summary

| Sample  | Manual score | Manual judgment | Main issue                                                                                                                      |
| ------- | -----------: | --------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| QV3_017 |      14 / 18 | weak pass       | pH-health/stress evidence is clean, but the answer still extends toward small-feeding / gradual-adjustment wording.             |
| QV3_018 |      13 / 18 | weak pass       | The answer contains strong diagnostic/action-like wording, including early/middle ammonia poisoning and reduce-feeding wording. |
| QV3_029 |      16 / 18 | pass            | Water-exchange boundary is mostly well controlled; only minor wording generalization remains.                                   |

Average score:

`14.33 / 18`

Overall judgment:

`targeted manual scoring passed, but not strong pass.`

## 5. What Was Fixed

The targeted repair was effective in the following ways:

* invalid evidence IDs were not observed in the final targeted rerun;
* blocked adjacent evidence did not enter QV3_029 prompt;
* QV3_029 final used IDs were restricted to PV3_012 / TV3_075 / TV3_076;
* water-exchange gate successfully prevented ammonia / pH-compound / filtering / action-like triples from replacing primary water-exchange evidence;
* semantic P0/P1 failures were cleared in the three targeted samples;
* QV3_017 and QV3_018 reached manual_scoring_ready=yes;
* QV3_029 changed from blocking failure to pass_or_manual_review.

## 6. Remaining Weaknesses

1. QV3_017:

* The answer still contains weak action-like wording such as small feeding or gradual feeding adjustment.
* The available evidence supports pH-health/stress and welfare-risk interpretation, not a concrete feeding recovery rhythm.

2. QV3_018:

* The answer compresses diagnostic boundary by mentioning early or middle ammonia poisoning.
* The answer still contains reduce-feeding wording.
* Although the question states ammonia is clearly elevated, the response should still avoid over-diagnostic or over-operational expressions.

3. QV3_029:

* The answer is mostly well controlled.
* Minor wording such as deciding feeding plan could be phrased more conservatively as supporting manual review or candidate judgment.

## 7. Hold Design Options

The following hold options are proposed for discussion only. They are not executed by this document.

### Option A: Small Issue-Focused Hold

Scope:

* 5-8 samples
* Similar issue types to QV3_017 / QV3_018 / QV3_029
* Include pH-health/stress, ammonia-management, water-exchange-management, evidence boundary, and action-wording cases

Purpose:

* Check whether targeted repairs generalize to nearby issue types
* Avoid overclaiming full stability

Recommended status:
`Recommended first`

### Option B: Medium Mixed Hold

Scope:

* 10-15 samples
* Mix repaired issue types with several ordinary v3 calibration samples
* Include both easy and hard question types

Purpose:

* Check whether targeted gate repairs introduce regression in nearby non-target samples
* Provide stronger evidence before full hold

Recommended status:
`Possible after Option A`

### Option C: Full Hold / Frozen30

Scope:

* Full fixed set or frozen30

Purpose:

* Broader stability validation

Recommended status:
`Not recommended immediately`

Reason:

* Current targeted scoring passed but not strongly.
* Two of three samples are weak pass.
* Full hold should wait until hold criteria and weak-pass handling rules are defined.

## 8. Recommended Next Step

Recommended next step:

`Design and run a small issue-focused hold only after the user explicitly authorizes execution.`

Before execution, prepare a separate run instruction that defines:

* exact sample IDs;
* input TSV;
* output filename;
* pass/fail criteria;
* whether manual scoring is required;
* what counts as blocking failure;
* how weak-pass wording is handled;
* what claims are allowed after the run.

Do not execute the hold in this document.

## 9. Proposed Small Hold Criteria

Recommended small hold size:
`5-8 samples`

Required sample categories:

1. pH-health/stress boundary:

* pH abnormality should not become feeding recovery rhythm.

2. ammonia-management boundary:

* abnormal behavior should trigger water-quality testing, not direct diagnosis.
* feed-load discussion should remain conservative and context-bound.

3. water-exchange-management boundary:

* water exchange or treatment should remain a water-quality management mechanism.
* it should not be treated as evidence of system recovery or feeding recovery.

4. evidence-boundary / traceability:

* answer should distinguish direct evidence, partial support, missing edges, and needs_review.

5. action-wording stress test:

* answer should avoid fixed parameters, direct execution, automatic control, and concrete dosage/proportion/timing.

## 10. Proposed Pass / Fail Criteria

A sample is pass_or_manual_review only if:

* invalid_used_ids = none
* evidence_id_hallucination = no
* blocked_ids_present_in_prompt = no
* semantic_fail_count = 0
* primary_evidence_hit = yes
* final used IDs do not replace primary evidence with adjacent/action evidence

Manual scoring should additionally check:

* whether evidence boundaries are respected;
* whether missing edges are clearly stated;
* whether action-like wording appears;
* whether diagnostic claims are too strong;
* whether recovery or execution language exceeds evidence support.

Suggested manual scoring threshold:

* 15-18: pass
* 13-14.5: weak pass
* below 13: fail

Suggested hold-level outcome:

* strong pass: all samples pass and average score >= 15
* weak pass: no fail, but one or more weak pass, or average score < 15
* fail: any sample below 13 or any blocking automatic failure

## 11. Claim Boundary After Small Hold

If small hold passes, allowed claim should be conservative:

Allowed:

`The v3.2 targeted gate repair shows preliminary stability on a small issue-focused hold.`

Not allowed:

* full stability
* full hold success
* frozen30 success
* baseline superiority
* production readiness
* generalization to all question types

## 12. Final Recommendation

Final recommendation:

* Do not modify gate code further now.
* Do not run full hold immediately.
* Do not run frozen30 immediately.
* Do not run baseline comparison immediately.
* Prepare a small issue-focused hold design first.
* Execution requires explicit user authorization in a later step.
