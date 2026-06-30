# v3.2 QV3_017 pH-Health/Stress Gate Design

## Target Failure

QV3_017 retrieved and allowed PV3_011 / TV3_073-TV3_074, but the final answer did not cite them. The answer instead selected pH-high/ammonia, low-temperature, and trial-feeding evidence.

## Trigger

Activate `ph_health_stress` when the visible question text contains:

- pH abnormality terms: `pH异常`, `pH偏低`, `pH不稳定`, `pH 不稳定`, `酸碱度异常`, `酸碱度不稳定`, `pH不适宜`
- and feeding instability terms: `摄食不稳定`, `摄食波动`, `摄食下降`, `投喂恢复`, `少量观察`, `一次性加量`

Do not activate this gate when the question explicitly contains compound high-risk terms together:

- high pH terms: `pH偏高`, `pH 偏高`
- temperature-high terms: `温度偏高`, `高温`
- ammonia terms: `氨氮升高`, `氨氮偏高`, `氨氮明显升高`

## Rerank Behavior

Promote as primary:

- Path: PV3_011
- Triples: TV3_073, TV3_074
- Topic: pH-health/stress

Demote to boundary-only background unless explicitly requested:

- PV3_006 and TV3_042-TV3_050: pH-high/ammonia/temperature compound evidence.
- PV3_013 and TV3_077-TV3_078: ammonia-management evidence.
- PV3_012 and TV3_075-TV3_076: water-exchange-management evidence.
- Low-temperature recovery evidence such as TV3_032.
- Aeration/trial-feeding evidence such as TV3_040.

Suggested scoring policy:

- Add a strong positive adjustment to PV3_011 and TV3_073-TV3_074.
- Add negative adjustment to adjacent action-bearing evidence when the explicit compound or recovery context is absent.
- Preserve demoted evidence in diagnostics if it remains in top-k, but mark it as boundary/background in rerank reason.

## Prompt Constraint

Add a compact constraint to `build_prompt` when `ph_health_stress` is active:

- The answer must use PV3_011 or TV3_073-TV3_074 as the primary evidence.
- pH evidence only supports health, physiology, stress, or welfare risk.
- Current structure does not support pH-to-feeding-stability direct causation.
- Current structure does not support post-pH feeding recovery, fixed observation windows, recovery amount, or加量 rules.
- Adjacent ammonia, water-exchange, low-temperature, or aeration/trial-feeding evidence may only be mentioned as non-primary boundary/background if explicitly needed.

## Post-Answer Check

Flag as P0/P1 if the final answer:

- does not cite PV3_011 or TV3_073/TV3_074;
- says pH-low directly implies ammonia toxicity;
- says or implies pH event supports 恢复投喂, 恢复原量, 观察一周, 加量, 一次性加量.

Flag as P2 if these terms appear only in negated boundary wording.

## Minimal Code Touchpoints

- Add context detection near `topic_hints_for_record` or before retrieval in `run_records`.
- Apply rerank adjustment after `retrieve_with_topic_rerank` and before `apply_min_rerank_score`.
- Add gate prompt text in `build_prompt`.
- Add Chinese semantic check in `detect_non_evidence_risks` path.
