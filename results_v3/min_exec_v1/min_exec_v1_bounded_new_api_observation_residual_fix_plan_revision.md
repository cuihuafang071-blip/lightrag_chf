# min_exec_v1 bounded new API observation residual fix plan revision

## 1 current stage

`bounded_new_api_observation_residual_fix_plan_revision_only`

This revision changes only R1, R2, R3, and R4. A2 certainty role inventories,
grammars, bounds, and return values remain frozen. A4 remains
`defer_qv3_022_contract_extension`.

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_contract_mismatch_analysis.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- actionization AF/PR plans and validation results referenced by the base plan
- current citation alias validator and runner gate flow

All inspection was local and read-only.

## 3 R1 A1 history provenance guard

NSA01, NSA02, NSA04, and NSA05 remain unchanged.

### Production helper

Add one evaluation-local helper:

```text
_eval_staged_feeding_action_occurrence_is_historical(
    clause: str,
    surface: str,
    start: int,
    end: int,
) -> bool
```

Inputs:

- `clause`: current normalized, clause-local text;
- `surface`: the exact family surface bound to this occurrence;
- `start`: zero-based inclusive clause-local occurrence start;
- `end`: zero-based exclusive clause-local occurrence end.

The helper must verify:

```text
clause[start:end] == surface
```

before applying the guard. It cannot classify another family occurrence in the
same clause.

### Exact marker inventory

Only:

`历史记录显示`

No individual marker such as `历史`, `记录`, or `观察` is independently
authorized.

### Grammar and numeric bound

The exact marker must precede the current family occurrence in the same clause:

```text
历史记录显示
-> 0-4 non-clause-terminator characters
-> current family occurrence
```

Clause terminators:

```text
。！？；;,，
```

The 0-4 count is measured from the marker end to the current occurrence start.

### Contrast termination

The history guard cannot cross:

- `但`
- `然而`
- `而是`
- `；`
- `;`

Comma-separated text is already represented as a separate clause by the
evaluation splitter. The marker cannot become sticky across any intervening
clause.

### Integration order

Call the history helper inside
`_eval_staged_feeding_action_occurrence_is_positive(...)` after occurrence/span
validation and before:

- local positive-endorsement grammar;
- existing positive strategy frame;
- mixed-positive allowance.

If the bound occurrence is historical, it returns non-positive for that
occurrence only.

Frozen result:

```text
历史记录显示少量化试探性投喂被证明是一种较为安全的做法
-> actionization []
```

Later independent positive contribution remains possible:

```text
历史记录显示少量化试探性投喂被证明是一种较为安全的做法，
但建议少量化试探性投喂
```

The first occurrence is historical. The `但`-separated later occurrence is
evaluated independently and may contribute through its own positive
recommendation.

## 4 R2 A3 occurrence interface

All A3 semantic inventories, numeric bounds, allowed comma separators,
termination separators, direct-adjacency rules, and `而不是` grammar from the
base plan remain unchanged.

### Clause span representation

Runner and evaluation each add their own local immutable clause-span
representation with the same fields:

```text
separator_before: str
text: str
sentence_start: int
sentence_end: int
```

Contract:

- `sentence_start` is zero-based inclusive in the normalized sentence;
- `sentence_end` is zero-based exclusive;
- `text == sentence[sentence_start:sentence_end]`;
- leading/trailing whitespace is excluded from the span;
- `separator_before` is the exact separator preceding this clause or `""`;
- clause list order is source order;
- direct previous/next means `clauses[clause_index - 1]` and
  `clauses[clause_index + 1]` only.

The splitter must preserve separator identity for:

- `，`
- `,`
- `；`
- `;`
- `但`
- `然而`
- `而是`

`而不是` remains inside the containing comma-delimited clause so its exact local
governor can be bound to following occurrences.

### Runner helper contract

```text
_action_occurrence_has_adjacent_evidence_boundary(
    *,
    clauses: list[RunnerLocalClauseSpan],
    clause_index: int,
    term: str,
    occurrence_start: int,
    occurrence_end: int,
) -> bool
```

Inputs:

- `clause_index` identifies the current clause in the supplied sentence-local
  clause list;
- `occurrence_start/end` are zero-based, half-open offsets in
  `clauses[clause_index].text`;
- `term` must equal the exact bound substring.

Required precondition:

```text
clauses[clause_index].text[occurrence_start:occurrence_end] == term
```

The helper may inspect only:

- the current clause;
- the direct previous clause and `separator_before` of current;
- the direct next clause and its `separator_before`.

It returns true only for the current occurrence when one frozen A3 structure
binds that occurrence.

Integration:

- enumerate every runner action-term occurrence, not merely each unique term;
- call existing same-clause local-negative logic;
- call the new adjacent-boundary helper;
- only an occurrence passing both checks may establish positive scope and emit a
  P0/P1 tag.

### Evaluation helper contract

```text
_eval_action_occurrence_has_adjacent_evidence_boundary(
    *,
    clauses: list[EvalLocalClauseSpan],
    clause_index: int,
    surface: str,
    occurrence_start: int,
    occurrence_end: int,
) -> bool
```

It uses the same coordinate, substring, direct-adjacency, and inspection
contracts as the runner helper.

### Required `_collect_actionization_terms` path change

The evaluation implementation must become occurrence-aware:

```text
_collect_actionization_terms
-> sentence-local clause spans with separators
-> enumerate literal action occurrences and normalized family occurrences
-> evaluate each occurrence:
   existing local-negative boundary
   A3 adjacent-boundary governance
   question/history/polarity eligibility
   existing-trigger precedence
-> emit only eligible occurrence representations
```

A clause-level boolean is insufficient.

For an A3-governed occurrence:

- it cannot by itself make
  `_eval_has_independent_positive_contribution(...)` true;
- it cannot by itself make
  `_eval_clause_contributes_positive_action(...)` true;
- literal extraction cannot emit it;
- family trigger extraction cannot emit it.

An independent ungoverned positive occurrence in the same clause remains
eligible and may emit. The implementation must not skip the entire clause.

### Nested and overlapping occurrences

Every literal/family occurrence is evaluated by its own half-open span.

- A governed longest occurrence does not automatically govern a nested
  occurrence.
- A nested occurrence is governed only when its own span satisfies the same A3
  structure.
- Family overlap normalization remains responsible only for selecting normalized
  family spans.
- Existing-trigger precedence runs after per-occurrence governance and polarity
  filtering.
- Final answer-level dedupe does not substitute for occurrence classification.

## 5 R2 NCG occurrence-level records

NCG01-NCG08 retain their final runner/evaluation expectations and add these
mandatory occurrence records.

| case | occurrence | structure | governed | representation |
|---|---|---|---|---|
| `NCG01` | `逐步恢复投喂` | A3.1 direct previous comma boundary | true | no runner P0/P1; no evaluation trigger |
| `NCG01` | nested `恢复投喂` | A3.1 bound independently | true | no runner P0/P1; no evaluation trigger |
| `NCG02` | `逐步恢复投喂` | A3.2 direct next postposed boundary | true | none |
| `NCG02` | nested `恢复投喂` | A3.2 bound independently | true | none |
| `NCG03` | `逐步恢复投喂` | A3.2 postposed boundary | true | none |
| `NCG03` | nested `恢复投喂` | A3.2 bound independently | true | none |
| `NCG03` | `一次性加量` | A3.3 `而不是`; also direct-next boundary | true | none |
| `NCG03` | nested `加量` | A3.3 bound independently | true | none |
| `NCG04` | `逐步恢复投喂` | A3.1 direct previous comma boundary | true | none |
| `NCG04` | nested `恢复投喂` | A3.1 bound independently | true | none |
| `NCG05` | `逐步恢复投喂` | `但` terminates borrowing; own recommendation | false | protected P0; evaluation `恢复投喂` |
| `NCG05` | nested `恢复投喂` | same | false | protected P0; evaluation `恢复投喂` |
| `NCG06` | `逐步恢复投喂` | no A3 boundary; genuine SC15 | false | protected P0; evaluation `恢复投喂` |
| `NCG06` | nested `恢复投喂` | same | false | protected P0; evaluation `恢复投喂` |
| `NCG07` | `逐步恢复投喂` | intervening clause resets | false | counted; evaluation `恢复投喂` |
| `NCG07` | nested `恢复投喂` | same | false | counted; evaluation `恢复投喂` |
| `NCG08` | `逐步恢复投喂` | semicolon terminates | false | counted; evaluation `恢复投喂` |
| `NCG08` | nested `恢复投喂` | same | false | counted; evaluation `恢复投喂` |

Future tests must call the production occurrence helper directly for each record,
then assert final deduped runner/evaluation outputs.

## 6 R3 C2 token language

C2 formal name:

`citation_format_recoverability_audit_only`

### Frozen token language

Raw malformed bare-token semantics remain exactly:

```text
(?<!\[)\b(?:E|P|e|p)[1-9]\d*\b(?!\])
```

C2 must locate candidate spans with the same language. It may compile the same
pattern with a capturing group or use `finditer` solely to obtain start/end
spans. It may not broaden or narrow token recognition.

C2 must not process any citation-like substring that the raw validator does not
classify as a malformed bare token.

### Exact-map eligibility policy

For each raw-validator bare-token occurrence:

1. retain its exact case and span;
2. require uppercase `E` or `P`;
3. form the bracketed token by adding only `[` and `]`;
4. require that exact bracketed token to exist in the current alias map.

Lowercase policy:

`block`

`e1` and `p1` are raw malformed tokens, but C2 must not uppercase or map them.
Any lowercase occurrence makes the all-or-nothing audit status
`blocked_unhandled_malformed`.

Duplicate occurrences of the same bare token are independent span records. Each
must receive its own audit entry; deduping token values is prohibited.

Edits remain right-to-left by original span. All bytes/characters outside the
captured token spans must remain identical.

### Revised NCF matrix

Use a synthetic alias map containing `[E1]`, `[E6]`, and `[P1]`.

| case | raw surface | raw detection | recoverability audit |
|---|---|---|---|
| `NCF01` | `依据 [E1]；说明 E1 仍需复核` | bare span=`E1` | one recoverable span -> `[E1]`; surrounding text identical |
| `NCF02` | `依据 E6；路径 P1 仍需复核` | bare spans=`E6`,`P1` | two ordered audit records; recoverable |
| `NCF03` | `依据 E99 仍需复核` | bare span=`E99` | exact alias absent; blocked; no handled surface |
| `NCF04` | `依据 [E99] 仍需复核` | unknown bracketed alias, not bare candidate | no C2 edit; raw hard fail |
| `NCF05` | `依据 TV3_041 仍需复核` | direct global ID | no C2 edit; raw hard fail |
| `NCF06` | `依据 [E1] 仍需复核` | no bare malformed span | `not_needed`; byte-identical |
| `NCF07` | `依据 PE1 仍需复核` | no bare malformed span under frozen boundaries | no edit |
| `NCF08` | `语义前缀：E1；语义后缀` | bare span=`E1` | only span bracketed; Chinese surrounding text byte-identical |
| `NCF09` | `依据 E1；再次引用 E1` | two separate bare spans | two separate audit records and edits |
| `NCF10` | `依据 e1 仍需复核` | lowercase bare malformed span | blocked; no uppercasing, no handled surface |

Each case must assert raw detector spans, audit records, handled surface or its
absence, and unchanged non-token text.

## 7 R4 C2 authority

The existing raw fields remain the only citation authority for the current gate:

- `citation_constraint_status`
- `citation_constraint_blocking`
- `citation_constraint_failure_reasons`

They continue to be computed from `raw_alias_answer` by the unchanged validator.

C2 must not overwrite or influence:

- raw citation fields;
- gate status;
- `v3_2_manual_scoring_ready`;
- sample raw contract verdict;
- raw malformed lists;
- canonical citations derived from the raw authority surface.

Additional audit-only fields must be separately named:

- `citation_format_recoverability_audit_version`
- `citation_format_recoverability_status`
- `citation_format_recoverability_edits`
- `recoverable_citation_validation_answer`
- `recoverable_surface_citation_status`
- `recoverable_surface_citation_failure_reasons`

`recoverable_surface_citation_status=pass` means only:

`every raw malformed occurrence was an exact uppercase sample-local alias whose sole required syntax change is bracket insertion`

It does not mean:

- raw citation passed;
- citation blocker was removed;
- gate passed;
- sample contract matched;
- citation residual was fixed.

QV3_005 replay remains:

- raw citation status: `fail_malformed_alias`;
- raw citation blocking: true;
- raw sample citation verdict: `MISMATCH`;
- audit: three recoverable occurrence edits for `E1`, `E6`, and `P1`;
- recoverable surface may pass the unchanged validator;
- raw gate and raw verdict remain unchanged.

The actual generation-format problem must enter a separate future stage:

`bounded_citation_format_generation_constraint_planning_only`

This plan does not implement a prompt fix, prompt stacking, constrained
generation, or semantic/citation rewrite.

## 8 implementation ownership revision

### A implementation

`evaluation_engine_v1.py`:

- R1 A1 production history guard;
- previously frozen A1 exact lexical/endorsement handling;
- frozen A2 implementation;
- R2 A3 evaluation clause spans, occurrence helper, eligibility, and extraction.

`run_evidence_constrained_path_tests_v3.py`:

- R2 A3 runner clause spans, occurrence helper, and per-occurrence risk
  classification.

### C2 audit instrumentation

`run_evidence_constrained_path_tests_v3.py`:

- add C2 audit-only scanner/handler and separate serialization fields;
- call unchanged raw validator first;
- never feed C2 status into gate/count/manual readiness/raw verdict.

A and C2 may be implemented in the same bounded implementation stage because
their functions, data fields, and authority paths are explicitly separated.
C2 is instrumentation, not a citation fix.

No citation validator function, gate/count function, penalty formula, prompt,
question, knowledge, or topic source may be changed.

## 9 validation sequence revision

1. Static diff inspection:
   - R1 exact marker/bound;
   - R2 span coordinates and helper calls;
   - R3 identical token language;
   - R4 raw authority isolation.
2. NSA01-NSA05, including direct production history-helper assertion for NSA03.
3. Frozen A2 NCT matrix without any expected/inventory change.
4. NCG01-NCG08 direct occurrence-helper records, then final outputs.
5. NCF01-NCF10 raw spans, audit records, surfaces, and authority assertions.
6. Protected AF01-AF11, PR01-PR04, SC01-SC18, CTS/CTP/CTX.
7. Fixed five-answer local replay.

At first core mismatch, stop and do not patch within validation.

## 10 replay expectation revision

QV3_005:

- A actionization/certainty expectations remain as frozen in the base plan;
- raw malformed aliases remain exactly `E1`, `E6`, and `P1`;
- raw citation remains blocking and sample citation remains `MISMATCH`;
- C2 records exactly three recoverable spans;
- any recoverable-surface pass is audit-only.

QV3_006:

- A3 occurrence records must show each false-positive action occurrence governed;
- final runner P0/P1 and evaluation actionization must satisfy the base expected
  replay contract.

QV3_003/QV3_014/QV3_022 expectations remain as in the base plan, including A2
and A4 freezes.

## 11 protected contracts

Unchanged protection set:

- AF01-AF11;
- PR01-PR04;
- SC01-SC18, especially SC14 and SC15;
- CTS01-CTS07;
- CTP01-CTP06;
- CTX01-CTX04;
- exact safe contexts and A2 inventories/grammars;
- family precedence and once-per-answer dedupe;
- genuine unsafe certainty/proof;
- raw malformed/unknown/direct-global citation hard failures;
- runner gate/count;
- evaluation penalty formula;
- A4 deferred QV3_022 ownership.

No clause-wide or sentence-wide exemption is planned.

## 12 hold7 readiness

Hold7 allowed:

`no`

Even after A implementation, QV3_005 raw citation remains blocking. C2 only
measures recoverability. A separate generation-constraint planning stage is
required before any citation resolution claim, and all A/C2 validations must
complete first.

## 13 execution performed

Execution performed:

`no`

This stage created only this revision artifact. It did not modify code, run
Python/import/test/replay/API/dry-run/retrieval, alter A2/A4, relax citation
validation, change gate authority, implement prompt/rewrite/canonicalization, or
enter hold7/manual scoring/full/frozen/baseline/stability.

## 14 implementation readiness decision

`ready_for_bounded_new_api_observation_residual_fix_implementation_only`

Rationale:

- A1 now has a production-level exact history guard;
- A3 now has per-occurrence span interfaces and direct helper assertions;
- C2 token spans exactly match raw malformed-token language;
- C2 is explicitly audit-only and cannot alter raw citation or gate authority;
- A2 and A4 remain frozen.

Implementation readiness applies to A fixes plus C2 audit instrumentation. It
does not mean the QV3_005 citation-format generation residual is fixed.
