# min_exec_v1 bounded runner/evaluation semantic detector contract implementation revision5 note

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_implementation_revision5_only`.

This revision only fixes the sticky effect-continuation provenance issue confirmed by revision4 actual diff review. It does not add A/B/C terms, add diagnostic/history phrase lists, change prompts, retrieval, rerank, taxonomy, gate logic, citation/alias logic, protocol, minimal execution wiring, knowledge sources, question TSVs, rewrite, canonicalization, or historical artifacts.

## 2. Files read/modified

Files read:

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision2_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision3_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision4_note.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

Files modified:

- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision5_note.md`

## 3. Exact functions changed

Runner:

- added `_split_local_clauses_with_separators(...)`
- added `_separator_allows_effect_continuation(...)`
- `_effect_match_has_positive_integrated_scope(...)`
- `has_bounded_positive_effect_phrase(...)`

Evaluation:

- added `_split_eval_clauses_with_separators(...)`
- added `_eval_separator_allows_effect_continuation(...)`
- `_eval_effect_match_has_positive_integrated_scope(...)`
- `_eval_has_bounded_positive_effect(...)`

## 4. Sticky continuation root cause

Revision4 introduced effect-continuation provenance, but the implementation used a sticky boolean. Once a positive management/strategy clause set `effect_continuation_allowed=True`, later unrelated effect clauses could keep borrowing that earlier provenance until sentence end. This let diagnostic, historical, or observation-style effect clauses provide C even after a contrast separator or an intervening non-continuation clause.

## 5. Bounded single-step continuation rule

The replacement rule is local and single-step:

- an effect clause with its own positive strategy/action provenance can directly provide C;
- an effect-only clause can borrow provenance only from the directly previous eligible positive management/strategy clause;
- eligible previous provenance requires same existing positive strategy/action provenance plus positive management-domain contribution;
- no A/B/C frozen term list was changed.

## 6. Separator/contrast termination rule

The runner and evaluation now preserve the separator before each local clause. `但`, `然而`, `而是`, `；`, and `;` terminate effect continuation. A comma-style separator can carry continuation only from the immediately preceding eligible clause.

This prevents contrast and semicolon-separated history/diagnostic effects from borrowing earlier positive provenance.

## 7. Reset/consumption rule

Continuation state is recomputed after every clause. If a clause is not an eligible positive management/strategy clause, the next clause has no continuation. Because continuation is derived only from the direct previous clause, it cannot remain sticky to sentence end and cannot propagate through unrelated middle clauses.

## 8. Runner/evaluation alignment

Runner and evaluation use the same structure:

- separator-preserving clause split;
- local contrast/semicolon termination;
- direct-previous positive continuation only;
- same-clause positive provenance still directly satisfies effect scope;
- no phrase-list exclusion for `历史记录`, `现场观察`, `数据显示`, or similar diagnostic/history wording.

## 9. False-P1 examples reasoning

`建议调整投喂并清残，但历史记录显示过滤降低氨氮风险`:

- A/B may be available from the first positive clause;
- the effect clause follows `但`, so continuation is terminated;
- the historical effect clause has no own positive strategy/action provenance;
- integrated P1 should not form.

`建议调整投喂并清残，当前证据仍不足，过滤降低氨氮风险`:

- the middle evidence-insufficiency clause is not eligible positive management/strategy provenance;
- it resets the direct-previous continuation state;
- the later effect clause cannot borrow from the earlier positive clause;
- integrated P1 should not form.

`建议调整投喂并清残；历史效果显示过滤降低风险`:

- semicolon terminates continuation;
- the history/effect clause has no own positive strategy/action provenance;
- integrated P1 should not form.

## 10. Positive cross-clause/QV3_022 preservation

Positive adjacent cross-clause strategy/effect remains preserved:

- `建议联合调整投喂、清残和过滤，以降低氨氮风险` still has a direct comma continuation from the positive management clause to the effect clause.
- `建议调整投喂并清残，同时可考虑过滤，以降低氨氮风险` still has the effect clause directly after an eligible positive filtering clause.
- QV3_022-type real positive multi-domain strategy/effect remains covered because positive A/B provenance and bounded positive C remain available from positive adjacent strategy/effect scope.

## 11. QV3_005/QV3_006 preservation

QV3_005 mixed-concession/staged feeding P0 logic was not changed.

QV3_006 true pH-to-feeding P0 logic was not changed. Question-framing and boundary/contrast fixes from revision2 remain intact because this revision only narrows effect-continuation provenance.

## 12. semantic_fail_count/gate unchanged

`v3_2_semantic_fail_count(...)` was not changed.

`build_v3_2_gate_status(...)` and the gate chain were not changed.

## 13. Execution performed

No Python, import, test, py_compile, dry-run, API, sanity25, hold7, manual scoring, rewrite, or canonicalization execution was performed.

Only text reads, grep/sed inspection, git status/diff inspection, and file edits were performed.

## 14. QV3_014 adjacent evidence unresolved

QV3_014 adjacent evidence substitution remains unresolved and out of scope for this detector revision.

## 15. Readiness decision

`ready_for_bounded_runner_evaluation_semantic_detector_contract_revision5_actual_diff_review`
