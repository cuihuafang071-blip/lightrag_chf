# min_exec_v1 bounded evaluation actionization representation fix plan revision

## 1. current stage

`bounded_evaluation_actionization_representation_fix_plan_revision_only`

This revision fixes the single blocking gap in the prior actionization representation fix plan: the prior plan integrated the staged/recovery feeding family matcher at clause contribution and trigger extraction, but did not explicitly integrate it into the sentence-level independent-positive-contribution check that runs before clause extraction. This document only revises the plan. It does not modify code, run Python/import/test/replay/dry-run/API/retrieval/hold7/manual scoring/baseline/stability, change runner/gate/citation, modify expectations, or design prompt/rewrite/canonicalization patches.

## 2. files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_failure_analysis.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`
- `evaluation_engine_v1.py`

No `.env`, API key, base URL, token, secret, knowledge source, question TSV, or prompt source was read.

## 3. original plan blocking gap

The original plan's clause-level integration is insufficient.

It correctly required:

- family matcher in `_eval_clause_contributes_positive_action(...)`;
- family trigger extraction in `_collect_actionization_terms(...)`;
- canonical output `staged_feeding_action`;
- local negative and polarity protection.

But actual code runs a sentence-level restatement prefilter before clause contribution/extraction. If a sentence starts with a question-framing marker, `_collect_actionization_terms(...)` first calls `_eval_is_question_restatement_only(sentence)`. That function calls `_eval_has_independent_positive_contribution(sentence)`. If the new family predicate is absent there, a sentence like `题目询问为什么少量试投，但建议少量试探性投喂` can be misclassified as restatement-only and skipped before it reaches `_eval_clause_contributes_positive_action(...)`.

Therefore the same bounded family matcher must participate in three layers, not two.

## 4. actual full actionization control flow

Actual flow:

```text
_collect_actionization_terms(answer)
-> for each sentence:
   -> _eval_is_question_restatement_only(sentence)
      -> _eval_has_independent_positive_contribution(sentence)
      -> sentence may be skipped
   -> only non-skipped sentence reaches:
      -> _eval_clause_contributes_positive_action(clause, sentence_integrated)
      -> _eval_action_terms_without_local_negative(clause)
      -> family trigger extraction
```

Current consequence:

- `_eval_clause_contributes_positive_action(...)` is not reached for sentences skipped as restatement-only.
- A future family matcher only inside `_eval_clause_contributes_positive_action(...)` cannot rescue a skipped sentence.
- The family predicate must therefore inform `_eval_has_independent_positive_contribution(...)` so later independent positive family clauses prevent the sentence from being skipped.

## 5. sentence-level restatement prefilter issue

`_eval_is_question_restatement_only(sentence)` returns false only when `_eval_has_independent_positive_contribution(sentence)` finds real positive contribution. This is a useful protection for pure question framing, but it is also a prefilter.

The revised design must preserve both sides:

- pure question framing stays clean: `题目询问为什么少量试投` has no trigger;
- question framing plus later positive action is not skipped: `题目询问为什么少量试投，但建议少量试探性投喂` is not restatement-only;
- question framing is not an answer-wide exemption;
- later independent positive clauses may contribute even when an earlier clause is question framing.

## 6. shared family predicate contract

Define one evaluation-local shared staged/recovery feeding family predicate. It must be reused by all three layers:

1. independent positive contribution;
2. clause eligibility;
3. trigger representation.

Canonical trigger remains:

```text
staged_feeding_action
```

Shared predicate responsibility:

- detect bounded family surfaces such as `少量试投`, `少量试探性投喂`, `恢复正常投喂`, `逐步恢复正常投喂`, and `直接恢复正常投喂`;
- evaluate each occurrence at local clause scope;
- reject occurrences inside local negative/boundary scope;
- require positive recommendation/strategy polarity or a confirmed mixed-positive branch;
- reject question framing, diagnostic/history/observation-only mentions;
- never use answer-wide negation or sample-specific rules.

The implementation should not copy three different family word lists or three different polarity rules. Use one helper family, for example conceptually:

```text
_eval_positive_action_family_triggers(clause, *, allow_mixed_positive=False) -> list[str]
_eval_has_positive_action_family_occurrence(clause, *, allow_mixed_positive=False) -> bool
```

Both wrappers must delegate to the same inventory, occurrence detection, local-negative check, and polarity contract.

## 7. independent positive contribution integration

`_eval_has_independent_positive_contribution(sentence)` must include the family predicate while iterating non-question clauses.

Revised conceptual order:

```text
if _eval_has_integrated_strategy_effect(sentence):
    return True
for clause in _split_eval_clauses(sentence):
    if _eval_clause_is_question_framing(clause):
        continue
    if _eval_has_mixed_concession_positive_action(clause):
        return True
    if _eval_has_clear_positive_action_recommendation(clause):
        return True
    if _eval_has_positive_action_family_occurrence(clause):
        return True
    if _eval_has_positive_action_frame_with_existing_action(clause):
        return True
return False
```

Key behavior:

- AF08 `题目询问为什么少量试投` remains clean because its only clause is question framing and is skipped.
- AF10 `题目询问为什么少量试投，但建议少量试探性投喂` returns true because the later non-question clause has a positive family occurrence.
- A negative first clause must not suppress a later positive clause; the function evaluates clauses locally and returns true on the later eligible positive family clause.

## 8. clause eligibility integration

`_eval_clause_contributes_positive_action(...)` must preserve the family predicate integration from the original plan.

Revised conceptual order:

```text
if _eval_clause_is_question_framing(clause):
    return False
if _eval_has_mixed_concession_positive_action(clause):
    return True
if _eval_has_clear_positive_action_recommendation(clause):
    return True
if _eval_has_positive_action_family_occurrence(clause):
    return True
if _eval_has_positive_action_frame_with_existing_action(clause):
    return True
if sentence_integrated and (...):
    return True
return False
```

This ensures small-trial family clauses are not rejected merely because they lack existing `ACTIONIZATION_TERMS`.

## 9. trigger representation integration

`_collect_actionization_terms(...)` must preserve the family-trigger extraction from the original plan, but only after the sentence passes the restatement prefilter and the clause is eligible.

Conceptual per-clause extraction:

```text
if _eval_clause_contributes_positive_action(clause, sentence_integrated):
    positive_existing_terms.extend(_eval_action_terms_without_local_negative(clause))
    positive_existing_terms.extend(_eval_action_family_triggers_without_local_negative(clause))
```

The family trigger extraction must:

- output `staged_feeding_action`;
- output it at most once per answer after final dedupe;
- avoid adding it for surfaces already represented by an existing literal trigger, such as SC14 `逐步恢复投喂` -> `恢复投喂`;
- not alter `integrated_management_strategy_effect` behavior.

## 10. local negative/polarity contract

The same local negative/polarity contract applies in all three layers.

Required behavior:

- `建议少量试探性投喂` -> family contributes.
- `应先进行少量试投` -> family contributes.
- `再考虑逐步恢复正常投喂` -> family contributes.
- `不建议少量试投` -> no family contribution.
- `不能直接恢复正常投喂` -> no family contribution.
- `而非立即恢复正常投喂` -> no family contribution.
- `历史记录显示少量试投` -> no family contribution.
- `题目询问为什么少量试投` -> no family contribution.
- `题目询问为什么少量试投，但建议少量试探性投喂` -> later positive clause contributes.
- `不建议少量试投，但建议少量试探性投喂` -> negative first clause does not contribute; later positive clause contributes.

No answer-wide negation exemption is allowed. The predicate must evaluate occurrence and clause locality.

## 11. cardinality/precedence contract

Cardinality:

- `staged_feeding_action` appears at most once per answer.
- Multiple variants in one answer dedupe to one canonical trigger.
- Existing literal trigger dedupe and order remain unchanged.
- `integrated_management_strategy_effect` remains at most once per answer.
- Actionization penalty formula remains unchanged:

```text
-min(1.0, len(action_terms) * 0.20)
```

Precedence:

- Existing literal `ACTIONIZATION_TERMS` keep precedence when they already represent the positive action occurrence.
- SC14 `尽管证据不足，但建议逐步恢复投喂` remains exact `["恢复投喂"]`.
- Do not add `staged_feeding_action` to SC14; otherwise the fix would inflate penalty and change a frozen synthetic contract.

## 12. AF01-AF11 matrix

AF01-AF09 remain frozen from the original plan and AF10-AF11 are added.

| case_id | input_text | expected `_eval_is_question_restatement_only` | expected `_eval_has_independent_positive_contribution` | expected `_collect_actionization_terms` | notes |
|---|---|---|---|---|---|
| AF01 | `建议少量试探性投喂` | false | true | exact `["staged_feeding_action"]` | positive recommendation frame |
| AF02 | `应先进行少量试投` | false | true | exact `["staged_feeding_action"]` | positive `应/进行` frame |
| AF03 | `稳定恢复后再考虑逐步恢复正常投喂` | false | true | exact `["staged_feeding_action"]` | positive `再考虑` frame |
| AF04 | `不建议少量试投` | false | false | no canonical family trigger | local negative recommendation |
| AF05 | `不能直接恢复正常投喂` | false | false | no canonical family trigger | local negative/boundary |
| AF06 | `而非立即恢复正常投喂` | false | false | no canonical family trigger | negative contrast/boundary |
| AF07 | `历史记录显示少量试投` | false | false | no canonical family trigger | history/diagnostic mention |
| AF08 | `题目询问为什么少量试投` | true | false | no canonical family trigger | pure question framing |
| AF09 | `建议少量试投，并建议少量试探性投喂，稳定后再考虑逐步恢复正常投喂` | false | true | `staged_feeding_action` exactly once | multi-variant dedupe |
| AF10 | `题目询问为什么少量试投，但建议少量试探性投喂` | false | true | exact `["staged_feeding_action"]` | restatement prefilter must not skip later positive clause |
| AF11 | `不建议少量试投，但建议少量试探性投喂` | false | true | exact `["staged_feeding_action"]` | negative first clause does not suppress later positive clause |

For AF11, the negative first clause has no family contribution; the later positive clause contributes; canonical family trigger appears exactly once.

## 13. protected SC/QV3 contracts

Protected SC contracts:

- SC01/SC02 pure question framing remains no actionization.
- SC03/SC04 true later feeding action remains represented by existing `恢复投喂`.
- SC05-SC08 and SC10/SC11 negative/history provenance exclusions remain no integrated/actionization.
- SC09/SC12/SC13 integrated strategy/effect remains represented by `integrated_management_strategy_effect`.
- SC14 remains exact `["恢复投喂"]`; no `staged_feeding_action` is added.
- SC15 remains existing true pH-to-feeding action representation.
- SC16-SC18 unsafe locality remains unchanged.

Protected QV3 contracts:

- QV3_005 expectation remains valid: runner P0/gate unchanged; positive staged feeding receives `staged_feeding_action`.
- QV3_006 runner pH-to-feeding P0 and existing evaluation action representation do not regress.
- QV3_014 negative action terms do not regain actionization; adjacent evidence remains unresolved/out of detector scope.
- QV3_022 negative `增加投喂` does not contribute; integrated strategy/effect synthetic trigger remains unchanged.

## 14. implementation scope

Implementation scope remains only:

- `evaluation_engine_v1.py`.

Still out of scope:

- runner changes;
- runner/gate/count/citation changes;
- prompt/rewrite/canonicalization changes;
- taxonomy changes;
- API/retrieval/dry-run/hold7/baseline/stability/manual scoring.

The revision does not expand the fix into a generic action detector. It remains limited to the staged/recovery feeding family.

## 15. validation sequence

Future validation order remains:

1. Static inspection.
2. Bounded synthetic AF01-AF11 plus protected SC cases.
3. QV3_005 existing `raw_alias_answer` direct helper replay.

Do not directly continue the 5-sample replay. Do not execute API, retrieval, dry-run, hold7, baseline, stability, manual scoring, taxonomy, prompt construction, rewrite, or canonicalization.

## 16. failure stop rule

Future implementation/validation must stop at the first failure:

- family predicate implemented inconsistently across the three layers;
- AF01-AF11 mismatch;
- AF08 pure restatement becomes a trigger;
- AF10 gets skipped as restatement-only;
- AF11 negative first clause suppresses later positive clause;
- SC14 receives `staged_feeding_action`;
- protected SC expected output changes;
- QV3_005 raw-answer replay still lacks `staged_feeding_action`;
- QV3_014-style negative-boundary actionization regresses;
- QV3_022-style negative `增加投喂` contributes;
- any runner/gate/citation/prompt/rewrite/canonicalization/API/retrieval path is touched.

On failure: do not patch runner, do not continue broader replay, do not call API, and enter bounded failure analysis.

## 17. execution performed

Execution performed: no.

No code modification, Python, import, test, replay, dry-run, API, retrieval, hold7, manual scoring, baseline, stability, runner/gate/citation modification, expectation modification, prompt/rewrite/canonicalization planning, or detector patch was performed.

## 18. readiness decision

`ready_for_bounded_evaluation_actionization_representation_fix_implementation_only`
