# v3.1 full runner-compatible TSV preparation after manifest freeze

## 1. Current phase

Current phase name: `v3.1 full dry-run execution input preparation after manifest freeze`.

This file documents the runner-compatible input TSV prepared from the frozen v3.1 future full sample manifest. It is input preparation only. It is not dry-run execution, not API execution, not runner execution, not full execution, not state cases, and not manual scoring.

## 2. Command boundary statement

No experimental command was run. No API, dry-run, runner, full, state cases, manual scoring, or Python runner command was executed. Static read/copy/check shell commands were used only to prepare and verify the input file. No code, official question bank, triples, reasoning paths, or knowledge source was modified. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output.

## 3. Input and output files

| item | path | status |
|---|---|---|
| frozen manifest | `results_v3/final_min030_stage_result/v3_1_full_sample_manifest_frozen.md` | source of frozen sample IDs and labels |
| source TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` | read-only source |
| derived full TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` | newly created runner-compatible input |

## 4. Derivation rule

The derived full TSV preserves the same 30 sample rows and columns as the patched 30q candidate TSV because the frozen manifest confirmed the same 30 final sample IDs. No sample row was added, removed, or edited during derivation.

The TSV remains a runner input file. Official-overlap and candidate-only reporting labels are preserved in the frozen manifest and check documents; they are not rewritten into the runner TSV as new columns.

## 5. Frozen boundary retained

| boundary_item | frozen_state |
|---|---|
| sample_count | 30 |
| hold policy | `exclude_hold` |
| hold IDs | `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` excluded as sample IDs |
| replacement exclusion | `P30_NEW_02` excluded |
| replacement inclusion | `P30_NEW_02R` included |
| official-overlap label count | 15 |
| candidate-only / candidate-derived label count | 15 |

## 6. Runner compatibility note

The runner reads question records with `--questions` and uses `question_id` as the sample ID field. The derived TSV contains `question_id` and `question` fields. The runner treats `dataset_split` and `difficulty` as optional visible fields, so the absence of those columns in this candidate-derived TSV does not by itself block dry-run preparation.

## 7. Authorization boundary

The derived TSV can be used only after separate user authorization for full dry-run execution. It does not authorize dry-run, API execution, runner execution, full execution, state cases, or manual scoring.
