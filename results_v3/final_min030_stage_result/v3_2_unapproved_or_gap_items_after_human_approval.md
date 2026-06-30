# v3.2 Unapproved Or Gap Items After Human Approval

This file records items that remain unapproved, adjacent-only, archive-only or source_gap after human review. These items must not be used for v3.2 implementation.

## Unapproved Sources

| source_id | approval_status | reason | approved_scope | forbidden_scope | next_action |
|---|---|---|---|---|---|
| SRC_MM_001_ACTUAL | not_approved_needs_review | Seed inventory names `张锋.pdf`, but actual readable PDF is `张铮.pdf`. | None in this decision record. | Do not use as approved background source; do not treat as verified; do not use for water-quality operation claims. | Human must correct or reject seed metadata before this can become background-only. |
| SRC_PENDING_001_ACTUAL | not_approved_needs_review | `韦玉勤.pdf` does not match seed `.caj`; source authority and conversion status require review. | None in this decision record. | Do not use as verified source; do not use as implementation support; do not treat as approved replacement for CAJ. | Provide CAJ conversion/text verification or approve/reject the PDF separately. |
| SRC_RAS_OLD | archive_only_not_approved | Older FAO/Eurofish guide; current 2022 RAS guide is approved. | Archive backup only. | Do not use for candidate grounding unless separately approved. | Keep archived. |

## Source Gaps

| gap_id | affected_claims | status_after_human_review | reason | required_resolution |
|---|---|---|---|---|
| GAP_PH_FEED_RECOVERY_DIRECT | CLAIM_PH_004 | source_gap | Approved formal sources support pH stability and observation context but do not directly define post-pH-fluctuation feeding recovery. | Collect a direct formal source or keep excluded from implementation. |
| GAP_WX_FEED_RECOVERY_DIRECT | CLAIM_WX_004; direct layer of CLAIM_WX_003 | source_gap | Approved formal sources support water exchange/treatment as management but do not directly define post-water-exchange feeding recovery. | Collect a direct formal source or keep excluded from implementation. |
| GAP_CAJ_EXPECTED | Potential support for CLAIM_PH_003, CLAIM_WX_003 | needs_review_gap | Seed expected a CAJ item, but no approved CAJ text is available. | Convert/provide CAJ text or separately approve PDF replacement. |
| GAP_SEED_FILENAME | CLAIM_MM_001, CLAIM_MM_002 background layer | needs_review_gap | Seed filename mismatch remains unresolved for SRC_MM_001_ACTUAL. | Correct seed metadata before approval. |

## Claims Kept Adjacent Only

| claim_id | target_sample | current_status | allowed_use | forbidden_use |
|---|---|---|---|---|
| CLAIM_PH_003 | QV3_017 | adjacent_only / needs_review | May be discussed only as non-direct context during planning, using approved formal stress/water-quality sources plus approved background SRC_MM_002. | Do not implement as direct pH abnormality to feeding-stability rule; do not rely on unapproved SRC_PENDING_001_ACTUAL. |
| CLAIM_WX_003 | QV3_029 | adjacent_only / needs_review | May be retained as a cautious boundary hypothesis for future review: exchange/treatment are management actions, not proof of full recovery. | Do not implement as formal rule until direct support is collected or explicitly approved later. |

## Claims Kept Source Gap

| claim_id | target_sample | current_status | allowed_use | forbidden_use |
|---|---|---|---|---|
| CLAIM_PH_004 | QV3_017 | source_gap | Record only as a missing direct-source area. | Do not write post-pH-fluctuation feeding recovery as a formal rule or candidate implementation item. |
| CLAIM_WX_004 | QV3_029 | source_gap | Record only as a missing direct-source area. | Do not write post-water-exchange feeding recovery as a formal rule or candidate implementation item. |

## Background-Only Guardrail

Approved background-only sources do not close these gaps:
- SRC_MM_002 supports multimodal feeding perception, not pH operation.
- SRC_POND_001 supports pond sonar feeding monitoring, not water-quality recovery.
- SRC_FEED_001 supports motion/texture feeding quantification, not intervention decisions.

## Exclusion Rule

No item in this file may be promoted to implementation status by inference. Promotion requires a later human decision record and, where applicable, additional direct source support.
