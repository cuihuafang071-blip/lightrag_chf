# v3.2 Candidate Paths Draft After Approval

This file is a candidate draft package for user review only. It does not modify `aquaculture_reasoning_paths_v3.md`, does not create formal path IDs, and does not claim v3.2 has been implemented.

## Boundary

- Candidate path labels below are review labels only, not formal path IDs.
- No `PV3_` identifier is created.
- No formal triple ID is referenced.
- Source-gap claims remain excluded.
- Adjacent-only claims remain non-direct and are not drafted as rules.
- Background-only perception sources remain non-operational.

## Candidate Path Label: pH-health/stress review path

- target_claims: CLAIM_PH_001; CLAIM_PH_002
- topic_gate: pH-health/stress
- approved_sources: SRC_PH_001; SRC_WQ_001; SRC_STRESS_001
- candidate_reasoning_path: inappropriate or unstable pH -> water-quality health/stress context -> fish health, physiological status or welfare-risk explanation
- candidate_explanation_goal: For QV3_017-style explanations, keep pH abnormality in a conservative health/stress frame.
- excluded_edges: CLAIM_PH_003 direct feeding-stability rule; CLAIM_PH_004 direct gap
- review_boundary: This path cannot support feeding restart, recovery timing, species-specific thresholds or production commands.

## Candidate Path Label: ammonia-management review path

- target_claims: CLAIM_NH3_001; CLAIM_NH3_002
- topic_gate: ammonia-management
- approved_sources: SRC_NH3_001; SRC_WQ_001; SRC_RAS_001
- candidate_reasoning_path: ammonia condition -> pH and temperature affect ammonia risk -> reduced feeding or behavior change can trigger testing context -> water-quality testing and ammonia-specific feed-load control
- candidate_explanation_goal: For QV3_018-style explanations, keep ammonia guidance tied to pH, temperature, testing and feed-load control under ammonia context.
- excluded_edges: generic reduced-feeding diagnosis; generic water-quality recovery; generic exchange or pH event recovery
- review_boundary: This path cannot be generalized to every water-quality abnormality or used to close water-exchange recovery gaps.

## Candidate Path Label: water-exchange-management review path

- target_claims: CLAIM_WX_001; CLAIM_WX_002
- topic_gate: water-exchange-management
- approved_sources: SRC_WQ_001; SRC_RAS_001; SRC_PH_001; SRC_STRESS_001
- candidate_reasoning_path: interrelated water-quality parameters -> sudden or unstable change affects welfare/stress -> flow, exchange and treatment are management mechanisms for maintaining appropriate water quality
- candidate_explanation_goal: For QV3_029-style explanations, frame exchange/treatment as management actions and keep recovery conclusions out of scope.
- excluded_edges: CLAIM_WX_003 direct rule; CLAIM_WX_004 direct gap
- review_boundary: This path cannot state that exchange/treatment alone proves full recovery or authorizes feeding restart.

## Candidate Path Label: multimodal-perception background path

- target_claims: CLAIM_MM_001; CLAIM_MM_002
- topic_gate: multimodal-perception
- approved_sources: SRC_MM_002; SRC_POND_001; SRC_FEED_001
- candidate_reasoning_path: water-quality/sound/vision or sonar/motion/texture features -> feeding behavior recognition or feeding-state monitoring background
- candidate_explanation_goal: Provide background-only perception grounding for feeding-state monitoring concepts.
- excluded_edges: any water-quality operation; any pH/ammonia/exchange/treatment decision; any recovery inference
- review_boundary: This path cannot support intervention, management action, or recovery decisions.

## Excluded Path Areas

- CLAIM_PH_004 remains source_gap.
- CLAIM_WX_004 remains source_gap.
- CLAIM_PH_003 remains adjacent_only and non-direct.
- CLAIM_WX_003 remains adjacent_only and non-direct.
- SRC_MM_001_ACTUAL, SRC_PENDING_001_ACTUAL and SRC_RAS_OLD are not used.
