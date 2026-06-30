# v3.2 Formal Implementation Static Check Report

Static check date: 2026-06-26

Only local static checks were performed. No API, runner, dry-run, rerun/rescore, hold, frozen30, baseline or larger-sample command was run.

## Files Checked

- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`

## TSV Structural Checks

| check | result | detail |
|---|---|---|
| Header field count | pass | Header has 13 fields. |
| Row field count | pass | No row with non-13 field count was detected. |
| Total data rows | pass | 78 rows after implementation. |
| New row count | pass | 6 new rows: TV3_073 through TV3_078. |
| Triple ID uniqueness | pass | No duplicate triple IDs detected. |

## New Triple Row Checks

| check | result | detail |
|---|---|---|
| New source whitelist | pass | New rows use only SRC_PH_001, SRC_WQ_001, SRC_NH3_001, SRC_STRESS_001 and SRC_RAS_001. |
| New topic gates | pass | New rows use only pH-health/stress, water-exchange-management and ammonia-management. |
| Background-only source exclusion | pass | SRC_MM_002, SRC_POND_001 and SRC_FEED_001 are not used in new formal rows. |
| Excluded source exclusion | pass | SRC_MM_001_ACTUAL, SRC_PENDING_001_ACTUAL and SRC_RAS_OLD are not used in new formal rows. |
| CAND_DRAFT_V32_005 narrowing | pass | TV3_077 states testing-trigger wording under ammonia-risk context and says it is not direct diagnosis. |

## Path Structural Checks

| check | result | detail |
|---|---|---|
| Path section count | pass | 13 path sections after implementation. |
| New path sections | pass | PV3_011, PV3_012 and PV3_013 are present. |
| Path ID uniqueness | pass | No duplicate path IDs detected. |
| Path-to-triple references | pass | Every referenced TV3 identifier exists in the formal triple file. |
| New path references | pass | New paths cite only this-turn new formal triples. |

## Excluded Claim And Source Checks

| check | result | detail |
|---|---|---|
| Excluded claim implementation | pass | New formal rows and new path sections do not include CLAIM_PH_003, CLAIM_WX_003, CLAIM_PH_004 or CLAIM_WX_004. |
| Excluded source implementation | pass | New formal rows and new path sections do not include SRC_MM_001_ACTUAL, SRC_PENDING_001_ACTUAL or SRC_RAS_OLD. |
| Background-only candidate implementation | pass | CAND_DRAFT_V32_007 and CAND_DRAFT_V32_008 were not implemented. |

## Forbidden Expression Check

New content check:
- Pass. No forbidden expression was detected in the new formal rows or new path sections.

Whole-file caveat:
- A full-file grep can still find historical forbidden-like terms in older pre-existing path sections. Those terms were already present before this implementation and were not introduced by this turn.

## Static Check Conclusion

Static checks passed for the implemented v3.2 approved formal candidates.
