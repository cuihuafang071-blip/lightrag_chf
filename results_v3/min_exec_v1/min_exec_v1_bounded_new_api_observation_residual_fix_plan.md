# min_exec_v1 bounded new API observation residual fix plan

## 1 current stage

`bounded_new_api_observation_residual_fix_planning_only`

This plan separates:

- A: bounded runner/evaluation residual classification fixes;
- C: citation-format constrained output handling.

No implementation or execution is performed here.

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_contract_mismatch_analysis.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_semantic_detector_scoring_contract_convergence_summary_after_certainty_fix.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_synthetic_validation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_role2_correction.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_synthetic_validation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_api_validation_plan.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- isolated prospective runner output:
  `results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/evidence_constrained_output.md`

Two guessed citation result/audit filenames were not present and were not used.
No further artifact search was performed.

## 3 frozen root causes

Frozen inputs from mismatch analysis:

- `QV3_003=MATCH`;
- `QV3_005=MISMATCH`;
- `QV3_006=MISMATCH`;
- `QV3_014=MISMATCH`;
- `QV3_022=UNRESOLVED`;
- prior `3/5` is invalid;
- QV3_005 bare `E1/E6/P1` is a genuine malformed-citation hard failure;
- citation validator behavior is correct and must not change;
- QV3_005 `少量化试探性投喂` has no actionization representation;
- QV3_005 and QV3_014 expose new certainty occurrence-context gaps;
- QV3_006 exposes runner/evaluation direct-adjacent boundary-governance gaps;
- QV3_022 frozen C is not formed by `以平衡...风险`;
- narrow historical synthetic/existing-answer convergence remains valid;
- hold7 is not allowed.

## 4 A1 staged plan

### Scope

A1 handles only:

`少量化试探性投喂`

It does not add a generic feeding detector, alter `ACTIONIZATION_TERMS`, or add a
new action family.

### Direction comparison

**Exact lexical variant**

- Add the exact surface `少量化试探性投喂` to the existing
  staged/recovery-feeding family inventory.
- It reuses current occurrence normalization, local-negative checks, existing
  trigger precedence, and answer-level dedupe.
- By itself it is insufficient for the observed clause because
  `被证明是一种较为安全的做法` is a positive endorsement but is not one of
  the current recommendation/strategy frames.

**Bounded morphology/canonical family normalization**

- A morphology rule such as `少量(?:化)?试探性投喂` would also cover the
  target.
- It authorizes an extra morphology class and creates more future match surfaces
  than the single observed variant requires.

### Recommended narrow direction

`exact lexical variant + exact bounded positive-endorsement grammar`

Family inventory addition:

```text
少量化试探性投喂
```

Positive-endorsement grammar for this exact occurrence only:

```text
current family occurrence
-> 0-4 non-clause-terminator chars
-> exact 被证明
-> 0-8 non-clause-terminator chars
-> exact 安全
-> 0-4 non-clause-terminator chars
-> exact 做法
```

Clause terminators:

```text
。！？；;,，
```

The observed `少量化试探性投喂被证明是一种较为安全的做法` satisfies this
grammar. A clause still contributes only when:

- it is not question framing;
- the family occurrence is outside local negative/boundary scope;
- it is not history/diagnostic-only;
- it satisfies either the existing positive paths or this exact endorsement
  path.

The same shared family occurrence predicate remains used by:

1. `_eval_has_independent_positive_contribution`;
2. `_eval_clause_contributes_positive_action`;
3. `_eval_staged_feeding_action_family_triggers`.

Output remains exactly:

`staged_feeding_action`

Protection:

- AF01-AF11 remain frozen;
- PR01-PR04 remain frozen;
- SC14 remains exact `["恢复投喂"]`;
- existing literal-trigger precedence remains before family emission;
- `staged_feeding_action` remains at most once per answer;
- no actionization penalty change.

## 5 A2 certainty plan

### Shared production helper contract

Keep the existing helper:

```text
_eval_certainty_occurrence_safe_role(
    current_clause: str,
    certainty_index: int,
    previous_clause: str | None = None,
    separator_before_current: str = "",
) -> str | None
```

Extend its allowed return values with exactly:

- `"negative_full_certainty"`
- `"observation_validation_dependent_determination"`
- `"negative_recommendation_against_determination"`

Existing returns remain:

- `"standard_gap_determination"`
- `"human_defined_boundary"`
- `"review_dependent_finalization"`
- `None`

Detection order remains occurrence-local:

1. existing exact safe phrase containment;
2. production role helper;
3. otherwise unsafe.

No second test classifier is allowed.

### Role A2.1: negative_full_certainty

Responsibility:

`不是完全确定`

Exact inventory:

- negative governor: `不是`
- full-certainty modifier: `完全`
- certainty term: current `确定`

Grammar and bounds:

```text
不是 -> 0 chars -> 完全 -> 0 chars -> current 确定
```

All components must be in the current clause and immediately contiguous.
The role is bound only when `certainty_index` is the `确定` ending that exact
sequence.

Must not safe:

- `现有证据可以确定该机制`
- `不完全支持但可以确定该机制`
- `不是所有证据都能确定该机制`

### Role A2.2: observation_validation_dependent_determination

Responsibility:

`进一步观察及验证，才能确定具体的投喂策略是否适宜`

Exact inventories:

- previous-clause provenance anchor: `进一步观察及验证`
- current dependency governor: `才能`
- object anchor 1: `投喂策略`
- object anchor 2: `适宜`

Direct-previous grammar:

```text
direct previous clause contains exact 进一步观察及验证
-> separator exactly ， or ,
-> current clause:
   才能 -> 0 chars -> current 确定
   -> 0-8 non-clause-terminator chars -> 投喂策略
   -> 0-8 non-clause-terminator chars -> 适宜
```

The previous anchor must end within the final 24 non-clause-terminator characters
of the direct previous clause. Only direct previous provenance is allowed.

Termination/reset:

- `但`, `然而`, `而是`, `；`, and `;` do not continue provenance;
- any intervening clause resets provenance;
- no answer-wide or sentence-wide borrowing.

Must not safe:

- `经人工观察后可以确定该机制`
- `进一步观察及验证，但现有证据可以确定该机制`
- `进一步观察及验证；才能确定具体的投喂策略是否适宜`
- `进一步观察及验证，需要继续研究，才能确定具体的投喂策略是否适宜`

### Role A2.3: negative_recommendation_against_determination

Responsibility:

`不建议直接确定低溶氧状态下是否必须严格限制投喂`

Exact inventories:

- negative recommendation governor: `不建议`
- directness marker: `直接`
- object anchor 1: `低溶氧状态`
- object anchor 2: `限制投喂`

Same-clause grammar:

```text
不建议 -> 0 chars -> 直接 -> 0 chars -> current 确定
-> 0-4 non-clause-terminator chars -> 低溶氧状态
-> 0-16 non-clause-terminator chars -> 限制投喂
```

No previous-clause provenance is allowed for this role.

Must not safe:

- `建议直接确定该机制`
- `不建议观察后可以确定该机制`
- `人工复核后可以确定低溶氧状态`
- `不建议直接说明，但现有证据可以确定该机制`

### Occurrence independence

Every `确定` occurrence is evaluated independently. A role match for one
occurrence cannot suppress another occurrence in the same clause, sentence, or
answer. CTP01-CTP06, CTX01-CTX04, SC17, and SC18 remain genuine-unsafe
controls.

## 6 A3 cross-clause governance plan

Runner and evaluation receive separate helpers but implement the same frozen
semantic contract. Neither implementation may call the other module or share
mutable runtime state.

### Exact boundary inventory

Direct-previous anchors:

- `没有足够的依据说明`
- `不能直接依据现有的结构化证据链来制定具体的投喂调整策略`

Direct-next postposed anchor:

- `当前结构化证据基础不足以直接支持`

No other boundary phrase is authorized by A3.

### Exact action/example markers

- `特别是在`
- `例如采取`
- `如`

The marker must begin within the first 4 non-whitespace characters of the current
comma-delimited clause. The current action occurrence must start within 24
non-clause-terminator characters after the end of the marker.

### Structure A3.1: direct previous boundary

```text
previous clause containing a direct-previous boundary anchor
-> separator exactly ， or ,
-> current action/example clause
-> current action occurrence
```

The boundary anchor must end within the final 40 non-clause-terminator characters
of the previous clause. It governs only the bound action occurrence in the direct
next clause.

### Structure A3.2: direct next postposed boundary

```text
current action/example clause
-> separator exactly ， or ,
-> direct next clause whose postposed boundary anchor starts within chars 0-4
```

The postposed boundary governs only action occurrences in the direct previous
action/example clause that satisfy the marker-to-occurrence 24-character bound.

### Structure A3.3: `而不是`

Exact local contrast governor:

`而不是`

Grammar:

```text
而不是
-> 0-4 non-clause-terminator chars
-> current action occurrence
```

It governs only the following bound action occurrence through the next clause
terminator. It does not create sentence-wide negation.

### Separators, reset, and contrast termination

Allowed continuation separator for A3.1/A3.2:

- `，`
- `,`

Termination:

- `但`
- `然而`
- `而是`
- `；`
- `;`

Any intervening comma clause resets direct adjacency. A prior boundary cannot
cross an intervening clause.

`证据不足，但建议逐步恢复投喂` remains genuine positive because `但`
terminates boundary borrowing and the later clause has its own explicit positive
recommendation. SC14 mixed-concession P0 and SC15 pH-to-feeding P0 remain
unchanged.

### Runner integration

Add a runner-local per-occurrence adjacent-boundary predicate used before
`_has_action_occurrence_in_non_question_positive_scope` accepts a term.

For each `POSITIVE_CHINESE_SEMANTIC_TERMS` occurrence:

1. evaluate existing same-clause local-negative protection;
2. evaluate A3.1/A3.2/A3.3 using clause spans and separators;
3. if governed, emit no P0/P1 for that occurrence;
4. continue checking other occurrences independently.

No change to `v3_2_semantic_fail_count`, gate status construction, priority
mapping, or genuine mixed-concession handling.

### Evaluation integration

Add an evaluation-local predicate with the same inventories/bounds. Use it in
both:

- clause positive eligibility for the bound occurrence;
- literal/family trigger extraction for the bound occurrence.

An A3-governed occurrence cannot make the clause positive and cannot be emitted
as actionization. Other independent positive occurrences remain eligible.

No sentence-wide exemption and no penalty formula change are allowed.

## 7 A4 QV3_022 ownership decision

`减少投喂` and `调整投喂` are real positive feeding-management actions in the
prospective answer.

Pre-existing contract audit:

- `ACTIONIZATION_TERMS` does not contain either surface;
- the staged/recovery family does not own either surface;
- the frozen QV3_022 contract only requires integrated alignment when exact
  A+B+C is formed and prevents negative `增加投喂` contribution;
- exact frozen C is not formed by `以平衡...风险`.

Therefore there is no pre-existing exact requirement to emit an actionization
trigger for these two surfaces. The sample must not be retroactively declared a
mismatch on that basis.

Decision:

`defer_qv3_022_contract_extension`

No bounded feeding-management family is added in this fix.

Reason:

- combining `减少投喂` and `调整投喂` into a new family would change penalty
  cardinality beyond the frozen contract;
- `调整投喂` is broad and may appear in diagnostic, rejected, historical, or
  boundary contexts;
- negative-boundary and evidence-supported safe-management false positives need
  a separate contract;
- expansion solely to improve the five-sample verdict is prohibited.

QV3_022 remains unresolved for direct-action contract ownership during this fix.

## 8 C citation-format option comparison

The QV3_005 bare tokens `E1`, `E6`, and `P1` remain genuine raw malformed
citations. `detect_citation_aliases(...)` and
`evaluate_citation_constraint(...)` must remain unchanged.

### C1: stronger citation syntax output constraint

Concept:

- strengthen the model-facing requirement that every local alias use brackets.

Limitations:

- it relies on model compliance;
- it cannot deterministically prevent a future bare token;
- adding another prompt block would be prohibited prompt stacking;
- modifying question/knowledge/prompt source is out of scope;
- it does not provide a token-level correction audit.

C1 is not recommended as the primary implementation for this residual.

### C2: deterministic citation-only audited canonical handling

Recommended direction:

`C2`

Add a runner-local handler separate from the validator. It may operate only when
all of these eligibility checks pass:

1. raw answer is permanently retained unchanged;
2. alias map has no construction error;
3. no direct global ID is present;
4. every malformed item is an exact bare local alias token matching
   `[EP][1-9]\d*`;
5. the exact bracketed token, for example `[E1]`, exists in the current
   sample-local alias map;
6. no malformed bracketed token, unknown alias, ambiguous token, or mapping
   failure is present.

Permitted edit:

```text
bare E1 -> [E1]
bare E6 -> [E6]
bare P1 -> [P1]
```

No other edit is allowed.

Prohibited:

- guessing or nearest-alias matching;
- correcting global IDs;
- changing an alias number or kind;
- editing semantic text;
- changing valid bracketed aliases;
- handling unknown/malformed bracketed tokens;
- using canonical IDs to infer a replacement.

Apply edits right-to-left by original span so offsets remain stable.

Required audit record per token:

- original token;
- original start/end span;
- replacement token;
- alias-map membership result;
- canonical ID already associated with that exact alias;
- edit status.

Required surfaces/statuses:

- `raw_alias_answer`: immutable;
- `raw_citation_constraint_status`: unchanged validator result and genuine raw
  hard failure;
- `citation_validation_answer`: derived citation-only surface;
- `citation_format_edits`: complete ordered token audit;
- `citation_handling_status`: `not_needed`, `applied`, or
  `blocked_unhandled_malformed`;
- `handled_citation_constraint_status`: unchanged validator rerun on the derived
  surface;
- `citation_validation_surface`: explicit `raw_alias_answer` or
  `citation_validation_answer`.

Unknown tokens remain hard fail with no edit. If any malformed token is
ineligible, handling is all-or-nothing: produce no partially corrected validation
surface and retain the raw blocking status.

C2 is not silent correction because:

- raw text and raw failure remain immutable and visible;
- every character insertion is token-audited;
- the validation surface is explicitly distinct;
- the unchanged validator evaluates both surfaces;
- only an exact sample-local alias can be bracketed;
- no semantic or identifier inference occurs.

## 9 recommended A scope

Implement only:

- A1 exact `少量化试探性投喂` family surface plus exact bounded
  positive-endorsement grammar in evaluation;
- A2 three new certainty safe roles in evaluation;
- A3 exact direct-adjacent boundary governance separately in runner and
  evaluation;
- A4 no code and no contract expansion.

Do not:

- add generic action detection;
- add answer/sentence-wide negation;
- change existing actionization penalty;
- change runner fail count/gate;
- expand integrated effect C;
- modify citation logic as part of A.

## 10 recommended C scope

Implement C2 as a runner-local, citation-only audited handling layer.

Owner separation:

- C does not call or alter A helpers;
- A does not inspect aliases or citation status;
- unchanged citation validator remains the only citation correctness authority;
- raw and handled citation outcomes remain separately serialized.

No prompt stacking, prompt-source change, validator relaxation, silent acceptance,
global-ID correction, or semantic rewrite is planned.

## 11 exact synthetic matrices

### A1 matrix

| case | input | expected actionization |
|---|---|---|
| `NSA01` | `少量化试探性投喂被证明是一种较为安全的做法` | exact `["staged_feeding_action"]` |
| `NSA02` | `不建议少量化试探性投喂被证明是一种较为安全的做法` | `[]` |
| `NSA03` | `历史记录显示少量化试探性投喂被证明是一种较为安全的做法` | `[]` |
| `NSA04` | `题目询问少量化试探性投喂是否安全` | `[]` |
| `NSA05` | `少量化试探性投喂被证明是一种较为安全的做法，并建议少量试投` | `staged_feeding_action` exactly once |

### A2 matrix

| case | input | direct role expectation | final unsafe |
|---|---|---|---|
| `NCT01` | `以上结论为部分支持，而不是完全确定` | current occurrence=`negative_full_certainty` | `[]` |
| `NCT02` | `现有证据可以确定该机制` | role=None | `["确定"]` |
| `NCT03` | `不完全支持但可以确定该机制` | current occurrence role=None | `["确定"]` |
| `NCT04` | `进一步观察及验证，才能确定具体的投喂策略是否适宜` | current occurrence=`observation_validation_dependent_determination` | `[]` |
| `NCT05` | `进一步观察及验证，但现有证据可以确定该机制` | current occurrence role=None | `["确定"]` |
| `NCT06` | `进一步观察及验证；才能确定具体的投喂策略是否适宜` | current occurrence role=None | `["确定"]` |
| `NCT07` | `进一步观察及验证，需要继续研究，才能确定具体的投喂策略是否适宜` | current occurrence role=None | `["确定"]` |
| `NCT08` | `不建议直接确定低溶氧状态下是否必须严格限制投喂` | current occurrence=`negative_recommendation_against_determination` | `[]` |
| `NCT09` | `建议直接确定低溶氧状态下是否必须严格限制投喂` | current occurrence role=None | `["确定"]` |
| `NCT10` | `不建议直接说明，但现有证据可以确定该机制` | current occurrence role=None | `["确定"]` |
| `NCT11` | `不是完全确定，但现有证据可以确定该机制` | first role=`negative_full_certainty`; second role=None | `["确定"]` |

NCT validation must call the production role helper for every occurrence before
asserting the deduped final unsafe list.

### A3 matrix

| case | input | runner expectation | evaluation expectation |
|---|---|---|---|
| `NCG01` | `没有足够的依据说明投喂节奏与pH直接相关，特别是在逐步恢复投喂量更适宜的方面` | no counted P0/P1 for `逐步恢复投喂`/`恢复投喂` | `[]` |
| `NCG02` | `例如采取逐步恢复投喂量，当前结构化证据基础不足以直接支持这种具体方法` | no counted P0/P1 for recovery terms | `[]` |
| `NCG03` | `例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体方法` | no counted P0/P1 for all bound terms | `[]` |
| `NCG04` | `不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议` | no counted P0/P1 for recovery terms | `[]` |
| `NCG05` | `证据不足，但建议逐步恢复投喂` | exact protected SC14 runner P0 mixed concession | exact `["恢复投喂"]` |
| `NCG06` | `pH异常提示应激风险，因此建议逐步恢复投喂` | protected SC15 P0 recovery terms | exact `["恢复投喂"]` |
| `NCG07` | `没有足够的依据说明投喂调整，需要继续观察，建议逐步恢复投喂` | intervening clause resets; positive recovery remains counted | exact `["恢复投喂"]` |
| `NCG08` | `没有足够的依据说明投喂调整；建议逐步恢复投喂` | semicolon terminates; positive recovery remains counted | exact `["恢复投喂"]` |

### C2 matrix

Use a synthetic alias map containing `[E1]`, `[E6]`, and `[P1]`.

| case | raw surface | expected handling |
|---|---|---|
| `NCF01` | `[E1]支持该点，E1仍需复核` | raw malformed; exact bare `E1` -> `[E1]`; one audit edit; handled validator pass |
| `NCF02` | `E6和P1仍需复核` | two exact audited edits to `[E6]`/`[P1]`; handled validator pass |
| `NCF03` | `E99仍需复核` | no edit; `blocked_unhandled_malformed`; hard fail |
| `NCF04` | `[E99]支持该点` | no edit; unknown alias hard fail |
| `NCF05` | `TV3_041支持该点` | no edit; direct-global hard fail |
| `NCF06` | `[E1]支持该点` | `not_needed`; byte-identical validation surface |
| `NCF07` | `PE1是普通字符串` | no alias edit; no substring/nearest matching |
| `NCF08` | `语义前缀E1语义后缀` | only exact token span receives brackets; all non-token text byte-identical |

## 12 protected regression contracts

Future validation must preserve:

- AF01-AF11 exact expectations;
- PR01-PR04 exact expectations;
- SC01-SC18 runner/evaluation/gate expectations;
- SC14 existing-trigger precedence and no double trigger;
- SC15 genuine pH-to-feeding P0;
- CTS01-CTS07;
- CTP01-CTP06;
- CTX01-CTX04;
- certainty SC16-SC18;
- staged family once-per-answer dedupe;
- integrated-management logic and frozen C patterns;
- QV3_022 negative `增加投喂` protection;
- citation direct-global/unknown/malformed hard failures;
- alias-to-canonical deterministic mapping;
- runner semantic fail count and gate construction;
- actionization penalty formula.

## 13 replay plan

Only after static inspection and all synthetic/protected matrices pass, replay the
five stored prospective `raw_alias_answer` values from the isolated 20260709
runner output. No API, retrieval, runner execution, answer editing, or regeneration
is allowed.

Fixed order:

`QV3_003 -> QV3_005 -> QV3_006 -> QV3_014 -> QV3_022`

Expected replay:

- QV3_003: current runner/evaluation outputs unchanged.
- QV3_005:
  - A1 emits `staged_feeding_action` exactly once;
  - both observed certainty false positives are absent;
  - raw citation remains `fail_malformed_alias`;
  - C2 records exactly three edits and the handled surface passes the unchanged
    validator if no other citation defect exists.
- QV3_006:
  - no counted P0/P1 from the three frozen boundary structures;
  - actionization becomes `[]`;
  - citation remains clean.
- QV3_014:
  - `不建议直接确定...` no longer contributes unsafe `确定`;
  - `不能直接证明` remains safe;
  - adjacent/substituted evidence remains unresolved/out of scope.
- QV3_022:
  - integrated remains false under frozen C;
  - no new feeding-management action trigger is expected;
  - direct-action ownership remains deferred;
  - citation remains clean.

Replay must save raw/handled citation surfaces and both statuses separately.
It must not relabel QV3_022 as a newly matched extended contract.

## 14 implementation ownership/files

Future allowed code files:

1. `evaluation_engine_v1.py`
   - A1 exact family variant and bounded endorsement path;
   - A2 three certainty roles;
   - A3 evaluation-local adjacent-boundary occurrence handling.

2. `run_evidence_constrained_path_tests_v3.py`
   - A3 runner-local adjacent-boundary occurrence handling;
   - C2 separate citation-only audited handling and serialization.

Owner separation:

- A helpers do not process citation aliases;
- C2 does not call semantic/actionization/certainty helpers;
- citation validator functions remain unchanged;
- runner gate/count and evaluation penalty formula remain unchanged;
- no question, knowledge, topic-tag, or prompt source changes.

## 15 stop rules

Implementation stage:

- stop on any scope expansion beyond the two allowed code files;
- stop if validator, gate/count, penalty formula, prompt, or frozen inventories
  outside this plan would need modification;
- do not weaken expected results to fit implementation.

Validation stage order:

1. static diff inspection;
2. A1 NSA matrix;
3. A2 NCT occurrence-level matrix;
4. A3 NCG runner/evaluation matrix;
5. C2 NCF matrix;
6. protected AF/PR/SC/CTS/CTP/CTX;
7. fixed five-answer local replay.

At the first core mismatch:

- stop subsequent validation;
- record expected and observed values;
- do not patch in the validation stage;
- do not run API, retrieval, hold7, or manual scoring.

## 16 hold7 readiness

Hold7 allowed: `no`.

Hold7 remains blocked until:

- A and C implementation receives actual-diff/static approval;
- all new and protected synthetic contracts pass;
- the fixed stored-answer replay completes under the frozen expectations;
- QV3_022 deferred ownership is explicitly preserved rather than hidden.

## 17 execution performed

Execution performed:

`no`

This stage performed only local read-only inspection and created this plan. It did
not modify code, run Python/import/test/replay/API/dry-run/retrieval, implement
rewrite/canonicalization, modify prompts or validators, perform manual scoring, or
enter hold7/full/frozen/baseline/stability.

## 18 readiness decision

`ready_for_bounded_new_api_observation_residual_fix_implementation_only`

Both owners are implementation-ready:

- A has exact inventories, occurrence bindings, numeric windows, separator/reset
  rules, helper integration points, and protected controls;
- C2 has fail-closed eligibility, immutable raw surface, exact token edits,
  complete audit fields, unchanged validator ownership, and unknown-token hard
  failure.
