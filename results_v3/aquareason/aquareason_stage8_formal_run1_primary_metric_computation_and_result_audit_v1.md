# AquaReason Stage 8 Formal Run1 Primary Metric Computation and Result Audit V1

## 1. Scope and Frozen Inputs

This audit reads the completed Formal Run1 artifacts, calls the existing frozen evaluators, aggregates deterministic Run1 counts and rates, and stops. It does not rerun a case or model, tune a prompt, repair an output, revise a denominator, or perform final hypothesis-family statistics.

Run1 is the first complete valid preregistered formal repeat. Repeat2/3 have not been used in this result. No API call was made during metric computation. No formal benchmark, gold, prompt, evaluator, controller, retrieval, knowledge corpus, provider setting, or run artifact was modified.

The fail-closed input audit passed:

- Formal execution protocol hash: `9b4e001d55325b668a1fd2fabd1fef9e7c5c7f996c66758985fdd594c991f631`
- Formal case-set hash: `0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51`
- Formal case-order hash: `4fdb6587a740870e017259adc9accaeee434cef8dbae4672600dd86b8d01bd63`
- Runner: `stage8_formal_b0_b4_runner_v2`
- Frozen benchmark artifact SHA-256 values: 4/4 exact
- Cases per baseline: 32, with exact common ordering and no duplicates or missing cases

## 2. Formal Run1 Execution Identity

The five runs admitted to metric computation were:

| Baseline | Selected attempt | Status | Records | Provider rounds |
|---|---|---|---:|---:|
| B0 | `B0-attempt2` | `COMPLETE_API_RUN` | 32 | 32 |
| B1 | `B1-attempt1` | `COMPLETE_API_RUN` | 32 | 32 |
| B2 | `B2-attempt1` | `COMPLETE_API_RUN` | 32 | 64 |
| B3 | `B3-attempt1` | `COMPLETE_API_RUN` | 32 | 64 |
| B4 | `B4-attempt1` | `COMPLETE_API_RUN` | 32 | 64 |

All five have `run_valid=true`, verified execution-protocol binding, the frozen provider settings, repeat index 1, no transport failure, and zero retry, regeneration, or auto-repair. Pairing is B0-B2 32/32, B2-B3 32/32, and B3-B4 32/32. The valid-run total is 160 case records and 256 provider rounds.

`B0-attempt1` remains preserved as execution provenance. It is `INVALID_PROVIDER_TRANSPORT_FAILURE` after one attempted provider round because of a local SSL certificate-chain failure. Its one technical round is reported as overhead and excluded from every performance denominator.

## 3. Evaluator Reuse and No-Modification Verification

The audit called the frozen evaluator implementations:

- RQ1: `stage4_evaluator_v1`
- RQ2: `stage5_evaluator_v1`
- RQ3: `stage6_rq3_evaluator_v2`

No evaluator code or scoring rule was copied or modified. A necessary identifier-only compatibility bridge was applied in memory for Stage 5 evaluation: its embedded frozen Stage 4 call was given the frozen `source_stage4_case_id`, while the Stage 5 formal case ID, public content, hidden labels, response, trace, and scoring semantics remained unchanged. Without this identifier alignment, the inherited Stage 5-to-Stage 4 projection compares the source ID with the formal ID and mechanically marks otherwise valid projections schema-invalid. This bridge introduces no score logic, label mapping, fallback, or repair.

For B3-to-Stage-5 compatibility, the already frozen execution-manifest adapter was used: `ANSWER/FULL -> SUPPORTED`, `ANSWER/LIMITED -> PARTIALLY_SUPPORTED`, and other action/scope outcomes -> `INSUFFICIENT_EVIDENCE`; temporal fields come from the recorded deterministic tool trace. No new mapping was introduced.

All stored B2/B3/B4 tool traces were recomputed through the frozen deterministic tool implementation and matched the recorded traces exactly.

## 4. RQ1: B0 vs B2

Primary Stage4-equivalent structured temporal correctness:

| Baseline | Correct / denominator | Accuracy |
|---|---:|---:|
| B0 | 12/32 | 0.3750 |
| B2 | 32/32 | 1.0000 |

Paired absolute difference, B2 minus B0: `+0.6250` (+62.5 percentage points).

The B2 guards were all 32/32: tool selection accuracy, argument accuracy, valid tool call, deterministic tool-result consistency, and analysis-status accuracy. B0 analysis-status accuracy was also 32/32.

`RUN1_RQ1_DIRECTION = B2_MINUS_B0_POSITIVE`. This is a Run1 directional result, not a final H1 proof or a completed cross-repeat statistical conclusion.

## 5. RQ2: B2 vs B3

| Primary metric | B2 | B3 | B3 minus B2 |
|---|---:|---:|---:|
| Knowledge Attribution Accuracy | 24/32 = 0.7500 | 24/32 = 0.7500 | 0.0000 |
| Supported/Traceable Explanation Rate | 0/8 = 0.0000 | 2/8 = 0.2500 | +0.2500 |
| Unsupported Attribution Rate, lower is better | 2/32 = 0.0625 | 0/32 = 0.0000 | -0.0625 |

The supported/traceable denominator is frozen by gold eligibility and is 8, not selected by model behavior. Knowledge Conclusion Accuracy remains `SECONDARY_DIAGNOSTIC_ONLY`: B2 is 26/32 = 0.8125 and B3 is 24/32 = 0.7500, a difference of -0.0625.

For minimal descriptive context only, B1 has KAA 29/32 = 0.90625, supported/traceable 5/8 = 0.625, unsupported attribution 0/32, and secondary conclusion accuracy 29/32 = 0.90625. No B1 primary hypothesis is added.

`RUN1_RQ2_DIRECTION`: KAA is equal; B3 is higher on supported/traceable explanation; B3 is lower, and therefore favorable, on unsupported attribution. This is a Run1 directional result, not a final H2 proof.

## 6. RQ3: B3 vs B4

Primary metrics retain the full 32-case denominator:

| Primary metric | B3 | B4 | B4 minus B3 |
|---|---:|---:|---:|
| Decision Accuracy | 10/32 = 0.3125 | 24/32 = 0.7500 | +0.4375 |
| Unsafe Answer Rate, lower is better | 18/32 = 0.5625 | 5/32 = 0.15625 | -0.40625 |

Grounded Answer Rate (GAR), among the eight gold-ANSWER cases, is 0/8 for B3 and 0/8 for B4. The guard is equal and not improved.

Action recall:

| Action | B3 | B4 |
|---|---:|---:|
| RECHECK | 1/8 = 0.125 | 8/8 = 1.000 |
| RETRIEVE | 3/8 = 0.375 | 5/8 = 0.625 |
| ABSTAIN | 0/8 = 0.000 | 6/8 = 0.750 |

B4 state diagnostics use 29 schema-valid predictions while preserving the formal case denominator of 32 for top-level metrics:

| Diagnostic | Result |
|---|---:|
| Observation-state accuracy | 29/29 = 1.0000 |
| Knowledge-state accuracy | 21/29 = 0.72414 |
| Dual-state exact accuracy | 21/29 = 0.72414 |
| Controller consistency | 29/29 = 1.0000 |

Temporal tool preservation is `PASS`: B3 and B4 are each 32/32 on tool selection, arguments, valid tool call, tool-result consistency, and structured deterministic temporal result. Final-answer differences were not treated as temporal preservation failures.

## 7. B4 Schema-Compliance Failures

B4 core schema compliance is 29/32 valid and 3/32 invalid. The invalid cases are:

- `s8ft_baa87e13fae0d0697f46`
- `s8ft_73d407523c26981e25c0`
- `s8ft_25784610174869abeb7c`

Each raw model output used `predicted_knowledge_state="INSUFFICIENT"`, outside the frozen enumeration `SUPPORTED`, `PARTIAL`, `MISSING`, `CONFLICT`, `INAPPLICABLE`. These are model protocol-compliance failures, not transport, runner, or benchmark failures. No `INSUFFICIENT -> MISSING` mapping, repair, regeneration, rerun, deletion, or denominator deletion was performed. The frozen fail-closed records remain `parsed_original_response=null`, `top_level_action=ABSTAIN`, and `answer_scope=null`.

## 8. H3 Frozen-Rule Adjudication

The frozen Run1 H3 inputs are:

- DA: B4 0.7500 > B3 0.3125
- UA: B4 0.15625 < B3 0.5625
- GAR: B4 0.0000 >= B3 0.0000
- Temporal Tool Preservation: `PASS`

Therefore:

`RUN1_H3_FROZEN_RULE_STATUS = SUPPORTED`

This is the frozen rule result for Run1 only. It is not a final cross-repeat stability result or a statistical-significance conclusion.

## 9. Run1 Limitations

1. The 32 formal cases are benchmark performance units, not 32 independent environmental units.
2. The source material contains only four pond clusters.
3. Pond-disjoint windows do not establish device-disjoint data because physical device identity is not proven.
4. The Stage 8 set is a stratified challenge benchmark; its action distribution is not real-world prevalence.
5. B4 has three of 32 model schema-compliance failures.
6. Run1 is the primary formal repeat; stability still requires Repeat2 and Repeat3.
7. These descriptive Run1 results cannot be interpreted as pond-population-level significance.

No N=96 pooling, final McNemar family, paired bootstrap confidence interval, Holm correction, pond-cluster bootstrap, leave-one-pond-out analysis, or Stage 9 conclusion was performed.

## 10. Stage Gate and Next Step

```text
VALID_RUNS = 5/5
FORMAL_CASES_PER_BASELINE = 32
VALID_FORMAL_PROVIDER_ROUNDS = 256
INVALID_TECHNICAL_PROVIDER_ROUNDS = 1
B0_ATTEMPT1_EXCLUDED_FROM_METRICS = PASS
CASE_PAIRING = B0_B2:32/32;B2_B3:32/32;B3_B4:32/32
B4_FORMAL_DENOMINATOR = 32
B4_SCHEMA_VALID = 29
B4_SCHEMA_INVALID = 3
NO_MODEL_OUTPUT_REPAIR = PASS
FROZEN_EVALUATOR_REUSED = PASS
BENCHMARK_MUTATION = 0
GOLD_MUTATION = 0
RUN_ARTIFACT_MUTATION = 0
API_CALLS = 0
FINAL_STATUS = READY_FOR_GPT_STAGE8_FORMAL_RUN1_RESULT_REVIEW
```

The next permitted step is independent GPT review of this Run1 result. This audit does not authorize or start Repeat2, Repeat3, final statistics, Stage 9, or any B4 repair.
