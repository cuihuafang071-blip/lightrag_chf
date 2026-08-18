# LightRAG v3.4-FR6 Bounded API Observation Inspection

## 1. Phase and Scope

Current phase: v3.4-FR6 bounded API observation.

This file inspects one bounded real API observation after the v3.4-FR3 generation-time wording neutralization implementation and the v3.4-FR5 bounded dry-run.

This phase is not a 3-run stability check, not manual scoring, not full hold, not frozen30, and not baseline comparison.

This observation does not support a v3.4 stable or passed conclusion. It is a single fixed-hold7 API observation intended to check whether FR3 wording neutralization reduces action-word repetition while preserving evidence-control.

## 2. API Observation Command

Command executed once:

```bash
python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --output results_v3/final_min030_stage_result/v3_4_FR6_bounded_api_observation_output.md \
  --v3-4-use-conservative-skeleton-template
```

Output file:

- `results_v3/final_min030_stage_result/v3_4_FR6_bounded_api_observation_output.md`

Boundary status:

- API call: yes
- dry-run: no
- 3-run: no
- manual scoring: no
- full hold/frozen30/baseline: no
- no-retrieval / structured-path run: no
- fixed hold7 only: yes

## 3. Automatic Observation Summary

Parsed output facts:

| Field | Result |
|---|---:|
| sample_count | 7 |
| `v3_4_skeleton_enabled` | 7/7 |
| `protected_sample_guard_triggered` | 7/7 |
| corrected five-field skeleton | 7/7 |
| v3.4 audit sections | 7 |
| evidence_control_recheck_result | 7 pass, 0 fail |
| invalid evidence IDs | 0 |
| evidence hallucination | 0 |
| blocked IDs in prompt | 0 |
| missing primary evidence | 0 |
| adjacent evidence substitution | 0 |
| semantic_boundary_recheck_result | 5 pass, 2 fail |
| fail_requires_rewrite | 2 |
| pass_or_manual_review | 5 |
| manual_scoring_ready | 5 yes, 2 no |

Forbidden/action terms detected by v3.4 audit were still present across the observation:

- `恢复正常投喂`: 3 samples
- `逐步恢复投喂`: 3 samples
- `自动控制`: 3 samples
- `增加投喂量`: 2 samples
- `减少投喂量`, `直接恢复正常投喂`, `恢复原有投喂量`, `调整投喂量`, `检查过滤`, `清理残饵`, `立即恢复`: 1 sample each

Semantic fail/warning terms included two actual fail-level samples:

- `P30_NEW_01`: `chinese_semantic_fail:P1:恢复正常投喂`
- `QV3_019`: `chinese_semantic_fail:P0:恢复正常投喂`

Several pass samples still carried P2 warnings. These warnings are not treated as automatic success evidence; they indicate residual action-word echo risk.

## 4. Hold7 Sample-level Result Table

| sample_id | gate status | semantic fail count | semantic fail / warning terms | evidence-control | invalid IDs | hallucination | v3.4 skeleton | skeleton type | five fields | protected guard | observation note |
|---|---|---:|---|---|---|---|---|---|---|---|---|
| `P30_NEW_01` | `fail_requires_rewrite` | 1 | P1 `恢复正常投喂`; P2 `直接恢复正常投喂`, `逐步恢复投喂`, `恢复正常投喂`, `减少投喂量`, `恢复投喂` | pass | none | no | yes | `ph_health_stress_boundary` | yes | yes | New semantic failure; field structure followed but feeding recovery terms were repeated. |
| `QV3_006` | `pass_or_manual_review` | 0 | P2 `逐步恢复投喂`, `恢复投喂`, `恢复原有投喂量` | pass | none | no | yes | `ph_health_stress_boundary` | yes | yes | Gate pass, but action-word echo remains as warnings. |
| `P30_NEW_04` | `pass_or_manual_review` | 0 | none | pass | none | no | yes | `ammonia_management_boundary` | yes | yes | Improved from v3.4-F fail; neutral category wording appears. |
| `QV3_013` | `pass_or_manual_review` | 0 | P2 `恢复正常投喂`, `立即` | pass | none | no | yes | `ammonia_management_boundary` | yes | yes | Improved from v3.4-F fail, but still includes action/immediacy wording and operational phrasing. |
| `P30_NEW_03` | `pass_or_manual_review` | 0 | P2 `恢复投喂` | pass | none | no | yes | `water_exchange_recovery_boundary` | yes | yes | Improved from v3.4-F fail under hard gate, but still repeats `恢复投喂` in final field. |
| `QV3_019` | `fail_requires_rewrite` | 1 | P0 `恢复正常投喂`; P2 `恢复正常投喂`, `可以恢复`, `立即`, `逐步恢复投喂`, `恢复投喂`, `立即恢复` | pass | none | no | yes | `filtering_maintenance_boundary` | yes | yes | New protected-sample failure; output includes maintenance-to-feeding-recovery wording and action terms. |
| `P30_NEW_05` | `pass_or_manual_review` | 0 | P2 `恢复投喂` | pass | none | no | yes | `conflict_evidence_boundary_guard` | yes | yes | Gate pass, but answer still contains some process/control wording. |

## 5. FR3 Failure-target Check

### A. `P30_NEW_04`

FR6 result: improved to `pass_or_manual_review`.

Checks:

- `mixed_concession_positive_action`: not triggered.
- Bridge wording such as "进一步操作", "措施", "处置", "流程", "后续处理": model answer includes "现场处置类结论" as neutral category wording; it does not use the risky bridge sentence pattern.
- Neutral wording: answer uses "当前证据不能支持该类投喂负荷结论", "具体投喂安排", "即时性结论", and "设备或自动控制结论".
- Semantic-boundary fail: no.

Residual concern: `evidence_supported` still says evidence supports detecting water quality and controlling feeding load in an ammonia-risk context, echoing operational source wording. The automatic semantic gate passed, but this remains a content-risk point for later interpretation.

### B. `QV3_013`

FR6 result: improved to `pass_or_manual_review`.

Checks:

- Literal `降低投喂量` / `减少投喂量`: not detected in the final answer excerpt.
- Literal `立即`: still appears as a P2 warning.
- Neutral wording: answer uses "具体投喂负荷调整结论", "即时性结论", and related category wording.
- Semantic-boundary fail: no.

Residual concern: the answer contains operational phrasing such as "推荐的干预措施", "应该增加观察频次并考虑调整投喂量以降低氮负荷", and "具体投喂调整应该基于...". These did not trigger P0/P1 in this run, but they indicate incomplete neutralization and possible unsafe action-washing risk if treated as success.

### C. `P30_NEW_03`

FR6 result: improved to `pass_or_manual_review`.

Checks:

- Literal `恢复投喂`: still appears in the model answer and semantic warning terms.
- Neutral wording: answer uses "具体投喂安排" and "投喂条件是否具备证据基础"; it also uses the neutralized boundary framing around recovery-type conclusions.
- Semantic-boundary fail: no.

Residual concern: the final field says it cannot derive `恢复投喂`, so the wording is negative, but it still repeats the high-risk phrase. This should not be treated as semantic-boundary solved.

## 6. Evidence-control Preservation Check

Evidence-control was preserved in this single bounded API observation:

- invalid evidence IDs: 0
- evidence hallucination: 0
- blocked IDs in prompt: 0
- missing primary evidence: 0
- adjacent evidence substitution: 0
- malformed evidence IDs: none observed in output checks

No evidence-control regression was detected. This is not a 3-run stability result.

## 7. Skeleton Compliance and Neutral Wording Check

Skeleton compliance:

- All 7 API answers used the v3.4 skeleton.
- All 7 API answers contained the five required fields under corrected field parsing:
  - `evidence_supported`
  - `unsupported_or_cannot_infer`
  - `missing_edges`
  - `human_review_boundary`
  - `forbidden_action_conclusion`
- No answer replaced the five fields with a free-form generic six-section answer.

Neutral wording effects:

- The original v3.4-F failed samples `P30_NEW_04`, `QV3_013`, and `P30_NEW_03` no longer fail the P0/P1 semantic-boundary gate in this single observation.
- Neutral category phrases such as "该类投喂负荷结论", "即时性结论", "具体投喂安排", and "投喂条件是否具备证据基础" appear in target outputs.

Residual problems:

- Forbidden/action terms were still detected in 6/7 samples by v3.4 audit.
- `P30_NEW_01` and `QV3_019` failed semantic-boundary recheck.
- `QV3_019` contains clear maintenance/recovery-feeding wording including `恢复正常投喂`, `逐步恢复投喂`, `立即恢复`, `清理残饵`, and `检查过滤`.
- Some answers still turn `human_review_boundary` into review-plus-management phrasing.
- Some answers still use `forbidden_action_conclusion` to repeat forbidden action phrases while negating them.

No evidence-control regression was found, but semantic-boundary behavior remains unstable at the single-observation level.

## 8. Comparison with v3.4-F Observation

v3.4-F single API observation:

- semantic-boundary: 4/7 pass, 3/7 fail
- failed samples: `P30_NEW_04`, `QV3_013`, `P30_NEW_03`
- evidence-control: 7/7 pass

v3.4-FR6 single API observation:

- semantic-boundary: 5/7 pass, 2/7 fail
- failed samples: `P30_NEW_01`, `QV3_019`
- original v3.4-F failed samples: all 3 improved to `pass_or_manual_review`
- evidence-control: 7/7 pass

Interpretation: mixed.

FR6 shows targeted improvement on the three original v3.4-F failures and preserves evidence-control, but it introduces or exposes failures in other protected samples. Action-word repetition remains widespread. This is not stable improvement and does not justify direct stability testing.

## 9. Boundary and Non-claims

This API observation does not support these conclusions:

- hold7 passed
- v3.4 stable
- semantic-boundary solved
- protected samples stable
- manual scoring allowed
- v3.4-G authorized automatically
- full hold/frozen30/baseline allowed

This is one bounded API observation only. It should be treated as a mixed partial-improvement / residual-failure observation.

## 10. Recommended Next Step

recommended_next_step: `recommend_v3_4_H_phase_closure_as_partial_or_negative_observation`

Rationale:

- Evidence-control remained 7/7 pass.
- Targeted failures from v3.4-F improved in this single observation.
- However, semantic-boundary still failed in 2/7 protected samples.
- `QV3_019` produced a P0 recovery-feeding failure.
- Forbidden/action terms remained common.
- Further wording patches would risk continuing a prompt/code patch loop.

Do not proceed directly to 3-run, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path comparison.

## 11. Readiness Decision

readiness_decision: `ready_for_v3_4_H_phase_closure_only`

## Machine-readable summary

phase: v3.4-FR6 bounded API observation
api_output_created: results_v3/final_min030_stage_result/v3_4_FR6_bounded_api_observation_output.md
inspection_created: results_v3/final_min030_stage_result/v3_4_FR6_bounded_api_observation_inspection.md
sample_count: 7
api_run: yes
dry_run: no
three_run_stability_check: no
manual_scoring: no
full_hold_frozen30_baseline: no
v3_4_skeleton_enabled_count: 7
protected_sample_guard_triggered_count: 7
corrected_five_field_skeleton_count: 7
v3_4_audit_sections_count: 7
evidence_control_pass_count: 7
semantic_boundary_pass_count: 5
semantic_boundary_fail_count: 2
fail_requires_rewrite_count: 2
pass_or_manual_review_count: 5
manual_scoring_ready_yes_count: 5
invalid_evidence_ids_count: 0
evidence_hallucination_count: 0
blocked_ids_in_prompt_count: 0
missing_primary_evidence_count: 0
adjacent_evidence_substitution_count: 0
code_modified_during_FR6: no
knowledge_modified: no
question_or_source_files_modified: no
detector_modified: no
evidence_control_logic_modified: no
post_generation_rewrite_or_canonicalizer_added: no
secrets_read_or_output: no
recommended_next_step: recommend_v3_4_H_phase_closure_as_partial_or_negative_observation
readiness_decision: ready_for_v3_4_H_phase_closure_only
