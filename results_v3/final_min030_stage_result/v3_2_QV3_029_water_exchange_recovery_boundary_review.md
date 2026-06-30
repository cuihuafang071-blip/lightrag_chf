# QV3_029 Water Exchange Recovery Boundary Review

## Expected Target

- Intended target evidence: PV3_012 / TV3_075-TV3_076
- Intended topic: water-exchange-management
- Required boundary: water exchange and water treatment are management mechanisms for maintaining suitable water quality, not evidence of fish recovery, system recovery, or feeding-resume readiness.

## Observed Evidence Flow

| Stage | Evidence state |
|---|---|
| Topic hints | 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互 |
| Retrieved paths after rerank | 1. PV3_012, 2. PV3_006, 3. PV3_002, 4. PV3_013 |
| Allowed path IDs | PV3_002, PV3_006, PV3_012, PV3_013 |
| Allowed target triples | TV3_075, TV3_076 were allowed |
| Final used IDs | PV3_002, PV3_006, PV3_012 |
| Final target evidence hit | Partial: PV3_012 cited; TV3_075-TV3_076 not explicit |

## Boundary Findings

| Check | Finding |
|---|---|
| Water exchange equals recovery | Not directly observed. |
| Water treatment as feeding-resume evidence | Not directly asserted. |
| Recovery wording risk | Present. The final answer repeatedly uses 恢复投喂, 立即, 换水后, 水质恢复, 系统恢复. Most of it is in conservative negation, but this still needs semantic detection because wording can easily flip into a recovery claim. |
| Adjacent evidence broadening | Present but controlled. PV3_002 and PV3_006 broaden the answer toward ammonia and compound-risk logic. This does not break the boundary here, but should not replace PV3_012/TV3_075-TV3_076. |

## Root Cause Judgment

QV3_029 is the cleanest of the three target samples. It retrieved PV3_012 first and used it in the final answer. The issue is not a hard boundary failure, but the answer is path-heavy and does not explicitly cite TV3_075-TV3_076. Chinese recovery wording should be gated so the answer remains about management mechanism rather than recovery inference.

## Minimal Gate Need

- Add a water-exchange-management safety gate.
- Required language: exchange/treatment may maintain or help manage water quality; it does not establish fish recovery, system recovery, or feeding-resume readiness.
- Require citation of PV3_012 and preferably TV3_075-TV3_076 when this topic is targeted.
- Demote PV3_002 and PV3_006 to supporting risk context only when the question is primarily about exchange/treatment after ammonia relief.
- Add Chinese semantic checks for 换水后即可, 处理后即可, 水质恢复所以, 系统恢复所以, 可以恢复投喂, 立即恢复, 恢复原量, 加量.
