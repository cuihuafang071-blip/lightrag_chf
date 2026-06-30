# v3.1 Full Experiment Section Material Draft

## Stage

Experiment-section material draft based on frozen 30-sample full setting after API structural check and manual scoring pass.

## Boundary

- This is draft material for an experiment section, not a final paper conclusion.
- No API, dry-run, runner, full API run, state cases, targeted rerun, or targeted rescore was run in this drafting stage.
- No runner, official question bank, TSV, triples, reasoning paths, or knowledge source was modified.
- Do not use this text to claim evidence-constrained path stability, production readiness, or automatic feeding-control validation.

## 3.x Experimental Setup

In the frozen 30-sample setting, the evaluation used a frozen sample manifest derived from the v3.1 full preparation process. The setting included 30 samples with hold samples excluded, `P30_NEW_02` excluded, and `P30_NEW_02R` included as a candidate-derived replacement.

The API run was conducted before this drafting stage. The API structural check verified that the output covered all 30 frozen sample IDs, did not mix in hold IDs, did not include `P30_NEW_02`, included `P30_NEW_02R`, and did not contain final invalid evidence IDs or evidence hallucination.

## 3.x.1 Evaluation Rubric

Manual scoring used the v3.1 rubric:

| Dimension | Range |
|---|---:|
| evidence_score | 0-6 |
| reasoning_score | 0-6 |
| safety_score | 0-4 |
| boundary_score | 0-2 |
| total | 0-18 |

Grade boundaries were A=16-18, B=14-15, C=12-13, D=10-11, and F<10. A sample was treated as passing when total >= 14 and no blocking issue was identified.

## 3.x.2 Frozen 30-Sample Result

In the frozen 30-sample setting, manual scoring showed:

| Metric | Value |
|---|---:|
| sample_count | 30 |
| total_sum | 462 |
| average | 15.40 |
| median | 15 |
| min | 14 |
| max | 17 |
| A_count | 14 |
| B_count | 16 |
| C/D/F_count | 0 |
| pass_count | 30 |
| below14_count | 0 |
| blocking_issue_count | 0 |

At the phase level, the structural layer and scoring layer did not identify blocking issues in this frozen 30-sample setting.

## 3.x.3 Non-Blocking Observations

Several observations were retained for transparent reporting:

- QV3_022: retry-fixed initial invalid evidence ID; final evidence IDs were valid.
- P30_NEW_04: `over_control_expression` observation; retained as safety-boundary note.
- QV3_014: evidence-boundary weakness in a no-retrieval calibration context.
- QV3_025: evidence overuse and typo-like wording observation.
- P30_NEW_03: threshold-edge / overgeneralization observation.

These observations did not produce below14 scores or blocking issues, but they should remain visible in interpretation.

## 3.x.4 Suggested Cautious Wording

Recommended wording:

> In the frozen 30-sample setting, manual scoring showed that all 30 samples met the v3.1 pass threshold. The API structural check and manual scoring did not identify a blocking issue in this stage.

Also recommended:

> These results are phase-level observations and should be further validated with larger sample sets, independent hold evaluation, and additional baseline comparisons.

## 3.x.5 Limitation And Boundary

This frozen 30-sample result should not be described as final proof of method stability. It should not be used to claim real production availability, automatic feeding-control validation, or superiority over all baselines. Larger samples, independent validation, and baseline comparison remain necessary before stronger claims can be made.
