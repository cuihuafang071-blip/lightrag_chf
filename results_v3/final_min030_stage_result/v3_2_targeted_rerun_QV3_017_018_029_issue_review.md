# v3.2 Targeted Rerun QV3_017/QV3_018/QV3_029 Issue Review

## Issue Summary

The targeted rerun could not be executed.

Blocking issue:
- Required API environment variables were missing from the current shell.
- Reading `.env` is forbidden in this task.
- Dry-run is also forbidden.

## Boundary Status

No model answers were generated, so no answer-level issue review can be performed for:
- QV3_017 pH wording.
- QV3_018 ammonia diagnosis boundary.
- QV3_029 water exchange/treatment recovery boundary.

## Preflight Boundary Observations

- The target-only input contains exactly QV3_017, QV3_018 and QV3_029.
- The root `aquaculture_questions_v3.tsv` does not contain these IDs.
- The target rows were recovered from the existing hold5 runner-compatible TSV into a new target-only TSV.
- No full hold5 run was started.
- No frozen30, baseline, no-retrieval, structured-path or larger-sample run was started.

## Risk Assessment

No output-level forbidden wording risk was observed because there was no output.

Execution risk remains:
- Starting the API runner without environment variables would fail.
- Starting it without `--skip-dotenv` would read `.env`, which is forbidden.

## Recommended Resolution

To run the targeted rerun in a later turn, provide authorization that either:
- Allows use of already exported environment variables after they are set outside this session, with `--skip-dotenv`; or
- Explicitly authorizes loading the project `.env` for the runner without displaying secrets.

Do not run full hold5, frozen30, baseline, no-retrieval, structured-path or larger-sample evaluation.
