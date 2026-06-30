# v3.1 30q boundary note after scoring update

## 1. What can be said now

- The 30q candidate-set manual scoring updated result contains 30 complete samples.
- The candidate set consists of sanity25 25 questions plus 5 newly added questions.
- Hold questions were not mixed into this 30q candidate set.
- `P30_NEW_02` was not mixed in, and `P30_NEW_02R` was included.
- Targeted rescore results for `QV3_013`, `P30_NEW_04`, and `P30_NEW_05` were merged into the updated scoring table.
- The updated scoring statistics are: `sample_count=30`, `total_sum=466`, `average_total=15.53`, `median_total=15.5`, `min_total=14`, `max_total=17`, `A_count=15`, `B_count=15`, `C_count=0`, `D_count=0`, `F_count=0`, `pass_count=30`, `below_14_count=0`, and `blocking_issue_count=0`.
- No blocking issue was observed in this stage.
- Remaining observations are nonblocking and should be retained for later review.

## 2. What cannot be said now

- Do not say that the evidence-constrained path is stable or reliable.
- Do not say that the full experiment has been completed or has passed.
- Do not say that the method has been proven ready for real deployment.
- Do not say that the system forms closed-loop control.
- Do not say that LLM outputs can be automatically fed into operational decisions.
- Do not say that the method is significantly better than all baselines.
- Do not say that the result can be directly generalized to real production.
- Do not write final paper conclusions from this 30q candidate-stage result.

## 3. Recommended wording for paper or weekly report

- "In the 30q candidate-stage manual scoring updated result, all 30 samples passed the manual scoring threshold."
- "No blocking issue was observed in this stage."
- "The result is treated as a phase-level observation for the 30q candidate set."
- "The targeted rescore resolved three below-threshold samples, while several nonblocking observations remain."
- "Further full-set validation, broader scenario coverage, and additional baseline comparisons are still required."

## 4. Prohibited wording for paper or weekly report

- "The evidence-constrained path is stable and reliable."
- "The experiment proves the method can be deployed in real production."
- "The LLM can automatically feed decisions into operations."
- "The full experiment has been completed."
- "The system forms closed-loop control."
- "The method is significantly superior to all baselines."
- "The method can be directly generalized to real production."
- "The 30q candidate set proves final paper conclusions."

## 5. Manual scoring update vs phase summary

| item | manual scoring update | phase summary |
|---|---|---|
| primary purpose | Merge targeted rescore results into the 30q manual scoring table and update statistics. | Organize updated scoring results, remaining observations, representative samples, boundaries, and next-step material. |
| operation type | Scoring-table update based on prior scoring and targeted rescore artifacts. | Documentation and material drafting based on updated scoring artifacts. |
| result scope | Updated 30q candidate-set manual scoring result. | Phase-level interpretation and reusable reporting material. |
| conclusion boundary | Can proceed to 30q phase summary. | Can proceed to human review and next-step planning, not directly to full. |

## 6. 30q candidate set vs full experiment

| item | 30q candidate set | full experiment |
|---|---|---|
| scope | 30 selected candidate-stage questions. | Not yet authorized in this phase-summary step. |
| composition | sanity25 25 questions + 5 newly added questions. | Must be separately defined before execution. |
| current status | Manual scoring updated result complete; no blocking issue observed in this stage. | Not run and not completed. |
| valid claim | Phase-level observation for candidate-stage quality control. | No claim can be made from this file. |
| required before execution | Human review and next-step decision. | Separate authorization, sample set, baselines, API cost, commands, scoring rules, and rollback criteria. |
