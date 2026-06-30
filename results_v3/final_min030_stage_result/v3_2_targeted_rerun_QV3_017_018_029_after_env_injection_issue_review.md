# v3.2 Targeted Rerun QV3_017/QV3_018/QV3_029 After Env Injection Issue Review

## Blocking Issue

The required API environment variables are still missing in the current execution shell.

Because the task forbids `.env` access and forbids outputting secret values, the runner was not launched.

## Checks Completed

- Confirmed TV3_073-TV3_078 exist.
- Confirmed PV3_011-PV3_013 exist.
- Confirmed target-only TSV contains exactly QV3_017, QV3_018 and QV3_029.
- Confirmed the requested output filenames did not exist before this report.

## Checks Not Available

No model output exists, so these could not be reviewed:
- QV3_017 use of PV3_011 / TV3_073-TV3_074.
- QV3_018 use of PV3_013 / TV3_077-TV3_078.
- QV3_029 use of PV3_012 / TV3_075-TV3_076.
- Invalid evidence IDs.
- Forbidden wording in answers.

## Recommended Fix

Inject the required variables into the exact shell/session used by this tool invocation, or explicitly authorize a safe `.env` loading policy that does not print secrets. Then rerun only the target-only TSV with `--skip-dotenv` if environment variables are available.
