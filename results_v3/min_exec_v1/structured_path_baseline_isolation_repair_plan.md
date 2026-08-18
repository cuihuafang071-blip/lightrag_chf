# Structured-Path Baseline Isolation Minimal Repair Plan

Stage: structured-path baseline contamination repair planning only.

This document is planning only. It does not modify code, does not run experiments, does not run API, does not run dry-run, does not run 3-run/stability-run, does not perform manual scoring, does not generate evaluation scores, and does not authorize `minimal_execution_v1` execution.

## 1. Current Blocking Status

Current status from `results_v3/min_exec_v1/compliance_report.json`:

- `global_status`: `FAIL`
- `final_decision`: `CRITICAL_VIOLATION`
- `structured_path.contamination_score`: `1.0`
- `structured_path.is_clean`: `false`
- `retrieval_isolation_validation.retrieval_isolation_valid`: `false`
- `prohibited_behavior_checks.rerank_logic_still_active_in_structured_path`: `true`
- `prohibited_behavior_checks.kg_metadata_leaking_into_prompt`: `true`
- `prohibited_behavior_checks.evaluation_influencing_retrieval`: `false`

Blocking decision:

- Current `structured-path` implementation is not a clean baseline under `v3_2_experiment_definition_lock.md`.
- Current `structured-path` results must be treated as contaminated, not as clean baseline evidence.
- `minimal_execution_v1` must not be executed in the current state.
- No hold7/sanity25 rerun should be performed until structured-path baseline isolation is implemented and statically rechecked.

## 2. Contamination Source Mapping

### KG verification metadata

Observed contamination classes in `run_structured_path_tests_v3.py`:

- `source_level`
- `verified`
- `is_verified`
- `verification_note`
- `support_type`

Where they appear:

- Triple schema/header definitions include `source_level`, `verified`, `verification_note`, and `support_type`.
- `Triple.search_text()` includes `source_level`, `verified`, `verification_note`, `support_type`, and `topic`.
- `format_triples()` displays `source_level`, `verified`, `verification_note`, `support_type`, and `topic`.
- `build_prompt()` explicitly instructs that `verified=yes` can be stronger evidence and `verified=needs_review` must be treated as candidate evidence.

Impact:

- KG verification metadata enters retrieval text through `search_text`.
- KG verification metadata enters prompt context through `format_triples`.
- The prompt gives semantic authority to `verified`, so structured-path is no longer a downgraded lexical structured-context baseline.

### reasoning path metadata

Observed contamination classes:

- `supporting_triple_ids`
- `fully_supported`
- `missing_edges`
- `explanation_goal`
- `verification_note`

Where they appear:

- `ReasoningPath` stores support and verification metadata.
- `ReasoningPath.search_text()` includes `supporting_triple_ids`, `fully_supported`, `missing_edges`, `explanation_goal`, and `verification_note`.
- `format_paths()` displays `supporting_triple_ids`, `fully_supported`, `missing_edges`, `explanation_goal`, and `verification_note`.
- `build_prompt()` instructs the model to treat `fully_supported=partial` and `missing_edges` as explicit support-boundary signals.

Impact:

- Path support semantics enter retrieval text.
- Path support semantics enter the prompt.
- Structured-path is therefore path-aware and evidence-boundary-aware, not a clean lexical baseline.

### topic prior / topic rerank

Observed contamination classes:

- `QUESTION_TOPIC_HINTS`
- `topic_hints`
- `topic_hints_for_record`
- `rerank_by_topic`
- `retrieve_with_topic_rerank`

Where they appear:

- `QUESTION_TOPIC_HINTS` hard-codes question-ID priors.
- `topic_hints_for_record()` adds topic priors from ID and keyword rules.
- `rerank_by_topic()` boosts topic matches and penalizes mismatches.
- `retrieve_with_topic_rerank()` sorts by `rerank_score`, not purely raw lexical score.
- `run_records()` calls `retrieve_with_topic_rerank()` for triples and paths.

Impact:

- Retrieval is not limited to TF-IDF / char n-gram / keyword overlap.
- Topic prior affects final candidate selection.
- This violates the definition lock requirement that structured-path must not use topic prior or topic rerank as the main signal.

### prompt leakage

Prompt leakage sources:

- `format_triples()`
- `format_paths()`
- `build_prompt()`

Fields entering prompt through `format_triples()`:

- `source_level`
- `verified`
- `verification_note`
- `support_type`
- `topic`

Fields entering prompt through `format_paths()`:

- `topic`
- `structured_path`
- `supporting_triple_ids`
- `fully_supported`
- `missing_edges`
- `explanation_goal`
- `verification_note`

Prompt instruction leakage:

- The structured prompt currently instructs the model not to turn `verified=needs_review` into verified fact.
- It instructs the model not to treat `fully_supported=partial` or `missing_edges` as complete support.
- These are useful evidence-boundary controls, but they do not belong in the clean structured baseline.

### parser-only fields

Parser-only fields are acceptable only if they are read for compatibility but do not influence `search_text`, ranking, prompt content, or result interpretation.

Fields that may remain parser-only under a clean mode:

- Triple compatibility fields: `source_level`, `verified`, `is_verified`, `verification_note`, `support_type`, `topic`.
- Reasoning path compatibility fields: `supporting_triple_ids`, `fully_supported`, `missing_edges`, `explanation_goal`, `verification_note`, `topic`.

Current status:

- These fields are not parser-only today.
- They enter `search_text`.
- They enter `format_triples` / `format_paths`.
- They influence prompt semantics.
- Topic fields participate in topic rerank.

Required clean-mode status:

- Parser may still read and store these fields to avoid breaking historical inputs.
- Under the clean structured baseline lock, they must not enter ranking text, prompt text, or baseline interpretation.

## 3. Minimal Repair Strategy

Primary design principle:

- Add a clean baseline mode.
- Do not break historical runner behavior.
- Do not change default structured-path semantics.
- Do not change evidence-constrained, no-retrieval, triples, paths, TSVs, evaluation engine, taxonomy, or current default retrieval/rerank behavior.

Recommended CLI flag:

```text
--structured-lexical-baseline-lock
```

When this flag is not set:

- Preserve current historical behavior.
- Existing outputs remain comparable to previous contaminated structured-path runs, but must be labeled contaminated if used in definition-lock context.

When this flag is set:

### a. Disable topic hints and topic rerank

Clean-mode behavior:

- `topic_hints = []`
- Do not call `topic_hints_for_record()` for ranking.
- Do not call `retrieve_with_topic_rerank()` as the final candidate selector.
- Either call a pure lexical retrieval function or add a clean lexical retrieval branch.

Allowed retrieval signals:

- TF-IDF over char n-grams.
- cosine similarity.
- keyword overlap.

Forbidden retrieval signals:

- `QUESTION_TOPIC_HINTS`
- topic-specific ID priors
- topic match boost
- topic mismatch penalty
- rerank by `topic`

### b. Retrieval uses only lexical TF-IDF / char n-gram / keyword overlap

Clean-mode retrieval should compute:

- `tfidf_vector(query, idf)`
- `tfidf_vector(item_plain_text, idf)`
- cosine similarity
- keyword overlap from plain lexical text

Clean-mode retrieval must not use:

- `verified`
- `verification_note`
- `support_type`
- `source_level`
- `topic`
- `fully_supported`
- `missing_edges`
- `explanation_goal`
- `supporting_triple_ids`

### c. Clean `search_text`

Add clean lexical text helpers rather than replacing historical `search_text()`.

Recommended helper concepts:

```text
Triple.lexical_search_text()
ReasoningPath.lexical_search_text()
```

`Triple.lexical_search_text()` should include only plain triple content:

- `triple_id` only if needed as an identifier, not evidence authority;
- `subject`
- `subject_type`
- `relation`
- `object`
- `object_type`
- `evidence_text`

It must exclude:

- `source_level`
- `verified`
- `verification_note`
- `support_type`
- `topic`

`ReasoningPath.lexical_search_text()` should include only plain path wording:

- `path_id` only if needed as an identifier, not evidence authority;
- `name`
- `structured_path`

It must exclude:

- `topic`
- `supporting_triple_ids`
- `fully_supported`
- `missing_edges`
- `explanation_goal`
- `verification_note`

### d. Clean triple prompt formatting

Add a clean formatter rather than changing historical `format_triples()`.

Recommended helper:

```text
format_triples_clean_lexical()
```

It should display only:

- item index
- triple ID if needed for traceability
- subject / relation / object
- evidence text as plain text

It must not display:

- `source_level`
- `verified`
- `verification_note`
- `support_type`
- `topic`

### e. Clean reasoning path prompt formatting

Add a clean formatter rather than changing historical `format_paths()`.

Recommended helper:

```text
format_paths_clean_lexical()
```

It should display only:

- item index
- path ID if needed for traceability
- path name
- plain structured path text

It must not display these as evidence authority:

- `fully_supported`
- `missing_edges`
- `explanation_goal`
- `verification_note`
- `supporting_triple_ids`
- `topic`

If `supporting_triple_ids` are retained for internal traceability, they must not be shown as support authority in the clean baseline prompt.

### f. Clean prompt wording

Add a clean prompt builder rather than changing historical `build_prompt()`.

Recommended helper:

```text
build_prompt_clean_lexical()
```

Clean prompt requirements:

- Call the path “structured lexical baseline” or equivalent.
- State that the context is plain structured text, not verified evidence.
- Do not mention `verified`, `needs_review`, `fully_supported`, `partial support`, or `missing_edges`.
- Do not ask the model to reason over evidence completeness.
- Do not imply KG proof or evidence-boundary authority.
- Do not show KG verification metadata.

### g. No default behavior change

The new flag must be opt-in.

Default behavior:

- Keep current structured-path runner behavior unchanged.
- Preserve historical result reproducibility.

Clean mode behavior:

- Only activated by `--structured-lexical-baseline-lock`.
- Used for future definition-lock-compliant baseline reruns only after static compliance passes.

## 4. Non-goals

This repair plan explicitly does not include:

- No evidence-constrained changes.
- No no-retrieval changes.
- No triples modification.
- No reasoning paths modification.
- No question TSV modification.
- No evaluation_engine modification.
- No semantic taxonomy modification.
- No rerun.
- No API execution.
- No dry-run.
- No stability-run.
- No manual scoring.
- No baseline comparison execution.
- No min_exec_v1 execution.
- No claim that definition lock has already passed at implementation level.

## 5. Compliance Recheck Plan

After a future minimal patch instruction implements the clean structured mode, perform only static compliance recheck:

```text
python3 v3_2_definition_compliance_checker.py
```

This recheck must not run experiments, API, dry-run, stability-run, manual scoring, or `minimal_execution_v1`.

Required targets:

- `structured_path.contamination_score` must fall below the checker threshold.
- `retrieval_isolation_validation.retrieval_isolation_valid` must be `true`.
- `prohibited_behavior_checks.rerank_logic_still_active_in_structured_path` must be `false` for the clean mode.
- `prohibited_behavior_checks.kg_metadata_leaking_into_prompt` must be `false` for the clean mode.
- `final_decision` must at minimum no longer be `CRITICAL_VIOLATION`.

Important caveat:

- The checker may need to distinguish default historical mode from the new clean mode.
- Static compliance should be evaluated against the clean mode, not against legacy default behavior.
- Legacy default structured-path should remain labeled contaminated under the v3.2 definition lock.

## 6. Risk and Limitations

Clean structured baseline risks:

- It will weaken structured-path knowledge expression.
- It will remove verification-aware and missing-edge-aware prompt context.
- It may reduce apparent answer quality compared with historical structured-path outputs.
- It may make structured-path less informative as an evidence reasoning method.

Why this is acceptable:

- The goal is a clean baseline, not maximum structured-path performance.
- A baseline must isolate the variable under test.
- Under the definition lock, structured-path should measure lexical structured-context exposure only.
- Evidence-aware behavior belongs to evidence-constrained, not structured-path.

Historical result handling:

- Historical structured-path outputs should be labeled `structured-path-contaminated`.
- They must not be used as clean baseline comparison results.
- They may be retained only as legacy contaminated observations.

## 7. Readiness Decision

`readiness_decision: ready_for_structured_path_isolation_minimal_patch_instruction_only`

This readiness means the next step may draft a minimal patch instruction for clean structured-path isolation. It does not authorize implementation, rerun, API execution, dry-run, stability-run, manual scoring, baseline comparison, or min_exec_v1 execution.

