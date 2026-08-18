# Manual contract-aligned hold7 API observation execution manifest

## Run identity

- Stage: `manual_final_method_contract_aligned_hold7_API_execution_package_preparation`
- Manual execution owner: `user`
- Codex API performed: `no`
- Fresh run directory: `/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/manual_contract_aligned_hold7_API_observation_20260710T134450Z`
- Directory initially empty: `yes`
- Directory empty check performed before package files were written: `PASS`
- Production code modified for this package: `no`
- Secrets inspected or serialized: `no`

## Frozen sources and SHA256

| Source | Absolute path | SHA256 |
| --- | --- | --- |
| hold7 question TSV | `/Users/cuihuafang/projects/LightRAG/results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` |
| triples | `/Users/cuihuafang/projects/LightRAG/aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` |
| paths | `/Users/cuihuafang/projects/LightRAG/aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` |
| runner | `/Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v3.py` | `7760221e70d8fd9dbda8ac7630fe5d68e3559973704346c22e5fa7377896fb6e` |
| controller | `/Users/cuihuafang/projects/LightRAG/evidence_constrained_explanation_controller_v1.py` | `cf32a8e3bf4864cc8ea5075fcd254135bf2d42498abdbe067a62587c2741759f` |
| evaluation | `/Users/cuihuafang/projects/LightRAG/evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |
| semantic taxonomy | `/Users/cuihuafang/projects/LightRAG/semantic_boundary_taxonomy.py` | `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e` |

- Seven source hashes recorded: `yes`

## Python and import preflight

- Exact Python executable: `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3`
- Python version: `3.13.7`
- Compile preflight for runner/controller/evaluation/taxonomy: `PASS`
- Import preflight for runner/controller/evaluation/taxonomy: `PASS`

## Frozen model and execution mode

- Inline model literal: `Qwen/Qwen2.5-14B-Instruct`
- Existing `LLM_MODEL` value inspected: `no`
- `--final-method-convergence-mode`: `enabled`
- `--skip-dotenv`: `enabled`
- `--disable-validation-layer`: `enabled`
- Final mode provenance: `PASS`
- Legacy promptfix layers disabled in final mode: `PASS`
- v3.2 canonicalize/skeleton/rollback layers: `disabled`
- v3.3 canonicalization layers: `disabled`
- v3.4 skeleton layer: `disabled`
- Stability controller/flags: `disabled`

## Unified generation contract

- Unified five-field generation contract: `PASS`
- Each required field occurs exactly once in the frozen contract:
  - `evidence_supported`: `1`
  - `unsupported_or_cannot_infer`: `1`
  - `missing_edges`: `1`
  - `human_review_boundary`: `1`
  - `citation_trace`: `1`

## Audit serialization capability

- Complete audit serialization capability: `PASS`
- Prior SER validation readiness: `9/9 PASS`
- Prior serialization schema preflight: `PASS`
- Current static helper/integration preflight: `PASS`
- Mandatory audit families present: `7/7`
  1. authoritative raw alias surface scan;
  2. typed support and missing-edge expectations;
  3. frozen relation licenses;
  4. claim units and unbound material units before/after;
  5. typed support validation before/after;
  6. relation-scope validation before/after;
  7. boundary risks and polarity qualifications before/after.

## Frozen sample scope

- Exact selected count: `7`
- Exact TSV order preflight: `PASS`

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

## Retry and output boundary

- `--retry-on-invalid-ids`: `disabled and absent`
- `--max-id-retry`: `0`
- Per-sample retry/regeneration authorized: `0`
- API runner processes authorized for the user: `1`
- Planned output: `/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/manual_contract_aligned_hold7_API_observation_20260710T134450Z/final_method_hold7_api_output.md`
- Planned output absent at package creation: `yes`
- Prior invalid API observation modified: `no`

## Exact frozen command

This is the sole API execution command in the package. It was parsed and validated without execution. The user may execute it exactly once; Codex did not execute it.

```bash
LLM_MODEL='Qwen/Qwen2.5-14B-Instruct' /Library/Frameworks/Python.framework/Versions/3.13/bin/python3 /Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v3.py --questions /Users/cuihuafang/projects/LightRAG/results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --triples /Users/cuihuafang/projects/LightRAG/aquaculture_triples_v3.tsv --paths /Users/cuihuafang/projects/LightRAG/aquaculture_reasoning_paths_v3.md --output /Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/manual_contract_aligned_hold7_API_observation_20260710T134450Z/final_method_hold7_api_output.md --sample-ids P30_NEW_01,QV3_006,P30_NEW_04,QV3_013,P30_NEW_03,QV3_019,P30_NEW_05 --final-method-convergence-mode --skip-dotenv --disable-validation-layer --max-id-retry 0
```

## Preflight decision

- Exact command parse preflight: `PASS`
- Model literal exact: `PASS`
- Required flags present: `PASS`
- Prohibited flags absent: `PASS`
- Sample order exact: `PASS`
- Retry disabled: `PASS`
- Planned API output absent: `PASS`
- Codex API performed: `no`
- Preflight decision: `ready_for_user_manual_single_process_hold7_API_execution`

