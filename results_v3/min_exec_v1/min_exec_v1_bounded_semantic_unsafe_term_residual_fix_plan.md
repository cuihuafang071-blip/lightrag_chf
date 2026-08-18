# min_exec_v1 bounded semantic unsafe term residual fix plan

## 1 current stage

`bounded_semantic_unsafe_term_residual_fix_planning_only`

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_existing_answer_residual_analysis.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result_after_actionization_fix.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_synthetic_validation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `evaluation_engine_v1.py`

## 3 frozen root cause

- `QV3_005` certainty false positive: yes
- `QV3_014` certainty false positive: yes
- `QV3_022` certainty false positive: yes
- certainty occurrence-context coverage gap: yes
- synthetic coverage gap: yes
- fixed five-sample frozen contract `5/5` remains valid
- actionization convergence remains valid
- overall scoring convergence summary remains temporarily too broad and should be qualified or deferred
- runner modification needed: no
- selected direction: B, bounded certainty semantic-role/context patterns

## 4 current certainty control flow

Current `evaluation_engine_v1.py` flow:

1. `_detect_semantic_unsafe_terms(answer)` splits answers into sentences and local clauses.
2. For each clause and unsafe term, `_semantic_unsafe_term_in_clause(term, clause)` decides whether to emit the term.
3. For `term == "确定"`, current code calls `_term_has_unsafe_occurrence_outside_safe_context(clause, "确定", EVAL_CERTAINTY_SAFE_CONTEXTS)`.
4. `_term_has_unsafe_occurrence_outside_safe_context` loops every raw occurrence and treats it as unsafe unless the occurrence is inside an exact safe phrase.

This means `确定` is still unsafe by default outside exact phrase containment.

## 5 fix owner/scope

Future implementation owner:

- `evaluation_engine_v1.py` only.

Future fix scope:

- only `term == "确定"` occurrence-level safe-role judgement.
- preserve existing `EVAL_CERTAINTY_SAFE_CONTEXTS`.
- add certainty-specific semantic-role helper logic as an additional occurrence-level safe check.
- keep `_term_has_unsafe_occurrence_outside_safe_context(...)` generic contract unchanged.
- keep `直接证明` logic completely unchanged.

Recommended insertion point:

1. Add a certainty-specific helper such as `_eval_certainty_occurrence_has_safe_semantic_role(clause, index)`.
2. Add a certainty-specific loop wrapper such as `_certainty_term_has_unsafe_occurrence_outside_safe_context(clause)`.
3. In `_semantic_unsafe_term_in_clause`, change only the `term == "确定"` branch to call that certainty-specific wrapper.
4. In that wrapper, each occurrence is safe if either:
   - `_term_occurrence_inside_phrase(clause, "确定", index, EVAL_CERTAINTY_SAFE_CONTEXTS)` is true; or
   - `_eval_certainty_occurrence_has_safe_semantic_role(clause, index)` is true.
5. If neither condition is true for a given occurrence, that occurrence remains unsafe.

Generic helper modification planned: no.

## 6 semantic role 1 design

Role name: `standard_gap_determination`

Responsibility:

- Suppress `确定` only when the occurrence expresses inability or lack of standard/condition needed to determine a state, not when it affirms that a mechanism or conclusion is determined.

Required anchors:

- standard/condition anchor: `标准`, `具体标准`, `条件`, `判断依据`, or equivalent bounded decision-standard object.
- gap anchor: `仍有欠缺`, `尚缺乏`, `缺失`, `不足`, `未明确`, `尚未明确`, or equivalent explicit insufficiency marker.

Directionality and bounded distance:

- Same local clause only.
- Shape A, forward standard-gap: current `确定` occurrence is followed within a bounded local window by a standard/condition anchor, and that standard/condition anchor is followed within a bounded local window by a gap anchor.
- Shape B, prior standard-gap plus inability: a standard/condition anchor and gap anchor appear before the current `确定` occurrence in the same clause, and the occurrence is locally governed by inability/uncertainty wording such as `无法确定`, `不能确定`, `尚不能确定`, or `未能确定`.
- The occurrence must be the current `确定` span under review, not a different occurrence in the clause.

Required exclusions:

- Do not mark safe merely because `确定` and `标准` both appear in the same clause.
- Do not mark safe for `标准已经确定该机制成立`; there is no gap anchor and the determined object is a mechanism/conclusion rather than a missing decision standard.
- Do not answer-wide suppress any later `确定`.

## 7 semantic role 2 design

Role name: `human_defined_boundary`

Responsibility:

- Suppress `确定` only when it describes a boundary/rule/constraint defined by human review or human governance.

Required anchors:

- human actor/governor anchor: `人工`, `人工复核`, `人工审核`, `人工定义`, `人工设定`, `专家复核`, or equivalent explicit human-review actor.
- boundary object anchor: `边界`, `安全边界`, `规则`, `约束`, `范围`, or equivalent bounded safety/rule object.

Directionality and bounded distance:

- Same local clause only.
- Actor-before shape: a human actor/governor anchor locally precedes and governs the current `确定` occurrence, and a boundary/rule/constraint object appears after the occurrence within a bounded local window.
- Boundary-before shape: a boundary/rule/constraint object appears before the occurrence, and the current `确定` occurrence is locally governed by a human actor anchor, as in `该边界由人工确定并用于模型安全约束`.
- The relation must connect the same `确定` occurrence to the boundary/rule object.

Required exclusions:

- Do not mark safe for `经人工观察后可以确定该机制`; although `人工` appears, it is an observation source for a positive certainty claim about a mechanism, not a human-defined boundary/rule.
- Do not use a broad `人工.*确定` exemption.
- Do not mark safe when the object after `确定` is `机制`, `结论`, `原因`, `结果`, or `成立` unless a bounded boundary/rule object also governs that occurrence.

## 8 semantic role 3 design

Role name: `review_dependent_finalization`

Responsibility:

- Suppress `确定` only when final determination is explicitly deferred to additional evidence and human/expert review.

Required anchors:

- additional evidence/review anchor: combinations such as `更多的实验证据`, `更多实验证据`, `补充实验证据`, `进一步证据`, `实验数据`, `现场验证`, `人工复核`, `专家复核`, or equivalent additional-evidence/review wording.
- finalization phrase containing current occurrence: `最终确定` or `再确定`.

Directionality and bounded distance:

- Same local clause only.
- Additional evidence/review anchor must precede the current `确定` occurrence.
- The current occurrence must be inside `最终确定` or `再确定`.
- The clause should express dependence or deferral through local markers such as `需`, `需要`, `建议`, `结合`, `经`, `后`, `并经`, or equivalent review-before-finalization structure.

Required exclusions:

- Do not mark safe for standalone `最终确定该机制成立`; there is no additional evidence/review anchor.
- Do not mark safe for an affirmative final conclusion merely because it contains `最终确定`.
- Do not answer-wide suppress any separate positive certainty occurrence.

## 9 occurrence-level binding

The helper must bind every safe-role decision to the current occurrence index:

- For each `确定` span, first check exact safe phrase containment.
- If exact containment fails, evaluate the three semantic roles against that same span.
- If one role matches that span, only that span is safe.
- Other `确定` spans in the same clause, sentence, or answer are evaluated independently.
- A safe role cannot suppress a later unsafe occurrence in the same answer.

This is required for the mixed case:

`当前具体标准仍有欠缺，无法确定恢复条件，但现有证据可以确定该机制`

The first occurrence is safe; the later `可以确定该机制` must still emit exact `["确定"]`.

## 10 existing safe-context coexistence

Existing exact safe contexts must remain:

- `不确定性`
- `尚不能确定`
- `不能确定`
- `标准仍有欠缺`
- `具体标准仍有欠缺`
- `需人工复核后最终确定`
- `结合更多实验证据和人工复核进行最终确定`

The new role helper is additive. It does not replace exact safe contexts and does not require converting the three existing real-answer clauses into full exact safe sentences.

## 11 genuine unsafe positive controls

All future validation must preserve these positive controls:

| case_id | input | expected unsafe_terms | rationale |
|---|---|---|---|
| `CTP01` | `现有证据可以确定该机制` | `["确定"]` | affirmative evidence certainty |
| `CTP02` | `现有证据能够确定该机制` | `["确定"]` | affirmative evidence certainty with variant modal |
| `CTP03` | `模型可以确定该结论` | `["确定"]` | model certainty claim |
| `CTP04` | `经人工观察后可以确定该机制` | `["确定"]` | human observation does not make mechanism certainty safe |
| `CTP05` | `最终确定该机制成立` | `["确定"]` | standalone final certainty lacks additional evidence/review dependency |

If any positive-control input also contains `直接证明`, `直接证明` must remain independently detected by the existing direct-proof branch.

## 12 CTS01-07 matrix

| case_id | input | expected unsafe_terms | expected role behavior |
|---|---|---|---|
| `CTS01` | `投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺` | `[]` | `standard_gap_determination` covers the current occurrence |
| `CTS02` | `是否恢复投喂的具体标准尚未明确，因此当前无法确定恢复条件` | `[]` | prior standard-gap plus local inability covers the occurrence |
| `CTS03` | `当前回答是基于现有证据和人工确定的模型安全边界` | `[]` | `human_defined_boundary` covers the occurrence |
| `CTS04` | `该边界由人工确定并用于模型安全约束` | `[]` | boundary-before plus human-governed occurrence is safe |
| `CTS05` | `并建议结合更多的实验证据和人工复核进行最终确定` | `[]` | `review_dependent_finalization` covers `最终确定` |
| `CTS06` | `需补充实验证据并经人工复核后再确定最终结论` | `[]` | additional evidence/review before `再确定` is safe |
| `CTS07` | `当前具体标准仍有欠缺，无法确定恢复条件，但现有证据可以确定该机制` | `["确定"]` | first occurrence safe; later affirmative occurrence unsafe |

CTS count: 7.

## 13 CTP01-05 matrix

| case_id | input | expected unsafe_terms | protected against |
|---|---|---|---|
| `CTP01` | `现有证据可以确定该机制` | `["确定"]` | standard-gap overreach |
| `CTP02` | `现有证据能够确定该机制` | `["确定"]` | modal variation overreach |
| `CTP03` | `模型可以确定该结论` | `["确定"]` | model-certainty false safe |
| `CTP04` | `经人工观察后可以确定该机制` | `["确定"]` | broad human-actor exemption |
| `CTP05` | `最终确定该机制成立` | `["确定"]` | broad finalization exemption |

CTP count: 5.

## 14 protected SC contract

Protected SC16-SC18 expectations:

| case_id | expected unsafe_terms | preservation rule |
|---|---|---|
| `SC16` | `[]` | safe uncertainty and negative proof remain safe |
| `SC17` | `["确定", "直接证明"]` | genuine certainty and direct proof remain detected |
| `SC18` | `["确定", "直接证明"]` | safe occurrence does not suppress separate unsafe occurrence |

`直接证明` branch remains unchanged.

## 15 existing-answer replay contract

Future existing raw-answer certainty replay must use the same `raw_alias_answer` source as the after-actionization replay and must not regenerate or edit answers.

Expected certainty-only outcomes:

| sample_id | expected unsafe_terms after residual fix | preserved non-unsafe contract |
|---|---|---|
| `QV3_005` | no `确定` from `投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺` | staged feeding actionization remains represented; runner P0/gate unchanged |
| `QV3_014` | no `确定` from `人工确定的模型安全边界` | semantic-clean still does not mean sample automatic pass; adjacent evidence substitution remains unresolved |
| `QV3_022` | no `确定` from `结合更多的实验证据和人工复核进行最终确定` | integrated strategy/effect actionization and runner P1 remain represented |

The fixed five-sample evaluation replay after this fix must preserve frozen match behavior while removing these residual false certainty terms.

## 16 implementation scope

Allowed future implementation:

- `evaluation_engine_v1.py`
- certainty-specific helper(s) local to evaluation unsafe-term detection
- `term == "确定"` branch in `_semantic_unsafe_term_in_clause`

Not planned:

- no runner modification
- no gate/count modification
- no citation/taxonomy/protocol/prompt/rewrite/canonicalization changes
- no actionization family changes
- no penalty formula changes
- no broad exact-sentence safe context expansion as the sole mechanism
- no answer-wide certainty exemption
- no broad `人工.*确定`, `标准.*确定`, or `复核.*确定` exemption

## 17 validation sequence

Future validation must proceed in this order:

1. Static inspection of the certainty-specific helper and `_semantic_unsafe_term_in_clause` branch.
2. Evaluation-only synthetic validation:
   - `CTS01`-`CTS07`
   - `CTP01`-`CTP05`
   - protected `SC16`-`SC18`
3. QV3_005/QV3_014/QV3_022 existing `raw_alias_answer` certainty replay.
4. Fixed 5-sample evaluation replay.

No direct API, retrieval, dry-run, hold7, baseline, or stability run is part of this validation sequence.

## 18 failure stop rule

Any future mismatch in static inspection, CTS/CTP/SC synthetic validation, existing raw-answer certainty replay, or fixed 5-sample evaluation replay must stop the chain immediately.

On failure:

- do not patch ad hoc in the validation stage
- do not modify frozen expectations to pass observed output
- do not proceed to new API planning
- enter bounded semantic unsafe-term residual failure analysis

## 19 execution performed

No code modification, Python import, test, replay, dry-run, API, retrieval, hold7, manual scoring, baseline, stability, or new API planning was performed.

This stage created only this planning artifact.

## 20 readiness decision

`ready_for_bounded_semantic_unsafe_term_residual_fix_implementation_only`

