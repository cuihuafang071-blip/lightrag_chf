# v3.2 Potential Insertion Scope For Triples And Paths

This document plans where approved candidate content could be inserted if later explicitly authorized. It does not edit formal files and does not create formal identifiers.

## Formal Triple Insertion Scope

Potential formal triple rows may be appended to `aquaculture_triples_v3.tsv` only after explicit implementation authorization.

Observed formal TSV columns:
- `triple_id`
- `source_id`
- `subject`
- `subject_type`
- `relation`
- `object`
- `object_type`
- `evidence_text`
- `source_level`
- `verified`
- `verification_note`
- `support_type`
- `topic`

Potential insertion plan:

| candidate_id | target_claim | topic | potential source_id field | potential support type | insertion boundary |
|---|---|---|---|---|---|
| CAND_DRAFT_V32_001 | CLAIM_PH_001 | pH-health/stress | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | approved_candidate | pH-health wording only. |
| CAND_DRAFT_V32_002 | CLAIM_PH_002 | pH-health/stress | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | approved_candidate | pH-stress/welfare wording only. |
| CAND_DRAFT_V32_003 | CLAIM_WX_001 | water-exchange-management | SRC_WQ_001; SRC_PH_001; SRC_RAS_001; SRC_STRESS_001 | approved_candidate | Interrelated water-quality and instability-risk wording only. |
| CAND_DRAFT_V32_004 | CLAIM_WX_002 | water-exchange-management | SRC_WQ_001; SRC_RAS_001 | approved_candidate | Flow, exchange and treatment as management only. |
| CAND_DRAFT_V32_005 | CLAIM_NH3_001 | ammonia-management | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | approved_candidate_tightened | Must express reduced feeding or abnormal behavior as a water-quality testing trigger under ammonia-risk context, not as direct diagnosis. |
| CAND_DRAFT_V32_006 | CLAIM_NH3_002 | ammonia-management | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | approved_candidate | Ammonia-context testing and feed-load control only. |
| CAND_DRAFT_V32_007 | CLAIM_MM_001 | multimodal-perception | SRC_MM_002 | background_only | Optional background-only row; no operation relation. |
| CAND_DRAFT_V32_008 | CLAIM_MM_002 | multimodal-perception | SRC_POND_001; SRC_FEED_001 | background_only | Optional background-only row; no operation relation. |

## Formal Path Insertion Scope

Potential path changes may be append-only unless the later authorization explicitly allows editing existing sections.

Potential path sections:
- pH-health/stress candidate path for CLAIM_PH_001 and CLAIM_PH_002.
- ammonia-management candidate path for CLAIM_NH3_001 and CLAIM_NH3_002.
- water-exchange-management candidate path for CLAIM_WX_001 and CLAIM_WX_002.
- multimodal-perception background path for CLAIM_MM_001 and CLAIM_MM_002, only if background entries are authorized.

Potential path metadata should include:
- Title.
- Topic.
- Path narrative.
- Supporting formal triple identifiers allocated at implementation time.
- Support status.
- Missing edges.
- Explanation goal.
- Verification note.

## Append Versus Merge Decision

Recommended default:
- Append new reviewed sections rather than editing existing sections.

Reason:
- Existing formal path sections serve current calibration artifacts.
- New approved v3.2 content has a distinct source and approval record.
- Append-only implementation is easier to audit and reverse.

Alternative:
- Merge ammonia-related formal candidates into an existing ammonia path only if later human authorization explicitly requests integration instead of appending.

## Excluded Insertion Scope

Do not insert:
- CLAIM_PH_003 as a direct row or direct path edge.
- CLAIM_WX_003 as a direct row or direct path edge.
- CLAIM_PH_004 in any implementation form.
- CLAIM_WX_004 in any implementation form.
- Any row or path using SRC_MM_001_ACTUAL, SRC_PENDING_001_ACTUAL or SRC_RAS_OLD.
- Any wording that turns management action into full recovery.

## Topic Tag Note

If implementation is later authorized, topic strings can be stored in the existing formal triple `topic` column. A separate topic-tag artifact is not part of this insertion scope.
