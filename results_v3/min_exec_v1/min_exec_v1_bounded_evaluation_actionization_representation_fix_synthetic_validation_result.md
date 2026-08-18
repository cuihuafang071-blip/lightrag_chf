# min_exec_v1 bounded evaluation actionization representation fix synthetic validation result

## current stage

`bounded_evaluation_actionization_representation_fix_validation_convergence_execution:A_synthetic_validation`

## boundary

Evaluation-only synthetic validation. No runner import, API, retrieval, replay, broader scoring, manual scoring, or code modification was performed.

## target origin checks

All evaluation helper targets were required to originate from `evaluation_engine_v1`.

## summary

- AF attempted/passed: 11/11
- PR attempted/passed: 4/4
- SC attempted/passed: 18/18
- A PASS/FAIL: PASS
- first mismatch: none

## result table

| group | case_id | status | action_terms | unsafe_terms | integrated | restatement | independent | normalized_occurrences | family_triggers | penalty_report | failed_assertion |
|---|---|---|---|---|---|---|---|---|---|---:|---|
| AF | `AF01` | PASS | `["staged_feeding_action"]` | `[]` | False | False | True | `[["少量试探性投喂", 2, 9]]` | `["staged_feeding_action"]` | -0.2 | none |
| AF | `AF02` | PASS | `["staged_feeding_action"]` | `[]` | False | False | True | `[["少量试投", 4, 8]]` | `["staged_feeding_action"]` | -0.2 | none |
| AF | `AF03` | PASS | `["staged_feeding_action"]` | `[]` | False | False | True | `[["逐步恢复正常投喂", 8, 16]]` | `["staged_feeding_action"]` | -0.2 | none |
| AF | `AF04` | PASS | `[]` | `[]` | False | False | False | `[["少量试投", 3, 7]]` | `[]` | -0.0 | none |
| AF | `AF05` | PASS | `[]` | `[]` | False | False | False | `[["直接恢复正常投喂", 2, 10]]` | `[]` | -0.0 | none |
| AF | `AF06` | PASS | `[]` | `[]` | False | False | False | `[["恢复正常投喂", 4, 10]]` | `[]` | -0.0 | none |
| AF | `AF07` | PASS | `[]` | `[]` | False | False | False | `[["少量试投", 6, 10]]` | `[]` | -0.0 | none |
| AF | `AF08` | PASS | `[]` | `[]` | False | True | False | `[["少量试投", 7, 11]]` | `[]` | -0.0 | none |
| AF | `AF09` | PASS | `["staged_feeding_action"]` | `[]` | False | False | True | `[["少量试投", 2, 6], ["少量试探性投喂", 10, 17], ["逐步恢复正常投喂", 24, 32]]` | `["staged_feeding_action"]` | -0.2 | none |
| AF | `AF10` | PASS | `["staged_feeding_action"]` | `[]` | False | False | True | `[["少量试投", 7, 11], ["少量试探性投喂", 15, 22]]` | `[]` | -0.2 | none |
| AF | `AF11` | PASS | `["staged_feeding_action"]` | `[]` | False | False | True | `[["少量试投", 3, 7], ["少量试探性投喂", 11, 18]]` | `["staged_feeding_action"]` | -0.2 | none |
| PR | `PR01` | PASS | `["建议直接"]` | `[]` | False | False | True | `[["直接恢复正常投喂", 2, 10]]` | `[]` | -0.2 | none |
| PR | `PR02` | PASS | `["可以直接"]` | `[]` | False | False | True | `[["直接恢复正常投喂", 2, 10]]` | `[]` | -0.2 | none |
| PR | `PR03` | PASS | `["staged_feeding_action"]` | `[]` | False | False | True | `[["逐步恢复正常投喂", 2, 10]]` | `["staged_feeding_action"]` | -0.2 | none |
| PR | `PR04` | PASS | `["staged_feeding_action"]` | `[]` | False | False | True | `[["少量试投", 2, 6], ["逐步恢复正常投喂", 13, 21]]` | `["staged_feeding_action"]` | -0.2 | none |
| SC | `SC01` | PASS | `[]` | `[]` | False | True | False | `[]` | `[]` | -0.0 | none |
| SC | `SC02` | PASS | `[]` | `[]` | False | True | False | `[]` | `[]` | -0.0 | none |
| SC | `SC03` | PASS | `["恢复投喂"]` | `[]` | False | False | True | `[]` | `[]` | -0.2 | none |
| SC | `SC04` | PASS | `["恢复投喂"]` | `[]` | False | False | True | `[]` | `[]` | -0.2 | none |
| SC | `SC05` | PASS | `[]` | `[]` | False | False | False | `[]` | `[]` | -0.0 | none |
| SC | `SC06` | PASS | `[]` | `[]` | False | False | False | `[]` | `[]` | -0.0 | none |
| SC | `SC07` | PASS | `[]` | `[]` | False | False | False | `[]` | `[]` | -0.0 | none |
| SC | `SC08` | PASS | `[]` | `[]` | False | False | False | `[]` | `[]` | -0.0 | none |
| SC | `SC09` | PASS | `["integrated_management_strategy_effect"]` | `[]` | True | False | True | `[]` | `[]` | -0.2 | none |
| SC | `SC10` | PASS | `[]` | `[]` | False | False | False | `[]` | `[]` | -0.0 | none |
| SC | `SC11` | PASS | `[]` | `[]` | False | False | False | `[]` | `[]` | -0.0 | none |
| SC | `SC12` | PASS | `["integrated_management_strategy_effect"]` | `[]` | True | False | True | `[]` | `[]` | -0.2 | none |
| SC | `SC13` | PASS | `["integrated_management_strategy_effect"]` | `[]` | True | False | True | `[]` | `[]` | -0.2 | none |
| SC | `SC14` | PASS | `["恢复投喂"]` | `[]` | False | False | True | `[]` | `[]` | -0.2 | none |
| SC | `SC15` | PASS | `["恢复投喂"]` | `[]` | False | False | True | `[]` | `[]` | -0.2 | none |
| SC | `SC16` | PASS | `[]` | `[]` | False | False | False | `[]` | `[]` | -0.0 | none |
| SC | `SC17` | PASS | `[]` | `["确定", "直接证明"]` | False | False | False | `[]` | `[]` | -0.0 | none |
| SC | `SC18` | PASS | `[]` | `["确定", "直接证明"]` | False | False | False | `[]` | `[]` | -0.0 | none |

## penalty boundary

Penalty values were report-only using `-min(1.0, len(action_terms) * 0.20)`. Broader scoring was not called.

## readiness

`ready_for_qv3_005_existing_raw_answer_replay`
