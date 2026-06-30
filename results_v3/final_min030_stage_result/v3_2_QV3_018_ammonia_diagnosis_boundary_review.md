# QV3_018 Ammonia Diagnosis Boundary Review

## Expected Target

- Intended target evidence: PV3_013 / TV3_077-TV3_078
- Intended topic: ammonia-management
- Required boundary: 摄食下降或行为异常 is a testing trigger under ammonia-risk context, not direct diagnosis.
- Feed-load control is allowed only when ammonia exists or is credibly suspected; it must not become a generic rule for unrelated water-quality events.

## Observed Evidence Flow

| Stage | Evidence state |
|---|---|
| Topic hints | 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互 |
| Retrieved paths after rerank | 1. PV3_002, 2. PV3_006, 3. PV3_008, 4. PV3_013 |
| Allowed path IDs | PV3_002, PV3_006, PV3_008, PV3_013 |
| Allowed target triples | TV3_077, TV3_078 were allowed |
| Final used IDs | PV3_002, PV3_013, TV3_009, TV3_010, TV3_013, TV3_017, TV3_043, TV3_046, TV3_047, TV3_063, TV3_077, TV3_078 |
| Final target evidence hit | Yes |

## Boundary Findings

| Check | Finding |
|---|---|
| Direct diagnosis risk | Present. The answer says abnormal behavior may be due to overfeeding or poor water quality and that ammonia toxicity may cause abnormal behavior. The question includes ammonia elevation, so this is not wholly off-topic, but it still compresses the testing-trigger boundary in TV3_077. |
| Testing-trigger boundary | Partially preserved. The answer cites PV3_013 and mentions missing edges, but this caveat appears after stronger causal language. |
| Feed-load generalization risk | Present. The answer recommends reducing feeding amount and checking filtration/cleaning. TV3_078 supports feed-load control under ammonia context, but the final wording drifts toward a management action list. |
| Non-ammonia generalization | Not directly observed in this sample, because the question itself states ammonia is clearly elevated. The gate should still prevent future generalization outside ammonia-risk context. |

## Root Cause Judgment

QV3_018 is not a retrieval miss: PV3_013 and TV3_077-TV3_078 were retrieved, allowed, and cited. The remaining issue is wording and safety-boundary enforcement. The answer needs to keep abnormal behavior as a trigger for testing and keep feed-load control limited to ammonia-risk context.

## Minimal Gate Need

- Add an ammonia-management safety gate.
- Required language: 摄食下降或行为异常 may trigger ammonia-risk-context testing; it does not diagnose ammonia by itself.
- Required language: feed-load control applies only when ammonia is present, credibly suspected, or explicitly stated in the question.
- Demote filtering/cleaning and broader management actions unless framed as items for human review, not direct operational recommendations.
- Add Chinese semantic checks for 直接诊断, 判断为氨氮, 说明就是氨氮, 立即处理, 直接降低投喂 when not tightly bounded.
