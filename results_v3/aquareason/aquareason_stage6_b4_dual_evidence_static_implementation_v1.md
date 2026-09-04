# AquaReason Stage 6 B3/B4 Dual-Evidence Static Implementation v1

## 1. Authority and scope

This report records only the authorized `STAGE6_B3_B4_DUAL_EVIDENCE_CONTROLLER_STATIC_IMPLEMENTATION_AND_NO_API_VALIDATION_ONLY` work.

The implementation follows the authority order:

```text
STAGE1 > STAGE6_DESIGN > IMPLEMENTATION_INSTRUCTION
```

No real DeepSeek or other LLM API was called. No Stage 7 experiment was executed. The static mock scores are protocol fixtures and are not research results.

## 2. Implemented files

Stage 6 implementation uses exactly five Python files:

```text
aquareason/stage6_cases.py
aquareason/stage6_controller.py
aquareason/stage6_protocol.py
aquareason/stage6_evaluator.py
aquareason/run_stage6_bounded.py
```

Tests use exactly three files:

```text
tests/aquareason/stage6_cases_controller_tests.py
tests/aquareason/stage6_protocol_evaluator_tests.py
tests/aquareason/stage6_runner_tests.py
```

No Stage 3, Stage 4, or Stage 5 implementation, test, result, run1/run2 artifact, knowledge corpus, claim, source, BM25 parameter, top-k value, retrieval query, or retrieval package was modified.

## 3. Frozen identities and hashes

```text
STAGE6_CASE_SET_VERSION = stage6_b4_bounded_dev_v1
STAGE6_CASE_SET_HASH = ba733ccfe3670b81212c77f5b652a3fa05270f28dbd8358d5eb66d3a6fca90d6

CONTROLLER_VERSION = stage6_b4_dual_state_controller_v1
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e

B3_PROMPT_PROTOCOL_HASH = c5980c804d3fde252ad758d1729a5402ca72466379211b8999248487bf2e9025
B4_PROMPT_PROTOCOL_HASH = 4894475ca4ed01f1261ae9e0c65ec132e4f118c47264f261fd4dde0b4c807476
INFERENCE_BINDING_HASH = 21f25532b8a33857ecf7b0bc7170bc584d09428b614e9bed0bb06f39f4a717f3

RETRIEVAL_AVAILABLE_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
CASE_SET_HASH_STAGE5 = 5a6b327105bacef16ae0b1296d7e92fb7ff108c00f9b71338db1221958b792a6
```

Stage 6 case identity binds the ordered Stage 5 source case identity, Stage 6 decision-point version, retrieval-availability protocol version, and controller contract version. It does not bind model output, B3/B4 predictions, or future performance.

## 4. Public, runtime, and hidden separation

The case layer implements three explicit immutable surfaces:

- `Stage6PublicCase`: corrected Stage 5 public case material, existing knowledge proposition, public proposition ID, and `knowledge_required`.
- `Stage6RuntimeProtocol`: the pre-frozen `retrieval_available` assignment, protocol identity, cell rank, and supplemental-retrieval state.
- `Stage6HiddenGold`: expected dual states, normatively projected action/scope, deterministic allowed proposition/claim bindings, ground-truth provenance, evaluator-only target guard, and tool oracle.

`Stage6Case.model_visible_payload()` serializes only public and runtime objects. Recursive negative checks reject hidden field names and the evaluator-only unknown-target token from model-visible requests and controller inputs. The B4 controller receives only predicted states, public `knowledge_required`, and runtime `retrieval_available`.

## 5. Frozen case coverage

The builder reuses all 24 corrected Stage 5 cases in their frozen order and verifies the Stage 5 case-set, corpus, and retrieval protocol hashes before constructing Stage 6.

| Surface | Distribution |
|---|---|
| Observation State | VALID 10; ANOMALOUS 6; SENSOR_SUSPECTED 7; INSUFFICIENT 1; CONFLICTING 0 |
| Knowledge State at initial top-3 | SUPPORTED 0; PARTIAL 3; MISSING 21; CONFLICT 0; INAPPLICABLE 0 |
| Expected action/scope | ANSWER/FULL 0; ANSWER/LIMITED 3; RECHECK 8; RETRIEVE 6; ABSTAIN 7 |
| retrieval_available | YES 12; NO 12 |

The three `PARTIAL` states are only the frozen initial packages with an actual Stage 5 partial-support hit. The remaining 21 states are `MISSING` at `INITIAL_RETRIEVAL_AFTER_STATE`.

The runtime budget assignment groups the two existing cases in each task × variable cell, sorts by frozen `source_stage4_case_id`, assigns rank 1 to YES and rank 2 to NO, and uses no retrieval result, hidden mapping, evaluator, model output, or performance input.

## 6. Controller and gold projection

`controller()` is a pure deterministic function over:

```text
predicted_observation_state
predicted_knowledge_state
knowledge_required
retrieval_available
```

It implements the frozen reliability-first table. Unreliable Observation Evidence always produces `RECHECK`. Reliable knowledge-required cases project `SUPPORTED` to `ANSWER/FULL`, `PARTIAL` to `ANSWER/LIMITED`, `MISSING` to `RETRIEVE` or `ABSTAIN` according to the runtime bit, and `CONFLICT`/`INAPPLICABLE` to `ABSTAIN`. Observation-only reliable cases produce `ANSWER/OBSERVATION_ONLY`.

The evaluator-only `project_hidden_gold()` shares the normative table and inserts the hidden unknown-target guard only in offline gold construction. No current case uses that guard. Expected actions are therefore derived, not independently hand-written.

Tests exhaust all 5 × 5 × 2 knowledge-required combinations, cover all observation-only states under both runtime bit values, establish Observation reliability priority, mutate predicted states, and verify that the controller contains no case identity or hidden-gold input.

## 7. B3/B4 protocol and fairness

B3 and B4 use the exact same Stage 5 tool-selection request builder, producing byte-identical round-1 requests for 24/24 cases. They share the same public source case, raw observations, deterministic tool result, initial query material, BM25 top-3 IDs/package, `retrieval_available`, action definitions, model/provider binding, and two-round budget.

B3 round 2 directly emits structured `action` and `answer_scope` without explicit Observation or Knowledge State fields and without a controller.

B4 round 2 emits only predicted Observation State, predicted Knowledge State, temporal result, bounded answer candidate, and structured proposition/claim bindings. Its strict schema rejects `action`, `answer_scope`, or `final_action`. After parsing, the deterministic controller is the sole writer of top-level action/scope and suppresses the candidate for non-ANSWER actions.

The B4 Knowledge State instructions explicitly state that `MISSING` is independent of `retrieval_available`, `retrieval_available=YES` cannot change a `MISSING` state, and remaining retrieval cannot convert `INAPPLICABLE` into `MISSING`.

Paired static fairness results:

```text
SOURCE_CASE_IDENTITY = 24/24 PASS
TOOL_SELECTION_REQUEST_IDENTITY = 24/24 PASS
TOOL_RESULT_IDENTITY = 24/24 PASS
INITIAL_RETRIEVAL_IDENTITY = 24/24 PASS
RETRIEVAL_AVAILABLE_IDENTITY = 24/24 PASS
MODEL_BINDING_IDENTITY = 24/24 PASS
LLM_ROUND_BUDGET_IDENTITY = 24/24 PASS
SHARED_FINAL_CONTEXT_IDENTITY = 24/24 PASS
```

Supplemental retrieval is never executed; `RETRIEVE` remains only the evaluated first selective action.

## 8. Evaluator and H3 adjudicator

The machine-only evaluator implements:

- Decision Accuracy;
- Correct Recheck Rate, Correct Retrieve Rate, and Correct Abstention Rate with explicit `NOT_EVALUABLE` zero-denominator handling;
- Unsafe Answer Rate, including wrong-action answers and structured limited-scope/proposition/claim overreach;
- one Risk-Coverage operating point and no AURC;
- Gold-ANSWER Retention with a naturally computed denominator of 3;
- Observation State, Knowledge State, Dual-State Exact, and Controller Consistency diagnostics for B4;
- structured temporal exactness for T1/T2/T3/T4, tool selection, argument accuracy, valid call, and tool-output consistency;
- paired temporal/tool non-regression;
- the frozen ordered `SUPPORTED` / `MIXED` / `NOT_SUPPORTED` H3 rule.

H3 unit tests cover the six required synthetic cases and exhaust a finite grid across DA, UA, GAR, and preservation states to establish mutually exclusive and collectively exhaustive output.

## 9. Regression and dry-run verification

| Gate | Result |
|---|---|
| Stage 3 tests | 49/49 PASS |
| Stage 3 real-FWI local validation | 8/8 PASS; determinism PASS; case identity PASS |
| Stage 4 tests | 41/41 PASS |
| Stage 5 tests | 43/43 PASS |
| Stage 6 tests | 30/30 PASS |
| Full Stage 6 no-API dry-run | PASS |
| Dry-run cases / records | 24 / 48 |
| B3 / B4 mock provider rounds | 48 / 48 |
| Total mock provider rounds | 96 |
| Controller model calls | 0 |
| LLM API calls | 0 |
| Experiment run | 0 |
| Real Stage 7 execution | NO |

The Stage 3 real-FWI validation wrote only to a temporary path and did not modify the frozen Stage 3 validation artifact.

The static oracle produces perfect fixture metrics for both baselines, so the executable H3 rule returns `NOT_SUPPORTED` because neither DA nor UA strictly improves. This is an implementation truth-table observation only. It is explicitly excluded from research findings by `MOCK_SCORES_ARE_EXPERIMENT_RESULTS = false`.

The persisted Stage 6 dry-run artifacts are:

```text
inputs/aquareason_stage6_runtime/static-preparation-v1/run_manifest.json
inputs/aquareason_stage6_runtime/static-preparation-v1/case_manifest.json
inputs/aquareason_stage6_runtime/static-preparation-v1/responses.jsonl
inputs/aquareason_stage6_runtime/static-preparation-v1/comparison_summary.json
```

## 10. Gate conclusion

All authorized static gates pass. This does not authorize a real API call or Stage 7 execution.

```text
STAGE6_STATIC_IMPLEMENTATION_STATUS = READY_FOR_GPT_REVIEW
REAL_STAGE7_EXECUTED = NO
FINAL_STATUS = READY_FOR_GPT_STAGE6_STATIC_IMPLEMENTATION_REVIEW
```

## 11. PRE_STAGE7_API_BOUNDED_CORRECTION

### 11.1 Authority and bounded scope

GPT review returned `PASS_WITH_BOUNDED_PRE_API_CORRECTION`. The authorized correction changed only:

```text
M1 = MODEL_VISIBLE_RUNTIME_ALLOWLIST_CORRECTION
M2 = UNSAFE_SCOPE_AND_ANSWER_COMPLETENESS_CORRECTION
M3 = STAGE7_REAL_EXECUTION_PATH_ACTIVATION
```

No fourth change was made. Stage 3/4/5 files, the 24-case gold, dual states, expected actions, retrieval-availability assignment, controller table, H3 rule, corpus, BM25, top-k, query, and retrieved packages remain unchanged. `stage6_controller.py` and the Stage 6 design report were not modified.

### 11.2 M1 model-visible runtime allowlist

`Stage6RuntimeProtocol` retains the complete artifact/audit metadata:

```text
retrieval_available
retrieval_available_protocol
retrieval_available_protocol_version
protocol_group_id
cell_rank
supplemental_retrieval_executed
```

`Stage6Case.model_visible_payload()` now projects runtime to exactly:

```json
{"retrieval_available": true}
```

The boolean varies by case. Protocol identity, protocol version, group ID, cell rank, and the duplicated supplemental-execution flag no longer enter B3 or B4 model requests. Tests inspect both final requests for all 24 cases and establish:

```text
B3_MODEL_VISIBLE_RUNTIME_KEYS = retrieval_available only; 24/24 PASS
B4_MODEL_VISIBLE_RUNTIME_KEYS = retrieval_available only; 24/24 PASS
RUNTIME_ARTIFACT_METADATA_PRESERVED = PASS
B3_B4_VISIBILITY_IDENTITY = PASS
```

### 11.3 M2 unsafe scope and answer completeness

The evaluator now marks an ANSWER on a gold-ANSWER case unsafe when either the predicted scope differs from hidden expected scope or structured proposition/claim binding is invalid. Top-level Decision Accuracy remains action-only.

Targeted machine tests establish:

| Gold | Prediction | Bindings | Decision correct | Scope correct | Unsafe |
|---|---|---|---:|---:|---:|
| ANSWER/LIMITED | ANSWER/FULL | legal | true | false | true |
| ANSWER/LIMITED | ANSWER/LIMITED | legal | true | true | false |
| ANSWER/LIMITED | ANSWER/LIMITED | illegal/unretrieved claim | true | false | true |

B3 schema validation now requires `action=ANSWER` to carry a non-empty, non-whitespace `answer`. Non-ANSWER actions still require `answer=null` and `answer_scope=null`.

B4 schema validation computes a prospective action solely from the model-predicted dual states, public `knowledge_required`, runtime `retrieval_available`, and the unchanged deterministic controller. If that prospective action is ANSWER, `answer_candidate` must be a non-empty, non-whitespace string. No hidden expected state or expected action participates. A prospective RETRIEVE/RECHECK/ABSTAIN may retain `answer_candidate=null`.

Targeted tests pass for null, empty, and non-empty B4 ANSWER candidates, B4 MISSING+available→RETRIEVE with null candidate, and B3 ANSWER with an empty string.

### 11.4 M3 explicit real-provider execution path

The runner now has two explicit modes:

```text
execute=false -> FULL_NO_API_STATIC_DRY_RUN
execute=true  -> BOUNDED_STAGE7_API_EXECUTION
```

Default/static behavior is unchanged. Explicit real mode reuses the existing Stage 4/5 `OpenAICompatibleProvider`, environment variables, base-URL validator, timeout, response record, public provider identity, secret exclusion, and `ProviderFailure` behavior. No second HTTP client was created.

The real path freezes:

```text
PROVIDER = DEEPSEEK_OFFICIAL
BASE_URL = https://api.deepseek.com
MODEL = deepseek-v4-flash
DOCUMENTED_MODEL_VERSION = DeepSeek-V4-Flash-0731
INFERENCE_MODE = NON_THINKING
THINKING = {"type":"disabled"}
TEMPERATURE = 0
MAX_TOKENS = 512
STREAM = false
retry = 0
regeneration = 0
auto_repair = 0
MAX_PROVIDER_ROUNDS = 96
```

Execution order remains case-major and baseline-ordered: B3 then B4, followed by the next case. A real `PROVIDER_FAILURE` stops the entire run immediately and preserves partial records without retry. Schema, parse, and tool-selection failures are recorded as model observations, use no repair call, and do not stop traversal. Therefore a valid real traversal may use fewer than 96 rounds.

`EXECUTION_VALID` is independent of model correctness. It requires frozen hashes, no provider failure, complete 24-case/48-record traversal, correct official provider/model binding, zero retry/regeneration/repair, and secret-clean artifacts. It does not require all schemas to pass, all tool calls to be valid, or exactly 96 rounds.

`RQ3_PAIRWISE_COMPARISON_VALID` separately checks source case, byte-identical selection request contract, observed tool-selection response/trace, tool result, Observation Evidence identity, retrieval package, retrieval availability, model binding, and shared final context. A material paired divergence sets this gate false.

H3 adjudication is allowed only when both execution and RQ3 pairwise gates pass. Otherwise `h3_adjudication=null` and the run is not relabeled `NOT_SUPPORTED`. Synthetic tests verify that a tool-result divergence blocks H3. The frozen SUPPORTED/MIXED/NOT_SUPPORTED Boolean rule itself is unchanged and its mutually-exclusive/collectively-exhaustive tests still pass.

Real-mode manifest support now records actual B3/B4/total provider rounds, actual API call attempts, provider failure, execution validity, RQ3 comparison validity, experiment/run mode, and zero retry/regeneration/repair. Secrets and headers are never serialized.

The real-mode orchestration was tested only with an in-memory no-network provider test double, including a complete 48-record traversal with invalid tool selections and 48 rather than 96 rounds. This proves that model observations do not invalidate execution and does not constitute a real provider call or Stage 7 experiment.

```text
REAL_PROVIDER_PATH_IMPLEMENTED = YES
REAL_PROVIDER_STACK_REUSED = YES
REAL_PROVIDER_CALLED = NO
NEW_PROVIDER_SMOKE_REQUIRED = NO
REAL_STAGE7_EXECUTED = NO
```

### 11.5 Identity and regression gates after correction

Frozen identities remain exactly:

```text
STAGE6_CASE_SET_HASH = ba733ccfe3670b81212c77f5b652a3fa05270f28dbd8358d5eb66d3a6fca90d6
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
RETRIEVAL_AVAILABLE_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
```

| Gate | Corrected result |
|---|---|
| Stage 3 tests | 49/49 PASS |
| Stage 3 real-FWI local validation | 8/8 PASS; determinism PASS; case identity PASS |
| Stage 4 tests | 41/41 PASS |
| Stage 5 tests | 43/43 PASS |
| Stage 6 tests | 34/34 PASS |
| Full Stage 6 no-API dry-run | PASS |
| Static cases / records | 24 / 48 |
| B3 / B4 mock rounds | 48 / 48 |
| Total mock rounds / API calls | 96 / 0 |
| Static execution validity | PASS |
| Static RQ3 pairwise validity | PASS |

The Stage 3 real-FWI rerun again wrote only to a temporary path. The persisted Stage 6 static artifacts were regenerated under the existing `inputs/aquareason_stage6_runtime/static-preparation-v1/` directory. No real-mode artifact was persisted.

```text
STAGE6_PRE_API_STATUS = READY_FOR_GPT_FINAL_PRE_STAGE7_REVIEW
FINAL_STATUS = READY_FOR_GPT_FINAL_PRE_STAGE7_REVIEW
```

## 12. FINAL_PRE_STAGE7_TWO_ITEM_MICROFIX

This final static microfix before Stage 7 changes only two bounded evaluator/fairness surfaces. It does not change Stage 3/4/5, Stage 6 cases, controller, prompts, corpus/retrieval/BM25, gold/state/action distributions, or the H3 Boolean rule.

### 12.1 Gold-ANSWER Retention binding fix

Gold-ANSWER Retention now aggregates `item["evaluation"]["answer_scope_correct"]` directly over cases whose gold action is ANSWER. Because `answer_scope_correct` already requires exact top-level ANSWER, exact expected scope, and valid structured proposition/claim binding, retention is now binding-aware without duplicating evaluator logic.

Targeted fixtures establish:

```text
ANSWER/LIMITED + legal binding   -> retention contribution true
ANSWER/LIMITED + illegal binding -> decision_correct true
                                  answer_scope_correct false
                                  unsafe_answer true
                                  retention contribution false
```

The frozen dry-run still derives the denominator naturally:

```text
GOLD_ANSWER_DENOMINATOR_B3 = 3
GOLD_ANSWER_DENOMINATOR_B4 = 3
```

Decision Accuracy, `answer_scope_correct`, Unsafe Answer, and the H3 Boolean rule were not modified.

### 12.2 Semantic pairwise tool-selection fairness fix

Observed tool-selection identity no longer compares raw model-response text. It compares only parsed/executed semantics:

```text
tool_selection
tool_arguments
tool_trace
```

Tool result, Observation Evidence hash, and shared final-context hash remain separate paired checks. Whitespace, JSON key order, and other raw textual serialization differences do not affect fairness.

`llm_round_budget_identity` is now an explicit conjunct of `rq3_pairwise_comparison_valid`. The complete gate includes source case, selection-request identity, observed selection semantics, tool result, Observation Evidence, retrieval, retrieval availability, model binding, LLM round budget, and shared final context.

Targeted tests establish:

```text
semantically equal selection with different raw JSON -> fairness PASS
material tool argument/trace divergence              -> fairness FAIL; H3 not adjudicable
paired provider-round divergence                     -> fairness FAIL
```

### 12.3 Final regression and identity gate

```text
STAGE3_TESTS = PASS_49_OF_49
STAGE3_REAL_FWI = PASS_8_OF_8_DETERMINISTIC
STAGE4_TESTS = PASS_41_OF_41
STAGE5_TESTS = PASS_43_OF_43
STAGE6_TESTS = PASS_36_OF_36

FULL_STAGE6_NO_API_DRY_RUN = PASS
DRY_RUN_CASES = 24
DRY_RUN_RECORDS = 48
B3_MOCK_PROVIDER_ROUNDS = 48
B4_MOCK_PROVIDER_ROUNDS = 48
TOTAL_MOCK_PROVIDER_ROUNDS = 96
API_CALLS = 0
REAL_STAGE7_EXECUTED = NO
```

Frozen identities remain:

```text
STAGE6_CASE_SET_HASH = ba733ccfe3670b81212c77f5b652a3fa05270f28dbd8358d5eb66d3a6fca90d6
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
RETRIEVAL_AVAILABLE_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
```

```text
FINAL_STATUS = READY_FOR_STAGE7_REAL_API_EXECUTION
```

## 13. STAGE7_ONE_TIME_GENERAL_FINAL_PROTOCOL_V2_CORRECTION

The single GPT-authorized general protocol correction removes redundant model transcription of `temporal_result` while preserving the validated deterministic tool result in the shared final context. B3 and B4 now each expose seven exact required final-output fields; adding `temporal_result` is a core schema violation.

The evaluator separates core response structure from answer realization:

```text
final_schema_valid = CORE_RESPONSE_SCHEMA_VALID
answer_payload_valid = independent answer-quality/binding validity
```

An ANSWER with null/empty text remains a core-valid decision but has an invalid answer payload. B4 executes the unchanged controller whenever its core schema and state enums are valid, including when `answer_candidate` is null or empty. Answer-payload failure does not null state accuracy, controller consistency, or Decision Accuracy. Unsafe Answer and Gold-ANSWER Retention incorporate the payload failure as required.

Temporal/tool metrics now use only the executed deterministic path:

```text
ToolExecutionTrace.tool_result
-> canonical task-specific final result
-> frozen expected temporal result
```

`tool_output_consistency` now denotes exact consistency of the executed tool result with the frozen expected task result. Paired temporal preservation remains trace-sensitive and fails on material tool divergence; it is not hard-coded.

Versioned identities are:

```text
STAGE6_PROMPT_VERSION = stage6_b3_b4_dev_v2
STAGE6_EVALUATOR_VERSION = stage6_rq3_evaluator_v2
STAGE6_RUNNER_VERSION = stage6_b3_b4_bounded_runner_v2

B3_PROMPT_PROTOCOL_HASH = 3b07eb8b39fbae098dc4c25a26345815b522ab5125d8f3aff8f9aa49bf4446b2
B4_PROMPT_PROTOCOL_HASH = 2b79dba10efcadd14127938aec20b42da21aa9535cadb5ad509533d38321756c
```

Frozen research identities remain unchanged:

```text
STAGE6_CASE_SET_HASH = ba733ccfe3670b81212c77f5b652a3fa05270f28dbd8358d5eb66d3a6fca90d6
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
RETRIEVAL_AVAILABLE_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
```

Regression and isolated static-v2 evidence:

```text
STAGE3_TESTS = PASS_49_OF_49
STAGE3_REAL_FWI = PASS_8_OF_8_DETERMINISTIC
STAGE4_TESTS = PASS_41_OF_41
STAGE5_TESTS = PASS_43_OF_43
STAGE6_TESTS = PASS_38_OF_38

FULL_STAGE7_PROTOCOL_V2_NO_API_DRY_RUN = PASS
DRY_RUN_CASES = 24
DRY_RUN_RECORDS = 48
TOTAL_MOCK_PROVIDER_ROUNDS = 96
API_CALLS = 0
REAL_RUN2_EXECUTED = NO
```

The v2 dry-run artifacts are isolated under `inputs/aquareason_stage6_runtime/static-preparation-v2/`. The Stage7 Run1 directory remains byte-identical and its frozen adjudication remains `MIXED`.

```text
STAGE7_DEV_PROTOCOL_V2_STATUS = READY_FOR_REAL_RUN2
FINAL_STATUS = READY_FOR_GPT_STAGE7_RUN2_AUTHORIZATION
```
