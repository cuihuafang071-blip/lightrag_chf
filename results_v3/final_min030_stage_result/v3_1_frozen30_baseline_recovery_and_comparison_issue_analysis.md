# v3.1 Frozen30 Baseline Recovery And Comparison Issue Analysis

## Boundary

This issue analysis covers the structured-path recovery and the completed frozen30 baseline scoring/comparison. It does not authorize hold evaluation, evidence rerun, no-retrieval rerun, targeted repair, v3.2 changes, or final paper conclusions.

## Recovery Outcome

| Item | Result |
|---|---|
| structured output existed before recovery | no |
| structured recovery command completed | yes |
| structured output created | yes |
| structured sample_count | 30 |
| hold mix-in | none |
| `P30_NEW_02` mix-in | absent |
| `P30_NEW_02R` | present |
| structured blocking issue after recovery | none |

## Baseline Scoring Issues

| Path | Main issue pattern | Blocking |
|---|---|---|
| no-retrieval | Generic explanations without traceable evidence; some action-like wording. | no |
| structured path | Better evidence context but broader evidence use and weaker allowed-ID control. | no |
| evidence-constrained reference | Non-blocking observations remain in sealed scoring, including operation wording and evidence-boundary caveats. | no |

## Samples Requiring Careful Reporting

| sample_id | Reason |
|---|---|
| QV3_009 | No-retrieval score was lowest due safety/boundary weakness. |
| QV3_014 | No-retrieval calibration favors no-retrieval answer; do not overstate EC advantage on every sample. |
| QV3_022 | Evidence-constrained reference includes retry-fixed history; report as non-blocking observation. |
| QV3_025 | Evidence-constrained result only narrowly passes and retains evidence-overuse observations. |
| P30_NEW_03 | All paths remain broad; EC only narrowly passes. |
| P30_NEW_04 | Safety-boundary sample; structured and no-retrieval remain below threshold. |
| P30_NEW_05 | No-retrieval drifts into action-like wording; structured and EC perform better. |

## Claim Boundary

Allowed:

- The structured-path baseline was recovered and passed structural check.
- Frozen30 manual scoring was completed for no-retrieval and structured baselines.
- A frozen30 cross-path comparison table was prepared using sealed evidence-constrained scoring as reference.

Not allowed:

- Claim the method is stable.
- Claim final superiority beyond this frozen30 scoring table.
- Claim production readiness.
- Claim automatic feeding-control validation.
- Modify sealed v3.1 evidence-constrained results based on baseline outcomes.
