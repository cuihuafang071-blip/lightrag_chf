# min_exec_v1 bounded semantic unsafe term residual fix implementation note

## 1 current stage

`bounded_semantic_unsafe_term_residual_fix_implementation_only`

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_role2_correction.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_existing_answer_residual_analysis.md`
- `evaluation_engine_v1.py`

## 3 files modified

- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_implementation_note.md`

## 4 frozen root cause

Existing-real-answer replay retained false positive `unsafe_terms=["确定"]` for:

- QV3_005 standard-gap wording: `确定可以恢复正常投喂的具体标准仍有欠缺`
- QV3_014 human-defined boundary wording: `人工确定的模型安全边界`
- QV3_022 review-dependent finalization wording: `更多的实验证据和人工复核进行最终确定`

The issue is evaluation unsafe-term occurrence classification only. Runner revision6, gate/count, citation, taxonomy, actionization, and penalty formula remain out of scope.

## 5 exact constants/inventories added

Added evaluation-local frozen inventories:

- `EVAL_CERTAINTY_STANDARD_ANCHORS`
- `EVAL_CERTAINTY_GAP_ANCHORS`
- `EVAL_CERTAINTY_INABILITY_GOVERNORS`
- `EVAL_CERTAINTY_DETERMINATION_OBJECTS`
- `EVAL_CERTAINTY_HUMAN_ACTORS`
- `EVAL_CERTAINTY_BOUNDARY_OBJECTS`
- `EVAL_CERTAINTY_EVIDENCE_ANCHORS`
- `EVAL_CERTAINTY_REVIEW_ANCHORS`
- `EVAL_CERTAINTY_DEFERRAL_MARKERS`

`EVAL_CERTAINTY_SAFE_CONTEXTS` was not modified.

## 6 production role helper

Implemented production helper:

`_eval_certainty_occurrence_safe_role(current_clause: str, certainty_index: int, previous_clause: str | None = None, separator_before_current: str = "") -> str | None`

Return values are limited to:

- `standard_gap_determination`
- `human_defined_boundary`
- `review_dependent_finalization`
- `None`

Supporting helpers added for bounded matching:

- `_eval_between_is_bounded(...)`
- `_eval_find_terms(...)`
- `_eval_has_standard_gap_sequence(...)`
- `_eval_certainty_standard_gap_same_clause(...)`
- `_eval_certainty_standard_gap_previous_clause(...)`
- `_eval_certainty_human_defined_boundary(...)`
- `_eval_certainty_review_dependent_finalization(...)`
- `_certainty_clause_has_unsafe_occurrence(...)`

No second test-only role classifier was added.

## 7 role1 implementation

Implemented `standard_gap_determination` same-clause forward grammar:

- current `确定`
- 0-16 non-clause-terminator chars
- frozen standard anchor
- 0-12 non-clause-terminator chars
- frozen gap anchor

This is implemented in `_eval_certainty_standard_gap_same_clause(...)`.

## 8 role1 previous provenance

Implemented direct-previous provenance in `_eval_certainty_standard_gap_previous_clause(...)`:

- previous clause must contain standard anchor -> 0-12 chars -> gap anchor
- separator before current clause must be `，` or `,`
- current clause must contain frozen inability governor -> 0-4 chars -> current `确定` -> 0-12 chars -> determination object
- only direct previous clause is passed by `_detect_semantic_unsafe_terms(...)`

Intervening clauses reset provenance because only the immediately preceding clause is supplied.

## 9 role2 corrected grammar A

Implemented corrected actor-before definitional morphology in `_eval_certainty_human_defined_boundary(...)`:

- `actor + 确定 + boundary object`
- `actor + 确定的 + boundary object`

The old arbitrary actor bridge is not implemented.

## 10 role2 grammar B

Preserved final-revision grammar B:

- boundary object
- 0-4 non-clause-terminator chars
- `由`
- 0-6 non-clause-terminator chars
- human actor
- 0-4 non-clause-terminator chars
- current `确定`

## 11 role3 implementation

Implemented `review_dependent_finalization` in `_eval_certainty_review_dependent_finalization(...)`:

- at least one frozen evidence anchor before current `确定`
- at least one frozen review anchor before current `确定`
- earlier anchor to current `确定` span no more than 40 non-clause-terminator chars
- current `确定` belongs to `最终确定` or `再确定`
- a frozen deferral marker appears within 0-24 chars before current `确定`

Single evidence-only or review-only contexts do not satisfy the role.

## 12 certainty-specific detection flow

Changed `_detect_semantic_unsafe_terms(...)` so each sentence uses `_split_eval_clauses_with_separators(...)`.

For each clause:

1. `确定` occurrences are evaluated by `_certainty_clause_has_unsafe_occurrence(...)` with current clause, direct previous clause, and separator before current clause.
2. Other unsafe terms continue through `_semantic_unsafe_term_in_clause(...)`.
3. `确定` is skipped in the generic term loop to avoid double evaluation.

Changed `_semantic_unsafe_term_in_clause(...)` only for the `term == "确定"` branch so single-clause callers use the same certainty occurrence helper without previous-clause provenance.

## 13 exact safe-context priority

`_certainty_clause_has_unsafe_occurrence(...)` checks exact `EVAL_CERTAINTY_SAFE_CONTEXTS` containment before calling `_eval_certainty_occurrence_safe_role(...)`.

If exact containment matches, the occurrence is safe without requiring a role helper return value.

## 14 occurrence independence

`_certainty_clause_has_unsafe_occurrence(...)` iterates each `确定` occurrence independently.

A safe exact context or safe semantic role for one occurrence does not suppress a later occurrence in the same clause, sentence, or answer.

## 15 protected contracts

Protected by implementation scope:

- CTS01-CTS07 contract intended to be supported.
- CTP01-CTP06 genuine unsafe controls intended to remain unsafe.
- CTX01-CTX04 separator/reset controls intended to be supported.
- SC16 exact safe and SC17/SC18 genuine unsafe/direct-proof behavior intended to be preserved.
- Existing exact safe contexts unchanged.
- Generic unsafe helper unchanged.
- Direct-proof branch unchanged.
- Actionization convergence code unchanged.
- Fixed five-sample frozen contract historical result not modified.

No validation PASS is claimed in this note.

## 16 runner/gate/actionization untouched

No changes were made to:

- `run_evidence_constrained_path_tests_v3.py`
- runner revision6 detector
- `v3_2_semantic_fail_count`
- `build_v3_2_gate_status`
- citation/taxonomy/protocol/prompt/rewrite/canonicalization code
- `ACTIONIZATION_TERMS`
- staged feeding family helpers
- actionization penalty formula

## 17 execution performed

No Python import, py_compile, test, synthetic validation, replay, dry-run, API, retrieval, hold7, manual scoring, baseline, stability, or secret access was performed.

Only code editing and textual/static source self-inspection were performed.

## 18 readiness decision

`ready_for_bounded_semantic_unsafe_term_residual_fix_actual_diff_review_only`

