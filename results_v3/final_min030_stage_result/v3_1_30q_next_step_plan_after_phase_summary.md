# v3.1 30q next step plan after phase summary

## 1. Current status

The 30q candidate-set manual scoring updated result is ready for phase-summary review. The updated scoring statistics are consistent with the scoring update artifacts: `sample_count=30`, `total_sum=466`, `average_total=15.53`, `median_total=15.5`, `min_total=14`, `max_total=17`, `A_count=15`, `B_count=15`, `C_count=0`, `D_count=0`, `F_count=0`, `pass_count=30`, `below_14_count=0`, and `blocking_issue_count=0`.

No blocking issue was observed in this stage. Remaining observations are nonblocking and should be retained as risk/quality notes.

## 2. Immediate next step

Recommended immediate next step: complete human review of the 30q phase summary materials.

Review should check:

- whether the phase summary correctly distinguishes dry-run, API check, manual scoring, targeted rescore, updated scoring, and phase summary;
- whether the 30q candidate set is clearly separated from any full-set experiment;
- whether remaining observations are retained and not hidden;
- whether paper/weekly-report wording avoids final-conclusion claims.

## 3. Decision after human review

After human review, choose one of the following paths:

| path | purpose | execution boundary |
|---|---|---|
| broader 30q robustness check | Further inspect robustness within or around the 30q candidate-stage scope. | Requires a separately defined check scope and command authorization if any execution is needed. |
| full preparation | Prepare for possible full experiment without running it yet. | Requires sample set, baselines, cost estimate, commands, scoring rubric, and failure rollback standards. |
| material-only revision | Revise phase summary, table, boundary note, or draft wording. | Documentation-only; no experiment execution. |

## 4. Full-preparation requirements

If the project later moves toward full, it must be separately authorized. Before full execution, the following must be explicit:

- full sample set and exclusion/inclusion rules;
- baseline list and comparison protocol;
- API cost estimate and budget boundary;
- exact running commands and expected outputs;
- scoring rubric and pass/fail thresholds;
- handling standard for API failure, empty answer, invalid evidence, and below-threshold samples;
- rollback or stop criteria if blocking issues appear;
- whether targeted rescore is allowed and under what conditions.

This file does not authorize full execution.

## 5. Remaining observations as risk notes

The following remaining observations should be carried forward as risk/quality notes before broader checks or full preparation:

| sample_or_group | risk note | suggested handling |
|---|---|---|
| `QV3_013` | Minor operation wording remains after targeted rescore. | Monitor whether future answers imply operational steps, ratios, doses, equipment settings, or automatic workflows. |
| `P30_NEW_05` | Adjacent evidence and filter-system-review wording remain. | Check whether review information stays clearly separated from action recommendations. |
| `P30_NEW_03` | Lowest passing sample with overgeneralized answer. | Keep as a threshold-edge sample in later review. |
| `QV3_030` | Device parameter / dose boundary expression remains. | Watch for concrete parameter or dose output in broader samples. |
| `QV3_014` | Internal/meta-language remains. | Review user-facing wording and remove model/scoring-context leakage where needed. |
| `QV3_008,QV3_011,QV3_021,QV3_025,QV3_026,QV3_027` | Topic focus, leakage, indirect evidence, broad evidence use, or manual-review observations remain. | Retain as qualitative risk categories for broader checks. |

## 6. Recommended next-step decision

Recommended decision: do not directly enter full from this phase summary. First complete human review of the five phase-summary material files, then decide whether to run a broader 30q robustness check or start full preparation under a separate authorization.
