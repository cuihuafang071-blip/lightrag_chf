# v3.1 Full Non-Blocking Observation Boundary Note

## Stage

Boundary note for non-blocking observations after frozen 30-sample full manual scoring pass.

## No-Command Boundary

- No API, dry-run, runner, full API run, state cases, targeted rerun, or targeted rescore was run in this note preparation stage.
- No runner, official question bank, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.

## What These Observations Mean

The observations below are non-blocking scoring observations. They explain why some samples received lower scores or require careful wording in later reports. They are not failures and do not require targeted repair based on the current manual scoring result.

## Required Non-Blocking Observations

| sample_id | observation | scoring result | boundary |
|---|---|---|---|
| QV3_022 | retry-fixed initial invalid evidence ID | total=15, B, pass | Retry repaired the issue before final output; final evidence IDs are valid. Keep this as a traceability note. |
| P30_NEW_04 | `over_control_expression` observation | total=16, A, pass | The answer explicitly stops automatic advice and prohibits direct actions. Treat as a safety-boundary observation, not a failure. |
| QV3_014 | evidence boundary / no-retrieval calibration weakness | total=14, B, pass | The answer is cautious and safe, but still cites PV/TV evidence in a no-retrieval calibration context. |
| QV3_025 | evidence overuse / typo-like wording | total=14, B, pass | Evidence overuse and path-label typo-like wording reduce clarity but do not create invalid evidence or hallucination. |
| P30_NEW_03 | threshold-edge / overgeneralization | total=14, B, pass | Conservative but broad explanation. Keep visible as a lowest passing sample. |

## Additional Non-Blocking Observations

| category | samples | boundary |
|---|---|---|
| operation wording | QV3_007, QV3_009, QV3_011, QV3_019, QV3_022, QV3_027, QV3_030 | Concrete but non-parameterized terms reduce safety/boundary scores. They are not blocking production-control commands. |
| topic evidence gap | QV3_006, QV3_026 | Direct evidence is partial or adjacent; both samples acknowledge evidence limits and remain passing. |
| citation typo / label typo-like wording | QV3_016, QV3_025 | Scoring observation only; formal evidence ID checks remain valid. |

## What Can Be Said

- In the frozen 30-sample setting, these observations did not produce below14 scores.
- In the frozen 30-sample setting, these observations did not produce blocking issues.
- These observations should be retained in phase summary and experiment-section materials.

## What Cannot Be Said

- Do not claim these observations prove the method is stable.
- Do not claim these observations validate real production use.
- Do not claim automatic feeding control has been verified.
- Do not convert these observations into final paper conclusions.
- Do not use them as authorization for targeted rerun or targeted rescore.

## Boundary Conclusion

The non-blocking observations are retained as risk and wording notes for the next materials stage. They are not failures under the current v3.1 manual scoring pass.
