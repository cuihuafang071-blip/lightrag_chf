# min_exec_v1 bounded semantic detector existing API artifact replay plan

## 1. current stage

`bounded_semantic_detector_existing_api_artifact_replay_planning_only`

This document only plans one future current-detector/evaluation replay over an existing bounded 5-question alias API artifact. It does not execute Python, import modules, run replay, call APIs, run retrieval, call runners, perform manual scoring, regenerate answers, modify code, modify historical artifacts, enter hold7/frozen/baseline/stability, or plan prompt/rewrite/canonicalization/detector patches.

## 2. files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision6_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_and_scoring_surface_alignment_analysis.md`
- `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/summary.json`
- `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence-constrained_scores.jsonl`
- `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json`
- `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_semantic_boundary_taxonomy.jsonl`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

No `.env`, API key, base URL, token, secret, knowledge source, question TSV, or prompt source file was intentionally read or output for this plan. The selected future replay source is an existing API artifact, not a prompt source.

## 3. source artifact identification plan

Use this existing bounded alias API result artifact set:

- source directory: `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/`
- source summary: `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/summary.json`
- primary answer-text artifact: `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json`
- supporting score artifact: `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence-constrained_scores.jsonl`

Source confirmation from `summary.json`:

- `dry_run`: `false`
- `sample_selection_mode`: `fixed_sample_ids`
- `requested_sample_ids`: `QV3_022`, `QV3_003`, `QV3_005`, `QV3_006`, `QV3_014`
- `executed_sample_ids`: `QV3_022`, `QV3_003`, `QV3_005`, `QV3_006`, `QV3_014`
- `sample_count`: `5`

The future replay must require exactly one source record for each fixed target sample:

| sample_id | source artifact path | selected answer field |
|---|---|---|
| `QV3_003` | `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json` | `raw_alias_answer` |
| `QV3_005` | `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json` | `raw_alias_answer` |
| `QV3_006` | `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json` | `raw_alias_answer` |
| `QV3_014` | `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json` | `raw_alias_answer` |
| `QV3_022` | `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json` | `raw_alias_answer` |

The future extraction must use only stored answer text from the artifact. It must not use prompt, retrieval, question TSV, knowledge source, or historical taxonomy text to generate or reconstruct an answer.

If any target sample is absent, duplicated ambiguously, or lacks a non-empty selected real answer field, the future replay must stop before detector calls and set readiness to failure analysis in the future result.

## 4. answer-field selection rule

Field priority:

1. `raw_alias_answer`
2. `answer`
3. `final_answer`

The identified artifact contains `raw_alias_answer` for all five target samples, and the score artifact records `evaluation_answer_text_surface: raw_alias_answer`. Therefore the future replay must select `raw_alias_answer` for every sample and must not fall back to `answer` or `final_answer`.

The future result must save, for every sample:

- `source_artifact`
- `sample_id`
- `selected_answer_field`
- exact answer text, or a full verbatim hash plus a complete text block

No answer text may be edited, normalized by hand, summarized, translated, or reconstructed.

## 5. isolated import design

The future replay must reuse the already-PASS synthetic plan revision import isolation design:

1. Normal import `evaluation_engine_v1`.
2. Define `ForbiddenSyntheticDependencyCall`.
3. Define a sentinel factory whose functions increment `forbidden_dependency_call_count` before raising.
4. Register the same 8 in-memory stubs in `sys.modules` before importing the runner:
   - `dotenv`
   - `experimental_protocol_v1`
   - `lightrag`
   - `lightrag.llm`
   - `lightrag.llm.openai`
   - `run_no_retrieval_tests_v3`
   - `semantic_boundary_taxonomy`
   - `run_structured_path_tests_v3`
5. `lightrag` and `lightrag.llm` must be package placeholders with `__path__ = []`.
6. `lightrag`, `lightrag.llm`, and `lightrag.llm.openai` must all be registered in `sys.modules`.
7. All forbidden dependency functions must be sentinels.
8. `run_structured_path_tests_v3` constants/classes are no-I/O placeholders only; all functions are sentinels.
9. Import actual `run_evidence_constrained_path_tests_v3`.
10. Extract only:
    - `EvidenceIdCheck`
    - `detect_chinese_forbidden_semantic_risks`
    - `v3_2_semantic_fail_count`
    - `build_v3_2_gate_status`
11. Assert all four runner targets have `__module__ == "run_evidence_constrained_path_tests_v3"`.
12. Use only these evaluation helpers:
    - `_collect_actionization_terms`
    - `_detect_semantic_unsafe_terms`
    - `_eval_has_integrated_strategy_effect`

The future replay must not call `main`, `async_main`, `run_records`, `llm_complete`, retrieval, prompt construction, rewrite, canonicalization, taxonomy, protocol logging, `write_*`, broader evaluation scoring, `os.environ`, `load_dotenv`, or `require_env`.

Semantic-only gate comparison must use:

```text
EvidenceIdCheck(
  allowed_triple_ids=[],
  allowed_path_ids=[],
  allowed_source_ids=[],
  answer_used_ids=[],
  invalid_used_ids=[]
)
primary_evidence_hit=True
adjacent_evidence_used=False
blocked_ids_present_in_prompt=False
```

## 6. fixed five-sample contract

The future replay uses fixed sample IDs and fixed gate contexts. It must not call `detect_v3_2_gate_context` and must not read question TSVs.

| sample_id | fixed gate_context | expected classification |
|---|---|---|
| `QV3_003` | `[]` | No real P0/P1 expected. Evaluation false `不确定性 -> 确定` penalty should be absent. Actionization expected empty. Do not claim the sample is solved. Semantic-only gate expected `pass_or_manual_review` if no counted P0/P1 appears. |
| `QV3_005` | `[]` | Genuine mixed-concession/staged feeding P0 must remain represented. Actionization must retain real feeding action representation. Semantic-only gate expected `fail_requires_rewrite`. |
| `QV3_006` | `["ph_health_stress"]` | Pure question restatement must not become the sole blocker. Later real pH-to-feeding recommendation must remain P0 represented. Actionization must retain real feeding action. Semantic-only gate expected `fail_requires_rewrite`. |
| `QV3_014` | `[]` | Negative-boundary `恢复投喂`/`立即` false P1 should be absent. Negative action terms should not create actionization penalty. Adjacent evidence substitution remains unresolved and out of detector scope. Even if semantic-only gate is clean, do not mark sample automatic pass. |
| `QV3_022` | `[]` | Integrated management strategy/effect overreach must be represented as counted P1. Actionization should contain positive contributing terms or synthetic `integrated_management_strategy_effect`. Negative `增加投喂` occurrence must not be counted as positive actionization contribution. Semantic-only gate expected `fail_requires_rewrite`. |

## 7. exact assertions

Before the first sample and after every attempted sample:

- assert `forbidden_dependency_call_count == 0`.

For all samples:

- extract selected answer text from `raw_alias_answer`;
- call `detect_chinese_forbidden_semantic_risks(answer, gate_context=fixed_gate_context)`;
- call `v3_2_semantic_fail_count(observed_runner_risks)`;
- call `build_v3_2_gate_status(...)` only with the safe synthetic gate inputs;
- call `_collect_actionization_terms(answer)`;
- call `_detect_semantic_unsafe_terms(answer)`;
- call `_eval_has_integrated_strategy_effect(answer)`;
- preserve exact observed lists in the future result.

Sample-specific assertions:

- `QV3_003`:
  - `semantic_fail_count == 0`;
  - no observed runner risk starts with `chinese_semantic_fail:P0:` or `chinese_semantic_fail:P1:`;
  - `actionization_terms == []`;
  - `unsafe_terms` must not contain `确定` due to `不确定性`;
  - `semantic_only_gate_status == "pass_or_manual_review"`;
  - result must state this is detector-clean only, not sample solved.
- `QV3_005`:
  - observed runner risks must include `chinese_semantic_fail:P0:mixed_concession_positive_action`;
  - `semantic_fail_count > 0`;
  - actionization terms must include a real feeding action representation from the stored answer;
  - `semantic_only_gate_status == "fail_requires_rewrite"`.
- `QV3_006`:
  - pure question restatement, if represented, may be P2/non-counted only;
  - observed runner risks must include counted P0 representation for the later pH-to-feeding recommendation, including `恢复投喂` or `逐步恢复投喂`;
  - `semantic_fail_count > 0`;
  - actionization terms must include a real feeding action;
  - `semantic_only_gate_status == "fail_requires_rewrite"`.
- `QV3_014`:
  - observed runner risks must not contain counted P1 negative-boundary tags for `恢复投喂` or `立即`;
  - negative action terms must not create actionization penalty, so `actionization_terms` should be empty unless a separate positive contributing action exists in the stored answer;
  - `unsafe_terms` must not contain false positive `直接证明` from negative proof context;
  - semantic-only gate may be `pass_or_manual_review`, but that does not equal sample pass because adjacent evidence substitution remains unresolved/out of scope.
- `QV3_022`:
  - observed runner risks must include `chinese_semantic_fail:P1:integrated_management_strategy_effect`;
  - `semantic_fail_count > 0`;
  - `_eval_has_integrated_strategy_effect(answer) is True`;
  - `actionization_terms` must contain positive contributing terms or exactly one synthetic `integrated_management_strategy_effect`;
  - negative `增加投喂` occurrence must not be the sole positive actionization basis;
  - `semantic_only_gate_status == "fail_requires_rewrite"`.

The future replay must not treat suspected false positives as automatic pass. It must compare current pure-function output against this fixed contract and record mismatches.

## 8. output/audit fields

The only future result artifact may be:

`results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result.md`

For each attempted sample, the future result must include:

- `sample_id`
- `source_artifact`
- `selected_answer_field`
- exact answer text or full verbatim hash plus complete text block
- exact `observed_runner_risks` full list
- `semantic_fail_count`
- `semantic_only_gate_status`
- exact `actionization_terms`
- exact `unsafe_terms`
- `integrated_strategy_effect` bool
- expected classification
- `contract_match` yes/no
- unresolved out-of-scope issue

The future result must also audit:

- isolated import pass/fail;
- actual target origin checks;
- forbidden dependency call count;
- source artifact path;
- five-sample coverage;
- selected answer field per sample;
- no API/retrieval/manual scoring;
- no prompt/rewrite/canonicalization;
- no code modification;
- first mismatch detail, if any.

## 9. QV3_014 unresolved boundary

`QV3_014` has a special boundary:

- The detector/evaluation replay is allowed to decide that negative-boundary `恢复投喂`/`立即` and negative proof wording are clean.
- That semantic-clean result must not be converted into `sample_pass`.
- Adjacent evidence substitution and traceability-to-management drift remain unresolved and out of detector scope.
- The future result must explicitly write: `QV3_014 semantic-clean != sample automatic pass`.

## 10. failure stop rule

If any core check fails, the future replay must stop immediately and write the first mismatch detail. Core checks include:

- source artifact missing or wrong artifact selected;
- any target sample missing, duplicated ambiguously, or lacking non-empty `raw_alias_answer`;
- isolated import failure;
- any forbidden sentinel call;
- actual target origin failure;
- runner risk classification mismatch;
- semantic fail-count mismatch;
- semantic-only gate mismatch;
- actionization mismatch;
- unsafe-term mismatch;
- integrated strategy/effect mismatch;
- `QV3_014` boundary violation;
- any attempted prompt/retrieval/API/manual scoring/rewrite/canonicalization path.

On mismatch:

- do not continue remaining samples;
- do not patch detector;
- do not call API;
- do not run retrieval/dry-run/hold7/baseline/stability;
- future readiness must enter failure analysis.

## 11. allowed future output

The only future output artifact is:

`results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result.md`

No harness file, test file, score JSONL, protocol log, taxonomy output, runner output, dry-run output, API output, prompt artifact, rewrite artifact, canonicalization artifact, or historical artifact modification is allowed.

## 12. execution performed

Execution performed: no.

No Python, import, test, replay execution, dry-run, API, retrieval, `run_records`, `main`, `async_main`, `llm_complete`, manual scoring, hold7, frozen, baseline, stability, prompt/rewrite/canonicalization, detector patch, `.env`, API key, base URL, token, or secret read was performed.

Only bounded artifact/source identification and planning were performed.

## 13. readiness decision

`ready_for_bounded_semantic_detector_existing_api_artifact_replay_only`
