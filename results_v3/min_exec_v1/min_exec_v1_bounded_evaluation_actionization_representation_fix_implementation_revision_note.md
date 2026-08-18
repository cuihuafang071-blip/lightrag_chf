# min_exec_v1 bounded evaluation actionization representation fix implementation revision note

## 1. current stage

`bounded_evaluation_actionization_representation_fix_implementation_revision_only`

This revision only fixes the nested family occurrence precedence defect in the evaluation-local staged/recovery feeding family matcher. It does not redesign the action family, change the canonical trigger, alter three-layer integration, run validation, or touch runner/gate/taxonomy/citation/protocol/prompt/rewrite/canonicalization.

## 2. files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_implementation_note.md`
- `evaluation_engine_v1.py`

No `.env`, API key, base URL, token, secret, knowledge source, question TSV, or prompt source was read.

## 3. files modified

- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_implementation_revision_note.md`

No other file was modified in this revision.

## 4. actual diff defect

The previous implementation retained all family pattern matches from `_eval_staged_feeding_action_occurrences(...)`.

Because the family inventory contains nested surfaces, one textual occurrence could yield both a full family match and a nested generic match. Example:

- `直接恢复正常投喂`
- nested `恢复正常投喂`

This could cause double representation when the full occurrence is protected by existing-trigger precedence but the nested occurrence is not.

## 5. nested family occurrence root cause

For `建议直接恢复正常投喂`:

- full family occurrence: `直接恢复正常投喂`
- nested family occurrence: `恢复正常投喂`
- existing `ACTIONIZATION_TERMS` trigger: `建议直接`

The full family span overlaps `建议直接`, so existing-trigger precedence suppresses `staged_feeding_action` for the full occurrence. The nested `恢复正常投喂` span does not overlap `建议直接`, so the earlier implementation could incorrectly emit `staged_feeding_action`, producing conceptual double representation:

```text
["建议直接", "staged_feeding_action"]
```

The same risk exists for `可以直接恢复正常投喂` via `可以直接`.

## 6. normalization design

The revision normalizes family occurrence matches before polarity and precedence handling:

1. collect raw family matches with pattern inventory order;
2. sort by text span;
3. group overlapping family spans into occurrence clusters;
4. keep only the maximum-span/longest match per cluster;
5. if equal length, use deterministic tie-break by pattern inventory order, then start/end;
6. preserve non-overlapping independent occurrences;
7. return normalized occurrences in text first-appearance order.

This keeps the matcher bounded to staged/recovery feeding family and avoids answer-wide logic.

## 7. exact function changed

Changed function:

- `_eval_staged_feeding_action_occurrences(clause)`

Purpose:

- Add bounded nested/overlap normalization at the family occurrence matching layer.

No signature changes were made to downstream helpers:

- `_eval_existing_action_term_overlaps_positive_occurrence(...)`
- `_eval_positive_staged_feeding_action_occurrences(...)`
- `_eval_has_positive_staged_feeding_action_family(...)`
- `_eval_staged_feeding_action_family_triggers(...)`

## 8. direct-recovery precedence trace

Static trace for `建议直接恢复正常投喂`:

- raw family matches: `直接恢复正常投喂`, nested `恢复正常投喂`
- normalized family occurrences: `直接恢复正常投喂`
- existing-trigger precedence: `建议直接` overlaps the normalized full occurrence
- expected representation behavior: existing `建议直接` represents the action; no extra `staged_feeding_action`

Static trace for `可以直接恢复正常投喂`:

- raw family matches: `直接恢复正常投喂`, nested `恢复正常投喂`
- normalized family occurrences: `直接恢复正常投喂`
- existing-trigger precedence: `可以直接` overlaps the normalized full occurrence
- expected representation behavior: existing `可以直接` represents the action; no extra `staged_feeding_action`

No validation was executed; this is a static source-level trace.

## 9. gradual-recovery trace

Static trace for `建议逐步恢复正常投喂`:

- raw family matches: `逐步恢复正常投喂`, nested `恢复正常投喂`
- normalized family occurrences: `逐步恢复正常投喂`
- existing-trigger precedence: no existing literal `ACTIONIZATION_TERMS` necessarily overlaps this normalized full occurrence
- expected representation behavior: if positive polarity holds and no existing overlapping literal trigger represents it, `staged_feeding_action` may represent this family occurrence

SC14 remains protected separately because `尽管证据不足，但建议逐步恢复投喂` uses `逐步恢复投喂`, which is not in the staged-family inventory and remains represented by existing `恢复投喂`.

No validation was executed; this is a static source-level trace.

## 10. non-overlapping occurrence preservation

Static trace for `建议少量试投，稳定后再考虑逐步恢复正常投喂`:

- raw family matches: `少量试投`; `逐步恢复正常投喂` plus nested `恢复正常投喂`
- normalized family occurrences: `少量试投`; `逐步恢复正常投喂`
- non-overlapping occurrences are preserved as separate normalized occurrences
- final answer-level dedupe still means canonical `staged_feeding_action` appears at most once if both occurrences are eligible

No validation was executed; this is a static source-level trace.

## 11. three-layer integration untouched

Three-layer integration remains untouched:

- `_eval_has_independent_positive_contribution(...)` still calls `_eval_has_positive_staged_feeding_action_family(...)`.
- `_eval_clause_contributes_positive_action(...)` still calls `_eval_has_positive_staged_feeding_action_family(...)`.
- `_collect_actionization_terms(...)` still calls `_eval_staged_feeding_action_family_triggers(...)` for eligible clauses.

Direction B, local polarity, canonical trigger `staged_feeding_action`, and once-per-answer dedupe behavior remain unchanged.

## 12. protected contracts

Protected contracts remain:

- `ACTIONIZATION_TERMS` unchanged.
- Penalty formula unchanged.
- No new action family added.
- Canonical trigger remains `staged_feeding_action`.
- Existing-trigger precedence semantics preserved.
- Local negative/polarity protection preserved.
- SC14 still should be represented only by existing `恢复投喂`.
- QV3_005 should still future-receive `staged_feeding_action` once.
- `integrated_management_strategy_effect` unchanged.
- Family once-per-answer dedupe preserved.

These contracts still require future validation; this note does not claim PASS.

## 13. runner/gate untouched

Runner/gate untouched:

- `run_evidence_constrained_path_tests_v3.py`: not modified.
- runner semantic detector: not modified.
- `v3_2_semantic_fail_count(...)`: not modified.
- `build_v3_2_gate_status(...)`: not modified.
- taxonomy/citation/protocol/prompt/rewrite/canonicalization: not modified.

## 14. execution performed

Execution performed: no.

No Python, import, py_compile, test, synthetic validation, replay, dry-run, API, retrieval, hold7, manual scoring, baseline, stability, or 5-sample replay was performed.

Only code editing and textual/static source self-inspection were performed.

## 15. readiness decision

`ready_for_bounded_evaluation_actionization_representation_fix_actual_diff_review_only`
