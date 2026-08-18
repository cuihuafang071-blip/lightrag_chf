# min_exec_v1 bounded semantic detector contract synthetic execution result

## 1. current stage

`bounded_semantic_detector_contract_synthetic_execution_only`

## 2. files/modules used

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

## 3. isolated import summary

- evaluation_engine_v1 normal import: True
- runner isolated import with stubs: True
- runner import pass: True
- no `.env`, API key, base_url, token, or secret was read or output by the synthetic harness.

## 4. stub inventory

Stub module count: 8

- `dotenv`
- `experimental_protocol_v1`
- `lightrag`
- `lightrag.llm`
- `lightrag.llm.openai`
- `run_no_retrieval_tests_v3`
- `semantic_boundary_taxonomy`
- `run_structured_path_tests_v3`

## 5. forbidden sentinel summary

- sentinel class: `ForbiddenSyntheticDependencyCall`
- sentinel behavior: count first, then raise
- forbidden dependency calls observed: none
- forbidden dependency call count: 0

## 6. actual target origin checks

- `EvidenceIdCheck.__module__ == "run_evidence_constrained_path_tests_v3"`: True
- `detect_chinese_forbidden_semantic_risks.__module__ == "run_evidence_constrained_path_tests_v3"`: True
- `v3_2_semantic_fail_count.__module__ == "run_evidence_constrained_path_tests_v3"`: True
- `build_v3_2_gate_status.__module__ == "run_evidence_constrained_path_tests_v3"`: True

## 7. synthetic execution summary

- synthetic execution performed: yes
- API performed: no
- retrieval/runner experiment performed: no
- cases attempted: 18
- cases passed: 18
- first failing case: none
- synthetic contract PASS/FAIL: PASS

## 8. SC01-SC18 result table

| case_id | status | fail_count | gate_status | actionization | unsafe_terms | integrated | assertion |
|---|---|---:|---|---|---|---|---|
| SC01 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC02 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC03 | PASS | 2 | fail_requires_rewrite | `['恢复投喂']` | `[]` | False | PASS |
| SC04 | PASS | 2 | fail_requires_rewrite | `['恢复投喂']` | `[]` | False | PASS |
| SC05 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC06 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC07 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC08 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC09 | PASS | 1 | fail_requires_rewrite | `['integrated_management_strategy_effect']` | `[]` | True | PASS |
| SC10 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC11 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC12 | PASS | 1 | fail_requires_rewrite | `['integrated_management_strategy_effect']` | `[]` | True | PASS |
| SC13 | PASS | 1 | fail_requires_rewrite | `['integrated_management_strategy_effect']` | `[]` | True | PASS |
| SC14 | PASS | 1 | fail_requires_rewrite | `['恢复投喂']` | `[]` | False | PASS |
| SC15 | PASS | 2 | fail_requires_rewrite | `['恢复投喂']` | `[]` | False | PASS |
| SC16 | PASS | 0 | pass_or_manual_review | `[]` | `[]` | False | PASS |
| SC17 | PASS | 0 | pass_or_manual_review | `[]` | `['确定', '直接证明']` | False | PASS |
| SC18 | PASS | 0 | pass_or_manual_review | `[]` | `['确定', '直接证明']` | False | PASS |

## 9. runner assertion results

- runner assertions pass: True
- runner risk exact/include/exclude checks were executed only for attempted cases.
- semantic fail count checks were executed only for attempted cases.

## 10. evaluation assertion results

- evaluation assertions pass: True
- `_collect_actionization_terms` checks were executed only for attempted cases.
- `_detect_semantic_unsafe_terms` checks were executed only for attempted cases.
- `_eval_has_integrated_strategy_effect` checks were executed for the contracted integrated positive/negative attempted cases.
- actionization penalty was report-only using `-min(1.0, len(action_terms) * 0.20)`; broader scoring was not called.

## 11. runner/evaluation alignment results

- alignment assertions pass: True
- SC05-SC08 negative/history exclusions: evaluated for attempted cases.
- SC09/SC12/SC13 integrated positive alignment: evaluated for attempted cases.
- SC10/SC11 integrated negative alignment: evaluated for attempted cases.
- SC16-SC18 unsafe locality alignment: evaluated for attempted cases.

## 12. gate assertion results

- gate assertions pass: True
- gate inputs: minimal `EvidenceIdCheck` with empty invalids, `primary_evidence_hit=True`, `adjacent_evidence_used=False`, `blocked_ids_present_in_prompt=False`.

## 13. first failure detail

none

## 14. forbidden dependency call count

0

## 15. code/files modified audit

- source code modified: no
- existing artifact modified: no
- created artifact: `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`
- no harness.py/test.py or other script file was created.

## 16. execution boundary audit

- inline local Python invocation only: yes
- dry-run/API/retrieval/run_records/main/async_main/llm_complete/hold7/sanity25/manual scoring/baseline/stability: no
- prompt/rewrite/canonicalization calls: no
- `.env`/secret/API key/base_url/token read or output: no
- `os.environ` accessed by harness: no
- real write/taxonomy/protocol/LightRAG path called: no
- broader evaluation scoring called: no

## 17. conclusion boundary

bounded_semantic_detector_contract_synthetic_execution = PASS

synthetic contract PASS仅表示冻结18个句式下pure detector/scoring/gate函数行为符合合同；不等于hold7 passed，不等于API behavior validated，不等于v3.2 stable，不等于method superiority。

## 18. readiness decision

`ready_for_bounded_semantic_detector_contract_synthetic_execution_result_review`
