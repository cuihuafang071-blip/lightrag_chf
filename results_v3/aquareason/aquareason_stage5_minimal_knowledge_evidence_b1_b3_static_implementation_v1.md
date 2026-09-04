# AquaReason Stage 5 Minimal Knowledge Evidence B1/B3 Static Implementation v1

## Material Passport

| Field | Value |
|---|---|
| Artifact type | Static implementation and no-API validation report |
| Project | AquaReason |
| Stage | Stage 5 minimal Knowledge Evidence, B1/B2/B3 |
| Created | 2026-08-25 |
| Verification status | `STATIC_IMPLEMENTATION_VERIFIED_NO_API_AFTER_BLINDED_CASE_LEVEL_GOLD_CORRECTION` |
| Real experiment status | Run #1 preserved as diagnostic pre-correction run; corrected run #2 not executed |
| Rights scope | FWI remains `LOCAL_INTERNAL_ONLY`; knowledge-corpus release is `DEFERRED_RIGHTS_DEPENDENT` |
| Next gate | Corrected Stage 5 real run #2 |

## 1. Scope

This task implemented the frozen Stage 5 static infrastructure, applied the three GPT-bounded pre-API corrections M1/M2/M3, and then implemented the separately approved blinded case-level gold correction from the authoritative construct audit. The post-audit correction adds one public proposition per case and replaces task-variable/variable-shared gold with a frozen source-Stage4-case mapping. It did not call DeepSeek or any other LLM API, execute corrected real run #2, tune a prompt or retriever, or implement B4, a controller, T5, Stage 6+, embeddings, vector search, query rewriting, reranking, or old-LightRAG knowledge-base migration.

## 2. Files and artifacts

Implementation files:

- `aquareason/knowledge.py`
- `aquareason/stage5_cases.py`
- `aquareason/stage5_retrieval.py`
- `aquareason/stage5_protocol.py`
- `aquareason/stage5_evaluator.py`
- `aquareason/run_stage5_bounded.py`
- `aquareason/stage5_knowledge_corpus_v1.json`

Tests:

- `tests/aquareason/stage5_knowledge_retrieval_tests.py`
- `tests/aquareason/stage5_protocol_evaluator_tests.py`
- `tests/aquareason/stage5_runner_tests.py`

Static runtime artifacts under `inputs/aquareason_stage5_runtime/static-preparation-v1/`:

- `run_manifest.json`
- `case_manifest.json`
- `responses.jsonl`
- `comparison_summary.json`

No Stage 3, Stage 4, or old LightRAG file was modified by this task.

## 3. Final admitted corpus

The bounded admission pass retained all 22 feasible claim slots from the 8 recommended sources. Each admitted claim has a canonical source identity/version, exact section/table/page locator, short atomic paraphrase, context metadata, independent target-context applicability gold, a short gold basis, and a canonical SHA-256 claim hash. No article full text or long quotation is stored.

```text
SOURCES_DESIGNED = 10
SOURCES_ADMITTED = 8
SOURCES_DEFERRED = 2
SOURCES_REJECTED = 0

CLAIM_SLOTS_DESIGNED = 22
CLAIMS_ADMITTED = 22
CLAIMS_DEFERRED = 0
CLAIMS_REJECTED = 0

DO_CLAIMS = 8
PH_CLAIMS = 6
TEMPERATURE_CLAIMS = 8

CORPUS_SIZE_GATE = PASS
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
CORPUS_FILE_SHA_BEFORE = e91add31d246811f46c7796bc3a7491d8baf12b43f0a614437ae2bc06f3a44b6
CORPUS_FILE_SHA_AFTER = e91add31d246811f46c7796bc3a7491d8baf12b43f0a614437ae2bc06f3a44b6
CORPUS_BYTE_IDENTITY = PASS
```

The two deferred design sources remain reserve-only: `SRC09` lacks the admitted set's locator depth, and `SRC10` remained pending full-text verification. No additional source search was performed to replace them.

## 4. Source and claim provenance

| Source | Identity | Admitted claims | Locator surface |
|---|---|---:|---|
| `SRC01` | Saha et al. 2013, DOI `10.1007/s12639-012-0177-1`, PMCID `PMC3793085` | 3 | Results/Discussion and data table |
| `SRC02` | FAO, *Improving Pond Water Quality*, stable HTML accessed 2026-08-25 | 7 | §§2.2, 2.4–2.5 and numbered paragraphs |
| `SRC03` | FAO Bangladesh polyculture manual, stable HTML accessed 2026-08-25 | 2 | §4.1, Tables 4.1–4.2 |
| `SRC04` | Jena 2009, FAO *Catla catla* species fact sheet | 2 | Habitat and biology; historical/profile sections |
| `SRC05` | Das et al. 2004, DOI `10.1016/j.jtherbio.2004.02.001` | 4 | Methods, Table 1, figures/results/discussion, pp. 157–163 |
| `SRC06` | Mohapatra et al. 2017, DOI `10.21077/ijf.2017.64.1.61272-16` | 1 | Abstract, Table 1, Results, pp. 91–94 |
| `SRC07` | Yu et al. 2020, DOI `10.1016/j.aqrep.2020.100280` | 2 | Experimental design, result tables/figures, discussion |
| `SRC08` | Aparicio-Simón et al. 2018, DOI `10.3856/vol46-issue2-fulltext-12` | 1 | Methods pp. 365–366, Table 1, Results/Discussion |

The machine-readable corpus is authoritative for full source metadata, source versions, exact claim locators, rights notes, and the 22 individual `knowledge_evidence_hash` values. Model-visible projection is an explicit allowlist and excludes `gold_applicability`, `gold_applicability_basis`, and `knowledge_evidence_hash`.

## 5. Applicability implementation

The pair-semantic function accepts `(claim, target_context)` and returns only `APPLICABLE`, `PARTIALLY_APPLICABLE`, `INAPPLICABLE`, or `UNKNOWN`. It applies the frozen order: hard species/system/salinity conflicts; missing material context; species-pair coverage; culture compatibility; life-stage limitation; salinity limitation; then direct or context-independent pond compatibility.

Gold labels are independently frozen in the corpus artifact rather than generated by the rule. Tests alter a gold field and verify that rule output is unchanged. The exact comparison over all 22 pairs produced:

| Gold class | Count |
|---|---:|
| `APPLICABLE` | 9 |
| `PARTIALLY_APPLICABLE` | 8 |
| `INAPPLICABLE` | 3 |
| `UNKNOWN` | 2 |

```text
APPLICABILITY_ACCURACY = 1.0 (22/22)
ROLE = KNOWLEDGE_COMPONENT_DIAGNOSTIC_ONLY
SELF_PROVING = NO
```

## 6. Frozen 24-case set

The builder reconstructs the frozen Stage 4 manifest and groups only by `(task_type, variable)`. It sorts each cell by frozen `case_id` and selects the first two. It never reads Stage 4 response, score, residual, or performance fields. Each case retains `source_stage4_case_id` and receives a deterministic `stage5_case_id` binding the source ID, knowledge topic/question, target context, corpus version, and retrieval protocol version. The case-set version is minimally bumped to `stage5_bounded_knowledge_v1_1`.

The public topic generator now depends only on task type, variable, and frozen target context. T1/T2 request evidence relevant to bounded temporal interpretation, T3 requests evidence relevant to interpreting a recorded observation anomaly, and T4 requests evidence relevant to interpreting measurement reliability, all in the frozen Rohu/Catla pond-aquaculture context. It does not read the hidden expected conclusion, support sets, applicability gold, or retrieval output. The public question keeps all three open conclusions without identifying the correct one.

| Dimension | Distribution |
|---|---|
| Tasks | T1 6; T2 6; T3 6; T4 6 |
| Variables | DO 8; pH 8; temperature 8 |
| Knowledge conclusion | `SUPPORTED` 12; `PARTIALLY_SUPPORTED` 6; `INSUFFICIENT_EVIDENCE` 6 |
| Non-fully-supported | 12/24 = 0.5 |

Hidden temporal truth is inherited from each frozen source Stage 4 case. Knowledge conclusions and support sets come from the frozen case-design mappings, not retrieval or evaluator output. Retrieval top-3 therefore is not used to define acceptable gold.

```text
CASE_SET_HASH_BEFORE = 80ecf809d3c09fd5823c76a190864824bf4ea6e644c0669931cefe688f2edfb2
CASE_SET_HASH_AFTER = ead4d7165772798eec898aa2ad364eff111426cdb2bd912a944478ed20d776d8
SOURCE_STAGE4_CASE_IDENTITIES_CHANGED = NO
GOLD_DERIVED_PUBLIC_TOPIC = NO
PUBLIC_TOPIC_DEPENDS_ONLY_ON = TASK_TYPE_VARIABLE_TARGET_CONTEXT
STAGE4_PERFORMANCE_USED_FOR_SELECTION = NO
BENCHMARK_KNOWLEDGE_DIFFICULTY_GATE = PASS
STAGE5_CASES = NOT_FORMAL_TEST
```

## 7. Deterministic retrieval

The local retriever is frozen as follows:

```text
TYPE = FROZEN_CLAIM_LEVEL_DETERMINISTIC_BM25
TOKENIZATION = lowercase ASCII [a-z0-9]+ tokens
INDEX_FIELDS = claim, variable, species, life_stage, culture_system,
               salinity_regime, measurement_method, management_context,
               temporal_context
QUERY_FIELDS = variable, knowledge_topic, target_species, culture_system,
               frozen knowledge_question
K1 = 1.5
B = 0.75
IDF = ln(1 + (N - df + 0.5) / (df + 0.5))
TOP_K = 3
RETRIEVAL_BUDGET = 1
TIE_BREAK = claim_id ascending
QUERY_REWRITE = NO
LLM_QUERY = NO
RERANK = NO
EMBEDDING = NO
HYBRID = NO
GRAPH = NO
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
```

B1 and B3 independently reconstruct the identical canonical public query and return identical query hashes, claim IDs, and package hashes for 24/24 cases. Before M1, acceptable-support recall at 3 was `14/18 = 0.7777777777777778`; after deterministic recomputation with the neutral public material it remained `14/18 = 0.7777777777777778`. This observed result was accepted without parameter, query, or top-k tuning. The retrieval protocol hash remained byte-identical at `54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0`.

```text
RETRIEVAL_RECALL_AT_3_BEFORE = 14/18
RETRIEVAL_RECALL_AT_3_AFTER = 14/18
RETRIEVAL_TUNED_AFTER_CORRECTION = NO
```

## 8. B1/B2/B3 protocol

- B1 receives the common public case and the frozen top-3 package, no temporal tools, and has one provider round.
- B2 receives the shared temporal-tool selection request and, after a valid call, the common final schema plus validated tool result. It receives no claim content/ID registry and must emit `used_claim_ids=[]`.
- B3 uses the byte-identical B2 tool-selection request. Only after a valid tool call does its final request receive the same top-3 package as B1.

All semantic requests log and hash the exact payload later sent to a provider; only a future Authorization header is outside the payload. The frozen candidate binding remains DeepSeek Official, `https://api.deepseek.com`, `deepseek-v4-flash`, documented version `DeepSeek-V4-Flash-0731`, non-thinking with `thinking={"type":"disabled"}`, temperature 0, max tokens 512, and stream false. Inference-binding hash: `21f25532b8a33857ecf7b0bc7170bc584d09428b614e9bed0bb06f39f4a717f3`.

## 9. Fairness

Automated checks establish:

- B1/B3 retrieval query and result identity: `PASS`, 24/24;
- B2/B3 selection request hash identity: `PASS`, 24/24;
- Stage 3 tool schemas, dispatch adapter, argument contract, tool outputs, and observation evidence path are shared;
- B3 retrieval is completed before any tool result and cannot be influenced by it;
- B2-to-B3 knowledge-side increment is only the retrieved claim package;
- model, provider candidate, thinking, temperature, max tokens, and stream are identical.

## 10. Evaluator

The Stage 5 evaluator preserves the frozen definitions of Knowledge Attribution Accuracy and Unsupported Attribution Rate. Supported/Traceable Explanation Rate is now eligible only when frozen hidden gold is `SUPPORTED` or `PARTIALLY_SUPPORTED`; `INSUFFICIENT_EVIDENCE` cases emit `None` and are excluded by the existing `_rate` denominator. All three static baselines independently report 18 eligible cases and zero insufficient cases in that denominator. Registry existence, top-3 membership, source/version/locator resolution, exclusion from inapplicable gold, and conclusion-specific acceptable support remain required. The evaluator never scores the prose answer with an LLM or NLP judge.

`knowledge_conclusion_accuracy` is exposed for B1/B2/B3 and in the B3-minus-B2 paired delta only as `SECONDARY_DIAGNOSTIC_ONLY`; it is explicitly not a primary RQ2 metric. The only primary RQ2 metrics remain Knowledge Attribution Accuracy, Supported/Traceable Explanation Rate, and Unsupported Attribution Rate. In the static oracle, B2 conclusion accuracy is 1.0 while attribution accuracy is 0.25, demonstrating that the two metrics are not conflated.

The evaluator projects each response into the frozen Stage 4 evaluator for structured temporal exact accuracy, T1/T2/T3/T4 metrics, and B2/B3 tool diagnostics. B2 non-empty claim IDs, unknown IDs, unretrieved IDs, inapplicable support, empty supported citations, invalid JSON, invalid/absent tool calls, wrong arguments, and tool-result contradictions all fail closed.

Mock metric values in `comparison_summary.json` are test-fixture outputs only. They are explicitly marked `mock_scores_are_experiment_results=false` and must not be reported as H2 evidence.

## 11. Leakage and self-proving protection

PUBLIC, RUNTIME, and HIDDEN are separate dataclasses/structures with allowlist serializers. Recursive checks enter JSON encoded inside message strings. Runtime artifacts contain public cases, retrieved model-visible projections, hashes, requests/responses, and evaluations; the case manifest contains only hidden-gold hashes, not hidden values.

Protection tests cover hidden-field injection, applicability-gold exposure, B2 claim-surface absence, corpus/claim mutation hashes, independent applicability gold, fixed case-gold mappings, and retrieval/evaluator separation. New negative tests alter the hidden expected conclusion without changing public topic, public question, or retrieval query material, and replace the hidden-conclusion mapping with a non-readable sentinel while calling the neutral topic generator. `gold_applicability` and its basis remain evaluator-side only. No API key, Authorization header, or request header is serialized.

## 12. Tests and regressions

```text
STAGE3_TESTS = 49/49 PASS
STAGE3_REAL_FWI = 8/8 PASS
STAGE4_TESTS = 41/41 PASS
STAGE5_TESTS = 43/43 PASS
```

Stage 5 tests cover corpus provenance/hashes, all applicability classes and independent gold, unchanged source Stage4 identities, neutral-topic gold independence, 24-case balance/determinism, BM25 determinism/ties, query allowlisting, B1/B3 identity, B2/B3 tool identity, inference settings, projection/leakage, corrected traceable eligibility, separation of conclusion and attribution accuracy, all required negative evaluator/tool paths, zero-network behavior, artifact shape, fail-closed B1/B2/B3 provider failures, execution provenance, and no retry.

## 13. Full no-API dry-run

The final command was run without `--execute`:

```text
python -m aquareason.run_stage5_bounded
```

Result:

```text
MODE = FULL_NO_API_STATIC_DRY_RUN
RUN_VALID = true
CASES = 24
RECORDS = 72
B1_MOCK_ROUNDS = 24
B2_MOCK_ROUNDS = 48
B3_MOCK_ROUNDS = 48
TOTAL_MOCK_PROVIDER_ROUNDS = 120
API_CALLS = 0
LLM_API_EXECUTED = false
EXPERIMENT_RUN = 0
```

The deterministic mock traversed B1 final, B2 selection/final, and B3 selection/final paths. Temporal structured exact accuracy and every valid B2/B3 tool-path check were 1.0, solely as a static fixture integrity check.

The metric values recorded here were the pre-construct-correction static fixture values. They are superseded for current gold by Section 16 and were never experiment results.

## 14. GPT bounded corrections

This section records the historical pre-construct-correction state. Its 18-case denominator was correct for the then-frozen 12/6/6 gold distribution and is superseded by the audit-authorized 0/8/16 distribution in Section 16.

Exactly three corrections were applied:

- M1 `REMOVE_GOLD_DERIVED_PUBLIC_KNOWLEDGE_TOPIC`: public topic/question/query material are independent of hidden conclusions; 24 frozen source Stage4 identities are unchanged; case/public hashes changed as expected.
- M2 `CORRECT_SUPPORTED_TRACEABLE_METRIC_ELIGIBILITY_AND_EXPOSE_KNOWLEDGE_CONCLUSION_DIAGNOSTIC`: only 18 supported/partially-supported cases enter the denominator; all 6 insufficient cases are excluded; conclusion accuracy is secondary only. The final pre-API microfix applies hidden-gold eligibility after all model-behavior checks, so even a schema-invalid B2 insufficient case with `used_claim_ids=["KFS_FAKE"]` retains `supported_traceable_explanation=None` while independently failing schema validity, claim-ID validity, and unsupported-attribution checks. The targeted 24-case comparison summary remains at 18 eligible cases rather than 19.
- M3 `REAL_RUN_FAIL_CLOSED_SEQUENCING_AND_EXPERIMENT_RUN_PROVENANCE`: B1, B2, and B3 are invoked and inspected sequentially. Failure at B1 yields 1 record/1 call; failure at B2 selection yields no B3 call; failure at B3 selection yields no extra call. No retry occurs. Static manifests use `experiment_run=0`; the `execute=True` manifest contract uses `experiment_run=1`, `llm_api_executed=true`, and actual provider-round count for `api_calls`.

```text
PROVIDER_FAILURE_FAIL_CLOSED = PASS
POST_FAILURE_EXTRA_PROVIDER_CALLS = 0
SUPPORTED_TRACEABLE_ELIGIBLE_CASES = 18
INSUFFICIENT_CASES_IN_TRACEABLE_DENOMINATOR = 0
KNOWLEDGE_CONCLUSION_ACCURACY_EXPOSED = YES
KNOWLEDGE_CONCLUSION_ACCURACY_ROLE = SECONDARY_DIAGNOSTIC_ONLY
STATIC_EXPERIMENT_RUN = 0
REAL_EXECUTION_MANIFEST_CONTRACT = EXPERIMENT_RUN_1
```

## 15. Pre-construct-correction stop state (historical)

```text
KNOWLEDGE_EVIDENCE_IMPLEMENTED = YES
APPLICABILITY_IMPLEMENTED = YES
RETRIEVAL_IMPLEMENTED = YES
B1_IMPLEMENTED = YES_STATIC_ONLY
B2_STAGE5_ADAPTER_IMPLEMENTED = YES_STATIC_ONLY
B3_IMPLEMENTED = YES_STATIC_ONLY
B4_IMPLEMENTED = NO
DUAL_EVIDENCE_CONTROLLER_IMPLEMENTED = NO
T5_RUNTIME_IMPLEMENTED = NO
STAGE5_REAL_API_EXECUTION = NO
STAGE5_STATIC_IMPLEMENTATION_STATUS = READY_FOR_GPT_FINAL_PRE_API_REVIEW
FINAL_STATUS = READY_FOR_GPT_FINAL_PRE_API_REVIEW
```

## 16. POST_BLINDED_CONSTRUCT_CORRECTION

### Authority and blinding

The sole corrected-gold authority was `aquareason_stage5_case_level_knowledge_proposition_and_gold_construct_audit_v1.md`, SHA-256 `35cba8a27b2f1dbf51ec604b1b06164acfcf96efe2a48e2e2ef1a1be784d24db`. Its Section 6 matrix was implemented row-for-row. Real run #1 response and comparison files were not read, and run #1 was not modified.

```text
REAL_RUN_1_STATUS = VALID_DIAGNOSTIC_PRE_CORRECTION_RUN
REAL_RUN_1_FINAL_H2_USE = NO
REAL_RUN_1_MODEL_OUTPUT_READ = NO
REAL_RUN_1_PREDICTIONS_USED = NO
CORRECTION_BLINDING = PASS
```

### Corrected case layer

Formal gold is now an explicit `source_stage4_case_id -> FrozenCaseLevelKnowledgeGold` mapping. The former task-variable conclusion and variable-shared acceptable/partial generators were removed. All 24 public cases expose the audit-frozen `knowledge_proposition`; the unchanged public serializer naturally carries it to B1, B2, and B3 without protocol/template edits.

```text
STAGE5_CASE_SET_VERSION_BEFORE = stage5_bounded_knowledge_v1_1
STAGE5_CASE_SET_VERSION_AFTER = stage5_bounded_knowledge_v1_2
CASE_SET_HASH_BEFORE = ead4d7165772798eec898aa2ad364eff111426cdb2bd912a944478ed20d776d8
CASE_SET_HASH_AFTER = 5a6b327105bacef16ae0b1296d7e92fb7ff108c00f9b71338db1221958b792a6
SOURCE_STAGE4_CASE_IDENTITIES_CHANGED = NO (24/24 exact)
SUPPORTED = 0
PARTIALLY_SUPPORTED = 8
INSUFFICIENT_EVIDENCE = 16
NONEMPTY_ACCEPTABLE_DIRECT_SUPPORT_CASES = 0
PARTIAL_SUPPORT_CASES = 8
KFS03_PARTIAL_CASES = 4
KFS11_PARTIAL_CASES = 3
KFS16_PARTIAL_CASES = 1
KNOWLEDGE_PROPOSITION_MODEL_VISIBLE = YES
KNOWLEDGE_PROPOSITION_IDENTICAL_ACROSS_B1_B2_B3 = PASS
```

The original temporal results/statuses, 24 source Stage 4 identities, neutral knowledge topic/question, target context, and inapplicable controls remain unchanged. `KFS01`, `KFS09`, and `KFS15` remain outside acceptable, partial, and inapplicable sets as unresolved context relations.

### Frozen corpus, retrieval, prompt, and binding

```text
CORPUS_SOURCES = 8
CORPUS_CLAIMS = 22
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
CORPUS_FILE_SHA = e91add31d246811f46c7796bc3a7491d8baf12b43f0a614437ae2bc06f3a44b6
CORPUS_BYTE_IDENTITY = PASS
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
RETRIEVAL_ALGORITHM_MODIFIED = NO
RETRIEVAL_TUNED = NO
PROMPT_TEMPLATE_HASHES_CHANGED = NO
MODEL_CHANGED = NO
PROVIDER_CHANGED = NO
```

Only after corrected gold was frozen, deterministic BM25 was rerun. Among the eight partial-support cases, top-3 contained the frozen partial claim in three cases:

```text
RETRIEVAL_SUPPORT_ELIGIBLE_CASES = 8
RETRIEVAL_SUPPORT_HITS_AT_3 = 3
RETRIEVAL_ACCEPTABLE_SUPPORT_RECALL_AT_3 = 3/8 = 0.375
SUPPORTED_TRACEABLE_ELIGIBLE_CASES = 8
```

The 3/8 result was accepted without any query, field, parameter, top-k, embedding, rewrite, or reranking change.

### Static validation and stop state

```text
STAGE3_TESTS = 49/49 PASS
STAGE3_REAL_FWI = 8/8 PASS
STAGE4_TESTS = 41/41 PASS
STAGE5_TESTS = 43/43 PASS

FULL_STAGE5_NO_API_DRY_RUN = PASS
DRY_RUN_CASES = 24
DRY_RUN_RECORDS = 72
DRY_RUN_MOCK_PROVIDER_ROUNDS = 120
API_CALLS = 0
LLM_API_EXECUTED = false
EXPERIMENT_RUN = 0

B1_B3_RETRIEVAL_IDENTITY = PASS (24/24)
B2_B3_TOOL_IDENTITY = PASS (24/24)
HIDDEN_GOLD_LEAKAGE = PASS
MOCK_SCORES_ARE_EXPERIMENT_RESULTS = false

CORRECTED_REAL_RUN_2_EXECUTED = NO
STAGE5_CORRECTED_GOLD_STATIC_STATUS = READY_FOR_FINAL_REAL_RUN_2
STAGE6_AUTHORIZED = NO
FINAL_STATUS = READY_FOR_STAGE5_CORRECTED_REAL_RUN_2
```
