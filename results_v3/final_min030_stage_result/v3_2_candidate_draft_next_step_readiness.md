# v3.2 Candidate Draft Next Step Readiness

Readiness choice:

## 1. Can proceed to human review of candidate draft package, not implementation.

This readiness does not authorize implementation, formal triple/path creation, formal file edits, experiment execution, scoring, API calls, dry-runs, reruns, hold evaluation, baseline evaluation, frozen30 evaluation or larger-sample evaluation.

## Draft Package Summary

| file | purpose |
|---|---|
| `v3_2_candidate_triples_draft_after_approval.tsv` | Candidate wording entries using `candidate_id`, not formal triple IDs. |
| `v3_2_candidate_paths_draft_after_approval.md` | Candidate reasoning path descriptions using review labels, not formal path IDs. |
| `v3_2_candidate_source_claim_mapping_for_review.tsv` | Per-claim source mapping for approved, background-only, adjacent-only and source-gap claims. |
| `v3_2_candidate_topic_gate_application_plan_for_review.md` | Topic gate application plan for review. |
| `v3_2_candidate_draft_risk_review_checklist.md` | Boundary and risk checklist. |

## Candidate Entry Count

- Formal candidate entries: 6
- Background-only candidate entries: 2
- Total candidate entries: 8

## Covered Approved Claims

- CLAIM_PH_001
- CLAIM_PH_002
- CLAIM_WX_001
- CLAIM_WX_002
- CLAIM_NH3_001
- CLAIM_NH3_002
- CLAIM_MM_001 as background-only
- CLAIM_MM_002 as background-only

## Excluded Claims

- CLAIM_PH_003 remains adjacent_only and excluded from direct candidate rules.
- CLAIM_PH_004 remains source_gap and excluded.
- CLAIM_WX_003 remains adjacent_only and excluded from direct candidate rules.
- CLAIM_WX_004 remains source_gap and excluded.

## Excluded Sources

- SRC_MM_001_ACTUAL
- SRC_PENDING_001_ACTUAL
- SRC_RAS_OLD

## Risk Status

No blocking risk detected for human review.

Known constraints:
- Draft package is not implementation.
- Formal triples/paths remain untouched.
- Background-only items remain non-operational.
- Adjacent-only and source-gap claims remain excluded.

## Next Step

User review should decide whether to:
1. Approve the candidate draft package for a later, separate implementation authorization request.
2. Request revisions to wording, source scope or topic gate placement.
3. Require additional direct source collection for excluded recovery or adjacent-only claims.

Until a separate implementation authorization is given, do not edit formal triples/paths, do not create formal IDs, and do not run evaluation commands.
