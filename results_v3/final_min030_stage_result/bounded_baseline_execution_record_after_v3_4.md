# Bounded Baseline Execution Record After v3.4

## 1. Phase and Scope

Current phase: `bounded baseline comparison execution only`.

This record documents execution of the six bounded baseline commands authorized for the minimum bounded baseline comparison:

1. no-retrieval regular 30q
2. structured path regular 30q
3. evidence-constrained path regular 30q
4. no-retrieval hold7
5. structured path hold7
6. evidence-constrained path hold7 with `--v3-4-use-conservative-skeleton-template`

This phase is not manual scoring, not full hold, not frozen30, not 3-run stability testing, not sample expansion, not v3.5 implementation, and not v3.4 patching.

## 2. Pre-execution Checks

Output path pre-existence check before execution:

- `results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md`: clear before execution.
- `results_v3/final_min030_stage_result/baseline_structured_path_30q_after_v3_4_output.md`: clear before execution.
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_30q_after_v3_4_output.md`: clear before execution.
- `results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md`: clear before execution.
- `results_v3/final_min030_stage_result/baseline_structured_path_hold7_after_v3_4_output.md`: clear before execution.
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_hold7_after_v3_4_output.md`: clear before execution.

Input file existence check:

- `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`: exists.
- `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`: exists.

Triples / paths existence check:

- `aquaculture_triples_v3.tsv`: exists.
- `aquaculture_reasoning_paths_v3.md`: exists.

Runner existence check:

- `run_no_retrieval_tests_v3.py`: exists.
- `run_structured_path_tests_v3.py`: exists.
- `run_evidence_constrained_path_tests_v3.py`: exists.

Command boundary check:

- Six future command templates present in `bounded_baseline_comparison_instruction.md`: yes.
- All six commands include `--skip-dotenv`: yes.
- No full hold command executed.
- No frozen30 command executed.
- No manual scoring command executed.
- No 3-run stability command executed.
- No source modification planned or performed.
- No `.env`, API key, token, base_url, secret, credential file, or secret value was read or output.

## 3. Commands Executed

### 1. no-retrieval regular 30q

```bash
python3 run_no_retrieval_tests_v3.py \
  --task questions \
  --input results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv \
  --output results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md \
  --skip-dotenv
```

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

### 4. no-retrieval hold7

```bash
python3 run_no_retrieval_tests_v3.py \
  --task questions \
  --input results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --output results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md \
  --skip-dotenv
```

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

## 4. Execution Results

| # | Command | Status | Output path created | Sample count visible from output | Error summary |
|---|---|---|---|---:|---|
| 1 | no-retrieval regular 30q | success | yes | 30 | none |
| 2 | structured path regular 30q | success | yes | 30 | none |
| 3 | evidence-constrained path regular 30q | success | yes | 30 | none |
| 4 | no-retrieval hold7 | success | yes | 7 | none |
| 5 | structured path hold7 | success | yes | 7 | none |
| 6 | evidence-constrained path hold7 | success | yes | 7 | none |

All six commands exited with status success.

## 5. Files Created

Baseline output files:

- `results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md`: created.
- `results_v3/final_min030_stage_result/baseline_structured_path_30q_after_v3_4_output.md`: created.
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_30q_after_v3_4_output.md`: created.
- `results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md`: created.
- `results_v3/final_min030_stage_result/baseline_structured_path_hold7_after_v3_4_output.md`: created.
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_hold7_after_v3_4_output.md`: created.

Execution record:

- `results_v3/final_min030_stage_result/bounded_baseline_execution_record_after_v3_4.md`: created.

No bounded baseline comparison summary file was created in this phase.

## 6. Boundary Check

During this execution phase:

- Manual scoring performed: no.
- Full hold performed: no.
- Frozen30 performed: no.
- 3-run stability testing performed: no.
- Data/KG/source files modified: no.
- Question TSV files modified: no.
- Python code modified: no.
- Prompt modified: no.
- Detector modified: no.
- Evidence-control logic modified: no.
- P0/P1/P2 severity or priority modified: no.
- Git commit performed: no.
- `.env`, API key, token, base_url, secret, credential file, or secret value read/output: no.
- Baseline superiority claimed: no.
- Hold7 passed claimed: no.
- v3.4 stable claimed: no.
- Semantic-boundary solved claimed: no.
- Answer stability proven claimed: no.
- Manual scoring allowed claimed: no.
- Real automatic feeding control validated claimed: no.

## 7. Next Required Step

recommend_bounded_baseline_comparison_inspection_only

## 8. Readiness Decision

readiness_decision: ready_for_bounded_baseline_comparison_inspection_only
