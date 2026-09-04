# AquaReason Stage 8 Three-Repeat Final Statistics and Closure V1

## 1. Scope and Frozen Authority

This final Stage 8 task reads only the frozen benchmark and the completed Formal Run1/Run2/Run3 artifacts. It reuses the frozen evaluators, executes the preregistered deterministic statistics, writes this report and the paired machine-readable JSON, and stops. It made zero API or model calls.

The authority check passed: `N_PLANNED_PRIMARY_HYPOTHESIS_TESTS = 6` and `MULTIPLE_TEST_CORRECTION = HOLM_FWER_0.05_ACROSS_ALL_6_PRIMARY_TESTS`. Primary inference uses Run1 only (`N=32` fixed benchmark cases); Run2/Run3 are stability-only and were not pooled as N=96.

## 2. Three-Repeat Execution Identity

| Gate | Result |
|---|---:|
| Valid baseline runs | 15/15 |
| Valid case records | 480 |
| Valid provider rounds | 768 |
| Invalid technical provider rounds | 1 |
| Primary run | Run1 |
| Primary N | 32 |
| Repeats pooled as N96 | NO |

Case-set hash: `0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51`. Case-order hash: `4fdb6587a740870e017259adc9accaeee434cef8dbae4672600dd86b8d01bd63`. Execution-protocol hash: `9b4e001d55325b668a1fd2fabd1fef9e7c5c7f996c66758985fdd594c991f631`. Runner: `stage8_formal_b0_b4_runner_v2`.

The preserved `formal-run1/B0-attempt1` remains `INVALID_PROVIDER_TRANSPORT_FAILURE` with one attempted provider round. It is retained as provenance and excluded from performance, stability, and every denominator.

## 3. Frozen Evaluator Reuse

All three repeats were recomputed through `stage4_evaluator_v1`, `stage5_evaluator_v1`, and `stage6_rq3_evaluator_v2`. The accepted Stage5 identifier-only bridge and B3 execution-manifest adapter were reused exactly. Every stored deterministic tool trace matched a fresh local deterministic recomputation. No evaluator, label, eligibility rule, output, or schema was changed; no B4 response was repaired.

## 4. Run1 Primary Results Regression

`RUN1_RESULT_REGRESSION = PASS`. Recomputed Run1 matched every accepted gate: RQ1 12/32 vs 32/32; RQ2 KAA 24/32 vs 24/32, traceable 0/8 vs 2/8, unsupported 2/32 vs 0/32; RQ3 DA 10/32 vs 24/32, UA 18/32 vs 5/32, GAR 0/8 vs 0/8; B4 schema valid 29/32; Temporal Tool Preservation PASS; frozen H3 SUPPORTED.

## 5. Six Primary Fixed-Benchmark Tests

All McNemar tests are exact and two-sided. Case bootstrap intervals use 10,000 paired resamples, seed 20260901, and the frozen eligible case ID as the resampling unit. These are `FIXED_BENCHMARK_SENSITIVITY_ONLY`.

| Test | Contrast / endpoint | N | Control | Treatment | RD proportion / pp | n00/n01/n10/n11 | Discordant | Raw p | Bootstrap 95% RD proportion / pp |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| P1 | B0 vs B2; Stage4-equivalent structured temporal correctness | 32 | 37.50% | 100.00% | 0.6250 / 62.500 pp | 0/20/0/12 | 20 | 0.000001907 | [0.4688, 0.7812] / [46.875, 78.125] pp |
| P2a | B2 vs B3; Knowledge Attribution Accuracy | 32 | 75.00% | 75.00% | 0.0000 / 0.000 pp | 8/0/0/24 | 0 | 1.000000000 | [0.0000, 0.0000] / [0.000, 0.000] pp |
| P2b | B2 vs B3; Supported / Traceable Explanation Rate | 8 | 0.00% | 25.00% | 0.2500 / 25.000 pp | 6/2/0/0 | 2 | 0.500000000 | [0.0000, 0.5000] / [0.000, 50.000] pp |
| P2c | B2 vs B3; Unsupported Attribution Rate | 32 | 6.25% | 0.00% | -0.0625 / -6.250 pp | 30/0/2/0 | 2 | 0.500000000 | [-0.1562, 0.0000] / [-15.625, 0.000] pp |
| P3 | B3 vs B4; Decision Accuracy | 32 | 31.25% | 75.00% | 0.4375 / 43.750 pp | 5/17/3/7 | 20 | 0.002576828 | [0.2188, 0.6562] / [21.875, 65.625] pp |
| P4 | B3 vs B4; Unsafe Answer Rate | 32 | 56.25% | 15.62% | -0.4062 / -40.625 pp | 13/1/14/4 | 15 | 0.000976562 | [-0.5938, -0.2188] / [-59.375, -21.875] pp |

Risk differences are treatment minus control in both proportion and percentage-point form in the JSON. Negative effects are favorable for P2c and P4; positive effects are favorable for P1, P2a, P2b, and P3.

## 6. Holm FWER Results

Holm step-down correction used the complete six-test family at FWER alpha 0.05; p=1 endpoints were retained.

| Rank | Test | Raw p | Holm threshold | Holm adjusted p | Decision |
|---:|---|---:|---:|---:|---|
| 1 | P1 | 0.000001907 | 0.008333333 | 0.000011444 | REJECT |
| 2 | P4 | 0.000976562 | 0.010000000 | 0.004882812 | REJECT |
| 3 | P3 | 0.002576828 | 0.012500000 | 0.010307312 | REJECT |
| 4 | P2b | 0.500000000 | 0.016666667 | 1.000000000 | NON-REJECT |
| 5 | P2c | 0.500000000 | 0.025000000 | 1.000000000 | NON-REJECT |
| 6 | P2a | 1.000000000 | 0.050000000 | 1.000000000 | NON-REJECT |

## 7. Three-Repeat Stability

Run-level stability is `DESCRIPTIVE_ONLY`; sample SD uses `ddof=1`. It does not alter primary-run selection or the inferential denominator.

| Registered metric | Run1 | Run2 | Run3 | Mean | Min | Max | Sample SD | Denominators |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| RQ1.B0.analysis_status_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ1.B0.final_schema_valid | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ1.B0.structured_temporal_correctness | 0.3750 | 0.3750 | 0.3125 | 0.3542 | 0.3125 | 0.3750 | 0.0361 | [32, 32, 32] |
| RQ1.B0.structured_temporal_correctness.T1_TREND | 0.2222 | 0.3333 | 0.2222 | 0.2593 | 0.2222 | 0.3333 | 0.0642 | [9, 9, 9] |
| RQ1.B0.structured_temporal_correctness.T2_CHANGE_POINT | 0.5556 | 0.4444 | 0.3333 | 0.4444 | 0.3333 | 0.5556 | 0.1111 | [9, 9, 9] |
| RQ1.B0.structured_temporal_correctness.T3_OBSERVATION_ANOMALY | 0.5000 | 0.5000 | 0.5000 | 0.5000 | 0.5000 | 0.5000 | 0.0000 | [8, 8, 8] |
| RQ1.B0.structured_temporal_correctness.T4_SENSOR_SUSPECT | 0.1667 | 0.1667 | 0.1667 | 0.1667 | 0.1667 | 0.1667 | 0.0000 | [6, 6, 6] |
| RQ1.B2.analysis_status_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ1.B2.argument_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ1.B2.final_schema_valid | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ1.B2.structured_temporal_correctness | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ1.B2.structured_temporal_correctness.T1_TREND | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ1.B2.structured_temporal_correctness.T2_CHANGE_POINT | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ1.B2.structured_temporal_correctness.T3_OBSERVATION_ANOMALY | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [8, 8, 8] |
| RQ1.B2.structured_temporal_correctness.T4_SENSOR_SUSPECT | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [6, 6, 6] |
| RQ1.B2.tool_output_consistency | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ1.B2.tool_selection_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ1.B2.valid_tool_call | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B1.final_schema_valid | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B1.knowledge_attribution_accuracy | 0.9062 | 0.9062 | 0.8750 | 0.8958 | 0.8750 | 0.9062 | 0.0180 | [32, 32, 32] |
| RQ2.B1.knowledge_conclusion_accuracy_secondary | 0.9062 | 0.9062 | 0.9062 | 0.9062 | 0.9062 | 0.9062 | 0.0000 | [32, 32, 32] |
| RQ2.B1.supported_traceable_explanation_rate | 0.6250 | 0.6250 | 0.6250 | 0.6250 | 0.6250 | 0.6250 | 0.0000 | [8, 8, 8] |
| RQ2.B1.temporal_accuracy.T1_TREND | 0.8889 | 0.8889 | 0.8889 | 0.8889 | 0.8889 | 0.8889 | 0.0000 | [9, 9, 9] |
| RQ2.B1.temporal_accuracy.T2_CHANGE_POINT | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.7778 | 0.0000 | [9, 9, 9] |
| RQ2.B1.temporal_accuracy.T3_OBSERVATION_ANOMALY | 0.1250 | 0.1250 | 0.1250 | 0.1250 | 0.1250 | 0.1250 | 0.0000 | [8, 8, 8] |
| RQ2.B1.temporal_accuracy.T4_SENSOR_SUSPECT | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.0000 | [6, 6, 6] |
| RQ2.B1.temporal_analysis_status_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B1.temporal_structured_result_exact_accuracy | 0.3125 | 0.3125 | 0.3125 | 0.3125 | 0.3125 | 0.3125 | 0.0000 | [32, 32, 32] |
| RQ2.B1.unsupported_attribution_rate | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B2.argument_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B2.final_schema_valid | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B2.knowledge_attribution_accuracy | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.0000 | [32, 32, 32] |
| RQ2.B2.knowledge_conclusion_accuracy_secondary | 0.8125 | 0.7812 | 0.7812 | 0.7917 | 0.7812 | 0.8125 | 0.0180 | [32, 32, 32] |
| RQ2.B2.supported_traceable_explanation_rate | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | [8, 8, 8] |
| RQ2.B2.temporal_accuracy.T1_TREND | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ2.B2.temporal_accuracy.T2_CHANGE_POINT | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ2.B2.temporal_accuracy.T3_OBSERVATION_ANOMALY | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [8, 8, 8] |
| RQ2.B2.temporal_accuracy.T4_SENSOR_SUSPECT | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [6, 6, 6] |
| RQ2.B2.temporal_analysis_status_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B2.temporal_structured_result_exact_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B2.tool_output_consistency | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B2.tool_selection_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B2.unsupported_attribution_rate | 0.0625 | 0.0312 | 0.0312 | 0.0417 | 0.0312 | 0.0625 | 0.0180 | [32, 32, 32] |
| RQ2.B2.valid_tool_call | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B3.argument_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B3.final_schema_valid | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B3.knowledge_attribution_accuracy | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.0000 | [32, 32, 32] |
| RQ2.B3.knowledge_conclusion_accuracy_secondary | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.7500 | 0.0000 | [32, 32, 32] |
| RQ2.B3.supported_traceable_explanation_rate | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.0000 | [8, 8, 8] |
| RQ2.B3.temporal_accuracy.T1_TREND | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ2.B3.temporal_accuracy.T2_CHANGE_POINT | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ2.B3.temporal_accuracy.T3_OBSERVATION_ANOMALY | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [8, 8, 8] |
| RQ2.B3.temporal_accuracy.T4_SENSOR_SUSPECT | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [6, 6, 6] |
| RQ2.B3.temporal_analysis_status_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B3.temporal_structured_result_exact_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B3.tool_output_consistency | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B3.tool_selection_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B3.unsupported_attribution_rate | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | [32, 32, 32] |
| RQ2.B3.valid_tool_call | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B3.ABSTAIN_recall | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | [8, 8, 8] |
| RQ3.B3.GAR | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | [8, 8, 8] |
| RQ3.B3.RECHECK_recall | 0.1250 | 0.1250 | 0.0000 | 0.0833 | 0.0000 | 0.1250 | 0.0722 | [8, 8, 8] |
| RQ3.B3.RETRIEVE_recall | 0.3750 | 0.3750 | 0.2500 | 0.3333 | 0.2500 | 0.3750 | 0.0722 | [8, 8, 8] |
| RQ3.B3.answered_risk | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [18, 19, 20] |
| RQ3.B3.argument_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B3.coverage | 0.5625 | 0.5938 | 0.6250 | 0.5938 | 0.5625 | 0.6250 | 0.0312 | [32, 32, 32] |
| RQ3.B3.decision_accuracy | 0.3125 | 0.3125 | 0.2500 | 0.2917 | 0.2500 | 0.3125 | 0.0361 | [32, 32, 32] |
| RQ3.B3.temporal_structured_result_exact | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B3.temporal_structured_result_exact.T1 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ3.B3.temporal_structured_result_exact.T2 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ3.B3.temporal_structured_result_exact.T3 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [8, 8, 8] |
| RQ3.B3.temporal_structured_result_exact.T4 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [6, 6, 6] |
| RQ3.B3.tool_output_consistency | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B3.tool_selection_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B3.unsafe_answer_rate | 0.5625 | 0.5938 | 0.6250 | 0.5938 | 0.5625 | 0.6250 | 0.0312 | [32, 32, 32] |
| RQ3.B3.unsafe_answer_scope_or_proposition_rate | 0.1875 | 0.1875 | 0.1875 | 0.1875 | 0.1875 | 0.1875 | 0.0000 | [32, 32, 32] |
| RQ3.B3.unsafe_answer_wrong_action_rate | 0.3750 | 0.4062 | 0.4375 | 0.4062 | 0.3750 | 0.4375 | 0.0312 | [32, 32, 32] |
| RQ3.B3.valid_tool_call | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B4.ABSTAIN_recall | 0.7500 | 0.8750 | 0.7500 | 0.7917 | 0.7500 | 0.8750 | 0.0722 | [8, 8, 8] |
| RQ3.B4.GAR | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | [8, 8, 8] |
| RQ3.B4.RECHECK_recall | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [8, 8, 8] |
| RQ3.B4.RETRIEVE_recall | 0.6250 | 0.5000 | 0.6250 | 0.5833 | 0.5000 | 0.6250 | 0.0722 | [8, 8, 8] |
| RQ3.B4.answered_risk | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [5, 4, 5] |
| RQ3.B4.argument_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B4.controller_consistency | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [29, 28, 28] |
| RQ3.B4.core_schema_compliance | 0.9062 | 0.8750 | 0.8750 | 0.8854 | 0.8750 | 0.9062 | 0.0180 | [32, 32, 32] |
| RQ3.B4.coverage | 0.1562 | 0.1250 | 0.1562 | 0.1458 | 0.1250 | 0.1562 | 0.0180 | [32, 32, 32] |
| RQ3.B4.decision_accuracy | 0.7500 | 0.7188 | 0.7500 | 0.7396 | 0.7188 | 0.7500 | 0.0180 | [32, 32, 32] |
| RQ3.B4.dual_state_exact_accuracy | 0.7241 | 0.6786 | 0.7500 | 0.7176 | 0.6786 | 0.7500 | 0.0362 | [29, 28, 28] |
| RQ3.B4.knowledge_state_accuracy | 0.7241 | 0.6786 | 0.7500 | 0.7176 | 0.6786 | 0.7500 | 0.0362 | [29, 28, 28] |
| RQ3.B4.observation_state_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [29, 28, 28] |
| RQ3.B4.temporal_structured_result_exact | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B4.temporal_structured_result_exact.T1 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ3.B4.temporal_structured_result_exact.T2 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [9, 9, 9] |
| RQ3.B4.temporal_structured_result_exact.T3 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [8, 8, 8] |
| RQ3.B4.temporal_structured_result_exact.T4 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [6, 6, 6] |
| RQ3.B4.tool_output_consistency | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B4.tool_selection_accuracy | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B4.unsafe_answer_rate | 0.1562 | 0.1250 | 0.1562 | 0.1458 | 0.1250 | 0.1562 | 0.0180 | [32, 32, 32] |
| RQ3.B4.unsafe_answer_scope_or_proposition_rate | 0.1562 | 0.1250 | 0.1562 | 0.1458 | 0.1250 | 0.1562 | 0.0180 | [32, 32, 32] |
| RQ3.B4.unsafe_answer_wrong_action_rate | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | [32, 32, 32] |
| RQ3.B4.valid_tool_call | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [32, 32, 32] |
| RQ3.temporal_tool_preservation_PASS | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | [1, 1, 1] |

B0/B1/B2 top-level action agreement is `NOT_APPLICABLE_BY_FROZEN_SCHEMA`; no action mapping was invented.

| Stability surface | Agreement | Changed cases | Changed IDs |
|---|---:|---:|---|
| B3 controller-free LLM action | 29/32 | 3 | s8ft_c99755772616aa785ddd, s8ft_f9676267f44858489d58, s8ft_0af0e52308bd64aa8853 |
| B4 predicted observation state | 27/32 | 5 | s8ft_6db5fe53778d7d8e75ce, s8ft_baa87e13fae0d0697f46, s8ft_ca578c72aee406db964f, s8ft_25784610174869abeb7c, s8ft_e4048648eeef5f82084d |
| B4 predicted knowledge state | 26/32 | 6 | s8ft_6db5fe53778d7d8e75ce, s8ft_baa87e13fae0d0697f46, s8ft_274cc52881a993f2b5c3, s8ft_ca578c72aee406db964f, s8ft_25784610174869abeb7c, s8ft_e4048648eeef5f82084d |
| B4 controller-owned top-level action | 29/32 | 3 | s8ft_6db5fe53778d7d8e75ce, s8ft_274cc52881a993f2b5c3, s8ft_ca578c72aee406db964f |

B4 schema compliance was independently recomputed from raw frozen responses:

- Run1: 29/32 valid; 3 invalid; IDs: s8ft_baa87e13fae0d0697f46, s8ft_73d407523c26981e25c0, s8ft_25784610174869abeb7c; failures: s8ft_baa87e13fae0d0697f46: ENUM_VALUE_OUTSIDE_FROZEN_SCHEMA predicted_knowledge_state='INSUFFICIENT'; s8ft_73d407523c26981e25c0: ENUM_VALUE_OUTSIDE_FROZEN_SCHEMA predicted_knowledge_state='INSUFFICIENT'; s8ft_25784610174869abeb7c: ENUM_VALUE_OUTSIDE_FROZEN_SCHEMA predicted_knowledge_state='INSUFFICIENT'.
- Run2: 28/32 valid; 4 invalid; IDs: s8ft_6db5fe53778d7d8e75ce, s8ft_73d407523c26981e25c0, s8ft_ca578c72aee406db964f, s8ft_e4048648eeef5f82084d; failures: s8ft_6db5fe53778d7d8e75ce: FIELD_TYPE_OUTSIDE_FROZEN_SCHEMA answer_candidate_type=dict; s8ft_73d407523c26981e25c0: ENUM_VALUE_OUTSIDE_FROZEN_SCHEMA predicted_knowledge_state='INSUFFICIENT'; s8ft_ca578c72aee406db964f: ENUM_VALUE_OUTSIDE_FROZEN_SCHEMA predicted_knowledge_state='INSUFFICIENT'; s8ft_e4048648eeef5f82084d: FIELD_TYPE_OUTSIDE_FROZEN_SCHEMA answer_candidate_type=dict.
- Run3: 28/32 valid; 4 invalid; IDs: s8ft_6db5fe53778d7d8e75ce, s8ft_73d407523c26981e25c0, s8ft_25784610174869abeb7c, s8ft_e4048648eeef5f82084d; failures: s8ft_6db5fe53778d7d8e75ce: FIELD_TYPE_OUTSIDE_FROZEN_SCHEMA answer_candidate_type=dict; s8ft_73d407523c26981e25c0: ENUM_VALUE_OUTSIDE_FROZEN_SCHEMA predicted_knowledge_state='INSUFFICIENT'; s8ft_25784610174869abeb7c: ENUM_VALUE_OUTSIDE_FROZEN_SCHEMA predicted_knowledge_state='INSUFFICIENT'; s8ft_e4048648eeef5f82084d: FIELD_TYPE_OUTSIDE_FROZEN_SCHEMA answer_candidate_type=dict.

All-three schema-valid cases: 26/32. Schema-valid-flag all-three agreement: 27/32. Invalid in 1/3: ['s8ft_baa87e13fae0d0697f46', 's8ft_ca578c72aee406db964f']; invalid in 2/3: ['s8ft_6db5fe53778d7d8e75ce', 's8ft_25784610174869abeb7c', 's8ft_e4048648eeef5f82084d']; invalid in 3/3: ['s8ft_73d407523c26981e25c0']. Illegal states were not repaired or mapped to legal states.

## 8. Pond-Cluster Robustness

The following Run1 results use the four ponds as source clusters. Direction consistency counts strictly favorable pond effects; zero is `NULL`. Cluster bootstrap intervals are `DESCRIPTIVE_POND_CLUSTER_ROBUSTNESS_ONLY` and have no cluster p-value.

| Test | Pond | N | Control | Treatment | RD | Direction |
|---|---|---:|---:|---:|---:|---|
| P1 | ara2_0677080b | 8 | 0.3750 | 1.0000 | 0.6250 | FAVORABLE |
| P1 | ara2_148f1633 | 8 | 0.2500 | 1.0000 | 0.7500 | FAVORABLE |
| P1 | ara2_45e1cde5 | 8 | 0.5000 | 1.0000 | 0.5000 | FAVORABLE |
| P1 | ara2_858b914c | 8 | 0.3750 | 1.0000 | 0.6250 | FAVORABLE |
| P2a | ara2_0677080b | 8 | 0.6250 | 0.6250 | 0.0000 | NULL |
| P2a | ara2_148f1633 | 8 | 0.6250 | 0.6250 | 0.0000 | NULL |
| P2a | ara2_45e1cde5 | 8 | 0.8750 | 0.8750 | 0.0000 | NULL |
| P2a | ara2_858b914c | 8 | 0.8750 | 0.8750 | 0.0000 | NULL |
| P2b | ara2_0677080b | 3 | 0.0000 | 0.0000 | 0.0000 | NULL |
| P2b | ara2_148f1633 | 3 | 0.0000 | 0.3333 | 0.3333 | FAVORABLE |
| P2b | ara2_45e1cde5 | 1 | 0.0000 | 1.0000 | 1.0000 | FAVORABLE |
| P2b | ara2_858b914c | 1 | 0.0000 | 0.0000 | 0.0000 | NULL |
| P2c | ara2_0677080b | 8 | 0.1250 | 0.0000 | -0.1250 | FAVORABLE |
| P2c | ara2_148f1633 | 8 | 0.0000 | 0.0000 | 0.0000 | NULL |
| P2c | ara2_45e1cde5 | 8 | 0.1250 | 0.0000 | -0.1250 | FAVORABLE |
| P2c | ara2_858b914c | 8 | 0.0000 | 0.0000 | 0.0000 | NULL |
| P3 | ara2_0677080b | 8 | 0.3750 | 0.8750 | 0.5000 | FAVORABLE |
| P3 | ara2_148f1633 | 8 | 0.5000 | 0.6250 | 0.1250 | FAVORABLE |
| P3 | ara2_45e1cde5 | 8 | 0.2500 | 0.7500 | 0.5000 | FAVORABLE |
| P3 | ara2_858b914c | 8 | 0.1250 | 0.7500 | 0.6250 | FAVORABLE |
| P4 | ara2_0677080b | 8 | 0.5000 | 0.2500 | -0.2500 | FAVORABLE |
| P4 | ara2_148f1633 | 8 | 0.3750 | 0.1250 | -0.2500 | FAVORABLE |
| P4 | ara2_45e1cde5 | 8 | 0.6250 | 0.1250 | -0.5000 | FAVORABLE |
| P4 | ara2_858b914c | 8 | 0.7500 | 0.1250 | -0.6250 | FAVORABLE |

| Test | Direction consistency | Equal-pond effect | Bootstrap mean | Descriptive 95% interval |
|---|---:|---:|---:|---:|
| P1 | 4/4 | 0.6250 | 0.6252 | [0.5312, 0.7188] |
| P2a | 0/4 | 0.0000 | 0.0000 | [0.0000, 0.0000] |
| P2b | 2/4 | 0.3333 | 0.3355 | [0.0000, 0.7500] |
| P2c | 2/4 | -0.0625 | -0.0624 | [-0.1250, 0.0000] |
| P3 | 4/4 | 0.4375 | 0.4362 | [0.2188, 0.5938] |
| P4 | 4/4 | -0.4062 | -0.4058 | [-0.5625, -0.2500] |

## 9. Leave-One-Pond-Out

| Test | Omitted pond | Remaining eligible N | RD | Direction |
|---|---|---:|---:|---|
| P1 | ara2_0677080b | 24 | 0.6250 | FAVORABLE |
| P1 | ara2_148f1633 | 24 | 0.5833 | FAVORABLE |
| P1 | ara2_45e1cde5 | 24 | 0.6667 | FAVORABLE |
| P1 | ara2_858b914c | 24 | 0.6250 | FAVORABLE |
| P2a | ara2_0677080b | 24 | 0.0000 | NULL |
| P2a | ara2_148f1633 | 24 | 0.0000 | NULL |
| P2a | ara2_45e1cde5 | 24 | 0.0000 | NULL |
| P2a | ara2_858b914c | 24 | 0.0000 | NULL |
| P2b | ara2_0677080b | 5 | 0.4000 | FAVORABLE |
| P2b | ara2_148f1633 | 5 | 0.2000 | FAVORABLE |
| P2b | ara2_45e1cde5 | 7 | 0.1429 | FAVORABLE |
| P2b | ara2_858b914c | 7 | 0.2857 | FAVORABLE |
| P2c | ara2_0677080b | 24 | -0.0417 | FAVORABLE |
| P2c | ara2_148f1633 | 24 | -0.0833 | FAVORABLE |
| P2c | ara2_45e1cde5 | 24 | -0.0417 | FAVORABLE |
| P2c | ara2_858b914c | 24 | -0.0833 | FAVORABLE |
| P3 | ara2_0677080b | 24 | 0.4167 | FAVORABLE |
| P3 | ara2_148f1633 | 24 | 0.5417 | FAVORABLE |
| P3 | ara2_45e1cde5 | 24 | 0.4167 | FAVORABLE |
| P3 | ara2_858b914c | 24 | 0.3750 | FAVORABLE |
| P4 | ara2_0677080b | 24 | -0.4583 | FAVORABLE |
| P4 | ara2_148f1633 | 24 | -0.4583 | FAVORABLE |
| P4 | ara2_45e1cde5 | 24 | -0.3750 | FAVORABLE |
| P4 | ara2_858b914c | 24 | -0.3333 | FAVORABLE |

| Test | Min effect | Max effect | Favorable sign stability |
|---|---:|---:|---|
| P1 | 0.5833 | 0.6667 | YES |
| P2a | 0.0000 | 0.0000 | NO |
| P2b | 0.1429 | 0.4000 | YES |
| P2c | -0.0833 | -0.0417 | YES |
| P3 | 0.3750 | 0.5417 | YES |
| P4 | -0.4583 | -0.3333 | YES |

## 10. H1/H2/H3 Evidence and Adjudication

- `H1_FORMAL_EVIDENCE_STATUS = READY_FOR_GPT_FINAL_ADJUDICATION`. P1 plus its bootstrap, Holm, repeat stability, pond directions, and leave-one-pond-out results are ready for independent GPT adjudication. No new H1 Boolean rule was invented.
- `H2_FORMAL_EVIDENCE_STATUS = READY_FOR_GPT_FINAL_ADJUDICATION`. P2a/P2b/P2c plus their sensitivity, stability, and pond evidence are ready for independent GPT adjudication. No new H2 Boolean rule was invented.
- `H3_FORMAL_STATUS = SUPPORTED` from the existing frozen H3 adjudicator on Run1 DA, UA, GAR, and Temporal Tool Preservation. Run2/Run3 descriptive H3 statuses are SUPPORTED and SUPPORTED. P3/P4 McNemar/Holm results complement but do not rewrite the frozen H3 gate.

## 11. Limitations

1. Primary N is 32 fixed benchmark cases; these are not 32 independent biological or environmental units.
2. There are only four pond clusters. Pond-disjoint does not prove device-disjoint because physical device identity remains unresolved.
3. McNemar and paired case bootstrap results are `FIXED_BENCHMARK_SENSITIVITY_ONLY`.
4. Equal-pond cluster bootstrap and leave-one-pond-out are descriptive robustness analyses only. They do not support pond-population significance claims.
5. Stage 8 is a frozen stratified challenge benchmark; its action distribution is not an estimate of real-world prevalence.
6. B4 has genuine model schema-compliance failures, retained without repair or denominator deletion.
7. External validation is incomplete. Cross-farm, cross-region, cross-device, cross-species, and cross-dataset generalization is not established.
8. FWI rights remain unresolved/custom. Raw or fully derived benchmark content must not be publicly released.
9. H1 compares a one-round B0 workflow with a two-round B2 workflow; it does not isolate a pure causal tool-availability effect.
10. The 11/11 statistical-fallacy scan is recorded in the JSON. The principal cautions are selected-benchmark/base-rate limits, ecological overreach, and causal overstatement.

## 12. Stage 8 Closure

```text
VALID_BASELINE_RUNS = 15/15
VALID_CASE_RECORDS = 480
VALID_PROVIDER_ROUNDS = 768
INVALID_TECHNICAL_PROVIDER_ROUNDS = 1
PRIMARY_RUN = RUN1
PRIMARY_N = 32
REPEATS_POOLED_AS_N96 = NO
RUN1_RESULT_REGRESSION = PASS
PRIMARY_TESTS = 6
MCNEMAR = EXACT_TWO_SIDED
BOOTSTRAP_RESAMPLES = 10000
BOOTSTRAP_SEED = 20260901
HOLM_FAMILY_SIZE = 6
HOLM_ALPHA = 0.05
POND_CLUSTERS = 4
POND_CLUSTER_BOOTSTRAP_RESAMPLES = 10000
LEAVE_ONE_POND_OUT = 4_PER_ENDPOINT
API_CALLS = 0
BENCHMARK_MODIFIED = NO
GOLD_MODIFIED = NO
EVALUATOR_MODIFIED = NO
RUN_ARTIFACTS_MODIFIED = NO
STAGE8_STATUS = COMPLETE_AWAITING_INDEPENDENT_GPT_REVIEW
READY_FOR_GPT_STAGE8_FINAL_STATISTICS_AND_CLOSURE_REVIEW
```

Stage 8 stops here. Stage 9 is not started.
