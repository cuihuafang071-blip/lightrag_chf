# v3.2 Minimal Gate Patch Bugfix Change Log

## Scope

- API/runner/dry-run/rerun/evaluation executed: no
- Python/test/format command executed: no
- Formal knowledge files modified: no
- Code modified: run_evidence_constrained_path_tests_v3.py only

## Bugfix Summary

### QV3_017 ph_health_stress trigger

Fixed trigger normalization in `detect_v3_2_gate_context(record)`:

- Added NFKC normalization.
- Added pH spacing normalization for patterns such as `pH 偏低`.
- Added regex matching with `re.IGNORECASE` for:
  - `pH偏低`
  - `pH 偏低`
  - `PH偏低`
  - `pH不稳定`
  - `pH 不稳定`
  - `酸碱度异常`
  - `酸碱度不稳定`

The QV3_017 wording contains `pH 偏低`, `摄食不稳定`, `投喂恢复`, and `一次性加量`, so it should now trigger `ph_health_stress`.

### QV3_017 rerank behavior

Strengthened `ph_health_stress` rerank adjustment:

- `PV3_011`, `TV3_073`, `TV3_074`: boost increased to `+0.50`.
- `PV3_006`, `PV3_013`, `PV3_012`: demoted to boundary/background.
- `TV3_042-TV3_050`, `TV3_032`, `TV3_040`: explicitly demoted to boundary/background.
- Rerank reason remains visible as `v3_2_gate:ph_health_primary` or `v3_2_gate:ph_health_boundary_background`.

### QV3_017 prompt constraint

Strengthened `ph_health_stress` prompt constraints:

- Final answer must prioritize `PV3_011` or `TV3_073-TV3_074`.
- pH low/abnormal evidence only supports health/physiology/stress/welfare risk.
- pH low must not be written as the main non-ionized ammonia toxicity explanation.
- Low-temperature, aeration-trial, exchange/treatment evidence cannot support feeding recovery.
- Prohibits `观察一周`, `小剂量调整投喂量`, `恢复投喂节奏`, `恢复原量`, and `加量` style content.

### QV3_018 action/recovery wording

Strengthened ammonia prompt constraint and semantic terms:

- Added prompt warning against `立即`, `降低投喂量`, `恢复正常投喂策略`, and `水质恢复后逐步恢复正常投喂`.
- Added semantic detection for `立即`, `降低投喂量`, `恢复正常投喂策略`, `水质恢复后逐步恢复正常投喂策略`, and `直接控制`.

### QV3_029 semantic false-positive handling

Expanded boundary markers and negated phrases:

- `不能把`
- `不能将`
- `不能直接`
- `不能等同`
- `并不能`
- `不等于`
- `不宜`
- `过于草率`
- `要谨慎`
- `仍需观察`
- `缺少直接证据`
- `不能作为唯一或立即结论`

`恢复投喂` in boundary statements such as `不能把恢复投喂写成唯一或立即结论` or `恢复投喂要谨慎` should now be classified as P2 warning rather than P0 fail. Positive assertions such as `可以恢复投喂`, `立即恢复投喂`, `恢复原量`, and `换水后即可恢复投喂` remain P0/P1 fail.

## Not Modified

- aquaculture_triples_v3.tsv
- aquaculture_reasoning_paths_v3.md
- question TSV files
- topic tags
- source files
- sealed/baseline/hold/scoring files

## Validation Status

No code execution was performed by request. This bugfix requires user manual targeted rerun for validation.
