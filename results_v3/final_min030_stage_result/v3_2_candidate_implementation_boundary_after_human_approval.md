# v3.2 Candidate Implementation Boundary After Human Approval

This is a boundary draft for later candidate implementation planning only. It is not implementation. It does not authorize edits to code, TSV, triples, paths, topic tags, formal knowledge sources, sealed scoring, baseline scoring or hold scoring.

## Readiness Boundary

Current readiness:

1. Can proceed to v3.2 candidate implementation planning, not execution.

Reason:
- Human approval has selected formal candidate grounding sources and background-only perception sources.
- Direct source gaps remain for post-pH-fluctuation feeding recovery and post-water-exchange feeding recovery.
- Adjacent-only claims remain non-executable without additional direct support or explicit later human authorization.

## Candidate Planning May Include

Formal candidate grounding, planning only:
- pH/health/stress:
  - Use SRC_PH_001, SRC_WQ_001 and SRC_STRESS_001 to plan conservative wording that abnormal or inappropriate pH can affect fish health, physiology, stress or welfare.
- Water-quality fluctuation:
  - Use SRC_PH_001, SRC_WQ_001, SRC_STRESS_001 and SRC_RAS_001 to plan conservative wording that water-quality parameters are interrelated and sudden/unstable changes can affect welfare or stress.
- Water exchange/treatment as management:
  - Use SRC_WQ_001 and SRC_RAS_001 to plan wording that water flow, water exchange and water treatment are management mechanisms for maintaining appropriate water quality.
- Ammonia-pH-temperature-feed-load/testing boundary:
  - Use SRC_NH3_001, SRC_WQ_001 and SRC_RAS_001 to plan ammonia-specific wording about pH, temperature, reduced feeding behavior, testing and feed-load control.
- RAS stability/observation:
  - Use SRC_RAS_001 to plan RAS-specific wording about stable conditions, fish/water management and observing fish behavior, water quality and flow.

Background-only planning:
- Use SRC_MM_002 for multimodal feeding perception using water-quality, sound and vision.
- Use SRC_POND_001 for pond sonar feeding monitoring using spatial position, aggregation density and activity.
- Use SRC_FEED_001 for motion/texture feeding quantification.

## Candidate Planning Must Not Include

- No direct v3.2 implementation.
- No formal triple ID or path ID.
- No TSV row draft intended as final data.
- No edits to `aquaculture_triples_v3.tsv`.
- No edits to `aquaculture_reasoning_paths_v3.md`.
- No edits to source originals.
- No runner/API/scoring/dry-run/rerun/rescore command.
- No source upgrade for SRC_MM_001_ACTUAL, SRC_PENDING_001_ACTUAL or SRC_RAS_OLD.
- No implementation wording that treats background-only perception papers as water-quality operation sources.

## Claim-Level Boundary

| claim_id | planning_status | allowed_candidate_boundary | forbidden_boundary |
|---|---|---|---|
| CLAIM_PH_001 | approved_planning | Plan pH/health/physiological-risk candidate wording. | No species threshold; no implementation. |
| CLAIM_PH_002 | approved_planning | Plan pH/stress or pH/welfare-risk candidate wording. | No scored rule; no implementation. |
| CLAIM_PH_003 | adjacent_only_planning_hold | May note as adjacent context only if clearly labeled non-direct. | Do not implement; do not convert to direct support. |
| CLAIM_PH_004 | source_gap_no_planning_execution | Document direct source gap only. | Do not write post-pH-fluctuation feeding recovery as a rule. |
| CLAIM_WX_001 | approved_planning | Plan water-quality interrelation and sudden-change welfare/stress wording. | No recovery timing inference. |
| CLAIM_WX_002 | approved_planning | Plan water exchange/treatment/flow as management wording. | Do not state exchange/treatment equals recovery. |
| CLAIM_WX_003 | adjacent_only_planning_hold | May preserve as cautious adjacent boundary for future review. | Do not implement "not equal recovery" as formal rule without direct source. |
| CLAIM_WX_004 | source_gap_no_planning_execution | Document direct source gap only. | Do not write post-water-exchange feeding recovery as a rule. |
| CLAIM_NH3_001 | approved_planning | Plan ammonia-pH-temperature-feed-load/reduced-feeding testing context. | No generic water-quality recovery rule. |
| CLAIM_NH3_002 | approved_planning | Plan ammonia-specific testing and feed-load control wording. | No broad pH or exchange recovery rule. |
| CLAIM_MM_001 | background_only_planning | Plan perception-background wording only. | No intervention or management rule. |
| CLAIM_MM_002 | background_only_planning | Plan perception-background wording only. | No intervention or management rule. |

## Forbidden Formal Rules

The following must not be written into formal knowledge artifacts from this approval record:
- After pH fluctuation, feeding can resume once fish are observed.
- After pH fluctuation, feeding must resume or can resume immediately.
- After water exchange, feeding can resume.
- After water exchange, feeding cannot resume immediately as a formal rule.
- Water exchange or water treatment means system recovery.
- Background perception features determine water-quality intervention decisions.

## Candidate Planning Output Constraints

Any later candidate implementation planning document should:
- Cite only approved source IDs for formal candidate grounding.
- Label SRC_MM_002, SRC_POND_001 and SRC_FEED_001 as background-only.
- Label CLAIM_PH_003 and CLAIM_WX_003 as adjacent_only.
- Label CLAIM_PH_004 and CLAIM_WX_004 as source_gap.
- Keep candidate language separate from final triples/paths/TSV edits.
