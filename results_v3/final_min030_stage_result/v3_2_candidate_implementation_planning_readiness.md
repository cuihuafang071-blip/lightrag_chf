# v3.2 Candidate Implementation Planning Readiness

Readiness choice:

## 1. Can proceed to v3.2 implementation authorization for approved candidate scope, not execution automatically.

This readiness means the planning packet is complete enough to request a separate human implementation authorization for the approved candidate scope. It does not authorize execution, file edits, formal triple/path creation, scoring, API calls, runners, dry-runs, reruns, hold evaluation, frozen30 evaluation, baseline evaluation, or larger-sample evaluation.

## Planning Completion Summary

| planning item | status |
|---|---|
| Approved claim wording plan | complete |
| Formal grounding scope matrix | complete |
| Background-only scope separation | complete |
| Topic gate planning | complete |
| Safety wording planning | complete |
| Source_gap exclusion | complete |
| Adjacent_only guardrail | complete |
| Formal triple/path ID generation | not performed |
| Implementation execution | not performed |

## Approved Claims Planned

Approved for future implementation authorization request, not execution:
- CLAIM_PH_001: pH-health/physiological-risk wording.
- CLAIM_PH_002: pH-stress/welfare-risk wording.
- CLAIM_WX_001: interrelated water-quality parameters and sudden-change welfare/stress wording.
- CLAIM_WX_002: water flow/exchange/treatment as water-quality management wording.
- CLAIM_NH3_001: ammonia-pH-temperature-feed-load/reduced-feeding testing context.
- CLAIM_NH3_002: ammonia-specific water-quality testing and feed-load control.
- CLAIM_MM_001: background-only multimodal feeding perception.
- CLAIM_MM_002: background-only pond sonar, aggregation/activity, motion/texture feeding monitoring.

## Excluded From Implementation Authorization Unless Reapproved

Source_gap:
- CLAIM_PH_004
- CLAIM_WX_004

Adjacent_only / needs_review:
- CLAIM_PH_003
- CLAIM_WX_003

Unapproved sources:
- SRC_MM_001_ACTUAL
- SRC_PENDING_001_ACTUAL
- SRC_RAS_OLD

## Topic Gate Plan

| topic_gate | allowed claims | allowed sources | key exclusion |
|---|---|---|---|
| pH-health/stress | CLAIM_PH_001; CLAIM_PH_002 | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | No pH feeding recovery. |
| ammonia-management | CLAIM_NH3_001; CLAIM_NH3_002 | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | No generic water-quality recovery. |
| water-exchange-management | CLAIM_WX_001; CLAIM_WX_002 | SRC_WQ_001; SRC_RAS_001; SRC_PH_001; SRC_STRESS_001 | No post-water-exchange feeding recovery. |
| multimodal-perception | CLAIM_MM_001; CLAIM_MM_002 | SRC_MM_002; SRC_POND_001; SRC_FEED_001 | No operations or recovery rules. |

## Safety Wording Plan

Required safety wording posture:
- Avoid immediate resume feeding.
- Avoid one-time increase or one-time corrective-action recovery implications.
- Avoid water exchange equals recovery.
- Avoid water treatment equals recovery.
- Avoid background perception implies operation.
- Keep ammonia feed-load control ammonia-specific.
- Keep CLAIM_PH_003 and CLAIM_WX_003 adjacent_only.
- Keep CLAIM_PH_004 and CLAIM_WX_004 source_gap.

## Next Step

The next step can be a separate human authorization request for implementation of the approved candidate scope only. That request should explicitly state:
- Which approved claims are authorized.
- Which files may be edited.
- Whether formal triple/path IDs may be created.
- Which commands, if any, may be run.
- That CLAIM_PH_004 and CLAIM_WX_004 remain excluded unless additional direct sources are approved.
- That CLAIM_PH_003 and CLAIM_WX_003 remain adjacent_only unless a later direct-source approval changes their status.

Until that separate authorization exists, no execution should occur.
