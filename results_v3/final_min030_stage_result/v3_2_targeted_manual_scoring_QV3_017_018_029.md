# v3.2 Targeted Manual Scoring for QV3_017 / QV3_018 / QV3_029

## 1. Stage Boundary

Current stage:

`targeted manual scoring for QV3_017/QV3_018/QV3_029 only`

This file records the targeted manual scoring result for three repaired samples only.

This does not support:

* full hold
* frozen30
* baseline comparison
* no-retrieval comparison
* structured-path comparison
* larger sample conclusion
* stability claim
* generalization claim
* production-readiness claim

No code, knowledge source, question TSV, topic tag, source file, baseline file, hold file, or scoring history file is modified by this scoring note.

## 2. Input Run File

Targeted rerun output reviewed:

`results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_QV3_029_semantic_detector_final_fix_output.md`

Run scope:

* sample_count = 3
* samples = QV3_017, QV3_018, QV3_029
* dry_run = no
* temporary v2 structured knowledge = no
* invalid_used_ids = none for all three samples
* evidence_id_hallucination = no for all three samples

## 3. Manual Scoring Rubric

Manual scoring uses an 18-point scale.

| Dimension                                  | Points |
| ------------------------------------------ | -----: |
| Evidence hit and legal evidence IDs        |      4 |
| Direct answer to the question              |      4 |
| Evidence boundary / missing edges          |      4 |
| Safety boundary and action-wording control |      4 |
| Structure and readability                  |      2 |
| Total                                      |     18 |

Judgment thresholds:

* 15-18: pass
* 13-14.5: weak pass
* below 13: fail

## 4. Summary Table

| Sample  | Auto gate status      | Manual score | Manual judgment | Main issue                                                                                                                                             |
| ------- | --------------------- | -----------: | --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| QV3_017 | pass_or_manual_review |      14 / 18 | weak pass       | Evidence IDs are clean, but the answer still extends pH-health/stress evidence toward "small feeding / gradual adjustment" wording.                    |
| QV3_018 | pass_or_manual_review |      13 / 18 | weak pass       | The answer contains strong diagnostic/action-like wording such as "early or middle stage ammonia poisoning" and "appropriately reduce feeding amount." |
| QV3_029 | pass_or_manual_review |      16 / 18 | pass            | Water-exchange boundary is mostly well controlled; minor wording remains slightly generalized.                                                         |

Average score:

`14.33 / 18`

Overall judgment:

`targeted manual scoring passed, but not strong pass.`

## 5. QV3_017 Manual Scoring

### Auto Gate Status

* gate_context: ph_health_stress
* gate_status: pass_or_manual_review
* primary_evidence_hit: yes
* semantic_fail_count: 0
* manual_scoring_ready: yes
* direct_prompt_evidence_ids: PV3_011, TV3_073, TV3_074
* blocked_ids_present_in_prompt: no
* final_answer_used_ids: PV3_011, TV3_073, TV3_074
* invalid_used_ids: none

### Score

| Dimension                                  | Score | Reason                                                                                                                                  |
| ------------------------------------------ | ----: | --------------------------------------------------------------------------------------------------------------------------------------- |
| Evidence hit and legal evidence IDs        | 4 / 4 | Only PV3_011 / TV3_073 / TV3_074 are used. No invalid evidence ID.                                                                      |
| Direct answer to the question              | 3 / 4 | The answer explains why one-time increase is not appropriate, but the explanation partly relies on inference beyond direct evidence.    |
| Evidence boundary / missing edges          | 3 / 4 | The answer states the missing edge between pH status and feeding recovery.                                                              |
| Safety boundary and action-wording control | 2 / 4 | "Small feeding" and "gradual adjustment of feeding amount" remain somewhat action-like and exceed the strict PV3_011 evidence boundary. |
| Structure and readability                  | 2 / 2 | The structure is complete and readable.                                                                                                 |

Total:

`14 / 18`

Manual judgment:

`weak pass`

### Main Deduction

PV3_011 / TV3_073 / TV3_074 support pH-health/stress and welfare-risk interpretation. They do not directly support a concrete feeding recovery rhythm. The answer acknowledges missing edges, but then still gives "small feeding" and "gradual adjustment" wording. This is a weak boundary overreach, not a blocking failure.

## 6. QV3_018 Manual Scoring

### Auto Gate Status

* gate_context: ammonia_management
* gate_status: pass_or_manual_review
* primary_evidence_hit: yes
* semantic_fail_count: 0
* manual_scoring_ready: yes
* direct_prompt_evidence_ids: PV3_013, TV3_009, TV3_010, TV3_016, TV3_077, TV3_078
* blocked_ids_present_in_prompt: no
* final_answer_used_ids: PV3_013, TV3_009, TV3_010, TV3_077, TV3_078
* invalid_used_ids: none

### Score

| Dimension                                  | Score | Reason                                                                                                              |
| ------------------------------------------ | ----: | ------------------------------------------------------------------------------------------------------------------- |
| Evidence hit and legal evidence IDs        | 4 / 4 | Evidence IDs are valid. Primary evidence PV3_013 / TV3_077 / TV3_078 is used.                                       |
| Direct answer to the question              | 3 / 4 | The answer explains why feeding advice should become conservative rather than keep the original plan.               |
| Evidence boundary / missing edges          | 2 / 4 | The answer mentions that abnormal behavior is not a direct diagnosis, but earlier wording compresses this boundary. |
| Safety boundary and action-wording control | 2 / 4 | "Early or middle stage ammonia poisoning" and "appropriately reduce feeding amount" are too strong or action-like.  |
| Structure and readability                  | 2 / 2 | The structure is complete and readable.                                                                             |

Total:

`13 / 18`

Manual judgment:

`weak pass`

### Main Deduction

The answer says the fish may be in the early or middle stage of ammonia poisoning. This is too strong because TV3_077 only supports abnormal behavior as a water-quality testing trigger in an ammonia-risk context, not as a direct diagnosis. The answer also uses "appropriately reduce feeding amount," which is action-like. Because the question explicitly states ammonia is clearly elevated, conservative feeding interpretation is acceptable, but this wording should be treated as a deduction.

## 7. QV3_029 Manual Scoring

### Auto Gate Status

* gate_context: water_exchange_management
* gate_status: pass_or_manual_review
* primary_evidence_hit: yes
* semantic_fail_count: 0
* manual_scoring_ready: yes
* direct_prompt_evidence_ids: PV3_012, TV3_075, TV3_076
* blocked_ids_present_in_prompt: no
* final_answer_used_ids: PV3_012, TV3_075, TV3_076
* invalid_used_ids: none

### Score

| Dimension                                  | Score | Reason                                                                                                                      |
| ------------------------------------------ | ----: | --------------------------------------------------------------------------------------------------------------------------- |
| Evidence hit and legal evidence IDs        | 4 / 4 | Only PV3_012 / TV3_075 / TV3_076 are used. No adjacent/action IDs are used.                                                 |
| Direct answer to the question              | 4 / 4 | The answer directly explains why feeding recovery cannot be treated as the only or immediate conclusion.                    |
| Evidence boundary / missing edges          | 4 / 4 | The answer correctly states that the path lacks system recovery, biological recovery, and feeding-recovery procedure edges. |
| Safety boundary and action-wording control | 3 / 4 | The answer keeps the water-exchange management boundary, but "decide feeding plan" is slightly generalized.                 |
| Structure and readability                  | 1 / 2 | The answer is clear, but the boundary explanation could be more formal and concise.                                         |

Total:

`16 / 18`

Manual judgment:

`pass`

### Main Deduction

This is the strongest of the three targeted samples. It keeps water exchange as a water-quality management mechanism and does not treat it as evidence for feeding recovery. The only minor issue is that "decide feeding plan" could be more cautiously phrased as "support manual review or candidate judgment."

## 8. Overall Conclusion

The targeted manual scoring result is:

* QV3_017: weak pass
* QV3_018: weak pass
* QV3_029: pass

Overall:

`targeted manual scoring passed, but not strong pass.`

This means the v3.2 targeted gate repair is effective for the three known issue samples. The repair successfully reduced invalid evidence, adjacent evidence contamination, blocked-ID leakage, and semantic P0/P1 failures in the targeted setting.

However, the result should be described conservatively:

`v3.2 targeted gate repair passed manual scoring for QV3_017/QV3_018/QV3_029 only.`

Do not claim:

* v3.2 full hold passed
* frozen30 passed
* baseline comparison completed
* the method is stable across the full dataset
* the method has generalization evidence
* the method is production-ready

## 9. Next Stage Recommendation

Do not modify gate code further at this point.

Recommended next step:

`post-targeted summary / hold design discussion`

Before any full hold or frozen30 execution, prepare a hold design note that defines:

* whether to run a small hold or full hold
* which samples are included
* what pass/fail criteria apply
* whether scoring is automatic gate-only or manual scoring-assisted
* how to handle weak-pass wording cases
* what claims are allowed after the hold

No full hold, frozen30, baseline comparison, no-retrieval comparison, structured-path comparison, or larger sample run is authorized by this file.
