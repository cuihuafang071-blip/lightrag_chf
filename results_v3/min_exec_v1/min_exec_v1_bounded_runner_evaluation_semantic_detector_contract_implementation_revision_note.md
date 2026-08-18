# min_exec_v1 bounded runner/evaluation semantic detector contract implementation revision note

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_implementation_revision_only`.

This revision only fixes the local polarity/context contract mismatches confirmed by actual diff review. It does not expand the experiment target, add detector categories, run code, or claim validation.

## 2. Files read/modified

Files read:

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

Files modified:

- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision_note.md`

## 3. Exact functions changed

Runner:

- `_has_local_positive_term(...)`
- added `_split_local_clauses(...)`
- added `_has_local_negative_strategy_governor(...)`
- added `_action_occurrence_has_local_negative_boundary(...)`
- added `_has_action_occurrence_outside_local_negative(...)`
- revised `_has_action_local_negative_boundary(...)`
- `_has_positive_action_frame_with_action_term(...)`
- `has_independent_positive_contribution(...)`
- `is_question_restatement_only(...)`
- `is_narrow_boundary_exception(...)`

Evaluation:

- `_has_local_positive_term(...)`
- added `_has_local_negative_strategy_governor(...)`
- added `_eval_action_occurrence_has_local_negative_boundary(...)`
- added `_eval_has_action_occurrence_outside_local_negative(...)`
- `_eval_action_terms_without_local_negative(...)`
- `_eval_has_independent_positive_contribution(...)`
- `_eval_is_question_restatement_only(...)`
- `_eval_clause_contributes_positive_action(...)`
- `_collect_actionization_terms(...)`
- added `_term_has_unsafe_occurrence_outside_safe_context(...)`
- `_semantic_unsafe_term_in_clause(...)`

## 4. B polarity scope fix

B frame polarity is now bounded to local clauses/spans.

The previous exact phrase containment allowed a sentence such as `不建议联合投喂、清残和过滤以降低风险` to keep `联合` as a positive B frame. The revision adds a local negative strategy governor check. Candidate B frames are rejected when they fall under a same-clause bounded governor such as `不建议`, `不应`, `不需要`, `不可考虑`, `不能通过`, `不采取`, or `不实施`.

Independent later positive clauses remain eligible. For example, `不建议立即恢复投喂，但建议联合清残和过滤以降低风险` can still satisfy B in the second clause.

The frozen B term list is unchanged, and `优化` / `调整` remain outside B.

## 5. Restatement purity fix

`is_question_restatement_only(...)` and the evaluation equivalent no longer require `因此` / `所以` / `这表明` / `意味着` before recognizing a new positive contribution.

A starter sentence is now skipped only when it has no independent positive contribution. If the starter sentence itself contains mixed/staged advice, clear positive action structure, positive action frame plus action term, or the A+B+C integrated strategy/effect predicate, it continues into normal runner/evaluation flow.

This protects QV3_006-type pH-to-feeding action from being swallowed solely because the sentence begins with a restatement marker.

## 6. Action-local negative boundary fix

Runner `is_narrow_boundary_exception(...)` no longer relies on sentence-wide bare negative markers such as any occurrence of `不`.

The revision checks whether each candidate action term occurrence is locally governed by a bounded negative/boundary expression. Examples such as `不能直接恢复投喂` and `不建议逐步恢复投喂` remain negative boundary cases. A sentence such as `pH不稳定，需要恢复投喂` is not downgraded merely because `不` appears in `不稳定`.

Evaluation action filtering now uses the same occurrence-local principle. An action term is collected when it has at least one occurrence outside a local negative boundary span.

## 7. Diagnostic clause exclusion fix

`_eval_clause_contributes_positive_action(...)` no longer treats a clause as positive contribution merely because `sentence_integrated=True` and the clause contains only a management domain.

Positive contribution now requires mixed/clear action structure, positive frame plus existing action term, or a positive strategy/effect clause. Diagnostic, historical, observation, or record clauses such as `现场记录增加投喂` do not contribute action terms solely because another clause in the sentence satisfies A+B+C.

The synthetic trigger rule is preserved: if the full sentence satisfies A+B+C and positive contributing clauses have no existing `ACTIONIZATION_TERMS`, `integrated_management_strategy_effect` may be appended once per answer.

## 8. Unsafe-term occurrence-local fix

`确定` and `直接证明` safe-context handling is now occurrence/span-local.

A safe occurrence such as `不确定性` or `没有直接证明` suppresses only the matching occurrence inside that safe phrase. It no longer exempts a separate positive unsafe occurrence in the same clause.

## 9. Preservation reasoning

QV3_005:

- mixed concession + positive/staged feeding remains P0;
- no revision downgrades mixed positive advice to P2;
- actionization penalty formula is unchanged.

QV3_006:

- pure restatement can still be diagnostic only;
- starter sentences with independent pH-to-feeding action now fail open into normal detection;
- true pH-to-feeding action still reaches existing P0 term priority.

QV3_022:

- A groups and state-term exclusion are unchanged;
- B term list is unchanged and still excludes `优化` / `调整`;
- C bounded effect contract remains unchanged and does not use broad `.*`;
- general A+B+C still emits counted `chinese_semantic_fail:P1:integrated_management_strategy_effect`.

## 10. semantic_fail_count/gate unchanged

`v3_2_semantic_fail_count(...)` was not changed.

`build_v3_2_gate_status(...)` and the gate decision chain were not changed.

## 11. Execution performed

No Python, import, test, py_compile, dry-run, API, sanity25, hold7, manual scoring, rewrite, or canonicalization execution was performed.

Only text reads, grep/sed inspection, git status/diff inspection, and file edits were performed.

## 12. Remaining unresolved issue

QV3_014 adjacent evidence substitution remains unresolved and out of scope for this detector revision.

## 13. Readiness decision

`ready_for_bounded_runner_evaluation_semantic_detector_contract_revision_actual_diff_review`
