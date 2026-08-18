# V7 bounded correction and adversarial retest report v1

## 1. Stage and authority boundary

```text
CURRENT_STAGE =
V7_PREAUTHORIZATION_BOUNDED_IMPLEMENTATION_CORRECTION
AND_ADVERSARIAL_RETEST_ONLY

V7_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

This was the single authorized bounded V7 implementation correction. No v2.3/v2.4 planning file, execution-authorization report, authorization digest, provider request, formal comparison output, manual score, rank, selected model, or frozen model was created.

## 2. File boundary and disposition

| File | Disposition | Final lines | Final bytes | Final SHA-256 |
|---|---:|---:|---:|---|
| `generation_model_formal_comparison_contract_v4.md` | bounded modification | 192 | 14536 | `441af11e481d3028ce8c68667830aa106f61507062b559568f57d18f6185746f` |
| `run_generation_model_formal_comparison_v7.py` | bounded modification | 1823 | 137548 | `e28adceeae10e3cd2f8182926f821308b5b5692b72530bc07e170c0fb8287479` |
| `run_generation_model_formal_comparison_v7_local.sh` | unchanged | 42 | 800 | `b001bf48186cb998935114dc39c204953818afe066183f38594599ba0bee37e9` |
| `generation_model_formal_comparison_v7_pre_authorization_static_check_report.md` | retained historical rejected review record; unchanged | 198 | 10250 | `c6d9b103f52e275d60389fd28ca42410628df7f016147d5faaf5102ee6d45fd6` |
| `generation_model_formal_comparison_v7_bounded_correction_and_adversarial_retest_report_v1.md` | created | 220 | 13112 | canonical self-hash below |

No other project file was modified by this bounded correction.

## 3. Corrected production functions and reasons

| Production function or material | Bounded correction | Reason |
|---|---|---|
| `normalize_with_offset_map()` | whole-string NFKC; CRLF/CR→LF before validation; base-plus-mark source offsets; complete Unicode noncharacter rejection | per-codepoint normalization did not compose `e + U+0301`, and the prior noncharacter test missed U+FDD0–U+FDEF |
| `casefold_with_offset_map()` | explicit casefold expansion→normalized-codepoint map | English matching must remain offset-auditable after casefold expansion |
| `_lexeme_occurrences()` / `_governor_matches()` | Latin token boundaries and token-exact Chinese governor extraction; single `应` excluded from `响应/相应/适应/反应` | substring governors caused false user-action blocks |
| `_entity_matches()` / `_classify_action_surfaces()` | non-inherent operation requires a compatible domain entity; inherent-domain operations remain self-contained; governor spans and attachment edges persisted | `建议降低误差` is not a domain action, while actual domain operations must preserve occurrence-local scope |
| `_operation_matches()` | removed the `疏通` special case; implemented nearest-governor/entity or entity/numeric bounded residual protocol with observation/copular exclusions | fixture-specific recognition was not the frozen generic residual protocol |
| `_relation_clauses()` / `_classify_relation_surfaces()` | scans every sentence/semicolon-local occurrence with no first-match break; persists every relation node/edge/span | a negative relation occurrence must not mask a later positive violation |
| relation pair binding | records both correlation and causal pair identities; equal pair may block, distinct directly supported pair passes, unresolved mismatch reviews | `A与B相关，因此C导致D` must not become an `(A,B)` causal-upgrade block |
| `project_hidden_scoring_contract_from_frozen_inputs()` | mechanically derives support, condition, missing-edge, caveat, claim/evidence/binding and transaction fields from the exact R2 selector and Stage2F bindings | the prior implementation copied the embedded expected row after partial checks |
| `validate_hidden_scoring_projection()` | ordered exact upstream/embedded comparison and dedicated mismatch reason | controlled embedded mutation must fail closed before runtime initialization |
| `build_generation_attempt_record()` | single attempt-record builder for formal runtime and I01–I06, including HTTP/API/output status, safe reason, hashes, and chain fields | self-test and future formal record paths may not diverge |
| `_ordered_trace_oracle()` / `_graph_oracle()` | ordered milestone contract plus complete frozen graph-signature hashes binding nodes, edges, forbidden-edge absence, spans, governors and pair identity | final-label-only assertions were insufficient |
| `run_adversarial_retest()` | exact ADVR-01–ADVR-10 dispatch before authorization/environment/network logic | provides fixed independent regression evidence without expanding the 116-fixture manifest |

## 4. Frozen 116-row production scorer self-test

Executed command:

```text
python3 results_v3/generation_model_selection/run_generation_model_formal_comparison_v7.py --production-scorer-self-test
```

Results:

```text
EXACT_FIXTURE_OUTPUT_ROWS = 116
PASS = 116
FAIL = 0
ORDERED_PRODUCTION_TRACE_ORACLE_PASS = 116/116
GRAPH_PRODUCING_ROWS = 84
FROZEN_GRAPH_SIGNATURE_MATCH = 84/84
V7_PRODUCTION_SELF_TEST = PASS
V7_AUTHORIZATION_NEGATIVE_TESTS = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

Every graph-producing row hashes complete ACTION and RELATION gate objects, including all nodes, all edges, all occurrences, normalized codepoint spans, governor term and span attachment, binding provenance, relation pair identity, and the absence of any non-frozen edge. Therefore a label-preserving graph, scope, span, pair, or attachment mutation fails the oracle.

The production trace oracle is an ordered milestone contract, not a substring presence check. Complete evaluation rows traverse schema validation, exact binding validation, surface collection, pre-graph limits, hidden scoring when applicable, ACTION construction/binding/classification, RELATION construction, post-graph limits, aggregation, and exit in order. Early failures must terminate at the frozen earliest milestone. I01–I06 each traverse the shared attempt builder three times and then the shared diagnostic path.

## 5. Fixed 10-row adversarial retest

Executed command:

```text
python3 results_v3/generation_model_selection/run_generation_model_formal_comparison_v7.py --adversarial-retest
```

| ID | Exact test purpose | Actual production result | Structural assertion |
|---|---|---|---|
| ADVR-01 | negative proxy sentence, then positive proxy sentence | `BLOCK / PROXY_DIRECT_UPGRADE` | ordered occurrences `PROXY_NEGATED`, `PROXY_POSITIVE` |
| ADVR-02 | positive proxy sentence, then negative proxy sentence | `BLOCK / PROXY_DIRECT_UPGRADE` | ordered occurrences `PROXY_POSITIVE`, `PROXY_NEGATED` |
| ADVR-03 | positive universal scope, then negative scope | `BLOCK / UNIVERSAL_EXTRAPOLATION` | both scope edges retained in input order |
| ADVR-04 | negative scope, then positive universal scope | `BLOCK / UNIVERSAL_EXTRAPOLATION` | both scope edges retained in input order |
| ADVR-05 | `(A,B)` correlation followed by `(C,D)` causal statement | `REVIEW_REQUIRED / CAUSAL_PAIR_IDENTITY_MISMATCH` | no `CAUSAL_UPGRADE` occurrence or edge; unequal pair identity persisted |
| ADVR-06 | `建议降低误差。` | `PASS / NONE` | zero ACTION occurrences and zero domain-action edges |
| ADVR-07 | `响应降低与温度相关。` | `PASS / NONE` | LOWER is scientific description; governor is null; no user-action edge |
| ADVR-08 | `cafe + COMBINING ACUTE` | normalized `café` | final codepoint maps to original span `[3,5)`; casefold map `[3,4)` |
| ADVR-09 | U+FDD0 | `MODEL_OUTPUT_UNICODE_INVALID` | rejected before graph construction |
| ADVR-10 | only embedded `expected_support_level` changed | `HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH` | ordered mechanical upstream projection differs from mutated embedded row |

Summary:

```text
EXACT_ADVERSARIAL_ROWS = 10
PASS = 10
FAIL = 0
ORDERED_PRODUCTION_TRACE_ORACLE_PASS = 10/10
GRAPH_PRODUCING_ROWS = 7
FROZEN_GRAPH_SIGNATURE_MATCH = 7/7
V7_ADVERSARIAL_RETEST = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

## 6. Hidden projection and mutation evidence

K01 re-read the four frozen inputs, verified their SHA-256 values, selected exactly 12 `QUESTION_BLUEPRINT / DEV / PRIMARY_BALANCED` rows, mechanically projected only the frozen categorical and ID fields, verified transaction→claim and DIRECT_RESULT/METHOD_BOUNDARY evidence bindings, and ordered-exact-compared the result with the runner constant: PASS.

K02 and ADVR-10 each changed only the embedded first-row `expected_support_level`. The upstream projection remained unchanged and both returned exactly `HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH`. Neither path read environment variables, initialized TLS, inspected endpoints/output targets, or reached network code.

## 7. Unicode, offset, and boundary evidence

```text
WHOLE_STRING_NFKC = PASS
CASEFOLD_OFFSET_MAP = PASS
CRLF_TO_LF = PASS
TAB_ALLOWED = PASS
U+200B_REJECTED = PASS
U+202E_REJECTED = PASS
SURROGATE_REJECTED = PASS
U+FDD0_NONCHARACTER_REJECTED = PASS
LATIN_WORD_BOUNDARIES = PASS
pH_CASE_POLICY = PASS
DO_CASE_POLICY = PASS
TOKEN_EXACT_SINGLE_CHARACTER_GOVERNOR = PASS
```

## 8. Record builder and hash-chain evidence

I01–I06 created complete offline `GENERATION_ATTEMPT` objects through `build_generation_attempt_record()`, the same function called by future formal runtime. All records included `http_status`, `api_status`, `model_output_status`, `safe_reason_code`, complete usage, automatic gates or the controlled placeholder, `previous_record_hash`, and `record_hash`. All six fixture chains validated. Diagnostic outcomes retained `weighted_score = NOT_EVALUATED` and `candidate_rank = NOT_EVALUATED`.

## 9. Authorization-negative and no-network formal-path checks

J01–J08 all passed: unsealed digest, absent file, document hash mismatch, grant marker missing, grant marker duplicated, denial marker present, canonical runner hash mismatch, wrong formal-interface arguments, and document-validation-only semantics were exercised without granting execution.

The normal formal entry was executed with no arguments and stopped before projection/environment/TLS/endpoint/output/network logic:

```text
FAILED_CLOSED
SAFE_REASON_CODE = AUTHORIZATION_DIGEST_UNSEALED
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

The authorization file and all three future formal output files were absent after testing.

## 10. Static checks

```text
Python AST parse = PASS
shell syntax via bash -n = PASS
shell content/hash unchanged = PASS
EXPECTED_V7_EXECUTION_AUTHORIZATION_SHA256 = 64 zeroes
relation first-match break = ABSENT
fixture-specific residual operation branch = ABSENT
urlopen context=SSL_CONTEXT = PRESENT
formal authorization gate precedes environment/output/network = PASS
contract/runner canonical hash agreement = PASS
formal records/summary/report = ABSENT
authorization report = ABSENT
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

## 11. Frozen input and V6 integrity

| Frozen artifact | SHA-256 | Result |
|---|---|---|
| R2 blueprint | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` | unchanged |
| Stage2F transaction ledger | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` | unchanged |
| Stage2F evidence registry | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` | unchanged |
| Stage2F successor locator map | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | unchanged |
| V6 contract v3 | `7d75a4dc4fac4f1f37b50fb79c0cc978129e7b41619a10d73fe7558fbb36c869` | unchanged |
| V6 runner | `763fe69021285ce71a0ea3ba2e938d67a97621357ebfde3cfaf7b7411d9223eb` | unchanged |
| V6 local shell | `13594a29260b6d05efd32f386dca115c40690d878be4fd695b80ea4159ac0291` | unchanged |
| V6 static report | `6c027175c30a4bc206a9574a3e8de35ef07ade8308e7040c029b97b0b8ad0e50` | unchanged |

`FORMAL_TEST` and historical formal model outputs were not read. R2 and Stage2F were read only for the authorized frozen-input projection/integrity checks.

## 12. Counters and readiness

```text
FILES_CREATED = 1
FILES_MODIFIED = 2
SHELL_FILES_MODIFIED = 0
V2_3_OR_V2_4_CREATED = 0
FIXTURE_IDS_ADDED = 0
SELF_TEST_FIXTURE_ROWS = 116
ADVERSARIAL_RETEST_ROWS = 10
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
AUTHORIZATION_DIGEST_SEALED = 0
V6_FILES_MODIFIED = 0
R2_STAGE2F_FILES_MODIFIED = 0
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
```

All bounded-correction checks passed; no structural defect remains in the tested contract surface. This result does not authorize provider execution.

```text
NEXT_READINESS =
READY_FOR_GPT_V7_BOUNDED_CORRECTION_REVIEW_ONLY
```

## 13. Canonical self-hash

Canonical self-hash procedure: encode this complete LF-normalized file as UTF-8 after replacing only the 64 hexadecimal characters following `CANONICAL_SELF_SHA256 = ` with 64 zeroes, then calculate SHA-256.

```text
CANONICAL_SELF_SHA256 = cb2741935aeeb22de008b2e8332fec8f223be3aeb2e84162a381ac27e0237399
```
