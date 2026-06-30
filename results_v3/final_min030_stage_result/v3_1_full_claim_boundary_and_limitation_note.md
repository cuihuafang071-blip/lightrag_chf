# v3.1 Full Claim Boundary And Limitation Note

## Stage

Claim boundary and limitation note for v3.1 frozen 30-sample full setting closure package.

## Boundary

- No experiment command was run in this closure stage.
- No code, TSV, runner, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- This note is not a final paper conclusion.

## Can Claim

- The v3.1 frozen 30-sample setting has completed a stage-level loop.
- API structural check passed for the frozen 30-sample output.
- Manual scoring was completed for 30 samples.
- 30/30 samples passed manual scoring under the v3.1 rubric.
- below14_count=0.
- blocking_issue_count=0.
- Non-blocking observations were retained for later reporting.

## Cannot Claim

- The whole project is complete.
- The method is stable or generally reliable.
- The evidence-constrained path is stable.
- The system is ready for real production use.
- Automatic feeding control has been validated.
- The method is superior to all baselines.
- The current stage result is a final paper conclusion.
- The result can be directly generalized beyond the frozen 30-sample setting.

## Limitation Notes

- The sample count is 30 and should be described as a frozen 30-sample setting.
- Candidate-derived rows remain candidate-derived and should not be reported as official question-bank rows.
- `P30_NEW_02R` is a candidate-derived replacement; `P30_NEW_02` remains excluded.
- Non-blocking observations remain important for transparent reporting.
- Baseline comparison, independent hold evaluation, and larger sample expansion remain future validation needs.

## Recommended Wording

Recommended:

> In the frozen 30-sample setting, API structural check passed and manual scoring showed 30/30 passing samples, with below14_count=0 and blocking_issue_count=0.

Not recommended:

> The method is stable and ready for production deployment.

## Boundary Conclusion

The current result supports stage closure and cautious experiment-material drafting. It does not support final claims about stability, deployment, automatic control, or superiority over baselines.
