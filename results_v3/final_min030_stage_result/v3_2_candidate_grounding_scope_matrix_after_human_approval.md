# v3.2 Candidate Grounding Scope Matrix After Human Approval

This scope matrix is for candidate implementation planning only. It does not create final triples, paths, source records, topic tags, TSV rows, or scoring changes.

## Source Scope Matrix

| source_id | approval_class | allowed_topic_gate | allowed_claims | approved grounding role | excluded use |
|---|---|---|---|---|---|
| SRC_PH_001 | formal_candidate_grounding | pH-health/stress; water-quality fluctuation | CLAIM_PH_001; CLAIM_PH_002; CLAIM_WX_001 | Formal support for pH as fish-health/stress context and for harmful water-quality variation. | No feeding recovery; no water exchange recovery; no ammonia feed-control protocol. |
| SRC_WQ_001 | formal_candidate_grounding | pH-health/stress; water-exchange-management; ammonia-management support | CLAIM_PH_001; CLAIM_PH_002; CLAIM_WX_001; CLAIM_WX_002; supporting context for CLAIM_NH3_001 and CLAIM_NH3_002 | Formal support for interrelated parameters, pH stability, sudden-change minimization, and water exchange/treatment as management. | No "exchange means recovered"; no post-event feeding rule. |
| SRC_NH3_001 | formal_candidate_grounding | ammonia-management | CLAIM_NH3_001; CLAIM_NH3_002 | Formal support for ammonia-pH-temperature and feed-load/testing boundary. | No generic pH recovery; no generic exchange recovery; no closure of CLAIM_WX_004. |
| SRC_STRESS_001 | formal_candidate_grounding | pH-health/stress; water-quality fluctuation | CLAIM_PH_001; CLAIM_PH_002; CLAIM_WX_001 | Formal support for poor water quality, undesirable pH and nitrogenous wastes as stress/disease-risk conditions. | No feeding recovery; no implementation threshold. |
| SRC_RAS_001 | formal_candidate_grounding | water-exchange-management; ammonia-management support; RAS stability/observation | CLAIM_WX_001; CLAIM_WX_002; supporting context for CLAIM_NH3_001 and CLAIM_NH3_002 | Formal support for stable RAS conditions, fish/water observation, water quality and flow routines. | No pond-specific exchange rule; no post-water-exchange feed-resume rule; no post-pH-fluctuation feed-resume rule. |
| SRC_MM_002 | background_only | multimodal-perception | CLAIM_MM_001 | Background support for water-quality, sound and vision fusion in feeding perception. | No water-quality operation; no intervention; no recovery rule. |
| SRC_POND_001 | background_only | multimodal-perception | CLAIM_MM_002 | Background support for sonar-based pond feeding monitoring using position, aggregation and activity. | No water-quality operation; no intervention; no recovery rule. |
| SRC_FEED_001 | background_only | multimodal-perception | CLAIM_MM_002 | Background support for motion and texture feeding quantification. | No water-quality operation; no intervention; no recovery rule. |

## Claim Scope Matrix

| claim_id | target_sample | candidate_scope_status | topic_gate | approved_sources | implementation planning treatment |
|---|---|---|---|---|---|
| CLAIM_PH_001 | QV3_017 | approved_for_candidate_planning | pH-health/stress | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | Plan conservative pH-health wording. |
| CLAIM_PH_002 | QV3_017 | approved_for_candidate_planning | pH-health/stress | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | Plan conservative pH-stress/welfare wording. |
| CLAIM_PH_003 | QV3_017 | adjacent_only_excluded_from_direct_rules | pH-health/stress; multimodal-perception background only | SRC_WQ_001; SRC_STRESS_001; SRC_MM_002 as adjacent/background | Keep as cautious non-direct context; do not implement. |
| CLAIM_PH_004 | QV3_017 | source_gap_excluded | none | none | Record as direct-source gap only. |
| CLAIM_WX_001 | QV3_029 | approved_for_candidate_planning | water-exchange-management | SRC_WQ_001; SRC_PH_001; SRC_RAS_001; SRC_STRESS_001 | Plan water-quality interrelation and sudden-change welfare/stress wording. |
| CLAIM_WX_002 | QV3_029 | approved_for_candidate_planning | water-exchange-management | SRC_WQ_001; SRC_RAS_001 | Plan exchange/treatment/flow as water-quality management wording. |
| CLAIM_WX_003 | QV3_029 | adjacent_only_excluded_from_direct_rules | water-exchange-management | SRC_WQ_001; SRC_RAS_001; SRC_NH3_001 as adjacent boundary | Preserve as cautious boundary hypothesis; do not implement as direct rule. |
| CLAIM_WX_004 | QV3_029 | source_gap_excluded | none | none | Record as direct-source gap only. |
| CLAIM_NH3_001 | QV3_018 | approved_for_candidate_planning | ammonia-management | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | Plan ammonia-pH-temperature-feed-load/testing wording. |
| CLAIM_NH3_002 | QV3_018 | approved_for_candidate_planning | ammonia-management | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | Plan ammonia testing and feed-load control wording. |
| CLAIM_MM_001 | background | background_only_for_candidate_planning | multimodal-perception | SRC_MM_002 | Plan perception background only. |
| CLAIM_MM_002 | background | background_only_for_candidate_planning | multimodal-perception | SRC_POND_001; SRC_FEED_001 | Plan perception background only. |

## Excluded Source Matrix

| source_id | status | reason | planning rule |
|---|---|---|---|
| SRC_MM_001_ACTUAL | not_approved_needs_review | `张锋`/`张铮` seed mismatch unresolved. | Do not use in this candidate plan. |
| SRC_PENDING_001_ACTUAL | not_approved_needs_review | PDF/CAJ mismatch and authority review pending. | Do not use in this candidate plan. |
| SRC_RAS_OLD | archive_only_not_approved | Older RAS guide, current 2022 source approved. | Do not use unless separately approved. |

## Matrix Guardrails

- Approved formal candidate grounding and background-only perception sources must not be merged.
- Adjacent_only claims may be listed as boundary context but must not be planned as direct rules.
- Source_gap claims may be listed only as exclusions.
- No formal triple/path/source IDs are generated by this matrix.
