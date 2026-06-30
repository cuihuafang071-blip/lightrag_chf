# v3.2 Topic Gate Planning After Human Approval

This topic gate plan is a planning artifact only. It does not implement topic tags, triples, paths, TSV rows, or scoring changes.

## Gate 1: pH-health/stress

Allowed sources:
- SRC_PH_001
- SRC_WQ_001
- SRC_STRESS_001

Allowed claims:
- CLAIM_PH_001
- CLAIM_PH_002

Adjacent-only claim:
- CLAIM_PH_003 may be mentioned only as cautious, non-direct context and must not become a rule.

Source-gap claim:
- CLAIM_PH_004 is excluded and must remain a source gap.

Allowed wording function:
- Explain pH abnormality, low/inappropriate pH or pH instability as a fish-health, physiological, welfare or stress risk.

Forbidden wording function:
- No feeding recovery after pH fluctuation.
- No immediate resume feeding after pH correction.
- No species-specific pH threshold unless separately approved.
- No use of background perception sources as pH operation support.

## Gate 2: ammonia-management

Allowed sources:
- SRC_NH3_001
- SRC_WQ_001 as supporting guideline context
- SRC_RAS_001 as RAS observation/stability context

Allowed claims:
- CLAIM_NH3_001
- CLAIM_NH3_002

Allowed wording function:
- Explain ammonia risk with pH and temperature.
- Explain reduced feeding or behavior change as a water-quality testing trigger.
- Explain ammonia-specific feed-load control when ammonia is present.

Forbidden wording function:
- No generic water-quality recovery rule.
- No pH-event feeding recovery.
- No water-exchange feeding recovery.
- No claim that all reduced feeding indicates ammonia.

## Gate 3: water-exchange-management

Allowed sources:
- SRC_WQ_001
- SRC_RAS_001
- SRC_PH_001 and SRC_STRESS_001 for water-quality fluctuation/stress context

Allowed claims:
- CLAIM_WX_001
- CLAIM_WX_002

Adjacent-only claim:
- CLAIM_WX_003 may be retained only as cautious boundary context: exchange/treatment are management actions, not proof of recovery. It is not a direct rule.

Source-gap claim:
- CLAIM_WX_004 is excluded and must remain a source gap.

Allowed wording function:
- Explain that water-quality parameters are interrelated.
- Explain that sudden or unstable water-quality changes can affect welfare/stress.
- Explain that water flow, exchange and treatment are management mechanisms for appropriate water quality.

Forbidden wording function:
- No water exchange equals recovery.
- No immediate feed-resume rule after exchange/treatment.
- No formal "do not resume feeding immediately" rule without direct source.
- No pond-specific exchange rule from RAS-only evidence.

## Gate 4: multimodal-perception

Allowed sources:
- SRC_MM_002
- SRC_POND_001
- SRC_FEED_001

Allowed claims:
- CLAIM_MM_001
- CLAIM_MM_002

Allowed wording function:
- Explain multimodal feeding perception as background context.
- Explain pond sonar monitoring, spatial position, aggregation, activity, motion and texture as feeding-state monitoring features.

Forbidden wording function:
- No water-quality operation.
- No pH/ammonia/exchange intervention rule.
- No inference that perception evidence closes source gaps for recovery claims.

## Cross-Gate Separation Rules

| from_gate | to_gate | allowed bridge | forbidden bridge |
|---|---|---|---|
| pH-health/stress | ammonia-management | pH may be mentioned as a factor in ammonia toxicity only via approved ammonia sources. | Do not use ammonia feed-control to create pH recovery rules. |
| pH-health/stress | water-exchange-management | Water-quality fluctuation may be shared as general context. | Do not move pH fluctuation into feeding recovery. |
| ammonia-management | water-exchange-management | Feed-load control is ammonia-specific and may be mentioned only under ammonia conditions. | Do not use ammonia feed reduction to justify generic post-exchange feeding rules. |
| multimodal-perception | any management gate | Perception may remain background for feeding-state monitoring. | Do not use perception background to authorize operations or recovery decisions. |

## Planning Checklist

Before any future implementation authorization request:
- Confirm every proposed candidate statement is assigned to exactly one primary gate.
- Confirm every source used is approved for that gate.
- Confirm no source_gap claim appears as a candidate rule.
- Confirm adjacent_only claims are labeled non-direct.
- Confirm background-only claims remain non-operational.
