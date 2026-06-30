# v3.2 Post-Implementation Structural Check Plan

This is a check plan only. No implementation or checks are executed by this document.

## Check Preconditions

Run this plan only after:
- The user explicitly authorizes implementation.
- The authorized implementation edits only the allowed formal files.
- Concrete formal identifiers have been allocated during implementation.

## Formal Triple File Checks

For `aquaculture_triples_v3.tsv`:
- Header must remain exactly 13 fields.
- Every data row must have exactly 13 tab-separated fields.
- Every formal triple identifier must be unique.
- Every newly added `source_id` value must use only approved sources for the corresponding candidate.
- Every newly added `verified` value must match human authorization.
- Every newly added `support_type` must distinguish approved formal candidate from background-only.
- Every newly added `topic` must match the approved topic gate.
- No row may reference excluded claims as implemented content.
- No row may use excluded sources.

## Formal Path File Checks

For `aquaculture_reasoning_paths_v3.md`:
- Every new path section must have one title, topic, path narrative, supporting identifier list, support status, missing edges, explanation goal and verification note.
- Every supporting identifier in a new path must exist in the formal triple file.
- New path identifiers must be unique.
- Background-only content must not appear in operation paths.
- Adjacent-only claims must not appear as direct edges.
- Source-gap claims must remain listed only as gaps if mentioned.

## Candidate Coverage Checks

Confirm implementation coverage exactly matches authorization:
- CAND_DRAFT_V32_001 through CAND_DRAFT_V32_006 only if formal candidates are authorized.
- CAND_DRAFT_V32_007 and CAND_DRAFT_V32_008 only if background-only entries are authorized.
- CLAIM_PH_003 and CLAIM_WX_003 remain non-direct.
- CLAIM_PH_004 and CLAIM_WX_004 remain unimplemented.

## Wording Safety Checks

Check that new formal text does not contain:
- Feeding restart after pH-event wording.
- Feeding restart after exchange-event wording.
- One-step correction as sufficient recovery wording.
- Exchange/treatment as full recovery wording.
- Background perception as operation-support wording.
- Direct ammonia diagnosis from reduced feeding alone.

Required tightened wording for CAND_DRAFT_V32_005:
- Reduced feeding or abnormal behavior is a water-quality testing trigger under ammonia-risk context.
- It is not a direct ammonia diagnosis.

## Source And Claim Checks

Approved formal sources only:
- SRC_PH_001
- SRC_WQ_001
- SRC_NH3_001
- SRC_STRESS_001
- SRC_RAS_001

Approved background-only sources only if authorized:
- SRC_MM_002
- SRC_POND_001
- SRC_FEED_001

Excluded sources:
- SRC_MM_001_ACTUAL
- SRC_PENDING_001_ACTUAL
- SRC_RAS_OLD

## Stop Conditions

Stop and request review if:
- Any row has the wrong field count.
- Any formal identifier is duplicated.
- Any new path references a missing formal triple identifier.
- Any excluded claim appears as implemented content.
- Any excluded source appears as approved implementation evidence.
- Any forbidden recovery or operation inference appears in formal text.
