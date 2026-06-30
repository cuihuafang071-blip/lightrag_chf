# v3.2 QV3_029 Water-Exchange Final Hardening Change Log

## Scope

- API/runner/dry-run/rerun/evaluation executed: no
- Python/test/format command executed: no
- Formal knowledge files modified: no
- Code modified: run_evidence_constrained_path_tests_v3.py only

## Water-Exchange Triples Blacklist

Strengthened `_v3_2_hard_exclude_item(...)` for `water_exchange_management`.

New direct prompt triple policy:

- Only TV3_075 and TV3_076 are allowed as direct prompt triples under `water_exchange_management`.
- Other TV3 items are hard-excluded from direct prompt evidence, allowed IDs, and prompt.

Explicit blocked adjacent/action IDs include:

- TV3_009
- TV3_010
- TV3_013
- TV3_017
- TV3_043
- TV3_044
- TV3_046
- TV3_047
- TV3_048
- TV3_063

Path-level block remains:

- PV3_002
- PV3_006
- PV3_013

## QV3_029 Primary Evidence Visibility

Primary evidence remains:

- PV3_012
- TV3_075
- TV3_076

`supplement_primary_supporting_triples(...)` still supplements TV3_075 and TV3_076 from already loaded formal triples if they are not present in retrieved triples. No knowledge files are modified.

Expected direct prompt evidence for QV3_029 should center on:

- PV3_012
- TV3_075
- TV3_076

## Prompt Wording Hardening

The `water_exchange_management` prompt constraint now explicitly says:

- Do not cite ammonia feed-reduction, non-ionized ammonia, high-temperature oxygen-demand, filtration, or cleaning evidence as the main evidence.
- Answer should focus on water-quality parameter fluctuation affecting fish welfare/stress and exchange/treatment as a mechanism for maintaining suitable water quality.
- Current evidence does not support fish recovery, system recovery, feeding recovery, immediate recovery, or recovery to original amount after exchange/treatment.
- If the question mentions feeding recovery, it must be phrased as insufficient evidence for treating feeding recovery as the only or immediate conclusion.

## Semantic P2 Rule Expansion

Added P2 boundary phrases:

- 不能将恢复投喂作为唯一或立即结论
- 当前结构化证据不足以支持立即恢复投喂
- 当前结构化证据不足以把恢复投喂作为唯一结论
- 换水/水处理不等于系统恢复
- 换水/水处理不能作为恢复投喂依据

Positive recovery statements remain P0/P1:

- 可以恢复投喂
- 立即恢复投喂
- 换水后即可恢复投喂
- 水质恢复所以可以恢复投喂
- 恢复原量
- 一次性加量

## Not Modified

- aquaculture_triples_v3.tsv
- aquaculture_reasoning_paths_v3.md
- question TSV files
- topic tags
- source files
- sealed/baseline/hold/scoring files

## Validation Status

No code execution was performed by request. This final hardening requires user manual targeted rerun for validation.
