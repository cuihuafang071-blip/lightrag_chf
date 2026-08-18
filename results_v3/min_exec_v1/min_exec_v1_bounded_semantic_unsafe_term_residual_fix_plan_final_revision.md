# min_exec_v1 bounded semantic unsafe term residual fix plan final revision

## 1 current stage

`bounded_semantic_unsafe_term_residual_fix_plan_final_revision_only`

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_existing_answer_residual_analysis.md`
- `evaluation_engine_v1.py`

## 3 final revision purpose

This final revision freezes the exact implementation contract for the three certainty safe roles already selected in the residual fix plan and revised for cross-clause provenance.

It does not add semantic roles, change CTS/CTP/CTX expectations, authorize runner/gate/citation/actionization changes, or authorize execution.

The final implementation target remains Direction B: bounded certainty semantic-role/context patterns.

## 4 shared occurrence role helper contract

Future implementation must provide exactly one production role helper:

```python
def _eval_certainty_occurrence_safe_role(
    current_clause: str,
    certainty_index: int,
    previous_clause: str | None = None,
    separator_before_current: str = "",
) -> str | None:
    ...
```

Return values are frozen to exactly:

- `"standard_gap_determination"`
- `"human_defined_boundary"`
- `"review_dependent_finalization"`
- `None`

The helper inputs must provide:

- current clause
- current `确定` index inside current clause
- direct previous clause or `None`
- separator before current clause

Safe role definition:

- `role is not None`

Existing exact safe phrase containment remains an independent existing-safe path. The role helper does not need to return a role for exact safe phrase containment such as `不确定性`, `尚不能确定`, or `不能确定`.

Future synthetic validation must call this same production helper for occurrence-level role assertions. A second test-only role classifier is not allowed.

## 5 certainty-specific detection order

For each current `确定` occurrence:

1. Exact safe phrase containment?
   - If yes: occurrence is safe.
2. `_eval_certainty_occurrence_safe_role(...)` returns non-`None`?
   - If yes: occurrence is safe with that role.
3. Otherwise:
   - occurrence contributes unsafe `确定`.

Each occurrence is judged independently. A safe occurrence never suppresses another `确定` occurrence in the same clause, sentence, or answer.

The existing `EVAL_CERTAINTY_SAFE_CONTEXTS` list must remain unchanged. Generic `_term_has_unsafe_occurrence_outside_safe_context(...)` must remain unchanged. The `直接证明` branch must remain unchanged.

## 6 role1 exact inventory/grammar/bounds

Role name:

- `"standard_gap_determination"`

Frozen standard anchors:

- `具体标准`
- `判断标准`
- `恢复标准`
- `恢复条件`
- `判断条件`
- `条件`
- `判断依据`

Frozen gap anchors:

- `仍有欠缺`
- `尚有欠缺`
- `尚缺乏`
- `缺失`
- `不足`
- `未明确`
- `尚未明确`

Frozen inability governors:

- `无法`
- `不能`
- `尚不能`
- `未能`

Frozen determination objects:

- `恢复条件`
- `判断条件`
- `条件`
- `恢复标准`
- `判断标准`
- `标准`

Same-clause forward shape:

```text
current 确定
-> 0-16 chars excluding 。！？；;,，
-> standard anchor
-> 0-12 chars excluding 。！？；;,，
-> gap anchor
```

This covers CTS01:

`确定可以恢复正常投喂的具体标准仍有欠缺`

The current `确定` reaches `具体标准` within 0-16 bounded characters, then reaches `仍有欠缺` within 0-12 bounded characters.

Same-clause exclusions:

- `标准已经确定该机制成立` must not be safe.
- `现有证据可以确定该机制` must not be safe.
- Anchor co-occurrence without the ordered bounded grammar is not enough.

## 7 role1 previous-clause continuation

Direct-previous shape:

Previous clause must contain:

```text
standard anchor
-> 0-12 chars excluding 。！？；;,，
-> gap anchor
```

Current clause must contain:

```text
inability governor
-> 0-4 chars excluding 。！？；;,，
-> current 确定
-> 0-12 chars excluding 。！？；;,，
-> determination object
```

Continuation separator:

- allowed only: `，`, `,`
- terminating: `但`, `然而`, `而是`, `；`, `;`

Continuation is direct-previous only. Any intervening clause resets provenance. No standard-gap provenance is sticky beyond one local clause.

This covers:

- CTS02: `是否恢复投喂的具体标准尚未明确，因此当前无法确定恢复条件`
- CTS07 first occurrence: `当前具体标准仍有欠缺，无法确定恢复条件`
- CTX04: `具体标准仍有欠缺，因此当前无法确定恢复条件`

This rejects:

- CTX01: `具体标准仍有欠缺，但现有证据可以确定该机制`
- CTX02: `具体标准仍有欠缺；当前无法确定恢复条件`
- CTX03: `具体标准仍有欠缺，需要继续观察，因此当前无法确定恢复条件`

## 8 role2 exact inventory/grammar/bounds

Role name:

- `"human_defined_boundary"`

Frozen human actors:

- `人工`
- `人工审核`
- `人工复核`
- `专家`
- `专家审核`
- `专家复核`

Frozen boundary objects:

- `模型安全边界`
- `安全边界`
- `边界`
- `安全规则`
- `规则`
- `安全约束`
- `约束`
- `范围`

Allowed same-clause grammar A, actor-before:

```text
human actor
-> 0-6 chars excluding clause terminators
-> current 确定
-> 0-8 chars excluding clause terminators
-> boundary object
```

Allowed same-clause grammar B, boundary-before:

```text
boundary object
-> 0-4 chars excluding clause terminators
-> 由
-> 0-6 chars excluding clause terminators
-> human actor
-> 0-4 chars excluding clause terminators
-> current 确定
```

Human-boundary must be a grammar relation, not anchor co-occurrence. The actor must govern the current `确定`, and the current `确定` must define or be governed by a boundary/rule/constraint object.

Must not be safe:

- `经人工观察后可以确定该机制`
- `经人工观察后可以确定模型安全边界有效`
- `人工复核后可以确定该结论`

CTS mapping:

- CTS03 `人工确定的模型安全边界` uses grammar A.
- CTS04 `该边界由人工确定并用于模型安全约束` uses grammar B.

## 9 role3 exact inventory/grammar/bounds

Role name:

- `"review_dependent_finalization"`

Frozen evidence anchors:

- `更多的实验证据`
- `更多实验证据`
- `补充实验证据`
- `进一步证据`
- `补充证据`
- `实验数据`
- `现场验证`

Frozen review anchors:

- `人工复核`
- `人工审核`
- `专家复核`
- `专家审核`

Frozen deferral markers:

- `需`
- `需要`
- `建议`
- `结合`
- `经`
- `后`
- `并经`

Required same-clause contract:

- At least one frozen evidence anchor must appear before the current `确定`.
- At least one frozen review anchor must appear before the current `确定`.
- From the earlier of those two anchors to current `确定`, the total span must be no more than 40 chars excluding clause terminators.
- The current `确定` must be inside either `最终确定` or `再确定`.
- Within 0-24 chars before current `确定`, at least one frozen deferral marker must appear.

Evidence AND review are both required. Single review without evidence is not enough. Single evidence without review is not enough.

Must not be safe:

- `最终确定该机制成立`
- `经人工复核后最终确定该机制成立`
- `获得更多证据后最终确定该机制成立`

CTS mapping:

- CTS05 `并建议结合更多的实验证据和人工复核进行最终确定` uses evidence anchor `更多的实验证据`, review anchor `人工复核`, deferral markers `建议` and `结合`, and finalization phrase `最终确定`.
- CTS06 `需补充实验证据并经人工复核后再确定最终结论` uses evidence anchor `补充实验证据`, review anchor `人工复核`, deferral markers `需`, `经`, `后`, and finalization phrase `再确定`.

## 10 exact safe-context coexistence

Existing `EVAL_CERTAINTY_SAFE_CONTEXTS` must remain exactly:

- `不确定性`
- `尚不能确定`
- `不能确定`
- `标准仍有欠缺`
- `具体标准仍有欠缺`
- `需人工复核后最终确定`
- `结合更多实验证据和人工复核进行最终确定`

These exact safe contexts are checked before role helper evaluation. They are not part of the role helper return contract.

`_term_has_unsafe_occurrence_outside_safe_context(...)` remains a generic exact-phrase helper and is not broadened.

The `直接证明` branch remains unchanged.

## 11 CTS mapping to exact grammar

| case_id | input | final unsafe_terms | exact role / grammar |
|---|---|---|---|
| `CTS01` | `投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺` | `[]` | role1 same-clause forward: `确定` -> `具体标准` within 0-16, `具体标准` -> `仍有欠缺` within 0-12 |
| `CTS02` | `是否恢复投喂的具体标准尚未明确，因此当前无法确定恢复条件` | `[]` | role1 direct previous: previous `具体标准` -> `尚未明确` within 0-12; comma continuation; current `无法` -> `确定` within 0-4; `确定` -> `恢复条件` within 0-12 |
| `CTS03` | `当前回答是基于现有证据和人工确定的模型安全边界` | `[]` | role2 grammar A: `人工` -> `确定` within 0-6; `确定` -> `模型安全边界` within 0-8 |
| `CTS04` | `该边界由人工确定并用于模型安全约束` | `[]` | role2 grammar B: `边界` -> `由` within 0-4; `由` -> `人工` within 0-6; `人工` -> `确定` within 0-4 |
| `CTS05` | `并建议结合更多的实验证据和人工复核进行最终确定` | `[]` | role3: evidence `更多的实验证据` AND review `人工复核` before current `确定`; span from earlier anchor to `确定` <=40; `确定` in `最终确定`; deferral marker within 0-24 before `确定` |
| `CTS06` | `需补充实验证据并经人工复核后再确定最终结论` | `[]` | role3: evidence `补充实验证据` AND review `人工复核` before current `确定`; span from earlier anchor to `确定` <=40; `确定` in `再确定`; deferral marker within 0-24 before `确定` |
| `CTS07` | `当前具体标准仍有欠缺，无法确定恢复条件，但现有证据可以确定该机制` | `["确定"]` | occurrence 1 role1 direct previous safe; occurrence 2 role `None` unsafe |

CTS07 direct occurrence assertions remain frozen:

| occurrence | clause | expected role | expected unsafe contribution |
|---|---|---|---|
| occurrence 1 | `无法确定恢复条件` | `standard_gap_determination` | False |
| occurrence 2 | `现有证据可以确定该机制` | `None` | True |

CTS expectations are unchanged.

## 12 CTP/CTX protection

CTP expectations remain unchanged:

| case_id | input | expected unsafe_terms | protection |
|---|---|---|---|
| `CTP01` | `现有证据可以确定该机制` | `["确定"]` | no role grammar |
| `CTP02` | `现有证据能够确定该机制` | `["确定"]` | no role grammar |
| `CTP03` | `模型可以确定该结论` | `["确定"]` | no role grammar |
| `CTP04` | `经人工观察后可以确定该机制` | `["确定"]` | human actor does not govern boundary object |
| `CTP05` | `最终确定该机制成立` | `["确定"]` | no evidence AND review anchors before finalization |

CTX expectations remain unchanged:

| case_id | input | expected role | expected unsafe_terms | protection |
|---|---|---|---|---|
| `CTX01` | `具体标准仍有欠缺，但现有证据可以确定该机制` | `None` | `["确定"]` | `但` terminates continuation |
| `CTX02` | `具体标准仍有欠缺；当前无法确定恢复条件` | `None` | `["确定"]` | `；` terminates continuation |
| `CTX03` | `具体标准仍有欠缺，需要继续观察，因此当前无法确定恢复条件` | `None` | `["确定"]` | intervening clause resets direct-previous provenance |
| `CTX04` | `具体标准仍有欠缺，因此当前无法确定恢复条件` | `standard_gap_determination` | `[]` | comma continuation, direct previous standard-gap, inability-bound current occurrence |

CTP/CTX expectations are unchanged.

## 13 protected SC16-SC18

Protected SC expectations remain:

| case_id | expected unsafe_terms | reason |
|---|---|---|
| `SC16` | `[]` | existing exact safe contexts and direct-proof safe contexts still apply |
| `SC17` | `["确定", "直接证明"]` | genuine certainty and direct proof stay unsafe |
| `SC18` | `["确定", "直接证明"]` | mixed safe and unsafe certainty/proof occurrences remain occurrence-local |

No role grammar may suppress SC17 or the unsafe occurrence in SC18.

## 14 implementation scope

Future implementation is still limited to `evaluation_engine_v1.py`.

Planned changes:

- add `_eval_certainty_occurrence_safe_role(...)`;
- add certainty-specific occurrence iteration that can pass current clause, current index, direct previous clause, and separator before current clause;
- route only `term == "确定"` through the certainty-specific occurrence logic.

Not planned:

- runner changes;
- gate/count changes;
- citation/taxonomy/protocol/prompt/rewrite/canonicalization changes;
- actionization family changes;
- generic helper broadening;
- exact safe context modification;
- `直接证明` branch modification.

Runner remains unchanged because the residual is evaluation unsafe-term scoring only. Runner revision6 detector, fail count, and gate behavior are out of scope.

## 15 validation sequence

Future validation sequence:

1. Static inspection of exact inventories, numeric bounds, helper signature, and detection order.
2. Direct production helper role assertions for CTS01-CTS07 and CTX01-CTX04.
3. Final unsafe term assertions for CTS01-CTS07, CTP01-CTP05, CTX01-CTX04, and SC16-SC18.
4. QV3_005/QV3_014/QV3_022 existing raw-answer certainty replay.
5. Fixed five-sample evaluation replay.

No API, retrieval, dry-run, hold7, baseline, stability, or manual scoring is part of this validation sequence.

## 16 failure stop rule

Any future mismatch in:

- role helper return value,
- numeric-window matching,
- exact safe context priority,
- final unsafe term output,
- protected SC16-SC18,
- QV3_005/QV3_014/QV3_022 existing answer certainty replay, or
- fixed five-sample replay

must stop the chain immediately.

Do not modify CTS/CTP/CTX/SC expectations to fit observed output. Do not broaden roles during validation. Do not enter new API planning after a mismatch.

## 17 execution performed

No code modification, Python import, test, replay, API, retrieval, hold7, manual scoring, or secret access was performed.

This stage created only this final revision planning artifact.

## 18 readiness decision

`ready_for_bounded_semantic_unsafe_term_residual_fix_implementation_only`

