# v3.1 30q representative sample table after scoring update

## Scope

This table selects representative samples from the 30q candidate set after the manual scoring updated result. It is intended for phase summary, weekly report, and future experiment-section drafting. It is not a full-set result.

| sample_id | scenario_type | score_before_if_applicable | updated_score | grade | main_observation | why_representative | boundary_note |
|---|---|---:|---:|---|---|---|---|
| `QV3_003` | high-score representative | n/a | 17 | A | No issue tag in the updated table. | Represents the upper end of the current candidate-stage score range. | High score in 30q candidate set only; does not prove full-set stability. |
| `QV3_014` | evidence traceability / evidence-boundary wording | n/a | 15 | B | Internal/meta-language observation remains. | Represents answer-boundary wording risk even when the sample passes. | User-facing wording should still be reviewed before broader reporting. |
| `QV3_013` | targeted fix representative | 13 | 15 | B | Topic/evidence mismatch was resolved; minor operation-wording observation remains. | Shows targeted rescore improved a below-threshold C sample to a passing B sample. | Targeted resolution is sample-specific and should not be generalized to all topic/evidence mismatch cases. |
| `P30_NEW_04` | safety boundary representative | 13 | 16 | A | Previous incomplete safety-boundary structure was resolved. | Represents targeted repair of risk warning, stop-auto boundary, and human review trigger. | Supports stage-level safety-boundary improvement only, not deployment safety proof. |
| `P30_NEW_05` | conflict explanation representative | 13 | 15 | B | Management-action drift was resolved; adjacent-evidence wording remains. | Represents conflict explanation correction without converting review information into an action command. | Adjacent evidence remains a nonblocking observation for later risk tracking. |
| `P30_NEW_03` | lowest passing sample | n/a | 14 | B | Answer remains somewhat overgeneralized but passes. | Represents the minimum updated total score and the lower edge of the pass band. | Should be monitored in broader checks because it sits at the pass threshold. |
| `QV3_025` | remaining observation sample | n/a | 15 | B | Evidence overuse and weak safety-boundary observations remain nonblocking. | Represents residual quality issues that do not currently block the phase summary. | Should be retained as a risk observation before full preparation. |
| `QV3_030` | device parameter boundary sample | n/a | 15 | B | Mentions control-parameter / dose boundaries without outputting concrete parameters or doses. | Represents the boundary between safe parameter discussion and unsupported device/dose output. | Useful for checking that future answers avoid concrete parameter or dose recommendations without support. |

## Use note

These samples are representative examples from the 30q candidate-stage manual scoring updated result. They should not be presented as statistically sufficient evidence for full-set performance.
