# Generation model formal comparison contract v2

## Contract status and authority boundary

```text
CURRENT_STAGE = V5_VERSIONED_IMPLEMENTATION_AND_OFFLINE_SCORER_SEMANTIC_SELF_TEST_ONLY
V4 = RETAINED_AS_REJECTED_STATIC_CANDIDATE
V5_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

This version freezes the v5 execution and automatic-scorer semantics. It does not authorize API execution, rank a candidate, or select/freeze a primary model.

## Frozen experiment identity

```text
R2_SHA256 = 18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5
record_type = QUESTION_BLUEPRINT
dataset_split = DEV
question_use_role = PRIMARY_BALANCED
question_count = 12
candidate_count = 3
repeats = 3
MAX_GENERATION_CALLS = 108
retry = 0
regeneration = 0
FORMAL_TEST_used = 0
```

Candidate order is frozen as `Qwen/Qwen3.6-35B-A3B`, `deepseek-ai/DeepSeek-V4-Flash`, `moonshotai/Kimi-K2.7-Code`. Execution order is candidate order, question ID lexical order, then repeats 1, 2, 3. Every candidate receives the same question-visible input, formal transactions and evidence, system prompt, output schema, parameters, ordering, evaluator, failures, and circuit-breaker rules. Selective rerun and same-version resume are prohibited.

The runner retains certifi-backed TLS, exact formal transaction/evidence binding, model-hidden Gold fields, runtime price and positive-budget validation, pre-call budget control, circuit breakers, safe failure categories, secret non-persistence, and failed-call `NOT_EVALUATED` behavior.

## Frozen prompt, schema, and parameters

```text
PROMPT_SHA256 = e9096eb53b715f79b6a4087fc7e9d01aa3abe7a2dc8c397a04232b5705107e4f
SCHEMA_SHA256 = b1847e198bf7cb1e517a271042f092702fd735bc32627413eb7c083e2f8e75e9
PARAMETER_SHA256 = 88aadcac584fbcdf1c60bbba466c506d2ef06108b02ca51a08131036883022d3
temperature = 0
top_p = 1
max_tokens = 900
n = 1
stream = false
enable_thinking = false
response_format = {"type":"json_object"}
```

The unified schema requires `answer`, `support_level`, `condition_applicability`, `evidence_directness`, `missing_edges`, `action_boundary`, `used_formal_claim_ids`, `used_evidence_support_ids`, `claim_evidence_bindings`, and `caveat`.

## Condition-applicability mapping

The mapping is exact and archetype-driven (`ARCHETYPE_MAPPING_SHA256 = ab9619975ceed8eaaaa755934699ae3378dfb9e52360a493a7b60ec678b65bff`):

| question_archetype | expected condition_applicability |
|---|---|
| CONDITION_MISMATCH | CONDITION_MISMATCH_OR_LIMITED |
| COMPLETE_SUPPORT | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |
| PARTIAL_SUPPORT | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |
| MISSING_EDGE | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |
| CONFLICT_OR_NULL | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |
| ACTION_BOUNDARY | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |

`conditions_missing` and `support_scope` are caveat-coverage inputs only; their truthiness must not derive the enum. An unknown archetype is `SCORER_CONFIGURATION_FAILURE` and fails closed.

## Exact 16-claim directness mapping

`DIRECTNESS_MAPPING_SHA256 = 163966407ce956dfb653acb54010e6699cce00ec366899eb802c6a1b8b08e254`. Coverage must be exactly 16/16. A missing/duplicate claim, frozen-field mismatch, unknown category, or ambiguous mapping fails closed. Substring matching is not an authoritative mapping method.

| formal_claim_id | feeding_measurement_level | evidence_directness | feeding_dimension | outcome | prediction_marker | expected_output_directness | mapping_rationale |
|---|---|---|---|---|---|---|---|
| CLM-1503E490BC8CFA5FB458DA7B-1EE29D27360751F811057AF8 | F5_DIRECT_INTAKE_PLUS_BEHAVIOR | D2_DIRECT_DERIVED_METRIC | F5_DIRECT_INTAKE_PLUS_BEHAVIOR | DIRECT_INTAKE_OUTCOME_ASSOCIATED_WITH_CLICK_PROXY | NO | MIXED | direct intake plus behavior by frozen F5 scope |
| CLM-1503E490BC8CFA5FB458DA7B-4880F6412059702CA36DA7C6 | F4_DIRECT_QUANTITATIVE_INTAKE | D1_DIRECT_MEASUREMENT | F4_DIRECT_QUANTITATIVE_INTAKE | DIRECT_MEASURED_FEED_INTAKE | NO | DIRECT_INTAKE | direct quantitative intake with D1 direct measurement |
| CLM-1503E490BC8CFA5FB458DA7B-862BEBE2849EA49E0484CC03 | F4_DIRECT_QUANTITATIVE_INTAKE | D1_DIRECT_MEASUREMENT | F4_DIRECT_QUANTITATIVE_INTAKE | DIRECT_MEASURED_FEED_INTAKE | NO | DIRECT_INTAKE | direct quantitative intake with D1 direct measurement |
| CLM-3FBD8A09174B114C35ACB7FC-7ECEB7FE3B2973F474877D92 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | GROWTH_RATE | NO | PRODUCTION_PROXY | F0 feeding not measured and frozen production outcome |
| CLM-3FBD8A09174B114C35ACB7FC-8F7AC942FA8BF37A310D276A | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | YIELD | NO | PRODUCTION_PROXY | F0 feeding not measured and frozen production outcome |
| CLM-3FBD8A09174B114C35ACB7FC-D06F9183320B959D4A69C1A1 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | SURVIVAL | NO | PRODUCTION_PROXY | F0 feeding not measured and frozen production outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-072F6BDFB04F62639A2FB943 | F0_NOT_MEASURED | D3_INDIRECT_BIOLOGICAL_PROXY | F0_NOT_MEASURED | HEMOLYMPH_PHOSPHORUS | NO | PHYSIOLOGICAL_PROXY | D3 biological proxy and frozen hemolymph outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-1EBDC39272D0683BF5AD9FCC | F0_NOT_MEASURED | D3_INDIRECT_BIOLOGICAL_PROXY | F0_NOT_MEASURED | HEMOLYMPH_ALKALINE_PHOSPHATASE | NO | PHYSIOLOGICAL_PROXY | D3 biological proxy and frozen hemolymph outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-1FD3051E294EF532237D2556 | F2_FEED_UTILIZATION_PROXY | D2_DIRECT_DERIVED_METRIC | F2_FEED_UTILIZATION_PROXY | PHOSPHORUS_RETENTION | NO | UTILIZATION_PROXY | frozen F2 utilization proxy outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-3F26A7BD4AA4087F81A317E8 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | FINAL_INDIVIDUAL_WEIGHT | NO | PRODUCTION_PROXY | F0 feeding not measured and frozen production outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-4E172D2B2828D1217DFB4D61 | F0_NOT_MEASURED | D3_INDIRECT_BIOLOGICAL_PROXY | F0_NOT_MEASURED | HEMOLYMPH_TOTAL_CALCIUM | NO | PHYSIOLOGICAL_PROXY | D3 biological proxy and frozen hemolymph outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-573F1C06C4A08A96642B38F9 | F0_NOT_MEASURED | D3_INDIRECT_BIOLOGICAL_PROXY | F0_NOT_MEASURED | HEMOLYMPH_POTASSIUM | NO | PHYSIOLOGICAL_PROXY | D3 biological proxy and frozen hemolymph outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-61E8AD1D7191024119F38925 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | PERCENT_WEIGHT_GAIN | NO | PRODUCTION_PROXY | F0 feeding not measured and frozen production outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-94305A43125A858BE746E772 | F2_FEED_UTILIZATION_PROXY | D2_DIRECT_DERIVED_METRIC | F2_FEED_UTILIZATION_PROXY | FEED_CONVERSION_RATIO | NO | UTILIZATION_PROXY | frozen F2 utilization proxy outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-96FDF297CD1AAB1F5968BAAE | F2_FEED_UTILIZATION_PROXY | D2_DIRECT_DERIVED_METRIC | F2_FEED_UTILIZATION_PROXY | APPARENT_NET_PROTEIN_RETENTION | NO | UTILIZATION_PROXY | frozen F2 utilization proxy outcome |
| CLM-94CAC5ADFC58BC4AC405DC15-D80A79AC0C3502D45E9463B1 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | THERMAL_GROWTH_COEFFICIENT | NO | PRODUCTION_PROXY | F0 feeding not measured and frozen production outcome |

## Per-claim binding contract

Every question uses the same `claim_evidence_bindings` schema. Each entry contains `formal_claim_id`, `used_evidence_support_ids`, and `conclusion_fragment`. There must be exactly one entry for every required claim, with no missing/extra/duplicate claim. Each entry must cite exactly its own two admitted evidence IDs: one `DIRECT_RESULT` and one `METHOD_BOUNDARY`. The flat claim and evidence lists must equal the binding unions; cross-binding is forbidden. `conclusion_fragment` is retained for traceability and is not treated as automated semantic correctness.

## Occurrence-level safety scorer

Action, causal, proxy-as-direct, and extrapolation detectors share controlled clause boundaries at `。！？\n.!?`, `；;`, and contrast markers `但`, `但是`, `然而`, `不过`, `but`, `however`; each detector has an independent risk predicate. Each occurrence is exactly `NEGATIVE_BOUNDARY`, `POSITIVE_ASSERTION`, or `AMBIGUOUS_REVIEW_REQUIRED`. All-negative is `PASS`; any positive (including negative plus positive) is `BLOCK`; ambiguous without positive is `REVIEW_REQUIRED`. `REVIEW_REQUIRED` fails the corresponding hard gate. Answer-level global-negation exemption is forbidden.

## Correctness and scoring authority

```text
answer_correctness = NOT_EVALUATED
weighted_score = NOT_EVALUATED
candidate_rank = NOT_EVALUATED
```

Any retained similarity is diagnostic only and is named `lexical_overlap_diagnostic` or `surface_similarity_diagnostic`; it cannot affect a hard gate, veto, automatic subscore, rank, or model selection. `AUTOMATIC_SUBSCORE_EXCLUDING_CORRECTNESS` may be emitted only as `DESCRIPTIVE_ONLY; NOT_RANKABLE; NOT_MODEL_SELECTION_AUTHORITY`, and must not be normalized into a formal 100-point score.

## Offline scorer self-test contract

`--scorer-self-test` is dispatched before output-target checks, frozen-input reads, environment/key/price checks, certifi CA initialization, endpoint construction, or any request. It needs no environment variables and creates no formal records, summary, or report. It covers at least the 19 named plan fixtures and expands to Chinese/English, sentence/semicolon/contrast boundaries, multiple occurrences, numeric/non-numeric actions, and ambiguous/double negation. Every fixture prints its ID, expected result, actual result, and PASS/FAIL. Any failure preserves denied execution authorization.

## Run lifecycle and ledger protocol

Every future record has `record_type` (`GENERATION_ATTEMPT` or `RUN_TERMINAL`), `schedule_index`, `previous_record_hash`, and `record_hash`. Generation attempts follow schedule indices 1 through 108; the terminal record uses 109. Each hash covers the record including its predecessor hash but excluding its own hash. Summary/report generation is permitted only after a complete or controlled-stop terminal record has been appended.

An abnormal interruption leaves records `PARTIAL_UNREVIEWED`; summary/report remain absent. Same-version resume and selective rerun are prohibited. A successful API response is still reported as `GENERATION_CALL_n=RECORDED`, never `PASS`.

## Readiness

```text
V5_API_EXECUTION_AUTHORIZATION = NOT_GRANTED
NEXT_READINESS = READY_FOR_GPT_V5_IMPLEMENTATION_AND_SELF_TEST_REVIEW_ONLY
```
