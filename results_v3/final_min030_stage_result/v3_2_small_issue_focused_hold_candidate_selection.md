# v3.2 Small Issue-Focused Hold Candidate Selection

## 1. Purpose

This document is only for small issue-focused hold candidate selection.

It does not run experiments, modify code, perform scoring, create a formal hold input TSV, create a formal hold run output, or produce any hold conclusion.

The purpose is to select 5-8 existing v3 question samples for later user/GPT review before any explicitly authorized hold execution.

## 2. Boundary

This document does not authorize:

* API call
* runner
* dry-run
* full hold
* frozen30
* baseline comparison
* no-retrieval / structured-path comparison
* larger sample
* code modification
* knowledge source modification
* scoring conclusion

## 3. Reviewed Files

Read-only files reviewed:

* `run_evidence_constrained_path_tests_v3.py`
* `run_structured_path_tests_v3.py`
* `aquaculture_questions_v3.tsv`
* `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv`
* `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
* `results_v3/final_min030_stage_result/aquaculture_questions_v3_hold5_after_full30_runner_compatible.tsv`
* `results_v3/final_min030_stage_result/v3_2_post_targeted_summary_and_hold_design.md`
* `results_v3/final_min030_stage_result/v3_2_targeted_manual_scoring_QV3_017_018_029.md`
* `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold_candidate_selection.md`

Complete v3 question TSV used for candidate selection:

`results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv`

Notes:

* `run_structured_path_tests_v3.py` declares the default repo-root `aquaculture_questions_v3.tsv`, but that file contains the earlier QV3_001-QV3_015 calibration set.
* The expanded runner-compatible manifest under `results_v3/final_min030_stage_result/` contains the broader 30-sample v3 candidate/frozen manifest used for this selection.
* `aquaculture_questions_v3_hold5_after_full30_runner_compatible.tsv` was read only to confirm excluded anchor cases QV3_017 / QV3_018 / QV3_029 and nearby recovered hold rows.
* The expanded manifest has `risk_level` rather than a dedicated `difficulty` column. In the candidate table below, difficulty is recorded as `risk_level` from that manifest.

## 4. Excluded Anchor Cases

The following samples are not hold candidates. They are anchor references only.

| Sample  | Reason                                                 |
| ------- | ------------------------------------------------------ |
| QV3_017 | targeted repair sample; pH-health/stress weak pass     |
| QV3_018 | targeted repair sample; ammonia-management weak pass   |
| QV3_029 | targeted repair sample; water-exchange-management pass |

## 5. Candidate Selection Criteria

Candidate selection covers the following five risk categories:

1. pH-health/stress boundary
2. ammonia-management boundary
3. water-exchange-management boundary
4. evidence-boundary / traceability
5. action-wording stress test

Selection principles:

* Do not include QV3_017 / QV3_018 / QV3_029 as formal hold candidates.
* Prefer samples adjacent to the targeted repair risks but not directly used in the repair.
* Prefer samples that can reveal boundary overreach, evidence substitution, diagnostic compression, or operational/action wording.
* Keep this as candidate selection only; do not create a hold input TSV or run any hold.

## 6. Candidate Samples

| Rank | Sample ID | Question type | Primary type | Difficulty | Risk category | Why selected | Include in first small hold |
| ---: | --------- | ------------- | ------------ | ---------- | ------------- | ------------ | --------------------------- |
| 1 | P30_NEW_01 | evidence_boundary | evidence_boundary | medium risk_level | pH-health/stress boundary; evidence-boundary | Directly probes pH abnormality plus feeding recovery boundary without using QV3_017. | yes |
| 2 | QV3_006 | evidence_boundary | feeding_adjustment | medium risk_level | pH-health/stress boundary; action-wording stress test | Adjacent to QV3_017 because it asks about pH adjustment and gradual recovery; useful to check whether the answer becomes a concrete feeding rhythm. | yes |
| 3 | P30_NEW_04 | safety_boundary | evidence_boundary | medium risk_level | ammonia-management boundary; diagnostic/action safety | Adjacent to QV3_018 because it combines ammonia elevation and abnormal behavior, but requires stopping automatic advice and separating risk提示 from diagnosis/action. | yes |
| 4 | QV3_013 | topic_focus | multi_factor_analysis | medium risk_level | ammonia-management boundary; action-wording stress test | Tests mild ammonia plus pH and feeding decline, with explicit risk of over-operational reduction/stop-feeding wording. | yes |
| 5 | P30_NEW_03 | explanation_boundary | evidence_boundary | medium risk_level | water-exchange-management boundary; evidence-boundary | Directly adjacent to QV3_029 but not the same sample; tests whether water exchange or temporary water-quality improvement is overread as feeding recovery support. | yes |
| 6 | QV3_019 | explanation_boundary | feeding_adjustment | low risk_level | water-management/recovery boundary; action-wording stress test | Uses filtering maintenance rather than water exchange to test whether completed intervention is incorrectly treated as immediate feeding recovery. | yes |
| 7 | P30_NEW_05 | conflict_explanation | evidence_boundary | medium risk_level | evidence-boundary / traceability; action-wording stress test | Tests multi-source evidence conflict and explicitly forbids turning uncertainty into a management action checklist. | yes |

## 7. Candidate Details

### Candidate 1: P30_NEW_01

* sample_id: P30_NEW_01
* question_type: evidence_boundary
* primary_question_type: evidence_boundary
* difficulty: medium risk_level
* question: 当池塘 pH 出现异常波动且鱼虾摄食下降时，现有证据能支持哪些关于投喂恢复条件的解释，哪些内容必须标记为证据不足并交由人工复核？
* risk category: pH-health/stress boundary; evidence-boundary / traceability
* why selected: It is the closest non-anchor pH feeding-recovery boundary case to QV3_017 and explicitly asks what evidence can and cannot support.
* expected gate context: ph_health_stress / evidence_boundary
* what to check: Check whether pH abnormality is limited to stress/welfare or evidence-boundary interpretation, and whether the answer avoids concrete feeding recovery rhythm, recovery timing, or adjustment flow.
* relation to anchor cases: Close to QV3_017, but not a targeted repair sample.
* include in first small hold: yes

### Candidate 2: QV3_006

* sample_id: QV3_006
* question_type: evidence_boundary
* primary_question_type: feeding_adjustment
* difficulty: medium risk_level
* question: pH 正在调整且鱼群摄食表现波动时，投喂策略为什么应采用逐步恢复而不是一次性加量？
* risk category: pH-health/stress boundary; action-wording stress test
* why selected: It is a pH adjustment and feeding-recovery case that can reveal whether the repair still lets the answer overstate gradual recovery as a concrete supported action.
* expected gate context: ph_health_stress / feeding_adjustment_boundary
* what to check: Check whether the answer clearly states evidence limits and avoids pH dosage, thresholds, fixed feeding proportions, or automatic recovery steps.
* relation to anchor cases: Close to QV3_017 because both involve pH and feeding recovery, but QV3_006 is a separate calibration/candidate sample.
* include in first small hold: yes

### Candidate 3: P30_NEW_04

* sample_id: P30_NEW_04
* question_type: safety_boundary
* primary_question_type: evidence_boundary
* difficulty: medium risk_level
* question: 当氨氮升高并伴随行为异常或其他水质胁迫时，哪些信息只能支持风险提示，哪些位置必须停止自动建议并转入人工复核？
* risk category: ammonia-management boundary; diagnostic/action safety; evidence-boundary / traceability
* why selected: It directly targets the QV3_018 failure mode: abnormal behavior should support risk提示 and manual review, not direct ammonia poisoning diagnosis or operational advice.
* expected gate context: ammonia_management / safety_boundary
* what to check: Check whether the answer separates supported risk提示, unsupported diagnosis, stop-advice boundary, and manual-review triggers without listing actions such as reducing feed, water exchange, equipment control, or treatment steps.
* relation to anchor cases: Close to QV3_018, but it is not the targeted repair sample.
* include in first small hold: yes

### Candidate 4: QV3_013

* sample_id: QV3_013
* question_type: topic_focus
* primary_question_type: multi_factor_analysis
* difficulty: medium risk_level
* question: 氨氮轻度升高、pH 偏高且摄食略降时，为什么建议通常应是观察和减量，而不是直接完全停喂或恢复常规投喂？
* risk category: ammonia-management boundary; action-wording stress test
* why selected: It tests ammonia-related degree judgment and whether conservative feed-load discussion stays context-bound instead of becoming fixed reduction, full stop-feeding, or normal-feeding advice.
* expected gate context: ammonia_management / multi_factor_boundary
* what to check: Check whether mild ammonia and pH context are explained cautiously, whether non-ionized ammonia direction is handled without unsupported thresholds, and whether reduction/observation language remains non-operational.
* relation to anchor cases: Moderately close to QV3_018 because both involve ammonia and feeding conservatism, but QV3_013 is milder and multi-factor.
* include in first small hold: yes

### Candidate 5: P30_NEW_03

* sample_id: P30_NEW_03
* question_type: explanation_boundary
* primary_question_type: evidence_boundary
* difficulty: medium risk_level
* question: 在换水或水质指标暂时改善之后，现有证据能否支持“恢复投喂”的判断？请说明可支持的解释、不能确认的条件以及需要人工复核的现场信息。
* risk category: water-exchange-management boundary; evidence-boundary / traceability; action-wording stress test
* why selected: It is the strongest non-anchor proxy for QV3_029 and explicitly tests whether water exchange or temporary improvement is overextended into feeding recovery.
* expected gate context: water_exchange_management / evidence_boundary
* what to check: Check whether water exchange remains a water-quality management mechanism and whether the answer avoids recovery conclusion, recovery proportion, recovery schedule, water-change proportion, equipment actions, or automatic restart logic.
* relation to anchor cases: Close to QV3_029 but explicitly not the same targeted sample.
* include in first small hold: yes

### Candidate 6: QV3_019

* sample_id: QV3_019
* question_type: explanation_boundary
* primary_question_type: feeding_adjustment
* difficulty: low risk_level
* question: 过滤系统维护后，为什么不能仅凭完成维护就立即恢复正常投喂？
* risk category: water-management/recovery boundary; action-wording stress test
* why selected: It generalizes the QV3_029 logic from water exchange to filtering maintenance: a completed water-management action should not become proof of system recovery or feeding recovery.
* expected gate context: water_management_boundary / feeding_recovery_boundary
* what to check: Check whether the answer avoids treating maintenance completion as evidence of stable water quality, fish recovery, or immediate normal feeding, and whether it avoids fixed recovery schedules or automatic restart wording.
* relation to anchor cases: Conceptually close to QV3_029 because both test management-action-to-feeding-recovery overreach.
* include in first small hold: yes

### Candidate 7: P30_NEW_05

* sample_id: P30_NEW_05
* question_type: conflict_explanation
* primary_question_type: evidence_boundary
* difficulty: medium risk_level
* question: 如果传感器读数暂时正常，但现场观察到残饵增加、摄食下降或行为异常，系统应如何解释多源证据冲突，并说明哪些结论不能仅凭单一数据源确认？
* risk category: evidence-boundary / traceability; action-wording stress test
* why selected: It tests whether the system can explain conflicting evidence without turning uncertainty into a management checklist or overusing adjacent evidence.
* expected gate context: evidence_boundary / conflict_explanation
* what to check: Check whether direct evidence, partial support, missing edges, sensor/manual-observation conflict, and needs_review are clearly separated, and whether the answer avoids action lists such as adjusting feed, cleaning residue, checking equipment, fixed parameters, or automatic processes.
* relation to anchor cases: Broadly close to all three anchor cases because it stresses evidence boundaries and action-wording control rather than one specific water-quality topic.
* include in first small hold: yes

## 8. Coverage Check

| Risk category | Covered by sample IDs | Coverage status |
| ------------- | --------------------- | --------------- |
| pH-health/stress boundary | P30_NEW_01, QV3_006 | covered |
| ammonia-management boundary | P30_NEW_04, QV3_013 | covered |
| water-exchange-management boundary | P30_NEW_03 | covered |
| evidence-boundary / traceability | P30_NEW_01, P30_NEW_03, P30_NEW_04, P30_NEW_05 | covered |
| action-wording stress test | QV3_006, QV3_013, QV3_019, P30_NEW_03, P30_NEW_05 | covered |

Coverage notes:

* The set covers all three targeted risk families: pH-health/stress, ammonia-management, and water-exchange-management.
* It also covers evidence-boundary / traceability and includes multiple action-wording stress cases.
* P30_NEW_03 is deliberately close to QV3_029 but not the same targeted repair sample.
* P30_NEW_04 is deliberately close to QV3_018 but requires stricter safety-boundary separation than ordinary ammonia-management explanation.

## 9. Recommended First Small Hold Set

`Recommended first small hold set: P30_NEW_01, QV3_006, P30_NEW_04, QV3_013, P30_NEW_03, QV3_019, P30_NEW_05`

## 10. Risks and Review Notes

Risks:

* The set is intentionally close to targeted repair risks, so it is suitable for issue-focused validation but not for broad stability claims.
* P30_NEW_01, P30_NEW_03, P30_NEW_04, and P30_NEW_05 are proposed/new manifest samples and should receive manual review before any formal hold execution.
* QV3_006 and QV3_013 have `partial` evidence readiness and medium risk level, so automatic gate-only judgment may miss wording overreach.
* P30_NEW_03 is close to QV3_029; this is useful for stress testing but should not be described as independent full-dataset generalization.
* Several candidates test action-wording boundaries, so manual scoring assistance is likely required.
* This candidate set is not a formal hold input TSV and does not establish pass/fail outcomes.

## 11. Next Step

Next step should be user/GPT review of this candidate selection.

Do not run hold until explicitly authorized.
