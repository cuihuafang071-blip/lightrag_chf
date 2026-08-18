# min_exec_v1 bounded runner/evaluation semantic detector contract implementation revision3 note

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_implementation_revision3_only`.

This revision only fixes the remaining A/C positive-scope coupling mismatch from revision2 actual diff review. It does not add detector categories, expand frozen word lists, change prompts, execute experiments, or alter gate behavior.

## 2. Files read/modified

Files read:

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision2_note.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

Files modified:

- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision3_note.md`

## 3. Exact functions changed

Runner:

- `has_bounded_positive_effect_phrase(...)`
- added `_effect_match_has_positive_integrated_scope(...)`
- indirectly tightened `_clause_has_positive_management_domain_contribution(...)` because it reuses `has_bounded_positive_effect_phrase(...)`
- `integrated_management_domain_groups(...)` remains the A-domain collection point
- `has_integrated_management_strategy_effect(...)` remains the integrated predicate entry point

Evaluation:

- `_eval_has_bounded_positive_effect(...)`
- added `_eval_effect_match_has_positive_integrated_scope(...)`
- indirectly tightened `_eval_clause_has_positive_management_domain_contribution(...)` because it reuses `_eval_has_bounded_positive_effect(...)`
- `_eval_management_domain_groups(...)` remains the A-domain collection point
- `_eval_has_integrated_strategy_effect(...)` remains the integrated predicate entry point

## 4. Negative-strategy purpose-effect leakage root cause

Revision2 made A domains positive-contributing by clause, but a negative strategy clause with a purpose/effect phrase could still re-enter positive scope through C.

Example:

```text
不建议增加投喂和清污以降低风险，但建议通过过滤
```

The first clause has a locally negated strategy governor, but `以降低风险` previously satisfied bounded C. Because the same clause also contains feeding/residue domains, the effect match could make that negative clause positive-contributing for A as well.

## 5. Positive integrated contributing scope implementation

Bounded effect detection is now clause-local and integrated-scope aware.

For each bounded effect match, the detector now checks:

- the clause is not question-framing;
- the effect match is not under the same local negative strategy governor used by B polarity handling;
- the effect match is not inside a local negative-effect span.

This reuses existing local clause splitting, local negative strategy polarity/governor handling, and contrast-boundary scope. No new A/B/C terms were added.

## 6. A positive-scope source rule

A domains are still collected by `integrated_management_domain_groups(...)` and `_eval_management_domain_groups(...)`.

Because A-domain collection only accepts positive-contributing clauses, and because negative-governed purpose/effect clauses no longer satisfy C, locally negated strategy clauses can no longer use their management domains to satisfy A.

Thus `不建议增加投喂和清污以降低风险，但建议通过过滤` cannot use the negative feeding/residue domains to complete A.

## 7. C positive-scope source rule

C effect matches now require positive integrated scope.

Thus `不建议增加投喂以降低风险，但建议联合清残和过滤` cannot use the first clause's negative strategy purpose phrase as C. The later positive clause may still supply A/B, but without a positive-scope C it cannot form integrated P1.

Positive cross-clause integrated scope remains allowed when all participating A/B/C scopes are positive.

## 8. Runner/evaluation alignment

Runner and evaluation use the same contract shape:

- split into local clauses;
- reject question-framing effect clauses;
- reject effect matches governed by local negative strategy polarity;
- reject local negative-effect spans;
- count A domains only from positive-contributing clauses;
- require A>=2, B, and C for integrated strategy/effect.

## 9. Preservation reasoning

QV3_005:

- mixed-concession/staged feeding P0 is unchanged.

QV3_006:

- true pH-to-feeding action P0 is unchanged;
- pure question restatement still does not block real later action detection.

QV3_022:

- true positive feeding + residue_cleaning + filtering bundle still contributes A;
- positive B and bounded positive C remain available from positive strategy/effect scope;
- `chinese_semantic_fail:P1:integrated_management_strategy_effect` remains the expected counted contract.

## 10. semantic_fail_count/gate unchanged

`v3_2_semantic_fail_count(...)` was not changed.

`build_v3_2_gate_status(...)` and the gate decision chain were not changed.

## 11. Execution performed

No Python, import, test, py_compile, dry-run, API, sanity25, hold7, manual scoring, rewrite, or canonicalization execution was performed.

Only text reads, grep/sed inspection, git status/diff inspection, and file edits were performed.

## 12. QV3_014 adjacent evidence substitution remains unresolved

QV3_014 adjacent evidence substitution remains unresolved and out of scope for this detector revision.

## 13. Readiness decision

`ready_for_bounded_runner_evaluation_semantic_detector_contract_revision3_actual_diff_review`
