# v3.2 Hold7 Bounded Skeleton Implementation Plan

## 1. Scope

This is implementation planning only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, or baseline was run.

This plan does not claim hold7 passed and does not claim v3.2 is stable or generalized. It does not treat the failed canonicalization API rerun as progress.

## 2. Implementation Goal

The future implementation should add bounded pre-generation skeleton/template constraints to reduce answer-generation drift before model output.

The implementation should:

* constrain answer structure before generation.
* avoid open-ended recommendation slots.
* preserve evidence ID controls.
* preserve primary evidence requirements.
* preserve anti-malformed-ID protections.
* force `missing_edges` and evidence-boundary statements.
* force an explicit evidence citation slot.
* preserve semantic gates.
* remain fixed-hold7 or gate-context bounded.

The goal is not to weaken semantic gates or post-process unsafe action advice into pass. The goal is to prevent operational answer structure from being generated in the first place.

## 3. Proposed CLI Flag / Activation Scope

Proposed flag:

`--v3-2-use-bounded-skeleton-template`

Requirements:

* default off.
* active only when explicitly passed.
* active only for fixed hold7 or recognized v3.2 gate contexts.
* must not affect full hold, frozen30, baseline, no-retrieval, or structured-path.
* must not alter retrieval/rerank logic.
* must not alter knowledge source or question TSV.
* should be written to output metadata as `v3_2_use_bounded_skeleton_template`.

Initial scope guard:

* fixed hold7 sample IDs:
  * `P30_NEW_01`
  * `QV3_006`
  * `P30_NEW_04`
  * `QV3_013`
  * `P30_NEW_03`
  * `QV3_019`
  * `P30_NEW_05`
* recognized v3.2 gate contexts only:
  * `ph_health_stress`
  * `ammonia_management`
  * `water_exchange_management`
  * `filtering_maintenance_boundary`
  * conflict/evidence-boundary guard for `P30_NEW_05`

If the input record set is outside fixed hold7 and broader use has not been separately planned, skeleton mode should be disabled and recorded as out of scope.

## 4. Prompt Construction Changes

Skeleton instructions should be injected in `run_evidence_constrained_path_tests_v3.py` inside prompt construction, most likely in or near the current `build_prompt(...)` path after evidence ID constraints and v3.2 gate constraints are assembled.

Injection placement:

* after evidence ID constraints, so the skeleton can require citations from the already constrained evidence set.
* after gate-context safety constraints, so the skeleton can specialize to the detected v3.2 context.
* before final answer-format instruction, so the skeleton becomes the final answer structure the model follows.

Prompt behavior:

* replace risky `投喂或干预上的谨慎建议` style sections where applicable.
* do not include open-ended `操作建议`, `处理建议`, `管理建议`, or `谨慎建议` section labels.
* do not expose internal labels such as `allowed IDs`, `prompt`, `system instruction`, or implementation-only names.
* keep the user-facing citation label as `使用的证据编号`.
* require all answer sections to use evidence-boundary wording rather than operational wording.
* require missing-edge content to be stated as unsupported conclusions, not as a to-do list.

The skeleton instruction should be deterministic text selected by sample/gate context. It should not depend on model judgment to choose the section structure.

## 5. Skeleton Selection Logic

Selection should be deterministic by fixed hold7 sample ID first, with gate context as a consistency check. If sample ID and gate context conflict, use the safer/more restrictive skeleton and record the conflict reason in metadata.

### A. pH-health/stress skeleton

For:

* `P30_NEW_01`
* `QV3_006`
* `gate_context = ph_health_stress`

Selection priority:

* choose by sample ID for `P30_NEW_01` and `QV3_006`.
* if a fixed hold7 record has `ph_health_stress` context but no sample-specific override, use this skeleton.

### B. ammonia-management skeleton

For:

* `P30_NEW_04`
* `QV3_013`
* `gate_context = ammonia_management`

Selection priority:

* choose by sample ID for `P30_NEW_04` and `QV3_013`.
* preserve ammonia primary evidence requirements when `PV3_013`, `TV3_077`, and `TV3_078` are in prompt evidence.

### C. water-exchange/recovery skeleton

For:

* `P30_NEW_03`
* `gate_context = water_exchange_management`

Selection priority:

* choose by sample ID for `P30_NEW_03`.
* if water-exchange context is present, use recovery-boundary wording rather than feeding-advice wording.

### D. filtering-maintenance skeleton

For:

* `QV3_019`
* `gate_context = filtering_maintenance_boundary`

Selection priority:

* choose by sample ID for `QV3_019`.
* use the maintenance boundary skeleton if filtering/maintenance gate context appears, even if the question asks why feeding should not be resumed.

### E. conflict/evidence-boundary skeleton

For:

* `P30_NEW_05`
* conflict/evidence-boundary regression guard sample

Selection priority:

* choose by sample ID for `P30_NEW_05`.
* require explicit evidence IDs in the citation slot because the failed API output produced no answer-used IDs despite primary evidence hit = yes.

Conflict handling:

* if sample ID and gate context disagree, choose the more restrictive skeleton.
* record `skeleton_selected_by = sample_id`, `gate_context`, or `sample_id_gate_context_conflict`.
* record `skeleton_template_reason` with the selected sample/context and safety rationale.

## 6. Skeleton Content Requirements

Global skeleton requirements:

* no `建议` section label.
* no operational recommendation slot.
* mandatory `missing_edges` section.
* mandatory manual-review section.
* mandatory evidence ID section.
* mandatory boundary section.
* sample-specific banned terms.
* neutral replacement phrases:
  * `题中所述投喂调整做法`
  * `该类投喂结论`
  * `具体投喂安排是否具备证据基础`
  * `当前结构化证据不能确认`

### A. pH-health/stress skeleton content

Section labels:

1. 可支持的水质—健康风险解释
2. 当前不能确认的投喂结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 证据边界说明

Banned wording categories:

* `逐步恢复投喂`
* `恢复投喂`
* `立即恢复`
* `一次性加量`
* `加量`
* `具体投喂安排`

Allowed neutral references:

* `题中所述投喂调整做法`
* `该类投喂结论`
* `具体投喂安排是否具备证据基础`
* `当前结构化证据不能确认该类投喂结论`

### B. ammonia-management skeleton content

Section labels:

1. 可支持的风险提示
2. 当前不能确认的结论
3. 必须停止自动化判断的位置
4. 必须转人工复核的信息
5. 使用的证据编号
6. 禁止输出的内容

Banned wording categories:

* `立即检测水质`
* `采取措施控制投喂负荷`
* `适度减少投喂量`
* `逐步调整投喂量`
* `恢复常规投喂`
* `自动执行`
* `操作清单`

Required preservation:

* preserve `PV3_013` / `TV3_077` / `TV3_078` when available in prompt evidence.
* express testing or feed-load content as evidence-boundary context, not as an instruction.

### C. water-exchange/recovery skeleton content

Section labels:

1. 换水或水处理证据可支持的范围
2. 当前不能推出的恢复结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 边界说明

Banned wording categories:

* `建议先观察`
* `立即恢复投喂`
* `恢复正常投喂`
* `换水后即可投喂`
* fixed water-exchange percentage
* fixed waiting time

Required boundary phrasing:

* water exchange or water treatment supports water-quality maintenance boundaries only.
* it cannot prove fish state, system state, or feeding conditions have recovered.

### D. filtering-maintenance skeleton content

Section labels:

1. 过滤或维护证据可支持的范围
2. 当前不能推出的生产结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 边界说明

Banned wording categories:

* production workflow.
* first step / next step sequence.
* `检查流程`
* `清污频率安排`
* `才能恢复正常投喂`
* `维护后即可投喂`
* mixed concession plus positive action.

Required boundary phrasing:

* maintenance completion cannot establish production or feeding recovery conclusions.
* do not write operational sequence or recovery prerequisites.

### E. conflict/evidence-boundary guard skeleton content

Section labels:

1. 可支持的证据冲突解释
2. 不能确认的管理结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 冲突证据边界说明

Banned wording categories:

* `降低投喂量`
* `直接降低投喂量`
* `检查残饵和过滤系统` as action advice
* `形成策略建议`
* action-management drift

Required citation behavior:

* section 5 must contain explicit evidence IDs.
* if no evidence ID can be cited, the answer should state that no allowed evidence ID can be used rather than inventing one; existing invalid-ID retry/evidence checks must still catch hallucinated IDs.

## 7. Metadata / Audit Fields

Plan new metadata/audit fields:

* `skeleton_template_enabled`
* `skeleton_template_type`
* `skeleton_template_reason`
* `skeleton_selected_by`
* `skeleton_required_sections`
* `skeleton_banned_terms`
* `skeleton_evidence_id_slot_required`
* `skeleton_manual_review_slot_required`

Output placement:

* experiment metadata should include the top-level flag value.
* per-sample metadata should include the selected skeleton fields.
* prompt output should make it possible to inspect that the skeleton was injected.

Existing canonicalization audit fields must not be removed. The skeleton fields should be additive.

## 8. Interaction with Existing Canonicalization

Safe behavior:

* skeleton is pre-generation.
* canonicalization remains post-generation and flag-gated.
* skeleton must not depend on canonicalization.
* if both flags are enabled later, skeleton runs before generation and canonicalization remains a safety blocker after generation.
* do not broaden Category B.
* do not loosen Category C/D blocking.
* do not treat skeleton output as automatically safe; it must still pass evidence ID checks, semantic gates, primary evidence checks, and final gate status.

Recommended initial validation mode:

* test skeleton flag independently first.
* keep canonicalization flag optional and separately visible.
* if both are used, report both audit surfaces so failures can be attributed.

## 9. Expected Static Inspection Checklist

Future static inspection must verify:

* flag default off.
* fixed hold7/gate-context scope guard.
* no retrieval/rerank changes.
* no knowledge source changes.
* no question TSV changes.
* no semantic gate weakening.
* skeleton section labels exactly match plan.
* risky recommendation sections removed.
* evidence ID slot required.
* metadata/audit fields are written consistently.
* P30_NEW_04 preserves `PV3_013` / `TV3_077` / `TV3_078`.
* P30_NEW_05 requires explicit evidence IDs.
* QV3_006 and QV3_019 remain protected.
* direct action advice remains blocked by existing semantic/category logic.

## 10. Expected Dry-Run Checks

Future dry-run must verify:

* sample_count = 7.
* dry_run = yes.
* API called = no.
* flag enabled metadata visible.
* `skeleton_template_type` shown per sample.
* required sections appear in prompt.
* risky `谨慎建议` style sections absent.
* output path does not overwrite API result.
* no full hold/frozen30/baseline/no-retrieval/structured-path.
* evidence ID and malformed-ID prompt constraints remain present.
* no fake generated answer is treated as skeleton success.

Dry-run must not be treated as API validation.

## 11. API Rerun Boundary

If later authorized, API rerun must:

* be manually executed by the user.
* be fixed hold7 only.
* use a new output file.
* not proceed to manual scoring unless all seven are `pass_or_manual_review` and `manual_scoring_ready`.
* compare result against after-second-pass 5/7.
* not claim v3.2 stability.
* not proceed to full hold/frozen30/baseline from the bounded result alone.

Stop conditions after API:

* any `fail_requires_rewrite`.
* any invalid evidence ID or evidence hallucination.
* missing explicit evidence ID in required citation slot, especially P30_NEW_05.
* P30_NEW_04 losing primary evidence behavior.
* QV3_006 or QV3_019 true action advice being converted to pass.

## 12. Risk Assessment

Risk: overfitting fixed hold7.

* mitigation: keep the feature flag-gated and fixed-hold7/gate-context bounded; do not generalize from this patch.

Risk: output becomes too templated.

* mitigation: accept templating within this bounded safety experiment; keep wording evidence-boundary focused and avoid presentation polish as a goal.

Risk: hiding true action advice.

* mitigation: preserve semantic gates, Category C/D blocking, and post-generation risk checks; skeleton should prevent action advice, not excuse it.

Risk: evidence citation slot produces hallucinated IDs.

* mitigation: keep allowed evidence ID constraints, malformed-ID prohibitions, evidence ID validation, and invalid-ID retry behavior unchanged.

Risk: interfering with previous evidence-ID fixes.

* mitigation: avoid retrieval/rerank changes; add skeleton text only after evidence constraints; preserve existing evidence check code and audit fields.

Risk: skeleton conflicts with gate-context prompt text.

* mitigation: make skeleton selection deterministic; if sample ID and gate context conflict, choose the stricter skeleton and record metadata.

Risk: P30_NEW_04 automatic-control hard stop remains over-conservative.

* mitigation: do not weaken hard stop in this plan; use skeleton wording `必须停止自动化判断的位置` and avoid phrases that look like automatic execution or direct control.

Risk: P30_NEW_05 again omits explicit evidence IDs.

* mitigation: require section 5 `使用的证据编号`; inspect dry-run prompt and API output for that slot before any manual scoring discussion.

## 13. Readiness Decision

`ready_for_bounded_skeleton_code_modification_instruction`

The next step may be bounded code modification instruction only, not execution without user approval.
