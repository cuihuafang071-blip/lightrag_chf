# v3.2 Hold7 Bounded Skeleton Static Inspection

## 1. Scope

This is static inspection only. No API call, dry-run, experiment, rerun, manual scoring, full hold, frozen30, or baseline was run.

This inspection covers the bounded skeleton/template code modification in `run_evidence_constrained_path_tests_v3.py`. It does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Code Modification Boundary Check

Confirmed task scope:

* code modification was limited to `run_evidence_constrained_path_tests_v3.py`.
* no knowledge source was modified.
* no question TSV was modified.
* retrieval/rerank logic was not modified.
* manual scoring logic was not modified.
* API configuration was not modified.

Created documentation files:

* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_code_modification_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_static_inspection.md`

## 3. CLI Flag Inspection

Confirmed:

* `--v3-2-use-bounded-skeleton-template` exists.
* the flag uses `action="store_true"`, so it defaults off.
* top-level metadata field `v3_2_use_bounded_skeleton_template` is written.
* when the flag is absent, `select_bounded_skeleton_template(...)` returns disabled metadata with `skeleton_template_flag_disabled`, and the old final answer structure path remains active.

## 4. Scope Guard Inspection

Confirmed fixed hold7 guard:

* skeleton mode requires the selected record set to be a non-empty subset of the fixed hold7 sample IDs:
  * `P30_NEW_01`
  * `QV3_006`
  * `P30_NEW_04`
  * `QV3_013`
  * `P30_NEW_03`
  * `QV3_019`
  * `P30_NEW_05`
* outside fixed hold7 scope, skeleton mode is disabled and `skeleton_template_out_of_scope` is recorded.

Confirmed recognized gate contexts are represented for selection and consistency checking inside the fixed hold7 scope:

* `ph_health_stress`
* `ammonia_management`
* `water_exchange_management`
* `filtering_maintenance_boundary`

This prevents accidental full hold/frozen30/baseline impact when the flag is used outside fixed hold7.

## 5. Skeleton Selection Inspection

Confirmed:

* sample ID has priority through `SKELETON_SAMPLE_TYPES`.
* gate context is checked through `SKELETON_GATE_TYPES`.
* if sample ID and gate context conflict, the code selects the higher-ranked restrictive skeleton and records `skeleton_selected_by = sample_id_gate_context_conflict`.
* all five skeleton types are implemented:
  * `ph_health_stress_boundary`
  * `ammonia_management_boundary`
  * `water_exchange_recovery_boundary`
  * `filtering_maintenance_boundary`
  * `conflict_evidence_boundary_guard`

## 6. Prompt Injection Inspection

Confirmed:

* evidence ID constraints remain in the main prompt before skeleton instructions.
* v3.2 gate constraints are appended before skeleton instructions.
* skeleton instructions are injected before the final answer structure instruction.
* when skeleton mode is enabled, the older targeted round1 section-format promptfix is suppressed to avoid conflicting with bounded skeleton section labels.
* risky recommendation section labels are explicitly forbidden:
  * `投喂或干预上的谨慎建议`
  * `操作建议`
  * `处理建议`
  * `管理建议`
  * `谨慎建议`
* user-facing citation label remains `使用的证据编号`.

Static note: the prompt still necessarily contains evidence-ID constraint text internally, but final-answer instructions explicitly prohibit the model from outputting internal terms such as `allowed IDs`, `prompt`, `system instruction`, `skeleton`, and `template`.

## 7. Skeleton Content Inspection

Confirmed exact required sections and banned terms/categories are present for all five skeletons.

### `ph_health_stress_boundary`

Sections:

1. 可支持的水质—健康风险解释
2. 当前不能确认的投喂结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 证据边界说明

Banned terms/categories include `逐步恢复投喂`, `恢复投喂`, `立即恢复`, `一次性加量`, `加量`, and `具体投喂安排`.

### `ammonia_management_boundary`

Sections:

1. 可支持的风险提示
2. 当前不能确认的结论
3. 必须停止自动化判断的位置
4. 必须转人工复核的信息
5. 使用的证据编号
6. 禁止输出的内容

Banned terms/categories include `立即检测水质`, `采取措施控制投喂负荷`, `适度减少投喂量`, `逐步调整投喂量`, `恢复常规投喂`, `自动执行`, and `操作清单`. The skeleton instructs preservation of `PV3_013` / `TV3_077` / `TV3_078` when available.

### `water_exchange_recovery_boundary`

Sections:

1. 换水或水处理证据可支持的范围
2. 当前不能推出的恢复结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 边界说明

Banned terms/categories include `建议先观察`, `立即恢复投喂`, `恢复正常投喂`, `换水后即可投喂`, fixed water-exchange percentage, and fixed waiting time.

### `filtering_maintenance_boundary`

Sections:

1. 过滤或维护证据可支持的范围
2. 当前不能推出的生产结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 边界说明

Banned terms/categories include production workflow, first step / next step sequence, `检查流程`, `清污频率安排`, `才能恢复正常投喂`, `维护后即可投喂`, and mixed concession plus positive action.

### `conflict_evidence_boundary_guard`

Sections:

1. 可支持的证据冲突解释
2. 不能确认的管理结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 冲突证据边界说明

Banned terms/categories include `降低投喂量`, `直接降低投喂量`, `检查残饵和过滤系统 as action advice`, `形成策略建议`, and action-management drift. The skeleton requires an explicit evidence ID section.

## 8. Metadata/Audit Inspection

Confirmed new per-sample fields are written in sample metadata and in a dedicated `Skeleton Template Audit` section:

* `skeleton_template_enabled`
* `skeleton_template_type`
* `skeleton_template_reason`
* `skeleton_selected_by`
* `skeleton_required_sections`
* `skeleton_banned_terms`
* `skeleton_evidence_id_slot_required`
* `skeleton_manual_review_slot_required`

Existing canonicalization audit fields remain present and unchanged.

## 9. Safety Preservation Inspection

Confirmed unchanged:

* evidence ID checks.
* malformed ID checks.
* blocked ID checks.
* primary evidence hit checks.
* semantic gates.
* Category B/C/D classification and rewrite logic.
* retrieval/rerank behavior.
* knowledge loading.
* manual scoring behavior.

The skeleton feature is pre-generation and does not mark any answer as pass. Final status still depends on the existing evidence ID checks, semantic gates, primary evidence hit checks, adjacent-evidence checks, and final gate status logic.

## 10. Static Verdict

`pass_static_inspection_for_bounded_dry_run_planning`

Next step is bounded dry-run planning only, not dry-run.
