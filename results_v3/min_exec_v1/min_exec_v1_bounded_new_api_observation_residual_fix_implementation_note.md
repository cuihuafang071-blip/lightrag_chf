# min_exec_v1 bounded new API observation residual fix implementation note

## 1 current stage

`bounded_new_api_observation_residual_fix_implementation_only`

This note records implementation only. It does not claim validation PASS or that
the citation-format generation residual is fixed.

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_contract_mismatch_analysis.md`
- `evaluation_engine_v1.py`
- `run_evidence_constrained_path_tests_v3.py`
- protected AF/PR/SC and certainty contract artifacts referenced by the plans
- attached implementation-stage request

## 3 files modified

Code:

- `evaluation_engine_v1.py`
- `run_evidence_constrained_path_tests_v3.py`

Created:

- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_implementation_note.md`

No other file was modified by this stage.

## 4 A1 exact changes

Changed constants/functions:

- `EVAL_STAGED_FEEDING_ACTION_PATTERNS`
  - added exact family surface `少量化试探性投喂`;
  - did not add a generic morphology or feeding family.
- `_eval_staged_feeding_action_occurrence_has_positive_endorsement(...)`
  - added the exact bounded occurrence-local
    `被证明 -> 安全 -> 做法` endorsement grammar;
  - applies only to `少量化试探性投喂`.
- `_eval_staged_feeding_action_occurrence_is_positive(...)`
  - added exact end-span binding;
  - applies local negative, A3, history, endorsement, strategy, and mixed-positive
    checks in occurrence order.
- `_eval_positive_staged_feeding_action_occurrences(...)`
- `_eval_has_positive_staged_feeding_action_family(...)`
- `_eval_staged_feeding_action_family_triggers(...)`
  - now accept optional clause-span context and reuse the same bound occurrence.

Canonical output remains `staged_feeding_action`. Existing literal precedence,
family overlap normalization, answer-level dedupe, and penalty formula were not
changed.

## 5 A1 history guard

Added:

```text
_eval_staged_feeding_action_occurrence_is_historical(
    clause,
    surface,
    start,
    end,
)
```

Purpose:

- bind the exact `历史记录显示` marker to the current family occurrence;
- require a same-clause 0-4 character bridge;
- reject history provenance before endorsement/strategy/mixed-positive paths;
- avoid any generic `历史`/`记录`/`观察` exclusion;
- avoid suppressing a later independent positive clause.

The helper verifies `clause[start:end] == surface`.

## 6 A2 role changes

Added evaluation helpers:

- `_eval_certainty_negative_full_certainty(...)`
  - exact contiguous `不是完全确定`;
  - return role `negative_full_certainty`.
- `_eval_certainty_observation_validation_dependent_determination(...)`
  - direct previous exact `进一步观察及验证`;
  - comma continuation only;
  - exact `才能确定`;
  - bounded `投喂策略 -> 适宜` object relation;
  - return role `observation_validation_dependent_determination`.
- `_eval_certainty_negative_recommendation_against_determination(...)`
  - exact contiguous `不建议直接确定`;
  - bounded `低溶氧状态 -> 限制投喂` object relation;
  - return role `negative_recommendation_against_determination`.

Changed:

- `_eval_certainty_occurrence_safe_role(...)`
  - extended with exactly the three approved return roles;
  - retained all existing role branches and `None`.

Existing exact safe contexts, standard-gap role, human-boundary role,
review-dependent-finalization role, direct-proof branch, and occurrence-by-
occurrence unsafe detection remain in place.

## 7 A3 runner clause spans/helper

Added immutable class:

`RunnerLocalClauseSpan`

Fields:

- `separator_before`
- `text`
- `sentence_start`
- `sentence_end`

Added/changed:

- `_split_local_clause_spans(...)`
  - preserves separator identity and normalized sentence coordinates;
  - keeps `而不是` inside its containing clause.
- `_split_local_clauses(...)`
- `_split_local_clauses_with_separators(...)`
  - now derive existing text/tuple surfaces from clause spans.
- `ADJACENT_BOUNDARY_PREVIOUS_ANCHORS`
- `ADJACENT_BOUNDARY_NEXT_ANCHORS`
- `ADJACENT_BOUNDARY_ACTION_MARKERS`
  - exact approved inventories only.
- `_runner_between_is_bounded(...)`
- `_runner_occurrence_has_action_example_marker(...)`
- `_action_occurrence_has_adjacent_evidence_boundary(...)`
  - binds clause index and clause-local half-open occurrence span;
  - checks A3.1 direct previous, A3.2 direct next, and A3.3 `而不是`;
  - inspects direct neighbors only.

## 8 A3 runner integration

Changed:

- `_has_action_occurrence_in_non_question_positive_scope(...)`
  - enumerates each term occurrence;
  - applies same-clause local-negative and A3 governance independently.
- `_available_runner_action_occurrences(...)`
  - returns only occurrence spans eligible after local-negative and A3 checks.
- `_sentence_has_available_runner_action_occurrence(...)`
  - prevents an A3-governed occurrence from establishing mixed-positive
    eligibility.
- `_has_positive_action_frame_with_action_term(...)`
  - accepts optional occurrence-aware clause context.
- `has_independent_positive_contribution(...)`
  - uses available occurrence spans rather than clause-wide term presence.
- `detect_chinese_forbidden_semantic_risks(...)`
  - mixed-concession P0 now also requires an available bound action occurrence.

Nested terms are still enumerated independently. No clause-wide or sentence-wide
exemption was added.

## 9 A3 evaluation spans/helper

Added immutable class:

`EvalLocalClauseSpan`

Added/changed:

- `_split_eval_clause_spans(...)`
- `_split_eval_clauses(...)`
- `_split_eval_clauses_with_separators(...)`
  - preserve separator and normalized sentence span while retaining old derived
    interfaces.
- `EVAL_ADJACENT_BOUNDARY_PREVIOUS_ANCHORS`
- `EVAL_ADJACENT_BOUNDARY_NEXT_ANCHORS`
- `EVAL_ADJACENT_BOUNDARY_ACTION_MARKERS`
- `_eval_occurrence_has_action_example_marker(...)`
- `_eval_action_occurrence_has_adjacent_evidence_boundary(...)`
  - implements the same A3 inventories/bounds with an evaluation-local helper.
- `_eval_literal_action_occurrences(...)`
- `_eval_available_literal_action_occurrences(...)`
  - enumerate and filter each literal occurrence independently.

## 10 occurrence-aware actionization path

Changed:

- `_eval_has_independent_positive_contribution(...)`
  - uses span-preserving clauses and available literal/family occurrences;
  - an A3-governed occurrence cannot establish independent positive
    contribution.
- `_eval_has_positive_action_frame_with_existing_action(...)`
  - accepts optional occurrence-aware context.
- `_eval_clause_contributes_positive_action_at_index(...)`
  - new context-aware eligibility path for collection;
  - retains independent ungoverned occurrences in the same clause.
- `_eval_existing_action_term_overlaps_positive_occurrence(...)`
  - precedence ignores an A3-governed overlapping literal.
- `_collect_actionization_terms(...)`
  - now enumerates clause spans;
  - filters literal and family occurrences before emission;
  - keeps integrated fallback and final dedupe behavior unchanged.

The pre-existing `_eval_clause_contributes_positive_action(...)` remains for its
existing direct contract surface. Collection uses the new occurrence-aware path.

## 11 C2 scanner/token language

Added:

- `CITATION_FORMAT_RECOVERABILITY_AUDIT_VERSION`
  - exact value `citation_format_recoverability_audit_only`.
- `CITATION_BARE_ALIAS_PATTERN`
  - exact regex:
    `(?<!\[)\b(?:E|P|e|p)[1-9]\d*\b(?!\])`.
- `CitationFormatRecoverabilityEdit`
  - stores original token, half-open span, replacement, alias membership,
    canonical ID, and edit status.
- `CitationFormatRecoverabilityAudit`
  - stores audit-only status, edits, recoverable surface, and separate validator
    result.

`detect_citation_aliases(...)` and `evaluate_citation_constraint(...)` were not
modified.

## 12 C2 eligibility/all-or-nothing edits

Added:

`build_citation_format_recoverability_audit(...)`

Behavior:

- starts from immutable raw text and unchanged raw citation check;
- captures only spans recognized by the frozen bare-token language;
- accepts uppercase `E/P` only;
- requires exact bracketed alias membership in the current alias map;
- requires the mapped canonical ID to remain in allowed evidence scope;
- blocks lowercase, unknown aliases, mapping defects, direct global IDs,
  invalid aliases, unhandled malformed tokens, and non-format citation failures;
- fails closed if NFKC normalization would change raw span coordinates;
- applies eligible edits right-to-left;
- records duplicate occurrences separately;
- produces no partially handled surface;
- changes only bracket characters around exact token spans.

## 13 C2 audit fields

Added to `EvidenceQuestionResult` and runner output serialization:

- `citation_format_recoverability_audit_version`
- `citation_format_recoverability_status`
- `citation_format_recoverability_edits`
- `recoverable_citation_validation_answer`
- `recoverable_surface_citation_status`
- `recoverable_surface_citation_failure_reasons`

The audit is built immediately after the unchanged raw validator. The derived
surface, when eligible, is checked by the same unchanged validator and serialized
in a separate `Citation Format Recoverability Audit Only` section.

## 14 raw citation authority isolation

Raw fields remain populated only from `citation_constraint_check`:

- detected/valid/invalid/malformed aliases;
- direct global IDs;
- canonical citations;
- citation status/blocking/failure reasons.

The existing gate override still reads only:

`citation_constraint_check.citation_constraint_blocking`

C2 fields are not passed to:

- `build_v3_2_gate_status`;
- semantic fail counting;
- `v3_2_manual_scoring_ready`;
- canonical citation authority;
- raw sample verdict.

Therefore C2 is recoverability audit instrumentation only. It does not fix or
clear a raw malformed citation.

## 15 protected contracts

Statically preserved:

- AF/PR staged-family inventory ownership and canonical trigger;
- SC14 existing literal precedence and family dedupe;
- SC15 genuine pH-to-feeding P0 path;
- existing certainty roles and exact safe contexts;
- CTP/CTX/SC genuine unsafe occurrence behavior;
- frozen integrated effect patterns;
- QV3_022 deferred contract decision and no generic action family;
- raw malformed/unknown/direct-global citation hard failure;
- actionization penalty formula;
- runner semantic fail count and gate construction;
- no prompt/question/knowledge/topic-tag change.

This is a source-level implementation statement, not validation evidence.

## 16 untouched functions/contracts

Untouched contract owners include:

- `evaluate_citation_constraint(...)`;
- `detect_citation_aliases(...)`;
- `build_v3_2_gate_status(...)`;
- `v3_2_semantic_fail_count(...)`;
- runner/evaluation bounded integrated effect pattern inventories;
- `ACTIONIZATION_TERMS`;
- actionization penalty formula;
- prompt builders and prompt source;
- question, knowledge, and topic-tag sources;
- QV3_022 actionization ownership.

## 17 execution performed

Execution performed:

`no`

No Python/import/py_compile/test/synthetic/replay/API/dry-run/retrieval, hold7,
manual scoring, full/frozen/baseline/stability, or secret/environment read was
performed. Only textual source inspection and authorized edits were made.

## 18 readiness decision

`ready_for_bounded_new_api_observation_residual_fix_actual_diff_review_only`

Rationale: the authorized implementation surfaces and audit fields are present,
while all validation remains intentionally deferred to the next approved stage.
