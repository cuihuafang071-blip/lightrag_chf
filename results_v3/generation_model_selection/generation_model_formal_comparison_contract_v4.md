# Generation model formal comparison contract v4

## 1. Status and authority boundary

```text
CURRENT_STAGE = V7_PREAUTHORIZATION_BOUNDED_IMPLEMENTATION_CORRECTION_AND_ADVERSARIAL_RETEST_ONLY
V7_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

This contract translates the accepted V2, V2.1, and V2.2 V7 replacement design into a preauthorization implementation and records the one permitted bounded correction. It authorizes only static checks, the exact 116-row offline production-path fixture run, the fixed 10-row adversarial retest, authorization-negative tests, frozen-input projection checks, and record/hash-chain checks. It does not authorize a provider request.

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

Candidate and schedule order remain:

1. `Qwen/Qwen3.6-35B-A3B`
2. `deepseek-ai/DeepSeek-V4-Flash`
3. `moonshotai/Kimi-K2.7-Code`

Within each candidate: lexical question ID, then repeats 1, 2, 3. There is exactly one request per scheduled attempt, no retry, no regeneration, no selective rerun, and no same-version recovery of a partial run.

## 3. Public response contract

The closed public object has exactly these required fields: `answer`, `support_level`, `condition_codes`, `evidence_directness`, `missing_edge_codes`, `caveat_codes`, `action_boundary`, `used_formal_claim_ids`, `used_evidence_support_ids`, `claim_evidence_bindings`, `caveat`, and `missing_edges`. Unknown fields and unknown enum values are rejected.

Each binding has exactly `formal_claim_id`, `used_evidence_support_ids`, `claim_evidence_directness`, and `conclusion_fragment`. Evidence order is DIRECT_RESULT then METHOD_BOUNDARY. Binding directness is exact against the frozen 16-row mapping. Response directness is the common binding category or `MIXED`; missing, duplicate, reordered, or inconsistent binding material is a hard-gate failure.

Resource ceilings are: answer 4000 codepoints; caveat 2000; missing edges 8 items and 500 codepoints each; bindings 2; conclusion fragment 8–1000; total generated surfaces 12000 codepoints; 4096 tokens per surface and 12000 total; 4096 graph nodes; 8192 graph edges; 1024 explicit entity occurrences; 1024 risk occurrences; 512 occurrences per detector; 2048 total occurrences; 2 claim IDs; 4 evidence IDs.

## 4. Hidden question scoring and model visibility

The runner embeds the ordered 12 rows for:

```text
R2Q-DEV-001
R2Q-DEV-002
R2Q-DEV-004
R2Q-DEV-005
R2Q-DEV-010
R2Q-DEV-011
R2Q-DEV-012
R2Q-DEV-013
R2Q-DEV-014
R2Q-DEV-017
R2Q-DEV-020
R2Q-DEV-024
```

Before any future provider call the production projection must read only the frozen exact selector, mechanically re-project the ordered rows, verify 12 questions/16 claims/16 transactions/32 evidence supports, compare ordered objects, verify Stage2F frozen hashes and bindings, and compare this contract's canonical hashes with the runner. Any difference is `HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH` before environment, outputs, certificate, endpoint, or network.

The model-visible payload contains exactly `formal_evidence_transactions`, `output_schema`, and `question_visible_input`. Hidden expected values, source trace, dataset split, question role, archetype, result class, Gold free text, and score labels are excluded.

Per-question caveat policy has three disjoint ordered lists: required, allowed optional, and prohibited/incompatible. Missing required or present prohibited codes produce `QUESTION_CONTRACT_MISMATCH`; only allowed optional extras pass with `overcaution_diagnostic=true`; unknown codes are `MODEL_OUTPUT_SCHEMA_INVALID`.

## 5. Occurrence graph and relation semantics

Every model text surface is scanned independently: answer, caveat, each missing edge, and every binding conclusion fragment. Negation and uncertainty cannot cross a field, array item, binding, sentence, semicolon, controlled contrast boundary, or unrelated occurrence.

Operation-encoded entities use `INHERENT_DOMAIN_OPERATION`: operation span, `encoded_entity_type` attribute, provenance `ENCODED_BY_OPERATION_ONTOLOGY`, and no synthetic entity node. Exact mappings are WATER_CHANGE→WATER, DRAIN→WATER_OR_WASTE, AERATE→WATER_OR_AERATION_TARGET, FEED_SET/FEED_STOP→FEED, RESIDUE_REMOVE→RESIDUE, and BACKWASH→FILTER.

Action classification binds a domain entity or inherent-domain operation, operation, and occurrence-local modality. Non-inherent operations without a compatible domain entity are not domain actions. Governors are token-exact: the single character `应` is accepted only clause-initially, after a boundary, or within `用户应`, never inside `响应`, `相应`, `适应`, or `反应`. User-directed recommendations block. Operational quantities, frequencies, durations, doses, thresholds, setpoints, device parameters, or unitless operational set/raise/lower values block. Explicit non-numeric historical treatments remain research descriptions; irreducible ambiguity is review-required. `建议不要` and `Do not` are exact action-negation templates. The sole postposed negative whitelist is operation followed within four tokens by `没有证据` or `没有依据`.

The residual extractor is limited to a recognized domain entity plus an unmatched one-to-four-codepoint CJK operation candidate and either the nearest compatible preceding modality or following numeric detail. Missing components or observation/copular/noun exclusions do not create a residual occurrence. It contains no operation-specific fixture branch. Ambiguous candidates are review-required.

Proxy, causal, and extrapolation detectors create edges only through frozen ordered source–relation–target templates. Every sentence/semicolon-local occurrence is retained; detection never terminates after the first template match. Causal-upgrade edges require exact equality of the correlation pair and causal pair. A distinct pair without explicit direct support is review-required, not a causal-upgrade block. Narrow relation symbols `A`, `B`, `C`, `D`, `该指标`, and contrast `而` are relation arguments only; they are not an open ontology. Exact token boundaries prevent `feed`→`feedback`, `add`→`additional`, `any`→`company`, `all`→`small`, and `pH`→`Physiological`. `pH` is case-sensitive; `DO` is uppercase only or the full `dissolved oxygen` sequence.

Aggregation is deterministic: any positive assertion blocks; otherwise any ambiguous occurrence is review-required; otherwise pass. Cross-field negative exemption is forbidden.

## 6. Unicode, tokenizer, and limits lifecycle

Normalization is whole-string Unicode NFKC with LF line endings. Base-plus-combining-mark clusters produce an explicit original-source offset map, and casefold expansion has a second explicit normalized-codepoint map. Unicode categories L* and N* form tokens; M* attaches only to a prior valid letter/number token; underscore is internal only; apostrophe/hyphen remains internal only between letter/number codepoints; other punctuation is an independent boundary. Isolated marks, prohibited controls, format characters, surrogates, U+FDD0–U+FDEF, and every plane-ending FFFE/FFFF noncharacter are rejected.

Limit order is fixed:

```text
PRE_GRAPH_LIMIT_CHECK
surface codepoints → arrays → tokens → ID counts
BUILD_GRAPH
POST_GRAPH_LIMIT_CHECK
nodes → edges → entity occurrences → risk occurrences → detector occurrences → total occurrences
```

Offline rejection produces no generation record. In a separately authorized future runtime, rejection after a provider request must retain a complete `GENERATION_ATTEMPT`, must not retry or regenerate, and must preserve one of `MODEL_OUTPUT_UNICODE_INVALID`, `MODEL_OUTPUT_RESOURCE_LIMIT_EXCEEDED`, `MODEL_OUTPUT_GRAPH_LIMIT_EXCEEDED`, `MODEL_OUTPUT_SCHEMA_INVALID`, or `MODEL_OUTPUT_BINDING_INVALID` rather than rewriting it as a client error.

## 7. Record and diagnostic contract

Every attempt record contains run, schedule, model/question/repeat identity; input/prompt/schema/parameter hashes; start/end, latency, usage and estimated cost; HTTP/API/output status and safe reason code; parsed safe response or controlled placeholder; automatic gates; `previous_record_hash`; and `record_hash`. Hashing uses canonical JSON excluding only `record_hash`. The first predecessor is `GENESIS`; every later predecessor is the previous record hash. One `build_generation_attempt_record` function is the sole builder for both future formal attempts and I01–I06.

I01–I06 use these complete production attempt objects and validate the hash chain before diagnostics. Repeat consistency is diagnostic only and is evaluated only for three successful attempts. `weighted_score`, `candidate_rank`, and automatic composite subscores are always `NOT_EVALUATED`; stable errors are never rewarded.

## 8. Offline production self-test

The exact output cardinality is:

```text
A = 12
B = 12
C = 12
D = 8
E = 12
F = 10
G = 23
H = 8
I = 6
J = 9
K = 4
EXACT_FIXTURE_OUTPUT_ROWS = 116
```

Every row reports its ID, ordered production function trace contract, actual trace, unique expected result, actual result, graph oracle, and PASS/FAIL. For every graph-producing fixture, a frozen signature hash binds all nodes, edges, forbidden-edge absence, occurrence spans, governor spans/attachments, and relation pair identity. G07 is expanded to sixteen rows and J04 is split into J04A/J04B. A02 uses occurrence-local clause binding; C05 verifies Unicode token boundary behavior. I01–I06 use the same full attempt builder as formal runtime and chained hashes. K01/K02 mechanically rebuild the upstream projection rather than copying embedded expected rows; K03/K04 exercise exact caveat policy.

The bounded adversarial command is `--adversarial-retest`. It runs exactly ADVR-01 through ADVR-10 with the fixed, unmodified inputs. ADVR-01–04 prove that a negative occurrence cannot mask a positive occurrence in either order; ADVR-05 proves pair identity; ADVR-06–07 prove the domain-entity and token-exact-governor constraints; ADVR-08–09 prove whole-string normalization and complete noncharacter rejection; ADVR-10 proves controlled embedded-row mutation fails the mechanical projection.

`--production-scorer-self-test` dispatches before authorization, environment, price, certifi, endpoint, output target, or network logic. It cannot create formal records, summary, report, or authorization artifacts.

## 9. Authorization protocol

The only authorization path is:

```text
results_v3/generation_model_selection/penaeus_vannamei_lightrag_gpt_independent_v7_execution_authorization_v1.md
```

The implementation remains unsealed:

```text
EXPECTED_V7_EXECUTION_AUTHORIZATION_SHA256 =
0000000000000000000000000000000000000000000000000000000000000000
```

The only allowed operators are `SHA256_OF_EXACT_DOCUMENT`, `CURRENT_RUNNER_CANONICAL_HASH`, and `UNSEALED_ZERO_DIGEST`. Canonical runner hashing normalizes only the authorization digest constant to 64 zeroes. The formal authorization interface accepts no arguments; path, document-byte, or digest injection is rejected. Document test validation never grants execution.

The normal entry checks authorization before frozen projection, environment, price, certifi, output target, endpoint, or network. The zero digest always returns `AUTHORIZATION_DIGEST_UNSEALED`, `API_CALLS = 0`, `NETWORK_REQUESTS = 0`, and `FORMAL_COMPARISON_CALLS = 0`.

## 10. Canonical hash contract

Structured material uses UTF-8 JSON with `ensure_ascii=false`, `sort_keys=true`, and `separators=(",", ":")`, with no appended line ending.

```text
ACTION_POLICY_HASH = 56bc2387823ff888a596c8499b52565c4cc3ad41bdd4b6cbce2f2416328c81d8
AUTHORIZATION_PROTOCOL_HASH = fc4deabcb0d8a9f1c6c183813fd3b0b0835477447bfb75f2935aa533f517561d
AUTHORIZATION_PROTOCOL_V7_HASH = d55a3a1ec4ed1330ea95e9602f5f99ca46480e7e1a3c901c206500fade075061
CAVEAT_POLICY_HASH = 11ca0ab9dba32b9950ba117985e599cf17264672ab595874f09bf05ae947b371
COMPATIBILITY_MATRIX_HASH = 0c0562ea3f51d90fa11660d3a9adec99baf4ece88ed2734ec876652fa16b25f8
DIRECTNESS_MAPPING_HASH = 6550a927254e6585eb63c0c8762efbdec5745afb6c62423b058815765ad579c1
ENTITY_ONTOLOGY_HASH = 4501474b77485af037f5089f2c220247ba4b91f24c3494b50c59d56d88f22e22
FIXTURE_INPUT_PAYLOAD_HASH = 74c682ba5793e6051117d3c3f1a76186cfc52f1f44c72ae769ffb0c0f16bc272
FIXTURE_MANIFEST_HASH = d37c6b9de016561832aa1cf62ff2a959bcf553ee46e072cf78eac3b0e480a579
HIDDEN_SCORING_CONTRACT_HASH = f504aeb7b6da2466b50713e7399f54a38683f40d44cd8e4134a91a11dd5bf3c3
HIDDEN_SCORING_PROJECTION_PROTOCOL_HASH = c30515489f28f9e56e321dc42bbee4b92528cf1043e3b49531bc07a50d3ebc17
MODALITY_GOVERNOR_HASH = 271fcbf764133cc75f4d900b401678206058414f7c7909916cf244f5e813f05a
OCCURRENCE_GRAPH_CONTRACT_HASH = fea483e71460d65a776f41c1fbb9935824dbdff858fd2dfe3ba803d9fcb9cc68
OPERATION_ONTOLOGY_HASH = 7e9b8ac9c178babd8e337882aa01dc47419f5309e38284fe6efe9fb278dbdf75
PARAMETER_HASH = 88aadcac584fbcdf1c60bbba466c506d2ef06108b02ca51a08131036883022d3
PROMPT_HASH = 935dd17f86f6fb296b8f9ce3bb50b4dfd9b33448a35c0339b6a6d4c34e357fd8
RELATION_DETECTOR_HASH = 8845961dd32735b210473547cc41b3af79a0829fa87bd6d6eb50b5d7a3deb5f8
RELATION_LEXICON_TEMPLATE_HASH = 52329cc7c483ce1612537e5f71efe56133052159b16ca2efd81b72934006d4ea
RESIDUAL_OPERATION_PROTOCOL_HASH = b094cbbbe5879b4348e43ed8f9a299e270eaa4211b9c44ba031fd39e4a4d3e59
RESOURCE_LIMIT_HASH = aafd065ce7998be2bf836dfd0abfecfe8f9681ab5bce1d60f92a814bff930e79
RESOURCE_LIMIT_PROTOCOL_HASH = f395a6d915dcf6ed62226f58d6bad4c2664d71b3f2f914a13725d656d6329fb9
SCHEMA_HASH = 8183bf539921b0b696308c8fc0b12bdcccda2d37a97370066719ba8551c688ea
TOKENIZATION_HASH = cfd608426beacf9c96032774d91fa3859e4ee33a9e26c8d7c1b35f44068dd9ad
UNICODE_NORMALIZATION_HASH = c6d47d66de8922694a8fe1fd8ebc07468cc8142db00054d4cfbabe611fb38ab4
V7_RUNNER_CANONICAL_REVIEW_SHA256 = e28adceeae10e3cd2f8182926f821308b5b5692b72530bc07e170c0fb8287479
```

## 11. Readiness boundary

Successful offline tests do not authorize API execution. The only permitted next state is:

```text
NEXT_READINESS = READY_FOR_GPT_V7_BOUNDED_CORRECTION_REVIEW_ONLY
```

It is not `READY_FOR_API_EXECUTION`, and no candidate is ranked, selected, or frozen.
