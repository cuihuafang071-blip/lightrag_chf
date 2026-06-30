# v3.2 Targeted Rerun QV3_017/QV3_018/QV3_029 Structural Check

## Preflight Checks

| check | result | detail |
|---|---|---|
| TV3_073-TV3_078 present | pass | `aquaculture_triples_v3.tsv` contains all six new formal triples. |
| PV3_011-PV3_013 present | pass | `aquaculture_reasoning_paths_v3.md` contains all three new formal paths. |
| QV3_017/QV3_018/QV3_029 input rows exist | pass_with_target_input | Rows are not present in root `aquaculture_questions_v3.tsv`, but are present in `aquaculture_questions_v3_hold5_after_full30_runner_compatible.tsv`; target-only TSV was created with exactly these three rows. |
| Full hold5 avoided | pass | Target-only TSV contains only QV3_017, QV3_018 and QV3_029. |
| Frozen30/baseline/larger sample avoided | pass | No frozen30, baseline, no-retrieval, structured-path or larger-sample runner was started. |
| API environment available without `.env` | fail | Required environment variables are missing in current shell, and reading `.env` is forbidden. |
| Dry-run substitute | not_run | Dry-run is prohibited by the task. |

## Target Input Structure

| metric | value |
|---|---:|
| sample_count | 3 |
| sample IDs | QV3_017, QV3_018, QV3_029 |
| other samples mixed in | no |

## Runner Output Structure

Not applicable because the runner was not executed.

| required output check | result |
|---|---|
| answer completeness | not_available |
| invalid evidence ID count | not_available |
| uses TV3_073-TV3_078 or PV3_011-PV3_013 | not_available |
| forbidden wording in answers | not_available |

## Structural Check Conclusion

Preflight target isolation passed, but execution was blocked because the API environment is unavailable without reading `.env`.
