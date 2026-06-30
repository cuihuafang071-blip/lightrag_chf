# v3.1 full sample inclusion/exclusion review

## 1. Scope

This file reviews inclusion and exclusion conditions for the v3.1 full sample manifest draft. It is documentation-only and does not authorize full, dry-run, API execution, runner execution, or manual scoring.

## 2. No-command statement

This review did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Inclusion rules

Draft inclusion rules before a future full run:

- include only stable, unique sample IDs;
- include only samples from a confirmed read-only source artifact;
- include official question bank rows only when the official source is confirmed;
- include candidate-only rows only with an explicit candidate-derived label and user confirmation;
- include replacement samples only when the replaced sample is explicitly excluded;
- include hold questions only under a separate user-approved hold policy;
- include samples with partial evidence readiness only if the scoring/traceability risk is accepted and tracked;
- include all final IDs in a frozen manifest before any dry-run preparation.

## 4. Exclusion rules

Draft exclusion rules before a future full run:

- exclude duplicate IDs;
- exclude deprecated or replaced IDs when a replacement is used;
- exclude hold IDs unless the user authorizes `separate_hold_eval` or `include_with_label`;
- exclude ambiguous samples whose wording/source mismatch is unresolved;
- exclude samples whose evidence-source traceability cannot be checked or labeled;
- exclude samples that require modifying `aquaculture_questions_v3.tsv`;
- exclude candidate-only rows from official reporting unless final full scope explicitly permits them.

## 5. Duplicate sample ID check

| artifact | duplicate_check_result |
|---|---|
| patched 30q candidate TSV | no duplicate sample IDs observed |
| original 30q candidate TSV | no duplicate sample IDs observed |
| checked official question bank | no duplicate sample IDs observed |

## 6. Deprecated / replaced sample check

| sample_or_mapping | observed_state | draft handling |
|---|---|---|
| `P30_NEW_02` | not found in checked candidate TSV or official question bank | exclude unless user supplies and explicitly authorizes it; do not silently include |
| `P30_NEW_02R` | found in patched and original 30q candidate TSV as `replacement_new` | proposed candidate-only replacement row; needs user confirmation |
| `QV3_013` | patched candidate TSV has after-round1 patch note | include only as patched candidate row if user confirms |
| `P30_NEW_04` | patched candidate TSV has after-round1 patch note | include only as rewritten candidate row if user confirms |
| `P30_NEW_05` | patched candidate TSV has after-round1 patch note | include only as patched candidate row if user confirms |

## 7. Ambiguous wording / review-risk check

The following rows carry conditional, partial, or manual-review style notes and need user confirmation before full:

| sample_id | review_risk_source | draft handling |
|---|---|---|
| `QV3_002` | evidence overuse / requires manual review | include only with risk tag or revise scope decision |
| `QV3_004` | evidence overuse / requires manual review | include only with risk tag or revise scope decision |
| `QV3_006` | boundary weak / needs rewrite in candidate notes | needs user confirmation |
| `QV3_007` | evidence overuse / requires manual review | include only with risk tag |
| `QV3_008` | topic leakage / topic focus risk | include only with risk tag |
| `QV3_010` | boundary weak / needs rewrite in candidate notes | needs user confirmation |
| `QV3_011` | boundary weak and topic leakage risk | include only with risk tag |
| `QV3_013` | patched topic/evidence direction; targeted fix representative | include only with patched-row confirmation |
| `QV3_016` | evidence overuse / candidate-only | needs user confirmation |
| `QV3_021` | weak topic hints / manual review / indirect evidence risk | include only with risk tag |
| `QV3_027` | requires manual review / multi-factor attribution | include only with risk tag |
| `P30_NEW_01` | partial evidence readiness / new proposal | candidate-only; needs user confirmation |
| `P30_NEW_02R` | replacement_new / partial evidence readiness | replacement mapping must be confirmed |
| `P30_NEW_03` | threshold-edge / overgeneralization | include only with risk tag |
| `P30_NEW_04` | rewritten_new / targeted safety-boundary repair | include only with patched-row confirmation |
| `P30_NEW_05` | adjacent evidence / conflict wording | include only with risk tag |

## 8. Evidence-source traceability check

| evidence_readiness_or_source | observed_samples | draft handling |
|---|---|---|
| `ready` in patched candidate TSV | `QV3_001,QV3_005,QV3_009,QV3_012,QV3_014,QV3_015,QV3_019,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_030,P30_NEW_05` | still requires final source confirmation before full |
| `partial` in patched candidate TSV | `QV3_002,QV3_003,QV3_004,QV3_006,QV3_007,QV3_008,QV3_010,QV3_011,QV3_013,QV3_016,QV3_021,QV3_027,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04` | must be tagged as traceability/evidence-readiness risk before full |
| official question bank overlap | `QV3_001`-`QV3_015` | can be labeled official-overlap, not automatically final full |
| candidate-only rows | `QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05` | must be user-confirmed before full |

## 9. Candidate-only sample markers

Candidate-only rows observed in the patched 30q candidate TSV and not found in the checked official question bank:

`QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`

These must not be described as official question bank rows unless a later user-approved source update establishes that status.

## 10. Official question bank sample markers

Rows found in both the patched candidate TSV and checked official question bank:

`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015`

These are official-overlap rows, but they still require final inclusion confirmation before full.

## 11. Unresolved samples list

Unresolved before full:

- all 30 proposed manifest rows require final user confirmation as full sample IDs;
- all 15 candidate-only rows require explicit approval or exclusion;
- all partial evidence-readiness rows require traceability handling;
- `P30_NEW_02R` requires explicit replacement mapping approval;
- hold IDs require a formal hold policy even though they were not observed in the checked candidate TSV;
- `QV3_006,QV3_010` have candidate notes indicating boundary-weak / rewrite attention and need explicit handling.

## 12. Sample IDs requiring user confirmation

Minimum confirmation list:

`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,P30_NEW_04,P30_NEW_05`

No sample should move into full dry-run preparation until the final inclusion/exclusion decision is confirmed.
