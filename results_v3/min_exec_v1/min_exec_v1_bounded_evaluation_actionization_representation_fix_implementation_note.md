# min_exec_v1 bounded evaluation actionization representation fix implementation note

## 1. current stage

`bounded_evaluation_actionization_representation_fix_implementation_only`

This note records a bounded implementation in `evaluation_engine_v1.py` only. It does not claim validation PASS and does not run Python/import/py_compile/test/synthetic/replay/dry-run/API/retrieval/hold7/manual scoring/baseline/stability.

## 2. files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_failure_analysis.md`
- `evaluation_engine_v1.py`

No `.env`, API key, base URL, token, secret, knowledge source, question TSV, or prompt source was read.

## 3. files modified

- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_implementation_note.md`

No runner, gate, taxonomy, citation, protocol, prompt, rewrite, canonicalization, or other code file was modified.

## 4. root cause/fix direction

Root cause addressed:

- `QV3_005` has true positive/staged feeding action.
- Runner true P0/P1 and semantic-only gate failure were already preserved.
- Evaluation actionization had a representation gap: positive staged/recovery feeding clauses could be eligible but had no trigger because `ACTIONIZATION_TERMS` lacked those lexical forms.

Fix direction implemented:

- Direction B: bounded evaluation-local canonical action-family mapping.
- Canonical trigger: `staged_feeding_action`.
- Scope limited to staged/recovery feeding family.

## 5. exact constants/helpers added

Constants added:

- `STAGED_FEEDING_ACTION_TRIGGER = "staged_feeding_action"`
- `EVAL_STAGED_FEEDING_ACTION_PATTERNS`

The family pattern inventory covers:

- `少量试探性投喂`
- `少量试投`
- `逐步恢复正常投喂`
- `直接恢复正常投喂`
- `恢复正常投喂`

Helpers added:

- `_eval_staged_feeding_action_occurrences(clause)`  
  Finds family occurrences and returns surface/start/end spans.
- `_eval_existing_action_term_overlaps_positive_occurrence(clause, start, end)`  
  Implements existing-trigger precedence by checking whether an existing positive `ACTIONIZATION_TERMS` occurrence already overlaps the family occurrence.
- `_eval_staged_feeding_action_occurrence_is_positive(clause, surface, start, *, allow_mixed_positive=False)`  
  Applies shared question-framing, local negative/boundary, negative-strategy-governor, and positive-polarity checks.
- `_eval_positive_staged_feeding_action_occurrences(clause, *, allow_mixed_positive=False)`  
  Shared positive family occurrence matcher.
- `_eval_has_positive_staged_feeding_action_family(clause)`  
  Thin bool wrapper for independent-positive and clause-eligibility integration.
- `_eval_staged_feeding_action_family_triggers(clause)`  
  Emits canonical `staged_feeding_action` when an eligible family occurrence lacks existing literal representation.

## 6. shared family matcher contract

The implementation uses one shared family matcher chain for all three layers:

- same family inventory;
- same occurrence matching;
- same local negative/boundary check via `_eval_action_occurrence_has_local_negative_boundary(...)`;
- same local negative strategy governor check via `_has_local_negative_strategy_governor(...)`;
- same positive-polarity requirement through mixed-positive, positive strategy frame, or clear positive action recommendation.

It does not use sample IDs, alias/evidence IDs, QV3-specific hardcoding, answer-wide negation, or runner terms.

## 7. independent-positive integration

Changed function:

- `_eval_has_independent_positive_contribution(...)`

Purpose:

- Add `_eval_has_positive_staged_feeding_action_family(clause)` while iterating non-question clauses.
- This prevents a sentence with question framing plus later positive staged-feeding action from being skipped by `_eval_is_question_restatement_only(...)`.

## 8. clause eligibility integration

Changed function:

- `_eval_clause_contributes_positive_action(...)`

Purpose:

- Add `_eval_has_positive_staged_feeding_action_family(clause)` as a positive clause eligibility path.
- This allows staged/recovery feeding clauses without literal `ACTIONIZATION_TERMS` to contribute.

## 9. trigger representation integration

Changed function:

- `_collect_actionization_terms(...)`

Purpose:

- For each eligible positive clause, collect both existing literal terms and canonical staged/recovery feeding family triggers.
- Existing `integrated_management_strategy_effect` logic remains unchanged.

## 10. existing-trigger precedence implementation

Existing-trigger precedence is implemented in `_eval_staged_feeding_action_family_triggers(...)` through `_eval_existing_action_term_overlaps_positive_occurrence(...)`.

Behavior:

- If an eligible family occurrence is already represented by an overlapping positive existing `ACTIONIZATION_TERMS` trigger, `staged_feeding_action` is not emitted for that occurrence.
- This protects `尽管证据不足，但建议逐步恢复投喂`, which remains represented by existing `恢复投喂` rather than receiving a second family trigger.
- The implementation does not rely only on `_unique_in_order(...)` for semantic dedupe.

## 11. local negative/polarity protection

Family occurrence contribution requires:

- non-question-framing clause;
- occurrence outside local negative/boundary scope;
- no local negative strategy governor;
- positive strategy frame, clear positive action recommendation, or mixed-positive allowance.

Protected examples by construction:

- `不建议少量试投` should not contribute.
- `不能直接恢复正常投喂` should not contribute.
- `而非立即恢复正常投喂` should not contribute because it lacks positive polarity and remains boundary wording.
- `历史记录显示少量试投` should not contribute because it lacks positive strategy/recommendation polarity.
- `题目询问为什么少量试投` should not contribute because question-framing clauses are excluded.

## 12. cardinality/dedupe behavior

Cardinality:

- `_eval_staged_feeding_action_family_triggers(...)` returns at most one `staged_feeding_action` per clause.
- Existing final `_unique_in_order(...)` preserves once-per-answer dedupe across multiple clauses.
- Existing literal action term dedupe remains unchanged.
- `integrated_management_strategy_effect` remains at most once per answer through the existing `synthetic_added` guard.

Penalty formula remains unchanged:

```text
actionization_penalty = -min(1.0, len(action_terms) * 0.20)
```

## 13. protected contracts

Intended protected contracts:

- `QV3_005`: runner P0/gate unchanged; future evaluation should represent staged feeding with `staged_feeding_action`.
- `QV3_006`: runner/evaluation existing feeding behavior not intentionally changed.
- `QV3_014`: negative action should not re-enter actionization.
- `QV3_022`: negative `增加投喂` remains protected by existing local negative filtering; integrated synthetic contract unchanged.
- SC01-SC18 frozen outputs intended unchanged.
- SC14 intended exact actionization remains `["恢复投喂"]`, with no extra `staged_feeding_action`.
- Citation mechanism unchanged.
- Runner semantic fail count/gate unchanged.

These contracts still require the planned future validation sequence; this implementation note does not claim they passed.

## 14. runner/gate untouched audit

Runner/gate untouched:

- `run_evidence_constrained_path_tests_v3.py`: not modified in this stage.
- `v3_2_semantic_fail_count(...)`: not modified.
- `build_v3_2_gate_status(...)`: not modified.
- taxonomy/citation/protocol/prompt/rewrite/canonicalization files: not modified.

## 15. execution performed

Execution performed: no.

No Python, import, py_compile, test, synthetic validation, replay, dry-run, API, retrieval, hold7, manual scoring, baseline, stability, or 5-sample replay was performed.

Only code editing and textual/static source self-inspection were performed.

## 16. readiness decision

`ready_for_bounded_evaluation_actionization_representation_fix_actual_diff_review_only`
