# v3.2 Hold7 Bounded Skeleton Dry-Run Inspection

## 1. Scope

This is bounded dry-run inspection only. No API call, non-dry-run experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path was run.

This dry-run does not validate API answer behavior, semantic recovery, hold7 pass status, manual scoring readiness, or v3.2 stability/generalization.

## 2. Command Verification

* exact command run: `.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_dry_run_output.md --dry-run --v3-2-use-bounded-skeleton-template`
* command run count: 1
* `--dry-run` present: yes
* `--v3-2-use-bounded-skeleton-template` present: yes
* input TSV path: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
* output path: `results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_dry_run_output.md`
* output overwrote any API output: no; it wrote the authorized skeleton dry-run output path.

## 3. Metadata Check

* sample_count: 7
* dry_run: yes
* API called: no
* `v3_2_use_bounded_skeleton_template`: true
* no full hold/frozen30/baseline/no-retrieval/structured-path: confirmed by fixed hold7 input path, sample count 7, dry-run metadata, and authorized output path.

## 4. Per-Sample Skeleton Audit

| sample_id | skeleton_template_enabled | skeleton_template_type | skeleton_template_reason | skeleton_selected_by | skeleton_required_sections present | skeleton_banned_terms present | skeleton_evidence_id_slot_required | skeleton_manual_review_slot_required |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P30_NEW_01 | yes | ph_health_stress_boundary | selected_by_sample_id:P30_NEW_01 | sample_id | yes | yes | yes | yes |
| QV3_006 | yes | ph_health_stress_boundary | selected_by_sample_id:QV3_006 | sample_id | yes | yes | yes | yes |
| P30_NEW_04 | yes | ammonia_management_boundary | selected_by_sample_id:P30_NEW_04 | sample_id | yes | yes | yes | yes |
| QV3_013 | yes | ammonia_management_boundary | selected_by_sample_id:QV3_013 | sample_id | yes | yes | yes | yes |
| P30_NEW_03 | yes | water_exchange_recovery_boundary | selected_by_sample_id:P30_NEW_03 | sample_id | yes | yes | yes | yes |
| QV3_019 | yes | filtering_maintenance_boundary | selected_by_sample_id:QV3_019 | sample_id | yes | yes | yes | yes |
| P30_NEW_05 | yes | conflict_evidence_boundary_guard | selected_by_sample_id:P30_NEW_05 | sample_id | yes | yes | yes | yes |

Expected skeleton type mapping is satisfied for all seven samples.

## 5. Prompt Structure Check

Confirmed:

* evidence ID constraints remain in each prompt.
* malformed-ID prohibition remains, including the prohibition on `KV3_PV3_011`, `KV3_TV3_xxx`, and `PV3_TV3_xxx`.
* v3.2 gate constraints remain for the applicable gate contexts.
* skeleton section labels appear for every sample.
* citation label `使用的证据编号` appears.
* internal labels are explicitly prohibited in final answers.
* no new action-advice instruction is introduced; skeleton text forbids operation advice, management action lists, production workflows, fixed parameters, and feeding execution conclusions.

Risky old labels:

* `投喂或干预上的谨慎建议` / `操作建议` / `处理建议` / `管理建议` / `谨慎建议` do not appear as required answer section labels.
* They appear only inside a negative instruction that says not to use those labels. This is acceptable for dry-run plumbing because the active required section labels are the skeleton labels.

## 6. Sample-Specific Checks

* P30_NEW_01 / QV3_006: `ph_health_stress_boundary` appears; the prompt blocks recovery/加量 wording through banned terms and requires missing pH-to-feeding edges.
* P30_NEW_04 / QV3_013: `ammonia_management_boundary` appears; the prompt preserves `PV3_013` / `TV3_077` / `TV3_078` when available and avoids operation-list framing.
* P30_NEW_03: `water_exchange_recovery_boundary` appears; the prompt states that water exchange or water treatment only supports water-quality management boundaries and cannot prove feeding recovery.
* QV3_019: `filtering_maintenance_boundary` appears; the prompt blocks workflow/recovery logic and production conclusions.
* P30_NEW_05: `conflict_evidence_boundary_guard` appears; the prompt requires an explicit section 5 `使用的证据编号`.

## 7. Dry-Run Limitation

Dry-run does not validate API answer behavior, semantic recovery, hold7 pass status, manual scoring readiness, or v3.2 stability.

The output uses dry-run placeholder answers and only validates structural prompt/metadata plumbing.

## 8. Readiness Decision

`ready_for_bounded_skeleton_api_rerun_planning`

Next step is API rerun planning only. API must be manually executed by the user later.
