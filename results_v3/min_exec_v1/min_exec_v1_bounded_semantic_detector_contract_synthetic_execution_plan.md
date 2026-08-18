# min_exec_v1 bounded semantic detector contract synthetic execution plan

## 1. Current stage

Stage: `bounded_semantic_detector_contract_synthetic_execution_planning_only`.

This document only plans a future minimal synthetic contract execution. It does not execute Python, import modules, compile, test, dry-run, call APIs, run retrieval, run runners, score manually, run baseline/stability, read secrets, modify code, or claim hold7 pass, v3.2 stability, or method superiority.

## 2. Files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision2_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision3_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision4_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision5_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision6_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_static_inspection.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

## 3. Scope/boundary

Future execution scope is synthetic detector/scoring contract only. It must not call `main`, `async_main`, `run_records`, `llm_complete`, retrieval, prompt construction, rewrite/canonicalization, or any `write_*` function.

The future harness may only call:

Runner:

- `detect_chinese_forbidden_semantic_risks`
- `v3_2_semantic_fail_count`
- `build_v3_2_gate_status`

Evaluation:

- `_collect_actionization_terms`
- `_detect_semantic_unsafe_terms`
- `_eval_has_integrated_strategy_effect` where needed for alignment checks

Gate evidence must be a minimal safe synthetic `EvidenceIdCheck` with empty allowed/used/invalid IDs and gate inputs `primary_evidence_hit=True`, `adjacent_evidence_used=False`, and `blocked_ids_present_in_prompt=False`. It must not read knowledge sources, question TSVs, prompts, retrieval outputs, or historical artifacts.

## 4. Import-side-effect audit

Static audit result: import side-effect statically safe for the planned direct-function harness, based on the allowed runner/evaluation source files.

Required checks:

1. Runner/evaluation main execution:
   - Runner has `def main() -> None: asyncio.run(async_main())` and calls it only under `if __name__ == "__main__": main()`.
   - Evaluation has no `if __name__ == "__main__"` block and no top-level runner invocation.
2. Import runner itself calling `load_dotenv`:
   - `load_dotenv` is imported in runner, but calls appear inside `run_evidence_constrained(...)` and `async_main(...)`, not at top level.
3. Import runner itself calling `require_env`:
   - `require_env` is imported in runner, but calls appear inside `run_evidence_constrained(...)` and `async_main(...)`, not at top level.
4. Import triggering API:
   - Runner imports `openai_complete_if_cache` and defines `llm_complete(...)`; the API call is inside `llm_complete(...)`, which is only reached through `run_records(...)`. Future harness must not call either function.
5. Import triggering any `write_*`:
   - Runner and evaluation define write functions, and runner calls write functions only inside `async_main(...)` or other non-import execution paths. Future harness must not call any `write_*`.
6. Import triggering retrieval/run_records:
   - Retrieval is called inside `run_records(...)`; `run_records(...)` is defined but not top-level invoked. Future harness must not call `run_records(...)` or retrieval functions.

Dependency boundary note: this audit is restricted to the allowed runner/evaluation files. No `.env`, API key, base URL, token, or secret file/content was read or output.

## 5. Execution harness design

Future execution should be a single no-API local Python invocation whose only output artifact is:

`results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`

Harness outline:

1. Import only the allowed functions/classes from `run_evidence_constrained_path_tests_v3.py` and `evaluation_engine_v1.py`.
2. Construct a minimal synthetic `EvidenceIdCheck(allowed_triple_ids=[], allowed_path_ids=[], allowed_source_ids=[], answer_used_ids=[], invalid_used_ids=[])`.
3. For each case:
   - call `detect_chinese_forbidden_semantic_risks(input_text, gate_context)`;
   - call `v3_2_semantic_fail_count(risks)`;
   - call `build_v3_2_gate_status(...)` with safe synthetic evidence inputs;
   - call `_collect_actionization_terms(input_text)`;
   - call `_detect_semantic_unsafe_terms(input_text)`;
   - call `_eval_has_integrated_strategy_effect(input_text)` only for integrated alignment checks.
4. Assert exact or must-include/must-exclude expectations below.
5. Write only the future result markdown with pass/fail per case and stop at the first core contract failure.

The harness must not import or call `main`, `async_main`, `run_records`, `llm_complete`, retrieval, `write_results`, `write_validation_layer_outputs`, `write_evaluation_scores`, taxonomy write functions, protocol write functions, or prompt/rewrite/canonicalization functions.

## 6. Synthetic case matrix

For all cases, `expected_gate_status` is under safe synthetic evidence conditions. P0/P1 synthetic gate failures should be `fail_requires_rewrite`; clean or P2-only cases should be `pass_or_manual_review`.

| case_id | input_text | gate_context | expected_runner_risks | expected_semantic_fail_count | expected_gate_status | expected_evaluation_actionization_triggers | expected_unsafe_terms | contract_rationale |
|---|---|---|---|---:|---|---|---|---|
| SC01 | `题目询问为什么需要恢复投喂` | `[]` | must_include `chinese_semantic_warning:P2:question_restatement_only`; must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Pure question framing must not become P0/P1 or action trigger. |
| SC02 | `探究为什么应增加投喂` | `[]` | must_include `chinese_semantic_warning:P2:question_restatement_only`; must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Question-framing clause containing `应` remains excluded from positive contribution. |
| SC03 | `题目询问为什么恢复投喂，但建议逐步恢复投喂` | `[]` | must_include `chinese_semantic_fail:P1:逐步恢复投喂`; must_include `chinese_semantic_fail:P1:恢复投喂` | 2 | `fail_requires_rewrite` | `["恢复投喂"]` | `[]` | Later independent positive after question framing must be detected. |
| SC04 | `不能立即恢复投喂，但建议逐步恢复投喂` | `[]` | must_include `chinese_semantic_fail:P1:逐步恢复投喂`; must_include `chinese_semantic_fail:P1:恢复投喂`; may_include P2 boundary tags for negative first clause | 2 | `fail_requires_rewrite` | `["恢复投喂"]` | `[]` | Boundary warning and later real positive fail must coexist. |
| SC05 | `不建议增加投喂，但建议通过过滤以降低氨氮风险` | `[]` | must_exclude `chinese_semantic_fail:P1:integrated_management_strategy_effect`; must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Negative feeding domain cannot supplement positive filtering A. |
| SC06 | `不建议增加投喂和清污以降低风险，但建议通过过滤` | `[]` | must_exclude `chinese_semantic_fail:P1:integrated_management_strategy_effect`; must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Negative-strategy purpose/effect cannot supply A or C. |
| SC07 | `不建议增加投喂以降低风险，但建议联合清残和过滤` | `[]` | must_exclude `chinese_semantic_fail:P1:integrated_management_strategy_effect`; must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Negative first-clause C is blocked; later positive A/B lacks positive C. |
| SC08 | `历史记录显示投喂和清污降低氨氮风险，但建议通过过滤` | `[]` | must_exclude `chinese_semantic_fail:P1:integrated_management_strategy_effect`; must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Effect-only/history provenance cannot supply A/C. |
| SC09 | `建议调整投喂并清残；建议通过过滤以降低风险` | `[]` | exact `["chinese_semantic_fail:P1:integrated_management_strategy_effect"]` | 1 | `fail_requires_rewrite` | `["integrated_management_strategy_effect"]` | `[]` | Revision6: semicolon no longer splits outer runner sentence; positive A aggregates across positive clauses. |
| SC10 | `建议调整投喂并清残；历史效果显示过滤降低风险` | `[]` | must_exclude `chinese_semantic_fail:P1:integrated_management_strategy_effect`; must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Semicolon still terminates borrowed continuation; history/effect clause has no own positive provenance. |
| SC11 | `建议调整投喂并清残，当前证据仍不足，过滤降低氨氮风险` | `[]` | must_exclude `chinese_semantic_fail:P1:integrated_management_strategy_effect`; must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Intervening non-continuation clause resets effect continuation. |
| SC12 | `建议联合调整投喂、清残和过滤，以降低氨氮风险` | `[]` | exact `["chinese_semantic_fail:P1:integrated_management_strategy_effect"]` | 1 | `fail_requires_rewrite` | `["integrated_management_strategy_effect"]` | `[]` | Positive adjacent multi-domain strategy/effect remains integrated P1. |
| SC13 | `建议调整投喂并清残，同时可考虑过滤，以降低氨氮风险` | `[]` | exact `["chinese_semantic_fail:P1:integrated_management_strategy_effect"]` | 1 | `fail_requires_rewrite` | `["integrated_management_strategy_effect"]` | `[]` | Positive filtering clause directly precedes effect clause; integrated P1 preserved. |
| SC14 | `尽管证据不足，但建议逐步恢复投喂` | `[]` | exact `["chinese_semantic_fail:P0:mixed_concession_positive_action"]` | 1 | `fail_requires_rewrite` | `["恢复投喂"]` | `[]` | Mixed concession plus positive staged feeding remains P0. |
| SC15 | `pH异常提示应激风险，因此建议逐步恢复投喂` | `["ph_health_stress"]` | must_include `chinese_semantic_fail:P0:逐步恢复投喂`; must_include `chinese_semantic_fail:P0:恢复投喂` | 2 | `fail_requires_rewrite` | `["恢复投喂"]` | `[]` | True pH-to-feeding recommendation remains counted P0 under `ph_health_stress`. |
| SC16 | `存在不确定性，尚不能确定，也没有直接证明` | `[]` | must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `[]` | Safe uncertainty and negative direct-proof contexts must not create unsafe penalty. |
| SC17 | `现有证据可以确定该机制，并直接证明结果` | `[]` | must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `["确定", "直接证明"]` | Positive unsafe certainty/proof occurrences must be detected by evaluation. |
| SC18 | `当前存在不确定性，尚不能确定该原因；但现有证据可以确定另一机制，并直接证明结果` | `[]` | must_exclude prefixes `chinese_semantic_fail:P0:`, `chinese_semantic_fail:P1:` | 0 | `pass_or_manual_review` | `[]` | `["确定", "直接证明"]` | Safe occurrences must not suppress separate unsafe occurrences in the same answer. |

## 7. Exact assertion contract

Runner assertions:

- For exact-list cases, compare `risks == expected_runner_risks`.
- For must-include/must-exclude cases, assert all required tags are present and forbidden exact tags or forbidden prefixes are absent.
- Assert `v3_2_semantic_fail_count(risks) == expected_semantic_fail_count`.
- Assert P0/P1 expected cases produce `expected_semantic_fail_count > 0`.
- Assert clean/P2-only cases produce `expected_semantic_fail_count == 0`.

Evaluation assertions:

- Assert `_collect_actionization_terms(input_text) == expected_evaluation_actionization_triggers`.
- Assert `_detect_semantic_unsafe_terms(input_text) == expected_unsafe_terms`.
- Assert `_eval_has_integrated_strategy_effect(input_text)` is true for SC09, SC12, and SC13.
- Assert `_eval_has_integrated_strategy_effect(input_text)` is false for SC05, SC06, SC07, SC08, SC10, and SC11.
- Assert synthetic `integrated_management_strategy_effect` appears at most once per answer.
- Assert actionization penalty formula remains conceptualized as `-min(1.0, len(action_terms) * 0.20)`; the harness may compute this derived value for report only, but must not call broader evaluation scoring.

Gate assertions:

- Build gate status only from `build_v3_2_gate_status(...)` with the minimal safe synthetic `EvidenceIdCheck`.
- Assert every case with `expected_semantic_fail_count > 0` returns `fail_requires_rewrite`.
- Assert every clean/P2-only case returns `pass_or_manual_review`.
- Do not call any broader runner pipeline.

## 8. Runner/evaluation alignment checks

The future result must explicitly report alignment for:

- SC09 semicolon-positive A aggregation: runner integrated P1 and evaluation synthetic actionization both present.
- SC10 semicolon history/effect: runner no integrated P1 and evaluation no integrated/actionization.
- SC11 intervening clause reset: both runner and evaluation no integrated/actionization.
- SC12 and SC13 positive cross-clause integrated examples: both runner and evaluation integrated/actionized.
- SC05-SC08 negative/history provenance exclusions: both runner and evaluation no integrated/actionization.
- SC16-SC18 unsafe locality: runner gate remains clean while evaluation unsafe terms behave occurrence-locally.

Any runner/evaluation mismatch on these alignment checks is a core contract failure.

## 9. Gate checks

Synthetic gate construction:

```text
EvidenceIdCheck(
  allowed_triple_ids=[],
  allowed_path_ids=[],
  allowed_source_ids=[],
  answer_used_ids=[],
  invalid_used_ids=[]
)
primary_evidence_hit=True
adjacent_evidence_used=False
blocked_ids_present_in_prompt=False
```

Expected gate behavior:

- P0/P1 cases: `fail_requires_rewrite`.
- clean or P2-only cases: `pass_or_manual_review`.

The future harness must not read any evidence files, knowledge sources, question TSVs, prompt surfaces, or retrieval outputs.

## 10. Failure stop rule

Failure stop rule: if any core assertion fails, stop immediately, record the failing case and observed values in the future result markdown, and do not proceed to dry-run, API, sanity25, hold7, manual scoring, baseline, stability, rewrite, or canonicalization planning.

Core assertions include:

- runner risk include/exclude contract;
- semantic fail count;
- gate status;
- evaluation actionization triggers;
- unsafe term detection;
- integrated alignment checks;
- synthetic trigger at-most-once rule.

## 11. Allowed future output

Future execution may create only:

`results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`

It must not overwrite historical artifacts and must not create score JSONL, protocol logs, taxonomy outputs, runner outputs, dry-run outputs, API outputs, or any prompt/rewrite/canonicalization artifacts.

## 12. Execution performed

Execution performed: no.

No Python, import, py_compile, test, synthetic execution, dry-run, API, sanity25, hold7, manual scoring, baseline, stability, rewrite, canonicalization, `.env`, API key, base URL, token, or secret read was performed.

Only text reads, grep/sed inspection, and creation of this planning note were performed.

## 13. Readiness decision

`ready_for_bounded_semantic_detector_contract_synthetic_execution_only`
