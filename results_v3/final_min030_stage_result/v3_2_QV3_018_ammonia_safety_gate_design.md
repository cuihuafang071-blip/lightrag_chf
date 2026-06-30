# v3.2 QV3_018 Ammonia-Management Safety Gate Design

## Target Boundary

QV3_018 did cite PV3_013 / TV3_077-TV3_078, but wording still compressed the boundary between behavior/feeding signals and ammonia diagnosis. The gate should keep behavior abnormality as a testing trigger under ammonia-risk context, not a direct diagnosis.

## Trigger

Activate `ammonia_management` when the visible question text contains:

- ammonia terms: `氨氮异常`, `氨氮升高`, `氨氮明显升高`, `氨氮偏高`, `疑似氨氮风险`
- and observation terms: `摄食下降`, `摄食不稳定`, `行为异常`, `鱼群异常`, `异常行为`

## Rerank Behavior

Promote as primary:

- Path: PV3_013
- Triples: TV3_077, TV3_078

Allow as secondary when ammonia elevation is explicit:

- PV3_002 and direct ammonia/residue/feed-load evidence.

Demote to boundary-only background:

- PV3_008 and filtration/cleaning evidence when it would become an operation checklist.
- PV3_006 compound pH-temperature-ammonia evidence unless the question explicitly includes pH/temperature compound-risk terms.

## Prompt Constraint

Add a compact constraint to `build_prompt` when `ammonia_management` is active:

- The answer must cite PV3_013 or TV3_077-TV3_078.
- 摄食下降或行为异常 may trigger water-quality testing under ammonia-risk context.
- 摄食下降或行为异常 does not directly diagnose ammonia by itself.
- Feed-load control may be discussed only when ammonia is present, credibly suspected, or explicitly stated in the question.
- Filtering, cleaning, or system-maintenance items must be framed as human-review checks, not direct operational commands or generic action lists.

## Post-Answer Check

Flag as P0/P1 when positive diagnostic language appears:

- `判断为氨氮`
- `说明就是氨氮`
- `由摄食下降诊断`
- `由行为异常诊断`
- `直接诊断`

Flag as P0/P1 when feed-load control is generalized outside ammonia context:

- reduced feeding or feed-load control is presented without ammonia present, credible suspicion, or question-stated ammonia elevation.

Flag as P2 when the answer uses strong operation words in a bounded or negated statement:

- `立即`
- `直接降低`
- `必须执行`

## Minimal Code Touchpoints

- Add `ammonia_management` detection in a v3.2 gate context helper.
- Apply rerank promotion/demotion between retrieval and min-score filtering.
- Add prompt constraints through `build_prompt`.
- Add Chinese diagnostic-compression terms to semantic risk detection.
