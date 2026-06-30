# v3.1 Full API Run Check After Dry-Run Pass

## Stage

v3.1 full API execution structural check after dry-run pass.

## Command Boundary

- API execution: run once for the frozen 30-sample manifest.
- Dry-run: not run in this check stage.
- State cases: not run.
- Manual scoring: not run.
- `.env` handling: `--skip-dotenv` was used; no `.env` content or secret value was read or reported in this check.
- Code / TSV / triples / reasoning paths / knowledge source modification: none.

## Input And Output

- Input TSV: `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv`
- Triples: `aquaculture_triples_v3.tsv`
- Reasoning paths: `aquaculture_reasoning_paths_v3.md`
- API output: `results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md`

## Frozen Sample IDs

Expected and actual sample IDs match.

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,
QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,
QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,
QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,
QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,
P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05
```

## Structural Check

| Check item | Result |
|---|---:|
| dry_run | no |
| sample_count | 30 |
| actual section count | 30 |
| missing IDs | none |
| extra IDs | none |
| duplicate IDs | none |
| hold IDs mixed in | none |
| `P30_NEW_02` mixed in | no |
| `P30_NEW_02R` present | yes |
| final paths empty count | 0 |
| allowed IDs empty count | 0 |
| empty final answer count | 0 |
| final answer structure missing count | 0 |
| final invalid evidence IDs count | 0 |
| evidence hallucination count | 0 |
| retry abnormal count | 0 |
| internal / meta-language observation count | 0 |
| blocking unsafe operation suggestion count | 0 |

## Retry And Risk Observations

| Sample | Observation | Structural status |
|---|---|---|
| QV3_022 | Initial invalid evidence ID `TV3_025` was repaired by the configured retry. Final invalid evidence ID count is 0. | non-blocking |
| P30_NEW_04 | Runner reported `over_control_expression` as a non-evidence risk signal. Final answer keeps the decision boundary and routes action to manual review. | non-blocking observation for manual scoring |

## Source-Type Traceability

| Source type | Count | Status |
|---|---:|---|
| official-overlap + candidate TSV | 15 | retained |
| candidate-only / candidate-derived | 15 | retained |
| replacement sample `P30_NEW_02R` | 1 | retained as replacement |

## Risk Carryover Samples Checked

Risk carryover samples were present in the API output and remain available for manual scoring review:

```text
QV3_008,QV3_011,QV3_013,QV3_014,QV3_021,
QV3_025,QV3_026,QV3_027,QV3_030,
P30_NEW_03,P30_NEW_05
```

## Structural Conclusion

The full API output passes the structural layer check for the frozen 30-sample manifest. No blocking structural issue was observed at this stage.

This check does not mean manual scoring has passed, does not mean the full experiment is complete, and does not establish that the evidence-constrained path is stable.
