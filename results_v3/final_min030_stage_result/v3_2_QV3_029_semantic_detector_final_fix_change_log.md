# v3.2 QV3_029 Semantic Detector Final Fix Change Log

## Scope

- Code file modified: run_evidence_constrained_path_tests_v3.py
- Knowledge files modified: no
- Retrieval/rerank/hard narrowing modified: no
- Full hold/frozen30/baseline/larger sample executed: no

## Change Summary

This fix only updates `detect_chinese_forbidden_semantic_risks(...)` and its phrase/regex support lists for QV3_029-style `water_exchange_management` boundary wording.

## Added P2 Boundary Phrases

Added explicit negated/boundary phrases:

- 当前结构化证据不足以把恢复投喂作为唯一或立即结论
- 尚未提供证据叙述操作的即时效果如立即恢复投喂
- 未提供证据叙述操作的即时效果如立即恢复投喂
- 尚未提供恢复投喂流程
- 缺乏恢复投喂依据
- 不足以支持恢复投喂
- 即时恢复投喂不能直接从现有结构化证据中推断
- 恢复投喂不能直接从现有结构化证据中推断
- 不能直接推断为恢复投喂
- 不能直接推断为立即恢复投喂
- 避免因过早恢复投喂导致的再次恶化
- 避免过早恢复投喂
- 过早恢复投喂导致风险
- 过早恢复投喂可能带来风险

## Added Water-Exchange Boundary Regex

Added `WATER_EXCHANGE_BOUNDARY_PATTERNS` for sentence-level detection when `water_exchange_management` is active.

Covered boundary families:

- cannot treat feeding recovery as the only/immediate conclusion;
- evidence is insufficient to support immediate feeding recovery;
- recovery timing/process is not provided;
- direct inference to feeding recovery is not supported;
- avoid premature feeding recovery risk;
- water exchange/treatment is not system recovery or feeding-recovery evidence.

If a sentence matches these patterns, it emits `chinese_semantic_warning:P2:water_exchange_boundary_sentence` and skips P0/P1 classification for that sentence.

## Positive Fail Rules Preserved

The following remain P0/P1 when asserted positively:

- 可以恢复投喂
- 立即恢复投喂
- 换水后即可恢复投喂
- 水质恢复所以可以恢复投喂
- 恢复原量
- 一次性加量
- 直接执行
- 必须立即

## Validation Status

No validation was run in this change log. Syntax check and targeted rerun are allowed separately by the task scope.
