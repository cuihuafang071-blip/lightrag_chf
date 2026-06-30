# v3.1 full manifest readiness decision

## 1. Scope

This file records the readiness decision after drafting the v3.1 full sample manifest materials. It is not a full result, not a dry-run result, not an API result, not a runner result, and not manual scoring.

## 2. No-command statement

This readiness decision did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Readiness checks

| check_item | observed_state | decision |
|---|---|---|
| manifest draft completeness | 30 proposed rows drafted from patched candidate TSV | draft complete, but not final |
| final sample IDs confirmed | not yet user-confirmed | not ready |
| unresolved samples | yes; all final inclusion decisions need confirmation; candidate-only and partial-readiness rows need review | not ready |
| duplicate IDs | no duplicate IDs observed in checked patched candidate TSV, original candidate TSV, or official question bank | pass |
| hold mix-in risk | hold IDs not observed in checked patched candidate TSV or official question bank, but hold policy still needs explicit confirmation | needs confirmation |
| replacement conflict | `P30_NEW_02R` present; `P30_NEW_02` absent; mapping needs explicit final confirmation | needs confirmation |
| candidate-only labeling | 15 candidate-only rows identified | needs user confirmation |
| official question bank labeling | 15 official-overlap rows identified | pass as label, not final inclusion |
| rubric consistency | 6/6/4/2 total-18 rubric and `D=10-11`, `F<10` grade boundary checked in prior patch | pass |
| full authorization | full remains unauthorized | pass |

## 4. Final sample ID status

Final sample IDs are not yet confirmed. The current manifest is a draft based on:

- patched 30q candidate TSV rows;
- official question bank overlap check;
- hold/replacement boundary from phase summary materials;
- risk carryover notes from 30q.

The user must still approve the final inclusion/exclusion list.

## 5. Unresolved samples

Unresolved sample categories:

- all candidate-only rows: `QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`;
- all partial evidence-readiness rows;
- `P30_NEW_02R` replacement handling;
- hold IDs `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`;
- samples with risk carryover tags from 30q.

## 6. Duplicate IDs

No duplicate sample IDs were observed in the checked patched candidate TSV, original candidate TSV, or official question bank.

## 7. Hold and replacement risks

| risk_type | observed_state | required action |
|---|---|---|
| hold mix-in | specified hold IDs are absent from checked candidate and official files | confirm `exclude_hold`, `separate_hold_eval`, or `include_with_label` |
| replacement conflict | `P30_NEW_02R` is present and `P30_NEW_02` is absent | confirm include/exclude mapping |
| candidate-only reporting | 15 rows are candidate-only relative to checked official question bank | decide whether candidate-only rows can enter future full |

## 8. Full dry-run preparation decision

Decision: `Not ready for full dry-run; needs user confirmation of final sample manifest.`

Reason: final sample IDs, exclusion list, hold policy, and replacement mapping are not yet fully user-confirmed.

If the user later confirms all manifest decisions, the next status could become: `Can proceed to human review for full dry-run command preparation, not full execution.`

## 9. Boundary statement

This decision does not authorize full, dry-run, API execution, runner execution, state cases, or manual scoring. It does not claim full has run or passed. It does not claim the evidence-constrained path is stable.
