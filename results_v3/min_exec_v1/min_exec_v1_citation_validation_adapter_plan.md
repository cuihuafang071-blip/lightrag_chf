# min_exec_v1 Citation Validation Adapter Plan

## 1. Current stage and non-goals

Current stage:

```text
citation_validation_adapter_plan_only
```

Current readiness entering this stage:

```text
ready_for_citation_validation_adapter_plan_only
```

This document only designs how `local_alias_canonical_v1` citation artifacts should be consumed by the existing validation layer.

It does not modify code, import/compile/test Python, run any runner, perform dry-run/API/stability/manual scoring, compare baselines, expand datasets, modify citation helpers, modify prompts/retrieval for structured or no-retrieval paths, change knowledge-source or question TSVs, relax evidence scoring, relax semantic detectors, silently canonicalize invalid aliases/global IDs, or claim validation/stability/method superiority.

The adapter design assumes the evidence-constrained runner may emit:

```text
answer = raw_alias_answer
citation surface = [E#] / [P#]
canonical citation audit fields are separate
```

## 2. Current validation call-flow

Current standalone evidence-constrained validation flow in `run_evidence_constrained_path_tests_v3.py` is:

```text
write_validation_layer_outputs
  -> evaluate_runner_results
  -> classify_runner_results
  -> write_protocol_log
```

Current min-exec validation wiring in `minimal_execution_v1.py` is semantically equivalent but per-result:

```text
write_path_outputs
  -> evaluate_runner_result for each result
  -> classify_runner_result for each result
  -> write_protocol_log
```

Current validation readers:

- `evaluation_engine_v1.evaluate_runner_result(...)` reads `result.answer`, `result.evidence_check.invalid_used_ids`, allowed IDs from `result.evidence_check`, and semantic risks from `result.non_evidence_risks` or `result.risks`.
- `semantic_boundary_taxonomy.classify_runner_result(...)` reads `result.answer`, `result.evidence_check.invalid_used_ids`, and semantic risks.
- `experimental_protocol_v1.result_to_protocol_record(...)` logs `answer` plus optional alias/canonical fields, but does not yet record validation input surface/version.

## 3. Validation surface mismatch diagnosis

`local_alias_canonical_v1` intentionally splits the old single answer/citation surface into multiple surfaces. Existing validation code still treats `result.answer` as both:

- model text for semantic/actionization detection;
- evidence-ID text for evidence traceability scoring.

That assumption is no longer sufficient when the raw model answer cites `[E#]` / `[P#]`, because the legacy evidence regex in `evaluation_engine_v1.py` detects global IDs such as `TV3_###` and `PV3_###`, not local aliases.

The mismatch is:

```text
raw_alias_answer:
  correct surface for semantic/actionization detection
  not sufficient for legacy global-ID evidence overlap scoring

canonical_answer:
  useful only for deterministic legacy audit after exact alias mapping
  must not become the model answer for semantic scoring

canonical_citations:
  correct surface for evidence traceability under alias v1
  must exist only through deterministic alias-map lookup

citation_constraint_status:
  correct clean-success gate for alias/global-ID citation failures
  must block success before score interpretation
```

Without an adapter, evidence metrics can undercount valid alias citations, while blindly switching all validation to `canonical_answer` can hide semantic/actionization wording and make alias migration artificially change scores.

## 4. Four-surface contract

### `raw_alias_answer`

Use for:

- semantic overreach detection;
- actionization detection;
- indirect inference leak detection;
- preserving exact model output;
- protocol raw model text provenance.

Do not use as the sole evidence-ID overlap surface under `local_alias_canonical_v1`, because aliases are not legacy global IDs.

### `canonical_answer`

Use for:

- backward-compatible internal audit only when produced by exact alias-token replacement;
- optional legacy global-ID scan diagnostics.

Do not use as the new model answer for answer-quality scoring, semantic taxonomy, actionization detection, or manual-looking clean-success claims.

### `canonical_citations`

Use for:

- evidence traceability metrics;
- detected evidence citation list under alias v1;
- allowed-ID overlap against the current frozen allowed evidence set;
- retaining legacy `invalid_used_ids` compatibility checks when compared with allowed IDs.

Do not fabricate this field from semantic nearest-match, guessed canonical IDs, or malformed/unknown aliases.

### `citation_constraint_status`

Use for:

- clean-success blocking;
- provenance of citation-specific failures;
- separating citation failures from semantic failures.

Any blocking status must prevent clean success even if semantic detector output is otherwise clean. A canonical answer must never wash a blocking citation failure into a pass.

## 5. Evaluation adapter design

Evaluation should use separate answer-quality and evidence-traceability surfaces.

For `path_name == "evidence-constrained"` and `citation_constraint_version == "local_alias_canonical_v1"`:

- evidence detected IDs should be `canonical_citations`;
- evidence invalid IDs should combine existing `evidence_check.invalid_used_ids` with citation constraint failures that imply invalid citation use;
- expected evidence IDs should remain the allowed IDs from `evidence_check`;
- semantic risks should continue to derive from `raw_alias_answer` and existing explicit risk fields;
- actionization triggers should be detected on `raw_alias_answer`;
- scoring notes should record that evidence scoring used the alias-v1 canonical citation surface.

For all other paths/artifacts:

- keep current legacy behavior: read detected evidence IDs from `answer`, invalid IDs from `evidence_check.invalid_used_ids`, and risks from current fields.

Clean-success blocking:

- if `citation_constraint_blocking == True`, evaluation must record a blocking note and must not report the sample as clean success;
- the numeric score may still be emitted as a diagnostic, but any downstream clean-success interpretation must treat the blocking citation status as dominant;
- `canonical_answer` must not be scored as answer-quality text.

Evidence traceability/evidence-ID metrics should read citation fields:

- `canonical_citations`;
- `valid_aliases`;
- `invalid_aliases`;
- `malformed_aliases`;
- `direct_global_ids_detected`;
- `citation_constraint_status`;
- `citation_constraint_failure_reasons`;
- existing `evidence_check.invalid_used_ids`.

Answer quality metrics should still read raw model text:

- `raw_alias_answer` for semantic unsafe terms;
- `raw_alias_answer` for actionization terms;
- existing `non_evidence_risks` / `risks` computed from raw output.

## 6. Taxonomy input contract

The semantic/actionization detector should continue to read:

```text
raw_alias_answer
```

for alias-v1 evidence-constrained results.

Reason:

- semantic overreach and actionization are properties of the model's original wording;
- canonical rendering can insert `TV3/PV3` strings that the model did not emit directly;
- canonical/rendered answers can change the trigger surface for evidence-like terms and make alias migration appear to improve or worsen semantic behavior;
- using canonical/rendered text would blur citation-control failures with semantic-boundary failures.

Taxonomy should persist citation failures in parallel rather than converting them into semantic failures. Recommended representation:

- existing `BoundaryFailure(failure_type="evidence_failure", ...)` may record invalid citation conditions;
- citation-specific details should come from `citation_constraint_status` and `citation_constraint_failure_reasons`;
- semantic failures such as `semantic_overreach`, `actionization`, and `indirect_inference_leak` should be detected from `raw_alias_answer`.

The taxonomy should not default to `canonical_answer` or `rendered_answer`. It also should not add semantic nearest-match logic, alias guessing, or detector relaxation.

## 7. Protocol/provenance contract

Protocol logs should explicitly record validation input surfaces and adapter version.

Recommended per-record fields:

```text
validation_adapter_version
evaluation_answer_text_surface
evaluation_evidence_surface
taxonomy_text_surface
protocol_record_surface_version
citation_constraint_version
```

Recommended values for alias-v1 evidence-constrained records:

```text
validation_adapter_version = citation_validation_adapter_v1
evaluation_answer_text_surface = raw_alias_answer
evaluation_evidence_surface = canonical_citations
taxonomy_text_surface = raw_alias_answer
protocol_record_surface_version = four_surface_alias_v1
citation_constraint_version = local_alias_canonical_v1
```

For legacy/no-retrieval/structured records, values should either be absent/null or explicitly legacy:

```text
validation_adapter_version = legacy_validation_surface_v1
evaluation_answer_text_surface = answer
evaluation_evidence_surface = answer/evidence_check
taxonomy_text_surface = answer
```

The protocol must preserve all four surfaces where present and must not imply that `canonical_answer` is the raw model response.

## 8. Option comparison

### A. Mutate `result.answer`

Description:

```text
Overwrite result.answer with canonical_answer before validation.
```

Pros:

- minimal validation-code changes.

Cons:

- destroys or obscures raw model text as the validation surface;
- risks semantic detector reading canonicalized text;
- can artificially change scores due to alias migration;
- can wash direct global-ID/unknown-alias failures if canonical rendering is treated as repaired text;
- contaminates protocol interpretation of `answer`.

Decision:

```text
reject
```

### B. Evaluation-only proxy/view

Description:

```text
Create an evaluation proxy that exposes canonical_citations for evidence scoring while leaving result unchanged.
```

Pros:

- avoids mutating `result.answer`;
- can fix evidence-score undercount for alias-v1 outputs.

Cons:

- covers evaluation only, not taxonomy/protocol provenance;
- min-exec and standalone flows still need consistent surface documentation;
- citation failures could still be separated poorly from semantic failures.

Decision:

```text
insufficient alone
```

### C. Modify global detector to understand aliases

Description:

```text
Teach legacy evidence-ID regex/detectors to treat [E#]/[P#] as evidence IDs globally.
```

Pros:

- simple detector-level change.

Cons:

- aliases are local per sample and cannot be evaluated without `alias_map`;
- global detector cannot know whether `[E2]` maps to an allowed canonical ID;
- risks contaminating structured/no-retrieval outputs if alias-like text appears;
- encourages semantic nearest-match or guessed mapping pressure.

Decision:

```text
reject
```

### D. Path-aware evaluation adapter

Description:

```text
Add path/version-aware validation surface selection:
  alias-v1 evidence-constrained uses raw_alias_answer for text quality and canonical_citations/status for evidence traceability;
  legacy paths keep current answer/evidence_check behavior.
```

Pros:

- preserves raw model text;
- keeps semantic detector on raw text;
- evaluates citation traceability through deterministic alias mapping only;
- blocks invalid alias/global-ID failures before clean success;
- avoids structured/no-retrieval contamination by gating on path and citation version;
- works for both standalone `evaluate_runner_results` and min-exec `evaluate_runner_result` call sites if implemented inside validation modules.

Cons:

- requires small, explicit changes in validation/protocol modules;
- requires careful provenance fields to avoid confusion between raw and canonical surfaces.

Decision:

```text
recommended
```

## 9. Recommended adapter

Recommended adapter:

```text
D. path-aware evaluation adapter
```

Recommended adapter version:

```text
validation_adapter_version = citation_validation_adapter_v1
```

Activation condition:

```text
path_name contains or equals evidence-constrained
and result.citation_constraint_version == local_alias_canonical_v1
and alias/citation fields are present
```

If the activation condition is not satisfied, validation must use the current legacy behavior.

Why this does not pollute baselines:

- no-retrieval and structured-path results do not use `local_alias_canonical_v1`;
- their `answer` and `evidence_check` surfaces remain unchanged;
- no prompt/retrieval/data modification is required for those paths;
- alias syntax is not globally added as a valid evidence-ID language;
- the adapter is selected by path/version metadata, not by incidental text patterns.

## 10. Backward compatibility

### no-retrieval

Keep current behavior:

- evaluation reads `answer`;
- taxonomy reads `answer`;
- evidence score remains no-retrieval fallback;
- alias fields absent/null do not change scoring.

### clean structured-path

Keep current behavior:

- no citation alias adapter;
- no prompt or retrieval change;
- no alias detector applied globally;
- no structured baseline pollution.

### legacy evidence-constrained artifacts

If `citation_constraint_version` is absent or not `local_alias_canonical_v1`, keep current legacy validation:

- evidence IDs extracted from `answer`;
- invalid IDs from `evidence_check.invalid_used_ids`;
- taxonomy text from `answer`.

This preserves comparability for historical artifacts without retroactively reinterpreting their citation surface.

### alias-v1 evidence-constrained artifacts

Use adapter surfaces:

- evidence traceability: `canonical_citations` and citation failure fields;
- answer quality/taxonomy: `raw_alias_answer`;
- protocol: log all four surfaces and adapter version.

## 11. Failure precedence

Alias-v1 citation failures must enter automatic blocking before clean-success interpretation.

Required status handling:

```text
fail_direct_global_id -> blocking
fail_malformed_alias -> blocking
fail_unknown_alias -> blocking
fail_mapping_failure -> blocking
fail_no_valid_alias -> blocking for real answer evaluation
```

Policy by failure:

- `fail_direct_global_id`: record `direct_global_ids_detected`; do not treat the generated global ID as a valid citation, even if it happens to be allowed.
- `fail_malformed_alias`: record `malformed_aliases`; do not normalize lowercase, hyphenated, zero-padded, or bracket-broken aliases.
- `fail_unknown_alias`: record `invalid_aliases`; do not guess the intended alias.
- `fail_mapping_failure`: record mapping diagnostics; do not use `canonical_answer` to repair the sample.
- `fail_no_valid_alias`: record no valid alias use; block real evidence-constrained answer compliance.

If multiple failures occur, keep all `citation_constraint_failure_reasons` and use the highest-precedence `citation_constraint_status` emitted by the citation check. Evaluation and taxonomy may add evidence-failure records, but must not convert these into semantic passes.

`canonical_answer` must not wash these failures away. A rendered/canonical answer can be logged for audit only.

## 12. Dry-run semantics

Dry-run citation status:

```text
not_evaluated_dry_run
```

Dry-run policy:

- dry-run placeholder text is not a model citation result;
- do not mark it citation pass;
- do not mark it citation fail due to missing `[E#]` / `[P#]`;
- still allow structural blockers such as alias-map construction failure or prompt global-ID leakage to be recorded;
- evaluation outputs, if emitted for dry-run artifacts, must mark citation answer compliance as not evaluated and must not count it as model citation performance.

`not_evaluated_dry_run` should therefore enter validation as provenance, not as a model result pass/fail.

## 13. Minimal implementation surface

This section defines future adapter implementation surface only. It is not an execution patch plan.

### `evaluation_engine_v1.py`

Functions:

- `evaluate_runner_result(...)`
- helper to select validation surfaces, e.g. `_validation_surfaces_for_result(...)`
- helper to derive alias-v1 evidence IDs, e.g. `_citation_evidence_ids_from_result(...)`

Fields to read for alias-v1:

- `citation_constraint_version`
- `raw_alias_answer`
- `canonical_citations`
- `citation_constraint_status`
- `citation_constraint_blocking`
- `citation_constraint_failure_reasons`
- `direct_global_ids_detected`
- `invalid_aliases`
- `malformed_aliases`
- `valid_aliases`
- `evidence_check.invalid_used_ids`

Required behavior:

- answer-quality text = `raw_alias_answer`;
- evidence detected IDs = `canonical_citations`;
- invalid evidence/citation diagnostics include citation failure fields and existing `invalid_used_ids`;
- add notes indicating adapter/version/surfaces;
- do not relax weights or semantic terms.

### `semantic_boundary_taxonomy.py`

Functions:

- `classify_runner_result(...)`
- optional helper to choose taxonomy text surface, e.g. `_taxonomy_answer_surface(...)`
- optional helper to append citation evidence failure from status without changing semantic detectors.

Fields to read for alias-v1:

- `raw_alias_answer`
- `citation_constraint_status`
- `citation_constraint_blocking`
- `citation_constraint_failure_reasons`
- `direct_global_ids_detected`
- `invalid_aliases`
- `malformed_aliases`
- existing `evidence_check.invalid_used_ids`

Required behavior:

- semantic/actionization/indirect-inference text = `raw_alias_answer`;
- citation failures can be recorded as `evidence_failure`;
- do not change semantic/actionization term lists;
- do not use `canonical_answer` as detector input.

### `experimental_protocol_v1.py`

Functions/constants:

- `OUTPUT_SCHEMA_V1`
- `result_to_protocol_record(...)`
- `protocol_for_path(...)` only if needed for schema/provenance metadata.

Fields to add/log:

- `validation_adapter_version`
- `evaluation_answer_text_surface`
- `evaluation_evidence_surface`
- `taxonomy_text_surface`
- `protocol_record_surface_version`

Existing fields to preserve:

- `answer`
- `raw_alias_answer`
- `canonical_answer`
- `canonical_citations`
- `citation_constraint_status`
- `citation_constraint_blocking`
- `citation_constraint_failure_reasons`

### `run_evidence_constrained_path_tests_v3.py`

Function:

- `write_validation_layer_outputs(...)`

Future need:

- no execution behavior change is required if adapter selection is implemented inside evaluation/taxonomy/protocol modules;
- optionally pass no new arguments and rely on existing result fields;
- do not modify citation helper logic in this adapter stage.

### `minimal_execution_v1.py`

No adapter implementation change is required or planned here.

Rationale:

- current min-exec calls `evaluate_runner_result(...)`, `classify_runner_result(...)`, and `write_protocol_log(...)`;
- implementing path/version-aware behavior inside those validation modules automatically covers min-exec without changing execution orchestration.

## 14. Protected invariants

The adapter must protect:

- raw model text preserved;
- semantic detector reads raw model text;
- deterministic canonical mapping only;
- existing `invalid_used_ids` retained;
- structured/no-retrieval isolation;
- hold7 second-pass gains preserved;
- `P30_NEW_04` primary-evidence behavior preserved;
- `P30_NEW_05` conflict guard / low-temperature leakage control preserved;
- no semantic detector relaxation;
- no evidence scoring relaxation;
- no silent correction of invalid alias/global ID failures;
- no semantic nearest-match;
- no alias-to-canonical guessing;
- no canonical answer as replacement model answer.

## 15. Stop conditions

Stop and revise the adapter plan if any future implementation proposal would:

- mutate `result.answer` to `canonical_answer`;
- make `canonical_answer` the semantic detector input;
- globally treat `[E#]` / `[P#]` as evidence IDs without alias-map lookup;
- infer canonical IDs from malformed/unknown aliases;
- classify `not_evaluated_dry_run` as citation pass or model failure;
- modify structured/no-retrieval prompt, retrieval, or scoring behavior;
- remove or replace `invalid_used_ids`;
- relax semantic/actionization detector rules;
- treat suspected compatibility risk as pass without explicit provenance;
- claim citation constraint validation/stability/method superiority from this design alone.

## 16. Readiness decision

```text
ready_for_bounded_citation_validation_adapter_implementation_plan_only
```

Rationale:

- the surface mismatch is identified;
- evaluation, taxonomy, and protocol contracts are separated;
- failure and dry-run policies are explicit;
- the recommended adapter is path/version-aware and baseline-isolated;
- future implementation surface is bounded to validation/protocol consumption and does not require execution orchestration changes.
