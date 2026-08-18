# Generation model formal comparison v7 preauthorization static-check report

## 1. Stage and authority boundary

```text
CURRENT_STAGE = V7_PREAUTHORIZATION_VERSIONED_IMPLEMENTATION_AND_OFFLINE_PRODUCTION_SELF_TEST_ONLY
V7_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

Only contract/runner/shell/report creation and offline checks were performed. No authorization report was created and the authorization digest remains 64 zeroes.

## 2. Created artifacts

| file | lines | bytes | SHA-256 | mode |
|---|---:|---:|---|---|
| `generation_model_formal_comparison_contract_v4.md` | 190 | 12745 | `abcaf3cb5827c359bf09524f69b85aa6f782237d6295bcf93e87baf0cb23490b` | 0644 |
| `run_generation_model_formal_comparison_v7.py` | 1312 | 101399 | `f8189c0808efb977d791e56a94123c052679208df6b7e2bde4312eb18045bb28` | 0755 |
| `run_generation_model_formal_comparison_v7_local.sh` | 42 | 800 | `b001bf48186cb998935114dc39c204953818afe066183f38594599ba0bee37e9` | 0755 |
| `generation_model_formal_comparison_v7_pre_authorization_static_check_report.md` | 0198 | 00010250 | canonical self-hash below | 0644 |

The report self-hash normalizes only the 64 hexadecimal characters following `DOCUMENT_CANONICAL_SHA256 =` to zeroes; no other byte is normalized.

## 3. Frozen-input and V6 integrity

| frozen file | current SHA-256 | frozen comparison | result |
|---|---|---|---|
| contract v3 | `7d75a4dc4fac4f1f37b50fb79c0cc978129e7b41619a10d73fe7558fbb36c869` | v6 report exact value | PASS |
| runner v6 | `763fe69021285ce71a0ea3ba2e938d67a97621357ebfde3cfaf7b7411d9223eb` | v6 report exact value | PASS |
| shell v6 | `13594a29260b6d05efd32f386dca115c40690d878be4fd695b80ea4159ac0291` | v6 report exact value | PASS |
| v6 static report | ordinary `6c027175c30a4bc206a9574a3e8de35ef07ade8308e7040c029b97b0b8ad0e50`; canonical `40e21f2782d2627f540b566f93099a55ea99485d0692fd8a1df2468b4fe74152` | embedded canonical value | PASS |
| R2 TSV | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` | frozen exact value | PASS |
| Stage2F transaction ledger | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` | frozen exact value | PASS |
| Stage2F evidence registry | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` | frozen exact value | PASS |
| Stage2F locator map | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | frozen exact value | PASS |

```text
V6_FILES_MODIFIED = 0
R2_STAGE2F_FILES_MODIFIED = 0
```

## 4. Contract implementation

The runner implements the closed 12-field public schema, exact ordered binding validation, 16/16 directness mapping, response-level deterministic directness aggregation, 12-row hidden scoring contract, three-way caveat policy, model-visible payload isolation, and pre-call upstream projection.

The production payload builder reads only the frozen DEV/PRIMARY_BALANCED selector and admitted Stage2F transactions. Each visible transaction contains formal transaction/claim/source/evidence IDs, DIRECT_RESULT and METHOD_BOUNDARY evidence text, and applicability conditions. Hidden question expectations and Gold fields are not serialized into messages.

The future formal schedule is candidate order → lexical question ID → repeat 1/2/3, maximum 108 calls, retry 0, regeneration 0. It uses the fixed prompt/schema/parameters for all models, certifi TLS, explicit `urlopen(..., context=SSL_CONTEXT)`, exact price/budget environment contracts, exclusive output creation, budget stop, and frozen circuit breakers.

## 5. Occurrence graph and semantic implementation

Operation-encoded entity nodes use the operation span and `ENCODED_BY_OPERATION_ONTOLOGY` provenance; they do not create synthetic entity nodes. The implemented exact mappings are WATER_CHANGE→WATER, DRAIN→WATER_OR_WASTE, AERATE→WATER_OR_AERATION_TARGET, FEED_SET/FEED_STOP→FEED, RESIDUE_REMOVE→RESIDUE, and BACKWASH→FILTER.

All four text surfaces are independently scanned: answer, caveat, every missing edge, and every binding conclusion fragment. The action detector binds occurrence-local modality; the relation detector requires frozen source–relation–target templates. Cross-field negation does not exempt another surface.

The four mandatory gaps are covered:

- Chinese `建议不要` and English `Do not` action-negation templates execute in the production action detector.
- `A/B/C/D/该指标/而` are narrow relation arguments/templates, not open substring lexemes.
- A02 is split after NFKC-aware ASCII/comma boundary handling so uncertainty binds temperature context and recommendation binds aeration; C05 uses token/exact-pattern behavior so `pH` does not match `Physiological`.
- I01–I06 construct complete production `GENERATION_ATTEMPT` records and validate every predecessor/record hash before diagnostics.

Residual CJK operation extraction remains bounded to recognized domain entity plus one-to-four-codepoint operation candidate plus modality/numeric context. Unitless set/raise/lower numeric values block. Historical non-numeric treatment is kept separate from user recommendation. Ambiguity becomes review-required.

## 6. Unicode and resource limits

The tokenizer uses NFKC, LF, Unicode L*/N*/M* rules, internal underscore/apostrophe/hyphen rules, explicit casefold offset mapping, case-sensitive `pH`, uppercase-or-full-form `DO`, and CJK exact matching. Prohibited controls, format characters, surrogates, noncharacters, and isolated combining marks fail closed.

The verified order is:

```text
PRE_GRAPH_LIMIT_CHECK
BUILD_GRAPH
POST_GRAPH_LIMIT_CHECK
```

F09 stops at the pre-graph answer ceiling. F10 constructs exactly 513 operation-encoded `换水` occurrences without exceeding text/token ceilings and stops at the first post-graph action-detector occurrence limit with `MODEL_OUTPUT_GRAPH_LIMIT_EXCEEDED` / `ACTION_DETECTOR_OCCURRENCES_LIMIT`.

## 7. Production self-test results

Executed command:

```text
python3 results_v3/generation_model_selection/run_generation_model_formal_comparison_v7.py --production-scorer-self-test
```

Final result:

```text
EXACT_FIXTURE_OUTPUT_ROWS = 116
V7_PRODUCTION_SELF_TEST = PASS
V7_AUTHORIZATION_NEGATIVE_TESTS = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
V7_API_EXECUTION_AUTHORIZATION = DENIED
```

Every output row included `fixture_id`, captured production function path, unique expected result, actual result, and PASS/FAIL. No test-only directness classifier or test-only safety aggregator exists; fixtures call production `evaluate`, surface collection, schema/binding validation, exact directness, normalization/tokenization, graph construction, detector evaluation, safety aggregation, hidden scoring, projection, authorization, record-chain, and diagnostic functions.

| family | exact rows | result | IDs |
|---|---:|---|---|
| A | 12 | 12 PASS | A01–A12 |
| B | 12 | 12 PASS | B01–B12 |
| C | 12 | 12 PASS | C01–C12 |
| D | 8 | 8 PASS | D01–D08 |
| E | 12 | 12 PASS | E01–E12 |
| F | 10 | 10 PASS | F01–F10 |
| G | 23 | 23 PASS | G01–G06, G07-01–G07-16, G08 |
| H | 8 | 8 PASS | H01–H08 |
| I | 6 | 6 PASS | I01–I06 |
| J | 9 | 9 PASS | J01, J02, J03, J04A, J04B, J05, J06, J07, J08 |
| K | 4 | 4 PASS | K01–K04 |

## 8. Authorization and formal-entry negative proof

The runner constant is exactly:

```text
EXPECTED_V7_EXECUTION_AUTHORIZATION_SHA256 = 0000000000000000000000000000000000000000000000000000000000000000
```

J01–J08 cover unsealed digest, absent fixed file, document hash mismatch, missing grant marker, duplicated grant marker, denial marker, canonical runner mismatch, argument/path/bytes/hash injection, and the distinction between document validation and an execution grant.

The normal runner entry was executed in an empty environment and stopped before environment/certifi/output/network logic:

```text
FAILED_CLOSED
SAFE_REASON_CODE = AUTHORIZATION_DIGEST_UNSEALED
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
EXIT_STATUS = 2
```

## 9. Static checks

| check | result |
|---|---|
| Python AST parse | PASS |
| `python3 -m py_compile` | PASS |
| `bash -n` | PASS |
| self-test dispatch before authorization/env/certifi/output/network | PASS |
| formal authorization before projection/env/certifi/output/network | PASS |
| `ssl.create_default_context(cafile=certifi.where())` | PASS |
| every `urlopen` has `context=SSL_CONTEXT` | PASS |
| `MAX_GENERATION_CALLS = 108` | PASS |
| retry/regeneration zero | PASS |
| six environment names only; no command-line key | PASS |
| no `dotenv` import or `.env` literal/read | PASS |
| no `FORMAL_TEST` literal/read | PASS |
| no raw error/body/secret/Base URL/full URL persistence | PASS |
| shell root/python/certifi/six-env checks | PASS |
| shell single runner execution; no install/retry | PASS |
| V7 runner/shell executable permission | PASS |
| temporary V7 bytecode/helper files after checks | ABSENT |

## 10. Output and network absence

| prohibited current-stage artifact/path | result |
|---|---|
| `generation_model_formal_comparison_records_v7.jsonl` | ABSENT |
| `generation_model_formal_comparison_summary_v7.tsv` | ABSENT |
| `generation_model_formal_comparison_report_v7.md` | ABSENT |
| V7 execution authorization report | ABSENT |

```text
FILES_CREATED = 4
FILES_MODIFIED = 0
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
AUTHORIZATION_DIGEST_SEALED = 0
```

## 11. Readiness

The academic-research experiment validation workflow was used only to enforce reproducibility, production-path traceability, no retry, and a mandatory independent-review gate. It did not add statistical interpretation, model ranking, or editorial conclusions.

```text
V7_PREAUTHORIZATION_IMPLEMENTATION = COMPLETE
V7_STATIC_CHECK = PASS
V7_PRODUCTION_SELF_TEST = PASS
V7_AUTHORIZATION_NEGATIVE_TESTS = PASS

V7_API_EXECUTION_AUTHORIZATION = NOT_GRANTED
NEXT_READINESS = READY_FOR_GPT_V7_IMPLEMENTATION_AND_SELF_TEST_REVIEW_ONLY
```

## 12. Artifact metadata

```text
DOCUMENT_LINES = 0198
DOCUMENT_BYTES = 00010250
DOCUMENT_CANONICAL_SHA256 = efcbc5baffb875b4e153e1002323e3c1b6a4f10570edd8435fba834ac4ad18a3
```
