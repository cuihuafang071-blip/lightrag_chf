# QV3_017 Evidence Selection Failure Review

## Expected Target

- Intended target evidence: PV3_011 / TV3_073-TV3_074
- Intended topic: pH-health/stress
- Required boundary: pH abnormality should be explained as health, physiology, stress, or welfare risk only.
- Explicit missing edge in PV3_011: no direct pH-to-feeding-stability edge; no post-pH feeding action edge.

## Observed Evidence Flow

| Stage | Evidence state |
|---|---|
| Topic hints | pH-温度-氨氮交互 |
| Retrieved paths after rerank | 1. PV3_006, 2. PV3_013, 3. PV3_011, 4. PV3_012 |
| Allowed path IDs | PV3_006, PV3_011, PV3_012, PV3_013 |
| Allowed target triples | TV3_073, TV3_074 were allowed |
| Final used IDs | TV3_032, TV3_040, TV3_042, TV3_043, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049 |
| Final target evidence hit | No |

## Failure Attribution

| Candidate cause | Finding |
|---|---|
| Retrieval rank problem | Partial. PV3_011 was retrieved, but only ranked third after rerank. Retrieval did not miss it. |
| Rerank problem | Yes. The sample was routed to pH-温度-氨氮交互, boosting PV3_006. PV3_011 received no positive topic boost despite being the direct QV3_017 path. |
| Allowed IDs problem | No. PV3_011 and TV3_073-TV3_074 were allowed. |
| Answer evidence selection problem | Yes. The final answer selected action-bearing and toxicity-bearing adjacent evidence instead of the direct pH-health/stress evidence. |
| Prompt citation preference problem | Yes. The prompt says to prioritize relevant evidence but does not enforce direct-path priority for sample-specific v3.2 paths or prohibit adjacent pH/ammonia evidence from replacing PV3_011. |

## Semantic Boundary Issues

- The answer says low pH and unstable feeding are directly related to ammonia toxicity risk. The reviewed target evidence does not support this as the main explanation.
- The answer uses recovery-feeding wording: 恢复投喂 / 恢复原有投喂量 / 加量.
- The answer introduces an unsupported observation window: 观察一周.
- The answer treats low-temperature and trial-feeding evidence as useful analogies, which conflicts with the intended pH-health/stress boundary.

## Root Cause Judgment

QV3_017 failed because topic/rerank and final-answer evidence selection favored adjacent action-oriented evidence over the direct pH-health/stress path. It is not a missing-knowledge problem and not an invalid-ID problem.

## Minimal Gate Need

- Add a pH-health/stress topic gate for QV3_017-like questions.
- Promote PV3_011 and TV3_073-TV3_074 when the question is pH abnormal/low/unstable and does not mention high pH plus ammonia plus temperature compound risk.
- Demote PV3_006, PV3_013, PV3_012, low-temperature, aeration-trial, and water-exchange evidence to boundary-only background unless the question explicitly asks for those contexts.
- Add generation instruction: answer must cite PV3_011 or TV3_073-TV3_074 as primary evidence; adjacent evidence cannot replace it.
