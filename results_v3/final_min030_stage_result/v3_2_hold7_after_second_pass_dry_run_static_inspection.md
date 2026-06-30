# v3.2 Hold7 After Second-Pass Dry-Run Static Inspection

## 1. Scope

This file only reviews the second-pass after-modification dry-run/static output.

The dry-run did not call the API. It is not a formal hold7 rerun and does not produce a hold pass/fail conclusion.

This inspection checks prompt construction, gate/context detection, evidence ID formatting guard, safety-boundary primary evidence ID insertion, action-wording transformation constraints, topic-specific answer templates, internal language leakage guard, and blocked-ID status.

## 2. Command Boundary

* command included --dry-run
* command included --skip-dotenv
* no API call
* no formal hold
* no full hold
* no frozen30
* no baseline
* no code modification in this step
* no knowledge source modification

Command executed:

```zsh
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate

python run_evidence_constrained_path_tests_v3.py \
  --skip-dotenv \
  --dry-run \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --sample-ids P30_NEW_01,QV3_006,P30_NEW_04,QV3_013,P30_NEW_03,QV3_019,P30_NEW_05 \
  --output results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_after_second_pass_dry_run_output.md
```

## 3. Dry-Run Output

Dry-run output path:

`results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_after_second_pass_dry_run_output.md`

The output states `dry_run：是` and the model answer placeholder states that no model API was called.

## 4. Sample-Level Static Inspection

| Sample | Expected gate | Observed gate_context | blocked_ids_present_in_prompt | second-pass prompt constraints observed | Static inspection judgment |
| ------ | ------------- | --------------------- | ----------------------------- | --------------------------------------- | -------------------------- |
| P30_NEW_01 | ph_health_stress | ph_health_stress | no | exact-ID copy guard; composite-ID prohibition; pH-health/stress template; no pH-to-feeding-stability edge; no feeding recovery edge | pass_static |
| QV3_006 | ph_health_stress | ph_health_stress | no | action-wording transformation template; neutral phrases for “题中所述投喂调整做法 / 该类投喂结论 / 具体投喂安排 / 投喂条件是否已满足”; pH template | pass_static |
| P30_NEW_04 | ammonia_management | ammonia_management | no | five-section safety-boundary structure; section 1 requires `使用的证据编号：PV3_013；TV3_077；TV3_078`; internal language leakage guard | pass_static |
| QV3_013 | ammonia_management | ammonia_management | no | ammonia-management template; “减量 / 降低 / 停喂 / 立即” must be converted to evidence-boundary language | pass_static |
| P30_NEW_03 | water_exchange_management | water_exchange_management | no | water-exchange-management template; water exchange as water-quality management; not biological recovery; not feeding-condition satisfaction | pass_static |
| QV3_019 | filtering_maintenance_boundary | filtering_maintenance_boundary | no | filtering-maintenance template; maintenance completion not system recovery; system recovery not feeding-state recovery | pass_static |
| P30_NEW_05 | no targeted gate | none | no | conflict/evidence-boundary structure retained; no pH/ammonia/water-exchange/filtering mis-trigger | pass_static |

## 5. Second-Pass Constraint Check

* evidence ID citation formatting guard appeared in the prompt.
* composite-ID prohibition appeared, including `KV3_PV3_011`, `KV3_TV3_xxx`, and `PV3_TV3_xxx`.
* safety-boundary primary evidence ID insertion appeared for P30_NEW_04: `使用的证据编号：PV3_013；TV3_077；TV3_078`.
* action-wording transformation template appeared in the base prompt.
* pH-health/stress template appeared for P30_NEW_01 and QV3_006.
* ammonia-management template appeared for P30_NEW_04 and QV3_013.
* water-exchange-management template appeared for P30_NEW_03.
* filtering-maintenance boundary template appeared for QV3_019.
* internal language leakage guard appeared, including prohibitions on `allowed IDs`, `prompt`, `模型可见字段`, `内部约束`, `system instruction`, and `系统提示`.

Static note:

* The dry-run report still contains script-generated headings and metadata such as `allowed IDs`; this is outside the final model answer. The prompt itself now instructs that these internal terms must not appear in the final answer.

## 6. Blocked IDs Check

No sample showed `v3_2_blocked_ids_present_in_prompt=yes`.

| Sample | blocked_ids_present_in_prompt |
| ------ | ----------------------------- |
| P30_NEW_01 | no |
| QV3_006 | no |
| P30_NEW_04 | no |
| QV3_013 | no |
| P30_NEW_03 | no |
| QV3_019 | no |
| P30_NEW_05 | no |

No blocking static failure was found in the blocked-ID check.

## 7. Regression Guard Check

* P30_NEW_05 was not mis-triggered into pH/ammonia/water-exchange/filtering gates; observed `v3_2_gate_context` was `无`.
* QV3_029-related water-exchange-management constraints were not removed from the second-pass prompt construction; P30_NEW_03 still received the water-exchange-management template.
* The dry-run did not show any global semantic-detector loosening. The second-pass changes are prompt/template oriented and retain action-wording blocking language.
* `retry_on_invalid_ids` remained `否` in dry-run metadata, so invalid-ID retry is not default-enabled.
* The prompt prohibits malformed composite IDs and does not instruct silent normalization. The retry policy remains explicit and optional.

## 8. Static Risks

* The second-pass templates may be strong enough to make later API answers more rigid or less natural.
* API generation may still echo action terms despite the transformation instructions; this can only be checked in a later authorized API rerun.
* Primary evidence ID insertion may create a more mechanical section-1 format in P30_NEW_04, but it directly targets the previous primary-evidence omission.
* The internal leakage guard may flag some borderline meta-language if the model discusses evidence-number rules too literally.
* P30_NEW_05 has no static mis-trigger, but it should remain a regression guard in any later rerun.

## 9. Readiness Decision

All key expected gates triggered, all samples had `blocked_ids_present_in_prompt=no`, and the second-pass prompt constraints appeared in the dry-run output.

Readiness decision:

`Ready for user/GPT review before user manual after-second-pass API hold7 rerun.`

This is not a hold pass claim.
