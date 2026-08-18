# Structured-Path Baseline Isolation Minimal Patch Note

## 1. files modified

- `run_structured_path_tests_v3.py`
- `v3_2_definition_compliance_checker.py`
- `results_v3/min_exec_v1/compliance_report.json`
- `results_v3/min_exec_v1/structured_path_baseline_isolation_minimal_patch_note.md`

## 2. code modified

yes

## 3. experiment/API/dry-run/stability/manual scoring performed

no

Only the allowed static commands were run:

```text
python3 -m py_compile run_structured_path_tests_v3.py v3_2_definition_compliance_checker.py
python3 v3_2_definition_compliance_checker.py
```

## 4. protected data modified

no

No triples, reasoning paths, or question TSV files were modified.

## 5. clean mode flag added

yes

Added opt-in CLI flag:

```text
--structured-lexical-baseline-lock
```

Default value is `False`.

## 6. legacy default behavior preserved

yes

When `--structured-lexical-baseline-lock` is not set, the legacy structured-path branch still uses:

- existing `search_text()`;
- existing topic hints;
- existing topic rerank;
- existing prompt builder;
- existing metadata-rich formatters.

## 7. topic rerank disabled in clean mode

yes

When clean mode is enabled:

- `topic_hints = []`;
- retrieval uses `retrieve_lexical_only()`;
- `rerank_reason` is `lexical_only`;
- topic boost/mismatch penalty is not used for final selected triples/paths.

## 8. KG metadata excluded from clean search_text

yes

Added clean helpers:

- `Triple.lexical_search_text()`
- `ReasoningPath.lexical_search_text()`

Clean triple search text excludes:

- `source_level`
- `verified`
- `verification_note`
- `support_type`
- `topic`

Clean path search text excludes:

- `topic`
- `supporting_triple_ids`
- `fully_supported`
- `missing_edges`
- `explanation_goal`
- `verification_note`

## 9. KG metadata excluded from clean prompt

yes

Added clean helpers:

- `format_triples_clean_lexical()`
- `format_paths_clean_lexical()`
- `build_prompt_clean_lexical()`

Clean prompt uses plain structured text and does not display KG verification metadata or path support metadata.

## 10. compliance checker rerun result

Static compliance checker was rerun with:

```text
python3 v3_2_definition_compliance_checker.py
```

Result summary:

```json
{
  "structured_path": {
    "contamination_score": 0.0,
    "is_clean": true,
    "clean_mode_detected": true,
    "clean_mode_isolation_ready": true,
    "legacy_mode_contaminated": true,
    "legacy_contamination_score": 1.0
  },
  "global_status": "PASS",
  "final_decision": "DEFINITION_COMPLIANT",
  "prohibited_behavior_checks": {
    "rerank_logic_still_active_in_structured_path": true,
    "rerank_logic_still_active_in_clean_mode": false,
    "kg_metadata_leaking_into_prompt": true,
    "kg_metadata_leaking_into_clean_prompt": false,
    "evaluation_influencing_retrieval": false
  },
  "retrieval_isolation_validation": {
    "retrieval_isolation_valid": true,
    "clean_mode_detected": true,
    "clean_mode_isolation_ready": true,
    "legacy_retrieval_isolation_valid": false
  }
}
```

Interpretation:

- Legacy structured-path remains contaminated and must not be treated as a clean baseline.
- Opt-in clean structured lexical mode is statically isolated.
- No experiment, API, dry-run, stability-run, manual scoring, or baseline comparison was performed.

## 11. readiness decision

`ready_for_clean_structured_static_review`

