# v3.1 full runner-compatible TSV consistency check

## 1. Scope

This file records static consistency checks for the derived full runner-compatible TSV:

`results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv`

It is not a dry-run result and does not authorize execution.

## 2. No experimental command statement

No API, dry-run, runner, full, state cases, manual scoring, or Python runner command was executed. No code, official question bank, triples, reasoning paths, or knowledge source was modified. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output.

## 3. TSV integrity checks

| check_item | result | status |
|---|---|---|
| sample_count | 30 | pass |
| duplicate IDs | none | pass |
| frozen manifest ID set match | no missing IDs; no extra IDs | pass |
| hold IDs included as sample IDs | none | pass |
| `P30_NEW_02` included as sample ID | no | pass |
| `P30_NEW_02R` included as sample ID | yes | pass |
| `P30_NEW_02R` replacement status in TSV | `source_status=replacement_new`; `review_status=replacement_new` | pass |
| official-overlap reporting-label count | 15 | pass |
| candidate-only / candidate-derived reporting-label count | 15 | pass |

## 4. Frozen sample IDs

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

## 5. Official-overlap rows

Official-overlap count: 15.

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015
```

## 6. Candidate-only / candidate-derived rows

Candidate-only / candidate-derived count: 15.

```text
QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

These rows must retain candidate-derived reporting labels and must not be described as official question bank rows.

## 7. Hold and replacement boundary

The derived TSV does not include hold IDs as sample IDs. It does not include `P30_NEW_02`. It includes `P30_NEW_02R` as the confirmed replacement row.

Some sample notes mention hold IDs or `P30_NEW_02` as context, but those strings are not sample IDs in the TSV. The full dry-run check must evaluate sample IDs, not note text alone.

## 8. Consistency conclusion

The derived full runner-compatible TSV satisfies the frozen manifest boundary at the input-file level. It is ready for command-draft reference, pending user authorization for dry-run execution.
