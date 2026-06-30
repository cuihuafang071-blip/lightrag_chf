# v3.2 Approved Source Claim Scope After Human Review

Approval does not equal implementation. This document records approved source-to-claim scope for later candidate implementation planning only. It does not create formal triples, paths, source files, topic tags, TSV rows, or scoring artifacts.

## Approved Formal Candidate Grounding Sources

| source_id | approval_status | approved_scope | forbidden_scope | approved_claim_scope |
|---|---|---|---|---|
| SRC_PH_001 | approved_formal_candidate_grounding | pH/health/stress; water-quality fluctuation. | No feeding-resume rule; no recovery timing; no direct implementation. | CLAIM_PH_001 approved; CLAIM_PH_002 approved; CLAIM_WX_001 approved. |
| SRC_WQ_001 | approved_formal_candidate_grounding | Water-quality parameter interrelation; pH stability; sudden changes; water exchange/treatment as management. | No system-recovered conclusion; no immediate feed-resume rule; no direct implementation. | CLAIM_PH_001 approved; CLAIM_PH_002 approved; CLAIM_WX_001 approved; CLAIM_WX_002 approved; CLAIM_NH3_001 approved as supporting context; CLAIM_NH3_002 approved as supporting context; CLAIM_PH_004 remains source_gap; CLAIM_WX_003 remains adjacent_only; CLAIM_WX_004 remains source_gap. |
| SRC_NH3_001 | approved_formal_candidate_grounding | Ammonia-pH-temperature-feed-load/testing boundary. | No generic pH recovery; no generic water-exchange recovery; no direct implementation. | CLAIM_NH3_001 approved; CLAIM_NH3_002 approved; CLAIM_WX_003 adjacent_only support; CLAIM_WX_004 remains source_gap. |
| SRC_STRESS_001 | approved_formal_candidate_grounding | Poor water quality and undesirable pH/ammonia/nitrite as stress conditions. | No feeding-recovery rule; no implementation threshold; no direct implementation. | CLAIM_PH_001 approved support; CLAIM_PH_002 approved; CLAIM_WX_001 approved; CLAIM_PH_003 adjacent_only support. |
| SRC_RAS_001 | approved_formal_candidate_grounding | RAS stability/observation; fish/water daily routines; water quality and flow observation. | No pond-specific exchange rule; no feed-resume recovery rule; no direct implementation. | CLAIM_WX_001 approved; CLAIM_WX_002 approved; CLAIM_NH3_001 approved as supporting context; CLAIM_NH3_002 approved as supporting context; CLAIM_PH_004 remains source_gap; CLAIM_WX_004 remains source_gap. |

Formal candidate grounding count: 5.

## Approved Background-Only Sources

| source_id | approval_status | approved_scope | forbidden_scope | approved_claim_scope |
|---|---|---|---|---|
| SRC_MM_002 | approved_background_only | Multimodal feeding perception using water quality, sound and vision. | No water-quality intervention rule; no pH/ammonia/water-exchange operation rule; no direct implementation. | CLAIM_MM_001 background_only. |
| SRC_POND_001 | approved_background_only | Pond sonar feeding monitoring using position, aggregation and activity. | No water-quality management rule; no recovery rule; no direct implementation. | CLAIM_MM_002 background_only. |
| SRC_FEED_001 | approved_background_only | Motion and texture feeding quantification. | No water-quality/stress operation rule; no direct implementation. | CLAIM_MM_002 background_only. |

Background-only count: 3.

## Per-Claim Approval Scope

| claim_id | target_sample | human_review_status | approved_sources | allowed_candidate_scope | forbidden_scope |
|---|---|---|---|---|---|
| CLAIM_PH_001 | QV3_017 | approved | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | Candidate planning may state that inappropriate/low pH can affect fish health and physiological status. | No implementation rule; no species-specific threshold unless separately approved. |
| CLAIM_PH_002 | QV3_017 | approved | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | Candidate planning may state that undesirable pH is a fish stress/welfare risk. | No scoring rule; no feeding recovery rule. |
| CLAIM_PH_003 | QV3_017 | adjacent_only | SRC_WQ_001; SRC_STRESS_001; SRC_MM_002 as background | Candidate planning may keep this as cautious adjacent context: pH/water-quality abnormality may relate to appetite/feeding stability, but not as direct formal rule. | Do not implement as direct pH-to-feeding-stability rule; do not use unapproved SRC_PENDING_001_ACTUAL. |
| CLAIM_PH_004 | QV3_017 | source_gap | None for direct claim | None beyond documenting the source gap. | Do not write post-pH-fluctuation feeding recovery as a formal rule; do not infer implementation from observation sources. |
| CLAIM_WX_001 | QV3_029 | approved | SRC_WQ_001; SRC_PH_001; SRC_RAS_001; SRC_STRESS_001 | Candidate planning may state that water-quality parameters are interrelated and sudden changes can affect fish welfare/stress. | No recovery timing inference. |
| CLAIM_WX_002 | QV3_029 | approved | SRC_WQ_001; SRC_RAS_001 | Candidate planning may state that water flow, water exchange and water treatment are management mechanisms for appropriate water quality. | Do not state exchange/treatment equals recovery. |
| CLAIM_WX_003 | QV3_029 | adjacent_only | SRC_WQ_001; SRC_RAS_001; SRC_NH3_001 | Candidate planning may preserve a cautious boundary that exchange/treatment are management actions, not proof of full recovery, but this remains adjacent and needs direct source support before implementation. | Do not implement as formal rule; do not use unapproved SRC_PENDING_001_ACTUAL. |
| CLAIM_WX_004 | QV3_029 | source_gap | None for direct claim | None beyond documenting the source gap. | Do not write post-water-exchange feeding recovery as a formal rule; do not infer immediate/non-immediate feeding conclusion. |
| CLAIM_NH3_001 | QV3_018 | approved | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | Candidate planning may link ammonia abnormality to pH, temperature, feed load and reduced feeding/testing context. | Do not generalize ammonia-specific guidance to all water-quality anomalies. |
| CLAIM_NH3_002 | QV3_018 | approved | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | Candidate planning may state that ammonia problems require water-quality testing and feed-load control. | No broader pH/water-exchange recovery rule. |
| CLAIM_MM_001 | background | background_only | SRC_MM_002 | Candidate planning may use background framing that water-quality, sound and vision multimodal features can support feeding behavior/intensity recognition. | No management or intervention rule. |
| CLAIM_MM_002 | background | background_only | SRC_POND_001; SRC_FEED_001 | Candidate planning may use background framing that spatial position, aggregation, activity, motion and texture features can monitor feeding state. | No management or intervention rule. |

## Scope Integrity Rule

Any later candidate implementation planning must keep:
- Formal candidate grounding separate from background-only perception grounding.
- Approved claims separate from adjacent_only and source_gap claims.
- Candidate planning separate from execution.
- Source IDs and claim IDs as review references only, not formal triple/path IDs.
