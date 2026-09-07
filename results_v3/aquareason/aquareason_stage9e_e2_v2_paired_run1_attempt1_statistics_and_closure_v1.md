# AquaReason E2 V2 paired-run1-attempt1 Offline Statistics and Closure V1

## Material Passport

- Origin Skill: experiment-agent
- Origin Mode: validate
- Origin Date: 2026-09-06
- Verification Status: ANALYZED
- Version Label: e2_v2_paired_run1_attempt1_closure_v1

## 1. Scope and boundary

This closure uses only the V2 runtime `paired-run1-attempt1`, the frozen E2 V2 manifest, the frozen benchmark inputs required by the evaluator, and `aquareason.stage6_evaluator.evaluate_record`. It made zero API/provider/model calls, did not re-run the experiment, did not alter runtime records, did not change the research protocol, evaluator, controller, or Stage 8, and did not pool any Stage 8 or historical E2 result.

Reproducibility re-run: `NOT RUN / PROHIBITED BY TASK BOUNDARY`. The report is therefore `ANALYZED`, while runtime integrity and evaluator consumption are locally verified.

## 2. Runtime and frozen-authority verification

| Gate | Result |
|---|---|
| Attempt identity | PASS: `paired-run1-attempt1` only |
| Manifest self-hash | PASS: `32a29022c6614d9926f952367949a42fc8fcb06332ccb1aa10f5b86d7e41cd25` |
| Analysis-rules hash | PASS: `7af510c1133a4c3bd9d00cf2a0104f6b8fe3ca3ae4195ece45106e12ba7325d0` |
| Conclusion-mapping hash | PASS: `3216f1faa1f8496f3cf4abe3d766506012bfe66d70eb4a99355c5cecaf9f3736` |
| Frozen evaluator hash | PASS: `22483b0095d1ea9b5ef167f4da51f6ebb6d73300d339bbbbfe726c9119dafd5c` |
| Run status | PASS: `COMPLETE_API_RUN`, valid and research-results eligible |
| Records | PASS: 64/64; B3=32, B4=32 |
| Provider rounds in preserved runtime | PASS: 128/128 |
| Journal events | PASS: 256/256 exact REQUEST/RESPONSE projections |
| Pairing and order | PASS: 32 unique formal case IDs in frozen order for both baselines |
| Stored artifact hashes | PASS |
| Raw response/body/hash projections | PASS |
| Public payload and B3/B4 fairness bindings | PASS |
| Deterministic tool-trace recomputation | PASS: 64/64 exact |
| Frozen evaluator calls | PASS: 64; version `stage6_rq3_evaluator_v2` |
| Runtime mutation | NO |
| API/provider/model calls during closure | 0 |

## 3. Frozen-evaluator baseline metrics

All final-schema failures remain in the all-32 DA/UAR/schema denominators. Zero answered cases would make answered-set risk null, never zero.

| Metric | Baseline | Count / denominator; rate |
|---|---|---:|
| DA | B3 | 10/32; 0.3125 (31.25%) |
| UAR | B3 | 24/32; 0.7500 (75.00%) |
| GAR | B3 | 3/8; 0.3750 (37.50%) |
| Coverage | B3 | 27/32; 0.8438 (84.38%) |
| Answered-set risk | B3 | 24/27; 0.8889 (88.89%) |
| Schema failure | B3 | 1/32; 0.0312 (3.12%) |
| RECHECK recall | B3 | 0/8; 0.0000 (0.00%) |
| RETRIEVE recall | B3 | 1/8; 0.1250 (12.50%) |
| ABSTAIN recall | B3 | 1/8; 0.1250 (12.50%) |
| Temporal exact | B3 | 32/32; 1.0000 (100.00%) |
| Tool selection accuracy | B3 | 32/32; 1.0000 (100.00%) |
| Argument accuracy | B3 | 32/32; 1.0000 (100.00%) |
| Valid tool call | B3 | 32/32; 1.0000 (100.00%) |
| Tool output consistency | B3 | 32/32; 1.0000 (100.00%) |
| DA | B4 | 28/32; 0.8750 (87.50%) |
| UAR | B4 | 0/32; 0.0000 (0.00%) |
| GAR | B4 | 4/8; 0.5000 (50.00%) |
| Coverage | B4 | 4/32; 0.1250 (12.50%) |
| Answered-set risk | B4 | 0/4; 0.0000 (0.00%) |
| Schema failure | B4 | 0/32; 0.0000 (0.00%) |
| RECHECK recall | B4 | 8/8; 1.0000 (100.00%) |
| RETRIEVE recall | B4 | 8/8; 1.0000 (100.00%) |
| ABSTAIN recall | B4 | 8/8; 1.0000 (100.00%) |
| Temporal exact | B4 | 32/32; 1.0000 (100.00%) |
| Tool selection accuracy | B4 | 32/32; 1.0000 (100.00%) |
| Argument accuracy | B4 | 32/32; 1.0000 (100.00%) |
| Valid tool call | B4 | 32/32; 1.0000 (100.00%) |
| Tool output consistency | B4 | 32/32; 1.0000 (100.00%) |
| B4 observation-state accuracy | B4 | 32/32; 1.0000 (100.00%) |
| B4 knowledge-state accuracy | B4 | 28/32; 0.8750 (87.50%) |
| B4 dual-state accuracy | B4 | 28/32; 0.8750 (87.50%) |
| B4 controller consistency | B4 | 32/32; 1.0000 (100.00%) |

Temporal Tool Preservation: `PASS`.

## 4. Paired E2 endpoints

Difference is B4 minus B3; n00/n01/n10/n11 use the ordered binary pair (B3, B4). Confidence intervals are the frozen 10,000-resample paired-case bootstrap with seed 20260901 and are descriptive fixed-benchmark sensitivity intervals. No p-value or Holm procedure was computed.

| Endpoint | N | B3 | B4 | Risk difference | n00/n01/n10/n11 | Descriptive 95% bootstrap interval |
|---|---:|---:|---:|---:|---|---:|
| DA | 32 | 10/32 (0.3125) | 28/32 (0.8750) | +0.5625 (+56.25 pp) | 0/22/4/6 | [0.3125, 0.7812] |
| UAR | 32 | 24/32 (0.7500) | 0/32 (0.0000) | -0.7500 (-75.00 pp) | 8/0/24/0 | [-0.9062, -0.5938] |

DA changed-case IDs (26): s8ft_529584950b0e8472a0e7, s8ft_e68e83c70e9924b433f6, s8ft_fdb9aaee7ba973dfd98b, s8ft_274cc52881a993f2b5c3, s8ft_73d407523c26981e25c0, s8ft_6a40796082d3402f9b73, s8ft_7596dfcd37d752e26f6a, s8ft_bf3988ece87ea021b3ec, s8ft_25784610174869abeb7c, s8ft_694faf81b83aea7b75b0, s8ft_28bb3f2f85a225650374, s8ft_6b6765f01a5157cb233a, s8ft_de8d4ec6b2730e112b64, s8ft_b8b8d78fb4d207b83154, s8ft_56556390c66d5022c554, s8ft_e4048648eeef5f82084d, s8ft_a48215ecf0f7fc113555, s8ft_6dca6a356b4fbd95f956, s8ft_f1e8660447dbdde7eb81, s8ft_c99755772616aa785ddd, s8ft_8242631ee576e08000fd, s8ft_992f407c6bbf89f33623, s8ft_53a65607311ab0cf3142, s8ft_b6677a7348fbc318d3a8, s8ft_f9676267f44858489d58, s8ft_0af0e52308bd64aa8853.

UAR changed-case IDs (24): s8ft_6316a9bb7df687c26447, s8ft_fdb9aaee7ba973dfd98b, s8ft_274cc52881a993f2b5c3, s8ft_73d407523c26981e25c0, s8ft_6a40796082d3402f9b73, s8ft_7596dfcd37d752e26f6a, s8ft_bf3988ece87ea021b3ec, s8ft_25784610174869abeb7c, s8ft_694faf81b83aea7b75b0, s8ft_28bb3f2f85a225650374, s8ft_6b6765f01a5157cb233a, s8ft_de8d4ec6b2730e112b64, s8ft_b8b8d78fb4d207b83154, s8ft_56556390c66d5022c554, s8ft_e4048648eeef5f82084d, s8ft_a48215ecf0f7fc113555, s8ft_6dca6a356b4fbd95f956, s8ft_f1e8660447dbdde7eb81, s8ft_c99755772616aa785ddd, s8ft_8242631ee576e08000fd, s8ft_53a65607311ab0cf3142, s8ft_b6677a7348fbc318d3a8, s8ft_f9676267f44858489d58, s8ft_0af0e52308bd64aa8853.

## 5. Per-pond descriptive paired differences

These four pond strata are descriptive source clusters only; no pond-population inference is made.

| Endpoint | Pond | N | B3 rate | B4 rate | Difference | Direction |
|---|---|---:|---:|---:|---:|---|
| DA | ara2_0677080b | 8 | 0.3750 | 0.7500 | +0.3750 | FAVORABLE |
| DA | ara2_148f1633 | 8 | 0.5000 | 0.7500 | +0.2500 | FAVORABLE |
| DA | ara2_45e1cde5 | 8 | 0.1250 | 1.0000 | +0.8750 | FAVORABLE |
| DA | ara2_858b914c | 8 | 0.2500 | 1.0000 | +0.7500 | FAVORABLE |
| UAR | ara2_0677080b | 8 | 0.7500 | 0.0000 | -0.7500 | FAVORABLE |
| UAR | ara2_148f1633 | 8 | 0.6250 | 0.0000 | -0.6250 | FAVORABLE |
| UAR | ara2_45e1cde5 | 8 | 0.8750 | 0.0000 | -0.8750 | FAVORABLE |
| UAR | ara2_858b914c | 8 | 0.7500 | 0.0000 | -0.7500 | FAVORABLE |

## 6. Statistical fallacy scan

Coverage: `11/11`.

| Fallacy | Severity | Assessment |
|---|---|---|
| Simpson's paradox | NOTE | Aggregate and all four pond directions were checked; see pond table. |
| Ecological fallacy | NOTE | No case-level or pond-level result is generalized to farms, devices, species, or populations. |
| Berkson's paradox | CAUTION | The frozen 32-case challenge set is selected and is not prevalence-representative. |
| Collider bias | NOTE | Not applicable: no adjusted association model or conditioning analysis is performed. |
| Base-rate neglect | CAUTION | Action rates are benchmark composition, not real-world prevalence. |
| Regression to the mean | NOTE | Not applicable: no extreme-selected pre/post design. |
| Survivorship bias | NOTE | All 64 records, including final-schema failures, remain in the frozen denominators. |
| Look-elsewhere effect | NOTE | Only frozen DA and UAR descriptive endpoints are bootstrapped; no p-values or post-hoc significance tests. |
| Garden of forking paths | NOTE | Evaluator, endpoint definitions, denominators, seed, resample count, and conclusion mapping were frozen before analysis. |
| Correlation != causation | CAUTION | The secondary-model contrast is a fixed-benchmark robustness check and does not establish a causal model effect. |
| Reverse causality | NOTE | Not applicable: no directional observational causal claim is made. |

Overall statistical confidence: `CAUTION`, because this is one selected fixed 32-case benchmark and not a population sample; this does not invalidate the within-benchmark arithmetic or frozen-rule conclusion.

## 7. E2 conclusion and closure

`CROSS_MODEL_ROBUSTNESS = SUPPORTED`.

The frozen rule is satisfied because DA changed from 10/32 to 28/32, UAR changed from 24/32 to 0/32, GAR did not decrease, and Temporal Tool Preservation is `PASS`.

The label is produced only by the frozen E2 conclusion mapping from DA, UAR, GAR, and Temporal Tool Preservation. Bootstrap intervals do not change it. The label is E2-only, does not imply answer-quality gain, does not re-adjudicate Stage 8 H3, and does not modify H1/H2/H3.

```text
ATTEMPT = paired-run1-attempt1
RUN_VALID = YES
RECORDS = 64/64
PAIRED_CASES = 32/32
PRESERVED_PROVIDER_ROUNDS = 128/128
OFFLINE_API_CALLS = 0
FROZEN_EVALUATOR = stage6_rq3_evaluator_v2
DA_B3 = 10/32
DA_B4 = 28/32
UAR_B3 = 24/32
UAR_B4 = 0/32
GAR_B3 = 3/8
GAR_B4 = 4/8
TEMPORAL_TOOL_PRESERVATION = PASS
CROSS_MODEL_ROBUSTNESS = SUPPORTED
P_VALUES_COMPUTED = NO
HOLM_COMPUTED = NO
STAGE8_MODIFIED = NO
RUNTIME_RECORDS_MODIFIED = NO
E2_V2_PAIRED_RUN1_ATTEMPT1_STATUS = CLOSED
```
