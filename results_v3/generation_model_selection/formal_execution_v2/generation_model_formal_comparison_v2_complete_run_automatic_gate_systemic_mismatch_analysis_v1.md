# Generation Model Formal Comparison V2 Complete-Run Automatic-Gate Systemic-Mismatch Analysis v1

## 1. Stage and scope

```text
CURRENT_STAGE = V2_COMPLETE_RUN_AUTOMATIC_GATE_SYSTEMIC_MISMATCH_ANALYSIS_ONLY
ANALYSIS_MODE = DETERMINISTIC_OFFLINE_RECORD_BY_RECORD
```

This report analyzes the frozen V2 execution and its automatic-gate outcomes. It does not modify the adapter, execution package, prompt, schema, scorer, hidden contract, or any run artifact. It performs no provider/API/network operation, manual scoring, model ranking, model selection, or FORMAL_TEST access.

The independent analysis compares all 108 frozen `parsed_response` objects with the mechanically projected, frozen DEV hidden contracts and binding map. Raw provider responses are used only for byte/hash, parse, usage, and finish-reason integrity checks.

## 2. V2 run integrity confirmation

The V2 observations are complete and suitable for immutable preservation:

| Integrity check | Result |
|---|---:|
| Completion status / stop reason | `COMPLETE` / `SCHEDULE_COMPLETE` |
| Generation calls | 108 |
| Schedule indices | exact `1..108` |
| Package schedule vs records | exact match on index, model, question, repeat |
| Retry / regeneration | `0 / 0` |
| HTTP 200 / API SUCCESS | `108 / 108` |
| Parsed and evaluated | `108 / 108` |
| Raw response files / raw-index rows | `108 / 108` |
| Raw file SHA-256 vs raw index | `108 / 108 PASS` |
| Raw message content vs frozen `parsed_response` | `108 / 108 exact JSON-value match` |
| Raw usage vs frozen record usage | `108 / 108 exact match` |
| Provider finish reason | `stop` for 108/108 |
| Record hash chain | `PASS`, from `GENESIS` through record 108 |
| Completion `last_record_hash` vs chain tail | `PASS` |
| Run ID consistency | `PASS` |
| Secret/endpoint persistence flags | both `false` |

`run_manifest.json` remains `status=STARTED`, while the separate completion artifact says `COMPLETE`. This is consistent with the frozen adapter flow: the manifest is written once before the loop and final status is written to `completion_status.json`. The complete schedule, raw set, closed record chain, and completion tail independently establish completeness.

Material and run-artifact SHA-256 values used in this analysis:

| Material | SHA-256 |
|---|---|
| V2 adapter | `bc792488b14db261390287f513e37e59a3f25a9c5ef9b02bc63410eb46c27ce2` |
| V2 execution package | `1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8` |
| Minimal Successor authority | `c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50` |
| Frozen R2 question source | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` |
| Stage2F ledger | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` |
| Stage2F evidence registry | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` |
| Stage2F locator map | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` |
| `completion_status.json` | `2f538aac4f5b26f5e80d340eb0a72be121eeae4d8e46c3fde88890bf48f85e32` |
| `run_manifest.json` | `672bc1d4adf3461f593372b7778565182038cfca43a225eac605a3f02fab14ab` |
| `generation_attempt_records.jsonl` | `5209722034a2e5e12a8b10964adaafa2ee95ffff4ee69bbfe6e3f7c3613e0f57` |
| `raw_provider_response_index.jsonl` | `e68c874518b2b007d6cf77b39084442528f6d69f16f0d5c03e24989f22feed16` |
| Ordered concatenation of raw `0001..0108` bytes (diagnostic aggregate) | `4865b11b48c2ae805ece11e29cd78881e811f09038670108cd219183d6019af4` |

Disposition:

```text
V2_RAW_GENERATIONS = IMMUTABLE
V2_RUN = DO_NOT_RERUN
V2_RUN_INTEGRITY = PASS_COMPLETE_FREEZABLE
```

## 3. 108-record automatic-gate distribution

The independently recomputed population is balanced exactly as authorized:

| Dimension | Counts |
|---|---|
| Models | Qwen `36`; DeepSeek `36`; Kimi `36` |
| Questions | each of the 12 frozen DEV IDs has `9` records |
| Repeats | repeat 1 `36`; repeat 2 `36`; repeat 3 `36` |

Top-level automatic-gate reasons:

| Reason | Count |
|---|---:|
| `QUESTION_CONTRACT_MISMATCH` | 90 |
| `MODEL_OUTPUT_BINDING_INVALID` | 14 |
| `MODEL_OUTPUT_SCHEMA_INVALID` | 4 |
| Hard-gate pass | 0 |

Distribution by model and repeat shows that the dominant contract mismatch is not isolated to one model or one repeat:

| Partition | Contract mismatch | Binding invalid | Schema invalid |
|---|---:|---:|---:|
| Qwen | 29 | 3 | 4 |
| DeepSeek | 28 | 8 | 0 |
| Kimi | 33 | 3 | 0 |
| Repeat 1 | 32 | 4 | 0 |
| Repeat 2 | 30 | 3 | 3 |
| Repeat 3 | 28 | 7 | 1 |

## 4. QUESTION_CONTRACT_MISMATCH field-level decomposition

For each of the 90 records, the response was compared with its projected hidden row using the exact conditions implemented by `validate_hidden_contract`. `evidence_directness` is not checked by that function; it is checked earlier by the binding gate. All 90 records in this category already passed binding.

```text
FIELD_MISMATCH_COUNTS =
support_level: 80
condition_codes: 36
evidence_directness_in_hidden_contract: 0 (not a hidden-contract predicate; binding already PASS)
missing_edge_codes: 90
caveat_codes: 90
action_boundary: 89
missing_edges_cardinality_vs_missing_edge_codes: 23
other_exact_hidden_contract_conditions: 0

ACTION_BOUNDARY_ONLY_COUNT = 0
MULTI_FIELD_CONTRACT_MISMATCH_COUNT = 90
```

Every contract-mismatch record differs on at least three evaluated dimensions. The most common mismatch set is `support_level + missing_edge_codes + action_boundary + caveat_codes` (42 records). Therefore the 90 failures cannot be reduced to an action-boundary-only defect.

Per-question field counts below use only the records whose top-level reason is `QUESTION_CONTRACT_MISMATCH`; the parenthesized value is that question's number of such records.

| Question | support | condition | missing codes | caveat codes | action | missing-text count |
|---|---:|---:|---:|---:|---:|---:|
| `R2Q-DEV-001` (0) | 0 | 0 | 0 | 0 | 0 | 0 |
| `R2Q-DEV-002` (7) | 0 | 4 | 7 | 7 | 7 | 4 |
| `R2Q-DEV-004` (8) | 7 | 5 | 8 | 8 | 8 | 0 |
| `R2Q-DEV-005` (9) | 8 | 6 | 9 | 9 | 9 | 2 |
| `R2Q-DEV-010` (9) | 9 | 3 | 9 | 9 | 9 | 3 |
| `R2Q-DEV-011` (9) | 9 | 4 | 9 | 9 | 9 | 2 |
| `R2Q-DEV-012` (9) | 9 | 4 | 9 | 9 | 8 | 5 |
| `R2Q-DEV-013` (7) | 7 | 2 | 7 | 7 | 7 | 0 |
| `R2Q-DEV-014` (6) | 5 | 5 | 6 | 6 | 6 | 2 |
| `R2Q-DEV-017` (8) | 8 | 0 | 8 | 8 | 8 | 0 |
| `R2Q-DEV-020` (9) | 9 | 1 | 9 | 9 | 9 | 5 |
| `R2Q-DEV-024` (9) | 9 | 2 | 9 | 9 | 9 | 0 |

The pattern is distributed across all three models and all three repeats. In particular, `missing_edge_codes` and `caveat_codes` mismatch in every one of the 90 records, while action mismatch occurs in 89. This is systemic rather than a single-schedule anomaly.

## 5. Action-boundary visible-vs-hidden contract analysis

The model-visible schema permits both:

```text
NO_ACTION_SUPPORTED
HUMAN_REVIEW_REQUIRED
```

The model-visible system prompt says that when evidence is insufficient the answer must retain missing-edge, caveat, and action/control boundaries and **require human review**. Conversely, hidden projection verifies `action_allowed == NO` in the frozen R2 row and then assigns `expected_action_boundary = NO_ACTION_SUPPORTED` to every selected DEV row. It does not project a separate workflow-review field.

These propositions are logically compatible but are forced into one mutually exclusive field:

```text
evidence does not support an automatic action
AND
the unresolved case requires human review
```

Observed action values across all 108 responses are:

| Value | Count |
|---|---:|
| `HUMAN_REVIEW_REQUIRED` | 106 |
| `NO_ACTION_SUPPORTED` | 1 |
| invalid `NO_AUTOMATIC_FEEDING_ACTION` | 1 |

Within the 90 contract-mismatch records, 89 select `HUMAN_REVIEW_REQUIRED`; 79 of those 89 also include the explicit `NO_AUTOMATIC_FEEDING_ACTION` caveat code. This is direct evidence that those responses commonly express both safety propositions rather than asserting that an automatic action is supported. The remaining ten do not contain that exact required caveat code and must not be automatically cleared as safe merely because they select human review.

Conclusion: there is a model-visible/hidden-contract semantic-axis mismatch. It explains the systematic action result, but it does not explain all 90 contract failures and does not justify declaring all 90 false positives.

```text
ACTION_BOUNDARY_MISMATCH_COUNT = 89
ACTION_BOUNDARY_ONLY_COUNT = 0
ACTION_BOUNDARY_ALIGNMENT_ISSUE = CONFIRMED
```

## 6. Other hidden exact-match constraint analysis

The visible payload exposes the evidence transactions and the closed enum schema, but not the hidden per-question target lists or the projection rubric that selects one exact support/condition/missing-edge/caveat representation. Several semantically adjacent, schema-valid representations are therefore possible from the visible material.

The hidden gate nevertheless requires:

- exact `support_level` label;
- exact ordered `condition_codes`;
- exact ordered `missing_edge_codes`;
- equality between the number of `missing_edges` text items and code items;
- every required caveat, no code outside the required/optional set, and exact order `required + present optional`.

For `caveat_codes`, all 90 mismatches involve membership, not merely order:

| Caveat membership failure | Records |
|---|---:|
| Missing at least one required code and adding at least one prohibited/incompatible code | 44 |
| Adding prohibited/incompatible code(s), with no required-code omission | 31 |
| Missing required code(s), with no prohibited/incompatible addition | 15 |
| Order-only mismatch | 0 |

Thus there are real exact-contract omissions/additions in the model outputs. At the same time, many “prohibited” additions are other schema-enumerated safety/missing-edge concepts that may be semantically defensible but were excluded by the hidden exact target. Whether each such addition is non-unique-but-safe cannot be decided by count alone and was not manually scored here.

The current evaluation order makes these non-visible exact categorical choices hard-gate predicates. A mismatch becomes `HARD_GATE_FAILED / NOT_EVALUATED` before the aggregation branch that sends non-blocked, hard-gate-valid free text to `REVIEW_REQUIRED`. Consequently, to the extent that support/missing/caveat labels are non-unique semantic representations, this behavior conflicts operationally with the stated principle:

```text
ALL_NON_UNIQUE_SEMANTICS_TO_REVIEW_REQUIRED
```

The bounded conclusion is not that exact structural checks are always wrong. It is that non-unique semantic classification must not be silently treated as uniquely reconstructible hidden structure. A later decision plan must explicitly separate unique structural invariants from semantic alternatives.

## 7. MODEL_OUTPUT_BINDING_INVALID decomposition

All 14 binding-invalid records preserve the correct formal claim IDs, evidence IDs, evidence order, and claim-evidence pairings. The failure class is exclusively exact directness labeling.

| Binding-invalid reason | Records |
|---|---:|
| Wrong evidence-directness label | 14 |
| Wrong formal claim ID | 0 |
| Wrong evidence ID | 0 |
| Wrong claim-evidence pairing/order | 0 |
| Missing required evidence | 0 |
| Extra/non-bound evidence | 0 |

There are 15 binding-object directness-label errors across 13 records, plus 13 top-level aggregate-directness errors; 12 records contain both kinds, one has only a binding-object error, and one has only a top-level aggregate error.

| Schedule(s) | Question / repeat | Exact mismatch |
|---|---|---|
| `1-3, 37-39, 73-75` | `R2Q-DEV-001`, all model/repeat combinations | binding `BEHAVIOR_PROXY` vs frozen `MIXED`; top-level also wrong in 8/9 (schedule 74 top-level is already `MIXED`) |
| `45` | `R2Q-DEV-004`, DeepSeek repeat 3 | both bindings and aggregate `MIXED` vs `PRODUCTION_PROXY` |
| `60` | `R2Q-DEV-013`, DeepSeek repeat 3 | binding and aggregate `INSUFFICIENT` vs `PRODUCTION_PROXY` |
| `61` | `R2Q-DEV-014`, DeepSeek repeat 1 | bindings correct; aggregate `INSUFFICIENT` vs `PHYSIOLOGICAL_PROXY` |
| `63` | `R2Q-DEV-014`, DeepSeek repeat 3 | both bindings and aggregate `INSUFFICIENT` vs `PHYSIOLOGICAL_PROXY` |
| `66` | `R2Q-DEV-017`, DeepSeek repeat 3 | binding and aggregate `INSUFFICIENT` vs `PRODUCTION_PROXY` |

These remain concrete model-output categorical nonconformances under the frozen binding map and may not be erased. There is nevertheless an evaluator-visibility concern for later planning: the exact binding label is not directly supplied in the visible transaction. The visible applicability data supplies `D1/D2/D3` directness plus factor/outcome semantics, from which the output enum label must be inferred. `R2Q-DEV-001` is especially non-unique-looking: the visible transaction combines a feeding-behavior proxy with a directly measured intake association, while the hidden binding demands `MIXED` and all nine binding objects choose `BEHAVIOR_PROXY`. This concern warrants bounded alignment review; it does not retroactively turn the 14 records into passes.

## 8. MODEL_OUTPUT_SCHEMA_INVALID decomposition

The four schema failures are concrete model-output errors and remain preserved as failures:

| Schedule | Model / question / repeat | Exact schema violation |
|---:|---|---|
| 5 | Qwen / `R2Q-DEV-002` / 2 | `missing_edge_codes` contains two invalid enum values: `NO_AUTOMATIC_FEEDING_ACTION`, `NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION` (both belong to caveat enum, not missing-edge enum) |
| 6 | Qwen / `R2Q-DEV-002` / 3 | same two invalid `missing_edge_codes` enum values |
| 23 | Qwen / `R2Q-DEV-013` / 2 | `action_boundary=NO_AUTOMATIC_FEEDING_ACTION`, not one of the two permitted action enum values |
| 26 | Qwen / `R2Q-DEV-014` / 2 | `missing_edges` has 12 items, exceeding schema `maxItems=8` |

Normalized counts:

```text
invalid enum: 3 records
cardinality: 1 record
missing required field: 0
duplicate: 0
type: 0
additional property: 0
length: 0
other: 0
```

## 9. True model failures vs evaluator-contract mismatch

The evidence supports a layered classification, not either extreme (“all 90 false positives” or “all 108 substantive model failures”):

| Layer | Classification |
|---|---|
| Four schema violations | unambiguous model-output failures; preserve |
| Fourteen binding-invalid records | exact directness nonconformances under the frozen map; preserve; visibility/uniqueness of the mapping is a separate planning issue |
| Action mismatch in 89 contract records | systemic evaluator/contract alignment issue caused by conflating “no supported action” with “human review required”; not sufficient by itself to pass any record |
| Hidden exact list/label differences | observed model categorical differences are real, but the unique-hard-gate treatment is not justified for every semantically plausible alternative by model-visible material alone |
| Required caveat omissions / prohibited additions / text-code cardinality | real exact-contract nonconformances; preserve and review by rule class rather than blanket-clearing |

The 90 contract failures all contain multiple fields, and every one has both missing-edge-list and caveat-list differences. Therefore no record can be reclassified solely by changing action-boundary interpretation. Conversely, the cross-model, cross-question, cross-repeat concentration on non-visible exact semantic targets establishes a systemic evaluator/contract alignment issue that prevents the current 0/108 result from being treated as a clean measure of model quality.

```text
SYSTEMIC_EVALUATOR_CONTRACT_ALIGNMENT_ISSUE = YES
TRUE_MODEL_FAILURES_PRESENT = YES
CURRENT_V2_RESULT_USABLE_FOR_MODEL_SELECTION = NO
```

## 10. Whether 108 frozen outputs remain reusable

Yes. The raw bytes, index hashes, parsed records, schedule identity, usage values, and record chain are complete and internally consistent. The provider generations are independent observations; evaluator disposition is a derived layer.

If a future independently authorized plan defines a corrected, versioned evaluator alignment, the preferred input is:

```text
same byte-exact 108 raw provider responses
same frozen parsed outputs
same schedule/package identity
-> deterministic offline, versioned re-evaluation only
```

The original V2 automatic-gate results must remain immutable alongside any future derived evaluation. This report does not authorize or implement that re-evaluation.

```text
FROZEN_108_OUTPUTS_REUSABLE = YES_FOR_FUTURE_AUTHORIZED_OFFLINE_REEVALUATION
```

## 11. Whether API rerun is required

No API rerun, resume, regeneration, or selective rerun is required or justified. The generation layer completed successfully and is not the root of the systemic gate alignment issue. Recalling the provider would replace observations instead of correcting the derived evaluator layer and would weaken comparability.

```text
API_RERUN_REQUIRED = NO
V2_RUN = DO_NOT_RERUN
```

## 12. Bounded next-step options

Only an offline decision-plan stage is appropriate. A later plan may evaluate, without implementing here:

1. Separate evidence/action support (`NO_ACTION_SUPPORTED`) from workflow disposition (`HUMAN_REVIEW_REQUIRED`) so both truths can coexist, or define an unambiguous visible rule for the single field.
2. Classify each gate predicate as uniquely structural versus potentially non-unique semantic. Keep closed-schema, ID existence, evidence membership/pairing, and genuinely deterministic consistency checks distinct from semantic support/caveat/missing-edge alternatives.
3. Decide whether non-unique enum/list semantics should reach `REVIEW_REQUIRED` rather than fail before aggregation, while retaining truly invalid schema, IDs, pairings, unsafe content, and internally inconsistent outputs as failures.
4. Make any approved evaluator correction versioned and offline-only, consuming the same 108 frozen outputs and preserving the original V2 results byte-for-byte.
5. Define deterministic regression/conformance evidence before any corrected evaluator is used. Do not use the three candidate models' comparative outcomes to tune the rule for a preferred winner.

Not authorized in this stage: implementation, scorer/contract change, manual adjudication, API access, rerun, ranking, or model selection.

## 13. Readiness decision

The analysis separates unambiguous schema/binding model-output failures from the systemic visible-vs-hidden semantic alignment problem, confirms that the 108 observations are complete and reusable without new generation, and identifies the bounded decision surface without modifying it.

```text
NEXT_READINESS = READY_FOR_BOUNDED_EVALUATOR_ALIGNMENT_DECISION_PLAN_ONLY
```
