# v3.2 After Human Approval Next Step Readiness

Readiness choice:

## 1. Can proceed to v3.2 candidate implementation planning, not execution.

This readiness is limited. It does not authorize implementation, source edits, TSV edits, triples edits, path edits, topic-tag edits, scoring, runner execution, API calls, dry-runs, reruns, hold evaluation, baseline evaluation, frozen30 evaluation or larger-sample evaluation.

## Why This Is The Correct Readiness

- Human approval record is complete for selected formal candidate grounding sources.
- Human approval record is complete for selected background-only perception sources.
- Unapproved and needs_review items remain unapproved.
- CLAIM_PH_004 and CLAIM_WX_004 remain source_gap.
- CLAIM_PH_003 and CLAIM_WX_003 remain adjacent_only / needs_review.
- There is enough approved scope to plan candidate grounding for approved claims, but not enough authority to execute v3.2 implementation.

## Approved Counts

| item_type | count | items |
|---|---:|---|
| Approved formal candidate grounding sources | 5 | SRC_PH_001; SRC_WQ_001; SRC_NH3_001; SRC_STRESS_001; SRC_RAS_001 |
| Approved background-only sources | 3 | SRC_MM_002; SRC_POND_001; SRC_FEED_001 |
| Not approved / needs_review / archive-only sources | 3 | SRC_MM_001_ACTUAL; SRC_PENDING_001_ACTUAL; SRC_RAS_OLD |
| Source_gap claims | 2 | CLAIM_PH_004; CLAIM_WX_004 |
| Adjacent_only claims | 2 | CLAIM_PH_003; CLAIM_WX_003 |

## Claim Readiness Status

| claim_id | readiness_status | next_step |
|---|---|---|
| CLAIM_PH_001 | approved_for_candidate_planning | Plan conservative pH-health wording only. |
| CLAIM_PH_002 | approved_for_candidate_planning | Plan conservative pH-stress wording only. |
| CLAIM_PH_003 | adjacent_only_not_execution | Keep as adjacent context; collect direct source before implementation. |
| CLAIM_PH_004 | source_gap_not_execution | Collect direct source before any candidate implementation. |
| CLAIM_WX_001 | approved_for_candidate_planning | Plan water-quality fluctuation/welfare wording only. |
| CLAIM_WX_002 | approved_for_candidate_planning | Plan exchange/treatment-as-management wording only. |
| CLAIM_WX_003 | adjacent_only_not_execution | Keep as adjacent boundary; collect direct source before implementation. |
| CLAIM_WX_004 | source_gap_not_execution | Collect direct source before any candidate implementation. |
| CLAIM_NH3_001 | approved_for_candidate_planning | Plan ammonia-pH-temperature-feed-load/testing wording only. |
| CLAIM_NH3_002 | approved_for_candidate_planning | Plan ammonia testing/feed-load control wording only. |
| CLAIM_MM_001 | background_only_for_candidate_planning | Plan perception-background wording only. |
| CLAIM_MM_002 | background_only_for_candidate_planning | Plan perception-background wording only. |

## Next Step

Recommended next step:
1. Create a candidate implementation planning document that drafts conservative wording for approved claims only.
2. Keep background-only perception claims separate from formal water-quality/stress/ammonia/RAS grounding.
3. Exclude CLAIM_PH_004 and CLAIM_WX_004 from implementation planning except as source gaps.
4. Keep CLAIM_PH_003 and CLAIM_WX_003 adjacent_only unless additional direct source support is collected.
5. Do not edit formal knowledge artifacts or run any evaluation until a later explicit implementation authorization is given.

## Stop Conditions

Stop before execution if any later step would:
- Write to `aquaculture_triples_v3.tsv`.
- Write to `aquaculture_reasoning_paths_v3.md`.
- Modify code, TSVs, triples, paths, topic tags or source originals.
- Run API, runner, dry-run, rerun/rescore, hold, frozen30, baseline or larger-sample commands.
- Promote needs_review or source_gap items without a new human approval record.
