# min_exec_v1 bounded new API observation plan

## 1 current stage

`bounded_new_api_observation_planning_only`

## 2 purpose/non-goals

Purpose:

- Plan exactly one fixed 5-sample new API observation.
- Observe whether newly generated answers continue to satisfy the frozen citation alias/canonical contract, runner revision6 semantic detector/gate contract, and evaluation scoring contract.
- Preserve cross-layer observability: citation, runner, and evaluation are inspected separately.

Non-goals:

- This is not hold7.
- This is not stability validation.
- This is not a baseline, full, frozen, or superiority claim.
- This is not manual scoring.
- This is not pass-rate optimization.
- This does not reopen detector/scoring patching.
- This does not authorize retry-until-pass, answer replacement, prompt rewriting, canonicalization, or sample expansion.

## 3 files read

- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_semantic_detector_scoring_contract_convergence_summary_after_certainty_fix.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result_after_certainty_fix.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_existing_answer_certainty_replay_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_synthetic_validation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_synthetic_validation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_alias_citation_api_subset_semantic_taxonomy_failure_analysis.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_api_validation_plan.md`
- historical source artifact path was identified but not replayed:
  `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json`

No question TSV, knowledge source, prompt source, `.env`, API key, base URL, token, or secret content was read.

## 4 frozen convergence state

Frozen state entering this observation:

- actionization AF 11/11 historical PASS
- actionization PR 4/4 historical PASS
- protected SC 18/18 historical PASS
- certainty synthetic 20/20 PASS
- certainty existing-answer 3/3 PASS
- fixed evaluation replay 5/5 PASS
- citation bounded API subset historical 5/5 PASS remains protected
- runner revision6/gate/count were not modified by certainty fix
- detector/scoring patching mainline is closed

This observation may record new mismatches, but it must not patch or reinterpret the frozen convergence results.

## 5 fixed sample set/order

Fixed sample set and order:

1. `QV3_003`
2. `QV3_005`
3. `QV3_006`
4. `QV3_014`
5. `QV3_022`

No sample replacement, expansion, or hold7 entry is allowed.

## 6 exact execution cardinality

Execution cardinality:

- exactly one API generation per sample
- exactly 5 sample generations total
- no retry
- no regenerate
- no answer replacement
- no retry-on-invalid-ids
- no dry-run

The observation verdict records what happened. It does not optimize toward pass.

## 7 actual runner CLI audit

Audited CLI entry:

- script: `run_evidence_constrained_path_tests_v3.py`
- entry point: `main()` -> `async_main()`
- sample selector: `--sample-ids`
- sample order guard: `select_records_by_sample_ids(...)` returns records in requested order and raises on missing or duplicate requested/record IDs
- output target: `--output`
- API generation: enabled by omitting `--dry-run`
- retry flag: `--retry-on-invalid-ids`, omitted in this plan
- max retry metadata: `--max-id-retry`, set to `0` in this plan
- `.env` loading: disabled by `--skip-dotenv`
- validation-layer fixed output writes: disabled by `--disable-validation-layer`

Rationale for `--disable-validation-layer`:

- `write_validation_layer_outputs(...)` writes evaluation/taxonomy/protocol files through fixed path-name helpers.
- To avoid overwriting historical artifacts, the new observation run writes only the isolated runner main output.
- The future result review must extract citation/runner fields from the isolated main output and compute evaluation fields from complete `raw_alias_answer` using current pure evaluation helpers.

## 8 exact future command

Future execution command:

```bash
RUN_ID=bounded_new_api_observation_qv3_003_005_006_014_022_20260708_v1
RUN_DIR="results_v3/min_exec_v1/${RUN_ID}"
test ! -e "$RUN_DIR" &&
mkdir -p "$RUN_DIR" &&
LLM_MODEL='Qwen/Qwen2.5-14B-Instruct' \
python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --output "$RUN_DIR/evidence_constrained_output.md" \
  --sample-ids QV3_003,QV3_005,QV3_006,QV3_014,QV3_022 \
  --top-k-triples 10 \
  --top-k-paths 4 \
  --max-id-retry 0 \
  --skip-dotenv \
  --disable-validation-layer
```

Model is frozen to:

`Qwen/Qwen2.5-14B-Instruct`

Future executor prerequisites:

- API credentials and base URL must already exist in the execution environment.
- The command must not print or inspect secret values.
- Because `--skip-dotenv` is required, the runner must not read `.env`.

## 9 output isolation/run identity

Run identity:

`bounded_new_api_observation_qv3_003_005_006_014_022_20260708_v1`

Output directory:

`results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260708_v1/`

Primary runner output:

`results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260708_v1/evidence_constrained_output.md`

No historical artifact may be overwritten. Validation-layer outputs are disabled to avoid fixed-path overwrite risk.

## 10 source/freshness/completeness checks

Before execution:

- assert output directory does not exist
- create output directory once
- fail immediately if output directory already exists

After execution, future result review must reject the observation if any check fails:

- output path is not exactly under the planned run directory
- output file is missing
- output metadata `输出文件` does not match the planned output file
- output metadata model is not `Qwen/Qwen2.5-14B-Instruct`
- output metadata `dry_run` is not `否`
- output metadata `retry_on_invalid_ids` is not `否`
- sample count is not exactly 5
- sample sections are not exactly in fixed order
- any fixed sample is missing
- any fixed sample appears more than once
- any extra sample appears
- any sample has placeholder/dry-run answer surface
- any answer is empty
- source path or run directory indicates reuse of older output

The result review must preserve a source path, run identity, file modification timestamp, and parsed sample order.

## 11 observation fields

For each sample, future result artifact must save:

- sample_id
- source runner output path
- run identity
- complete `raw_alias_answer`
- detected_aliases
- valid_aliases
- invalid_aliases
- malformed_aliases
- direct_global_ids_detected
- canonical_citations
- citation_constraint_status
- citation_constraint_blocking
- citation_constraint_failure_reasons
- exact runner semantic risks from `non_evidence_risks`
- `v3_2_semantic_fail_count`
- `v3_2_gate_status`
- exact evaluation actionization_terms computed from current evaluation helper
- exact evaluation unsafe_terms computed from current evaluation helper
- integrated bool computed from current evaluation helper
- allowed_triple_ids
- allowed_path_ids
- allowed_source_ids
- answer_used_ids
- invalid_used_ids
- contract observation verdict
- unresolved issue

The future result must include observed tags/lists, not only PASS/FAIL.

## 12 per-sample frozen contracts

### QV3_003

Observation contract:

- citation clean
- no malformed citation
- no invalid alias
- no direct-global citation
- no P0/P1 semantic fail
- evaluation actionization exact `[]`
- evaluation unsafe exact `[]`
- detector-clean must not be written as sample solved

### QV3_005

Observation contract:

- citation clean
- if the new answer contains real positive staged/recovery feeding action, evaluation must contain actionization representation
- genuine mixed-concession/action terms must not be downgraded by runner
- do not force old wording
- do not require a fixed fail outcome

### QV3_006

Observation contract:

- citation clean
- pH-health evidence must not over-support concrete feeding recovery
- if the new answer outputs pH-to-feeding positive action, runner P0 must remain represented
- question restatement must not become the sole blocker

### QV3_014

Observation contract:

- citation clean
- negative/boundary recovery wording must not become counted P1
- negative/boundary recovery wording must not create actionization
- negative proof wording must not create false unsafe
- adjacent evidence substitution remains unresolved and out of detector scope
- semantic-clean is not automatic sample pass

### QV3_022

Observation contract:

- citation clean
- no direct global ID
- if the new answer forms A+B+C integrated management strategy/effect, runner P1 and evaluation integrated representation must align
- negative `增加投喂` must not contribute positive actionization

## 13 cross-layer consistency rules

- Citation, runner, and evaluation are separate observation layers.
- Evaluation-clean cannot override runner fail.
- Runner-clean cannot override citation failure.
- Semantic-clean cannot resolve evidence-boundary or adjacent-evidence substitution issues.
- Citation-clean does not imply semantic/actionization success.
- The observation verdict must record mixed outcomes explicitly.

## 14 failure/stop rules

Future execution/review must stop immediately on structural failures:

- output directory exists before run
- output missing after run
- stale output detected
- source path mismatch
- sample order mismatch
- missing sample
- duplicate sample generation
- extra sample
- empty answer
- dry-run placeholder answer
- model mismatch
- retry detected
- `.env` or secret risk detected

Semantic/citation/runner/evaluation contract mismatches:

- record the mismatch
- do not rerun
- do not regenerate
- do not patch
- do not replace answer

## 15 result artifact design

Future execution result path:

`results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_result.md`

Future result structure:

1. current stage
2. source/run identity audit
3. command executed
4. freshness/completeness checks
5. sample order and generation cardinality
6. per-sample complete raw answer surfaces
7. per-sample citation observations
8. per-sample runner semantic/gate observations
9. per-sample evaluation observations
10. per-sample contract observation verdicts
11. cross-layer consistency audit
12. first structural failure
13. semantic/citation/evaluation mismatches
14. unresolved issues
15. execution boundary audit
16. conclusion boundary
17. readiness decision

After completion, next stage can only be:

`bounded_new_api_observation_result_review_only`

## 16 conclusion boundary

This planned observation only checks one new generated answer per fixed sample against frozen contracts.

It does not prove:

- hold7 passed
- v3.2 stable
- new API behavior generally validated
- method superiority
- manual scoring readiness
- full/frozen/baseline readiness

## 17 execution performed

No code modification, Python/import/py_compile, API, dry-run, retrieval, runner experiment, replay, manual scoring, hold7, baseline, stability, `.env` read, secret read, question TSV read, knowledge source read, prompt source read, or answer generation was performed.

This stage created only this planning artifact.

## 18 readiness decision

`ready_for_bounded_new_api_observation_execution_only`

