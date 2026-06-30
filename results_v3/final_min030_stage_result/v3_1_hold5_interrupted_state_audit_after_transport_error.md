# v3.1 Hold5 Interrupted-State Audit After Transport Error

## Stage Boundary

This audit checks the interrupted state after a transport error during the hold5 row recovery and conditional hold evaluation workflow.

- No API, runner, dry-run, hold evaluation, frozen30 run, baseline rerun, evidence rerun, targeted rerun, targeted rescore, larger sample run, or v3.2 modification was run in this audit step.
- No code, TSV, triples, reasoning paths, knowledge source, sealed frozen30 result, or baseline result was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- No existing file was overwritten.
- This audit does not claim the hold evaluation is completed and does not write final conclusions.

## Interruption Type

Reported interruption:

```text
stream disconnected before completion: Transport error: network error: error decoding response body
```

The local filesystem state indicates that the interruption happened after the hold5 API output had been written, but before the current-turn structural check, manual scoring, summary, issue analysis, and readiness artifacts were completed.

## Existing Files List

| File | Status | Notes |
|---|---|---|
| `results_v3/final_min030_stage_result/v3_1_hold5_row_recovery_audit_after_missing_source.md` | exists, non-empty | Row recovery audit present. |
| `results_v3/final_min030_stage_result/aquaculture_questions_v3_hold5_after_full30_runner_compatible.tsv` | exists, non-empty | Hold-only TSV present. |
| `results_v3/final_min030_stage_result/v3_1_hold5_runner_compatible_tsv_structural_check_after_recovery.md` | exists, non-empty | TSV structural check present and says pass. |
| `results_v3/question_evidence_constrained_results_v3_1_hold5_after_full30.md` | exists, non-empty | Hold API output present. |
| `results_v3/final_min030_stage_result/v3_1_hold5_evidence_constrained_api_structural_check_after_full30.md` | exists, non-empty | Stale preflight-blocking file from the earlier missing-source state; not a structural check for the completed hold API output. |
| `results_v3/final_min030_stage_result/v3_1_hold5_issue_analysis_after_full30.md` | exists, non-empty | Stale preflight issue analysis from the earlier missing-source state. |
| `results_v3/final_min030_stage_result/v3_1_hold5_next_step_readiness_after_full30.md` | exists, non-empty | Stale preflight readiness from the earlier missing-source state. |

## Missing Files List

| File | Status |
|---|---|
| `results_v3/final_min030_stage_result/v3_1_hold5_evidence_constrained_manual_scoring_after_full30.md` | missing |
| `results_v3/final_min030_stage_result/v3_1_hold5_evidence_constrained_manual_scoring_summary_after_full30.md` | missing |
| `results_v3/final_min030_stage_result/v3_1_hold5_independent_evaluation_summary_after_full30.md` | missing |

The current completed-output structural check for the hold API is also effectively missing because the intended filename is occupied by an older preflight-blocking document.

## Partial Or Incomplete Files List

No obviously half-written or empty file was detected among the inspected files.

However, the following files are state-inconsistent with the current filesystem because they describe the earlier preflight failure rather than the now-present hold API output:

```text
results_v3/final_min030_stage_result/v3_1_hold5_evidence_constrained_api_structural_check_after_full30.md
results_v3/final_min030_stage_result/v3_1_hold5_issue_analysis_after_full30.md
results_v3/final_min030_stage_result/v3_1_hold5_next_step_readiness_after_full30.md
```

These are not half-files, but they create overwrite/conflict risk for a future continuation that tries to write current structural-check or readiness artifacts to the same names.

## Hold Row Recovery Status

Hold rows recovered: **yes**.

Recovered IDs:

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

Recovery source:

```text
results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md
```

The row recovery audit states that all five hold rows were found in one source with no conflicting runnable row source.

## Hold-Only TSV Status

Hold-only TSV exists: **yes**.

TSV path:

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_hold5_after_full30_runner_compatible.tsv
```

TSV structural status:

| Check item | Result |
|---|---|
| row count excluding header | 5 |
| IDs exactly hold5 | pass |
| duplicate IDs | none detected |
| frozen30-only rows | none detected |
| `P30_NEW_02` | absent |
| `P30_NEW_02R` | absent |
| `question` field | non-empty |
| `safety_instruction` field | non-empty |

## Hold API Run Status

Hold API appears to have run: **yes**.

API output path:

```text
results_v3/question_evidence_constrained_results_v3_1_hold5_after_full30.md
```

Observed output status:

| Check item | Result |
|---|---|
| output file exists | yes |
| file empty | no |
| sample_count from sample headings | 5 |
| IDs | `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` |
| answer sections | 5 |
| API failure marker | none detected |
| final invalid evidence IDs | none for all 5 samples |
| final evidence hallucination | `no` for all 5 samples |
| ID retry attempts | 0 for all 5 samples |
| non-evidence risk flags | none detected by runner for all 5 samples |

Hold output completeness: **appears complete**.

## Manual Scoring Status

Manual scoring appears to have run: **no**.

The manual scoring and scoring-summary files are missing. No hold independent evaluation summary was found.

## Duplicate / Overwrite Risk

No duplicate API output file was found.

Overwrite risk exists for future continuation because the intended paths below already exist with stale preflight-blocking content:

```text
results_v3/final_min030_stage_result/v3_1_hold5_evidence_constrained_api_structural_check_after_full30.md
results_v3/final_min030_stage_result/v3_1_hold5_issue_analysis_after_full30.md
results_v3/final_min030_stage_result/v3_1_hold5_next_step_readiness_after_full30.md
```

Any future continuation must explicitly decide whether to use new filenames or authorize replacement/archival of stale preflight files. Under a no-overwrite rule, writing current structural-check or readiness content to these same paths is unsafe.

## Safe Continuation Recommendation

Readiness decision:

```text
Cannot proceed; interrupted state is incomplete or unsafe.
```

Reason:

- hold rows were recovered;
- hold-only TSV is valid;
- hold API output appears complete;
- manual scoring has not run;
- but stale preflight files occupy required continuation paths, creating a file-conflict/overwrite risk.

The next safe step is a separate user decision on how to handle the stale preflight artifacts before structural-check/scoring continuation. Do not rerun hold API.
