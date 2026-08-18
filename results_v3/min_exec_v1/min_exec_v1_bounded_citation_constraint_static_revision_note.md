# min_exec_v1 Bounded Citation Constraint Static Revision Note

## 1. Current Stage

Current stage:

```text
bounded_citation_constraint_static_revision_only
```

This stage applied bounded static revisions for confirmed `local_alias_canonical_v1` implementation defects. No code was executed.

## 2. Files Modified

Modified code files:

- `run_evidence_constrained_path_tests_v3.py`
- `experimental_protocol_v1.py`

New note file:

- `results_v3/min_exec_v1/min_exec_v1_bounded_citation_constraint_static_revision_note.md`

No other files were modified.

## 3. Exact Defects Fixed

Fixed confirmed defects from the static inspection report:

1. retry provenance mutation;
2. dry-run false citation failure;
3. duplicate path silent collapse / dangling `path_alias`;
4. malformed alias coverage gaps;
5. non-token `.replace(...)` canonical rendering;
6. protocol metadata truthfulness.

## 4. Retry Requested/effective Policy

The runner now preserves requested retry provenance separately from effective retry execution.

Policy:

```text
requested retry provenance = caller-provided retry_on_invalid_ids
effective retry under local_alias_canonical_v1 = false
```

If the caller requested retry, every sample consistently records:

```text
disabled_for_local_alias_canonical_v1
```

The per-sample loop no longer mutates the call-level `retry_on_invalid_ids` state.

## 5. Dry-run Citation Status Semantics

Dry-run placeholder output is no longer evaluated as a real model citation answer.

Dry-run citation status:

```text
not_evaluated_dry_run
```

Dry-run still hard-fails when:

- alias-map construction has errors;
- prompt global-ID leakage is detected.

Dry-run does not fake `[E#]` / `[P#]` citations. Real API answers still use strict policy:

```text
no valid alias -> fail_no_valid_alias -> blocking
```

## 6. Duplicate Triple vs Duplicate Path Policy

Duplicate triple canonical ID:

```text
reuse first alias / deterministic collapse
```

Duplicate path canonical ID:

```text
construction hard fail
```

`path_aliases` now records only aliases successfully inserted into `alias_map`, preventing dangling `path_alias` provenance for supporting triples.

Alias numbering is kept continuous by incrementing alias counters only after successful insertion.

## 7. Malformed Alias Lexical Coverage

Valid aliases remain uppercase strict:

```text
[E1]...[E#]
[P1]...[P#]
```

Malformed detection was expanded to cover at least:

- `[E0]`
- `[E01]`
- `[P]`
- `[X1]`
- `E1`
- `[E-1]`
- `[e1]`
- `[p1]`

Lowercase or malformed alias-like forms are not normalized into valid aliases and are not auto-repaired.

## 8. Exact Token Canonical Rendering

`render_canonical_answer(...)` and `canonical_answer_for_legacy_audit(...)` no longer use plain `.replace(...)` as the core mapping.

They now use strict alias-token regex matching and exact alias-map lookup.

Rules preserved:

- raw answer remains unchanged;
- only complete legal alias tokens are rendered;
- no semantic guessing;
- no context inference;
- no sentence rewrite;
- unknown or malformed aliases are not repaired.

## 9. Protocol Metadata Correction

`experimental_protocol_v1.py` metadata no longer claims runner prompt content is simply left unchanged.

It now reflects that:

```text
prompt contract is runner-owned, and path-specific prompt/citation contracts may be versioned and logged
```

Structured/no-retrieval prompt behavior was not modified.

## 10. Protected Invariants

Preserved:

- final evidence-scope freeze point;
- v3.2 gate;
- hard narrowing;
- primary evidence supplementation;
- P30_NEW_05 minimal fix filter;
- `raw_alias_answer`;
- `answer = raw_alias_answer`;
- direct global ID hard fail;
- `invalid_used_ids`;
- existing global-ID audit;
- no citation retry under alias v1;
- structured/no-retrieval isolation.

## 11. Known Unresolved Risks

Known unresolved risk retained:

```text
citation_validation_adapter compatibility risk
```

`evaluation_engine_v1.py` and `semantic_boundary_taxonomy.py` were not modified in this stage. A later independent planning stage may be needed to define how validation reads alias/canonical citation fields without relaxing scoring or semantic detectors.

## 12. Execution Performed

Execution performed:

```text
no
```

No Python/import/compile/test, runner, dry-run, API, stability, manual scoring, baseline comparison, full hold, frozen set, benchmark set, or dataset expansion was performed.

## 13. Readiness Decision

```text
ready_for_citation_constraint_post_revision_static_inspection_only
```

This readiness authorizes only a future post-revision static inspection stage if explicitly requested. It does not authorize execution, compile, tests, dry-run, API calls, stability, manual scoring, baseline comparison, or protected-data modification.

