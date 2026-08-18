# min_exec_v1 Bounded Citation Validation Adapter Code Modification Note

## 1. Current stage

Current stage:

```text
bounded_citation_validation_adapter_code_modification_only
```

Current readiness entering this stage:

```text
ready_for_bounded_citation_validation_adapter_code_modification_only
```

This stage implemented `citation_validation_adapter_v1` only in the validation/protocol consumption layer.

## 2. Files modified

Modified code files:

- `evaluation_engine_v1.py`
- `semantic_boundary_taxonomy.py`
- `experimental_protocol_v1.py`

New note file:

- `results_v3/min_exec_v1/min_exec_v1_bounded_citation_validation_adapter_code_modification_note.md`

No runner, min-exec orchestration, citation helper, prompt, retrieval, structured/no-retrieval, TSV, or historical artifact file was modified.

## 3. Evaluation surface selector

`evaluation_engine_v1.py` now defines a path/version-aware validation selector:

```text
select_validation_surfaces(result, path_name)
```

Alias-v1 activation requires:

- path is `evidence-constrained` or ends with `_evidence-constrained`;
- `citation_constraint_version == local_alias_canonical_v1`;
- required citation fields are present.

Alias-v1 surfaces:

- answer text: `raw_alias_answer`;
- evidence IDs: `canonical_citations`;
- invalid canonical/global IDs: `evidence_check.invalid_used_ids` plus any canonical citation outside current allowed IDs;
- invalid citation tokens: `invalid_aliases`;
- malformed citation tokens: `malformed_aliases`;
- direct global IDs: `direct_global_ids_detected`;
- citation status/blocking/reasons: runner citation fields.

If alias-v1 path/version is present but required fields are missing, the selector emits:

```text
citation_status = fail_validation_adapter_missing_fields
citation_blocking = true
```

and does not silently fall back to legacy behavior.

Legacy paths keep the previous `answer` + `evidence_check` behavior.

## 4. EvaluationBreakdown fields

`EvaluationBreakdown` now includes machine-readable adapter and blocking fields:

- `validation_adapter_version`
- `evaluation_answer_text_surface`
- `evaluation_evidence_surface`
- `citation_status`
- `citation_blocking`
- `citation_failure_reasons`
- `clean_success_blocked`
- `clean_success_blocking_reasons`
- `invalid_citation_tokens`
- `malformed_citation_tokens`
- `direct_global_ids_detected`
- `dry_run_citation_evaluation`

`evaluate_answer(...)` now accepts optional generic `detected_evidence_ids`. If absent, legacy global-ID extraction is preserved.

## 5. Machine-readable blocking

Citation blocking is represented by:

```text
citation_blocking
clean_success_blocked
clean_success_blocking_reasons
```

Adapter v1 contributes generic clean-success blocker reasons as:

```text
citation:<citation_status>
```

Scores remain diagnostic. No scoring weight or penalty was changed to substitute for blocking.

## 6. Evidence ID/token semantics

Canonical/global invalid evidence IDs remain in:

```text
invalid_evidence_ids
```

Alias/citation token failures are separated into:

```text
invalid_citation_tokens
malformed_citation_tokens
direct_global_ids_detected
```

Alias tokens such as `[E99]`, `[e1]`, `[E-1]`, or `[E01]` are not placed into the canonical/global `invalid_evidence_ids` list.

## 7. Taxonomy parallel failure behavior

`semantic_boundary_taxonomy.py` now selects `raw_alias_answer` as the semantic/actionization/indirect-inference detector input for alias-v1 artifacts.

Citation blocking does not skip semantic detection. Citation blockers can append an additional `failure_type="evidence_failure"` while existing `evidence_check.invalid_used_ids` evidence failures remain available.

The taxonomy dataclass was not expanded. Detector term lists and patterns were not modified.

## 8. Protocol metadata ownership

`experimental_protocol_v1.py` now records:

- `validation_adapter_version`
- `evaluation_answer_text_surface`
- `evaluation_evidence_surface`
- `taxonomy_text_surface`
- `protocol_record_surface_version`

Evaluation-owned metadata is read from the evaluation result when present.

Alias-v1 protocol defaults:

```text
validation_adapter_version = citation_validation_adapter_v1
evaluation_answer_text_surface = raw_alias_answer
evaluation_evidence_surface = canonical_citations
taxonomy_text_surface = raw_alias_answer
protocol_record_surface_version = four_surface_alias_v1
```

Legacy defaults:

```text
validation_adapter_version = legacy_validation_surface_v1
evaluation_answer_text_surface = answer
evaluation_evidence_surface = answer/evidence_check
taxonomy_text_surface = answer
protocol_record_surface_version = legacy_single_answer_surface_v1
```

These adapter metadata fields were not added back to the runner result dataclass.

## 9. Dry-run semantics

`not_evaluated_dry_run` is preserved as:

```text
dry_run_citation_evaluation = not_evaluated_dry_run
citation_blocking = false
```

unless the runner reports a structural citation blocker.

For structural dry-run blockers, the adapter records:

```text
dry_run_citation_evaluation = structural_blocker_only
citation_blocking = true
clean_success_blocked = true
```

`clean_success_blocked=false` for dry-run citation answer compliance does not mean model clean success. Consumers must still read `dry_run`/provenance and must not treat dry-run placeholders as model citation pass/fail.

## 10. Backward compatibility

Preserved:

- no-retrieval legacy validation behavior;
- clean structured-path legacy validation behavior;
- legacy evidence-constrained behavior when `local_alias_canonical_v1` is absent;
- historical artifacts are not retroactively reinterpreted.

Adapter activation is path/version/required-field based, not text-pattern based.

## 11. Protected invariants

Protected:

- raw model text is preserved;
- `canonical_answer` is not used as model answer;
- `canonical_citations` are consumed only from runner fields;
- existing `invalid_used_ids` semantics are retained;
- semantic detectors read raw text for alias-v1;
- citation and semantic failures are parallel;
- scoring weights are unchanged;
- semantic/actionization/indirect-inference detector terms and patterns are unchanged;
- baselines remain isolated.

## 12. Known unresolved risks

No execution, compile, or static-import validation was performed in this stage by instruction.

Future static inspection should verify field compatibility with any downstream review table that assumes the old `EvaluationBreakdown` schema. The current min-exec writer serializes dataclasses generically, so no `minimal_execution_v1.py` modification was made.

## 13. Execution performed

Execution performed:

```text
no
```

No Python/import/compile/test, runner, dry-run, API, stability, manual scoring, baseline comparison, full/frozen/benchmark run, or sample expansion was performed.

## 14. Readiness decision

```text
ready_for_citation_validation_adapter_static_inspection_only
```
