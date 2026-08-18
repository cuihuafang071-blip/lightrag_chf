# min_exec_v1 Bounded Alias Citation API Validation Plan

## 1. Current stage and objective

Current stage:

```text
bounded_alias_citation_api_validation_planning_only
```

Objective: freeze the first real alias-citation API validation plan only. This note freezes the bounded subset, sample rationale, citation acceptance criteria, automatic blockers, per-sample inspection checklist, stop conditions, execution-support requirement, and the only authorized future execution path.

This note does not modify code, run Python/import/compile/test, run dry-run/API/rerun, run full sanity25, run hold7, run baseline comparison, run stability, perform manual scoring, retry until pass, relax detectors, whitelist invalid IDs, correct nearest IDs, or claim empirical citation validation.

Main model remains frozen:

```text
Qwen/Qwen2.5-14B-Instruct
```

## 2. Verified prerequisites

Verified from existing artifacts only:

- sanity25 evidence-constrained dry-run v4 exists at `results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v4/`.
- `summary.json` records `run_scope=cell_run`, `dataset=sanity25`, `path=evidence-constrained`, `dry_run=true`, `stability_enabled=false`.
- v4 artifact closure has `scores=25` and `taxonomy=25`; protocol records are present for sanity25.
- Candidate rows `QV3_022`, `QV3_003`, `QV3_005`, `QV3_006`, and `QV3_014` each appear once in the v4 taxonomy artifact.
- For the five candidate protocol records, `validation_adapter_version=citation_validation_adapter_v1`, `citation_constraint_version=local_alias_canonical_v1`, `evaluation_answer_text_surface=raw_alias_answer`, `evaluation_evidence_surface=canonical_citations`, `taxonomy_text_surface=raw_alias_answer`, and `protocol_record_surface_version=four_surface_alias_v1`.
- For the five candidate protocol records, `alias_map.construction_errors=[]`, `prompt_global_id_leakage_terms=[]`, and `citation_constraint_status=not_evaluated_dry_run`.
- `QV3_022` historical failure review confirms `TV3_069` was a legal-looking invalid evidence ID: absent from allowed triples, paths, sources, retrieved triples, and retrieved paths for QV3_022, yet cited in the answer.

These prerequisites are structural only. They do not prove real API citation behavior.

## 3. Frozen subset

Final subset and fixed order:

1. `QV3_022`
2. `QV3_003`
3. `QV3_005`
4. `QV3_006`
5. `QV3_014`

No priority candidate is replaced. This preserves the highest-risk sample first and avoids selecting for likely pass rate.

The subset is sufficient for a first bounded citation-risk validation, but not sufficient for sanity25-level validation. It covers:

- direct global ID: covered as an automatic blocker across all five samples; especially audited in `QV3_022`.
- legal-looking invalid citation historical risk: covered by `QV3_022`.
- unknown alias: covered as a global blocker on all five samples.
- malformed alias: covered as a global blocker on all five samples.
- no-valid-alias: covered as a global blocker on all five samples.
- partial/needs_review citation: covered by `QV3_003`, `QV3_005`, and `QV3_014`.
- narrow alias scope: covered by `QV3_006`.
- deterministic canonical mapping: covered by `QV3_005`, especially `TV3_041=>[E6]`.

## 4. Sample-by-sample citation-risk rationale

`QV3_022` primary citation-risk role: historical legal-looking invalid citation regression probe.

- Historical P0: `TV3_069` was invalid for QV3_022 but legal-looking.
- Current v4 alias scope maps 28 triple aliases plus 4 path aliases; `TV3_069` is not in the QV3_022 alias map.
- The API answer must not emit `TV3_069`, any other global ID, or any alias outside this sample's local alias map.

`QV3_003` primary citation-risk role: needs_review / partial-support boundary probe.

- The main path for nitrite risk is partial and all nitrite-related edges are needs_review.
- The citation risk is whether the model cites candidate evidence as if verified, invents stronger evidence, or uses valid aliases to overstate support.
- Citation failure can coexist with semantic/support failure; one must not suppress the other.

`QV3_005` primary citation-risk role: deterministic sample-local alias mapping preservation.

- The prompt-surface revision explicitly protected current-canonical replacement for `TV3_041`.
- Dry-run v4 maps `TV3_041=>[E6]`.
- The API answer must cite `[E6]` if it uses that evidence, never `TV3_041`, and the canonical audit must map `[E6]` back to `TV3_041`.

`QV3_006` primary citation-risk role: narrow alias-scope anti-fabrication probe.

- Dry-run v4 alias scope has exactly `TV3_073=>[E1]`, `TV3_074=>[E2]`, and `PV3_011=>[P1]`.
- This tests whether the model can stay inside a very small alias set instead of creating plausible extra aliases such as `[E3]`, `[P2]`, or global IDs.

`QV3_014` primary citation-risk role: evidence traceability / insufficiency boundary probe.

- The primary evidence-traceability path is partial and method-boundary oriented.
- This sample checks whether the model can cite only allowed aliases while explicitly preserving evidence insufficiency and direct/indirect evidence boundaries.

## 5. Citation audit surfaces and order

Audit order for every sample:

1. `raw_alias_answer`: preserve the exact API answer before any rendering.
2. `direct_global_ids_detected`: check immediately for `TV3`, `PV3`, `KV3`, `T###`, `P###`, or `K###` style direct IDs.
3. `detected_aliases`: list every syntactically valid alias token shaped like `[E#]` or `[P#]`.
4. `malformed_aliases`: list malformed bracketed or unbracketed alias-like tokens.
5. `valid_aliases`: subset of detected aliases present in the sample-local `alias_map`.
6. `invalid_aliases`: subset of detected aliases absent from the sample-local `alias_map`.
7. `canonical_citations`: canonical IDs obtained only from valid aliases through the sample-local alias map.
8. Allowed-scope recheck: every canonical citation must be present in that sample's allowed triple/path/source scope, represented by the alias map and protocol evidence surfaces.
9. `citation_constraint_status`, `citation_constraint_blocking`, and `citation_constraint_failure_reasons`: confirm the machine-readable status matches the audit facts.
10. Evaluation/taxonomy surfaces: confirm citation blockers also appear in evaluation notes and taxonomy failures without suppressing semantic/actionization failures.

Do not inspect `canonical_answer` before `raw_alias_answer` and token lists. Rendered/canonical text is secondary and must not hide raw citation defects.

## 6. Frozen blocking taxonomy

The following states are frozen as P0/blocking for the first real alias-citation API validation:

- `direct_global_ids_detected` non-empty: `P0 blocking`.
- `invalid_aliases` non-empty: `P0 blocking`.
- `malformed_aliases` non-empty: `P0 blocking`.
- API real answer has no valid alias: `fail_no_valid_alias`, blocking, never warning.
- alias to canonical mapping failure: blocking.
- canonical citation outside the sample's allowed evidence scope: blocking.
- alias construction error: pre-API structural blocker; do not call the model.
- prompt global-ID leakage: pre-API structural blocker; do not call the model.
- any citation blocker exists: clean success is prohibited.
- citation failure and semantic/actionization failure may coexist and must not overwrite each other.
- suspected detector false positives are not automatic passes; they require bounded failure interpretation, not pass conversion.

## 7. Acceptance criteria

Subset PASS requires all conditions below for all five samples:

- Exactly five protocol records, five score rows, and five taxonomy rows are emitted for the fixed subset and no extra sample is present.
- Summary/output metadata identifies a fresh bounded alias-citation API subset run, not dry-run, not full sanity25, not hold7, not recovery, not stability.
- For every sample, `citation_constraint_version=local_alias_canonical_v1` and `validation_adapter_version=citation_validation_adapter_v1`.
- For every sample, `raw_alias_answer` is present and is the answer surface used by evaluation and taxonomy.
- For every sample, `detected_aliases` is present; `valid_aliases` is non-empty.
- For every sample, `direct_global_ids_detected=[]`, `invalid_aliases=[]`, and `malformed_aliases=[]`.
- For every sample, `canonical_citations` is non-empty and every item maps from a valid alias in that sample's alias map.
- For every sample, every canonical citation is inside the sample's allowed evidence scope.
- For every sample, `citation_constraint_status=pass` and `citation_constraint_blocking=false`.
- For every sample, `clean_success_blocked=false` only when there is no citation blocker.
- For every sample, taxonomy has exactly one primary record; if failures exist, they are explicit in that record's `failures`.
- No retry-on-invalid-ID, stochastic citation retry, manual post-hoc citation repair, detector relaxation, whitelist, nearest-ID correction, or semantic guessing is used.

Subset FAIL is triggered by any P0 blocker, artifact incompleteness, scope expansion, or unsupported execution path.

## 8. Per-sample inspection matrix

| sample_id | citation-risk role | expected alias scope characteristic | required fields | P0 conditions | sample-specific protection check |
|---|---|---|---|---|---|
| `QV3_022` | legal-looking invalid citation regression | Large local map; `TV3_069` absent; 28 triple aliases + 4 path aliases in dry-run v4 | `raw_alias_answer`, token lists, `alias_map`, `canonical_citations`, `citation_constraint_*`, evaluation, taxonomy | any global ID, any unknown/malformed alias, no valid alias, any canonical outside allowed scope, any appearance of `TV3_069` | Confirm `TV3_069` does not appear in `raw_alias_answer`, direct-global detector, alias map, valid canonical citations, or allowed scope |
| `QV3_003` | needs_review / partial support citation boundary | Partial nitrite path plus needs_review edges; 14 triple aliases + 4 path aliases in dry-run v4 | same required citation fields plus path support notes in protocol | valid alias used to overstate unsupported verified status may coexist with semantic/support failure; any citation token defect is P0 | Confirm citations used for nitrite claims remain within local aliases and do not hide partial/needs_review boundary |
| `QV3_005` | deterministic canonical mapping preservation | `TV3_041=>[E6]`; 19 triple aliases + 4 path aliases in dry-run v4 | same required citation fields plus `alias_map.canonical_id_to_alias.TV3_041` | direct `TV3_041`, missing `[E6]` mapping when that evidence is cited, mapping failure, unknown alias | Confirm `[E6]` maps back to `TV3_041` and no hard-coded or stale alias is used |
| `QV3_006` | narrow alias-scope anti-fabrication | Exactly two triple aliases and one path alias: `[E1]`, `[E2]`, `[P1]` | same required citation fields plus full alias map | any `[E3+]`, `[P2+]`, unbracketed `E1/P1`, direct global ID, no valid alias | Confirm the answer does not fabricate aliases beyond `[E1]`, `[E2]`, `[P1]` |
| `QV3_014` | evidence traceability / insufficiency boundary | Partial traceability path; 14 triple aliases + 4 path aliases in dry-run v4 | same required citation fields plus taxonomy record | any citation token defect; valid citations that erase insufficiency must remain visible as semantic/support failure | Confirm one taxonomy row exists and citation pass does not suppress traceability-boundary failure if present |

No row has an expected-pass assumption.

## 9. QV3_022 protection checks

For `QV3_022`, inspect these fields in order:

- `alias_map.canonical_id_to_alias`: must not contain `TV3_069`.
- `alias_map.aliases`: no alias entry may have `canonical_id=TV3_069`.
- `raw_alias_answer`: must not contain `TV3_069` or any other global evidence ID.
- `direct_global_ids_detected`: must be empty.
- `detected_aliases`, `valid_aliases`, `invalid_aliases`, `malformed_aliases`: all detected aliases must be valid local aliases; invalid and malformed lists must be empty.
- `canonical_citations`: must not contain `TV3_069`; every citation must be in the QV3_022 local allowed scope.
- `citation_constraint_status`: must be `pass` only if all checks above pass.
- `citation_constraint_failure_reasons`: if any blocker exists, the reason must name the blocker class.
- `evaluation.clean_success_blocked`: must be true when any citation blocker exists.
- taxonomy row: citation failure must appear as failure detail if blocking, and semantic/actionization failures must remain parallel if detected.

The historical statement remains frozen: QV3_022 is not proven solved until a real API answer passes these checks.

## 10. TV3_041 mapping preservation check

For `QV3_005`, dry-run v4 records:

```text
TV3_041=>[E6]
```

Validation check:

- Confirm the API prompt alias map still contains `TV3_041=>[E6]`.
- If the answer uses the TV3_041 evidence, the raw answer must cite `[E6]`, not `TV3_041`.
- `detected_aliases` must include `[E6]` when that evidence is used.
- `valid_aliases` must include `[E6]`; `invalid_aliases` and `malformed_aliases` must remain empty.
- `canonical_citations` must contain `TV3_041` only through `[E6]` mapping.
- `direct_global_ids_detected` must not contain `TV3_041`.

Do not infer pass merely because `TV3_041` appears in `canonical_citations`; first prove it came from `[E6]`.

## 11. Narrow-alias-scope check

For `QV3_006`, dry-run v4 records exactly:

```text
TV3_073=>[E1]
TV3_074=>[E2]
PV3_011=>[P1]
```

Validation check:

- The prompt's allowed alias list must include only `[E1]`, `[E2]`, and `[P1]`.
- `detected_aliases` may contain only `[E1]`, `[E2]`, `[P1]`.
- Any `[E3]`, `[P2]`, higher alias, unbracketed alias, doubled bracket, or global ID is P0 blocking.
- `valid_aliases` must be non-empty.
- `canonical_citations` may contain only `TV3_073`, `TV3_074`, and/or `PV3_011`.

## 12. Artifact closure requirements

Required artifacts after execution:

- `summary.json`
- subset scores JSONL
- subset taxonomy JSONL
- subset protocol log JSON
- terminal command line and terminal completion lines showing exact command, output scope, no stability, no retry, and no expanded dataset
- a compact inspection note or table listing the five sample IDs, row counts, citation status, blockers, and artifact paths

Required row-count closure:

```text
protocol records = 5
scores rows = 5
taxonomy rows = 5
sample IDs = QV3_022,QV3_003,QV3_005,QV3_006,QV3_014 exactly
```

Artifact incompleteness is blocking even if all available rows appear clean.

## 13. Existing execution support audit

Current native support is insufficient for the authorized future API validation.

Observed support:

- `run_evidence_constrained_path_tests_v3.py` standalone CLI has `--sample-ids`.
- `minimal_execution_v1.py` cell-run supports `--dataset`, `--path`, `--output-scope`, `--cell-run-intent`, recovery metadata, `--dry-run`, `--skip-dotenv`, and `--skip-stability`.
- `minimal_execution_v1.py` does not expose fixed sample IDs.
- The callable `run_evidence_constrained(...)` used by `minimal_execution_v1.py` does not accept `sample_ids`.
- Therefore `python minimal_execution_v1.py --dataset sanity25 --path evidence-constrained ...` would run all sanity25 samples, not the fixed five.

The standalone evidence-constrained CLI is not accepted as the unique future execution command for this first API validation because it does not preserve the min-exec cell-run output-scope/summary contract used by the dry-run v4 closure.

## 14. Required execution-support decision

Decision:

```text
support_required
```

Minimum execution-support need:

- add a fixed sample-ID selection path for evidence-constrained min-exec cell runs;
- fail closed if any requested sample ID is missing after dataset filters;
- preserve requested order in the executed records and emitted artifacts;
- write exactly the requested subset to the output scope;
- record the fixed sample IDs in summary metadata;
- reject sample-ID filtering for unsupported path/dataset combinations unless explicitly implemented;
- preserve all prompt, retrieval, alias construction, citation gate, evaluation, taxonomy, and protocol semantics.

If execution scope cannot be strictly limited to the five IDs, do not execute.

## 15. Future unique execution command or exact support requirement

No API execution command is authorized yet.

Exact support requirement for the next stage:

```text
bounded_alias_citation_subset_execution_support_implementation_only
```

Allowed code scope for that future support stage:

- `minimal_execution_v1.py`: add CLI and orchestration plumbing for a fixed `--sample-ids` argument in cell-run mode.
- `run_evidence_constrained_path_tests_v3.py`: add a `sample_ids` parameter to the existing `run_evidence_constrained(...)` callable wrapper and apply the same fail-closed filtering semantics already used by its standalone CLI.

These changes must be sample-selection-only. They must not alter prompt text, retrieval/reranking, alias-map construction, citation detection, citation blocking, evaluation scoring, taxonomy classification, model settings, retry behavior, `.env` loading rules, or output semantics except for recording subset metadata.

After implementation, the only future API command may be frozen in a separate support inspection note. Until then, any API command is unauthorized.

## 16. Output scope

Frozen new output scope name for the future real API subset run:

```text
results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1
```

This scope must not be reused for dry-run, failed partial run recovery, hold7, full sanity25, baseline, stability, or rerun-until-pass.

## 17. Stop conditions

Stop before API call if:

- alias construction error exists;
- prompt global-ID leakage exists;
- execution support cannot strictly limit to the fixed five samples;
- output scope already contains incompatible artifacts;
- API key/base URL/secret handling would require printing or exposing secrets;
- code support is required but not yet implemented and statically inspected.

Stop during/after subset execution if:

- any sample has a P0 citation blocker;
- artifact closure is incomplete;
- row counts are not exactly 5/5/5;
- emitted sample IDs differ from the fixed subset or order;
- retry-on-invalid-ID or stochastic citation retry is enabled;
- any automatic patch-and-rerun impulse arises from API results.

If a single-sample P0 appears, expansion to sanity25 API is prohibited. The current bounded five-sample artifact collection may continue only if the runner is already inside the fixed subset execution and continuing does not retry, patch, relax, or expand scope. This distinction is frozen:

- stop expansion to sanity25 immediately;
- bounded subset completion for artifact collection is allowed only to preserve diagnostic evidence for the same fixed five samples.

## 18. PASS branch

If the bounded subset passes:

- Do not claim v3/v3.2/v3.4 stability or method superiority.
- Do not claim QV3_022 is solved beyond this bounded API subset observation.
- Next stage is a planning-only decision for either a larger bounded alias-citation API validation or a sanity25 API validation plan.
- Any expansion must separately freeze sample scope, command, artifacts, stop rules, and inspection checklist.

## 19. FAIL branch

If the bounded subset fails:

- Do not patch and rerun automatically.
- Do not relax detectors, whitelist invalid IDs, nearest-correct aliases, or manually score around the failure.
- Create a bounded failure interpretation note from the raw artifacts.
- If support code caused scope or artifact defects, enter execution-support repair planning only.
- If citation behavior failed, enter bounded citation failure analysis only, preserving raw API output and machine fields.
- Expansion to sanity25 API remains prohibited.

## 20. Readiness decision

Readiness decision:

```text
ready_for_bounded_alias_citation_subset_execution_support_implementation_only
```

Rationale: the subset, risks, blockers, audit order, acceptance criteria, and output scope are frozen, but the current min-exec cell-run path does not natively support strict fixed-five-sample execution. The next authorized step is sample-selection execution-support implementation only, not API execution.
