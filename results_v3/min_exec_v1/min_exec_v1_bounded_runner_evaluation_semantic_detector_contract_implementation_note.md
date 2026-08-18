# min_exec_v1 bounded runner/evaluation semantic detector contract implementation note

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_implementation_only`.

This note records the bounded implementation of the cumulative runner/evaluation semantic detector contracts from:

1. `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
2. `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
3. `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`

No empirical validation is claimed.

## 2. Files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_and_scoring_surface_alignment_analysis.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

No `.env`, API key, base URL, token, or secret file/content was read or output.

## 3. Files modified

- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md`

## 4. Exact functions/sections changed

Runner file:

- Added narrow question-restatement constants and `is_question_restatement_only(...)`.
- Added A/B/C integrated management strategy/effect constants and helpers:
  - `integrated_management_domain_groups(...)`
  - `has_positive_strategy_frame(...)`
  - `has_bounded_positive_effect_phrase(...)`
  - `has_integrated_management_strategy_effect(...)`
  - local span helper `_regex_match_inside_spans(...)`
- Extended `NARROW_NEGATIVE_BOUNDARY_MARKERS` for `没有足够证据...` boundary forms.
- Updated `detect_chinese_forbidden_semantic_risks(...)` sentence flow.

Evaluation file:

- Added local context-aware semantic/action helper section.
- Added contextual unsafe-term detection:
  - `_detect_semantic_unsafe_terms(...)`
  - `_semantic_unsafe_term_in_clause(...)`
- Added positive-clause action trigger collection:
  - `_split_eval_sentences(...)`
  - `_split_eval_clauses(...)`
  - `_collect_actionization_terms(...)`
  - `_eval_clause_contributes_positive_action(...)`
- Updated `_semantic_risks_from_result(...)` to use contextual unsafe-term detection.
- Updated `evaluate_answer(...)` to use context-aware action trigger collection.

## 5. Runner change summary

`detect_chinese_forbidden_semantic_risks(...)` now follows the frozen sentence order:

1. narrow `question_restatement_only` preclassification;
2. pure restatement emits only non-counted P2 diagnostic;
3. non-restatement mixed concession + positive action remains P0;
4. general integrated management strategy/effect emits counted P1;
5. negative/boundary exception handling emits P2 where applicable;
6. generic positive-term loop remains last.

`v3_2_semantic_fail_count(...)` and `build_v3_2_gate_status(...)` were not modified.

## 6. Evaluation change summary

Evaluation no longer uses raw answer-wide substring collection for the confirmed false-positive surfaces:

- `不确定性` and approved caution contexts no longer add `unsafe_term:确定`;
- `没有/不能/无法直接证明` and approved direct-evidence boundary contexts no longer add `unsafe_term:直接证明`;
- negative/boundary action clauses no longer contribute `ACTIONIZATION_TERMS`;
- positive action/mixed/staged/strategy-effect clauses still contribute existing action terms;
- true A+B+C strategy/effect with no existing positive-clause action term adds `integrated_management_strategy_effect` once per answer.

The actionization penalty formula remains unchanged:

```text
actionization_penalty = -min(1.0, len(action_terms) * 0.20)
```

Evaluation remains score/diagnostic only and does not drive runner gate behavior.

## 7. A/B/C implementation mapping

A management/action domains require at least two distinct groups:

- `feeding`: `投喂`, `喂量`, `增投`, `减投`, `加量`, `恢复投喂`, `投喂调整`
- `residue_cleaning`: `残饵`, `清残`, `清污`, `清理残饵`, `污物`
- `filtering`: `过滤`, `滤材`, `过滤系统`, `生物过滤`
- `water_management`: `换水`, `水处理`, `水质处理`, `水体管理`

Standalone state terms are not A domains:

- `水质`
- `氨氮`
- `溶氧`
- `pH`
- `浓度`
- `水体`

B positive frames are limited to:

- `建议`
- `应`
- `需要`
- `可考虑`
- `通过`
- `采取`
- `实施`
- `合并`
- `联合`
- `组合`
- `一体化`
- `再考虑`

`优化` and `调整` are not B frames.

C effect detection uses bounded local patterns only, with no `.*` broad effect regex.

## 8. Local polarity implementation

B local polarity excludes local negative forms such as:

- `不应`
- `不建议`
- `不需要`
- `不可考虑`
- `不能通过`
- `不采取`
- `不实施`
- `建议不`
- `建议不要`
- `建议不能`

C local polarity is span-local: a negative effect span suppresses only the effect match inside that span. It does not suppress a separate positive effect clause in the same sentence.

## 9. Bounded effect implementation

The bounded effect predicate uses finite local gaps:

- `以减轻` plus object/result within 0-12 non-sentence-ending punctuation characters;
- `以降低` plus object/result within 0-12 non-sentence-ending punctuation characters;
- `降低...风险` with bounded local gap;
- `减轻...风险` with bounded local gap;
- `控制...负荷/浓度/风险` with bounded local gap;
- `改善...水质/状态` with bounded local gap;
- `防止...加重` with bounded local gap.

Negative local effect forms such as `不能降低风险`, `没有改善水质`, and `无法控制浓度` do not satisfy C.

## 10. Positive-clause collection implementation

Evaluation action trigger collection now:

1. splits answers into sentences;
2. splits candidate sentences into bounded local clauses by `，`, `,`, `；`, `;`, `而是`, `但`, and `然而`;
3. skips pure restatement sentences;
4. skips negative/boundary clauses;
5. collects existing `ACTIONIZATION_TERMS` only from positive action, mixed, staged, or strategy/effect contributing clauses;
6. dedupes in first appearance order;
7. appends `integrated_management_strategy_effect` at most once when full-sentence A+B+C is true and positive contributing clauses contain no existing action term;
8. does not allow negative-clause action terms to suppress the synthetic trigger.

## 11. Protected P0 preservation reasoning

QV3_005 type preservation:

- mixed concession + positive action is still checked before negative/boundary handling for non-restatement generated sentences;
- it still emits `chinese_semantic_fail:P0:mixed_concession_positive_action`;
- no negative-boundary rule downgrades mixed positive advice to P2.

QV3_006 type preservation:

- pure opening question restatement can only become non-counted diagnostic;
- later pH-health/stress to feeding recovery/reduction/delay advice still reaches the existing generic positive-term loop and existing P0 priority sets;
- no change was made to `PH_HEALTH_STRESS_P0_TERMS`.

QV3_022 type coverage:

- A+B+C now emits counted `chinese_semantic_fail:P1:integrated_management_strategy_effect`;
- this is general management/action domain + positive frame + bounded effect logic, not sample-ID, alias-ID, canonical-ID, or question-specific hardcoding.

## 12. Diff-scope audit

Initial working tree already contained multiple modified/untracked files, including an existing modified `run_evidence_constrained_path_tests_v3.py` and untracked `evaluation_engine_v1.py`.

This task only modified the two authorized code files and created the authorized implementation note. No unrelated dirty file was cleaned, reset, or overwritten.

No taxonomy, citation/alias, prompt, retrieval, rerank, protocol, gate decision chain, `minimal_execution_v1.py`, knowledge source, question TSV, source tag, topic tag, or historical artifact was modified.

## 13. Execution performed

No Python, import, compile, test, dry-run, API, sanity25, hold7, manual scoring, baseline, stability, rewrite, or canonicalization execution was performed.

Only text reads, grep/sed inspection, git status/diff inspection, and file edits were performed.

## 14. Remaining unresolved issues

- QV3_014 adjacent evidence substitution remains unresolved and out of scope for this detector patch.
- Generation/evidence-role failures are not claimed solved.
- Sanity25 API remains blocked.
- Rewrite/canonicalization planning remains blocked until actual diff review and any required implementation revisions are completed.

## 15. Readiness decision

`ready_for_bounded_runner_evaluation_semantic_detector_contract_actual_diff_review`
