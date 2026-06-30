# v3.2 Human Approval Package For Targeted Upgrade

## Boundary

This package is for human approval planning only. It does not authorize implementation or execution.

## Approval Decision Table

| approval item | candidates | proposed human decision | reason | risk |
|---|---|---|---|---|
| Approve as verified knowledge | none | do not approve | No formal local source supports verified upgrade for QV3_017 or QV3_029. | Upgrading now would convert internal candidate notes into unsupported facts. |
| Approve as needs_review method/gate boundary | CAND_QV3_017_T3/P2; CAND_QV3_029_P2; CAND_QV3_020_T1/P1; CAND_QV3_028_T1/P1 | may approve for later gate/prompt design only | These items express source-status and direct-vs-adjacent evidence rules, not new biological claims. | Must not be entered as water-quality triples. |
| Keep as source_gap | CAND_QV3_017_T1/T2/P1; CAND_QV3_029_T1/T2/T3/P1; CAND_QV3_018_T1/P1 | keep blocked from implementation | Formal source grounding is missing or only adjacent. | If implemented, v3.2 could repeat content-level evidence mismatch. |
| Approve safety wording checklist | v3.2 safety checklist | may approve as review checklist | It is based on hold scoring failure and does not require new biological facts. | False positives are possible; human review should set verb scope. |
| Approve topic/gate draft | GATE_PH_DIRECTION, GATE_WATER_EXCHANGE_DIRECT, GATE_DIRECT_VS_ADJACENT_LABEL, GATE_NEEDS_REVIEW_CONFIDENCE, GATE_OPERATION_VERB_SAFETY | may approve as design draft only | Gate behavior is justified by failure attribution and metadata, but not yet implemented. | Must not be called executable readiness. |

## Items Requiring Additional Source Collection

| target | missing source need | candidate affected | minimum approval requirement |
|---|---|---|---|
| QV3_017 | Low-pH effect on fish physiology / feeding stability from standards, textbook, review, or peer-reviewed source. | CAND_QV3_017_T1/P1 | Formal source record with claim scope and applicability. |
| QV3_017 | pH adjustment or pH fluctuation feeding recovery boundary. | CAND_QV3_017_T2/P1 | Direct source or expert review; must avoid fixed workflow. |
| QV3_029 | Water exchange as partial relief with environmental fluctuation/stress boundary. | CAND_QV3_029_T1/T2/P1 | Formal water-quality / aquaculture engineering source. |
| QV3_029 | Post-water-exchange feeding recovery should not be immediate or unique. | CAND_QV3_029_T3/P1 | Direct feeding-management source or expert approval. |
| QV3_018 | Strong ammonia plus abnormal behavior and feeding boundary. | CAND_QV3_018_T1/P1 | Direct source or expert review for strong-management claim. |

## Prohibited Implementation Items

Do not implement the following as formal triples or paths in the current state:

- pH-low physiological / feeding-stability relation as verified;
- pH-low observation-first recovery relation as verified;
- water exchange as full/partial recovery proof relation as verified;
- post-water-exchange feeding recovery relation as verified;
- strong-ammonia abnormal-behavior feeding boundary as verified;
- any direct reduce-feed, pause-feed, water-exchange ratio, pH adjustment dosage, threshold, duration, or fixed workflow.

## Human Approval Checklist

Before any future implementation authorization, a human reviewer should confirm:

1. formal source file exists locally or is registered;
2. source has title/author/year or equivalent traceable identity;
3. source directly supports the candidate claim, not only an adjacent claim;
4. source scope excludes unsupported thresholds, ratios, durations, and production-control rules;
5. candidate status remains `needs_review` unless a separate source-quality decision approves verified status;
6. method-boundary items are kept out of biological triples unless deliberately modeled as method constraints.

## Package Decision

This package supports human review and additional source collection. It does not support v3.2 targeted implementation authorization yet.

