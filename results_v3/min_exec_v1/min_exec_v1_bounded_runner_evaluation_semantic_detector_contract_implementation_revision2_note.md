# min_exec_v1 bounded runner/evaluation semantic detector contract implementation revision2 note

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_implementation_revision_only`.

This revision only fixes the three remaining local control-flow mismatches identified by revision actual diff review. It does not add detector categories, expand word lists, change prompts, or execute experiments.

## 2. Files read/modified

Files read:

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision_note.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

Files modified:

- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision2_note.md`

## 3. Exact functions changed

Runner:

- `integrated_management_domain_groups(...)`
- added `_clause_has_positive_management_domain_contribution(...)`
- added `_local_prefix_scope(...)`
- added `_local_suffix_scope(...)`
- `_action_occurrence_has_local_negative_boundary(...)`
- added `_has_action_occurrence_in_non_question_positive_scope(...)`
- `has_independent_positive_contribution(...)`
- `detect_chinese_forbidden_semantic_risks(...)`

Evaluation:

- `_eval_management_domain_groups(...)`
- added `_eval_clause_has_positive_management_domain_contribution(...)`
- added `_local_prefix_scope(...)`
- added `_local_suffix_scope(...)`
- `_eval_action_occurrence_has_local_negative_boundary(...)`
- `_eval_has_independent_positive_contribution(...)`
- `_eval_clause_contributes_positive_action(...)`

## 4. Question-framing exclusion implementation

Question-framing clauses now participate in the purity check as exclusions, not as positive contribution sources.

For starter sentences, clauses containing question-framing markers such as `题目询问`, `探究`, `为什么`, `为何`, `是否`, or `能否` are skipped when deciding whether the sentence has independent positive contribution. Thus examples such as `题目询问为什么需要恢复投喂` and `探究为什么应增加投喂` can remain pure question framing/restatement rather than becoming P0 or actionization triggers.

This does not restore the old `因此/所以` requirement. If a later independent clause exists, such as `题目询问为什么恢复投喂，但建议逐步恢复投喂`, the later clause still enters normal detection.

## 5. Boundary warning without sentence-wide suppression

`detect_chinese_forbidden_semantic_risks(...)` no longer uses `boundary_phrase_hit -> continue`.

Negative/boundary phrases can still emit P2 warning tags, including QV3_014-style boundary precision tags, but they no longer suppress later independent positive action detection in the same sentence.

Example contract preserved:

- `不能立即恢复投喂，但建议逐步恢复投喂` may emit a negative-boundary warning for the first occurrence and still allow the later staged positive feeding advice into the P0/P1 path.

## 6. Contrast-boundary local scope implementation

Action-local negative scope now treats `但`, `然而`, and `而是` as local contrast boundaries, along with sentence and clause punctuation.

The local prefix/suffix helpers trim candidate negative-governor context at these contrast markers. This prevents a negative governor before `但/然而/而是` from controlling a later positive action occurrence when there is no comma.

## 7. Positive-contributing A-domain implementation

A-domain counting no longer uses whole-sentence bare substring matches.

Runner and evaluation now count A management/action groups only from clauses that are positive contributing management/action scope:

- not pure question-framing;
- has a positive strategy frame, bounded positive effect, clear positive action recommendation, or positive frame plus an action term outside local negative scope.

Locally negated, pure question-framing, diagnostic, history, observation, or record-only domain occurrences do not contribute to the A>=2 requirement. Therefore `不建议增加投喂，但建议通过过滤以降低氨氮风险` does not use the negative feeding occurrence plus positive filtering to form an integrated 2-domain P1.

The frozen A groups are unchanged, and water-state terms still do not enter A.

## 8. Runner/evaluation integrated predicate alignment

Runner `integrated_management_domain_groups(...)` and evaluation `_eval_management_domain_groups(...)` now apply the same positive-contributing-clause rule before adding A groups.

Both surfaces still require:

- A: at least two positive-contributing management/action groups;
- B: the frozen positive frame list with bounded local polarity;
- C: bounded positive effect with local negative-effect exclusion.

No A/B/C word list was expanded.

## 9. Preservation reasoning

QV3_005:

- mixed concession + staged/positive feeding still remains P0;
- boundary warnings no longer suppress later true positive advice.

QV3_006:

- pure question restatement remains non-counted;
- question-framing clauses alone do not trigger P0;
- independent pH-to-feeding action still reaches normal detection and P0 priority.

QV3_022:

- true positive management bundle still supplies positive-contributing feeding + residue_cleaning + filtering domains;
- B and C contracts remain unchanged;
- general A+B+C still produces counted `chinese_semantic_fail:P1:integrated_management_strategy_effect`.

## 10. semantic_fail_count/gate unchanged

`v3_2_semantic_fail_count(...)` was not changed.

`build_v3_2_gate_status(...)` and the gate decision chain were not changed.

## 11. Execution performed

No Python, import, test, py_compile, dry-run, API, sanity25, hold7, manual scoring, rewrite, or canonicalization execution was performed.

Only text reads, grep/sed inspection, git status/diff inspection, and file edits were performed.

## 12. QV3_014 adjacent evidence substitution remains unresolved

QV3_014 adjacent evidence substitution remains unresolved and out of scope for this detector revision.

## 13. Readiness decision

`ready_for_bounded_runner_evaluation_semantic_detector_contract_revision2_actual_diff_review`
