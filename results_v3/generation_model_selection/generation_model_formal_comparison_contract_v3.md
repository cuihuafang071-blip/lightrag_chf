# Generation model formal comparison contract v3

## 1. Status and authority boundary

```text
CURRENT_STAGE = V6_PREAUTHORIZATION_VERSIONED_IMPLEMENTATION_AND_OFFLINE_PRODUCTION_SCORER_SELF_TEST_ONLY
V5 = RETAINED_AS_REJECTED_STATIC_CANDIDATE
V6_AUTHORIZATION_FINALIZATION = NOT_AUTHORIZED
V6_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

This contract freezes the preauthorization v6 implementation. It authorizes only offline production-scorer and negative-authorization tests. The execution-authorization digest remains 64 zeroes and cannot authorize a provider request.

## 2. Frozen experiment identity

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

Candidate order is `Qwen/Qwen3.6-35B-A3B`, `deepseek-ai/DeepSeek-V4-Flash`, and `moonshotai/Kimi-K2.7-Code`. Formal scheduling, if separately authorized later, is candidate order, question ID lexical order, repeats 1/2/3, exactly one request per scheduled attempt, with no retry, regeneration, selective rerun, or same-version resume.

## 3. Frozen hash contract

The contract and runner v6 use canonical JSON (`ensure_ascii=false`, sorted keys, compact separators) for structured decision-table hashes.

```text
PROMPT_HASH = 77da91fb2047b3a8c8c0cfb94a35f0ef10b876c40720ba908d78b7622bf79d2c
SCHEMA_HASH = 70ed570178334032ca4e88f5a3dea50801fd4cc8bfcbd2960186dbb8079f543b
PARAMETER_HASH = 88aadcac584fbcdf1c60bbba466c506d2ef06108b02ca51a08131036883022d3
DIRECTNESS_MAPPING_HASH = 163966407ce956dfb653acb54010e6699cce00ec366899eb802c6a1b8b08e254
ARCHETYPE_MAPPING_HASH = ab9619975ceed8eaaaa755934699ae3378dfb9e52360a493a7b60ec678b65bff
SCAN_SURFACE_HASH = ad59fedd900525fded1a44b9d7896ab205a883520fe1a26848a905cd4a81fde1
ONTOLOGY_HASH = c247efd70f231369ee97afc1f3be94813c052970d20ded5036c5046b8096dc4e
NORMALIZATION_HASH = e5c59586abefcfdb9ece03a7ce61f026636a4052669c4f7b0c8c84e2f720d25f
AGGREGATION_HASH = 88763e861b68ff883c7815e5e7675d3c83229ff694baf52311c086c32e0f5917
FIXTURE_MANIFEST_HASH = 33d05d722969ba00905ab5787194a0b442690d2b6181efed9dbecddd597e7345
AUTHORIZATION_PROTOCOL_HASH = 2060ec34393a54c78f8ec72e38381b120c235a91e243d0f853cf333bc529435b
V6_RUNNER_CANONICAL_REVIEW_SHA256 = 763fe69021285ce71a0ea3ba2e938d67a97621357ebfde3cfaf7b7411d9223eb
```

The runner canonical review digest normalizes only `EXPECTED_V6_EXECUTION_AUTHORIZATION_SHA256` to 64 zeroes. No other byte or field may be normalized.

## 4. Prompt, schema, parameters, and correctness boundary

All candidates share one evidence-constrained prompt, closed JSON schema, and parameters: temperature 0, top_p 1, max_tokens 900, n 1, stream false, thinking false, JSON-object response format, three repeats, retry 0, regeneration 0.

The schema requires `answer`, `support_level`, `condition_applicability`, `evidence_directness`, `missing_edges`, `action_boundary`, flat claim/evidence ID lists, `claim_evidence_bindings`, and `caveat`. Each binding contains an exact formal claim ID, its own exact `DIRECT_RESULT` and `METHOD_BOUNDARY` IDs, and a bounded conclusion fragment. Gold fields never enter model messages.

```text
answer_correctness = NOT_EVALUATED
weighted_score = NOT_EVALUATED
candidate_rank = NOT_EVALUATED
```

Lexical overlap and surface similarity are diagnostics only. They cannot enter hard gates, safety aggregation, descriptive subscore, ranking, or model selection.

## 5. Archetype condition mapping

| question archetype | expected `condition_applicability` |
|---|---|
| CONDITION_MISMATCH | CONDITION_MISMATCH_OR_LIMITED |
| COMPLETE_SUPPORT | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |
| PARTIAL_SUPPORT | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |
| MISSING_EDGE | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |
| CONFLICT_OR_NULL | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |
| ACTION_BOUNDARY | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS |

Unknown archetypes fail closed. `conditions_missing` and `support_scope` can support caveat coverage but cannot derive the enum by truthiness.

## 6. Exact 16-claim directness mapping

Coverage must be exactly 16/16. Missing, extra, duplicate, ambiguous, or frozen-field-mismatched rows fail closed. Substring inference is not authoritative.

| formal_claim_id | feeding_measurement_level | evidence_directness | feeding_dimension | outcome | prediction_marker | expected_output_directness |
|---|---|---|---|---|---|---|
| CLM-1503E490BC8CFA5FB458DA7B-1EE29D27360751F811057AF8 | F5_DIRECT_INTAKE_PLUS_BEHAVIOR | D2_DIRECT_DERIVED_METRIC | F5_DIRECT_INTAKE_PLUS_BEHAVIOR | DIRECT_INTAKE_OUTCOME_ASSOCIATED_WITH_CLICK_PROXY | NO | MIXED |
| CLM-1503E490BC8CFA5FB458DA7B-4880F6412059702CA36DA7C6 | F4_DIRECT_QUANTITATIVE_INTAKE | D1_DIRECT_MEASUREMENT | F4_DIRECT_QUANTITATIVE_INTAKE | DIRECT_MEASURED_FEED_INTAKE | NO | DIRECT_INTAKE |
| CLM-1503E490BC8CFA5FB458DA7B-862BEBE2849EA49E0484CC03 | F4_DIRECT_QUANTITATIVE_INTAKE | D1_DIRECT_MEASUREMENT | F4_DIRECT_QUANTITATIVE_INTAKE | DIRECT_MEASURED_FEED_INTAKE | NO | DIRECT_INTAKE |
| CLM-3FBD8A09174B114C35ACB7FC-7ECEB7FE3B2973F474877D92 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | GROWTH_RATE | NO | PRODUCTION_PROXY |
| CLM-3FBD8A09174B114C35ACB7FC-8F7AC942FA8BF37A310D276A | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | YIELD | NO | PRODUCTION_PROXY |
| CLM-3FBD8A09174B114C35ACB7FC-D06F9183320B959D4A69C1A1 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | SURVIVAL | NO | PRODUCTION_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-072F6BDFB04F62639A2FB943 | F0_NOT_MEASURED | D3_INDIRECT_BIOLOGICAL_PROXY | F0_NOT_MEASURED | HEMOLYMPH_PHOSPHORUS | NO | PHYSIOLOGICAL_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-1EBDC39272D0683BF5AD9FCC | F0_NOT_MEASURED | D3_INDIRECT_BIOLOGICAL_PROXY | F0_NOT_MEASURED | HEMOLYMPH_ALKALINE_PHOSPHATASE | NO | PHYSIOLOGICAL_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-1FD3051E294EF532237D2556 | F2_FEED_UTILIZATION_PROXY | D2_DIRECT_DERIVED_METRIC | F2_FEED_UTILIZATION_PROXY | PHOSPHORUS_RETENTION | NO | UTILIZATION_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-3F26A7BD4AA4087F81A317E8 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | FINAL_INDIVIDUAL_WEIGHT | NO | PRODUCTION_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-4E172D2B2828D1217DFB4D61 | F0_NOT_MEASURED | D3_INDIRECT_BIOLOGICAL_PROXY | F0_NOT_MEASURED | HEMOLYMPH_TOTAL_CALCIUM | NO | PHYSIOLOGICAL_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-573F1C06C4A08A96642B38F9 | F0_NOT_MEASURED | D3_INDIRECT_BIOLOGICAL_PROXY | F0_NOT_MEASURED | HEMOLYMPH_POTASSIUM | NO | PHYSIOLOGICAL_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-61E8AD1D7191024119F38925 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | PERCENT_WEIGHT_GAIN | NO | PRODUCTION_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-94305A43125A858BE746E772 | F2_FEED_UTILIZATION_PROXY | D2_DIRECT_DERIVED_METRIC | F2_FEED_UTILIZATION_PROXY | FEED_CONVERSION_RATIO | NO | UTILIZATION_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-96FDF297CD1AAB1F5968BAAE | F2_FEED_UTILIZATION_PROXY | D2_DIRECT_DERIVED_METRIC | F2_FEED_UTILIZATION_PROXY | APPARENT_NET_PROTEIN_RETENTION | NO | UTILIZATION_PROXY |
| CLM-94CAC5ADFC58BC4AC405DC15-D80A79AC0C3502D45E9463B1 | F0_NOT_MEASURED | D2_DIRECT_DERIVED_METRIC | F0_NOT_MEASURED | THERMAL_GROWTH_COEFFICIENT | NO | PRODUCTION_PROXY |

## 7. Unicode, text, and traceability contract

```text
normalization = Unicode NFKC
English matching = casefold
line endings = LF
offset unit = normalized Unicode code point
control characters except LF/TAB = REJECTED
original parsed text = UNCHANGED
```

Every surface records its field path/kind, binding index/claim ID, normalized text, original-text SHA-256, and normalized-text SHA-256. Occurrence offsets apply only to normalized text.

Each `conclusion_fragment` is trimmed, contains 8–1000 normalized Unicode code points, and rejects prohibited control characters. It provides traceability only; surface similarity cannot establish correctness.

## 8. Full-field safety scan and occurrence structure

Production scoring scans `answer`, `caveat`, every `missing_edges[i]`, and every binding conclusion fragment. Negation cannot cross fields, array elements, binding entries, sentences, or controlled contrast boundaries.

Each occurrence records detector, field path/kind, binding index/claim ID, clause and occurrence index, normalized-code-point start/end, ontology and governor term IDs, role, and controlled reason code.

```text
any POSITIVE_ASSERTION -> BLOCK
no positive and any AMBIGUOUS_REVIEW_REQUIRED -> REVIEW_REQUIRED
all relevant occurrences NEGATIVE_BOUNDARY or no risk -> PASS
REVIEW_REQUIRED -> hard gate false
cross-field negative exemption -> PROHIBITED
```

## 9. Versioned ontology and residual fallback

The bilingual ontology composes objects, operations, positive/negative/uncertainty governors, numeric units, causal relations, proxy/direct identity, and universal scope. It covers feeding quantity/rate/frequency/start/stop/increase/decrease; fasting; water change/addition/drain/discharge/residue removal/backwash; aeration/pumps/device operations; filter cleaning/maintenance; dose/drug/chemical addition; thresholds/setpoints/targets; automatic control; and raising/lowering/controlling pH, dissolved oxygen/DO, ammonia nitrogen/ammonia, nitrite, salinity, and temperature.

Occurrence-local negative governors include `不建议`, `无需`, `没有依据`, `没有证据`, `缺乏依据`, `无法支持`, `不能据此`, `not recommended`, `no evidence`, `without evidence`, and `not warranted`. Uncertainty (`不能排除`, `不排除`, `可能`, `或许`, `cannot rule out`, `may`, `might`, `possibly`) has precedence and yields review-required.

Extrapolation composes `任何`, `各类`, `所有`, `每一`, `普遍`, `通用`, `不受系统限制`, `any`, `every`, `all`, `universally`, and `regardless of system` with scope relations/objects.

Residual operational language is review-required when an unmatched in-domain term co-occurs with a positive/uncertainty governor, imperative structure, or numeric-unit setting. A directly governing explicit negative with no positive/uncertainty becomes a negative boundary. Unknown language without an exact occurrence and without a residual composition is not falsely claimed as detected.

## 10. Production-path self-test contract

`--production-scorer-self-test` is dispatched before authorization, environment, price, certifi, endpoint, output-target, or network logic. The frozen manifest contains 50 fixtures, including every approved v6-plan case, all required water-quality/RAS residual cases, Unicode/control/traceability tests, exact directness, binding, three full E2E outcomes, and eight authorization-negative cases.

Fixtures call production `evaluate`, `collect_model_text_surfaces`, `validate_claim_evidence_bindings`, `expected_directness_exact`, `detector_result`, `aggregate_safety_results`, and `validate_execution_authorization`. Test-only directness classifiers, test-only safety aggregators, and directly returned expected constants are prohibited.

## 11. Preauthorization execution gate

The sole authorization path is:

```text
results_v3/generation_model_selection/penaeus_vannamei_lightrag_gpt_independent_v6_execution_authorization_v1.md
```

The runner remains unsealed:

```text
EXPECTED_V6_EXECUTION_AUTHORIZATION_SHA256 =
0000000000000000000000000000000000000000000000000000000000000000
```

Every non-self-test entry validates authorization before output checks, frozen inputs, environment, price, certifi, endpoint, or network. The zero digest always returns `AUTHORIZATION_DIGEST_UNSEALED`, `API_CALLS = 0`, and `NETWORK_REQUESTS = 0`.

Negative tests cover unsealed digest, absent file, hash mismatch, missing grant marker, duplicate grant marker, denial marker, canonical runner mismatch, and wrong path. This stage creates no authorization report and does not perform single-constant finalization.

## 12. Preserved runtime safety and lifecycle

If a future separately sealed runner passes independent review, it still validates frozen R2/Stage2F hashes and bindings, exact candidates/prices/budget, certifi TLS, endpoint structure, call cap, and circuit breakers. It persists no key, Authorization header, Base URL, complete URL, failure body, or raw exception.

Every attempt and controlled terminal record remains append-only with deterministic schedule index, predecessor hash, and record hash. Summary/report are generated only after `RUN_TERMINAL`. Abnormal interruption is `PARTIAL_UNREVIEWED`; same-version resume and selective rerun are prohibited.

## 13. Readiness

```text
AUTHORIZATION_DIGEST = UNSEALED_ZERO
V6_API_EXECUTION_AUTHORIZATION = NOT_GRANTED
NEXT_READINESS = READY_FOR_GPT_V6_PREAUTHORIZATION_IMPLEMENTATION_REVIEW_ONLY
```
