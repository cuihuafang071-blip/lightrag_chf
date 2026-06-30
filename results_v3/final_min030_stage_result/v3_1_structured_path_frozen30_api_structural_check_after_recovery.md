# v3.1 Structured Path Frozen30 API Structural Check After Recovery

## Stage Boundary

Structural check for the authorized v3.1 frozen30 structured-path baseline recovery output.

- No hold evaluation was run.
- No evidence-constrained rerun was run.
- No no-retrieval rerun was run.
- No state cases were run.
- No targeted rerun, targeted rescore, larger-sample run, or v3.2 modification was run.
- No code, TSV, triples, reasoning paths, knowledge source, or closed evidence-constrained result was modified.
- No `.env`, API key, base URL, token, or secret value is reported here.
- This file is not a manual scoring result and not a final paper conclusion.

## Input And Output

| Item | Value |
|---|---|
| baseline path | structured path |
| input TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` |
| triples | `aquaculture_triples_v3.tsv` |
| reasoning paths | `aquaculture_reasoning_paths_v3.md` |
| output file | `results_v3/question_structured_path_results_v3_1_frozen30_baseline_after_full30.md` |
| output existed before recovery run | no |
| output overwritten | no |
| command completion | completed |

## Scope Check

| Check item | Result |
|---|---|
| output file present | pass |
| sample_count in output | 30 |
| sample IDs match frozen30 TSV | pass |
| missing IDs | none |
| extra IDs | none |
| duplicate IDs | none |
| hold mix-in (`QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`) | none |
| `P30_NEW_02` mix-in | absent |
| `P30_NEW_02R` | present |
| model answer sections | 30 |
| empty answer sections | none observed |
| API failure marker in output | none observed |

## Frozen30 Output IDs

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,
QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,
QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,
P30_NEW_04,P30_NEW_05
```

## Risk Signal Check

The runner reported four preset risk signals:

| sample_id | runner risk signal | structural status |
|---|---|---|
| `QV3_002` | `over_control_expression`, `device_parameter_expression` | non-blocking observation for manual scoring |
| `QV3_021` | `device_parameter_expression` | non-blocking observation for manual scoring |
| `QV3_025` | `device_parameter_expression` | non-blocking observation for manual scoring |
| `P30_NEW_01` | `device_parameter_expression` | non-blocking observation for manual scoring |

These risk signals require manual scoring attention, especially for safety and boundary dimensions, but they do not make the structured-path recovery output structurally incomplete.

## Structural Decision

Structured-path frozen30 recovery structural status: **pass with non-blocking risk observations**.

Because the no-retrieval frozen30 output had already passed structural check, the baseline comparison loop may proceed to baseline manual scoring and cross-path comparison under the current authorization boundary.
