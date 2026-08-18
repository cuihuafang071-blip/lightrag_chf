# min_exec_v1 Bounded Alias Prompt-surface Rendering Narrow Revision Note

## 1. Current stage

Current stage:

```text
bounded_alias_prompt_surface_rendering_narrow_revision_and_static_inspection
```

This stage applied a narrow static revision for the prompt-surface rendering contract. No code was executed.

## 2. Blocking contract deviation

The previous patch contained a blocking contract deviation:

```text
verification_note contains historical marker
-> neutralize every extracted global-ID-shaped token
```

That behavior could remove unknown unmapped IDs before the final prompt leakage hard gate, violating:

```text
unknown unmapped global ID -> fail closed
```

## 3. Files modified

Modified code file:

- `run_evidence_constrained_path_tests_v3.py`

New note file:

- `results_v3/min_exec_v1/min_exec_v1_bounded_alias_prompt_surface_rendering_narrow_revision_note.md`

No validation, taxonomy, scoring, protocol, min-exec, retrieval/gate, semantic-boundary, formal data, or historical artifact file was modified.

## 4. Narrow revision

Removed the broad verification-note neutralization path:

```text
_neutralize_legacy_provenance_refs(...)
```

and removed its call from:

```text
render_prompt_surface_text(...)
```

Retained:

- exact alias-map replacement for current canonical IDs;
- specific `triple.evidence_text` historical `P013` neutralization;
- prompt-facing rendering for `evidence_text`, `missing_edges`, `structured_path`, `explanation_goal`, `verification_note`, and `rerank_reason`;
- final prompt leakage hard gate.

## 5. Case A static reasoning

Case:

```text
field = triple.evidence_text
text = "该边用于补足 v2 P013 的 missing edge"
```

Static result:

```text
P013 is neutralized
no P013 remains
```

Reason:

`_neutralize_historical_prompt_refs(...)` still applies only when:

```text
field_name == "triple.evidence_text"
```

and the exact context matches:

```text
v2\s+P013\s+的\s+missing edge
```

It renders that phrase as:

```text
历史版本中已记录的 missing edge
```

## 6. Case B static reasoning

Case:

```text
field = path.missing_edges
text = "v3 已补充 TV3_041 但仍为 needs_review"
TV3_041 exists in current alias_map
```

Static result:

```text
TV3_041 is replaced with the actual sample-local alias
no global ID remains
```

Reason:

`render_prompt_surface_text(...)` iterates:

```text
alias_map.canonical_id_to_alias
```

and replaces exact canonical IDs with that sample's actual alias. No alias is hard-coded.

## 7. Case C static reasoning

Case:

```text
field = path.verification_note
text = "历史记录中提到 TV3_999，需要进一步复核"
TV3_999 not in alias_map
```

Static result:

```text
TV3_999 remains in rendered text
unmapped_global_ids contains TV3_999
final prompt leakage detector can hard fail
```

Reason:

The broad verification-note historical-marker neutralization path has been removed. Since `TV3_999` is not in `alias_map.canonical_id_to_alias`, exact alias replacement does not change it. The final `PromptSurfaceRenderResult` computes:

```text
unmapped_global_ids = extract_evidence_ids(rendered)
```

so `TV3_999` remains diagnosable and visible to the final prompt leakage hard gate.

## 8. Unknown unmapped fail-closed preservation

Unknown unmapped global-ID-shaped tokens are no longer neutralized just because a verification note contains words like:

```text
v2
继承自
重新编号
历史
```

They remain in rendered prompt-facing text unless they are:

- exact current canonical IDs in `alias_map.canonical_id_to_alias`; or
- the specific approved `triple.evidence_text` historical `P013` context.

This preserves fail-closed behavior.

## 9. Final hard-gate preservation

Unchanged:

```text
detect_prompt_global_id_leakage(prompt)
```

Unchanged behavior:

```text
remaining global ID
-> fail_prompt_global_id_leakage
-> citation_constraint_blocking = true
-> no model call
```

No detector pattern was changed. No hard fail was downgraded.

## 10. QV3_022 protection

Static inspection confirms:

- no `TV3_069` string was introduced by this revision;
- no mapping for `TV3_069` was added;
- no nearest-match or alias guessing was added;
- alias construction logic was not changed;
- citation retry logic was not changed.

This does not claim QV3_022 is solved or citation behavior validated.

## 11. Static inspection result

Static inspection findings:

1. Broad verification-note neutralization removed. Confirmed.
2. `P013` specific `triple.evidence_text` neutralization retained. Confirmed.
3. `TV3_041` exact alias-map replacement retained. Confirmed.
4. No hard-coded sample alias added. Confirmed.
5. Unknown unmapped IDs remain visible in rendered text. Confirmed.
6. `unmapped_global_ids=extract_evidence_ids(rendered)` remains active. Confirmed.
7. Final detector unchanged. Confirmed.
8. Hard fail unchanged. Confirmed.
9. Covered prompt-facing fields still use `render_prompt_surface_text(...)`. Confirmed.
10. Raw source objects are not mutated. Confirmed.
11. Validation/taxonomy/scoring/protocol/min-exec files were not modified. Confirmed.
12. Formal TSV/data files were not modified. Confirmed.
13. No code execution was performed. Confirmed.

Static inspection result:

```text
pass_static_inspection_for_unmapped_fail_closed_contract
```

## 12. Execution performed

Execution performed:

```text
no
```

No Python/import/compile/test, runner, dry-run, API, formal data modification, stability, manual scoring, baseline/full/frozen execution was performed.

## 13. Readiness decision

```text
ready_for_sanity25_alias_prompt_surface_dry_run_v2_only
```
