# v3.1 full dry-run structural check after manifest freeze

## 1. Current phase

Current phase name: `v3.1 full dry-run execution after input resolution`.

This file checks the structure of the full dry-run output generated from the frozen manifest input. It is not API execution, not full API run, not state cases, not manual scoring, and not a paper conclusion.

## 2. Execution boundary

The authorized dry-run command was executed with both `--dry-run` and `--skip-dotenv`.

No API execution, non-dry-run runner execution, full API run, state cases, or manual scoring was performed. No runner, official question bank, triples, reasoning paths, knowledge source, or runner-compatible full TSV was modified after input preparation. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output.

## 3. Input / output files

| item | path |
|---|---|
| question TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` |
| triples | `aquaculture_triples_v3.tsv` |
| reasoning paths | `aquaculture_reasoning_paths_v3.md` |
| dry-run output | `results_v3/question_evidence_constrained_results_v3_1_full_dryrun_after_manifest_freeze.md` |

## 4. Command flag check

| check_item | observed |
|---|---|
| `--dry-run` used | yes |
| `--skip-dotenv` used | yes |
| API called | no |
| dry_run metadata | yes |
| output metadata sample count | 30 |

## 5. Sample ID check

Expected frozen sample IDs:

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

Actual sample IDs:

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

| check_item | result |
|---|---|
| sample_count | 30 |
| missing IDs | none |
| extra IDs | none |
| duplicate IDs | none |
| hold IDs mixed in | none |
| `P30_NEW_02` mixed in | no |
| `P30_NEW_02R` present | yes |

## 6. Retrieval / evidence structure check

| check_item | count | status |
|---|---:|---|
| final paths empty count | 0 | pass |
| allowed IDs empty count | 0 | pass |
| invalid evidence IDs count | 0 | pass |
| evidence hallucination count | 0 | pass |
| retry abnormal count | 0 | pass |
| internal/meta-language observation count | 0 | pass |

Note: dry-run placeholder answers contain dry-run control text by design. The check above treats that placeholder as a dry-run marker, not as model-output leakage. No blocking internal language leakage was observed in the structural check layer.

## 7. Label traceability

| label_type | observed_count | observed_ids |
|---|---:|---|
| official-overlap | 15 | `QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015` |
| candidate-only / candidate-derived | 15 | `QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05` |
| candidate-derived replacement | 1 | `P30_NEW_02R` |

## 8. Risk carryover samples checked

Risk carryover sample IDs present in the dry-run output:

```text
QV3_008,QV3_011,QV3_013,QV3_014,QV3_021,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_03,P30_NEW_05
```

The dry-run output includes these samples as structural sections. This is a structural presence check only, not manual scoring.

## 9. Structural check conclusion

The v3.1 full dry-run structural layer passes the defined checks: 30 frozen samples are present, no hold IDs or `P30_NEW_02` are mixed in, `P30_NEW_02R` is present, retrieval paths and allowed IDs are non-empty, invalid evidence IDs and evidence hallucination are not observed, retry status is normal, and no blocking internal language leakage is observed.
