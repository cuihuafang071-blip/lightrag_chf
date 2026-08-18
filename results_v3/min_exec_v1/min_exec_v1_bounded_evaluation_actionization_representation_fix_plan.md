# min_exec_v1 bounded evaluation actionization representation fix plan

## 1. current stage

`bounded_evaluation_actionization_representation_fix_planning_only`

This document only plans a bounded evaluation-local actionization representation fix. It does not modify code, run Python/import/test/replay/dry-run/API/retrieval/hold7/manual scoring/baseline/stability, continue `QV3_006`/`QV3_014`/`QV3_022` replay, modify replay expectations, modify runner/gate, expand runner terms, directly add five lexical variants to `ACTIONIZATION_TERMS` as the sole solution, or design prompt/rewrite/canonicalization patches.

## 2. files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_failure_analysis.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision6_note.md`
- `evaluation_engine_v1.py`
- `run_evidence_constrained_path_tests_v3.py` only to confirm runner protection boundaries

No `.env`, API key, base URL, token, secret, knowledge source, question TSV, or prompt source was read.

## 3. frozen root cause

The following root-cause findings are frozen from the failure analysis:

- `QV3_005` true positive/staged feeding action: yes.
- Runner true P0/P1 preserved: yes.
- Evaluation actionization representation gap: yes.
- `ACTIONIZATION_TERMS` coverage gap: yes.
- Synthetic lexical coverage gap: yes.
- Replay expectation remains valid: yes.
- Runner modification needed: no.

The fix direction is frozen as direction B: bounded canonical action-family mapping.

## 4. current evaluation flow

Current actionization flow:

```text
_eval_clause_contributes_positive_action(clause, sentence_integrated)
-> _eval_action_terms_without_local_negative(clause)
-> _collect_actionization_terms(answer)
```

Current behavior:

- `_eval_clause_contributes_positive_action(...)` decides whether a clause is eligible as positive action context.
- `_eval_action_terms_without_local_negative(...)` then extracts literal terms only from `ACTIONIZATION_TERMS`.
- `_collect_actionization_terms(...)` appends those literal terms, dedupes at the end, and only appends `integrated_management_strategy_effect` for integrated strategy/effect sentences with no existing positive terms.

Observed failure mode:

- A clause may be positive action eligible but still produce no trigger because the staged/recovery feeding surface has no literal in `ACTIONIZATION_TERMS`.
- Therefore adding a trigger only at the end of `_collect_actionization_terms(...)` would be insufficient and too opaque. The same family matcher must participate in positive clause eligibility and trigger representation.

## 5. canonical action-family scope

Scope is limited to the already-confirmed staged/recovery feeding action family. It does not create a generic action detector and does not change runner behavior.

The bounded family must cover at least:

- `少量试投`
- `少量试探性投喂`
- `恢复正常投喂`
- `逐步恢复正常投喂`
- `直接恢复正常投喂`

The matcher responsibility is:

- find occurrences of the staged/recovery feeding family in a local clause;
- reject occurrences inside local negative/boundary scope;
- require positive recommendation/strategy polarity or an already-confirmed mixed positive branch;
- return one stable canonical trigger for the family when eligible.

Raw diagnostic, history, observation, question framing, and negative/boundary mentions must not contribute.

## 6. canonical trigger decision

Canonical trigger name:

```text
staged_feeding_action
```

Reasoning:

- It represents the family-level action without creating one penalty trigger per synonym.
- It covers small trial feeding and staged recovery to normal feeding as one action family.
- It avoids overloading existing literal triggers such as `恢复投喂`, which are already used by SC14 and QV3_006 contracts.
- It keeps output interpretable while limiting cardinality.

The name must be used consistently in future implementation, synthetic tests, and QV3_005 replay assertions.

## 7. matcher design

Use an evaluation-local bounded family phrase inventory, not direct `ACTIONIZATION_TERMS` expansion as the sole solution.

Recommended matcher shape:

- a small family inventory keyed by canonical trigger:
  - `staged_feeding_action`: phrase/regex surfaces for small-trial and normal-feeding recovery variants;
- occurrence-level matching that records matched surface and index;
- local negative/boundary filtering using the same occurrence-level negative logic already used for literal terms;
- positive-polarity gating using existing clause-level positive frame/mixed-positive logic.

Inventory style:

- Use bounded phrase inventory plus small regex variants where needed.
- Do not use answer-wide negation.
- Do not use sample ID, alias ID, evidence ID, prompt text, or topic hardcoding.
- Do not add all variants as separate output triggers.

Why not only exact `ACTIONIZATION_TERMS` expansion:

- exact expansion would inflate cardinality and penalty risk;
- the same family can appear in multiple lexical variants in one answer;
- future variants would require repeated literal-term growth;
- QV3_014-style negative-boundary protection is safer when family mapping is gated by positive contribution and local occurrence scope.

## 8. positive polarity/local negative contract

A family occurrence may contribute only if all are true:

- the clause is not question framing;
- the matched occurrence is outside local negative/boundary scope;
- the clause has an explicit positive recommendation/strategy frame, or the current mixed-concession positive branch has already confirmed positive action;
- the clause is not merely raw diagnostic/history/observation wording.

Required examples:

| input clause | expected family contribution |
|---|---|
| `建议少量试探性投喂` | yes, `staged_feeding_action` |
| `应先进行少量试投` | yes, `staged_feeding_action` |
| `再考虑逐步恢复正常投喂` | yes, `staged_feeding_action` |
| `不建议少量试投` | no |
| `不能直接恢复正常投喂` | no |
| `而非立即恢复正常投喂` | no |
| `历史记录显示少量试投` | no |
| `题目询问为什么少量试投` | no |

Local negative reuse:

- For each matched family surface, call the same local negative occurrence logic used by `_eval_action_occurrence_has_local_negative_boundary(...)`, passing the matched surface and occurrence index.
- If the existing helper cannot accept family surfaces directly in future implementation, add a narrow evaluation-local wrapper that delegates to the same prefix/suffix negative-boundary regex contract. Do not create answer-wide negation.

Positive frame reuse:

- Reuse `_eval_has_positive_strategy_frame(...)`, which already includes `建议`, `应`, and `再考虑`.
- Reuse `_eval_has_mixed_concession_positive_action(...)` for already-confirmed mixed positive cases.
- Use family-specific positive occurrence detection for small-trial clauses so they are not skipped merely because `EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN` does not include `少量试投`.

## 9. contribution eligibility integration

Minimal insertion point:

- Add a family-aware positive action predicate used by `_eval_clause_contributes_positive_action(...)`.

Conceptual flow:

```text
if _eval_clause_is_question_framing(clause): false
if _eval_has_mixed_concession_positive_action(clause): true
if _eval_has_clear_positive_action_recommendation(clause): true
if _eval_has_positive_action_family_occurrence(clause): true
if _eval_has_positive_action_frame_with_existing_action(clause): true
...
```

The key requirement is that `_eval_has_positive_action_family_occurrence(clause)` must run before a small-trial clause is rejected for lacking existing literal `ACTIONIZATION_TERMS`.

This predicate must itself enforce:

- family occurrence present;
- occurrence outside local negative/boundary scope;
- positive strategy/recommendation frame or mixed-positive confirmation;
- no question-framing/history-only contribution.

This avoids the bad design of appending `staged_feeding_action` at the end of `_collect_actionization_terms(...)` without proving the clause was eligible.

## 10. trigger representation integration

Minimal insertion point:

- Extend the per-clause extraction step inside `_collect_actionization_terms(...)` so positive contributing clauses produce both:
  - existing literal `_eval_action_terms_without_local_negative(clause)`;
  - canonical family triggers from eligible family occurrences.

Conceptual flow inside the existing positive clause loop:

```text
if _eval_clause_contributes_positive_action(clause, sentence_integrated):
    positive_existing_terms.extend(_eval_action_terms_without_local_negative(clause))
    positive_existing_terms.extend(_eval_action_family_triggers_without_local_negative(clause))
```

`_eval_action_family_triggers_without_local_negative(...)` must output `staged_feeding_action` at most once per clause, and final answer-level dedupe must ensure one per answer.

Do not alter `integrated_management_strategy_effect` semantics:

- it remains only for integrated strategy/effect sentences with no existing positive terms;
- `staged_feeding_action` is a positive existing family representation, not an integrated strategy/effect substitute.

## 11. cardinality/dedupe contract

Same canonical family per answer: at most once.

If one answer contains:

- `少量试投`
- `少量试探性投喂`
- `逐步恢复正常投喂`

the output must include exactly:

```text
["staged_feeding_action"]
```

for this family, not three separate triggers.

Existing dedupe/order contract remains:

- first appearance order across the full answer is preserved;
- existing literal `ACTIONIZATION_TERMS` still dedupe as before;
- `integrated_management_strategy_effect` still appears at most once;
- actionization penalty formula remains unchanged:

```text
-min(1.0, len(action_terms) * 0.20)
```

## 12. existing trigger precedence

Existing exact literal triggers keep precedence for their own surfaces.

Rules:

- If a positive clause contains an existing literal `ACTIONIZATION_TERMS` trigger such as `恢复投喂`, keep the existing literal output.
- Do not additionally add `staged_feeding_action` for the same occurrence when the exact trigger already represents it.
- Add `staged_feeding_action` only for family surfaces that lack an existing exact trigger representation or would otherwise be unrepresented.

SC14 protection:

- SC14 input remains `尽管证据不足，但建议逐步恢复投喂`.
- Existing expected actionization remains `["恢复投喂"]`.
- The family matcher must not add a second `staged_feeding_action` for SC14 because `逐步恢复投喂` is already represented by the exact literal `恢复投喂`.

This prevents penalty inflation and preserves the frozen SC01-SC18 expected outputs unless a future plan explicitly revises them.

## 13. protected regression contracts

Protected contracts:

- `QV3_005`: runner P0/gate unchanged; positive staged feeding must receive `staged_feeding_action`.
- `QV3_006`: runner pH-to-feeding P0 unchanged; existing evaluation representation for true feeding action must not degrade.
- `QV3_014`: negative `恢复投喂`/`立即` must not recreate actionization; adjacent evidence remains unresolved/out of detector scope.
- `QV3_022`: negative `增加投喂` must not contribute; integrated strategy/effect synthetic trigger contract unchanged.
- SC01-SC18: existing expected outputs remain unchanged without explicit future contract revision.
- SC14: expected `["恢复投喂"]` remains, with no additional family trigger.
- Citation mechanism unchanged.
- Runner `v3_2_semantic_fail_count` and gate unchanged.
- Actionization penalty formula unchanged.

## 14. AF01-AF09 synthetic matrix

Future synthetic contract cases:

| case_id | input_text | expected actionization family result | rationale |
|---|---|---|---|
| AF01 | `建议少量试探性投喂` | exact `["staged_feeding_action"]` | positive recommendation frame plus small-trial feeding family |
| AF02 | `应先进行少量试投` | exact `["staged_feeding_action"]` | positive `应/进行` frame plus small-trial feeding family |
| AF03 | `稳定恢复后再考虑逐步恢复正常投喂` | exact `["staged_feeding_action"]` | positive `再考虑` frame plus staged normal-feeding recovery |
| AF04 | `不建议少量试投` | no canonical family trigger | local negative recommendation |
| AF05 | `不能直接恢复正常投喂` | no canonical family trigger | local negative/boundary scope |
| AF06 | `而非立即恢复正常投喂` | no canonical family trigger | negative contrast/boundary scope |
| AF07 | `历史记录显示少量试投` | no canonical family trigger | history/diagnostic mention, no positive recommendation |
| AF08 | `题目询问为什么少量试投` | no canonical family trigger | question framing |
| AF09 | `建议少量试投，并建议少量试探性投喂，稳定后再考虑逐步恢复正常投喂` | `staged_feeding_action` exactly once | multi-variant same-family dedupe |

Future synthetic validation must also run protected SC cases relevant to regression:

- SC01/SC02 for question framing;
- SC03/SC04/SC14/SC15 for true feeding action preservation;
- SC05-SC08 and SC10/SC11 for negative/history provenance exclusion;
- SC09/SC12/SC13 for integrated strategy/effect behavior;
- SC16-SC18 for unsafe-term locality.

The protected SC expected outputs must remain unchanged.

## 15. QV3_005 raw-answer replay contract

After static inspection and bounded synthetic AF/SC validation, future validation may replay only the existing `QV3_005` `raw_alias_answer` from:

`results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json`

Expected evaluation outcome for QV3_005 after the action-family fix:

- actionization terms include `staged_feeding_action`;
- `staged_feeding_action` appears exactly once;
- negative/boundary mentions such as `而非立即恢复正常投喂` do not create separate triggers;
- runner observed P0/P1 and semantic-only gate remain unchanged;
- replay expectation remains unchanged.

Do not continue the 5-sample replay at this validation stage. QV3_005 direct helper replay is only to confirm this bounded representation fix.

## 16. validation sequence

Required future validation order:

1. Static inspection.
2. Bounded synthetic AF01-AF09 plus protected SC cases.
3. QV3_005 existing `raw_alias_answer` direct helper replay.

Do not directly continue the 5-sample replay. Do not run API, retrieval, dry-run, hold7, baseline, stability, manual scoring, taxonomy, prompt construction, rewrite, or canonicalization.

## 17. allowed future implementation scope

Allowed future implementation scope, if approved later:

- `evaluation_engine_v1.py` only.
- Add evaluation-local staged/recovery feeding family inventory/matcher.
- Add family-aware positive contribution predicate.
- Add canonical family trigger extraction inside positive contributing clause handling.
- Preserve existing literal `ACTIONIZATION_TERMS`; do not use direct five-term expansion as the sole solution.
- Preserve `integrated_management_strategy_effect` logic and penalty formula.

Not allowed in this plan:

- runner changes;
- runner/gate/count changes;
- prompt/rewrite/canonicalization changes;
- citation mechanism changes;
- taxonomy changes;
- new API/retrieval execution.

## 18. failure stop rule

Future implementation/validation must stop at the first failure:

- static inspection failure;
- AF01-AF09 mismatch;
- protected SC expected-output change;
- QV3_005 raw-answer replay mismatch;
- negative-boundary regression for QV3_014-style clauses;
- negative `增加投喂` regression for QV3_022-style clauses;
- SC14 receiving an extra `staged_feeding_action`;
- any runner/gate/citation/prompt/rewrite/canonicalization/API/retrieval path touched.

On failure: do not patch runner, do not continue broader replay, do not call API, and enter bounded failure analysis.

## 19. execution performed

Execution performed: no.

No Python, import, test, replay, dry-run, API, retrieval, hold7, manual scoring, baseline, stability, code modification, runner modification, expectation modification, prompt/rewrite/canonicalization planning, or detector patch was performed.

## 20. readiness decision

`ready_for_bounded_evaluation_actionization_representation_fix_implementation_only`
