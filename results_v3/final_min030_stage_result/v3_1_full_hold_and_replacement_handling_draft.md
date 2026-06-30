# v3.1 full hold and replacement handling draft

## 1. Scope

This file drafts hold-question and replacement handling for a possible future v3.1 full manifest. It does not authorize full, dry-run, API execution, runner execution, state cases, or manual scoring.

## 2. No-command statement

This draft did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Hold question list

The hold IDs to track for this stage are:

| hold_sample_id | observed_in_checked_patched_candidate_tsv | observed_in_checked_official_question_bank | draft_status |
|---|---|---|---|
| `QV3_017` | no | no | hold; keep excluded by default |
| `QV3_018` | no | no | hold; keep excluded by default |
| `QV3_020` | no | no | hold; keep excluded by default |
| `QV3_028` | no | no | hold; keep excluded by default |
| `QV3_029` | no | no | hold; keep excluded by default |

## 4. Default hold handling recommendation

Default recommendation: keep hold questions excluded from the proposed full manifest unless the user explicitly authorizes one of the following policies:

| policy | meaning | authorization requirement |
|---|---|---|
| `exclude_hold` | Hold questions remain reserved and are not used in full. | default; still should be confirmed |
| `separate_hold_eval` | Hold questions are evaluated in a separately named hold-stage analysis. | requires user authorization and separate output names |
| `include_with_label` | Hold questions are included in the full sample set with explicit hold labels. | requires user authorization and reporting boundary |

Hold questions must not be silently mixed into the full sample set.

## 5. Specific hold decisions to confirm

| hold_sample_id | draft recommendation | required user confirmation |
|---|---|---|
| `QV3_017` | keep hold / exclude from default full manifest | confirm `exclude_hold` or choose another policy |
| `QV3_018` | keep hold / exclude from default full manifest | confirm `exclude_hold` or choose another policy |
| `QV3_020` | keep hold / exclude from default full manifest | confirm `exclude_hold` or choose another policy |
| `QV3_028` | keep hold / exclude from default full manifest | confirm `exclude_hold` or choose another policy |
| `QV3_029` | keep hold / exclude from default full manifest | confirm `exclude_hold` or choose another policy |

## 6. P30 replacement handling

| item | observed_state | draft handling |
|---|---|---|
| `P30_NEW_02` | not observed in checked patched candidate TSV, original candidate TSV, or official question bank | exclude by default; do not silently introduce |
| `P30_NEW_02R` | observed in patched and original 30q candidate TSV as `replacement_new` | proposed replacement row; include only if user confirms replacement mapping |
| replacement relation | phase summary states `P30_NEW_02` was not mixed in and `P30_NEW_02R` was included | preserve this relation in any future manifest |

## 7. P30_NEW_02R inclusion draft

Draft recommendation: include `P30_NEW_02R` only as a candidate-derived replacement row if the final manifest explicitly records:

- `P30_NEW_02` is excluded;
- `P30_NEW_02R` is included;
- the source type is `candidate_tsv_only_replacement`;
- the replacement relation is reported;
- the row remains subject to final user confirmation.

## 8. P30_NEW_02 exclusion draft

Draft recommendation: exclude `P30_NEW_02` from the future full manifest unless the user supplies a separate source and explicitly authorizes its inclusion. It must not be inferred, recreated, or mixed in based on `P30_NEW_02R`.

## 9. Boundary statement

This hold/replacement draft only prepares handling rules. It does not finalize the full sample set and does not authorize full dry-run or full execution.
