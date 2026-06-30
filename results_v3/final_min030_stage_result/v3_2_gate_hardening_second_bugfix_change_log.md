# v3.2 Gate Hardening Second Bugfix Change Log

## Scope

- API/runner/dry-run/rerun/evaluation executed: no
- Python/test/format command executed: no
- Formal knowledge files modified: no
- Code modified: run_evidence_constrained_path_tests_v3.py only

## Hard Narrowing Fallback Fix

Fixed the unsafe fallback behavior in `apply_v3_2_hard_narrowing`.

Previous behavior:

- If all retrieved items were excluded, hard narrowing returned the original excluded items.

New behavior:

- Hard narrowing returns the narrowed list even when empty.
- Removed IDs are returned as diagnostics.
- Excluded evidence no longer re-enters direct retrieved evidence, allowed IDs, or prompt through fallback.

## Primary Supporting Triples Visibility

Added `supplement_primary_supporting_triples`.

When a gate is active, the runner may supplement only the gate's primary supporting triples from already loaded formal triples:

- `ph_health_stress`: TV3_073, TV3_074
- `ammonia_management`: TV3_077, TV3_078
- `water_exchange_management`: TV3_075, TV3_076

No non-primary triples are supplemented. No knowledge files are modified.

## QV3_018 Action-Like Evidence Isolation

Strengthened ammonia hard narrowing:

- Blocks PV3_008 / filtering-cleaning operation evidence.
- Blocks PV3_002 and PV3_006 from direct prompt evidence.
- Blocks action-like or compound-risk triples:
  - TV3_013
  - TV3_017
  - TV3_042-TV3_050

The intended direct prompt evidence for QV3_018 should now center on PV3_013 and TV3_077-TV3_078.

## QV3_029 P0/P2 Classification Fix

Changed Chinese semantic sentence handling:

- If a sentence matches a complete negated/boundary phrase, the sentence emits P2 warning and skips positive P0/P1 term classification.
- This prevents the same sentence from producing both P2 and P0/P1 for terms like `恢复投喂` and `立即`.

Boundary phrases include:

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

Positive phrases such as `可以恢复投喂`, `立即恢复投喂`, `换水后即可恢复投喂`, `恢复原量`, `一次性加量`, `必须立即`, and `直接执行` remain P0/P1 fails.

## New Diagnostics

Added per-sample output fields:

- `v3_2_hard_narrowing_removed_ids`
- `v3_2_direct_prompt_evidence_ids`
- `v3_2_blocked_ids_present_in_prompt`

`v3_2_gate_status` now fails if blocked IDs are still present in direct prompt evidence.

## Not Modified

- aquaculture_triples_v3.tsv
- aquaculture_reasoning_paths_v3.md
- question TSV files
- topic tags
- source files
- sealed/baseline/hold/scoring files

## Validation Status

No code execution was performed by request. This second hardening bugfix requires user manual targeted rerun for validation.
