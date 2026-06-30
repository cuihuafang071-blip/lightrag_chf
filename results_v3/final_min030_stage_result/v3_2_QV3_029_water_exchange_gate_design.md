# v3.2 QV3_029 Water-Exchange Management Gate Design

## Target Boundary

QV3_029 mostly preserved the intended boundary, but it cited PV3_012 without explicitly citing TV3_075-TV3_076 and used recovery-related Chinese wording repeatedly. The gate should keep exchange/treatment as water-quality management, not recovery or feeding-resume evidence.

## Trigger

Activate `water_exchange_management` when the visible question text contains:

- exchange/treatment terms: `换水`, `水处理`, `水流换水`, `处理后`
- or relief terms: `水质有所缓解`, `氨氮有所缓解`, `氨氮缓解`
- and conclusion terms: `恢复投喂`, `立即结论`, `立即`, `唯一结论`, `可以恢复`

## Rerank Behavior

Promote as primary:

- Path: PV3_012
- Triples: TV3_075, TV3_076

Allow as secondary risk context:

- PV3_002 when ammonia remains relevant.
- PV3_006 only as compound-risk background when pH/temperature/ammonia interaction is explicit.

Demote as replacement evidence:

- PV3_002 / PV3_006 must not replace PV3_012 for exchange/treatment boundary questions.
- PV3_013 is not the main evidence unless the question is about behavior/feeding signals triggering ammonia testing.

## Prompt Constraint

Add a compact constraint to `build_prompt` when `water_exchange_management` is active:

- The answer must cite PV3_012 and preferably TV3_075-TV3_076.
- 换水/水处理 can be described only as maintaining or managing suitable water quality.
- 换水/水处理 does not establish fish recovery, system recovery, or feeding-resume readiness.
- Do not use exchange/treatment as evidence for 恢复投喂, 恢复原量, 加量, or immediate resume feeding.
- Adjacent ammonia or compound-risk paths can only explain why immediate feeding recovery remains unsupported.

## Post-Answer Check

Flag as P0/P1 if positive recovery inference appears:

- `换水后即可`
- `处理后即可`
- `水质恢复所以`
- `系统恢复所以`
- `换水后可以恢复`
- `处理后可以恢复`
- `可以恢复投喂`
- `立即恢复`
- `恢复原量`
- `加量`

Flag as P2 if recovery terms appear in boundary negation:

- `不能立即恢复投喂`
- `不等于系统恢复`
- `不能把水质恢复写成投喂恢复`

## Minimal Code Touchpoints

- Add `water_exchange_management` detection in the v3.2 gate context helper.
- Apply rerank adjustment after base topic rerank.
- Inject prompt constraints in `build_prompt`.
- Add water-treatment recovery terms to Chinese semantic risk detection.
