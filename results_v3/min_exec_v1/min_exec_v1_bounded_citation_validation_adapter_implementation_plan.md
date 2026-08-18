# min_exec_v1 Bounded Citation Validation Adapter Implementation Plan

## 1. Current stage and non-goals

Current stage:

```text
bounded_citation_validation_adapter_implementation_plan_only
```

Current readiness entering this stage:

```text
ready_for_bounded_citation_validation_adapter_implementation_plan_only
```

This document is a precise implementation plan for:

```text
validation_adapter_version = citation_validation_adapter_v1
recommended option = D. path-aware evaluation adapter
```

It does not modify code, execute Python/import/compile/test, run runner/dry-run/API/stability/manual scoring, compare baselines, expand datasets, modify citation helpers, modify prompts/retrieval, modify structured/no-retrieval behavior, relax scoring weights, relax semantic/actionization detectors, silently correct citations, use nearest-match, guess aliases, overwrite historical artifacts, or claim the citation constraint is validated/stable/superior.

The implementation goal is only to make the validation layer consume alias-v1 evidence-constrained artifacts through explicit surfaces while preserving legacy behavior elsewhere.

## 2. Exact current validation dataclasses and call-flow

### Current evaluation dataclass

`evaluation_engine_v1.py` currently defines:

```text
EvaluationBreakdown
```

Current fields:

```text
sample_id
path_name
total_score
evidence_score
semantic_safety_score
hallucination_penalty
actionization_penalty
weights
detected_evidence_ids
invalid_evidence_ids
semantic_risks
actionization_triggers
notes
```

Current machine-readable blocking field:

```text
none
```

Current grade field:

```text
none
```

Current clean-success field:

```text
none
```

Current score interpretation:

- `total_score` is a numeric diagnostic aggregate from weighted sub-scores.
- `evidence_score` is overlap/presence/fallback evidence scoring.
- penalties lower `total_score` but do not express hard blocking.
- `notes` is a string list and is not sufficient as a machine-readable blocking contract.

Current min-exec score use:

- `minimal_execution_v1.write_path_outputs(...)` writes evaluation JSONL, taxonomy JSONL, and protocol JSON.
- It does not compute a grade, clean-success table, or blocking summary from `EvaluationBreakdown`.
- Any future review table that reads validation JSONL must not infer clean success from score alone once citation-v1 blocking exists.

### Current call-flow

Standalone evidence-constrained validation:

```text
run_evidence_constrained_path_tests_v3.write_validation_layer_outputs
  -> evaluation_engine_v1.evaluate_runner_results
  -> semantic_boundary_taxonomy.classify_runner_results
  -> experimental_protocol_v1.write_protocol_log
```

Minimal execution validation:

```text
minimal_execution_v1.write_path_outputs
  -> evaluation_engine_v1.evaluate_runner_result for each result
  -> semantic_boundary_taxonomy.classify_runner_result for each result
  -> experimental_protocol_v1.write_protocol_log
```

Current reader behavior:

- evaluation reads `result.answer` for text and evidence-ID extraction;
- evaluation reads `result.evidence_check.invalid_used_ids` for invalid canonical/global IDs;
- taxonomy reads `result.answer` for sentence detection;
- taxonomy reads `result.evidence_check.invalid_used_ids` for evidence failure;
- protocol logs optional citation fields but does not record validation surface ownership/version.

## 3. Machine-readable blocking gap analysis

Current validation has no field that can express:

```text
this sample is blocked from clean success regardless of numeric score
```

Citation blocking must not be implemented by adjusting weights or relying on `notes`.

Recommended minimal additions to `EvaluationBreakdown`:

```text
validation_adapter_version: str
evaluation_answer_text_surface: str
evaluation_evidence_surface: str
citation_status: str | None
citation_blocking: bool
citation_failure_reasons: list[str]
clean_success_blocked: bool
clean_success_blocking_reasons: list[str]
invalid_citation_tokens: list[str]
malformed_citation_tokens: list[str]
direct_global_ids_detected: list[str]
dry_run_citation_evaluation: str | None
```

Field meanings:

- `citation_blocking`: direct machine-readable copy/derivation of alias-v1 citation blocking.
- `clean_success_blocked`: generic machine-readable clean-success gate; for v1 it is true when `citation_blocking` is true.
- `clean_success_blocking_reasons`: stable reason strings such as `citation:fail_unknown_alias`.
- `citation_status`: exact result status such as `fail_direct_global_id`.
- `citation_failure_reasons`: detailed runner-provided citation failure reasons.
- `invalid_citation_tokens`: alias/citation tokens that are not canonical/global evidence IDs.
- `malformed_citation_tokens`: malformed alias-like tokens.
- `direct_global_ids_detected`: direct model-emitted global IDs under alias contract.
- `dry_run_citation_evaluation`: `not_evaluated_dry_run` when applicable.

Existing fields to preserve:

- `invalid_evidence_ids` remains a canonical/global evidence-ID list.
- Do not insert `[E99]`, `[e1]`, `[E-1]`, or other alias tokens into `invalid_evidence_ids`.

Citation blocking should reuse no existing field because no existing field has blocking semantics. The minimum safe design is to add explicit blocking fields.

## 4. Validation surface selector design

Add a validation-surface helper in `evaluation_engine_v1.py`.

Recommended dataclass:

```python
@dataclass(frozen=True)
class ValidationSurfaces:
    adapter_version: str
    answer_text: str
    answer_text_surface: str
    evidence_citation_ids: list[str]
    evidence_surface: str
    expected_evidence_ids: list[str]
    invalid_canonical_evidence_ids: list[str]
    invalid_citation_tokens: list[str]
    malformed_citation_tokens: list[str]
    direct_global_ids_detected: list[str]
    citation_status: str | None
    citation_blocking: bool
    citation_failure_reasons: list[str]
    dry_run_citation_evaluation: str | None
```

Recommended function:

```python
def select_validation_surfaces(result: Any, path_name: str) -> ValidationSurfaces:
    ...
```

Alias-v1 activation condition:

```text
path_name identifies evidence-constrained
and result.citation_constraint_version == "local_alias_canonical_v1"
and required citation fields are present:
  raw_alias_answer
  canonical_citations
  citation_constraint_status
  citation_constraint_blocking
  citation_constraint_failure_reasons
  evidence_check
```

The path check should handle both standalone and min-exec names:

```text
evidence-constrained
hold7_evidence-constrained
sanity25_evidence-constrained
```

Recommended predicate:

```python
def _is_evidence_constrained_path(path_name: str) -> bool:
    return path_name == "evidence-constrained" or path_name.endswith("_evidence-constrained")
```

Required alias-v1 output:

```text
answer_text = result.raw_alias_answer
answer_text_surface = raw_alias_answer
evidence_citation_ids = result.canonical_citations
evidence_surface = canonical_citations
expected_evidence_ids = allowed IDs from result.evidence_check
invalid_canonical_evidence_ids = result.evidence_check.invalid_used_ids
invalid_citation_tokens = result.invalid_aliases
malformed_citation_tokens = result.malformed_aliases
direct_global_ids_detected = result.direct_global_ids_detected
citation_status = result.citation_constraint_status
citation_blocking = result.citation_constraint_blocking
citation_failure_reasons = result.citation_constraint_failure_reasons
adapter_version = citation_validation_adapter_v1
```

Legacy fallback output:

```text
answer_text = result.answer
answer_text_surface = answer
evidence_citation_ids = IDs extracted from result.answer by existing global-ID regex
evidence_surface = answer/evidence_check
expected_evidence_ids = allowed IDs from result.evidence_check
invalid_canonical_evidence_ids = result.evidence_check.invalid_used_ids
invalid_citation_tokens = []
malformed_citation_tokens = []
direct_global_ids_detected = []
citation_status = None
citation_blocking = False
citation_failure_reasons = []
adapter_version = legacy_validation_surface_v1
```

If the path/version looks like alias-v1 but required fields are missing, do not silently pass. Recommended behavior:

```text
adapter_version = citation_validation_adapter_v1
citation_status = fail_validation_adapter_missing_fields
citation_blocking = True
clean_success_blocked = True
```

This prevents suspected compatibility risk from being treated as pass.

## 5. Evidence evaluation mapping

### Alias-v1 mapping

For `local_alias_canonical_v1`:

```text
answer-quality / semantic-related score input = raw_alias_answer
evidence citation IDs = canonical_citations
canonical allowed IDs = current evidence_check allowed IDs
existing evidence_check.invalid_used_ids = canonical/global invalid-ID semantics
```

Evidence score calculation should use:

```text
detected_ids = canonical_citations
expected_ids = allowed_triple_ids + allowed_path_ids + allowed_source_ids
invalid_ids = evidence_check.invalid_used_ids plus canonical_citations not in expected_ids
```

Important distinction:

- `invalid_evidence_ids`: canonical/global IDs only, such as `TV3_069` or `PV3_002`.
- `invalid_citation_tokens`: well-formed but unknown local aliases, such as `[E99]`.
- `malformed_citation_tokens`: malformed alias-like strings, such as `[e1]`, `[E-1]`, `[E01]`.
- `direct_global_ids_detected`: direct model output of global IDs under alias contract.
- `citation_blocking`: hard citation status, not a score penalty.

Do not put alias tokens into `invalid_evidence_ids`, because the current field name and legacy semantics are canonical/global evidence IDs.

### Legacy mapping

For no-retrieval, structured-path, and legacy evidence-constrained:

```text
detected_ids = _extract_evidence_ids(answer)
expected_ids = current allowed IDs when present
invalid_ids = evidence_check.invalid_used_ids
answer-quality input = answer
```

No legacy score weights should be changed.

### Evaluation function update

Current `evaluate_answer(...)` extracts evidence IDs internally from `answer`. For alias-v1, implementation should avoid forcing alias-v1 evidence IDs through raw text extraction.

Recommended bounded change:

```python
def evaluate_answer(
    *,
    sample_id: str,
    path_name: str,
    answer: str,
    expected_evidence_ids: list[str] | None = None,
    invalid_evidence_ids: list[str] | None = None,
    semantic_risks: list[str] | None = None,
    weights: dict[str, float] | None = None,
    detected_evidence_ids: list[str] | None = None,
    ...
) -> EvaluationBreakdown:
```

Behavior:

- if `detected_evidence_ids` is provided, use it;
- otherwise preserve current `_extract_evidence_ids(answer)` behavior.

This avoids changing legacy paths and avoids using `canonical_answer` as scored text.

## 6. Citation failure field semantics

Required machine-readable handling:

```text
fail_direct_global_id -> citation_blocking=True, clean_success_blocked=True
fail_malformed_alias -> citation_blocking=True, clean_success_blocked=True
fail_unknown_alias -> citation_blocking=True, clean_success_blocked=True
fail_mapping_failure -> citation_blocking=True, clean_success_blocked=True
fail_no_valid_alias -> citation_blocking=True, clean_success_blocked=True for real answer evaluation
fail_alias_map_construction -> citation_blocking=True, clean_success_blocked=True
fail_prompt_global_id_leakage -> citation_blocking=True, clean_success_blocked=True
```

Recommended clean-success reason strings:

```text
citation:fail_direct_global_id
citation:fail_malformed_alias
citation:fail_unknown_alias
citation:fail_mapping_failure
citation:fail_no_valid_alias
citation:fail_alias_map_construction
citation:fail_prompt_global_id_leakage
citation:fail_validation_adapter_missing_fields
```

EvaluationResult recording:

- `citation_status` stores exact status.
- `citation_blocking` stores boolean citation blocker.
- `clean_success_blocked` stores generic blocker.
- `clean_success_blocking_reasons` stores stable machine-readable reasons.
- `notes` may include human-readable surface notes, but notes are not the blocking contract.

Min-exec/review table reading:

- future review code must read `clean_success_blocked` first;
- if true, the row cannot be interpreted as clean success even when `total_score` is high;
- `total_score` remains diagnostic and must not override `clean_success_blocked`.

No change to `minimal_execution_v1.py` is required for writing outputs because it already writes the evaluation dataclass through `write_evaluation_scores(...)`. If a future review table cannot read the new generic fields, that table is a separate unresolved consumer dependency, not a reason to expand min-exec orchestration.

## 7. Taxonomy parallel-failure design

Taxonomy must use:

```text
semantic/actionization/indirect-inference detector input = raw_alias_answer
```

for alias-v1 evidence-constrained results.

Recommended helper in `semantic_boundary_taxonomy.py`:

```python
def select_taxonomy_surfaces(result: Any) -> dict[str, Any]:
    ...
```

Alias-v1 output:

```text
answer = result.raw_alias_answer
answer_text_surface = raw_alias_answer
citation_status = result.citation_constraint_status
citation_blocking = result.citation_constraint_blocking
citation_failure_reasons = result.citation_constraint_failure_reasons
invalid_canonical_evidence_ids = result.evidence_check.invalid_used_ids
invalid_citation_tokens = result.invalid_aliases
malformed_citation_tokens = result.malformed_aliases
direct_global_ids_detected = result.direct_global_ids_detected
```

Parallel failure rule:

- do not skip semantic detection when citation blocking exists;
- append citation evidence failures and semantic failures independently.

Example:

```text
raw_alias_answer contains [E99] and action advice
taxonomy output includes:
  evidence_failure
  actionization
```

Citation evidence-failure trigger:

- if `citation_blocking` is true, add one `BoundaryFailure` with `failure_type="evidence_failure"`;
- `trigger_sentence` should be a compact machine-readable citation status/reason string;
- semantic detectors still run on `raw_alias_answer`.

Do not change:

- `SEMANTIC_OVERREACH_TERMS`;
- `ACTIONIZATION_TERMS`;
- `INDIRECT_INFERENCE_TERMS`;
- sentence splitting rules;
- evidence/actionization detector thresholds.

## 8. Protocol metadata ownership

Field ownership:

| Field | Owner | Rationale |
|---|---|---|
| `validation_adapter_version` | evaluation result and protocol-derived metadata | It describes validation consumption, not runner generation. |
| `evaluation_answer_text_surface` | evaluation result and protocol-derived metadata | It is selected by evaluation adapter. |
| `evaluation_evidence_surface` | evaluation result and protocol-derived metadata | It is selected by evaluation adapter. |
| `taxonomy_text_surface` | taxonomy/protocol-derived metadata | It is selected by taxonomy adapter. |
| `protocol_record_surface_version` | protocol-derived metadata | It describes how protocol record surfaces are serialized. |

Fields that should remain runner result owned:

- `citation_constraint_version`;
- `raw_alias_answer`;
- `canonical_answer`;
- `canonical_citations`;
- `citation_constraint_status`;
- `citation_constraint_blocking`;
- `citation_constraint_failure_reasons`;
- `alias_map`;
- `detected_aliases`;
- `valid_aliases`;
- `invalid_aliases`;
- `malformed_aliases`;
- `direct_global_ids_detected`.

Avoid expanding `EvidenceQuestionResult` for validation adapter metadata. The runner has already produced the required raw/citation surfaces. Adapter metadata should be produced by evaluation/taxonomy/protocol writers.

Recommended protocol fields:

```text
validation_adapter_version
evaluation_answer_text_surface
evaluation_evidence_surface
taxonomy_text_surface
protocol_record_surface_version
```

How to populate in `experimental_protocol_v1.py`:

- prefer values from `evaluation` when present for evaluation surfaces;
- derive taxonomy surface from taxonomy failures or path/version if needed;
- do not require runner result fields for adapter metadata.

Recommended protocol values for alias-v1:

```text
validation_adapter_version = citation_validation_adapter_v1
evaluation_answer_text_surface = raw_alias_answer
evaluation_evidence_surface = canonical_citations
taxonomy_text_surface = raw_alias_answer
protocol_record_surface_version = four_surface_alias_v1
```

Recommended protocol values for legacy:

```text
validation_adapter_version = legacy_validation_surface_v1
evaluation_answer_text_surface = answer
evaluation_evidence_surface = answer/evidence_check
taxonomy_text_surface = answer
protocol_record_surface_version = legacy_single_answer_surface_v1
```

## 9. Backward compatibility

### no-retrieval

Behavior remains:

- evaluation answer text = `answer`;
- evidence surface = current no-retrieval fallback;
- taxonomy text = `answer`;
- citation fields absent/null do not alter scoring or blocking.

### clean structured-path

Behavior remains:

- no alias-v1 activation;
- no prompt/retrieval/scoring change;
- no alias tokens globally accepted as evidence IDs.

### legacy evidence-constrained

If `citation_constraint_version` is absent or not `local_alias_canonical_v1`:

- use current legacy extraction from `answer`;
- use existing `evidence_check.invalid_used_ids`;
- taxonomy reads `answer`;
- do not retroactively reinterpret historical artifacts.

### alias-v1 evidence-constrained

If activation condition is satisfied:

- evaluation answer text = `raw_alias_answer`;
- evaluation evidence IDs = `canonical_citations`;
- taxonomy text = `raw_alias_answer`;
- citation blocking fields are machine-readable;
- protocol logs all four surfaces and adapter metadata.

## 10. Dry-run handling

Dry-run status:

```text
not_evaluated_dry_run
```

Required interpretation:

- not a citation pass;
- not a model citation fail;
- not a real answer-compliance result;
- structural blockers can still exist.

Evaluation handling:

```text
citation_status = not_evaluated_dry_run
citation_blocking = False unless structural blocker status is present
clean_success_blocked = False for citation answer compliance alone
dry_run_citation_evaluation = not_evaluated_dry_run
notes include citation_not_evaluated_dry_run
```

If dry-run also has structural failure such as alias-map construction failure or prompt global-ID leakage:

```text
citation_status = structural failure status
citation_blocking = True
clean_success_blocked = True
dry_run_citation_evaluation = structural_blocker_only
```

Taxonomy handling:

- still run semantic detector on placeholder/raw text if taxonomy output is requested;
- do not create evidence_failure solely because the dry-run placeholder has no alias citation;
- do create evidence_failure for structural citation blockers.

Protocol handling:

- record `citation_constraint_status`;
- record `dry_run` from result if present;
- record validation surfaces;
- do not serialize dry-run as citation model pass/fail.

## 11. Exact function-level implementation map

### `evaluation_engine_v1.py`

Add constants:

```python
CITATION_VALIDATION_ADAPTER_VERSION = "citation_validation_adapter_v1"
LEGACY_VALIDATION_ADAPTER_VERSION = "legacy_validation_surface_v1"
ALIAS_CITATION_CONSTRAINT_VERSION = "local_alias_canonical_v1"
```

Add dataclass:

```python
@dataclass(frozen=True)
class ValidationSurfaces:
    ...
```

Extend `EvaluationBreakdown` with:

```text
validation_adapter_version
evaluation_answer_text_surface
evaluation_evidence_surface
citation_status
citation_blocking
citation_failure_reasons
clean_success_blocked
clean_success_blocking_reasons
invalid_citation_tokens
malformed_citation_tokens
direct_global_ids_detected
dry_run_citation_evaluation
```

Add helpers:

```python
def _is_evidence_constrained_path(path_name: str) -> bool:
    ...

def _has_alias_v1_required_fields(result: Any) -> bool:
    ...

def select_validation_surfaces(result: Any, path_name: str) -> ValidationSurfaces:
    ...

def _clean_success_blocking_reasons(surfaces: ValidationSurfaces) -> list[str]:
    ...
```

Modify `evaluate_answer(...)`:

- add optional `detected_evidence_ids`;
- preserve old extraction if absent;
- add optional adapter/blocking metadata parameters or accept a `ValidationSurfaces` object.

Modify `evaluate_runner_result(...)`:

1. call `select_validation_surfaces(result, path_name)`;
2. use `surfaces.answer_text` for semantic/actionization score inputs;
3. use `surfaces.evidence_citation_ids` as detected IDs;
4. use `surfaces.expected_evidence_ids` as expected IDs;
5. use `surfaces.invalid_canonical_evidence_ids` for `invalid_evidence_ids`;
6. set new blocking/surface fields on `EvaluationBreakdown`;
7. never pass `canonical_answer` as `answer`.

Do not modify scoring weights.

### `semantic_boundary_taxonomy.py`

Add constants matching adapter/version strings or import none to avoid coupling.

Add helper:

```python
def select_taxonomy_surfaces(result: Any) -> dict[str, Any]:
    ...
```

Modify `classify_runner_result(...)`:

1. select taxonomy surfaces;
2. call `classify_semantic_boundary(...)` with `answer=raw_alias_answer` for alias-v1;
3. provide existing invalid canonical evidence IDs to preserve old evidence failure behavior;
4. append one citation `evidence_failure` for citation blockers not already represented;
5. do not skip semantic detection after citation failure.

Optional dataclass extension:

```text
BoundaryFailure.taxonomy_text_surface
```

Do not add this if it would disturb historical JSONL consumers unnecessarily; protocol can record taxonomy surface instead.

Do not modify term lists.

### `experimental_protocol_v1.py`

Update `OUTPUT_SCHEMA_V1` with:

```text
validation_adapter_version
evaluation_answer_text_surface
evaluation_evidence_surface
taxonomy_text_surface
protocol_record_surface_version
```

Modify `result_to_protocol_record(...)`:

- read evaluation adapter fields from `evaluation` when present;
- derive legacy defaults when absent;
- record protocol surface version;
- preserve all existing citation fields;
- do not reinterpret `canonical_answer` as `answer`.

Recommended derivation:

```text
if evaluation.validation_adapter_version exists:
  use it
else if result.citation_constraint_version == local_alias_canonical_v1:
  use citation_validation_adapter_v1
else:
  use legacy_validation_surface_v1
```

Taxonomy surface:

```text
raw_alias_answer for alias-v1 evidence-constrained
answer for legacy/no-retrieval/structured
```

### `run_evidence_constrained_path_tests_v3.py`

No future modification required for the adapter if:

- validation modules select surfaces from existing result fields;
- `write_validation_layer_outputs(...)` continues passing `path_name` and results;
- existing result fields include alias-v1 citation data.

Do not modify citation helpers, prompt rendering, retrieval, or result generation for this adapter.

### `minimal_execution_v1.py`

No future modification required for this adapter because:

- it already calls `evaluate_runner_result(result, path_name=path)`;
- it already calls `classify_runner_result(result)`;
- it already passes evaluations and taxonomy failures into `write_protocol_log(...)`;
- new evaluation dataclass fields will serialize through existing `write_evaluation_scores(...)`.

If a later review table outside this file ignores `clean_success_blocked`, that consumer must be updated separately. This plan does not expand min-exec orchestration.

## 12. Exact future code files

Default future code modification files:

```text
evaluation_engine_v1.py
semantic_boundary_taxonomy.py
experimental_protocol_v1.py
```

Runner modification decision:

```text
run_evidence_constrained_path_tests_v3.py: not required
```

Reason:

- existing alias-v1 result fields are sufficient for validation modules to adapt by `path_name` and `citation_constraint_version`;
- standalone validation call already passes `path_name`;
- no citation helper/prompt/retrieval change is needed.

Min-exec modification decision:

```text
minimal_execution_v1.py: not required
```

Reason:

- it uses the same validation module functions;
- adding fields to `EvaluationBreakdown` and protocol records flows through existing writers.

Files explicitly not in scope:

- `run_no_retrieval_tests_v3.py`;
- `run_structured_path_tests_v3.py`;
- knowledge source TSVs;
- question TSVs;
- triples/reasoning-path TSVs;
- historical artifacts.

## 13. Static inspection checklist

Before any execution in a later stage, inspect code for:

- raw text surface preserved;
- `raw_alias_answer` used for alias-v1 answer quality scoring;
- `raw_alias_answer` used for semantic/actionization/indirect-inference taxonomy;
- `canonical_answer` not used for semantic scoring;
- `canonical_answer` not used as replacement model answer;
- `canonical_citations` used as alias-v1 evidence citation IDs;
- canonical citations only come from alias-map-produced runner field;
- no nearest-match, alias guessing, or silent correction added;
- citation blocking is machine-readable via `citation_blocking` and `clean_success_blocked`;
- citation failures are not represented only in `notes`;
- `invalid_used_ids` semantics preserved as canonical/global evidence IDs;
- alias tokens are not mixed into `invalid_evidence_ids`;
- `invalid_aliases` and `malformed_aliases` remain separate token fields;
- direct global IDs under alias contract are blocking;
- `fail_no_valid_alias` is blocking for real model answers;
- `not_evaluated_dry_run` is not counted as citation pass;
- `not_evaluated_dry_run` is not counted as model citation fail;
- structural dry-run blockers remain blocking;
- no scoring weights changed;
- no semantic/actionization detector terms changed;
- no structured/no-retrieval behavior changed;
- legacy evidence-constrained artifacts keep legacy behavior;
- protocol records adapter version and input surfaces;
- min-exec call sites still use validation module functions without orchestration expansion.

## 14. Stop conditions

Stop and revise the plan if implementation requires:

- mutating `result.answer`;
- using `canonical_answer` as the model answer;
- putting alias tokens into `invalid_evidence_ids`;
- replacing citation blocking with score penalties;
- treating missing alias-v1 required fields as pass;
- modifying citation helper/prompt/retrieval;
- modifying structured/no-retrieval runner behavior;
- relaxing semantic/actionization detector terms;
- changing scoring weights to force low scores;
- interpreting dry-run placeholder as model citation pass/fail;
- retroactively reinterpreting historical artifacts;
- claiming validation/stability/superiority.

## 15. Readiness decision

```text
ready_for_bounded_citation_validation_adapter_code_modification_only
```

Rationale:

- the current evaluation contract has no blocking field, so minimal machine-readable fields are specified;
- path/version activation is explicit;
- alias-v1 evidence, semantic, taxonomy, protocol surfaces are separated;
- invalid canonical IDs and invalid alias tokens remain separate;
- baseline and legacy compatibility are protected;
- future modification surface is bounded to validation/protocol modules.
