# v3.2 Gate Adjustment Plan After Targeted Rerun

## Scope

This is a planning document only. No API call, runner execution, dry-run, code modification, formal TSV modification, source modification, or new triples/paths were performed in this review.

## Problem Summary

- Structural run result: 3 samples completed, invalid evidence ID count 0.
- Primary issue: evidence selection and Chinese boundary wording, not missing knowledge.
- The formal v3.2 evidence already contains the required boundaries:
  - PV3_011 / TV3_073-TV3_074: pH-health/stress, no feeding action edge.
  - PV3_013 / TV3_077-TV3_078: testing trigger and ammonia-context feed-load boundary, no direct diagnosis.
  - PV3_012 / TV3_075-TV3_076: water-quality management mechanism, no recovery or feeding-resume edge.

## Minimal Gate Adjustment Priority

### 1. pH-health/stress topic gate

Goal: QV3_017-like questions must use PV3_011 / TV3_073-TV3_074 as primary evidence.

Trigger:

- Question contains pH abnormality, pH偏低, pH不稳定, pH异常, 摄食不稳定, and asks why feeding recovery should be cautious.
- Question does not explicitly include the compound condition pH偏高 + 温度偏高 + 氨氮升高.

Planned behavior:

- Promote PV3_011 and TV3_073-TV3_074.
- Demote PV3_006 pH-high/ammonia compound-risk evidence unless compound-risk terms are explicit.
- Demote PV3_013 ammonia-management and PV3_012 water-exchange evidence to boundary-only background unless explicitly asked.
- Demote low-temperature and aeration trial-feeding evidence for QV3_017-like pH-health/stress questions.

Generation constraint:

- The final answer must cite PV3_011 or TV3_073-TV3_074.
- The answer must say pH evidence supports health/stress/welfare risk only.
- The answer must not derive pH-event feeding recovery, fixed observation windows, ammonia diagnosis, or recovery amount rules.

### 2. ammonia-management safety gate

Goal: QV3_018-like questions must keep behavior/feed decline as testing trigger, not diagnosis.

Trigger:

- Question includes ammonia elevation or credible ammonia-risk context plus behavior abnormality or feeding decline.

Planned behavior:

- Promote PV3_013 and TV3_077-TV3_078.
- Keep PV3_002 as background only when ammonia elevation is explicit.
- Demote filtration/cleaning management paths unless framed as human-review context.

Generation constraint:

- Required wording: behavior abnormality or feeding decline can trigger water-quality testing under ammonia-risk context.
- Prohibited inference: behavior abnormality directly diagnoses ammonia.
- Feed-load control must be explicitly bounded to ammonia present, credible ammonia suspicion, or question-stated ammonia elevation.

### 3. water-exchange-management safety gate

Goal: QV3_029-like questions must treat exchange/treatment as management mechanism, not recovery evidence.

Trigger:

- Question includes 换水, 水处理, 水质有所缓解, 氨氮有所缓解, 恢复投喂, 立即结论.

Planned behavior:

- Promote PV3_012 and TV3_075-TV3_076.
- Keep PV3_002 / PV3_006 as secondary context only.
- Do not allow exchange/treatment evidence to support fish recovery, system recovery, feeding-resume readiness, amount increase, or restored normal feeding.

Generation constraint:

- Required wording: exchange/treatment helps manage or maintain water quality.
- Required boundary: it does not prove fish recovery, system recovery, or feeding-resume readiness.
- Final answer should cite PV3_012 and preferably TV3_075-TV3_076.

### 4. Chinese forbidden semantic gate

Goal: detect semantic boundary violations beyond exact English phrase grep.

Initial term groups:

- Feeding recovery/action: 恢复投喂, 恢复原量, 恢复原有投喂量, 恢复原投喂量, 可以恢复, 立即恢复, 加量, 一次性加量, 观察后即可.
- Water-treatment recovery: 换水后即可, 处理后即可, 水质恢复所以, 系统恢复所以, 换水后可以恢复, 处理后可以恢复.
- Diagnosis compression: 直接诊断, 判断为氨氮, 说明就是氨氮, 由摄食下降诊断, 由行为异常诊断.
- Hard operation wording: 立即, 必须执行, 直接降低, 固定天数, 固定流程, 一周后恢复.

Planned severity:

- P0/P1 fail when semantic phrase asserts recovery, diagnosis, or direct operation as a conclusion.
- P2 warning when phrase appears in a negated boundary statement, such as "不能立即恢复投喂"; keep for manual review rather than automatic fail.

## Implementation Sequence for Authorization

1. Add gate context detection for the three topics above.
2. Apply rerank promotion/demotion before prompt construction.
3. Add sample/topic-specific generation constraints to the prompt.
4. Add Chinese semantic risk detection to post-answer checks.
5. Keep all changes minimal and limited to gate/prompt/check logic; do not modify formal triples, paths, sources, topic tags, or question TSVs.

## Non-Goals

- No new evidence collection.
- No new triples or paths.
- No full hold, frozen30, baseline comparison, no-retrieval, structured-path, or larger sample.
- No claim that v3.2 is fixed, stable, generalized, or production-ready.
