# v3.1 full exclusion and hold policy frozen

## 1. Scope

This file freezes the exclusion, hold, replacement, and source-labeling policy for the v3.1 future full sample manifest after user confirmation.

## 2. No-command statement

This policy freeze did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Hold policy

Hold policy: `exclude_hold`.

Excluded hold IDs:

- `QV3_017`
- `QV3_018`
- `QV3_020`
- `QV3_028`
- `QV3_029`

These hold IDs are not included in the frozen 30-row manifest. They must not be silently mixed into future full preparation or execution.

## 4. Replacement exclusion

Replacement exclusion: `P30_NEW_02` is excluded.

`P30_NEW_02` is not included in the frozen manifest and must not be introduced unless a later user authorization explicitly changes the replacement policy.

## 5. Replacement inclusion

Replacement inclusion: `P30_NEW_02R` is included as a candidate-derived replacement.

Frozen label:

- sample_id: `P30_NEW_02R`
- question_status: `replacement_new`
- source_type: `candidate_tsv_only_replacement`
- reporting label: candidate-derived replacement for excluded `P30_NEW_02`

`P30_NEW_02R` must not be described as an unqualified official question bank row.

## 6. Candidate-only reporting boundary

Candidate-only rows are allowed into the future full manifest by user confirmation, but they must retain candidate-derived source labels:

`QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`

These rows must not be written as official question bank rows.

## 7. Official-overlap reporting boundary

Official-overlap rows are:

`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015`

These rows may be labeled `official_overlap + candidate_tsv`. This label means they overlap with the checked official question bank and were also present in the candidate TSV. It does not authorize full execution by itself.

## 8. Full authorization boundary

Full is still unauthorized. This file freezes sample exclusion and reporting policy only. It does not authorize dry-run, API execution, runner execution, full execution, state cases, or manual scoring.
