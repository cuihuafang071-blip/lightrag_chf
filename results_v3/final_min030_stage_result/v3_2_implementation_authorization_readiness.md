# v3.2 Implementation Authorization Readiness

Readiness choice:

## 1. Can proceed to explicit v3.2 implementation authorization, not execution automatically.

This readiness means the authorization plan is complete enough for the user to decide whether to grant a separate implementation authorization. It does not authorize implementation by itself.

## Authorization Plan Summary

New planning files:
- `v3_2_formal_implementation_authorization_plan.md`
- `v3_2_potential_formal_id_allocation_plan.md`
- `v3_2_potential_insertion_scope_for_triples_paths.md`
- `v3_2_post_implementation_structural_check_plan.md`
- `v3_2_minimal_rerun_strategy_after_possible_implementation.md`
- `v3_2_implementation_authorization_readiness.md`

## Proposed Editable Files If Later Authorized

Only:
- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`

No other formal file is proposed for modification in this plan.

## Candidate Scope For Possible Later Authorization

Formal candidates:
- CAND_DRAFT_V32_001
- CAND_DRAFT_V32_002
- CAND_DRAFT_V32_003
- CAND_DRAFT_V32_004
- CAND_DRAFT_V32_005, with tightened ammonia testing-trigger wording
- CAND_DRAFT_V32_006

Background-only candidates:
- CAND_DRAFT_V32_007
- CAND_DRAFT_V32_008

## Excluded Claims

- CLAIM_PH_003 remains adjacent-only.
- CLAIM_WX_003 remains adjacent-only.
- CLAIM_PH_004 remains source gap.
- CLAIM_WX_004 remains source gap.

## Identifier Strategy

- No concrete formal identifier has been allocated.
- If later authorized, formal identifiers should be computed from the current formal files at implementation time.
- New identifiers should be contiguous after the then-current maximum and checked for uniqueness.
- No identifiers should be allocated for excluded claims.

## Structural Check Plan

After any later implementation:
- Validate TSV header and field count.
- Validate formal identifier uniqueness.
- Validate source whitelist and claim coverage.
- Validate topic-gate separation.
- Validate path-to-triple references.
- Validate wording safety.
- Confirm CAND_DRAFT_V32_005 is narrowed to testing-trigger wording under ammonia-risk context.

## Minimal Rerun Strategy

No command is run now.

If separately authorized later:
- Start with static validation only.
- Then run the smallest local format/parsing check available.
- Defer any evaluation or scoring until after structural checks pass and a separate run authorization is granted.

## Next Step

The user may either:
1. Grant explicit implementation authorization with exact editable files and whether background-only candidates are included.
2. Request revisions to this authorization plan.
3. Require additional source collection for excluded or adjacent-only claims.

Until explicit implementation authorization is granted, do not edit formal files, allocate formal identifiers, or run commands.
