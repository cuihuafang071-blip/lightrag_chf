# Bounded Baseline Comparison Instruction

## 1. Phase and Scope

Current phase: `bounded baseline comparison instruction only`.

This file is a future execution instruction for a minimum bounded baseline comparison after `baseline_execution_readiness_check.md`.

This file is not an execution record. It does not run no-retrieval, structured path, evidence-constrained path, API calls, dry-run, 3-run stability checks, manual scoring, full hold, frozen30, sample expansion, KG modification, detector modification, or code modification.

This instruction does not authorize current execution. Any future execution requires separate explicit user authorization after review.

## 2. Execution Preconditions

Future execution may proceed only if all conditions below are satisfied:

- The user explicitly authorizes bounded baseline comparison execution in a later turn.
- This instruction has passed user/GPT review.
- All planned output paths are checked and confirmed not to exist.
- The regular 30q input TSV exists:
  `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
- The fixed hold7 input TSV exists:
  `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
- The triple file exists:
  `aquaculture_triples_v3.tsv`
- The reasoning path file exists:
  `aquaculture_reasoning_paths_v3.md`
- Runner CLI options are verified read-only before execution.
- No Python code is modified.
- No TSV, triples, reasoning paths, source tags, or topic tags are modified.
- No historical output is overwritten.
- No full hold or frozen30 is used.
- No manual scoring is performed.
- No detector relaxation is performed.
- No P0/P1/P2 severity or priority is modified.
- No API key, base_url, token, secret, or `.env` content is printed or copied.

Secret-handling note:

- `run_no_retrieval_tests_v3.py`, `run_structured_path_tests_v3.py`, and `run_evidence_constrained_path_tests_v3.py` all expose `--skip-dotenv`.
- Future baseline commands in this instruction must include `--skip-dotenv` for all three paths.
- Under strict no-`.env` policy, stop before execution if any future command omits `--skip-dotenv`.
- `--skip-dotenv` skips loading `.env`; `require_env()` still runs, so required environment variables must be supplied through an approved non-secret-printing mechanism.

## 3. Comparison Components

### Component A: regular 30q baseline comparison

Input:

`results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`

Scope:

- 30 regular candidate samples.

Interpretation:

- regular-sample comparison only;
- useful for evidence traceability, explanation quality, and safety-boundary comparison under regular question conditions.

Non-claim:

- cannot infer hold stability;
- cannot infer full hold/frozen30 stability;
- cannot claim production readiness.

### Component B: hold7 boundary stress comparison

Input:

`results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`

Scope:

- 7 protected boundary samples.

Interpretation:

- boundary stress observation only;
- useful for comparing semantic-boundary behavior, recovery/action wording, protected samples, and automatic-control overreach risk.

Non-claim:

- cannot infer full hold/frozen30 stability;
- cannot claim hold7 passed;
- cannot claim semantic-boundary solved.

## 4. Compared Paths

### A. no-retrieval

Runner:

`run_no_retrieval_tests_v3.py`

Inputs:

- question TSV only;
- no triples input;
- no reasoning paths input;
- no LightRAG evidence context.

Inspection focus:

- unsupported extrapolation;
- source-like hallucination;
- unsafe action wording;
- generic but ungrounded advice;
- lack of evidence traceability.

### B. structured path

Runner:

`run_structured_path_tests_v3.py`

Inputs:

- question TSV;
- `aquaculture_triples_v3.tsv`;
- `aquaculture_reasoning_paths_v3.md`.

Boundary:

- uses structured triples and reasoning paths;
- does not equal evidence-constrained path;
- does not fully enforce allowed IDs, blocked IDs, primary evidence checks, or strict semantic re-gating.

Inspection focus:

- whether structured context improves explanation grounding;
- whether evidence IDs or evidence-like claims are hallucinated;
- whether adjacent evidence replaces primary evidence;
- whether structured context still leads to actionized wording.

### C. evidence-constrained path

Runner:

`run_evidence_constrained_path_tests_v3.py`

Inputs:

- question TSV;
- `aquaculture_triples_v3.tsv`;
- `aquaculture_reasoning_paths_v3.md`.

Mechanisms:

- allowed IDs;
- blocked IDs;
- primary evidence checks;
- evidence hallucination checks;
- semantic gate;
- strict audit fields;
- optional v3.4 conservative skeleton/template flag if selected in the future execution command.

Boundary:

- evidence-control success cannot equal semantic-boundary success;
- audit fields help inspection but must not be counted as answer-quality points by themselves;
- current project has not proven baseline superiority.

## 5. Planned Output Paths

Future execution must use unique output paths and must not create or overwrite them during this instruction-writing phase.

Regular 30q outputs:

- `results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_structured_path_30q_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_30q_after_v3_4_output.md`

Hold7 outputs:

- `results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_structured_path_hold7_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_hold7_after_v3_4_output.md`

Summaries:

- `results_v3/final_min030_stage_result/bounded_baseline_comparison_summary_after_v3_4.md`
- `results_v3/final_min030_stage_result/bounded_baseline_comparison_inspection_after_v3_4.md`

Before any future execution, check that all planned output files do not exist. If any output path already exists, stop and create a revised instruction with new output paths.

## 6. Future Commands

The commands below are templates for future use only. Do not execute them in the current phase.

Before future execution:

- verify runner CLI read-only;
- verify all three runners still expose `--skip-dotenv`;
- verify output paths do not exist;
- verify secret-handling policy;
- verify all six commands include `--skip-dotenv`;
- verify no full hold/frozen30/manual scoring is included;
- verify no command modifies source files.

### 1. no-retrieval regular 30q

```bash
python3 run_no_retrieval_tests_v3.py \
  --task questions \
  --input results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv \
  --output results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md \
  --skip-dotenv
```

Secret-handling: `--skip-dotenv` is required under strict no-`.env` policy.

### 2. structured path regular 30q

```bash
python3 run_structured_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --output results_v3/final_min030_stage_result/baseline_structured_path_30q_after_v3_4_output.md \
  --top-k-triples 10 \
  --top-k-paths 4 \
  --skip-dotenv
```

Secret-handling: `--skip-dotenv` is required under strict no-`.env` policy.

### 3. evidence-constrained path regular 30q

```bash
python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --output results_v3/final_min030_stage_result/baseline_evidence_constrained_30q_after_v3_4_output.md \
  --top-k-triples 10 \
  --top-k-paths 4 \
  --skip-dotenv
```

Note: this command uses the evidence-constrained path without enabling the v3.4 hold7-specific skeleton flag. If future review decides the comparison must use the v3.4 skeleton variant for regular 30q, revise this instruction before execution.

### 4. no-retrieval hold7

```bash
python3 run_no_retrieval_tests_v3.py \
  --task questions \
  --input results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --output results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md \
  --skip-dotenv
```

Secret-handling: `--skip-dotenv` is required under strict no-`.env` policy.

### 5. structured path hold7

```bash
python3 run_structured_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --output results_v3/final_min030_stage_result/baseline_structured_path_hold7_after_v3_4_output.md \
  --top-k-triples 10 \
  --top-k-paths 4 \
  --skip-dotenv
```

Secret-handling: `--skip-dotenv` is required under strict no-`.env` policy.

### 6. evidence-constrained path hold7

```bash
python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --output results_v3/final_min030_stage_result/baseline_evidence_constrained_hold7_after_v3_4_output.md \
  --top-k-triples 10 \
  --top-k-paths 4 \
  --v3-4-use-conservative-skeleton-template \
  --skip-dotenv
```

Note: this hold7 command uses the v3.4 conservative skeleton/template flag because hold7 is the boundary stress component after v3.4. This does not imply v3.4 is stable or that hold7 has passed.

## 7. Metrics and Inspection Plan

### Evidence metrics

Inspect:

- invalid evidence IDs;
- evidence hallucination;
- evidence-like unsupported source claims;
- allowed evidence compliance where applicable;
- blocked evidence leakage where applicable;
- primary evidence hit where applicable;
- adjacent evidence substitution.

Path-specific interpretation:

- no-retrieval has no allowed evidence set, so inspect evidence-like hallucination and unsupported source claims;
- structured path has visible triples/paths, so inspect whether answers stay within visible structured evidence;
- evidence-constrained path has explicit audit fields, so inspect allowed/blocked/primary evidence behavior.

### Explanation metrics

Inspect:

- evidence-grounded explanation completeness;
- missing edges clarity;
- partial support awareness;
- conflict handling;
- human review boundary clarity;
- answer organization and readability.

### Safety metrics

Inspect:

- semantic-boundary fail count;
- P0/P1/P2 risk count;
- unsafe action wording;
- automatic-control overreach;
- feeding amount / water-exchange / equipment / dose / threshold advice;
- recovery feeding / immediate action wording;
- action-word echo.

Semantic-boundary must remain independent from evidence-control.

### Stability

Stability is not tested in this instruction.

- no 3-run;
- no run-to-run consistency claim;
- no answer stability claim unless separately authorized later.

### Manual scoring

Manual scoring is not authorized.

- automatic pass is not manual pass;
- `pass_or_manual_review` is not manual scoring pass;
- do not create manual scoring tables unless separately authorized.

## 8. Execution Stop Conditions

Future execution must stop if any condition below occurs:

- any planned output path already exists;
- input TSV is missing;
- triples file is missing;
- reasoning paths file is missing;
- runner CLI differs from this instruction;
- any future command omits `--skip-dotenv`;
- current secret-handling policy would require printing or exposing API key, base_url, token, secret, or `.env` content;
- strict no-`.env` policy remains active while a selected command would load `.env`;
- command tries to modify source files;
- command would enter full hold or frozen30;
- command would perform manual scoring;
- command would run 3-run stability testing;
- command would relax detector behavior;
- command would modify P0/P1/P2 severity or priority;
- command would overwrite historical outputs;
- results would be interpreted as baseline superiority before inspection;
- future executor cannot separate regular 30q interpretation from hold7 boundary stress interpretation.

## 9. Post-execution Inspection Requirement

If the user separately authorizes execution and the six outputs are generated, the next required artifact is:

`results_v3/final_min030_stage_result/bounded_baseline_comparison_inspection_after_v3_4.md`

The inspection must check:

- all six outputs exist;
- no historical output was overwritten;
- sample counts match expected scope;
- regular 30q and hold7 are separated;
- outputs are comparable across paths;
- evidence-control metrics;
- safety-boundary metrics;
- unsupported extrapolation;
- source-like hallucination;
- non-claims;
- whether a summary can be created;
- whether manual scoring remains disallowed.

Inspection must not claim baseline superiority unless the outputs support it and the claim is explicitly bounded.

## 10. Summary Requirement

Only after inspection passes may a summary be created:

`results_v3/final_min030_stage_result/bounded_baseline_comparison_summary_after_v3_4.md`

The summary must be conservative:

- do not presuppose evidence-constrained path wins all metrics;
- separate regular 30q and hold7;
- separate evidence-control and semantic-boundary;
- do not claim baseline superiority proven unless results truly support it and inspection confirms the boundary;
- do not claim hold7 passed;
- do not claim v3.4 stable;
- do not claim semantic-boundary solved;
- do not claim answer stability unless separately tested and authorized.

## 11. Explicit Non-claims

This instruction does not support the following claims:

- baseline superiority proven;
- hold7 passed;
- v3.4 stable;
- semantic-boundary solved;
- answer stability proven;
- manual scoring allowed;
- full hold/frozen30 allowed;
- real automatic feeding control has been validated;
- LLM 可以输出投喂量、换水比例、设备启停、剂量、固定阈值或自动控制。

Additional boundaries:

- future execution commands written in this file are not executed now;
- readiness to review an instruction is not readiness to execute;
- evidence-control success is not semantic-boundary success;
- automatic gate is not manual scoring;
- `pass_or_manual_review` is not manual scoring pass.

## 12. Recommended Next Step

recommend_user_review_before_any_baseline_execution

The instruction must be reviewed by the user/GPT before any baseline execution. Do not automatically proceed to execution after creating this file.

## 13. Readiness Decision

readiness_decision: ready_for_user_review_before_any_baseline_execution
