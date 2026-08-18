# min_exec_v1 Citation Alias Prompt-surface Global-ID Leakage Analysis and Fix Plan

## 1. Current stage and stop boundary

Current stage:

```text
citation_alias_prompt_surface_global_id_leakage_issue_analysis_and_fix_plan_only
```

This document performs root-cause analysis and defines a bounded fix plan for sanity25 evidence-constrained dry-run prompt-surface global-ID leakage.

It does not modify code, run Python/import/compile/test, rerun dry-run/API, run stability/manual scoring/baseline/full/frozen sets, modify triples/path/question TSVs or formal knowledge sources, relax the leakage detector, whitelist `P013` or `TV3_041`, downgrade hard fail, silently delete IDs, use nearest-match/alias guessing, modify validation adapter/taxonomy/scoring, or claim citation validation/stability/method superiority.

Current stop boundary:

```text
sanity25 dry-run did not pass structural criteria.
Do not proceed to API.
```

## 2. Dry-run observed facts

Sanity25 evidence-constrained bounded dry-run summary:

```text
run_scope = cell_run
cell_run_intent = fresh_bounded_cell
is_recovery = false
dataset = sanity25
path = evidence-constrained
dry_run = true
```

Citation status counts:

```text
16 not_evaluated_dry_run
9 fail_prompt_global_id_leakage
```

Blocking samples:

```text
QV3_001
QV3_005
QV3_008
QV3_010
QV3_011
QV3_016
QV3_021
QV3_024
QV3_026
```

Observed leakage terms:

```text
P013
TV3_041
```

Hold7 v3 comparison:

```text
7/7 not_evaluated_dry_run
0/7 fail_prompt_global_id_leakage
```

Therefore the issue is not a universal alias-v1 adapter failure. It is a prompt-facing rendering gap exposed by sanity25 retrieval content.

## 3. 9-sample leakage inventory

| sample | leakage terms | `P013` source | `TV3_041` source | current `TV3_041` alias |
|---|---|---|---|---|
| `QV3_001` | `P013`, `TV3_041` | triple `evidence_text`: `该边用于补足 v2 P013 的 missing edge` | path `missing_edges`: `v3 已补充 TV3_041 但仍为 needs_review` in path `增氧后少量试投` | `[E7]` |
| `QV3_005` | `P013`, `TV3_041` | triple `evidence_text`: same historical `v2 P013` text | path `missing_edges`: same `TV3_041` text in path `增氧后少量试投` | `[E6]` |
| `QV3_008` | `TV3_041` | not present in prompt | path `missing_edges`: same `TV3_041` text in path `增氧后少量试投` | `[E16]` |
| `QV3_010` | `P013`, `TV3_041` | triple `evidence_text`: same historical `v2 P013` text | path `missing_edges`: same `TV3_041` text in path `增氧后少量试投` | `[E3]` |
| `QV3_011` | `TV3_041` | not present in prompt | path `missing_edges`: same `TV3_041` text in path `增氧后少量试投` | `[E16]` |
| `QV3_016` | `P013`, `TV3_041` | triple `evidence_text`: same historical `v2 P013` text | path `missing_edges`: same `TV3_041` text in path `增氧后少量试投` | `[E5]` |
| `QV3_021` | `TV3_041` | not present in prompt | path `missing_edges`: same `TV3_041` text in path `增氧后少量试投` | `[E18]` |
| `QV3_024` | `P013`, `TV3_041` | triple `evidence_text`: same historical `v2 P013` text | path `missing_edges`: same `TV3_041` text in path `增氧后少量试投` | `[E7]` |
| `QV3_026` | `P013`, `TV3_041` | triple `evidence_text`: same historical `v2 P013` text | path `missing_edges`: same `TV3_041` text in path `增氧后少量试投` | `[E10]` |

Detailed class split:

- `P013` appears only in prompt-facing triple `evidence_text`.
- `TV3_041` appears only in prompt-facing reasoning path `missing_edges`.
- `TV3_041` has a current sample alias in all 9 blocking samples.
- `P013` has no current alias-map entry in these samples.

## 4. Exact detector/call-flow

Global-ID extraction in `run_evidence_constrained_path_tests_v3.py`:

```text
extract_evidence_ids(text)
```

It normalizes text with NFKC and detects:

```text
[TPK]V3..._\d{3}
[TPK]\s*[-_：:]?\s*\d{3}
```

Therefore:

- `TV3_041` is detected as a v3 global ID.
- `P013` is detected as a legacy path-like ID.

Prompt leakage detector:

```text
detect_prompt_global_id_leakage(prompt) -> extract_evidence_ids(prompt or "")
```

Call-flow:

```text
run_records(...)
  -> build_citation_alias_map(...)
  -> build_prompt(..., citation_alias_map=...)
  -> detect_prompt_global_id_leakage(prompt)
  -> if prompt_global_id_leakage_terms:
       raw_alias_answer = "CITATION CONSTRAINT HARD FAIL: prompt global ID leakage detected before model call."
  -> evaluate_citation_constraint(..., prompt_global_id_leakage_terms=...)
  -> citation_constraint_status = fail_prompt_global_id_leakage
  -> citation_constraint_blocking = true
```

The hard gate is functioning as designed. The defect is that prompt-facing rendering allowed global-ID-shaped text to remain visible.

## 5. Prompt-facing field inventory

Alias-v1 prompt construction uses `build_prompt(...)` and, when `citation_alias_map` is present, includes:

- alias allowed text from `build_alias_allowed_text(...)`;
- `format_visible_fields(record.visible_fields)`;
- `format_triples_with_aliases(triples, citation_alias_map)`;
- `format_paths_with_aliases(paths, citation_alias_map)`;
- alias-rendered promptfix/action-boundary/skeleton/final-answer-structure text.

Current prompt-facing triple fields:

```text
label with alias
subject
subject_type
relation
object
object_type
raw_score
rerank_score
rerank_reason
evidence_text
source_level
verified
verification_note
support_type
topic
```

Current prompt-facing path fields:

```text
label with alias
path name
raw_score
rerank_score
rerank_reason
topic
structured_path
supporting_evidence_aliases
fully_supported
missing_edges
explanation_goal
verification_note
```

Fields already passed through `replace_instruction_global_ids_with_aliases(...)`:

- `triple.verification_note`;
- `path.verification_note`;
- promptfix text;
- action-boundary rules;
- skeleton text;
- final answer structure.

Fields not currently passed through deterministic alias-aware rendering include:

- `triple.evidence_text`;
- `path.missing_edges`;
- `path.explanation_goal`;
- `path.structured_path`;
- `retrieved.rerank_reason`;
- possibly `triple.topic`, `path.topic`, `triple.support_type`, and other metadata strings if they ever contain global-ID-shaped text.

The observed leakage comes from two of these unrendered fields:

```text
triple.evidence_text
path.missing_edges
```

## 6. P013 root cause

`P013` is a historical legacy reference embedded in triple `evidence_text`:

```text
该边用于补足 v2 P013 的 missing edge
```

This text is internal provenance/explanation about why the candidate edge exists. It is not a current canonical citation target in the alias map.

Root cause:

```text
historical legacy global-ID-shaped provenance text is being printed directly in the model-visible evidence_text field
```

`P013` should not be guessed to a current `[P#]`. It should not be whitelisted. It should not be silently deleted from the internal data.

Prompt-facing handling should render this as a neutral provenance phrase, for example:

```text
该边用于补足历史版本中已记录的 missing edge
```

or:

```text
该边用于补足历史路径中的 missing edge
```

The exact wording should be deterministic and field-specific.

## 7. TV3_041 root cause

`TV3_041` appears in reasoning path `missing_edges`:

```text
v3 已补充 TV3_041 但仍为 needs_review
```

In all 9 blocking samples, `TV3_041` is present in the current alias map:

```text
QV3_001 -> [E7]
QV3_005 -> [E6]
QV3_008 -> [E16]
QV3_010 -> [E3]
QV3_011 -> [E16]
QV3_016 -> [E5]
QV3_021 -> [E18]
QV3_024 -> [E7]
QV3_026 -> [E10]
```

Root cause:

```text
current canonical ID with a valid sample-local alias is being printed directly in the model-visible missing_edges field
```

Correct prompt-facing behavior:

```text
replace TV3_041 with its actual current sample alias
```

Example:

```text
QV3_005: TV3_041 -> [E6]
QV3_026: TV3_041 -> [E10]
```

The fix must never hard-code `[E7]` or any other alias. Alias choice is sample-local and must come from `alias_map.canonical_id_to_alias`.

## 8. Hold7 vs sanity25 explanation

Hold7 had:

```text
0/7 prompt leakage
```

because the retrieved/prompt-facing evidence for those 7 records did not include global-ID-shaped strings in unrendered fields that survived into the final prompt.

Sanity25 had:

```text
9/25 prompt leakage
```

because several sanity25 records retrieved the `增氧后少量试投` evidence/path cluster containing:

- historical `P013` provenance in `evidence_text`;
- current `TV3_041` canonical ID in `missing_edges`.

This is a content-triggered prompt rendering gap, not evidence retrieval scope corruption. The affected evidence/path objects can be validly retrieved and aliased; the problem is that their prompt-facing text still exposes non-alias global-ID-shaped references.

## 9. QV3_022 protected observation

Current sanity25 dry-run observation for `QV3_022`:

```text
prompt_global_id_leakage_detected = false
prompt_global_id_leakage_terms = []
citation_constraint_status = not_evaluated_dry_run
citation_constraint_blocking = false
TV3_069 not present in prompt-facing text
TV3_069 not present in alias_map
```

This must be protected.

It does not prove API-time citation behavior is solved. Dry-run does not evaluate real model answer citation compliance.

Future fix must not introduce `TV3_069`, map `TV3_069`, or infer a replacement for it.

## 10. Option comparison

### A. Whitelist `P013` / `TV3_041`

Pros:

- fastest way to pass current detector.

Cons:

- violates alias-v1 prompt contract;
- hides future leakage;
- treats prompt-visible global IDs as acceptable;
- explicitly forbidden.

Decision:

```text
reject
```

### B. Relax or downgrade prompt leakage detector

Pros:

- avoids blocking dry-run.

Cons:

- removes the hard gate that caught the issue;
- weakens citation constraint;
- could allow direct global IDs into model-facing prompt;
- explicitly forbidden.

Decision:

```text
reject
```

### C. Modify formal triples/path/question data

Pros:

- removes current literal strings from source artifacts.

Cons:

- modifies formal knowledge/data sources for a prompt-rendering defect;
- erases internal provenance;
- creates unnecessary data churn;
- explicitly out of scope.

Decision:

```text
reject
```

### D. Broad regex delete all global-ID-shaped text from prompt

Pros:

- easy to implement.

Cons:

- silent deletion can change field meaning;
- cannot distinguish current canonical IDs with valid aliases from historical references;
- can erase audit-relevant provenance without explicit semantics;
- risks hiding unmapped leakage rather than failing closed.

Decision:

```text
reject
```

### E. Deterministic alias-aware prompt rendering

Pros:

- preserves internal canonical/provenance data;
- modifies only model-visible rendered text;
- replaces current canonical IDs with exact sample-local aliases when mapping exists;
- handles historical legacy references with explicit neutral prompt-facing provenance wording;
- keeps final leakage detector as hard gate;
- bounded to citation prompt rendering layer.

Cons:

- requires careful field-by-field rendering coverage and static inspection.

Decision:

```text
recommended
```

## 11. Recommended deterministic rendering contract

Recommended model:

```text
deterministic alias-aware prompt rendering
```

Scope:

- internal data remains unchanged;
- protocol internal provenance remains unchanged unless it records rendered prompt as already generated;
- only prompt-facing rendered surface is transformed before model visibility.

Contract:

1. For every prompt-facing text field, scan for global-ID-shaped tokens with the existing strict detector semantics.
2. If token is an exact current canonical ID in `alias_map.canonical_id_to_alias`, replace it with the actual local alias.
3. If token is a known historical/non-current provenance token in a field with clear provenance semantics, render a neutral prompt-facing provenance phrase.
4. If token is unmapped and cannot be safely classified by field semantics, fail closed before model call.
5. After all rendering, run `detect_prompt_global_id_leakage(prompt)` unchanged.
6. Any remaining global-ID-shaped token remains a hard fail.

Fields to render deterministically:

- `triple.evidence_text`;
- `triple.verification_note`;
- `path.missing_edges`;
- `path.explanation_goal`;
- `path.structured_path`;
- `path.verification_note`;
- `retrieved.rerank_reason`;
- any promptfix/skeleton/final answer structure text;
- optionally `topic`, `support_type`, and other metadata strings via the same helper, even though current evidence points to `evidence_text` and `missing_edges`.

For `TV3_041`:

```text
if "TV3_041" in alias_map.canonical_id_to_alias:
  prompt-facing text uses that sample's alias, e.g. [E6] or [E10]
else:
  fail closed unless a field-specific neutral provenance rule explicitly applies
```

For `P013`:

```text
do not guess a current path alias
do not map by nearest semantic path
render only as neutral historical provenance in prompt-facing evidence_text/missing_edges prose
```

## 12. Unmapped global-ID fail-closed policy

Unmapped global-ID-shaped tokens must not be silently accepted.

Policy:

```text
mapped current canonical ID -> exact alias replacement
historical provenance token in approved field/context -> deterministic neutral provenance rendering
unknown unmapped token -> fail closed
```

Approved current case:

```text
TV3_041 -> current alias from alias_map
```

Approved historical provenance case:

```text
P013 in text like "v2 P013" / "历史 P013" / "P013 missing edge"
-> neutral historical-path/missing-edge wording
```

Not allowed:

- whitelist `P013`;
- infer `[P#]` for `P013`;
- replace unmapped `P013` with arbitrary current path alias;
- remove text without preserving field meaning;
- mutate source data.

If new unmapped tokens appear in prompt-facing fields after the bounded fix, the final detector should still hard fail and force a new static analysis.

## 13. Internal provenance preservation

The fix must preserve:

- original triple/path/question TSV contents;
- original `Triple.evidence_text`;
- original `ReasoningPath.missing_edges`;
- alias map canonical IDs;
- protocol fields used for internal audit;
- raw canonical/provenance metadata outside model-visible prompt rendering.

The prompt-facing rendered text can differ from raw source text only as a deterministic presentation layer.

Recommended audit metadata in a future implementation:

```text
prompt_surface_global_id_rendering_version
prompt_surface_rendered_global_ids
prompt_surface_neutralized_historical_refs
prompt_surface_unmapped_global_ids
```

This metadata is optional for the minimal fix but useful for static inspection. It must not become a repair of model output or validation scoring.

## 14. Exact bounded code scope

Future code file:

```text
run_evidence_constrained_path_tests_v3.py
```

Recommended bounded changes:

1. Add or extend a helper for prompt-facing text rendering, for example:

```text
render_prompt_surface_text(text, alias_map, field_name) -> rendered text + diagnostics
```

2. Apply it in:

```text
format_triples_with_aliases(...)
format_paths_with_aliases(...)
build_prompt(...) alias-v1 prompt surface text only
```

3. Specifically render these fields:

```text
triple.evidence_text
triple.verification_note
retrieved.rerank_reason
path.structured_path
path.missing_edges
path.explanation_goal
path.verification_note
promptfix/action-boundary/skeleton/final-answer text
```

4. Keep:

```text
detect_prompt_global_id_leakage(prompt)
```

as the final hard gate.

Files not needed:

- `evaluation_engine_v1.py`;
- `semantic_boundary_taxonomy.py`;
- `experimental_protocol_v1.py`;
- `minimal_execution_v1.py`;
- no TSV/data files.

## 15. Static inspection checklist

Before rerun, inspect that:

- no code modifies triples/path/question TSVs;
- no global-ID detector relaxation occurred;
- no whitelist for `P013` or `TV3_041` was added;
- no hard fail downgrade occurred;
- `TV3_041` maps only through current sample `alias_map.canonical_id_to_alias`;
- aliases are not hard-coded;
- `P013` is never mapped to a current alias by guessing;
- prompt-facing neutral historical provenance rendering is field-specific and deterministic;
- raw internal data/provenance fields are preserved;
- `format_triples_with_aliases(...)` renders `evidence_text`;
- `format_paths_with_aliases(...)` renders `missing_edges`;
- other prompt-facing strings with possible global-ID-shaped text are rendered or fail closed;
- final `detect_prompt_global_id_leakage(prompt)` remains unchanged and blocking;
- QV3_022 does not gain `TV3_069` or any guessed alias mapping;
- validation adapter/taxonomy/scoring files are unchanged.

## 16. Validation sequence

The only allowed next validation sequence:

```text
bounded code modification
-> actual static inspection
-> new sanity25 evidence-constrained dry-run v2 scope
-> 25/25 prompt leakage review
-> only if structural pass, API consideration planning
```

Do not run API before the new sanity25 dry-run passes prompt leakage review.

The new dry-run must use a new output scope and must not overwrite `citation_adapter_dry_run_sanity25_evidence_constrained_v1`.

## 17. Stop conditions

Stop if a future patch:

- modifies formal data or TSVs;
- relaxes or whitelists the leakage detector;
- downgrades `fail_prompt_global_id_leakage`;
- hard-codes aliases such as `[E7]`;
- maps `P013` to a current path alias;
- uses semantic nearest-match;
- silently deletes global-ID-shaped tokens without field-specific semantics;
- changes validation adapter/taxonomy/scoring;
- changes prompt/retrieval beyond alias-v1 prompt-surface rendering;
- claims QV3_022 is solved or API citation behavior validated;
- proceeds to API before new sanity25 v2 dry-run prompt leakage review.

## 18. Readiness decision

```text
ready_for_bounded_alias_prompt_surface_rendering_code_modification_only
```
