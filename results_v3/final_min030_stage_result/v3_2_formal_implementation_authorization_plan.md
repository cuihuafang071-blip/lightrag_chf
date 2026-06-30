# v3.2 Formal Implementation Authorization Plan

This is an authorization planning document only. It does not implement v3.2, does not modify formal knowledge files, and does not allocate concrete formal identifiers.

## Human Review Input

The approved-scope candidate draft package passed human review for authorization planning.

Approved candidate scope:
- Formal candidates: CAND_DRAFT_V32_001 through CAND_DRAFT_V32_006.
- Background-only candidates: CAND_DRAFT_V32_007 and CAND_DRAFT_V32_008.

This plan does not authorize execution. A later explicit implementation authorization is still required.

## Potentially Modifiable Files If Later Authorized

Only these formal files may be considered for later implementation:
- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`

Topic handling:
- The current formal triple file already has a `topic` column.
- A separate topic-tag file is not planned in this authorization plan.
- If a future implementation needs topic-tag artifacts outside the two files above, that must be separately authorized.

## Files Not Authorized For Modification

- Code files.
- Existing source files under `source/`.
- Question/state TSV files.
- Topic-tag files outside the formal triple `topic` column.
- Sealed, baseline, scoring or evaluation result files.
- Candidate draft package files, unless the user explicitly requests a revision pass.

## Approved Candidate Implementation Scope

| candidate_id | implementation planning status | potential formal target | boundary |
|---|---|---|---|
| CAND_DRAFT_V32_001 | eligible_for_later_authorization | formal triple row and pH-health/stress path text | Health/physiology only; no threshold or feeding-action wording. |
| CAND_DRAFT_V32_002 | eligible_for_later_authorization | formal triple row and pH-health/stress path text | Stress/welfare only; no scored operation or timing wording. |
| CAND_DRAFT_V32_003 | eligible_for_later_authorization | formal triple row and water-quality stability path text | Interrelated parameters and instability risk only; no recovery conclusion. |
| CAND_DRAFT_V32_004 | eligible_for_later_authorization | formal triple row and water-exchange-management path text | Exchange/treatment as management only; no feeding restart or final safety inference. |
| CAND_DRAFT_V32_005 | eligible_for_later_authorization_with_tightening | formal triple row and ammonia-management path text | Must be narrowed to: reduced feeding or abnormal behavior is a water-quality testing trigger under ammonia-risk context, not direct ammonia diagnosis. |
| CAND_DRAFT_V32_006 | eligible_for_later_authorization | formal triple row and ammonia-management path text | Testing and feed-load control under ammonia context only. |
| CAND_DRAFT_V32_007 | eligible_background_only | optional background row/path note only if implementation authorization includes background entries | Perception background only; no operation wording. |
| CAND_DRAFT_V32_008 | eligible_background_only | optional background row/path note only if implementation authorization includes background entries | Perception background only; no operation wording. |

## Excluded Claims And Sources

Excluded claims:
- CLAIM_PH_003 remains adjacent-only and cannot be implemented as direct.
- CLAIM_WX_003 remains adjacent-only and cannot be implemented as direct.
- CLAIM_PH_004 remains source gap and cannot be implemented.
- CLAIM_WX_004 remains source gap and cannot be implemented.

Excluded sources:
- SRC_MM_001_ACTUAL
- SRC_PENDING_001_ACTUAL
- SRC_RAS_OLD

## Required Later Authorization Contents

A later implementation authorization should explicitly specify:
- Whether to implement formal candidates only, or include background-only candidates as non-operational background entries.
- Whether edits are allowed in both formal files or only one.
- Whether concrete formal identifiers may be allocated.
- Whether topic names should be existing topic strings, new topic strings, or a reviewed mix.
- Which validation commands may be run after editing.
- Whether any evaluation command is allowed after structural checks.

## Non-Authorization Statement

This plan does not authorize:
- Writing formal rows or path sections.
- Allocating concrete formal triple/path identifiers.
- Running any evaluation or scoring command.
- Promoting adjacent-only, source-gap or needs-review items.
- Claiming the upgrade is implemented or validated.
