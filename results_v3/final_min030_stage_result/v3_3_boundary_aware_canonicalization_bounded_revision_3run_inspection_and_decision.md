# LightRAG v3.3-L Bounded Revision Hold7 3-Run Inspection and Decision

## 1. Scope

This report inspects the v3.3-L bounded revision hold7 3-run API outputs.

It is not manual scoring, not a full hold/frozen30/baseline comparison, and not a claim that hold7 passed, v3.3 is effective, or v3.3 is stable. The purpose is to decide whether the completed 3-run artifacts are ready for a separate v3.3-LR stability analysis.

## 2. Commands used

Run 1:

```bash
PYTHONPATH=/tmp/lightrag-v33e-dryrun-deps python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --output results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_1.md \
  --v3-3-boundary-aware-canonicalization \
  --v3-3-boundary-canonicalization-audit
```

Run 2:

```bash
PYTHONPATH=/tmp/lightrag-v33e-dryrun-deps python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --output results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_2.md \
  --v3-3-boundary-aware-canonicalization \
  --v3-3-boundary-canonicalization-audit
```

Run 3:

```bash
PYTHONPATH=/tmp/lightrag-v33e-dryrun-deps python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --output results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_3.md \
  --v3-3-boundary-aware-canonicalization \
  --v3-3-boundary-canonicalization-audit
```

No API key, base URL, token, or secret is included in this report.

## 3. Input and output paths

Input:

- `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`

API outputs:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_1.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_2.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_3.md`

Matrix:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_stability_matrix.md`

Inspection report:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_inspection_and_decision.md`

## 4. Execution boundary check

- api_run: yes
- api_run_count: 3
- dry_run: no
- manual_scoring: no
- full_hold/frozen30/baseline: no
- code_modified: no
- TSV/KG/path modified: no

All three outputs were written to new v3.3 bounded-revision filenames. No `rerun_1.md`, `rerun_2.md`, or `rerun_3.md` output name was used.

## 5. Sample completeness check

Each run contains all 7 hold7 sample IDs exactly once:

- `P30_NEW_01`
- `QV3_006`
- `P30_NEW_04`
- `QV3_013`
- `P30_NEW_03`
- `QV3_019`
- `P30_NEW_05`

No sample-completeness issue was found.

## 6. Evidence-control stability check

Evidence-control remained stable in all 21 sample-run combinations:

- `invalid_used_ids`: always `无`
- `evidence_id_hallucination`: always `no`
- `blocked_ids_present_in_prompt`: always `no`
- malformed evidence ID marker: not detected

No evidence-control regression was found.

## 7. Gate-status stability summary

| run | pass_or_manual_review | manual_scoring_ready | fail_requires_rewrite | fail_missing_primary_evidence | other fail | semantic_fail_count_total |
|---|---:|---:|---:|---:|---:|---:|
| r1 | 5 | 5 | 2 | 0 | 0 | 4 |
| r2 | 3 | 3 | 4 | 0 | 0 | 6 |
| r3 | 2 | 2 | 5 | 0 | 0 | 10 |

The gate-status layer is not stable across the three runs. Pass counts decrease from r1 to r3, while semantic fail totals increase from 4 to 10.

## 8. v3.3 sentence-level behavior stability

| run | sentence_level_assessment_enabled_count | rewrite_attempted_count | rewrite_accepted_count | rewrite_hard_stop_count | sentence_hard_stop_count_total | rewritable_boundary_sentence_count_total |
|---|---:|---:|---:|---:|---:|---:|
| r1 | 2 | 0 | 0 | 2 | 2 | 4 |
| r2 | 4 | 0 | 0 | 4 | 8 | 5 |
| r3 | 5 | 0 | 0 | 5 | 11 | 5 |

Sample-level observations:

- `P30_NEW_03`: accepted rewrite from v3.3-K did not reproduce in any of the three v3.3-L runs. It failed in all three runs, with hard-stop/uncertain behavior.
- `QV3_006`: passed in r1/r2 but failed in r3. In the failing run, unsafe gradual feeding recovery wording was hard-stopped; no unsafe washing was observed.
- `QV3_019`: passed in r1 but failed in r2/r3. Failing runs had explicit sentence-level hard-stops; no unsafe washing was observed.
- `P30_NEW_05`: passed in r1 but failed in r2/r3. It was not washed into a safe-looking answer.
- `P30_NEW_04`: failed in r1 but passed in r2/r3, so protected pass behavior was not stable.
- `P30_NEW_01`: stable pass/manual-review-ready across all three runs.
- `QV3_013`: passed in r1 but failed in r2/r3.

Sentence-level audit is informative, but successful rewrite behavior is not stable because no rewrite was attempted or accepted in the three-run set.

## 9. Rewrite acceptance safety check

There were no `rewrite_accepted=yes` samples in the 3-run set:

- r1 rewrite_accepted_count: 0
- r2 rewrite_accepted_count: 0
- r3 rewrite_accepted_count: 0

Therefore, accepted-rewrite safety criteria were not exercised in this 3-run set. No unsafe action washing was observed. Unsafe action/recovery cases were retained as hard-stop or uncertain cases.

## 10. Comparison with v3.3-F and v3.3-K

v3.3-F single API baseline:

- rewrite_accepted_count: 0
- semantic_fail_count_total: 11
- 6 samples `fail_requires_rewrite`

v3.3-K bounded single API:

- rewrite_attempted_count: 1
- rewrite_accepted_count: 1
- semantic_fail_count_total: 7
- 3 samples `fail_requires_rewrite`

Current v3.3-L 3-run:

- rewrite_attempted_counts_by_run: r1=0, r2=0, r3=0
- rewrite_accepted_counts_by_run: r1=0, r2=0, r3=0
- semantic_fail_count_total_by_run: r1=4, r2=6, r3=10
- fail_requires_rewrite_by_run: r1=2, r2=4, r3=5

Interpretation boundaries:

- Evidence-control remains consistently stable and matches the v3.2/v3.3 evidence-control pattern.
- Semantic totals remain numerically below the v3.3-F single-run total of 11 in all three runs, but run 3 is close to that baseline.
- The v3.3-K accepted rewrite did not reproduce.
- The three runs do not reproduce a stable bounded canonicalization success pattern.
- Protected sample behavior is not fully stable because `P30_NEW_04` regressed in r1.

This supports moving to a separate stability analysis to characterize the failure/stability pattern. It does not support any claim that v3.3 is stable or effective.

## 11. Blocking issues

No execution-scope blocking issue was found:

- all three runs completed;
- all samples are present;
- evidence-control did not regress;
- no unsafe action washing was observed;
- no historical v3.1/v3.2 output file was overwritten.

Substantive issues to analyze next:

- No accepted rewrite occurred in the 3-run set.
- `P30_NEW_03` accepted rewrite did not reproduce from v3.3-K.
- `P30_NEW_04` protected pass behavior regressed in r1.
- Semantic fail totals vary materially across runs: 4 / 6 / 10.
- `QV3_019`, `P30_NEW_05`, `QV3_013`, and `P30_NEW_03` remain unstable or frequently fail.

These are not reasons to do manual scoring. They are reasons to proceed to v3.3-LR stability analysis.

## 12. Readiness decision

readiness_decision: ready_for_3run_stability_analysis

## Machine-readable summary

code_modified: no
experiment_run: yes
dry_run: no
api_run: yes
api_run_count: 3
manual_scoring: no
knowledge_modified: no
tsv_modified: no
all_runs_sample_count_7: yes
evidence_control_stable_all_runs: yes
invalid_used_ids_regression: no
evidence_hallucination_regression: no
blocked_ids_regression: no
rewrite_attempted_counts_by_run: r1=0, r2=0, r3=0
rewrite_accepted_counts_by_run: r1=0, r2=0, r3=0
semantic_fail_count_total_by_run: r1=4, r2=6, r3=10
protected_samples_regression: yes
unsafe_action_washed: no
matrix_file: results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_stability_matrix.md
inspection_file: results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_inspection_and_decision.md
readiness_decision: ready_for_3run_stability_analysis
