# v3.1 full dry-run preparation readiness after manifest freeze

## 1. Scope

This file records readiness after freezing the v3.1 future full sample manifest. It decides whether the project can move to human review for full dry-run command preparation, not whether any command can be executed.

## 2. No-command statement

This readiness step did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Readiness checks

| check_item | result |
|---|---|
| frozen manifest complete | yes |
| sample_count | 30 |
| hold policy confirmed | yes; `exclude_hold` |
| replacement mapping confirmed | yes; exclude `P30_NEW_02`, include `P30_NEW_02R` |
| duplicate IDs | none |
| unresolved sample IDs | none for manifest freeze |
| candidate-only labeling | confirmed and retained |
| official-overlap labeling | confirmed and retained |
| risk carryover tags | retained |
| full authorization | still unauthorized |

## 4. Dry-run command preparation decision

Decision: `Can proceed to human review for full dry-run command preparation, not full execution.`

This decision means the frozen manifest is complete enough to support a later documentation-only dry-run command preparation step. It does not authorize running dry-run commands.

## 5. Required boundary for next step

The next step, if requested, must be a separate authorization for full dry-run command preparation. That step may draft commands, expected inputs, expected outputs, and safety checks, but still must not execute dry-run unless the user explicitly authorizes execution in a later step.

## 6. Still forbidden from this decision

- Do not directly run full dry-run.
- Do not run API.
- Do not run runner.
- Do not run full.
- Do not run state cases.
- Do not run manual scoring.
- Do not claim full has been authorized, run, or passed.
- Do not claim the evidence-constrained path is stable.
- Do not write final paper conclusions.

## 7. Conclusion

The frozen manifest is ready for human review of possible full dry-run command preparation. It is not ready for command execution, full execution, or scoring without separate user authorization.
