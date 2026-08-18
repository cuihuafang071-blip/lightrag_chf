# min_exec_v1 Bounded Alias Prompt-surface Rendering Implementation and Static Inspection Note

## 1. Current stage

Current stage:

```text
bounded_alias_prompt_surface_rendering_implementation_and_static_inspection
```

Current readiness entering this stage:

```text
ready_for_bounded_alias_prompt_surface_rendering_code_modification_only
```

This stage implemented bounded prompt-facing alias-aware rendering and performed static inspection only. No code was executed.

## 2. Confirmed leakage root cause

Sanity25 evidence-constrained dry-run had:

```text
9/25 fail_prompt_global_id_leakage
terms: P013, TV3_041
```

Confirmed root cause:

```text
alias-v1 prompt-facing free-text fields were not fully deterministic alias-aware rendered
```

Observed source classes:

- `P013`: triple `evidence_text`, historical provenance phrase `v2 P013 的 missing edge`;
- `TV3_041`: reasoning path `missing_edges`, current canonical ID with sample-local alias mapping.

## 3. Files modified

Modified code file:

- `run_evidence_constrained_path_tests_v3.py`

New note file:

- `results_v3/min_exec_v1/min_exec_v1_bounded_alias_prompt_surface_rendering_implementation_and_static_inspection_note.md`

No validation adapter, taxonomy, scoring, protocol, min-exec, prompt semantic-boundary rule, retrieval/gate, formal data, or historical artifact file was modified.

## 4. Rendering helper contract

Added prompt-facing rendering helper:

```text
render_prompt_surface_text(text, alias_map, field_name)
```

It returns diagnostics:

```text
rendered_text
mapped_canonical_ids
historical_refs_neutralized
unmapped_global_ids
```

The helper does not mutate raw triple/path objects. It only returns rendered prompt-facing text.

## 5. Exact alias replacement behavior

Current canonical IDs are replaced only by exact lookup in:

```text
alias_map.canonical_id_to_alias
```

Replacement uses token-boundary matching and the actual sample-local alias.

No alias is hard-coded. In particular:

```text
TV3_041
```

is not mapped to a fixed `[E7]`; it maps to whatever alias the current sample's alias map assigns.

## 6. Historical P013 neutralization

`P013` is not mapped to a current alias.

The only new `P013` neutralization is field/context-specific:

```text
field = triple.evidence_text
context = v2 P013 的 missing edge
rendering = 历史版本中已记录的 missing edge
```

This preserves historical provenance meaning while removing model-visible global-ID-shaped text.

No generic `P013` whitelist was added.

## 7. Unknown unmapped fail-closed behavior

The renderer records remaining global-ID-shaped tokens as:

```text
unmapped_global_ids
```

Unknown unmapped IDs are not guessed, nearest-matched, or silently deleted. They remain in the rendered prompt surface and are still caught by the final hard gate:

```text
detect_prompt_global_id_leakage(final_prompt)
```

Field-specific legacy neutralization remains limited to provenance-style `verification_note` fields containing historical markers such as `v2`, `继承自`, `重新编号`, or `历史`.

## 8. Prompt-facing fields covered

Triple fields now rendered:

- `evidence_text`
- `verification_note`
- retrieval `rerank_reason`

Reasoning path fields now rendered:

- `structured_path`
- `missing_edges`
- `explanation_goal`
- `verification_note`
- retrieval `rerank_reason`

Existing instruction rendering for promptfix/action-boundary/skeleton/final-answer-structure remains in place.

This stage did not actively rewrite:

- subject/object;
- topic;
- support_type;
- source_level.

If those fields contain unknown global-ID-shaped tokens, the final prompt leakage detector remains the fail-closed mechanism.

## 9. Diagnostics

The new `PromptSurfaceRenderResult` gives static and future runtime visibility into:

- canonical IDs rendered to local aliases;
- historical refs neutralized;
- unmapped global-ID-shaped tokens.

No protocol schema change was made.

## 10. Final hard-gate preservation

Preserved unchanged:

```text
detect_prompt_global_id_leakage(prompt)
```

Preserved behavior:

```text
remaining global ID
-> fail_prompt_global_id_leakage
-> citation_constraint_blocking = true
-> no model call
```

No detector pattern was changed. No hard fail was downgraded.

## 11. QV3_022 protection

Protected by static inspection:

- no `TV3_069` string was introduced;
- no mapping for `TV3_069` was added;
- no nearest-match or alias guessing was added;
- alias construction logic was not changed;
- citation output retry logic was not changed.

This stage does not claim QV3_022 API citation behavior is solved.

## 12. Protected citation/adapter behavior

Protected:

- citation constraint status policy unchanged;
- validation adapter unchanged;
- taxonomy/detector unchanged;
- scoring unchanged;
- protocol unchanged;
- min-exec unchanged;
- retrieval/gate behavior unchanged;
- formal triples/path/question data unchanged.

## 13. Static inspection findings

Static inspection checklist:

1. Only runner and note modified. Confirmed.
2. Raw triple/path objects are not mutated. Confirmed.
3. Current canonical IDs are replaced only through exact alias-map lookup. Confirmed.
4. `TV3_041` alias is not hard-coded. Confirmed.
5. `P013` is not mapped to a current alias. Confirmed.
6. Historical neutralization is field/context-specific. Confirmed.
7. Unknown unmapped IDs remain visible to final hard gate. Confirmed.
8. No broad regex delete was added. Confirmed.
9. `evidence_text` is rendered. Confirmed.
10. `missing_edges` is rendered. Confirmed.
11. `structured_path`, `explanation_goal`, `verification_note`, and `rerank_reason` are rendered. Confirmed.
12. Final leakage detector is unchanged. Confirmed.
13. Hard fail behavior is unchanged. Confirmed.
14. Validation adapter/taxonomy/scoring/protocol/min-exec were not modified. Confirmed.
15. Formal data was not modified. Confirmed.
16. Retrieval/gate/semantic prompt rules were not modified. Confirmed.
17. QV3_022 does not gain `TV3_069`. Confirmed by static text/code inspection.
18. No code was executed. Confirmed.

Static inspection result:

```text
pass_static_inspection_for_bounded_alias_prompt_surface_rendering_contract
```

## 14. Remaining risks

No Python/import/compile/test/dry-run/API was performed by instruction.

The next allowed check must be a new sanity25 evidence-constrained dry-run v2 scope, followed by explicit 25/25 prompt leakage review.

## 15. Execution performed

Execution performed:

```text
no
```

No Python/import/compile/test, dry-run, API, sanity25 rerun, stability, manual scoring, baseline/full/frozen execution was performed.

## 16. Readiness decision

```text
ready_for_sanity25_alias_prompt_surface_dry_run_v2_only
```
