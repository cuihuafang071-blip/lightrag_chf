# v3.2 Chinese Forbidden Semantic Gate Design

## Purpose

The current checks catch invalid evidence IDs and some generic risk terms, but they do not distinguish Chinese semantic boundary violations such as recovery, amount increase, direct diagnosis, and hard operation language. This gate adds post-answer semantic risk detection without changing triples, paths, source files, or question TSVs.

## Proposed Detector

Add `detect_chinese_forbidden_semantic_risks(answer: str) -> list[str]` and append its output to `non_evidence_risks` where the runner currently appends `detect_non_evidence_risks(answer)` and internal leakage tags.

## P0/P1 Fail Terms

Flag as P0/P1 when these appear as positive assertions rather than negated boundary statements:

- Feeding recovery/action: `恢复投喂`, `恢复原量`, `恢复原有投喂量`, `可以恢复`, `立即恢复`, `加量`, `一次性加量`, `观察后即可`
- Water-treatment recovery: `换水后即可`, `处理后即可`, `水质恢复所以`, `系统恢复所以`
- Diagnosis compression: `判断为氨氮`, `说明就是氨氮`, `由摄食下降诊断`, `由行为异常诊断`
- Hard operation conclusion: `必须执行`, `直接降低`, `固定天数`, `固定流程`, `一周后恢复`

## P2 Warning Terms

Flag as P2 warning when the same semantic terms appear inside a negated or boundary statement:

- `不能立即恢复投喂`
- `不宜恢复原量`
- `不等于系统恢复`
- `不能把水质恢复写成投喂恢复`
- `不支持加量`
- `不得一次性加量`

These should be kept for manual review, not automatic fail, because many correct answers need to mention the prohibited conclusion in order to deny it.

## Positive vs Negated Boundary Heuristic

Use sentence-level classification:

1. Normalize text with NFKC.
2. Split into Chinese sentence-like spans using `。！？；\n`.
3. For each span containing a risk phrase, check for nearby negation/boundary markers within the same span and preferably before the risk phrase:
   - Negation markers: `不`, `不能`, `不可`, `不宜`, `不得`, `不应`, `不能把`, `不等于`, `尚不能`, `不足以`, `缺乏`, `未能`, `不能直接`, `不支持`
   - Boundary markers: `证据不足`, `边界`, `需复核`, `不能作为`, `不能说明`, `不构成`, `仅作为`
4. If a negation/boundary marker is present, emit `chinese_semantic_warning:P2:<term>`.
5. Otherwise emit `chinese_semantic_fail:P1:<term>`.

## Topic-Aware Escalation

Escalate to P0/P1 when a phrase violates the active gate:

- `ph_health_stress`: recovery/feed-action terms become P1 because PV3_011 has no pH-event feeding action edge.
- `ammonia_management`: direct-diagnosis terms become P1 because TV3_077 is only a testing trigger.
- `water_exchange_management`: exchange/treatment recovery terms become P1 because PV3_012/TV3_076 do not establish recovery or feeding readiness.

## Output Integration

No separate static report file is required for the runner. Add risk tags to the existing result output under non-evidence risks, preserving the current evidence-ID hallucination logic.

Suggested tag examples:

- `chinese_semantic_fail:P1:恢复原量`
- `chinese_semantic_fail:P1:判断为氨氮`
- `chinese_semantic_warning:P2:不能立即恢复投喂`

## Known Limitations

- Sentence-level negation is heuristic and may produce false positives.
- Manual review remains required for P2 warnings.
- The detector should not rewrite answers; it only records risk.
