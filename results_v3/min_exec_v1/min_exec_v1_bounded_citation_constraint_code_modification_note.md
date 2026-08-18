# min_exec_v1 Bounded Citation Constraint Code Modification Note

## 1. Current Stage

Current stage:

```text
bounded_citation_constraint_code_modification_only
```

Implemented citation constraint version:

```text
local_alias_canonical_v1
```

This stage modified only the bounded citation surface and protocol artifact fields. It did not execute code, import modules, compile, test, run a runner, call an API, perform dry-run, stability validation, manual scoring, baseline comparison, full hold, frozen set, benchmark set, or dataset expansion.

## 2. Files Modified

Modified code files:

- `run_evidence_constrained_path_tests_v3.py`
- `experimental_protocol_v1.py`

New note file:

- `results_v3/min_exec_v1/min_exec_v1_bounded_citation_constraint_code_modification_note.md`

No protected data files were modified.

## 3. Exact Functions/classes Added or Changed

Changed in `run_evidence_constrained_path_tests_v3.py`:

- added `CITATION_CONSTRAINT_VERSION = "local_alias_canonical_v1"`;
- added dataclasses:
  - `CitationAliasEntry`;
  - `CitationAliasMap`;
  - `CitationConstraintCheck`;
- extended `EvidenceQuestionResult` with citation fields;
- added helper functions:
  - `_unique_ordered`;
  - `_record_id_for_alias_map`;
  - `_alias_key`;
  - `_next_alias`;
  - `build_citation_alias_map`;
  - `_alias_for_canonical`;
  - `_aliases_for_supporting_triples`;
  - `build_alias_allowed_text`;
  - `format_triples_with_aliases`;
  - `format_paths_with_aliases`;
  - `replace_instruction_global_ids_with_aliases`;
  - `detect_citation_aliases`;
  - `detect_direct_global_ids`;
  - `detect_prompt_global_id_leakage`;
  - `render_canonical_answer`;
  - `canonical_answer_for_legacy_audit`;
  - `evaluate_citation_constraint`;
- changed `build_prompt(...)` to accept `citation_alias_map`;
- changed `run_records(...)` to build and enforce alias v1 after final evidence-scope freeze;
- extended `write_results(...)` output with citation constraint fields.

Changed in `experimental_protocol_v1.py`:

- extended `OUTPUT_SCHEMA_V1` with optional citation fields;
- extended `result_to_protocol_record(...)` to serialize citation fields when present, using backward-compatible optional extraction.

## 4. Final Evidence-scope Freeze Point

Alias map construction now occurs after:

- `apply_min_rerank_score`;
- `apply_v3_2_hard_narrowing`;
- `supplement_primary_supporting_triples`;
- `apply_p30_new_05_minimal_fix_filter`.

It occurs before:

- skeleton selection;
- `build_prompt`.

`pre_answer_check` and `alias_map` are both built from the same frozen `retrieved_triples` and `retrieved_paths`.

## 5. Alias Ordering Implementation

Implemented deterministic ordering:

- direct retrieved triples get `[E#]` aliases in final retrieved triple list order;
- reasoning paths get `[P#]` aliases in final retrieved path list order;
- path-supported triples reuse an existing direct triple alias when present;
- path-supported triples not already aliased are assigned after direct triples, ordered by path order and `supporting_triple_ids` order;
- duplicate canonical IDs are deterministically collapsed to the first alias;
- duplicate alias keys and non-allowed alias canonical IDs are construction errors.

Source IDs are retained only as provenance metadata in alias entries. They are not v1 model citation aliases.

## 6. Prompt Global-ID Leakage Handling

The alias-contract prompt exposes `[E#]` and `[P#]` as the only citation choices.

Global IDs are removed from the citation surface by:

- replacing the allowed global-ID list with an alias list;
- rendering triples with aliases;
- rendering paths with aliases and `supporting_evidence_aliases`;
- masking global IDs in runner-generated instruction/metadata text.

Raw `evidence_text` is not blindly modified. If model-visible prompt content still contains global-ID-like tokens after construction, `prompt_global_id_leakage_terms` records them and the citation status hard-fails.

## 7. Citation Failure Precedence

Implemented hard-fail precedence:

1. alias-map construction errors;
2. prompt global-ID leakage;
3. direct global ID in model answer;
4. malformed alias;
5. unknown alias;
6. canonical mapping failure;
7. no valid alias;
8. pass.

All citation failures set `citation_constraint_blocking=true`.

## 8. No-citation Policy

Implemented v1 policy:

```text
no valid alias => fail_no_valid_alias
```

There is no sample-specific or task-specific exception.

## 9. Canonical Rendering Behavior

Implemented:

- `raw_alias_answer` is preserved exactly;
- `answer = raw_alias_answer`;
- `canonical_answer` is deterministic exact alias-token replacement to canonical IDs;
- `rendered_answer` is presentation-only `alias_plus_canonical` rendering;
- no sentence rewrite, unsafe wording removal, semantic nearest-match, inferred citation, or unknown-alias repair is performed.

## 10. Legacy Retry Disable Behavior Under Alias v1

Legacy invalid-ID retry is disabled for alias v1.

When `citation_constraint_version == local_alias_canonical_v1`, the run path does not enter the existing invalid-ID retry branch. If retry was requested, `citation_retry_disabled_reason` records:

```text
disabled_for_local_alias_canonical_v1
```

First-pass citation failure is preserved as hard fail.

## 11. Existing Audit Compatibility

Retained:

- `extract_evidence_ids`;
- `build_evidence_check`;
- `EvidenceIdCheck.invalid_used_ids`;
- global/malformed ID audit semantics.

Compatibility behavior:

- valid aliases are deterministically mapped to canonical IDs;
- `canonical_answer` is used for legacy evidence ID audit and gate checks;
- canonical citations are checked against the same frozen allowed evidence scope;
- `invalid_used_ids` is not removed or replaced by alias fields.

## 12. Protected Regression Invariants

The implementation did not delete or move:

- v3.2 gate detection;
- v3.2 target gate;
- hard narrowing;
- primary evidence supplementation;
- P30_NEW_05 minimal fix filter.

Protected:

- hold7 second-pass evidence-control behavior;
- P30_NEW_04 primary evidence flow;
- P30_NEW_05 conflict guard;
- malformed/global-ID detection;
- `invalid_used_ids` audit;
- structured-path and no-retrieval isolation.

No changes were made to:

- `run_structured_path_tests_v3.py`;
- `run_no_retrieval_tests_v3.py`;
- `minimal_execution_v1.py`;
- `evaluation_engine_v1.py`;
- `semantic_boundary_taxonomy.py`.

## 13. Known Static Risks

This stage did not run static inspection, compile, dry-run, or tests. Known risks requiring later static review:

- alias prompt masking must be reviewed to ensure no runner-generated global IDs remain model-visible;
- raw `evidence_text` containing global-ID-like tokens will hard-fail alias clean execution;
- `evaluation_engine_v1.py` still scores evidence by global IDs and may need a later protocol-aware adjustment;
- taxonomy currently reads `answer`, which is raw alias output;
- protocol serialization of nested dataclasses should be statically inspected;
- legacy canonicalization code remains present but is disabled in alias v1 path; this should be inspected for unreachable rewrite behavior.

## 14. Execution Performed

Execution performed:

```text
no
```

No Python, import execution, compile, test, runner, API, dry-run, stability, manual scoring, baseline comparison, or dataset expansion was performed.

## 15. Readiness Decision

```text
ready_for_citation_constraint_static_inspection_only
```

This readiness authorizes only a future static inspection stage if explicitly requested. It does not authorize execution, API calls, dry-runs, stability, manual scoring, baseline comparison, or protected-data modification.

