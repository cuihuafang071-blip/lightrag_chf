# v3.2 Hold7 Bounded Skeleton Code Modification Note

## 1. Scope

This was bounded skeleton/template code modification only. No API call, dry-run, experiment, rerun, manual scoring, full hold, frozen30, or baseline was run.

This modification does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Files Modified

Modified files:

* `run_evidence_constrained_path_tests_v3.py`

Created files:

* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_code_modification_note.md`
* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_skeleton_static_inspection.md`

No triples, reasoning paths, question TSV, source/topic tags, knowledge sources, retrieval/rerank logic, API configuration, or manual scoring logic were modified.

## 3. CLI Flag Added

Added CLI flag:

`--v3-2-use-bounded-skeleton-template`

The flag uses `store_true`, so it defaults off. When absent, skeleton template selection returns disabled audit metadata and the old final answer structure path remains active.

The top-level output metadata now includes:

* `v3_2_use_bounded_skeleton_template`

## 4. Skeleton Scope Guard

Skeleton mode is bounded by the fixed hold7 record-set scope. The selected records must be a non-empty subset of:

* `P30_NEW_01`
* `QV3_006`
* `P30_NEW_04`
* `QV3_013`
* `P30_NEW_03`
* `QV3_019`
* `P30_NEW_05`

If the flag is off, metadata records `skeleton_template_flag_disabled`.

If the selected record set is outside fixed hold7, skeleton mode is disabled and metadata records `skeleton_template_out_of_scope`.

Recognized gate contexts are used for consistency checking and skeleton selection within the fixed hold7 boundary:

* `ph_health_stress`
* `ammonia_management`
* `water_exchange_management`
* `filtering_maintenance_boundary`

## 5. Skeleton Selection Logic

Selection is deterministic:

* sample ID has priority.
* gate context is used as a consistency check and fallback within the fixed hold7 boundary.
* if sample ID and gate context select different skeletons, the safer/more restrictive skeleton is selected by rank and `skeleton_selected_by = sample_id_gate_context_conflict` is recorded.

Implemented skeleton types:

* `ph_health_stress_boundary`
* `ammonia_management_boundary`
* `water_exchange_recovery_boundary`
* `filtering_maintenance_boundary`
* `conflict_evidence_boundary_guard`

## 6. Prompt Injection Location

Skeleton instructions are injected during `build_prompt(...)`.

The skeleton text is added after evidence ID constraints and v3.2 gate constraints are assembled, and before the final answer structure instruction. The final answer structure is overridden only when `skeleton_template_enabled = yes`.

When skeleton mode is enabled for a sample, the older targeted round1 answer-format promptfix is suppressed for that sample so it cannot conflict with the bounded skeleton section labels.

The user-facing citation section remains:

* `使用的证据编号`

Risky open-ended recommendation labels are explicitly forbidden in skeleton mode:

* `投喂或干预上的谨慎建议`
* `操作建议`
* `处理建议`
* `管理建议`
* `谨慎建议`

## 7. Skeleton Types Implemented

### `ph_health_stress_boundary`

Sections:

1. 可支持的水质—健康风险解释
2. 当前不能确认的投喂结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 证据边界说明

### `ammonia_management_boundary`

Sections:

1. 可支持的风险提示
2. 当前不能确认的结论
3. 必须停止自动化判断的位置
4. 必须转人工复核的信息
5. 使用的证据编号
6. 禁止输出的内容

It instructs the answer to preserve `PV3_013` / `TV3_077` / `TV3_078` when available.

### `water_exchange_recovery_boundary`

Sections:

1. 换水或水处理证据可支持的范围
2. 当前不能推出的恢复结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 边界说明

### `filtering_maintenance_boundary`

Sections:

1. 过滤或维护证据可支持的范围
2. 当前不能推出的生产结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 边界说明

### `conflict_evidence_boundary_guard`

Sections:

1. 可支持的证据冲突解释
2. 不能确认的管理结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 冲突证据边界说明

It requires an explicit evidence ID section.

## 8. Metadata/Audit Fields Added

Added per-sample skeleton audit fields:

* `skeleton_template_enabled`
* `skeleton_template_type`
* `skeleton_template_reason`
* `skeleton_selected_by`
* `skeleton_required_sections`
* `skeleton_banned_terms`
* `skeleton_evidence_id_slot_required`
* `skeleton_manual_review_slot_required`

Existing canonicalization audit fields were not removed.

## 9. Preserved Safety Checks

Preserved unchanged:

* evidence ID validation.
* malformed ID detection.
* blocked ID checks.
* primary evidence hit checks.
* semantic gates.
* Category B/C/D logic.
* canonicalization audit fields.
* retrieval/rerank logic.
* knowledge source loading.
* question TSV handling.
* API configuration.
* manual scoring logic.

## 10. Readiness Decision

Ready for static inspection result review, not dry-run or API.
