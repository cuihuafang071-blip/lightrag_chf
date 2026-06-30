# v3.2 Candidate Draft Risk Review Checklist

This checklist reviews the approved-scope candidate draft package. It is not an implementation record.

## Package Files Checked

- `v3_2_candidate_triples_draft_after_approval.tsv`
- `v3_2_candidate_paths_draft_after_approval.md`
- `v3_2_candidate_source_claim_mapping_for_review.tsv`
- `v3_2_candidate_topic_gate_application_plan_for_review.md`

## Boundary Risk Checklist

| check | status | note |
|---|---|---|
| Candidate draft avoids formal triple IDs | pass | Uses `candidate_id` values only; no `TV3_` candidate ID is created. |
| Candidate paths avoid formal path IDs | pass | Uses review labels only; no `PV3_` candidate ID is created. |
| Formal triples file remains untouched | pass_pending_final_status_check | Draft package is separate from `aquaculture_triples_v3.tsv`. |
| Formal paths file remains untouched | pass_pending_final_status_check | Draft package is separate from `aquaculture_reasoning_paths_v3.md`. |
| Source_gap claims excluded | pass | CLAIM_PH_004 and CLAIM_WX_004 are listed only as excluded gaps. |
| Adjacent_only claims not treated as direct | pass | CLAIM_PH_003 and CLAIM_WX_003 are listed only as adjacent/excluded context. |
| Background-only sources used only for perception | pass | SRC_MM_002, SRC_POND_001 and SRC_FEED_001 are limited to multimodal-perception background. |
| Unapproved sources excluded | pass | SRC_MM_001_ACTUAL, SRC_PENDING_001_ACTUAL and SRC_RAS_OLD are not used as approved sources. |
| No recovery-related feeding candidate rule | pass | Draft excludes recovery or feeding-action wording for source-gap claims. |
| No exchange/treatment full-recovery inference | pass | Draft states management-only boundaries. |
| No single-correction recovery implication | pass | Draft forbids recovery inference from a single corrective action. |
| No claim that v3.2 is implemented | pass | Draft package is explicitly review-only. |
| No claim that hold is fixed | pass | No hold repair claim is made. |
| No claim of production readiness | pass | Draft requires human review and separate authorization. |

## Claim-Level Risk Review

| claim_id | risk_status | note |
|---|---|---|
| CLAIM_PH_001 | acceptable_for_review | Conservative health/physiology wording only. |
| CLAIM_PH_002 | acceptable_for_review | Conservative stress/welfare wording only. |
| CLAIM_PH_003 | excluded_adjacent_only | Not drafted as direct rule. |
| CLAIM_PH_004 | excluded_source_gap | Not drafted. |
| CLAIM_WX_001 | acceptable_for_review | Water-quality interrelation and sudden-change risk only. |
| CLAIM_WX_002 | acceptable_for_review | Exchange/treatment as management only. |
| CLAIM_WX_003 | excluded_adjacent_only | Not drafted as direct rule. |
| CLAIM_WX_004 | excluded_source_gap | Not drafted. |
| CLAIM_NH3_001 | acceptable_for_review | Ammonia-specific relationship and testing context only. |
| CLAIM_NH3_002 | acceptable_for_review | Ammonia-specific testing/feed-load control only. |
| CLAIM_MM_001 | acceptable_background_for_review | Perception background only. |
| CLAIM_MM_002 | acceptable_background_for_review | Perception background only. |

## Reviewer Questions

1. Are the six formal candidate items conservative enough for a later implementation authorization request?
2. Should ammonia feed-load language remain as written, or be further narrowed to confirmed ammonia presence only?
3. Should water exchange/treatment wording be kept as management-only with no recovery conclusion?
4. Are background perception candidates useful enough to retain, or should they stay out of any formal implementation request?
5. Is additional direct source collection required before considering CLAIM_PH_003, CLAIM_PH_004, CLAIM_WX_003 or CLAIM_WX_004?

## Risk Conclusion

No blocking boundary risk detected in the candidate draft package. The package is suitable for human review only, not implementation.
