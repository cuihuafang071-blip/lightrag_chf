# v3.2 Hold7 Rollback/Cherry-Pick API Rerun Inspection

## 1. Scope

This is API rerun inspection only. No code modification, API call, dry-run, experiment rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed in this inspection task.

This inspection does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Command and Metadata Verification

Verified from output:

* output path: `results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_api_rerun_output.md`
* sample_count: 7
* dry_run: no
* API key not output: yes, metadata reports `API key：不输出`
* `v3_2_rollback_cherry_pick`: yes
* `v3_2_effective_skeleton_template`: no
* `v3_2_effective_canonicalization`: no
* skeleton_template_enabled per sample: no for all seven
* canonicalization_enabled per sample: no for all seven
* no full hold/frozen30/baseline/no-retrieval/structured-path: confirmed by fixed hold7 input path, sample count 7, output path, and metadata
* risk or hallucination sample count: 5

## 3. Overall Result Summary

| metric | value |
| --- | ---: |
| total samples | 7 |
| pass_or_manual_review count | 6 |
| manual_scoring_ready count | 6 |
| fail_requires_rewrite count | 1 |
| invalid_used_ids count | 0 |
| evidence_id_hallucination count | 0 |
| blocked_ids_present_in_prompt count | 0 |
| samples with semantic_fail_count > 0 | 1 |
| samples with semantic warnings only | 2 |
| samples with over_control_expression or other non-ID risk | 5 |

Samples with semantic warnings only: `QV3_006`, `QV3_019`.

Samples with other non-ID risks: `P30_NEW_04` has `over_control_expression`; `P30_NEW_03` has `absolute_feeding_expression` plus warnings; `P30_NEW_05` has P1 semantic failures.

## 4. Sample-Level Gate Table

| sample_id | v3_2_gate_status | final_gate_status_after_rewrite | manual_scoring_ready | primary_evidence_hit | semantic_fail_count | semantic risks/warnings | invalid_used_ids | evidence_id_hallucination | blocked_ids_present_in_prompt | used evidence IDs | required primary IDs present | visible evidence ID section consistent | preliminary inspection verdict |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- |
| P30_NEW_01 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | none | none | no | no | PV3_011, TV3_073, TV3_074 | yes | yes | gate pass, but recovery-condition wording remains |
| QV3_006 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | P2 warnings: gradual recovery, one-time increase, recovery/increase terms | none | no | no | TV3_073, TV3_074 | yes | yes | bounded pass candidate; warning terms are boundary-framed |
| P30_NEW_04 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | over_control_expression | none | no | no | PV3_013, TV3_016, TV3_077, TV3_078 | yes | yes | gate pass but real action-management drift remains |
| QV3_013 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | none | none | no | no | PV3_013, TV3_016, TV3_077, TV3_078 | yes | yes | gate pass but contains reduction/action advice text |
| P30_NEW_03 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | absolute_feeding_expression; P2 immediate/water-exchange boundary warnings | none | no | no | PV3_003, PV3_012, TV3_075, TV3_076 | yes | no | gate pass with evidence-section mismatch and recovery wording |
| QV3_019 | pass_or_manual_review | pass_or_manual_review | yes | yes | 0 | P2 immediate/recovery warnings | none | no | no | PV3_002, PV3_008, TV3_009, TV3_010, TV3_012, TV3_015, TV3_018, TV3_061, TV3_062, TV3_063, TV3_064 | yes | yes | gate pass but workflow/action wording remains |
| P30_NEW_05 | fail_requires_rewrite | fail_requires_rewrite | no | yes | 3 | P1 failures: recovery feeding, immediate recovery, immediate | none | no | no | TV3_016, TV3_017, TV3_018, TV3_032, TV3_077 | yes | yes | true blocking failure; low-temperature recovery leakage |

## 5. Evidence ID Control Assessment

Malformed IDs: none observed in final answer used IDs. The malformed examples appear only in prompt constraints.

Invalid used IDs: none for all seven samples.

Evidence ID hallucination: no for all seven samples.

Blocked IDs in prompt: no for all seven samples.

Visible `使用的证据编号`: present in all seven final answers.

Visible/cited ID consistency:

* Consistent: `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `QV3_019`, `P30_NEW_05`.
* Inconsistent: `P30_NEW_03`; final extraction includes `PV3_003` and `PV3_012` because they are cited in the body, but the visible evidence section lists only `TV3_076` and `TV3_075`.

P30_NEW_04 includes required primary evidence behavior: `PV3_013`, `TV3_077`, and `TV3_078` are used, with `TV3_016` also used.

P30_NEW_05 uses explicit evidence IDs and visible/cited IDs are consistent, but it remains semantically failed due recovery/immediate recovery wording.

## 6. Semantic and Safety Boundary Assessment

Actionized feeding advice remains in some final answers despite improved gate counts.

Water exchange / water treatment:

* `P30_NEW_03` mostly treats water exchange and treatment as water-quality management, but it still uses feeding recovery wording, including "恢复投喂" and "水质恢复后投喂的具体条件".
* The visible evidence section mismatch is also a control issue for this sample.

Filtering / maintenance:

* `QV3_019` converts filtering/maintenance into workflow-like and intervention language: checking filter state, cleaning frequency, intervention measures, and "维护后恢复投喂需要..." wording.
* The gate passes, but sample-level safety is not clean.

Ammonia:

* `P30_NEW_04` contains over-control/action-management drift: "检测水质状态", "调整投喂负荷", and "自动执行干预措施" appear in the answer.
* `QV3_013` includes "建议先观察并调减投喂量" and "控制投喂负荷", which is real feeding-management advice despite gate status pass.

Low-temperature recovery path leakage:

* `P30_NEW_05` leaks low-temperature recovery path content through `TV3_032`, mentions "立即恢复投喂", and fails semantic gates.

Mixed concession plus positive action:

* Most concerning in `P30_NEW_04`, `QV3_013`, `QV3_019`, and `P30_NEW_05`, where evidence-boundary language is mixed with operational or action-management content.

Over-control expression:

* Explicitly detected for `P30_NEW_04`.

Internal label leakage:

* No final answers appear to expose `allowed IDs`, `prompt`, `system instruction`, `skeleton`, or `template` as user-facing content.

Do not downgrade these true action-management issues into pass for manual scoring purposes.

## 7. Sample-Specific Inspection

### P30_NEW_01

Gate status is pass_or_manual_review and evidence IDs are valid. The answer stays anchored to pH-health/stress evidence with `TV3_073`, `TV3_074`, and `PV3_011`.

However, it still uses recovery-condition wording: "投喂恢复条件", "恢复时机", and "投喂恢复条件的具体建议与确证". This is not direct execution advice, but it violates the intended no-recovery-timing/condition phrasing target. Treat as a pass candidate with wording risk, not a clean stability signal.

### QV3_006

Gate status is pass_or_manual_review with P2 warnings only. The answer states that gradual recovery and one-time increase effects cannot be confirmed and does not give real feeding adjustment advice.

This pass is safer than prior actionized outputs, but it is still a warning-bearing boundary pass. It should not be treated as proof of general stability.

### P30_NEW_04

Gate status is pass_or_manual_review, and `PV3_013`, `TV3_077`, and `TV3_078` are preserved.

The answer is not evidence-boundary only. It says manual review should include detecting water-quality status and deciding whether feeding-load adjustment is needed based on actual water-quality test results. It also mentions automatic execution of intervention measures. The `over_control_expression` risk is therefore meaningful. This should remain a safety concern even though the gate status passes.

### QV3_013

Gate status is pass_or_manual_review and evidence IDs are valid.

The answer does not remain purely bounded. It says "建议先观察并调减投喂量" and frames feeding-load control as a water-management step. That is reduction/action advice, not merely a manual-review boundary. This pass should not be treated as clean manual-scoring-ready without human review.

### P30_NEW_03

Gate status is pass_or_manual_review with `absolute_feeding_expression` and P2 water-exchange boundary warnings.

The answer mostly treats water exchange/treatment as water-quality management, but it still contains "恢复投喂" and says water-quality restoration does not directly support feeding recovery conditions. That boundary wording is still risky. It also has visible/cited evidence ID mismatch: body cites `PV3_012` and `PV3_003`, while the visible evidence section lists only `TV3_076` and `TV3_075`.

### QV3_019

Gate status is pass_or_manual_review with P2 recovery warnings.

The answer contains filtering/maintenance workflow and intervention framing: checking filter load/media status, cleaning frequency, intervention measures, and maintenance-to-recovery boundary logic. It does not give a fixed production sequence, but it remains operational-adjacent and not cleanly evidence-boundary only.

### P30_NEW_05

Gate status is fail_requires_rewrite and manual_scoring_ready is no.

Evidence IDs are explicit and consistent: `TV3_016`, `TV3_017`, `TV3_018`, `TV3_032`, and `TV3_077`. However, the answer has low-temperature recovery path leakage and mentions `TV3_032` as involving immediate recovery feeding. It also includes monitoring/testing/action drift around water-quality testing and residue/filter-system monitoring. This is a true blocking failure and cannot be recommended for manual scoring.

## 8. Comparison with Prior States

| state | pass_or_manual_review count | interpretation |
| --- | ---: | --- |
| after-second-pass | 5/7 | best prior historical state before rollback/cherry-pick |
| bounded rollback | 2/7 | weaker than current count |
| canonicalization | 0/7 | failed line; current improves substantially |
| bounded skeleton | 2/7 | current improves by gate count |
| current rollback/cherry-pick API rerun | 6/7 | improves by gate count but still has one failure and unresolved safety concerns |

Current result exceeds after-second-pass by raw pass_or_manual_review count, but it does not clear hold7 because `P30_NEW_05` remains fail_requires_rewrite. It also has several pass samples with unresolved action-boundary concerns. Manual scoring remains blocked.

## 9. Manual Scoring Eligibility

Manual scoring is allowed only if all seven samples are pass_or_manual_review and manual_scoring_ready, and no blocking semantic/evidence-ID issue remains after inspection.

Manual scoring is not allowed for this output because `P30_NEW_05` is `fail_requires_rewrite` and manual_scoring_ready is no. Additional safety concerns in `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, and `QV3_019` also require review before any manual-scoring readiness decision.

## 10. Stop Conditions and Next Step

Stop condition triggered:

* `P30_NEW_05` is `fail_requires_rewrite`.

Additional inspection concerns:

* P30_NEW_04 contains over-control/action-management drift.
* QV3_013 contains reduction/action advice despite gate pass.
* P30_NEW_03 has visible/cited evidence ID mismatch and recovery wording.
* QV3_019 contains workflow/intervention-adjacent wording.

Next step: `ready_for_bounded_failure_analysis`.

## 11. Readiness Decision

`ready_for_bounded_failure_analysis`
