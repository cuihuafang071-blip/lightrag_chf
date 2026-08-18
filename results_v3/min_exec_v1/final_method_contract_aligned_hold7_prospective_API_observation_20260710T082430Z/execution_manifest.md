# Final-method contract-aligned hold7 prospective API observation manifest

## Run identity

- Stage: `final_method_contract_aligned_hold7_prospective_API_observation`
- Fresh run directory: `results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z`
- Directory created UTC: `2026-07-10T08:24:30Z`
- Directory initially empty: `yes`
- Stale API output reused: `no`
- Production code modified for this observation: `no`
- Secrets inspected or serialized: `no`

## Frozen model and execution flags

- Inline model literal: `Qwen/Qwen2.5-14B-Instruct`
- Existing `LLM_MODEL` inspected: `no`
- `--final-method-convergence-mode`: `enabled`
- `--skip-dotenv`: `enabled`
- `--disable-validation-layer`: `enabled`
- `--dry-run`: `disabled`
- `--retry-on-invalid-ids`: `disabled`
- `--max-id-retry`: `0`
- Legacy promptfix flags: `all disabled`
- v3.2 canonicalize/skeleton/rollback flags: `all disabled`
- v3.3 boundary-aware canonicalization flag: `disabled`
- v3.4 conservative skeleton flag: `disabled`
- API runner processes authorized: `1`
- Per-sample regeneration authorized: `0`

## Frozen sample scope

- Question TSV: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
- Selected record count: `7`
- Selected order exact: `yes`

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

## Preflight SHA256

| Source | SHA256 |
| --- | --- |
| hold7 question TSV | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` |
| `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` |
| `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` |
| `run_evidence_constrained_path_tests_v3.py` | `7b8ae82f2a2caa34d85e342e792d6d3848747baa7cd12c3c563fa4c533df80fb` |
| `evidence_constrained_explanation_controller_v1.py` | `cf32a8e3bf4864cc8ea5075fcd254135bf2d42498abdbe067a62587c2741759f` |
| `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |
| `semantic_boundary_taxonomy.py` | `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e` |

## Preflight checks

- Python version: `3.13.7`
- Compile check: `PASS`
- Import check: `PASS`
- Final-method mode available: `PASS`
- Unified five-field generation contract present exactly once per field: `PASS`
- Final mode clears legacy promptfix/skeleton surfaces: `PASS`
- Sample count/order: `PASS`
- Runner retry disabled: `PASS`
- Model literal exact: `PASS`
- Output path confined to fresh directory: `PASS`
- Planned API output absent before execution: `PASS`
- No stale artifact reuse: `PASS`
- Overall preflight: `PASS`

## Planned output

- API output: `results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/final_method_hold7_api_output.md`
- Runner stdout/stderr capture: maintained by the single runner process session; no secret values requested or recorded

## Execution result

- API runner process count: `1`
- Process exit status: `0`
- API performed: `yes`
- Runner started: `2026-07-10T16:57:13+08:00`
- Runner ended: `2026-07-10T16:58:23+08:00`
- Runner elapsed: `70.03 seconds`
- Records generated: `7`
- Generation order exact: `yes`
- Generations attempted: `7`
- Runner retry/regeneration count: `0`
- Second API process: `no`
- API output SHA256: `8be4b29071f050ce832ca18e1652c2c31980f1344a2a38fcdb56aa3e5a3b2f91`
- Seven preflight source hashes unchanged after execution: `yes`
- API output raw/selected answers and alias maps present for all records: `yes`
- API output required audit serialization complete: `no`
- Missing required serialized audit fields: `alias_surface_scan`, `typed_support_expectations`, `relation_licenses`, `claim_units`, `typed_support_state_after`, `relation_scope_after`, `polarity_qualified_categories`
- System metadata files observed after directory access: `.DS_Store` only; not used as input and not stale API output
- First execution deviation: `required_per_sample_audit_serialization_incomplete`
- Status: `single API process completed; observation execution contract invalid due incomplete required audit serialization`
