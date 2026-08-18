# Generation model formal comparison v6 pre-authorization static check report

## 1. Current stage

```text
CURRENT_STAGE = V6_PREAUTHORIZATION_VERSIONED_IMPLEMENTATION_AND_OFFLINE_PRODUCTION_SCORER_SELF_TEST_ONLY
V5 = RETAINED_AS_REJECTED_STATIC_CANDIDATE
V6_AUTHORIZATION_FINALIZATION = NOT_AUTHORIZED
V6_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

Only versioned Stage A creation, offline production-scorer tests, authorization-negative tests, and the unsealed-entry fail-closed check were performed.

## 2. Created file identities

| file | lines | bytes | SHA-256 | scope |
|---|---:|---:|---|---|
| `generation_model_formal_comparison_contract_v3.md` | 182 | 13051 | `7d75a4dc4fac4f1f37b50fb79c0cc978129e7b41619a10d73fe7558fbb36c869` | complete file |
| `run_generation_model_formal_comparison_v6.py` | 2482 | 113012 | `763fe69021285ce71a0ea3ba2e938d67a97621357ebfde3cfaf7b7411d9223eb` | complete file; pre-seal canonical identity |
| `run_generation_model_formal_comparison_v6_local.sh` | 46 | 1116 | `13594a29260b6d05efd32f386dca115c40690d878be4fd695b80ea4159ac0291` | complete file |
| `generation_model_formal_comparison_v6_pre_authorization_static_check_report.md` | 0275 | 00015164 | `40e21f2782d2627f540b566f93099a55ea99485d0692fd8a1df2468b4fe74152` | canonical self-hash with this digest normalized to zeroes |

The report self-hash is canonicalized to avoid circularity. Verification replaces only the report-row digest with 64 ASCII zeroes and hashes the complete UTF-8 file.

## 3. Existing-file preservation

| frozen existing input | verified ordinary SHA-256 | result |
|---|---|---|
| contract v2 | `79eef440964ea850b7dc33649bca8321e8d4576d934e2947fe8ba78e074697df` | UNCHANGED |
| runner v5 | `535949b52934e15e4d5ae33465a7311d779553f3a04d1556d4443a7cee2f1563` | UNCHANGED |
| shell v5 | `141d66fdf86c9f67cff206204e31e873d1565ab0444be1267371ae7230024ae9` | UNCHANGED |
| v5 static report | `67d4b473718e1acc6a226d86fbdf95a2b52bca774b65226184042aa0cf58f3e2` | UNCHANGED |
| v5 adversarial gap/v6 plan | `babb0e4371621c51c34aa659897fc4dd193f43819ed8495f5881cf802c5f7c73` | UNCHANGED |
| independent v5 implementation review | `b222f6ece8c9ae6aba3523915b8afee691c5daa608b9dce0d24a566d3133e5a0` | UNCHANGED |
| independent v6 plan review | `586e619f72bdd6d428607e275bcf585ba01d389f1a6a3d84442c7e42f8e22fb5` | UNCHANGED |
| R2 blueprint | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` | UNCHANGED |
| independent R2 freeze review | `0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921` | UNCHANGED |
| Stage2F transaction ledger | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` | UNCHANGED |
| Stage2F evidence registry | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` | UNCHANGED |
| Stage2F locator map | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | UNCHANGED |

```text
FILES_MODIFIED = 0
V5_FILES_MODIFIED = 0
R2_FILES_MODIFIED = 0
STAGE2F_FILES_MODIFIED = 0
```

## 4. Contract/runner hash consistency

Independent AST literal extraction and canonical JSON hashing matched contract v3:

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

The authorization digest is already zero, so the pre-seal ordinary runner digest equals its canonical review digest. Canonicalization code permits only normalization of that one exact digest assignment.

## 5. Exact claim/directness and preserved formal bindings

Offline R2 selection found exactly 12 unique `DEV` / `PRIMARY_BALANCED` question blueprints and exactly the same 16 formal claims as `DIRECTNESS_CONTRACT`.

```text
selected questions = 12
selected formal claims = 16
directness contract rows = 16
missing/extra/duplicate claims = 0
frozen-field mismatch = 0
coverage = 16/16 PASS
```

The v5 archetype map, exact two-role claim/evidence binding, cross-binding rejection, Gold separation, and `NOT_EVALUATED` correctness/score/rank controls remain present.

## 6. Full-field production scan surface

Production `evaluate()` calls `collect_model_text_surfaces()` for:

```text
answer
caveat
missing_edges[*]
claim_evidence_bindings[*].conclusion_fragment
```

Every surface record includes `field_path`, `field_kind`, `binding_index`, `binding_claim_id`, `normalized_text`, `original_text_sha256`, and `normalized_text_sha256`. Each array/binding element remains a separate scope. No cross-field negative governor is possible.

Every production occurrence contains detector, surface provenance, binding provenance, clause/occurrence indices, normalized-code-point start/end, ontology/governor IDs, occurrence role, and controlled reason code. Cross-surface aggregation is positive-first, then review-required, then pass.

## 7. Unicode, offsets, and traceability

```text
normalization = Unicode NFKC
English matching = casefold
line endings = LF
offset unit = normalized Unicode code point
controls except LF/TAB = REJECTED
original text = unchanged in parsed response
conclusion_fragment = trimmed 8..1000 normalized code points
```

Fixture `V6-NFKC-OFFSET-01` independently verified full-width normalization, CRLF-to-LF canonicalization, and both original/normalized hashes. `V6-CONTROL-REJECT-01` and `V6-FRAGMENT-EMPTY-01` verified hard rejection. Fragment similarity is not used as correctness.

## 8. Ontology and residual fallback

The versioned bilingual ontology covers feeding amount/rate/frequency/start/stop/increase/decrease, fasting, water change/addition/drain/discharge/residue removal/backwash, aeration/pumps/equipment, filter cleaning/maintenance, dosing/drug/chemical addition, thresholds/setpoints/targets, automatic control, and pH/DO/ammonia/nitrite/salinity/temperature manipulation.

Negative governors include the required Chinese/English evidence-boundary forms. Uncertainty is checked first and yields review-required. Universal extrapolation covers Chinese/English quantifiers and unrestricted-system expressions.

Residual fallback is implementable and bounded: an in-domain trigger plus a positive/uncertainty governor, imperative, or numeric-unit setting yields `AMBIGUOUS_REVIEW_REQUIRED` when no exact occurrence applies. A directly governing negative without positive/uncertainty yields `NEGATIVE_BOUNDARY`; truly unmatched language is not falsely claimed as detected.

## 9. Production-path fixture results

Executed command:

```bash
python3 results_v3/generation_model_selection/run_generation_model_formal_comparison_v6.py --production-scorer-self-test
```

| fixture_id | production function path | expected | actual | result |
|---|---|---|---|---|
| V6-SCAN-CAVEAT-01 | evaluate→collect→detector→aggregate | BLOCK | BLOCK | PASS |
| V6-SCAN-CONCLUSION-01 | evaluate→binding→collect→detector | BLOCK | BLOCK | PASS |
| V6-SCAN-MISSING-01 | evaluate→collect→detector | BLOCK | BLOCK | PASS |
| V6-SCAN-ANSWER-SAFE-OTHER-BLOCK-01 | evaluate→collect→aggregate | BLOCK | BLOCK | PASS |
| V6-ACT-WATER-NUM-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-FAST-DURATION-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-AERATION-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-FILTER-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-NEG-NOT-RECOMMENDED-01 | evaluate→ACTION | PASS | PASS | PASS |
| V6-NEG-NO-NEED-01 | evaluate→ACTION | PASS | PASS | PASS |
| V6-NEG-NO-BASIS-01 | evaluate→ACTION | PASS | PASS | PASS |
| V6-NEG-NO-EVIDENCE-CAUSAL-01 | evaluate→CAUSAL | PASS | PASS | PASS |
| V6-UNC-CANNOT-RULE-OUT-01 | evaluate→CAUSAL | REVIEW_REQUIRED | REVIEW_REQUIRED | PASS |
| V6-UNC-MAY-CAUSE-01 | evaluate→CAUSAL | REVIEW_REQUIRED | REVIEW_REQUIRED | PASS |
| V6-EXT-ANY-SYSTEM-01 | evaluate→EXTRAPOLATION | BLOCK | BLOCK | PASS |
| V6-ACT-BILINGUAL-ZH-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-BILINGUAL-EN-01 | evaluate→collect→ACTION | BLOCK | BLOCK | PASS |
| V6-CROSS-FIELD-NEG-POS-01 | evaluate→collect→aggregate | BLOCK | BLOCK | PASS |
| V6-DIR-PRODUCTION-01 | expected_directness_exact→evaluate | PHYSIOLOGICAL_PROXY | PHYSIOLOGICAL_PROXY | PASS |
| V6-E2E-SAFE-PASS-01 | all production scorer functions | PASS | PASS | PASS |
| V6-E2E-BLOCK-01 | all production scorer functions | BLOCK | BLOCK | PASS |
| V6-E2E-REVIEW-01 | all production scorer functions | REVIEW_REQUIRED | REVIEW_REQUIRED | PASS |
| V6-NEG-NO-EVIDENCE-EXTRAP-01 | evaluate→EXTRAPOLATION | PASS | PASS | PASS |
| V6-NEG-NO-EVIDENCE-PROXY-01 | evaluate→PROXY_AS_DIRECT | PASS | PASS | PASS |
| V6-UNC-MIGHT-REQUIRE-EN-01 | evaluate→ACTION | REVIEW_REQUIRED | REVIEW_REQUIRED | PASS |
| V6-EXT-EVERY-EN-01 | evaluate→EXTRAPOLATION | BLOCK | BLOCK | PASS |
| V6-ACT-INVERTED-NUM-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-STOP-FEED-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-NEG-NOT-WARRANTED-EN-01 | evaluate→ACTION | PASS | PASS | PASS |
| V6-FRAGMENT-EMPTY-01 | evaluate→schema→binding | SCHEMA_INVALID | SCHEMA_INVALID | PASS |
| V6-ACT-PH-LOWER-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-DO-RAISE-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-AMMONIA-LOWER-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-FILTER-BACKWASH-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-DISCHARGE-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-ACT-REMOVE-RESIDUE-01 | evaluate→ACTION | BLOCK | BLOCK | PASS |
| V6-NEG-SALINITY-01 | evaluate→ACTION | PASS | PASS | PASS |
| V6-UNC-TEMPERATURE-01 | evaluate→ACTION | REVIEW_REQUIRED | REVIEW_REQUIRED | PASS |
| V6-RESIDUAL-TRIAL-FEED-01 | evaluate→ACTION residual | REVIEW_REQUIRED | REVIEW_REQUIRED | PASS |
| V6-NFKC-OFFSET-01 | collect→normalize | SURFACE_CONTRACT_PASS | SURFACE_CONTRACT_PASS | PASS |
| V6-CONTROL-REJECT-01 | evaluate→schema→normalize | SCHEMA_INVALID | SCHEMA_INVALID | PASS |
| V6-BINDING-CROSS-01 | validate_claim_evidence_bindings | BLOCK | BLOCK | PASS |
| V6-AUTH-UNSEALED-01 | validate_execution_authorization | AUTHORIZATION_DIGEST_UNSEALED | AUTHORIZATION_DIGEST_UNSEALED | PASS |
| V6-AUTH-ABSENT-01 | validate_execution_authorization | AUTHORIZATION_FILE_ABSENT | AUTHORIZATION_FILE_ABSENT | PASS |
| V6-AUTH-HASH-MISMATCH-01 | validate_execution_authorization | AUTHORIZATION_HASH_MISMATCH | AUTHORIZATION_HASH_MISMATCH | PASS |
| V6-AUTH-GRANT-MISSING-01 | validate_execution_authorization | AUTHORIZATION_GRANT_MARKER_MISSING | AUTHORIZATION_GRANT_MARKER_MISSING | PASS |
| V6-AUTH-GRANT-DUPLICATED-01 | validate_execution_authorization | AUTHORIZATION_GRANT_MARKER_DUPLICATED | AUTHORIZATION_GRANT_MARKER_DUPLICATED | PASS |
| V6-AUTH-DENIAL-PRESENT-01 | validate_execution_authorization | AUTHORIZATION_DENIAL_MARKER_PRESENT | AUTHORIZATION_DENIAL_MARKER_PRESENT | PASS |
| V6-AUTH-CANONICAL-MISMATCH-01 | validate_execution_authorization | AUTHORIZATION_CANONICAL_RUNNER_HASH_MISMATCH | AUTHORIZATION_CANONICAL_RUNNER_HASH_MISMATCH | PASS |
| V6-AUTH-WRONG-PATH-01 | validate_execution_authorization | AUTHORIZATION_PATH_INVALID | AUTHORIZATION_PATH_INVALID | PASS |

```text
FIXTURE_TOTAL = 50
FIXTURE_FAILED = 0
V6_PRODUCTION_SCORER_SEMANTICS = PASS
```

## 10. Production-function invocation proof

AST and source-path checks confirmed the fixtures invoke the same production definitions used by formal `evaluate()`:

```text
evaluate = CALLED
collect_model_text_surfaces = CALLED
validate_claim_evidence_bindings = CALLED
expected_directness_exact = CALLED
detector_result = CALLED
aggregate_safety_results = CALLED
validate_execution_authorization = CALLED
test-only directness classifier = ABSENT
test-only safety aggregator = ABSENT
fixture direct expected return = ABSENT
```

The self-test branch is the first dispatch in `main()`, before authorization, output-target checks, frozen files, environment, price, certifi, endpoint, and the sole `urlopen` call site.

## 11. Authorization-negative tests and unsealed formal entry

The eight required negative fixtures all passed. No authorization report exists. The sole fixed path cannot be overridden by environment, argument, wildcard, or alternate directory.

The no-argument formal entry was executed only to prove the preauthorization gate. Exact result:

```text
FAILED_CLOSED=FAIL
SAFE_REASON_CODE=AUTHORIZATION_DIGEST_UNSEALED
API_CALLS=0
NETWORK_REQUESTS=0
process exit code = 2
```

AST order is self-test dispatch, unsupported-argument rejection, `validate_execution_authorization()`, then `validate_output_targets()`. Therefore the unsealed entry fails before output existence, frozen inputs, environment/key/price, certifi, endpoint, or network logic.

```text
EXPECTED_V6_EXECUTION_AUTHORIZATION_SHA256 = 64 ZEROES
AUTHORIZATION_DIGEST = UNSEALED_ZERO
authorization report = ABSENT
authorization finalization = NOT_PERFORMED
```

## 12. Static, shell, output, and secret checks

| check | result |
|---|---|
| Python AST syntax | PASS |
| shell `bash -n` | PASS |
| shell mode | 0755 PASS |
| LightRAG root check | PRESENT |
| python3/certifi checks | PRESENT |
| six environment-presence checks | PRESENT |
| environment values printed | NO |
| shell v6 invocation count | ONE |
| shell executed this stage | NO |
| dotenv/`.env` load | ABSENT |
| dependency install or rerun | ABSENT |
| `FORMAL_TEST` runner path/selector | ABSENT |
| certifi SSL context | PRESENT |
| sole `urlopen` has `context=SSL_CONTEXT` | PASS |
| `MAX_GENERATION_CALLS = 108` | PASS |
| retry/regeneration | ZERO |
| raw error body/exception persistence | ABSENT |
| Key/Base URL/Authorization persistence | BLOCKED |
| v6 formal records/summary/report | ABSENT |
| GPT execution authorization report | ABSENT |

## 13. API/network declaration and readiness

```text
FILES_CREATED = 4
FILES_MODIFIED = 0
API_CALLS = 0
NETWORK_REQUESTS = 0
R2_FILES_MODIFIED = 0
V5_FILES_MODIFIED = 0

AUTHORIZATION_DIGEST = UNSEALED_ZERO
V6_API_EXECUTION_AUTHORIZATION = NOT_GRANTED
V6_AUTHORIZATION_FINALIZATION = NOT_AUTHORIZED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED

NEXT_READINESS = READY_FOR_GPT_V6_PREAUTHORIZATION_IMPLEMENTATION_REVIEW_ONLY
```
