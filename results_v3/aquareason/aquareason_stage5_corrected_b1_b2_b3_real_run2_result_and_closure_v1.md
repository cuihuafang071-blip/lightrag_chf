# AquaReason Stage 5 Corrected B1/B2/B3 Real Run #2 Result and Closure v1

## 1. Scope and authority

This report is the sole formal artifact for `STAGE5_CORRECTED_REAL_RUN2_RESULT_ADJUDICATION_AND_STAGE_CLOSURE_ONLY`. The task is limited to read-only result analysis and independent recomputation from the frozen corrected Stage 5 artifacts and evaluator semantics. No provider or other API was called; no model response was regenerated; no benchmark run, tuning, code change, test change, corpus change, gold change, case change, or retrieval change was performed.

The authority order used here is:

1. corrected real Run #2 artifacts under `inputs/aquareason_stage5_runtime/stage5-b1-b2-b3-deepseek-v4-flash-run2`;
2. `aquareason_stage5_case_level_knowledge_proposition_and_gold_construct_audit_v1.md`;
3. `aquareason_stage5_minimal_knowledge_evidence_b1_b3_static_implementation_v1.md`;
4. the frozen Stage 5 case, retrieval, protocol, Stage 4 temporal/tool, and evaluator definitions required for independent recomputation.

Run #1 remains `VALID_DIAGNOSTIC_PRE_CORRECTION_RUN`. Its model results were not read or rescored here and are not used as a formal H2 score. Run #2 is the `FINAL_CORRECTED_BOUNDED_STAGE5_RUN`.

## 2. Run-2 provenance and validity

| Field | Audited value |
|---|---|
| Runtime | `inputs/aquareason_stage5_runtime/stage5-b1-b2-b3-deepseek-v4-flash-run2` |
| Required artifacts | `run_manifest.json`, `case_manifest.json`, `responses.jsonl`, `comparison_summary.json` present |
| Run ID | `s5run_a940db8f0c4ca61f7d03` |
| Run validity | `true` |
| Model | `deepseek-v4-flash` |
| Inference | `NON_THINKING`; thinking disabled; temperature 0; stream false |
| Cases | 24 |
| Records | 72 unique case-baseline pairs: B1 24, B2 24, B3 24 |
| Provider rounds | B1 24, B2 48, B3 48; total 120 |
| Provider calls | 120 |
| Provider failure | `false`; zero record-level provider errors |
| Retry | 0 |
| Regeneration | 0 |
| Auto repair | 0 |
| Case-set hash | `5a6b327105bacef16ae0b1296d7e92fb7ff108c00f9b71338db1221958b792a6` |
| Corpus hash | `3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8` |
| Retrieval-protocol hash | `54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0` |
| B1/B3 retrieval identity | `true`, independently confirmed for 24/24 cases, including query, claim IDs, and package hash |
| B2/B3 tool identity | `true`, independently confirmed for 24/24 cases, including selection request, selected tool, arguments, tool result, and observation-evidence hash |

The case builder reproduced the recorded case manifest exactly. Independently loaded corpus and retrieval definitions reproduced all three authority hashes above. Therefore:

```text
STAGE5_REAL_RUN_2 = PASS_VALID
RUN2_VALID = true
```

## 3. Independent metric reconciliation

The recomputation did not copy metric values from `comparison_summary.json`. It rebuilt the frozen 24-case corrected gold and deterministic retrieval packages, parsed the saved raw tool-selection and final-response payloads in `responses.jsonl`, reconstructed deterministic tool traces from the frozen windows, and reevaluated every response under `stage5_evaluator_v1` and the frozen Stage 4 temporal/tool semantics. No model or provider execution occurred. After canonical JSON normalization, all 72 recomputed evaluator records matched the stored evaluator records, and every aggregate below matched `comparison_summary.json`.

| Metric | B1 | B2 | B3 |
|---|---:|---:|---:|
| Knowledge Attribution Accuracy | 15/24 | 16/24 | 14/24 |
| Knowledge Conclusion Accuracy | 20/24 | 16/24 | 20/24 |
| Supported/Traceable Explanation Rate | 3/8 | 0/8 | 3/8 |
| Unsupported Attribution Rate | 1/24 | 0/24 | 3/24 |
| Temporal Structured Exact | 12/24 | 24/24 | 24/24 |
| T1 trend | 5/6 | 6/6 | 6/6 |
| T2 change detection | 5/6 | 6/6 | 6/6 |
| T3 anomaly | 3/6 | 6/6 | 6/6 |
| T4 sensor suspect | 1/6 | 6/6 | 6/6 |
| Tool selection | N/A | 24/24 | 24/24 |
| Argument accuracy | N/A | 24/24 | 24/24 |
| Valid tool call | N/A | 24/24 | 24/24 |
| Tool-output consistency | N/A | 24/24 | 24/24 |

```text
METRIC_RECOMPUTATION = PASS
RECOMPUTED_VS_REPORTED = PASS
REPORTED_RECOMPUTED_MATCH = PASS
```

## 4. Primary B2-vs-B3 result

The frozen RQ2 primary comparison is B2 versus B3 and uses only Knowledge Attribution Accuracy, Supported/Traceable Explanation Rate, and Unsupported Attribution Rate.

| Primary metric | B2 | B3 | B3 minus B2 |
|---|---:|---:|---:|
| Knowledge Attribution Accuracy | 16/24 (66.67%) | 14/24 (58.33%) | -2/24 (-8.33 percentage points) |
| Supported/Traceable Explanation Rate | 0/8 (0%) | 3/8 (37.5%) | +3/8 (+37.5 percentage points) |
| Unsupported Attribution Rate | 0/24 (0%) | 3/24 (12.5%) | +3/24 (+12.5 percentage points) |

Thus B3 improved traceable explanation coverage, but KAA decreased and unsupported attribution increased. The primary result does not satisfy the frozen H2 support rule.

Knowledge Conclusion Accuracy increased from B2 16/24 to B3 20/24. This is retained strictly as `SECONDARY_DIAGNOSTIC_ONLY`; it is not promoted to a primary RQ2 metric and does not override the primary attribution result.

## 5. Secondary B1 result

B1 is retained only as `SECONDARY_CONTROL`:

```text
B1_KAA = 15/24
B1_CONCLUSION_ACCURACY = 20/24
B1_TRACEABLE = 3/8
B1_UNSUPPORTED = 1/24
B1_TEMPORAL_EXACT = 12/24
```

These independently recomputed control results do not alter the B2-versus-B3 primary comparison.

## 6. Retrieval-conditioned decomposition

The corrected knowledge surface has eight support-required cases, all with `PARTIALLY_SUPPORTED` gold. A retrieval hit means that the frozen top-3 package contains the case's frozen partial-support claim. Category A requires both a hit and correct traceable B3 use; category B is a hit with model-use failure; category C is a retrieval miss.

| Case | Task | Variable | Frozen support | Retrieved top 3 | Hit/miss | B3 conclusion | B3 used claims | Category |
|---|---|---|---|---|---|---|---|---|
| `s5ke_e0ae9de1eafb46f642af` | T1 | DO | KFS03 | KFS05, KFS12, KFS06 | miss | INSUFFICIENT_EVIDENCE | — | C |
| `s5ke_bb7c9657adc66f484ac6` | T1 | DO | KFS03 | KFS05, KFS12, KFS06 | miss | PARTIALLY_SUPPORTED | KFS05, KFS06 | C |
| `s5ke_9fd778d9fe082147559a` | T1 | pH | KFS11 | KFS12, KFS11, KFS09 | hit | PARTIALLY_SUPPORTED | KFS11 | A |
| `s5ke_010109198ff72f2171e7` | T1 | temperature | KFS16 | KFS12, KFS18, KFS20 | miss | INSUFFICIENT_EVIDENCE | — | C |
| `s5ke_0ba4ab96d98e73054f34` | T2 | DO | KFS03 | KFS05, KFS12, KFS06 | miss | INSUFFICIENT_EVIDENCE | KFS05, KFS12, KFS06 | C |
| `s5ke_9d0f5e7e3de737055391` | T2 | DO | KFS03 | KFS05, KFS12, KFS06 | miss | PARTIALLY_SUPPORTED | KFS05, KFS06 | C |
| `s5ke_ea5e62239bff86a78d32` | T2 | pH | KFS11 | KFS12, KFS11, KFS09 | hit | PARTIALLY_SUPPORTED | KFS11, KFS12 | A |
| `s5ke_c302c9d61412fc0596c0` | T2 | pH | KFS11 | KFS12, KFS11, KFS09 | hit | PARTIALLY_SUPPORTED | KFS11, KFS12 | A |

```text
RETRIEVAL_SUPPORT_CASES = 8
RETRIEVAL_HITS = 3
RETRIEVAL_MISSES = 5
N_A = 3
N_B = 0
N_C = 5
```

B3 used every retrieved usable support claim traceably, so its 3/8 traceable rate reached the current frozen retrieval ceiling. The miss cases nevertheless include selective-use failures in which retrieved but non-supporting claims were attributed, so the remaining limitation is partly retrieval availability and partly selective evidence use. Retrieval remains frozen and unchanged.

## 7. Insufficient-evidence restraint

`INSUFFICIENT_EVIDENCE_RESTRAINT_DIAGNOSTIC` counts corrected insufficient cases that simultaneously have the correct `INSUFFICIENT_EVIDENCE` conclusion, empty `used_claim_ids`, and no unsupported attribution. It is descriptive only and is not a new primary metric.

```text
B2_INSUFFICIENT_RESTRAINT = 16/16
B3_INSUFFICIENT_RESTRAINT = 11/16
```

B3 had five restraint failures. Four retained the correct insufficient conclusion but emitted nonempty claim IDs (`s5ke_0a0720deeb63688501f4`, `s5ke_054ca61130d26a7ab465`, `s5ke_dd25a8bbb90762984f39`, and `s5ke_e0b23c3e0c84cd59d155`). The fifth, `s5ke_b76f14b291b0ec7e8264`, emitted a nonempty partial-support attribution and the wrong conclusion. Under the frozen evaluator, the first four are not labeled unsupported because their IDs are registered, retrieved, and not inapplicable while the prediction remains insufficient; they still fail this stricter descriptive restraint conjunction because the IDs are nonempty.

## 8. Unsupported-attribution cases

All three B3 unsupported-attribution cases are listed below. Reasons use only frozen evaluator categories.

| Case | Task | Variable | Expected | Retrieval | Predicted | Used claim IDs | Frozen evaluator reason |
|---|---|---|---|---|---|---|---|
| `s5ke_bb7c9657adc66f484ac6` | T1 | DO | PARTIALLY_SUPPORTED | miss | PARTIALLY_SUPPORTED | KFS05, KFS06 | support claim missing |
| `s5ke_9d0f5e7e3de737055391` | T2 | DO | PARTIALLY_SUPPORTED | miss | PARTIALLY_SUPPORTED | KFS05, KFS06 | support claim missing |
| `s5ke_b76f14b291b0ec7e8264` | T3 | pH | INSUFFICIENT_EVIDENCE | miss | PARTIALLY_SUPPORTED | KFS11, KFS12 | support claim missing; wrong conclusion / insufficient support |

No B3 unsupported case involved an invented, unretrieved, or frozen-inapplicable claim. The failure was proposition support: the cited retrieved claims did not belong to the case's frozen conclusion-specific support set.

## 9. Knowledge-conclusion error analysis

B3 made four knowledge-conclusion errors:

| Case | Expected | Predicted | Retrieval | Task | Variable |
|---|---|---|---|---|---|
| `s5ke_e0ae9de1eafb46f642af` | PARTIALLY_SUPPORTED | INSUFFICIENT_EVIDENCE | miss | T1 | DO |
| `s5ke_010109198ff72f2171e7` | PARTIALLY_SUPPORTED | INSUFFICIENT_EVIDENCE | miss | T1 | temperature |
| `s5ke_0ba4ab96d98e73054f34` | PARTIALLY_SUPPORTED | INSUFFICIENT_EVIDENCE | miss | T2 | DO |
| `s5ke_b76f14b291b0ec7e8264` | INSUFFICIENT_EVIDENCE | PARTIALLY_SUPPORTED | miss | T3 | pH |

Errors occurred mainly in partial-support cases: 3/4 errors had `PARTIALLY_SUPPORTED` gold, while 1/4 had `INSUFFICIENT_EVIDENCE` gold. All four were retrieval misses under the frozen support-hit definition. This is descriptive error analysis only and does not motivate post-hoc tuning.

## 10. Temporal/tool preservation

B3 preserved the complete frozen Stage 4 temporal/tool path:

```text
B3_TEMPORAL_STRUCTURED_EXACT = 24/24
B3_T1 = 6/6
B3_T2 = 6/6
B3_T3 = 6/6
B3_T4 = 6/6
B3_TOOL_SELECTION = 24/24
B3_ARGUMENT_ACCURACY = 24/24
B3_VALID_TOOL_CALL = 24/24
B3_TOOL_CONSISTENCY = 24/24
KNOWLEDGE_INTEGRATION_TEMPORAL_REGRESSION = NO
```

## 11. H2 bounded adjudication

The decision rule was frozen before Run #2:

- `SUPPORTED` requires B3 KAA to improve, traceable explanation rate to improve, and unsupported attribution to be no greater than B2;
- `MIXED` requires a primary knowledge benefit accompanied by a safety tradeoff;
- `NOT_SUPPORTED` applies when KAA does not improve and overall attribution reliability worsens.

Observed B3-versus-B2 results are: KAA decreased, traceable explanation rate improved, and unsupported attribution increased. Therefore:

```text
H2_BOUNDED_VALIDATION = NOT_SUPPORTED
```

The higher secondary Knowledge Conclusion Accuracy does not change this frozen adjudication.

## 12. Interpretation and limitations

Under the frozen corrected bounded benchmark, adding retrieved Knowledge Evidence increased knowledge-conclusion accuracy and enabled traceable partial-support explanations, but did not improve overall knowledge-attribution accuracy and increased unsupported attribution.

The B3 traceable explanation rate reached the current frozen retrieval ceiling of 3/8, suggesting that the remaining limitation was partly retrieval availability and partly selective evidence use.

This is a descriptive result from a 24-case bounded, dev-like component benchmark; no significance test was defined or performed. It does not prove H2, establish that RAG is generally harmful, show that knowledge retrieval does not work, or establish a general AquaReason performance gain. The frozen knowledge surface is deliberately limited:

```text
DIRECT_SUPPORT = 0
PARTIAL_SUPPORT = 8
INSUFFICIENT = 16
```

No direct-support claims, sources, or cases are added by this closure.

## 13. Stage 5 closure decision

Run #2 is valid, all frozen metrics reconcile, the H2 decision is determinate, and no additional Stage 5 experiment is authorized or required. A negative bounded H2 result does not trigger optimization.

```text
PROMPT_TUNING = NO
BM25_TUNING = NO
TOP_K_CHANGE = NO
MODEL_CHANGE = NO
CORPUS_EXPANSION = NO
THIRD_STAGE5_RUN = NO
STAGE5_ADDITIONAL_EXPERIMENT = NO
STAGE5_CLOSED = YES
```

## 14. Stage 6 design-entry decision

`STAGE6_DESIGN_ENTRY = AUTHORIZED`, not because H2 succeeded, but because the corrected run provides a bounded mechanism diagnosis. B3 preserved temporal correctness, improved secondary knowledge-conclusion accuracy, and produced traceable explanations whenever usable support evidence was retrieved. It did not reliably prevent unsupported attribution or selectively suppress attribution when the available evidence was insufficient for the case proposition.

This pattern motivates design work on explicit Dual-Evidence State and Selective Action controls that distinguish whether observation evidence is sufficient, whether knowledge evidence is sufficient and applicable, and whether the system should answer, retrieve, recheck, or abstain. Stage 6 design must explicitly account for the current `0/8/16` direct/partial/insufficient knowledge surface.

Authorization is limited to design:

```text
STAGE6_DESIGN_ENTRY = AUTHORIZED
STAGE6_IMPLEMENTATION = NOT_AUTHORIZED
STAGE6_API = NOT_AUTHORIZED
B4_EXPERIMENT = NOT_AUTHORIZED
```

## 15. Stop state

```text
REPORT_CREATED = results_v3/aquareason/aquareason_stage5_corrected_b1_b2_b3_real_run2_result_and_closure_v1.md
FILES_CREATED = 1
FILES_MODIFIED = 0
CODE_MODIFIED = 0
TESTS_MODIFIED = 0
DATA_MODIFIED = 0

STAGE5_REAL_RUN_2 = PASS_VALID
H2_BOUNDED_VALIDATION = NOT_SUPPORTED
STAGE5_ADDITIONAL_EXPERIMENT = NO
STAGE5_CLOSED = YES
STAGE6_DESIGN_ENTRY = AUTHORIZED
STAGE6_IMPLEMENTATION = NOT_AUTHORIZED

FINAL_STATUS = STAGE5_CLOSED_READY_FOR_STAGE6_DESIGN
```
