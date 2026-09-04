# AquaReason Stage 4 B0 vs B2 Bounded LLM Tool-Use Result and Closure v1

## 1. Scope and Stage 4 purpose

This is the authoritative, read-only closure record for the completed Stage 4 bounded validation. It independently checks the frozen runtime artifacts and recomputes the reported metrics from `responses.jsonl`. It does not rerun the experiment, change a prompt or evaluator, tune a model, or make an API call.

The comparison is B0 (LLM-only) versus B2 (LLM plus the frozen deterministic temporal tools) on 32 paired, real-FWI cases. The result is descriptive bounded validation, not a formal test, final benchmark, external validation, or significance test.

## 2. Provider/model freeze

| Field | Frozen value |
|---|---|
| Provider | `DEEPSEEK_OFFICIAL` |
| Base URL | `https://api.deepseek.com` |
| Requested model | `deepseek-v4-flash` |
| Documented model version | `DeepSeek-V4-Flash-0731` |
| Inference mode | `NON_THINKING` |
| Thinking | `{"type":"disabled"}` |
| Temperature | `0` |
| Max tokens | `512` |
| Stream | `false` |

The documented version is provenance metadata; the API request model remains `deepseek-v4-flash`.

## 3. Synthetic smoke provenance

The freeze basis is the located PASS smoke:

| Artifact | Absolute path | Bytes | SHA-256 |
|---|---|---:|---|
| PASS `smoke_summary.json` | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage4_runtime/provider-smoke-deepseek-v4-flash/smoke_summary.json` | 822 | `4ca9d3563b081294860dc77867c46e19a2c80d0c9c28c07b3e1d143c64ab2dd2` |

It records `SMOKE_STATUS=PASS`, `PROVIDER=DEEPSEEK_OFFICIAL`, base URL `https://api.deepseek.com`, requested and returned model `deepseek-v4-flash`, documented version `DeepSeek-V4-Flash-0731`, non-thinking mode with `thinking.type=disabled`, temperature 0, max tokens 512, non-streaming operation, one provider call, no retry/regeneration/auto-repair, `finish_reason=stop`, no reasoning content, and no recorded secret. Its system fingerprint is `a26a7955944dc5c60445bff77fac9c8e`.

No separate failed Attempt 1 artifact was found under the runtime root during this read-only review. This report neither deletes nor overwrites any smoke artifact; it uses only the surviving PASS record as the formal freeze basis.

## 4. Formal bounded run provenance

The authoritative runtime directory is `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage4_runtime/stage4-b0-b2-deepseek-v4-flash-run1`.

| Artifact | Absolute path | Bytes | SHA-256 |
|---|---|---:|---|
| `run_manifest.json` | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage4_runtime/stage4-b0-b2-deepseek-v4-flash-run1/run_manifest.json` | 2,234 | `0da6e618a2c2b62713bdad1fa8dbc06409c430ee942f656679fbcfd2f96afb5f` |
| `case_manifest.json` | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage4_runtime/stage4-b0-b2-deepseek-v4-flash-run1/case_manifest.json` | 11,462 | `680d7ecba2f8c14438677b6e1325d56ee8a35a62137dd77af63e0e3f18fbf571` |
| `responses.jsonl` | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage4_runtime/stage4-b0-b2-deepseek-v4-flash-run1/responses.jsonl` | 728,447 | `e4b67c98d091edf1704ce659ddc343eeb97e932b4301e31ec7d0639a060f5127` |
| `comparison_summary.json` | `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage4_runtime/stage4-b0-b2-deepseek-v4-flash-run1/comparison_summary.json` | 1,962 | `8b8571098e3720cf7fadda867753b9195a47fd97f1d5c92d0f5949b359b01fcb` |

The manifest reports `run_valid=true`, `provider_failure=false`, `llm_api_executed=true`, run ID `s4run_0b2520f1f9fc7855431d`, and start time `2026-08-25T11:05:02.910598+00:00`. Execution order is `TASK_THEN_HASH_ORDER_PAIRED_B0_THEN_B2`.

## 5. Case-set identity

- Case count: 32.
- Paired records: 64 (32 B0 and 32 B2).
- Frozen case-set hash: `d7dc15ce180e6a66c5619a2aedb481fa9719d11236ee7224d79881dd4a989434`.
- Manifest case-set hash: identical; `CASE_SET_HASH_MATCH=YES`.
- Dataset: `fwi_continuous_water_quality_monitoring`.
- Frozen dataset snapshot: `GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1`.

No case identity or case artifact was changed by this closure task.

## 6. API/call accounting

Independent counting of the provider rounds in `responses.jsonl` gives:

| Round | Calls |
|---|---:|
| B0 answer | 32 |
| B2 tool selection | 32 |
| B2 final answer | 32 |
| Total | 96 |

All 32 B2 selections were valid and therefore each produced exactly one final-answer call. Every one of the 96 recorded request hashes matches the canonical serialized payload. All B0, B2-selection, and B2-final payloads use `deepseek-v4-flash`, `thinking={"type":"disabled"}`, temperature 0, max tokens 512, and `stream=false`; the three binding checks are PASS.

## 7. B0 results

| Metric | Result |
|---|---:|
| Cases | 32 |
| Structured-result exact | 12/32 = 0.375 |
| T1 trend accuracy | 7/8 = 0.875 |
| T2 change-detection accuracy | 5/8 = 0.625 |
| T2 timestamp-error eligible | 2 |
| T2 timestamp MAE | 450 seconds |
| T2 timestamp maximum error | 900 seconds |
| T3 anomaly accuracy | 4/8 = 0.500 |
| T4 sensor-suspect accuracy | 2/8 = 0.250 |
| Analysis-status accuracy | 30/32 = 0.9375 |

## 8. B2 results

| Metric | Result |
|---|---:|
| Cases | 32 |
| Structured-result exact | 32/32 = 1.000 |
| T1 trend accuracy | 8/8 = 1.000 |
| T2 change-detection accuracy | 8/8 = 1.000 |
| T2 timestamp-error eligible | 2 |
| T2 timestamp MAE | 0 seconds |
| T2 timestamp maximum error | 0 seconds |
| T3 anomaly accuracy | 8/8 = 1.000 |
| T4 sensor-suspect accuracy | 8/8 = 1.000 |
| Analysis-status accuracy | 31/32 = 0.96875 |

## 9. Paired deltas

| Metric | B2 minus B0 |
|---|---:|
| Structured-result exact | +0.625 |
| T1 trend | +0.125 |
| T2 change detection | +0.375 |
| T2 timestamp MAE | -450 seconds |
| T3 anomaly | +0.500 |
| T4 sensor suspect | +0.750 |
| Analysis status | +0.03125 |

## 10. B2 tool-use metrics

| Metric | Result |
|---|---:|
| Tool selection accuracy | 32/32 = 1.000 |
| Argument accuracy | 32/32 = 1.000 |
| Valid tool-call rate | 32/32 = 1.000 |
| Invalid tool-call rate | 0/32 = 0 |
| No-tool-when-required rate | 0/32 = 0 |
| Redundant tool-call rate | 0/32 = 0 |
| Tool-output consistency | 32/32 = 1.000 |

## 11. Analysis-status residual errors

The analysis-status metric is schema-gated. Three records are marked inaccurate:

| Baseline | Case ID | Task | Expected | Predicted | Structured exact | Other primary-result observation |
|---|---|---|---|---|---|---|
| B0 | `s4bv_163fcfe3e05c33df6ca2` | T3 anomaly | `OK` | `OK` | No | The result object matches the expected T3 result, but the final schema is invalid because the returned case ID uses `s4vb_...` instead of `s4bv_...`; the schema gate makes the primary metric false. |
| B0 | `s4bv_7559702bab0f625d80a1` | T4 sensor suspect | `OK` | `OK` | No | The same case-ID transposition invalidates the schema. Independently, the predicted reason set is not the expected reason set, so the T4 primary result is also incorrect. |
| B2 | `s4bv_1330ba4b10e1128a47b1` | T1 trend | `INSUFFICIENT` | `OK` | Yes | The structured trend result and T1 primary result are correct; the residual error is the literal analysis-status mismatch. |

Thus, only the B2 record is a literal status-string disagreement. The two B0 records have matching visible status strings but fail the schema-gated analysis-status metric; this is preserved as an observation and the evaluator is unchanged.

## 12. Provider response model/fingerprint provenance

- `UNIQUE_RESPONSE_MODELS={deepseek-v4-flash: 96}`.
- `N_RESPONSE_MODEL_MISSING=0`.
- `N_RESPONSE_MODEL_MISMATCH=0`.
- `UNIQUE_SYSTEM_FINGERPRINTS={a26a7955944dc5c60445bff77fac9c8e: 96}`.
- `N_SYSTEM_FINGERPRINT_MISSING=0`.
- `PROVIDER_FINGERPRINT_CONSISTENCY=PASS`.

The returned model alias and fingerprint are runtime provenance; neither is treated as proof that the API-returned alias must equal the documented marketing/version label.

## 13. Failure/retry/regeneration accounting

- Provider failures: 0.
- Parse failures: 0.
- Model retry: 0.
- Model regeneration: 0.
- Auto-repair: 0.
- Static artifact scan found no `Authorization`, `AQUAREASON_LLM_API_KEY`, or bearer secret material: `SECRET_MATERIAL_FOUND=NO`.

No environment secret was read for this check.

## 14. Interpretation of RQ1/H1

`H1_BOUNDED_VALIDATION=SUPPORTED`.

Within the frozen 32-case real-FWI bounded validation, the LLM plus deterministic temporal tools improved structured temporal-result correctness and produced fully valid, auditable tool use compared with the LLM-only baseline. This is a bounded descriptive result: it supports H1 in this case set but does not prove H1 generally and makes no statistical-significance claim.

## 15. Limitations

- The experiment has 32 bounded cases and is descriptive only (`significance_test=false`).
- It is not a formal DEV/TEST evaluation, final benchmark, or external validation.
- Provider alias and system fingerprint preserve execution provenance but do not make the remote model weights independently inspectable.
- The missing separate Attempt 1 failure artifact prevents reconstructing that failed smoke from local persisted evidence; it does not invalidate the surviving PASS smoke or the completed formal run.
- The analysis-status residuals are retained without prompt tuning, evaluator changes, or regeneration.

## 16. Stage 4 closure decision

Independent recomputation produced exact agreement with `comparison_summary.json` across the aggregate counts and metrics: `RESULT_RECONCILIATION=PASS`.

All closure gates pass: the run is valid, provider failure is false, 32 paired cases and 64 records are complete, the frozen case-set hash matches, all 96 provider rounds use the frozen model and inference binding, response-model and fingerprint metadata are complete and consistent, retry/regeneration/repair are zero, and no secret material is present.

```text
STAGE4_REVIEW_RESULT = PASS
STAGE4_BOUNDED_API_RUN = PASS
H1_BOUNDED_VALIDATION = SUPPORTED
ADDITIONAL_STAGE4_CORRECTION = NO
PROMPT_TUNING_REQUIRED = NO
MODEL_CHANGE_REQUIRED = NO
RESEARCH_REDESIGN_REQUIRED = NO
STAGE4_CLOSED = YES
```

## 17. Stage 5 entry condition

Stage 4 closure permits only the separate species/culture-system provenance pretask. It does not authorize Knowledge Evidence implementation by itself. The decision is recorded in `aquareason_stage5_entry_species_culture_system_provenance_resolution_v1.md`.
