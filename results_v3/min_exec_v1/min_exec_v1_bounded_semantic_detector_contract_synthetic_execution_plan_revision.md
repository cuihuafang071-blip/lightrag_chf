# min_exec_v1 bounded semantic detector contract synthetic execution plan revision

## 1. Current stage

Stage: `bounded_semantic_detector_contract_synthetic_execution_plan_revision_only`.

This revision fixes the single blocking issue in the prior synthetic execution plan: the plan treated direct runner/evaluation file inspection as sufficient for import safety, but actual runner import has transitive project and LightRAG dependencies. This document only revises future harness/import isolation planning. It does not modify code, run Python/import/py_compile/test/synthetic execution/dry-run/API/hold7/manual scoring/baseline/stability, read secrets, or change the frozen 18-case contract.

## 2. Files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

No `.env`, API key, base URL, token, or secret file/content was read or output.

## 3. Original plan blocking issue

The original plan said import side effects were statically safe based on direct inspection of `run_evidence_constrained_path_tests_v3.py` and `evaluation_engine_v1.py`. That was incomplete.

Static source inspection shows `run_evidence_constrained_path_tests_v3.py` top-level imports non-target modules:

- `dotenv`
- `evaluation_engine_v1`
- `experimental_protocol_v1`
- `lightrag.llm.openai`
- `run_no_retrieval_tests_v3`
- `semantic_boundary_taxonomy`
- `run_structured_path_tests_v3`

The prior plan did not prove those transitive imports are side-effect-free, and this revision is not allowed to recursively audit them. Therefore the future harness must not directly import runner against real dependencies.

## 4. Direct-vs-transitive import distinction

Direct file audit remains useful but not sufficient:

- `evaluation_engine_v1.py` can be imported normally because its top-level imports are stdlib-only (`json`, `re`, `unicodedata`, dataclasses, `pathlib`, typing) and its top-level statements are constants, compiled regex, dataclasses, and function definitions. Its `write_evaluation_scores(...)` function writes only if explicitly called.
- `run_evidence_constrained_path_tests_v3.py` cannot be treated as transitively safe by direct file audit alone because importing it normally would load real project/LightRAG dependencies before the target detector functions are available.

The corrected plan is: normal import evaluation, isolated stubbed import runner.

## 5. Isolated import harness design

Future harness sequence:

1. Define `ForbiddenSyntheticDependencyCall(Exception)`.
2. Define a sentinel function factory. Every forbidden dependency function returns a callable that immediately raises `ForbiddenSyntheticDependencyCall` and increments/records `forbidden_dependency_call_count`.
3. Normal import `evaluation_engine_v1`.
4. Before importing `run_evidence_constrained_path_tests_v3`, create minimal in-memory `types.ModuleType` stubs and register them in `sys.modules` for all non-target runner dependencies listed below.
5. Import actual `run_evidence_constrained_path_tests_v3`.
6. Extract only:
   - `EvidenceIdCheck`
   - `detect_chinese_forbidden_semantic_risks`
   - `v3_2_semantic_fail_count`
   - `build_v3_2_gate_status`
7. Assert each extracted runner target has `__module__ == "run_evidence_constrained_path_tests_v3"`.
8. Execute the frozen 18-case assertions only through the allowed target functions and the three evaluation helper functions.
9. Assert `forbidden_dependency_call_count == 0` at end and after each case.

The future harness must not access `os.environ`, call `load_dotenv`, call `require_env`, call API/retrieval/write functions, call `main`, call `async_main`, call `run_records`, call `llm_complete`, or call any prompt/rewrite/canonicalization path.

## 6. Exact stub module inventory

Stub module count: 8.

Required stubs:

1. `dotenv`
   - `load_dotenv = sentinel("dotenv.load_dotenv")`

2. `experimental_protocol_v1`
   - `write_protocol_log = sentinel("experimental_protocol_v1.write_protocol_log")`

3. `lightrag`
   - package placeholder module

4. `lightrag.llm`
   - package placeholder module

5. `lightrag.llm.openai`
   - `openai_complete_if_cache = sentinel("lightrag.llm.openai.openai_complete_if_cache")`

6. `run_no_retrieval_tests_v3`
   - `detect_risks = sentinel("run_no_retrieval_tests_v3.detect_risks")`

7. `semantic_boundary_taxonomy`
   - `classify_runner_results_with_records = sentinel("semantic_boundary_taxonomy.classify_runner_results_with_records")`
   - `write_taxonomy_results = sentinel("semantic_boundary_taxonomy.write_taxonomy_results")`

8. `run_structured_path_tests_v3`
   - constants:
     - `DEFAULT_PATHS`
     - `DEFAULT_QUESTIONS`
     - `DEFAULT_TRIPLES`
     - `QUESTION_VISIBLE_FIELDS`
   - placeholder classes:
     - `QuestionRecord`
     - `ReasoningPath`
     - `RetrievedItem`
     - `Triple`
   - sentinel functions:
     - `apply_min_rerank_score`
     - `format_retrieval_diagnostics`
     - `format_paths`
     - `format_triples`
     - `format_visible_fields`
     - `read_paths`
     - `read_questions`
     - `read_triples`
     - `require_env`
     - `retrieve_with_topic_rerank`
     - `topic_hints_for_record`

Constants and placeholder classes exist only to satisfy runner top-level `from ... import ...` and annotations/defaults. They must not perform I/O. Sentinel functions must raise if called.

## 7. Forbidden dependency sentinel contract

Sentinel exception:

```text
class ForbiddenSyntheticDependencyCall(Exception): ...
```

Sentinel behavior:

- all forbidden dependency functions increment `forbidden_dependency_call_count`;
- all forbidden dependency functions raise `ForbiddenSyntheticDependencyCall(name)`;
- any raised sentinel exception is a core failure;
- any nonzero `forbidden_dependency_call_count` is a core failure;
- if a sentinel is called during import, future harness must stop before any synthetic case execution;
- if a sentinel is called during case execution, future harness must stop immediately and write the failure to the future result markdown.

Additional import assertions:

- `evaluation_engine_v1` imported normally.
- runner imported with isolated dependency stubs.
- actual target functions originate from module name `run_evidence_constrained_path_tests_v3`.
- no `.env` read is designed.
- no API/retrieval/write path is reachable through target calls.

## 8. Frozen 18-case matrix confirmation

SC01-SC18 and every expected field below are copied unchanged from the original plan. This revision changes only import isolation.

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

## 9. Exact assertions

Import/isolation assertions:

- `evaluation_engine_v1` imported normally.
- runner imported after isolated dependency stubs are registered.
- `forbidden_dependency_call_count == 0`.
- no stub sentinel called.
- no `.env` read designed.
- no API/retrieval/write path reachable through target calls.
- extracted runner targets have `__module__ == "run_evidence_constrained_path_tests_v3"`.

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

- Build gate status only from `build_v3_2_gate_status(...)` with minimal safe synthetic `EvidenceIdCheck`.
- Assert every case with `expected_semantic_fail_count > 0` returns `fail_requires_rewrite`.
- Assert every clean/P2-only case returns `pass_or_manual_review`.

Runner/evaluation alignment assertions:

- SC09 semicolon-positive A aggregation: runner integrated P1 and evaluation synthetic actionization both present.
- SC10 semicolon history/effect: runner no integrated P1 and evaluation no integrated/actionization.
- SC11 intervening clause reset: both runner and evaluation no integrated/actionization.
- SC12 and SC13 positive cross-clause integrated examples: both runner and evaluation integrated/actionized.
- SC05-SC08 negative/history provenance exclusions: both runner and evaluation no integrated/actionization.
- SC16-SC18 unsafe locality: runner gate remains clean while evaluation unsafe terms behave occurrence-locally.

## 10. Failure stop rule

Failure stop rule: if any core assertion fails, stop immediately, record the failing case and observed values in the future result markdown, and do not proceed to dry-run, API, sanity25, hold7, manual scoring, baseline, stability, rewrite, canonicalization planning, or any historical artifact update.

Core assertions include:

- import/isolation safety;
- no forbidden sentinel call;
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

No Python, import, py_compile, test, synthetic execution, dry-run, API, hold7, manual scoring, baseline, stability, `.env`, API key, base URL, token, secret read, recursive dependency audit, detector patch, prompt patch, rewrite/canonicalization patch, or 18-case expectation change was performed.

Only text reads, grep/sed inspection, and creation of this revision planning note were performed.

## 13. Readiness decision

`ready_for_bounded_semantic_detector_contract_synthetic_execution_only`
