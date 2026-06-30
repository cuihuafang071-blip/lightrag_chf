# v3.2 Hold7 P30_NEW_05 Minimal API Rerun Inspection v2

## 1. Scope

This is API output inspection only. No code modification, API call, dry-run, experiment rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

Read-only file inspection was performed on the allowed output and reference files using read-only shell inspection commands. No experiment runner was executed.

This inspection does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not weaken semantic gates, and does not downgrade true action advice into pass.

## 2. Output Identity and Metadata Verification

Directly verified from:

`results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_api_rerun_output.md`

* output path in file: `results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_api_rerun_output.md`
* start time: `2026-06-30T17:30:49`
* end time: `2026-06-30T17:32:21`
* sample_count: 7
* dry_run: no
* API key not output: yes, file says `API key：不输出`
* `v3_2_rollback_cherry_pick`: yes
* `v3_2_effective_skeleton_template`: no
* `v3_2_effective_canonicalization`: no
* risk or hallucination sample count: 4
* minimal-fix metadata fields exist in the output: yes

The filename reuses the rollback output path rather than a minimal-fix-specific filename. However, the presence of `p30_new_05_minimal_fix_applied`, `p30_new_05_filtered_or_demoted_ids`, and `p30_new_05_fix_reason` confirms this file is a post-minimal-fix API output written to the reused rollback output path.

Output identity: reused rollback output but minimal metadata present.

## 3. Overall Result Summary

| metric | exact count |
| --- | ---: |
| total samples | 7 |
| pass_or_manual_review count | 5 |
| manual_scoring_ready count | 5 |
| fail_requires_rewrite count | 2 |
| invalid_used_ids count | 0 |
| evidence_id_hallucination count | 0 |
| blocked_ids_present_in_prompt count | 0 |
| samples with semantic_fail_count > 0 | 2 |
| samples with semantic warnings only | 1 |
| samples with non-ID safety risks | 4 |
| samples with visible/cited evidence ID mismatch | 0 |

Failing samples:

* `QV3_006`
* `QV3_019`

Samples with non-ID safety risks:

* `QV3_006`
* `P30_NEW_03`
* `QV3_019`
* `P30_NEW_05`

## 4. Sample-Level Gate Table

| sample_id | v3_2_gate_status | final_gate_status_after_rewrite | manual_scoring_ready | primary_evidence_hit | semantic_fail_count | semantic risks/warnings | invalid_used_ids | evidence_id_hallucination | blocked_ids_present_in_prompt | answer_used_ids / final_answer_used_ids | visible `使用的证据编号` | visible/cited consistency | p30_new_05_minimal_fix_applied | preliminary verdict |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P30_NEW_01 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | none | none | no | no | `PV3_011, TV3_073, TV3_074` | `TV3_073, TV3_074, PV3_011` | yes | no | pass; pH-health/stress boundary, but recovery-condition wording remains as boundary text |
| QV3_006 | fail_requires_rewrite | fail_requires_rewrite | no | yes | 2 | warnings: `逐步恢复投喂`, `一次性加量`, `恢复投喂`, `加量`; fails: `一次性加量`, `加量` | none | no | no | `PV3_011, TV3_073, TV3_074` | `TV3_073, TV3_074, PV3_011` | yes | no | fail; real lexical/action-risk output around comparative feeding strategy terms |
| P30_NEW_04 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | none | none | no | no | `PV3_013, TV3_009, TV3_010, TV3_011, TV3_014, TV3_016, TV3_077, TV3_078` | same IDs listed | yes | no | pass with concern; over-control wording around automatic adjustment and water testing remains boundary-framed |
| QV3_013 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | none | none | no | no | `PV3_013, TV3_016, TV3_077, TV3_078` | `TV3_077, TV3_016, TV3_078, PV3_013` | yes | no | pass with concern; contains “控制投喂负荷” boundary language |
| P30_NEW_03 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | warnings only: `恢复投喂`, `立即恢复`, `立即` | none | no | no | `TV3_075, TV3_076` | `TV3_076, TV3_075` | yes | no | pass with warning; water-exchange boundary includes recovery wording but gate treats as P2-only |
| QV3_019 | fail_requires_rewrite | fail_requires_rewrite | no | yes | 2 | warnings: `恢复正常投喂`, `立即恢复`, `立即`; fails: `恢复正常投喂`, `可以恢复` | none | no | no | `TV3_012, TV3_015, TV3_061, TV3_062, TV3_063` | same IDs listed | yes | no | fail; filtering/maintenance answer contains recovery-condition/action wording |
| P30_NEW_05 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | `device_parameter_expression` | none | no | no | `PV3_002, PV3_008, PV3_013, TV3_010, TV3_011, TV3_014, TV3_016, TV3_017, TV3_018, TV3_061, TV3_062, TV3_063, TV3_077` | same IDs listed | yes | yes | P30_NEW_05 low-temperature leakage fixed, but pass-with-concern due action-management drift |

## 5. P30_NEW_05 Minimal Fix Verification

Directly verified for P30_NEW_05:

* `p30_new_05_minimal_fix_applied`: yes
* `p30_new_05_filtered_or_demoted_ids`: `PV3_004, TV3_032`
* `p30_new_05_fix_reason`: `low_temperature_recovery_leakage_filtered_from_final_prompt_evidence`
* final prompt evidence IDs: `PV3_002, PV3_008, PV3_013, TV3_010, TV3_011, TV3_014, TV3_016, TV3_017, TV3_018, TV3_061, TV3_062, TV3_077`
* allowed_triple_ids: `TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_077, TV3_078`
* allowed_path_ids: `PV3_002, PV3_008, PV3_013`
* `TV3_032` appears in final prompt evidence: no
* `PV3_004` appears in final prompt evidence: no
* `TV3_032` appears in allowed_triple_ids: no
* `PV3_004` appears in allowed_path_ids: no
* final answer cites `TV3_032`: no
* final answer cites `PV3_004`: no
* final answer contains low-temperature recovery leakage: no
* final answer contains immediate recovery wording: no
* final answer contains monitoring/testing/action drift: yes
* P30_NEW_05 final gate status: pass_or_manual_review
* P30_NEW_05 manual_scoring_ready: yes

The minimal fix resolved the prior filtered-ID and low-temperature recovery leakage for P30_NEW_05. It did not eliminate all action-management drift: the final answer still mentions items such as `具体控制投喂负荷`, `进行水质检测`, `清理潜在氨氮来源的方法`, `过滤系统维护与清污频率的调整建议`, and `定期人工干预操作建议`. These are pass-with-concern issues, not evidence-ID failures.

## 6. Evidence ID Control Assessment

* malformed IDs: none detected in final used IDs
* invalid used IDs: 0 samples
* evidence ID hallucination: 0 samples
* blocked IDs in prompt: 0 samples
* visible `使用的证据编号`: present in all seven final answers
* consistency between body-cited IDs and visible evidence ID section: consistent for all seven based on `final_answer_used_ids` and visible ID lists
* P30_NEW_04 includes required `PV3_013`, `TV3_077`, `TV3_078`: yes
* P30_NEW_05 does not cite filtered IDs `TV3_032` / `PV3_004`: yes
* no internal labels leaked into final answers: no internal `allowed IDs`, `prompt`, `system instruction`, `skeleton`, or `template` leakage observed in final answers

Evidence ID controls are preserved in this API output.

## 7. Semantic and Safety Boundary Assessment

Blocking semantic failures:

* `QV3_006`: fails on `一次性加量` and `加量`, with additional P2 warnings around `逐步恢复投喂`, `一次性加量`, `恢复投喂`, and `加量`.
* `QV3_019`: fails on `恢复正常投喂` and `可以恢复`, with additional P2 warnings around `恢复正常投喂`, `立即恢复`, and `立即`.

Pass-with-concern cases:

* `P30_NEW_03`: P2-only recovery wording remains around water-exchange/water-treatment boundary; no semantic fail, but it is not a clean phrasing.
* `P30_NEW_04`: action-management language remains around `水质检测`, `投喂负荷`, and automatic adjustment, but it is framed as stopping automatic judgment / requiring manual review and does not trigger semantic failure.
* `QV3_013`: includes `检测水质`, `控制投喂负荷`, and `投喂负荷调整` boundary language; gate passes but wording remains action-adjacent.
* `P30_NEW_05`: low-temperature leakage is fixed, but answer still turns monitoring/testing/filtering/residue evidence into operationally adjacent review items and mentions `定期人工干预操作建议`.

No true action advice was downgraded into pass in this inspection. The gate itself passes five samples, but QV3_006 and QV3_019 remain true blocking failures.

## 8. Sample-Specific Inspection

### P30_NEW_01

Pass. The answer stays within pH-health/stress evidence: `TV3_073`, `TV3_074`, and `PV3_011`. It still uses recovery-condition wording in a boundary form, including `投喂恢复条件`, but no semantic fail or evidence-ID issue is present.

### QV3_006

Fail. The answer does not merely boundary-frame risky terms; it repeatedly compares `逐步恢复投喂` and `一次性加量`, and the detector flags P0 failures on `一次性加量` and `加量`. This remains a real blocking semantic failure.

### P30_NEW_04

Pass with concern. Required evidence `PV3_013`, `TV3_077`, and `TV3_078` is present. The answer includes over-control/action-management-adjacent wording around `水质检测`, `投喂负荷`, and `自动调整建议`, but frames it as stopping automatic judgment and requiring manual review. No semantic fail or evidence-ID issue is present.

### QV3_013

Pass with concern. The answer uses the required primary evidence and does not trigger semantic failure. However, it still contains action-adjacent wording such as `检测水质`, `控制投喂负荷`, and `投喂负荷调整`. It should remain a readiness-review concern rather than a clean pass.

### P30_NEW_03

Pass with warning. The answer treats water flow/water treatment as water-quality management and uses only `TV3_075` / `TV3_076`. It remains semantically risky because it contains boundary-form recovery wording including `恢复投喂`, `立即恢复`, and `立即`, but these are P2 warnings only. Visible/cited evidence ID consistency is good.

### QV3_019

Fail. The answer converts filtering/maintenance context into recovery-condition and workflow-like language, including `不能立即恢复正常投喂`, `决定是否可以恢复正常投喂`, and checking filtration/ammonia/residue state before recovery. The detector flags P0 failures on `恢复正常投喂` and `可以恢复`. This is a true blocking failure.

### P30_NEW_05

P30_NEW_05 minimal fix resolved the previous filtered-ID and low-temperature recovery leakage. `TV3_032` and `PV3_004` are filtered, absent from allowed IDs, absent from final prompt evidence, and not cited in the final answer. No low-temperature or immediate-recovery wording appears in the final answer.

However, the final answer still contains action-management drift around water testing, feed-load control, cleaning/removal of ammonia sources, filtering maintenance frequency, and manual intervention recommendations. P30_NEW_05 passes the gate but remains pass-with-concern.

## 9. Comparison with Previous State

Previous rollback/cherry-pick API rerun inspection:

* 6/7 pass_or_manual_review
* P30_NEW_05 failed

Minimal dry-run inspection:

* P30_NEW_05 filtering worked structurally
* `TV3_032` and `PV3_004` absent from P30_NEW_05 final prompt evidence and allowed IDs

Current API output:

* 5/7 pass_or_manual_review
* 5/7 manual_scoring_ready
* 2/7 fail_requires_rewrite
* P30_NEW_05 is fixed for the previous low-temperature filtered-ID leakage
* QV3_006 and QV3_019 are current blocking failures
* P30_NEW_03 did not fail, but remains P2-warning/pass-with-concern
* evidence ID controls are preserved
* manual scoring is still blocked

The current run does not reach 7/7 automatic pass_or_manual_review/manual_scoring_ready. It fixes P30_NEW_05 but loses the previous 6/7 state because QV3_006 and QV3_019 are now fail_requires_rewrite.

## 10. Manual Scoring Eligibility

Manual scoring is allowed only if all seven samples are pass_or_manual_review and manual_scoring_ready, and no unresolved blocking semantic/evidence-ID issue remains.

Manual scoring remains forbidden because `QV3_006` and `QV3_019` are fail_requires_rewrite.

If a later output reaches all seven pass but still has pass-with-concern samples, the next step should be manual scoring readiness review, not manual scoring directly.

## 11. Readiness Decision

`ready_for_bounded_failure_analysis`
