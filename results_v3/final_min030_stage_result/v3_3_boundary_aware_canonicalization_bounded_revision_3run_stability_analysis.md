# LightRAG v3.3-LR Bounded Revision 3-Run Stability Analysis

## 1. Scope

This document is a read-only stability analysis of the completed v3.3-L bounded revision hold7 3-run API artifacts.

It is not a code implementation, not a new experiment run, not a dry-run, not an API run performed by this step, not manual scoring, not a full hold/frozen30/baseline comparison, and not a claim that hold7 passed, v3.3 is effective, or v3.3 is stable.

The analyzed artifacts are:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_1.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_2.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_rerun_3.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_stability_matrix.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_inspection_and_decision.md`

## 2. Executive conclusion

The v3.3 bounded revision preserves the strongest v3.2 finding: evidence-control remains stable. Across all 21 sample-run combinations, invalid evidence IDs remain absent, evidence ID hallucination remains `no`, and blocked IDs remain absent.

However, the semantic-boundary layer is still not stable. Gate status and semantic fail totals vary materially across runs: `fail_requires_rewrite` counts are 2 / 4 / 5, and semantic fail totals are 4 / 6 / 10.

The canonicalization rewrite mechanism is also not stable as an effective intervention. In the three-run set, rewrite attempts and rewrite acceptances are both 0 / 0 / 0. The accepted rewrite observed in the previous v3.3-K single API rerun did not reproduce.

The correct interpretation is a negative/stress-test result: v3.3 bounded canonicalization did not provide reproducible semantic-boundary stabilization on hold7, while its hard-stop logic avoided unsafe action washing.

## 3. Execution and boundary recap

The v3.3-L 3-run artifacts used the same hold7 input:

- `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`

All three runs used v3.3 boundary-aware canonicalization and audit flags:

- `--v3-3-boundary-aware-canonicalization`
- `--v3-3-boundary-canonicalization-audit`

Boundary status for this analysis step:

- code modified: no
- experiment run by this step: no
- dry-run by this step: no
- API run by this step: no
- manual scoring: no
- TSV/KG/reasoning path modification: no
- full hold/frozen30/baseline comparison: no

## 4. Evidence-control stability analysis

Evidence-control is stable across all three v3.3-L runs.

| evidence-control field | 21 sample-run result | interpretation |
|---|---|---|
| `invalid_used_ids` | always `无` | no invalid evidence-ID regression |
| `evidence_id_hallucination` | always `no` | no evidence-ID hallucination regression |
| `blocked_ids_present_in_prompt` | always `no` | no blocked evidence leakage regression |
| `primary_evidence_hit` | always `yes` in the matrix | primary evidence coverage did not fail |

This confirms that the remaining instability is not explained by evidence-ID validity, evidence hallucination, blocked-ID leakage, or missing primary evidence.

## 5. Gate-status and semantic stability analysis

Run-level gate-status behavior is not stable.

| run | `pass_or_manual_review` | `fail_requires_rewrite` | `semantic_fail_count_total` |
|---|---:|---:|---:|
| r1 | 5 | 2 | 4 |
| r2 | 3 | 4 | 6 |
| r3 | 2 | 5 | 10 |

The trend from r1 to r3 shows fewer automatic pass/manual-review-ready cases and more semantic-boundary failures. This is incompatible with a claim of semantic-boundary stabilization.

The variation is concentrated in wording-sensitive samples where generated text sometimes stays within an evidence-boundary explanation and sometimes crosses into feeding recovery, action recommendation, maintenance recovery, or mixed concession/action wording.

## 6. Canonicalization rewrite stability analysis

The v3.3 bounded canonicalization rewrite path did not show stable operational effect in the 3-run set.

| run | sentence-level assessment enabled | rewrite attempted | rewrite accepted | rewrite hard-stop | sentence hard-stop total | rewritable boundary sentence total |
|---|---:|---:|---:|---:|---:|---:|
| r1 | 2 | 0 | 0 | 2 | 2 | 4 |
| r2 | 4 | 0 | 0 | 4 | 8 | 5 |
| r3 | 5 | 0 | 0 | 5 | 11 | 5 |

The audit layer is useful: it exposes hard-stop reasons and sentence-level risk structure. But the intervention did not produce reproducible accepted rewrites.

The most important stability finding is that the v3.3-K single-run accepted rewrite for `P30_NEW_03` did not reproduce in any of the v3.3-L runs. Therefore, the bounded revision cannot be described as a stable canonicalization mechanism on hold7.

Safety behavior remains conservative: no unsafe action recommendation was accepted as a rewritten safe-looking boundary answer.

## 7. Sample-level stability analysis

| sample_id | 3-run pattern | interpretation |
|---|---|---|
| `P30_NEW_01` | pass/pass/pass, semantic 0/0/0 | stable pass/manual-review-ready under detector; no rewrite needed |
| `QV3_006` | pass/pass/fail, semantic 0/0/2 | mixed semantic-boundary instability; unsafe gradual feeding recovery wording was hard-stopped in r3 |
| `P30_NEW_04` | fail/pass/pass, semantic 3/0/0 | protected sample regressed in r1; not stable as a protected pass sample |
| `QV3_013` | pass/fail/fail, semantic 0/2/1 | mixed instability with action wording hard-stops in failing runs |
| `P30_NEW_03` | fail/fail/fail, semantic 1/1/4 | stable fail status with semantic-count drift; v3.3-K accepted rewrite did not reproduce |
| `QV3_019` | pass/fail/fail, semantic 0/2/2 | mixed instability; filtering-maintenance recovery/action wording remains unresolved in r2/r3 |
| `P30_NEW_05` | pass/fail/fail, semantic 0/1/1 | protected conflict sample was not washed, but remains unstable |

This sample-level pattern supports the same broad conclusion as v3.2: evidence-control is stable, but semantic-boundary wording remains sensitive to stochastic generation.

## 8. Protected sample analysis

`P30_NEW_04` was intended to remain protected as a pass/manual-review-ready sample. It failed in r1 with semantic fail count 3 and action wording such as feeding reduction/immediate phrasing. This is a protected-sample regression in the 3-run set.

`P30_NEW_05` was intended not to be destroyed or washed by canonicalization. It was not washed into a safe-looking answer, and no unsafe rewrite was accepted. However, it failed in r2 and r3, so its gate status is not stable.

`QV3_006` and `QV3_019` remained safety-relevant stress cases. When generated text crossed into action or recovery wording, the hard-stop path blocked rewrite acceptance. This is correct from a safety standpoint, but it means v3.3 did not solve their semantic-boundary instability.

Overall protected sample stability is not achieved.

## 9. Comparison with v3.3-F and v3.3-K

v3.3-F single API run:

- evidence-control regression: no
- rewrite accepted count: 0
- rewrite hard-stop count: 6
- semantic fail count total: 11
- `fail_requires_rewrite`: 6 samples

v3.3-K bounded revision single API rerun:

- evidence-control regression: no
- sentence-level assessment enabled count: 4
- rewrite attempted count: 1
- rewrite accepted count: 1
- accepted rewrite sample: `P30_NEW_03`
- semantic fail count total: 7
- `fail_requires_rewrite`: 3 samples

v3.3-L 3-run:

- evidence-control regression: no across all 21 sample-runs
- rewrite attempted counts: r1=0, r2=0, r3=0
- rewrite accepted counts: r1=0, r2=0, r3=0
- semantic fail count totals: r1=4, r2=6, r3=10
- `fail_requires_rewrite`: r1=2, r2=4, r3=5

The bounded revision improved auditability relative to v3.3-F and showed one promising single-run behavior in v3.3-K. But the v3.3-L 3-run result shows that the promising behavior was not reproducible. The bounded canonicalization mechanism should therefore be interpreted as insufficient for stable hold7 semantic-boundary control.

## 10. Interpretation boundaries for thesis

Allowed thesis-level interpretation:

- Evidence-constrained RAG can stably control evidence IDs, evidence hallucination, and blocked evidence leakage in this hold7 setting.
- Semantic-boundary failures remain a second-order problem after evidence-control is stabilized.
- Boundary-aware canonicalization with conservative hard-stops improves auditability and avoids unsafe action washing, but it did not produce reproducible semantic-boundary stabilization in the v3.3-L 3-run result.
- This is a valid negative result and a useful stress-test finding for aquaculture water-quality-feeding explanation tasks.

Disallowed interpretation:

- Do not claim hold7 passed.
- Do not claim v3.3 is effective.
- Do not claim v3.3 is stable.
- Do not claim canonicalization solved `QV3_006`, `QV3_019`, `P30_NEW_03`, or protected-sample stability.
- Do not use this result to justify detector relaxation, manual scoring, full hold, frozen30, or baseline comparison.

## 11. Recommended next step

Recommended next step: write a v3.3 negative result summary.

The summary should frame v3.3 as a bounded canonicalization stress test: evidence-control remained stable and unsafe action washing was avoided, but semantic-boundary stabilization and rewrite reproducibility were not achieved.

No additional patch loop is recommended at this stage. Further work, if pursued later, should be treated as a separate method design rather than another bounded patch to the current v3.3 implementation.

## 12. Readiness decision

readiness_decision: ready_for_v3_3_negative_result_summary

## Machine-readable summary

code_modified: no
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
evidence_control_stable: yes
semantic_boundary_stable: no
canonicalization_rewrite_stable: no
protected_samples_stable: no
unsafe_action_washed: no
manual_scoring_allowed: no
recommended_next_step: negative_result_summary
readiness_decision: ready_for_v3_3_negative_result_summary
