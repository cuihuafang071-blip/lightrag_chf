# v3.2 Gate Hardening Bugfix Change Log

## Scope

- API/runner/dry-run/rerun/evaluation executed: no
- Python/test/format command executed: no
- Formal knowledge files modified: no
- Code modified: run_evidence_constrained_path_tests_v3.py only

## Hard Evidence Narrowing

Added hard narrowing before allowed-ID construction and prompt construction:

- `apply_v3_2_hard_narrowing`
- `_v3_2_hard_exclude_item`
- `_retrieved_item_id_and_topic`

For `ph_health_stress`:

- Primary evidence is preserved through boosted path/triples: PV3_011, TV3_073, TV3_074.
- Adjacent evidence is blocked from final retrieved evidence and therefore from allowed IDs/prompt:
  - PV3_006, PV3_013, PV3_012
  - TV3_042-TV3_050
  - TV3_032
  - TV3_040
  - low-temperature and aeration-trial topics

For `ammonia_management`:

- Primary evidence remains PV3_013, TV3_077, TV3_078.
- Filtering/cleaning operation evidence, including PV3_008 / filtering-maintenance topic, is blocked from direct prompt evidence.
- PV3_002 can remain secondary when ammonia is explicit.
- PV3_006 remains secondary risk context and is not promoted as primary.

For `water_exchange_management`:

- Primary evidence remains PV3_012, TV3_075, TV3_076.
- PV3_002 / PV3_006 / PV3_013 remain secondary context only, with rerank reason marking from the existing v3.2 gate.

## Chinese Semantic Classification

Expanded positive fail terms:

- 可以恢复投喂
- 立即恢复投喂
- 换水后即可恢复投喂
- 处理后即可恢复投喂
- 水质恢复所以可以恢复投喂
- 恢复原量
- 一次性加量
- 必须立即
- 直接执行

Expanded P2 boundary phrases:

- 不立即恢复投喂
- 不宜立即恢复投喂
- 不能把恢复投喂写成唯一或立即结论
- 不能把恢复投喂写成唯一或立即的结论
- 不宜笼统地将恢复投喂视作唯一或立即结论
- 不是恢复投喂依据
- 不能作为恢复投喂依据
- 未直接给出恢复投喂时机
- 未提供恢复投喂流程
- 不能直接恢复
- 不应立即恢复
- 需复核后再判断

Boundary classification now checks markers across the whole sentence, not only before the risky term. This is intended to classify phrases like "恢复投喂要谨慎" as P2 warning rather than P0/P1 fail.

## Per-Sample Gate Status

Added per-sample output fields:

- `v3_2_gate_status`
- `v3_2_primary_evidence_hit`
- `v3_2_semantic_fail_count`
- `v3_2_manual_scoring_ready`

Rules:

- invalid evidence IDs -> not ready
- P0/P1 semantic fail -> not ready
- required primary evidence not hit -> not ready
- adjacent evidence replacing primary evidence -> not ready
- only P2 warning with primary evidence hit -> manual review possible, not full hold

## Not Modified

- aquaculture_triples_v3.tsv
- aquaculture_reasoning_paths_v3.md
- question TSV files
- topic tags
- source files
- sealed/baseline/hold/scoring files

## Validation Status

No code execution was performed by request. This hardening requires user manual targeted rerun for validation.
