# v3.2 Candidate Wording Plan After Human Approval

This document is planning only. It does not implement v3.2, does not create formal triple/path IDs, and does not authorize edits to code, TSVs, triples, paths, topic tags, source files, knowledge sources, or scoring artifacts.

## Planning Boundary

Allowed sources:
- Formal candidate grounding: SRC_PH_001; SRC_WQ_001; SRC_NH3_001; SRC_STRESS_001; SRC_RAS_001.
- Background-only: SRC_MM_002; SRC_POND_001; SRC_FEED_001.

Excluded sources:
- SRC_MM_001_ACTUAL: not approved, metadata mismatch.
- SRC_PENDING_001_ACTUAL: not approved, PDF/CAJ mismatch and authority review pending.
- SRC_RAS_OLD: archive only.

Excluded claims:
- CLAIM_PH_004 remains source_gap and must not enter candidate implementation.
- CLAIM_WX_004 remains source_gap and must not enter candidate implementation.
- CLAIM_PH_003 remains adjacent_only/needs_review and must not be used as a direct rule.
- CLAIM_WX_003 remains adjacent_only/needs_review and must not be used as a direct rule.

## Approved Claim Wording Plan

| claim_id | target_sample | planning_status | allowed_sources | candidate wording sketch | must_not_say |
|---|---|---|---|---|---|
| CLAIM_PH_001 | QV3_017 | approved_candidate_wording | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | Inappropriate or low pH can be framed as a water-quality condition that may affect fish health and physiological status. | Do not add species-specific thresholds; do not imply feeding can resume after pH correction. |
| CLAIM_PH_002 | QV3_017 | approved_candidate_wording | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | Undesirable pH or pH instability can be framed as a fish stress or welfare risk. | Do not turn pH stress into a scored operation rule; do not add recovery timing. |
| CLAIM_WX_001 | QV3_029 | approved_candidate_wording | SRC_WQ_001; SRC_PH_001; SRC_RAS_001; SRC_STRESS_001 | Water-quality parameters are interrelated, and sudden or unstable water-quality changes can affect fish welfare or stress state. | Do not infer that a single corrective action proves recovery. |
| CLAIM_WX_002 | QV3_029 | approved_candidate_wording | SRC_WQ_001; SRC_RAS_001 | Water flow, water exchange and water treatment can be framed as management mechanisms for maintaining appropriate water quality. | Do not state water exchange/treatment equals full recovery; do not state feed should resume after water exchange. |
| CLAIM_NH3_001 | QV3_018 | approved_candidate_wording | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | Ammonia risk can be planned around pH, temperature, feed load and observed reduced feeding/testing context. | Do not generalize ammonia-specific actions to every water-quality abnormality. |
| CLAIM_NH3_002 | QV3_018 | approved_candidate_wording | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | When ammonia is present or suspected, candidate wording may emphasize water-quality testing and controlling feed load, including temporary feed reduction where ammonia is confirmed. | Do not create a generic recovery rule for pH, water exchange or water treatment. |
| CLAIM_MM_001 | background | background_only_candidate_wording | SRC_MM_002 | Multimodal features such as water-quality, sound and vision can be described as background context for feeding behavior or feeding-intensity recognition. | Do not use perception background to justify water-quality operations. |
| CLAIM_MM_002 | background | background_only_candidate_wording | SRC_POND_001; SRC_FEED_001 | Fish spatial position, aggregation, activity, motion and texture features can be described as background context for feeding-state monitoring or quantification. | Do not use perception background to justify pH, ammonia or water-exchange decisions. |

## QV3_017 Planning

Allowed scope:
- pH-health relationship.
- pH-stress or pH-welfare relationship.
- Stable pH / avoiding harmful pH change as a conservative health context.

Candidate wording direction:
- "Abnormal or inappropriate pH should be treated as a water-quality stressor that can affect fish health and physiological state."
- "pH instability can be framed as a welfare/stress risk and should stay in the water-quality-health topic gate."

Excluded from QV3_017:
- No post-pH-fluctuation recovery feeding rule.
- No "resume feeding after observation" rule.
- No immediate or automatic feeding decision after pH correction.
- No use of CLAIM_PH_003 as direct support.
- No use of CLAIM_PH_004 in candidate implementation.

## QV3_018 Planning

Allowed scope:
- Ammonia-pH-temperature relationship.
- Ammonia risk linked to feed load and reduced feeding as a testing trigger.
- Ammonia-specific water-quality testing.
- Ammonia-specific feed-load control when ammonia is present.

Candidate wording direction:
- "Ammonia risk should be interpreted with pH and temperature because toxicity depends on chemical form and conditions."
- "If ammonia is present or fish behavior changes including reduced feeding, water-quality testing and feed-load control are appropriate candidate boundaries."

Excluded from QV3_018:
- No generic rule that any reduced feeding means ammonia.
- No generic recovery rule for pH, water exchange or water treatment.
- No use of ammonia source to close CLAIM_WX_004.

## QV3_029 Planning

Allowed scope:
- Water-quality parameters are interrelated.
- Sudden water-quality changes affect welfare/stress.
- Water exchange/treatment/flow are management mechanisms for maintaining water quality.
- RAS stability and observation can support stable water-quality context.

Candidate wording direction:
- "Water exchange and treatment should be treated as water-quality management actions, not as proof of full biological or system recovery."
- "Stable water quality and observation of water/fish condition should remain separate from any feed-recovery decision."

Excluded from QV3_029:
- No water-exchange-after-feeding recovery rule.
- No "water exchange equals recovery" wording.
- No use of CLAIM_WX_003 as direct rule.
- No use of CLAIM_WX_004 in candidate implementation.

## Background Perception Planning

Allowed scope:
- Multimodal feeding perception.
- Pond sonar feeding monitoring.
- Motion/texture feeding quantification.

Candidate wording direction:
- "Perception features can support feeding-state monitoring as background context."

Excluded from background:
- No water-quality operation claims.
- No pH, ammonia or exchange management claims.
- No recovery claims.
