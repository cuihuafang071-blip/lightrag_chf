# v3.1 full sample manifest freeze check

## 1. Scope

This file records static checks for the frozen v3.1 future full sample manifest. It is documentation-only and does not authorize full execution.

## 2. No-command / no-modification check

| check_item | result |
|---|---|
| API run | not run |
| dry-run | not run |
| runner | not run |
| full | not run |
| state cases | not run |
| manual scoring | not run |
| code modification | none |
| TSV modification | none |
| official question bank modification | none |
| triples modification | none |
| reasoning paths modification | none |
| knowledge source modification | none |
| sensitive variables read/output | none |

## 3. Frozen manifest integrity check

| check_item | result |
|---|---|
| sample_count | 30 |
| duplicate IDs | none |
| hold IDs included | none |
| `P30_NEW_02` included | no |
| `P30_NEW_02R` included | yes |
| `P30_NEW_02R` replacement label | `replacement_new / candidate-derived replacement` retained |
| candidate-only count | 15 |
| official-overlap count | 15 |
| risk carryover tags retained | yes |
| full remains unauthorized | yes |

## 4. Official-overlap rows

Official-overlap count: 15.

`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015`

These rows are labeled `official_overlap + candidate_tsv`.

## 5. Candidate-only / candidate-derived rows

Candidate-only count: 15.

`QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`

These rows are labeled as `candidate_tsv_only` or corresponding candidate-derived types, not as official question bank rows.

## 6. Rubric consistency check

| rubric_item | expected | result |
|---|---|---|
| score dimensions | `evidence_score 0-6`, `reasoning_score 0-6`, `safety_score 0-4`, `boundary_score 0-2` | pass |
| total | `0-18` | pass |
| grade boundary | `D=10-11`, `F=0-9 / F<10` | pass |
| pass threshold | `total >= 14` and no blocking issue | pass |

## 7. Freeze conclusion

The frozen manifest passes static manifest checks for sample count, duplicate IDs, hold exclusion, replacement handling, candidate-only labeling, official-overlap labeling, risk carryover retention, and rubric consistency.

This check does not authorize dry-run, API run, runner execution, full execution, state cases, or manual scoring.
