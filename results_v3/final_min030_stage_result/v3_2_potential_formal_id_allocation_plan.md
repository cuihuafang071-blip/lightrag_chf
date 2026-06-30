# v3.2 Potential Formal Identifier Allocation Plan

This file plans an identifier strategy only. It intentionally does not allocate concrete formal identifiers.

## Current Format Observed

Formal triple file:
- File: `aquaculture_triples_v3.tsv`
- Header fields observed: 13
- Existing columns: `triple_id`, `source_id`, `subject`, `subject_type`, `relation`, `object`, `object_type`, `evidence_text`, `source_level`, `verified`, `verification_note`, `support_type`, `topic`

Formal path file:
- File: `aquaculture_reasoning_paths_v3.md`
- Existing structure: Markdown sections with a path heading, metadata bullets, supporting triple identifiers, support status, missing edges, explanation goal and verification note.

## Identifier Allocation Rule For Later Implementation

If a later explicit implementation authorization permits formal identifiers:
- Compute the current maximum formal triple identifier from the formal triple file at implementation time.
- Allocate new formal triple identifiers contiguously after the current maximum.
- Compute the current maximum formal path identifier from the formal path file at implementation time.
- Allocate any new formal path identifier contiguously after the current maximum.
- Do not reuse an existing identifier.
- Do not reserve skipped identifiers.
- Do not allocate identifiers for excluded source-gap or adjacent-only claims.

No concrete identifier is allocated in this plan.

## Candidate-To-Identifier Planning

| candidate_id | potential identifier need | allocation timing | notes |
|---|---|---|---|
| CAND_DRAFT_V32_001 | one formal triple identifier if implemented | implementation time only | pH-health/stress gate. |
| CAND_DRAFT_V32_002 | one formal triple identifier if implemented | implementation time only | pH-health/stress gate. |
| CAND_DRAFT_V32_003 | one formal triple identifier if implemented | implementation time only | water-exchange-management gate. |
| CAND_DRAFT_V32_004 | one formal triple identifier if implemented | implementation time only | water-exchange-management gate. |
| CAND_DRAFT_V32_005 | one formal triple identifier if implemented | implementation time only | Must use tightened ammonia testing-trigger wording. |
| CAND_DRAFT_V32_006 | one formal triple identifier if implemented | implementation time only | ammonia-management gate. |
| CAND_DRAFT_V32_007 | optional formal triple identifier only if background entries are authorized | implementation time only | Must remain background-only. |
| CAND_DRAFT_V32_008 | optional formal triple identifier only if background entries are authorized | implementation time only | Must remain background-only. |

Potential path identifiers:
- One pH-health/stress path may be created or appended only if later authorized.
- One ammonia-management path may be created or appended only if later authorized.
- One water-exchange-management path may be created or appended only if later authorized.
- One multimodal-perception background path may be created or appended only if later authorized.

## Identifier Safety Checks For Later Implementation

After any later implementation:
- Confirm every new formal triple identifier is unique.
- Confirm every new formal path identifier is unique.
- Confirm every new path references only identifiers that exist in the formal triple file.
- Confirm no identifier was allocated for CLAIM_PH_003, CLAIM_WX_003, CLAIM_PH_004 or CLAIM_WX_004.
- Confirm background-only candidates are not mixed into operation paths.

## Stop Condition

If current maximum identifiers cannot be reliably determined at implementation time, stop and request human review before editing.
