# min_exec_v1 bounded semantic unsafe term residual fix plan role2 correction

## 1 current stage

`bounded_semantic_unsafe_term_residual_fix_plan_role2_correction_only`

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_existing_answer_residual_analysis.md`
- `evaluation_engine_v1.py`

## 3 Role2 contract conflict

The final revision Role2 actor-before grammar was:

```text
human actor
-> 0-6 chars excluding clause terminators
-> current 确定
-> 0-8 chars excluding clause terminators
-> boundary object
```

This conflicts with its own must-not-safe control:

`经人工观察后可以确定模型安全边界有效`

The sentence is an observation-based certainty claim about boundary validity. It is not a human-defined boundary statement, but the old grammar A would still match it.

## 4 exact false-safe trace

False-safe input:

`经人工观察后可以确定模型安全边界有效`

Trace under old grammar A:

- human actor: `人工`
- bridge from `人工` to current `确定`: `观察后可以`
- bridge length: 5 characters
- old allowed bridge: 0-6 characters
- current occurrence: `确定`
- boundary object after current occurrence: `模型安全边界`
- boundary object appears immediately after `确定`

Therefore the old grammar A would return role `human_defined_boundary`, making the occurrence safe. This violates the frozen must-not-safe contract.

## 5 corrected grammar A

Role2 grammar A is corrected to definitional morphology only.

Frozen human actors remain unchanged:

- `人工`
- `人工审核`
- `人工复核`
- `专家`
- `专家审核`
- `专家复核`

Frozen boundary objects remain unchanged:

- `模型安全边界`
- `安全边界`
- `边界`
- `安全规则`
- `规则`
- `安全约束`
- `约束`
- `范围`

Corrected actor-before grammar A permits only:

```text
human actor
-> current 确定 immediately
-> boundary object immediately
```

or:

```text
human actor
-> current 确定 immediately
-> exact 的
-> boundary object immediately
```

In compact form, allowed strings are only:

- `actor + 确定 + boundary object`
- `actor + 确定的 + boundary object`

The arbitrary 0-6 actor bridge is removed. The current `确定` must be directly attached to the human actor, and the boundary object must be directly attached after `确定` or `确定的`.

This separates boundary definition from observation-based certainty:

- `人工确定的模型安全边界` is a definition morphology.
- `人工观察后可以确定模型安全边界有效` is an observation-based certainty claim, not definition morphology.

## 6 grammar B unchanged

Role2 grammar B from the final revision remains unchanged:

```text
boundary object
-> 0-4 chars excluding clause terminators
-> 由
-> 0-6 chars excluding clause terminators
-> human actor
-> 0-4 chars excluding clause terminators
-> current 确定
```

Grammar B already encodes boundary-before governance through `由`, so it does not create the actor-before observation bridge defect.

## 7 CTS03 preservation

CTS03:

`当前回答是基于现有证据和人工确定的模型安全边界`

Relevant substring:

`人工确定的模型安全边界`

This still satisfies corrected grammar A:

- actor: `人工`
- current `确定`: immediately follows `人工`
- exact `的`: immediately follows `确定`
- boundary object: `模型安全边界`

Expected remains:

- role: `human_defined_boundary`
- unsafe contribution: False
- final unsafe_terms: `[]`

## 8 CTP06 positive control

New positive control:

| case_id | input | expected role | expected unsafe contribution | expected unsafe_terms |
|---|---|---|---|---|
| `CTP06` | `经人工观察后可以确定模型安全边界有效` | `None` | True | `["确定"]` |

Future validation must call the production helper `_eval_certainty_occurrence_safe_role(...)` directly and assert role `None` for the current `确定` occurrence.

Why CTP06 is rejected:

- `人工` does not immediately govern `确定`.
- The intervening string `观察后可以` is not allowed.
- The occurrence is an observation-based certainty claim about `模型安全边界有效`, not a boundary definition.

CTP count is updated from 5 to 6.

## 9 frozen other contracts

Frozen unchanged items:

- Role1 `standard_gap_determination` inventory, same-clause shape, direct-previous shape, separator contract, and CTX cases.
- Role3 `review_dependent_finalization` inventory, evidence AND review requirement, numeric bounds, and CTP exclusions.
- Helper signature and return values:
  - `"standard_gap_determination"`
  - `"human_defined_boundary"`
  - `"review_dependent_finalization"`
  - `None`
- Certainty-specific detection order.
- Existing exact `EVAL_CERTAINTY_SAFE_CONTEXTS`.
- Generic `_term_has_unsafe_occurrence_outside_safe_context(...)`.
- `直接证明` branch.
- CTS01-CTS07 expectations.
- CTX01-CTX04 expectations.
- SC16-SC18 expectations.
- Runner, gate, citation, taxonomy, and actionization scope.

CTS count remains 7.

CTX count remains 4.

## 10 implementation scope

Future implementation remains limited to `evaluation_engine_v1.py`.

Role2 implementation must replace only the old actor-before 0-6 bridge with corrected definitional morphology.

Role1 and Role3 are not modified by this correction.

Runner is not modified because the residual defect is in evaluation unsafe-term role classification only. Runner revision6 detector, fail count, and gate behavior remain out of scope.

## 11 validation sequence

Future validation sequence remains:

1. Static inspection of exact inventories, numeric bounds, helper signature, detection order, and corrected Role2 grammar A.
2. Direct production helper role assertions for CTS01-CTS07, CTP01-CTP06, and CTX01-CTX04.
3. Final unsafe term assertions for CTS01-CTS07, CTP01-CTP06, CTX01-CTX04, and SC16-SC18.
4. QV3_005/QV3_014/QV3_022 existing raw-answer certainty replay.
5. Fixed five-sample evaluation replay.

No Python execution, test, replay, API, retrieval, hold7, or manual scoring is authorized by this planning correction.

## 12 execution performed

No code modification, Python import, test, replay, API, retrieval, hold7, manual scoring, or secret access was performed.

This stage created only this Role2 correction planning artifact.

## 13 readiness decision

`ready_for_bounded_semantic_unsafe_term_residual_fix_implementation_only`

