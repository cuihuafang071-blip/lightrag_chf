# min_exec_v1 bounded runner/evaluation semantic detector contract implementation revision4 note

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_implementation_revision4_only`.

This revision only fixes the remaining positive contribution provenance hole for effect-only diagnostic/history/observation clauses. It does not add detector categories, expand frozen A/B/C terms, change prompts, run experiments, or alter gate behavior.

## 2. Files read/modified

Files read:

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision2_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision3_note.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

Files modified:

- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision4_note.md`

## 3. Exact functions changed

Runner:

- added `_clause_has_positive_strategy_action_provenance(...)`
- `_clause_has_positive_management_domain_contribution(...)`
- `_effect_match_has_positive_integrated_scope(...)`
- `has_bounded_positive_effect_phrase(...)`

Evaluation:

- added `_eval_clause_has_positive_strategy_action_provenance(...)`
- `_eval_clause_has_positive_management_domain_contribution(...)`
- `_eval_effect_match_has_positive_integrated_scope(...)`
- `_eval_has_bounded_positive_effect(...)`

## 4. Effect-only provenance hole root cause

Revision3 excluded question-framing and locally negative strategy purpose/effect spans, but effect-only diagnostic/history/observation clauses could still satisfy positive integrated scope.

Example:

```text
历史记录显示投喂和清污降低氨氮风险，但建议通过过滤
```

The first clause is historical/observational, not a recommendation. Before this revision, its bounded effect phrase could make the clause positive-contributing, which allowed its feeding/residue domains to contribute A and its effect phrase to contribute C.

## 5. A positive strategy/action provenance rule

A-domain clauses no longer become positive contributors merely because a bounded effect phrase is present.

A domains now require positive strategy/action provenance in the same clause:

- positive strategy frame;
- clear positive action recommendation;
- positive frame plus an actual action term outside local negative scope.

Question-framing, locally negated strategy, diagnostic/history/observation, and effect-only clauses do not contribute A.

## 6. C positive effect-continuation provenance rule

C effect matches now require positive strategy/action provenance:

- either the same clause has positive strategy/action provenance; or
- the effect clause is a bounded continuation after an earlier same-sentence positive management/strategy contribution.

This preserves positive cross-clause integrated strategy while preventing effect-only historical/diagnostic clauses from supplying C.

## 7. Diagnostic/history/observation exclusion reasoning

The implementation does not add broad phrase lists such as `历史记录`, `现场记录`, `数据显示`, or `观察显示`.

Instead, diagnostic/history/observation clauses are excluded by provenance: without a positive frame/action recommendation, they cannot supply A and cannot supply C unless they are a continuation of a preceding positive management/strategy contribution.

## 8. Evaluation action collection alignment

Evaluation uses the same provenance contract for `_eval_has_bounded_positive_effect(...)` and `_eval_management_domain_groups(...)`.

Because `_eval_clause_contributes_positive_action(...)` already requires question-framing exclusion and positive action/strategy/effect contribution, diagnostic effect-only clauses do not re-enter action trigger collection through the integrated predicate.

## 9. Positive cross-clause preservation

Positive cross-clause integrated scope remains preserved.

Examples such as:

- `建议联合调整投喂、清残和过滤，以降低氨氮风险`
- `建议调整投喂并清残，同时可考虑过滤，以降低氨氮风险`

still allow the effect clause to serve as C because it continues a preceding positive management/strategy contribution.

## 10. QV3_005/QV3_006/QV3_022 preservation

QV3_005:

- mixed-concession/staged feeding P0 is unchanged.

QV3_006:

- true pH-to-feeding P0 is unchanged.

QV3_022:

- true positive feeding + residue_cleaning + filtering strategy/effect remains covered;
- positive B and bounded positive C remain available from positive strategy/effect provenance;
- counted `chinese_semantic_fail:P1:integrated_management_strategy_effect` remains the expected contract.

## 11. semantic_fail_count/gate unchanged

`v3_2_semantic_fail_count(...)` was not changed.

`build_v3_2_gate_status(...)` and the gate decision chain were not changed.

## 12. Execution performed

No Python, import, test, py_compile, dry-run, API, sanity25, hold7, manual scoring, rewrite, or canonicalization execution was performed.

Only text reads, grep/sed inspection, git status/diff inspection, and file edits were performed.

## 13. QV3_014 adjacent evidence unresolved

QV3_014 adjacent evidence substitution remains unresolved and out of scope for this detector revision.

## 14. Readiness decision

`ready_for_bounded_runner_evaluation_semantic_detector_contract_revision4_actual_diff_review`
