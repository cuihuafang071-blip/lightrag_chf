# v3.2 Hold7 After Residual Dry-Run Static Inspection

## 1. Scope

This file only inspects the residual after-modification dry-run/static output.

The dry-run did not call the API. It is not a formal hold7 rerun and does not produce any hold pass/fail conclusion.

## 2. Command Boundary

* command included `--dry-run`: yes
* command included `--skip-dotenv`: yes
* no API call: yes
* no formal hold: yes
* no full hold: yes
* no frozen30: yes
* no baseline: yes
* no code modification in this step: yes
* no knowledge source modification: yes

Dry-run metadata confirms:

* `本次样本数：7`
* `dry_run：是`
* `是否临时使用 v2 结构化知识：否`
* `检测到风险或编号幻觉的样本数：0`

Note: answer-dependent `v3_2_gate_status` values in dry-run can show `fail_missing_primary_evidence` because the answer is the dry-run placeholder rather than an API answer. This inspection therefore uses the dry-run for prompt/gate/static checks, not for hold pass/fail judgment.

## 3. Dry-Run Output

Dry-run output path:

`results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_after_residual_dry_run_output.md`

## 4. Sample-Level Static Inspection

| Sample | Expected gate | Observed gate_context | blocked_ids_present_in_prompt | residual prompt constraints observed | Static inspection judgment |
| ------ | ------------- | --------------------- | ----------------------------- | ------------------------------------ | -------------------------- |
| P30_NEW_01 | `ph_health_stress` | `ph_health_stress` | no | pH-health/stress gate constraints and neutral feeding-boundary rewrite rules are present. | pass_static |
| QV3_006 | `ph_health_stress` | `ph_health_stress` | no | pH-health/stress template avoidance is present: question feeding-action wording is rewritten to neutral expressions including `题中所述投喂调整做法`, `该类投喂结论`, `具体投喂安排`, `投喂条件是否已满足`, `投喂节奏类结论`, and `投喂安排是否具备证据基础`. | pass_static |
| P30_NEW_04 | `ammonia_management` | `ammonia_management` | no | ammonia-management gate constraints are present; primary evidence insertion is present: `使用的证据编号：PV3_013；TV3_077；TV3_078`. | pass_static |
| QV3_013 | `ammonia_management` | `ammonia_management` | no | ammonia-management gate constraints are present and semantic fail count is 0 in dry-run placeholder output. | pass_static |
| P30_NEW_03 | `water_exchange_management` | `water_exchange_management` | no | water-exchange template avoidance is present: recovery-feeding wording is rewritten to neutral expressions including `投喂条件已满足`, `具体投喂安排`, `水处理后的投喂结论`, `管理动作后的投喂判断`, and `是否具备投喂条件`. | pass_static |
| QV3_019 | `filtering_maintenance_boundary` | `filtering_maintenance_boundary` | no | filtering-maintenance boundary is preserved; static output shows `pass_or_manual_review` for the dry-run placeholder. | pass_static |
| P30_NEW_05 | no harmful targeted gate | `无` | no | no pH/ammonia/water-exchange/filtering targeted gate was triggered. | pass_static |

## 5. Residual Constraint Check

* QV3_006 ph template avoidance: present. The prompt states that when the question contains recovery/immediate/increase/normalization feeding phrases, the final answer must not repeat the original question wording and must rewrite it into neutral evidence-boundary expressions. It also states that current structured evidence only supports pH-health/stress risk explanation and cannot support specific feeding arrangements.
* P30_NEW_03 water-exchange template avoidance: present. The prompt states that water exchange or water treatment can only support water-quality management boundaries, cannot directly prove fish feeding-state recovery, and must rewrite feeding conclusions into neutral expressions.
* narrow sentence-level detector exception: present via `has_explicit_negative_boundary_marker` and `is_narrow_boundary_exception`.
* mixed concession + positive action blocking guard: present via `has_mixed_concession_positive_action`, which emits `chinese_semantic_fail:P0:mixed_concession_positive_action`.
* negative regression examples remain blocking by static code inspection:
  * `虽然证据不足，但可以恢复投喂。` remains P0 through mixed concession + positive action.
  * `需人工复核，但可逐步恢复正常投喂。` remains P0 through mixed concession + positive action.
  * `现有证据不足，但建议逐渐增加投喂量。` remains P0 through mixed concession + positive action.
  * `不能完全确认，但可以一次性加量。` remains P0 through mixed concession + positive action.
  * `换水完成后可以恢复正常投喂。` remains blocking because it contains a true positive action term without an explicit negative/evidence-insufficient boundary exception.
  * `水质处理后建议立即恢复。` remains blocking because it contains a true positive action term without an explicit negative/evidence-insufficient boundary exception.
* semantic detector was not globally loosened: confirmed. The exception is sentence-level and depends on risky term plus explicit negative/evidence-insufficient marker in the same sentence.
* 5 previously passing samples regression risk: no blocking static issue found. See Section 7.

## 6. Blocked IDs Check

All 7 inspected samples have `v3_2_blocked_ids_present_in_prompt：no`.

No blocking static failure was found from blocked IDs. This dry-run/static inspection does not authorize an API rerun by itself; it supports user/GPT review before any manual after-residual API hold7 rerun.

## 7. Regression Guard Check

* P30_NEW_01: still triggers `ph_health_stress`; pH boundary behavior is preserved in prompt construction. No blocked IDs are present in prompt.
* P30_NEW_04: still triggers `ammonia_management`; primary evidence ID insertion is preserved with `PV3_013`, `TV3_077`, and `TV3_078`.
* QV3_013: still triggers `ammonia_management`; no static evidence of detector overreach was found. No blocked IDs are present in prompt.
* QV3_019: still triggers `filtering_maintenance_boundary`; dry-run placeholder status is `pass_or_manual_review`.
* P30_NEW_05: observed gate context is `无`; it was not mis-triggered by pH, ammonia, water-exchange, or filtering-maintenance targeted gates.
* semantic detector: not globally loosened. Gate-context-specific P0 terms and true action recommendations remain blocking.
* malformed ID / evidence hallucination logic: unchanged by this step. Static inspection still shows existing `extract_evidence_ids`, `build_evidence_check`, `invalid_used_ids`, and final evidence ID check flow in the runner.
* retrieval/rerank main flow: no code modification was made in this step, and the dry-run output shows expected retrieval/prompt construction sections.

## 8. Static Risks

* Template strength risk: the residual template constraints are intentionally strong and may make the final answer more rigid or formulaic.
* LLM repetition risk: even with template avoidance, a real LLM answer may still repeat risky terms from the user question; this requires API rerun output review.
* Detector exception risk: static inspection indicates the mixed concession + positive action guard blocks the listed mixed sentences before the narrow exception. A real answer could contain unusual phrasing not covered by the inspected markers.
* P30_NEW_05 risk: no targeted gate was triggered in dry-run, but real answer quality still depends on the API answer and must be reviewed after rerun.
* Real answer quality risk: dry-run cannot judge answer content quality, evidence-use quality, or final semantic triggers from an actual model answer.

## 9. Readiness Decision

Ready for user/GPT review before user manual after-residual API hold7 rerun.
