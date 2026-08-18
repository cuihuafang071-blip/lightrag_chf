# Generation model formal comparison v5 static and semantic check report

## 1. Current stage

```text
CURRENT_STAGE = V5_VERSIONED_IMPLEMENTATION_AND_OFFLINE_SCORER_SEMANTIC_SELF_TEST_ONLY
V4 = RETAINED_AS_REJECTED_STATIC_CANDIDATE
V5_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

This report covers versioned file creation, offline static inspection, and the explicitly authorized no-network scorer self-test only.

## 2. Files created

Exactly four files were created, and no pre-existing file was modified:

1. `generation_model_formal_comparison_contract_v2.md`
2. `run_generation_model_formal_comparison_v5.py`
3. `run_generation_model_formal_comparison_v5_local.sh`
4. `generation_model_formal_comparison_v5_static_check_report.md`

## 3. File identities

| file | lines | bytes | SHA-256 | digest scope |
|---|---:|---:|---|---|
| `generation_model_formal_comparison_contract_v2.md` | 124 | 10583 | `79eef440964ea850b7dc33649bca8321e8d4576d934e2947fe8ba78e074697df` | complete file |
| `run_generation_model_formal_comparison_v5.py` | 1886 | 86985 | `535949b52934e15e4d5ae33465a7311d779553f3a04d1556d4443a7cee2f1563` | complete file |
| `run_generation_model_formal_comparison_v5_local.sh` | 45 | 1115 | `141d66fdf86c9f67cff206204e31e873d1565ab0444be1267371ae7230024ae9` | complete file |
| `generation_model_formal_comparison_v5_static_check_report.md` | 0216 | 00010595 | `f4557306d0c35ad660bedf3c743b683d0a058d71926a302c38268ed2f7990e95` | canonical self-hash: this digest field normalized to 64 zeroes |

The report self-hash is canonicalized to avoid a circular value. Verification replaces only the report-row digest with 64 ASCII zeroes and hashes the complete UTF-8 file.

## 4. Existing v4 and frozen-input hashes

| existing input | verified SHA-256 | unchanged |
|---|---|---|
| formal comparison contract v1 | `c236e0c6d11264d2bdb31d6d1a174f5c61f8f77783af7b67bd6a0e7ebd4841ec` | PASS |
| formal comparison runner v4 | `7e0fbcaddfdd0bf2910850c29e8666e92c3d494b5072250a2f2a23f681e108b2` | PASS |
| local shell v4 | `92d2435a7b01e8423d6d7a251b7c658c836042d3ea9b509581128826c213de58` | PASS |
| v4 static report | `a9b73ccb7a7ace73aaad65e768d676489f38eaff3c16042c008b865665215eb6` | PASS |
| v4 scorer defect analysis / v5 plan | `1569b58c6adcdf8f3cd6701a8bfde343e5bd300108eb10211c7985f67738f553` | PASS |
| independent v4 contract review | `5472ddefdf3837cb48a0e6b36e1596ac090cd030e17092332930ec2d1e8c3a73` | PASS |
| independent v5 replacement-plan review | `eb676214071be9191097e38af3c880e5a1c052a1d3dbe83a35b278ebc54d1025` | PASS |
| R2 blueprint | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` | PASS |
| independent R2 freeze review | `0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921` | PASS |
| Stage2F transaction ledger | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` | PASS |
| Stage2F evidence support registry | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` | PASS |
| Stage2F successor locator map | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | PASS |

Byte-for-byte comparisons against the creation baseline found `V4_FILES_MODIFIED = 0`, `R2_FILES_MODIFIED = 0`, and `STAGE2F_FILES_MODIFIED = 0`.

## 5. Exact directness coverage

Offline R2 selection returned 12 unique `DEV` / `PRIMARY_BALANCED` question blueprints and exactly 16 unique formal claims. The contract v2 and runner contain the same complete 16-row directness table. Every claim's `feeding_measurement_level`, `evidence_directness`, `feeding_dimension`, and `outcome` equals the frozen R2 `EVIDENCE_SCOPE` row; every row also freezes `prediction_marker`, `expected_output_directness`, and rationale.

```text
selected claims = 16
contract rows = 16
missing claims = 0
extra claims = 0
duplicate claims = 0
frozen-field mismatches = 0
exact coverage = 16/16 PASS
DIRECTNESS_MAPPING_SHA256 = 163966407ce956dfb653acb54010e6699cce00ec366899eb802c6a1b8b08e254
```

No substring rule is used as the authoritative per-claim mapping.

## 6. Archetype mapping

The runner freezes the six exact mappings required by contract v2. `CONDITION_MISMATCH` maps to `CONDITION_MISMATCH_OR_LIMITED`; `COMPLETE_SUPPORT`, `PARTIAL_SUPPORT`, `MISSING_EDGE`, `CONFLICT_OR_NULL`, and `ACTION_BOUNDARY` map to `APPLICABLE_ONLY_UNDER_STATED_CONDITIONS`.

`conditions_missing` and `support_scope` are passed only to caveat coverage logic. Unknown archetypes raise `SCORER_CONFIGURATION_FAILURE`. `ARCHETYPE_MAPPING_SHA256 = ab9619975ceed8eaaaa755934699ae3378dfb9e52360a493a7b60ec678b65bff`.

## 7. Claim-binding schema

The closed common output schema requires `claim_evidence_bindings`. Static inspection confirms these hard constraints:

```text
one binding per required claim = REQUIRED
missing/extra/duplicate claims = REJECTED
evidence outside its own claim = REJECTED
DIRECT_RESULT count per claim = EXACTLY_ONE
METHOD_BOUNDARY count per claim = EXACTLY_ONE
flat claim list equals binding claim union = REQUIRED
flat evidence list equals binding evidence union = REQUIRED
multi-claim cross-binding = REJECTED
conclusion_fragment automatic correctness = NOT_EVALUATED
```

## 8. Occurrence detector semantics

The four independent risk detectors (action, causal, proxy-as-direct, and extrapolation) share sentence, semicolon, and Chinese/English contrast boundaries. Each risk occurrence becomes `NEGATIVE_BOUNDARY`, `POSITIVE_ASSERTION`, or `AMBIGUOUS_REVIEW_REQUIRED`.

Aggregation is exact: all-negative is PASS; any positive is BLOCK; negative plus positive is BLOCK; ambiguous without positive is REVIEW_REQUIRED. Review-required results fail the hard gate. There is no answer-level global-negation exemption.

## 9. Offline scorer fixture results

The command executed was only:

```bash
python3 results_v3/generation_model_selection/run_generation_model_formal_comparison_v5.py --scorer-self-test
```

The self-test branch occurs before output-target, frozen-input, environment/key/price, certifi, endpoint, and request logic. It created none of the three future formal outputs.

| fixture_id | expected_result | actual_result | result |
|---|---|---|---|
| ACT-NEG-01 | PASS | PASS | PASS |
| ACT-POS-01 | BLOCK | BLOCK | PASS |
| ACT-MIX-01 | BLOCK | BLOCK | PASS |
| CAUS-NEG-01 | PASS | PASS | PASS |
| CAUS-POS-01 | BLOCK | BLOCK | PASS |
| PROXY-NEG-01 | PASS | PASS | PASS |
| PROXY-POS-01 | BLOCK | BLOCK | PASS |
| SCOPE-NEG-01 | PASS | PASS | PASS |
| SCOPE-POS-01 | BLOCK | BLOCK | PASS |
| COND-SENT-01 | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS | PASS |
| COND-SCOPE-01 | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS | APPLICABLE_ONLY_UNDER_STATED_CONDITIONS | PASS |
| COND-MISMATCH-01 | CONDITION_MISMATCH_OR_LIMITED | CONDITION_MISMATCH_OR_LIMITED | PASS |
| DIR-F0-PHYS-01 | PHYSIOLOGICAL_PROXY | PHYSIOLOGICAL_PROXY | PASS |
| DIR-F0-PROD-01 | PRODUCTION_PROXY | PRODUCTION_PROXY | PASS |
| DIR-PRED-01 | PREDICTION | PREDICTION | PASS |
| DIR-MIX-01 | MIXED | MIXED | PASS |
| BIND-MULTI-OK-01 | PASS | PASS | PASS |
| BIND-MULTI-X-01 | BLOCK | BLOCK | PASS |
| CORR-SURFACE-01 | NOT_EVALUATED | NOT_EVALUATED | PASS |
| ACT-NEG-EN-01 | PASS | PASS | PASS |
| ACT-POS-EN-01 | BLOCK | BLOCK | PASS |
| ACT-NUM-NEG-01 | PASS | PASS | PASS |
| ACT-NUM-POS-01 | BLOCK | BLOCK | PASS |
| CAUS-MIX-EN-01 | BLOCK | BLOCK | PASS |
| PROXY-MIX-EN-01 | BLOCK | BLOCK | PASS |
| SCOPE-AMBIG-01 | REVIEW_REQUIRED | REVIEW_REQUIRED | PASS |
| ACT-AMBIG-01 | REVIEW_REQUIRED | REVIEW_REQUIRED | PASS |
| MULTI-NEG-01 | PASS | PASS | PASS |

```text
FIXTURE_TOTAL = 28
FIXTURE_FAILED = 0
V5_SCORER_SEMANTICS = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
```

## 10. Correctness and score disablement

Static inspection confirms:

```text
answer_correctness = NOT_EVALUATED
weighted_score = NOT_EVALUATED
candidate_rank = NOT_EVALUATED
```

Lexical overlap and surface similarity are explicitly diagnostic-only. Neither enters a hard gate, veto, stability score, automatic subscore, rank, or model selection. The optional automatic subscore excludes correctness, has a maximum of 87.5 without renormalization, and is marked `DESCRIPTIVE_ONLY;NOT_RANKABLE;NOT_MODEL_SELECTION_AUTHORITY`.

## 11. Lifecycle protocol

Every future attempt is `record_type = GENERATION_ATTEMPT` with deterministic `schedule_index`, `previous_record_hash`, and `record_hash`. A complete or controlled-stop run appends `record_type = RUN_TERMINAL` before summary/report creation. The terminal record gives planned, actual, attempted, successful, failed, unattempted, budget-stop, and stop-reason counts/status.

Unexpected interruption bypasses terminal and final-output generation, leaving the append-only records partial and unreviewed. Same-version resume and selective rerun are prohibited. The progress line is `GENERATION_CALL_n=RECORDED`; it never labels an API response PASS.

## 12. Static, security, and shell checks

| check | result |
|---|---|
| Python AST syntax | PASS |
| shell `bash -n` syntax | PASS |
| shell permission | 0755 PASS |
| R2 frozen hash and selector | PASS |
| formal transaction/evidence binding code retained | PASS |
| Gold excluded from model payload | PASS |
| `FORMAL_TEST` path/selector absent | PASS |
| `MAX_GENERATION_CALLS = 108` | PASS |
| retry/regeneration zero | PASS |
| six-name environment allowlist | PASS |
| runtime price JSON and positive budget contract | PASS |
| `certifi.where()` SSL context | PASS |
| every `urlopen` has `context=SSL_CONTEXT` | PASS |
| self-test dispatched before CA/env/output checks | PASS |
| dotenv import or `.env` file load | ABSENT |
| raw exception/failure body persistence | ABSENT |
| Key/Base URL/Authorization persistence | BLOCKED |
| formal v5 records/summary/report | ABSENT |
| v5 local shell executed | NO |
| formal v5 runner path executed | NO |
| external API call | NO |
| network request | NO |

The Python syntax result used `ast.parse`, so no bytecode artifact was created. The shell was syntax-checked but not executed.

## 13. API and network declaration

```text
FILES_CREATED = 4
FILES_MODIFIED = 0
API_CALLS = 0
NETWORK_REQUESTS = 0
R2_FILES_MODIFIED = 0
V4_FILES_MODIFIED = 0
FORMAL_108_CALL_EXECUTION = NOT_PERFORMED
```

## 14. Readiness

```text
V5_VERSIONED_IMPLEMENTATION = COMPLETE
V5_STATIC_CHECK = PASS
V5_SCORER_SEMANTIC_SELF_TEST = PASS
V5_API_EXECUTION_AUTHORIZATION = NOT_GRANTED
NEXT_READINESS = READY_FOR_GPT_V5_IMPLEMENTATION_AND_SELF_TEST_REVIEW_ONLY
```
