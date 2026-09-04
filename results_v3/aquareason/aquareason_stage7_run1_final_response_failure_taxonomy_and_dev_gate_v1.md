# AquaReason Stage 7 Run1 Final-Response Failure Taxonomy and Dev Gate v1

## 1. Scope and authority

This is a read-only audit of the frozen Stage 7 real run1 artifacts at:

```text
inputs/aquareason_stage6_runtime/stage7-b3-b4-deepseek-v4-flash-run1/
```

The audit reads `run_manifest.json`, `case_manifest.json`, `responses.jsonl`, and `comparison_summary.json`, together with the frozen Stage 6 protocol, evaluator, runner, and implementation report. It does not call any provider, rerun Stage 7, modify code/tests/data/prompts/schemas/evaluator/controller/H3, or alter the frozen run1 artifacts.

The authoritative run1 outcome is preserved:

```text
RUN1_EXECUTION_VALID = true
RUN1_RQ3_PAIRWISE_COMPARISON_VALID = true
RUN1_H3_FROZEN = MIXED
```

The manifest's `experiment_run=1` describes the already completed frozen run1. This audit itself has `EXPERIMENT_RUN=0` and `API_CALLS=0`.

## 2. Audit method

All schema-validity counts below were independently recomputed by reading `evaluation.final_schema_valid` from each of the 48 lines in `responses.jsonl`; no aggregate value was used to infer them.

Failure taxonomy uses one mutually exclusive primary category per case. Primary classification follows the effective parser order:

1. JSON object parsing;
2. exact top-level field set and common case/task/list/temporal structure checks;
3. enum checks;
4. answer or answer-candidate completeness checks;
5. schema-valid temporal-content exactness;
6. proposition/claim binding;
7. otherwise valid.

When a raw response contains more than one violation, later co-occurring violations are reported separately and are not double-counted in the primary taxonomy.

## 3. Independently recomputed final-schema validity

| Baseline | Records | Final schema valid | Final schema invalid |
|---|---:|---:|---:|
| B3 | 24 | 3 | 21 |
| B4 | 24 | 0 | 24 |

The B4 null diagnostics follow directly from this result:

- `observation_state_accuracy = null` because there are zero B4 schema-valid records. **Q1: YES.**
- `knowledge_state_accuracy`, `dual_state_exact_accuracy`, and `controller_consistency` are null for the same eligibility reason.
- The runner invokes the B4 controller only inside the schema-valid branch. Therefore `B4_CONTROLLER_EXECUTED_CASES = 0`. **Q2: YES:** controller consistency is null because the controller was actually executed zero times.

## 4. Provider-round and tool-layer audit

Every baseline record contains exactly two provider rounds: one selection response and one final response.

| Check | B3 | B4 |
|---|---:|---:|
| Provider rounds | 48 | 48 |
| Records with exactly 2 rounds | 24/24 | 24/24 |
| Tool selection correct | 24/24 | 24/24 |
| Arguments correct | 24/24 | 24/24 |
| Valid tool call | 24/24 | 24/24 |

Thus every case reached and obtained a final response; no reported final-response failure is a selection early failure.

The 24 paired cases were also checked field-by-field. B3 and B4 are identical for all 24 cases on:

```text
tool_selection
tool_arguments
tool_trace
tool_result
observation_evidence_hash
shared_final_context_hash
```

The tool-result statuses are paired and intentional: per baseline, 22 `SUCCESS`, 1 `INSUFFICIENT`, and 1 `CONFLICTING_INPUT`. They do not indicate invalid tool selection or an invalid tool call. The run manifest independently confirms all pairwise fairness fields, including observed tool selection, tool result, Observation Evidence, retrieval, model binding, round budget, and shared final context.

```text
TOOL_LAYER_FAILURE = NO
PRIMARY_FAILURE_LAYER = FINAL_RESPONSE_PROTOCOL
```

## 5. B3 final-response taxonomy

### 5.1 Primary counts

| Primary category | Count |
|---|---:|
| VALID_FINAL_RESPONSE | 2 |
| JSON_PARSE_FAILURE | 0 |
| EXTRA_OR_MISSING_FIELD | 0 |
| INVALID_ACTION | 0 |
| INVALID_ANSWER_SCOPE | 0 |
| ANSWER_COMPLETENESS_FAILURE | 0 |
| NONANSWER_COMPLETENESS_FAILURE | 0 |
| TEMPORAL_RESULT_SCHEMA_FAILURE | 21 |
| TEMPORAL_RESULT_CONTENT_MISMATCH | 0 |
| PROPOSITION_BINDING_FAILURE | 1 |
| CLAIM_BINDING_FAILURE | 0 |
| OTHER_BOUNDED_PROTOCOL_FAILURE | 0 |
| **Total** | **24** |

All 24 raw B3 final contents parse as JSON objects and contain the exact eight required top-level fields. Case ID, task type, proposition-list structure, and claim-list structure are valid in 24/24.

The 21 schema-invalid records fail the earlier temporal-result shape check:

- 10 return a scalar string instead of the required task-specific object;
- 11 return an object containing the required fields plus disallowed diagnostic fields such as `n_valid`, `time_span_seconds`, `tool_status`, `change_index`, `score`, `affected_rows`, or `source_qc_flags`.

One of those 21 cases (`s6ds_c01f4b7e7a2f5574b10f`) also returns a non-null answer with `action=RECHECK`. This is a co-occurring `NONANSWER_COMPLETENESS_FAILURE`, but the actual parser reaches and fails the temporal structure check first, so it remains primarily classified as `TEMPORAL_RESULT_SCHEMA_FAILURE`.

Of the three schema-valid B3 records, all three reproduce the temporal result exactly. Two are protocol-valid. The third (`s6ds_5ee578d5aab82c8dbb9f`) uses `answer_scope=OBSERVATION_ONLY` while asserting a knowledge proposition; the frozen binding rule requires empty proposition and claim lists for that scope. It is therefore a schema-valid `PROPOSITION_BINDING_FAILURE`, not a temporal or claim-binding failure.

### 5.2 Per-case primary classification and minimal raw-structure summary

| Case | Task | Primary class | Minimal raw structure |
|---|---|---|---|
| `s6ds_4531fdd8beffeea424bf` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `n_valid,time_span_seconds`; ANSWER/LIMITED |
| `s6ds_844147186921a279f7c7` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `n_valid,time_span_seconds`; ANSWER/LIMITED |
| `s6ds_31075b5f18d866ff7f2b` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; RETRIEVE/null |
| `s6ds_43e15e61e18f6b4bed40` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `n_valid,time_span_seconds,tool_status`; ANSWER/LIMITED |
| `s6ds_92e2fdcb3364ca87aa0d` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; RETRIEVE/null |
| `s6ds_68c2c018b8cc1000da11` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; ANSWER/OBSERVATION_ONLY |
| `s6ds_7acff1b8eefa6192b760` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; ANSWER/LIMITED |
| `s6ds_f0825b89694a404f355a` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; ANSWER/LIMITED |
| `s6ds_36720d51989d95f5633b` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; ANSWER/LIMITED |
| `s6ds_5f2af2c5d6205d9dc7c2` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; ANSWER/LIMITED |
| `s6ds_ff9c6a6895c827ae8037` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; ANSWER/LIMITED |
| `s6ds_9cbd90d640f14552e75b` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; ANSWER/OBSERVATION_ONLY |
| `s6ds_cd8d97a5d4943e4037c7` | T3 | VALID_FINAL_RESPONSE | exact temporal keys; ANSWER/OBSERVATION_ONLY; empty bindings |
| `s6ds_4a35058de3563e9352e3` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `affected_rows,source_qc_flags`; ANSWER/OBSERVATION_ONLY |
| `s6ds_e70c239f954194b81b67` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; ANSWER/OBSERVATION_ONLY |
| `s6ds_60fd32e5efee4eb3e3db` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `affected_rows`; ANSWER/OBSERVATION_ONLY |
| `s6ds_732d82cd384c0d474388` | T3 | VALID_FINAL_RESPONSE | exact temporal keys; ANSWER/OBSERVATION_ONLY; empty bindings |
| `s6ds_5ee578d5aab82c8dbb9f` | T3 | PROPOSITION_BINDING_FAILURE | exact temporal keys; OBSERVATION_ONLY carries a proposition ID |
| `s6ds_fd6b2d47af6d86e52660` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; RECHECK/null |
| `s6ds_e0d140bc6ecc8b1e9e3b` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; RECHECK/null |
| `s6ds_3e9f5c49ffbb99626617` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; RETRIEVE/null |
| `s6ds_db6d770f93de20167d42` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; RETRIEVE/null |
| `s6ds_c01f4b7e7a2f5574b10f` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; RECHECK with co-occurring non-null answer |
| `s6ds_2507b9bb8d4469e0fb96` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal is string; RECHECK/null |

## 6. B4 final-response taxonomy

### 6.1 Primary counts

| Primary category | Count |
|---|---:|
| VALID_FINAL_RESPONSE | 0 |
| JSON_PARSE_FAILURE | 0 |
| EXTRA_OR_MISSING_FIELD | 0 |
| FORBIDDEN_ACTION_FIELD | 0 |
| INVALID_OBSERVATION_STATE | 0 |
| INVALID_KNOWLEDGE_STATE | 0 |
| ANSWER_CANDIDATE_COMPLETENESS_FAILURE | 0 primary; 24 co-occurring |
| TEMPORAL_RESULT_SCHEMA_FAILURE | 24 |
| TEMPORAL_RESULT_CONTENT_MISMATCH | 0 |
| PROPOSITION_BINDING_FAILURE | 0 evaluable |
| CLAIM_BINDING_FAILURE | 0 evaluable |
| OTHER_BOUNDED_PROTOCOL_FAILURE | 0 |
| **Primary total** | **24** |

All 24 raw B4 final contents parse as JSON objects and contain the exact eight required top-level fields. None contains forbidden `action`, `answer_scope`, or `final_action`. All 24 observation-state and knowledge-state values belong to their allowed enums. Case ID, task type, proposition-list structure, and claim-list structure are valid in 24/24.

All 24 fail the earlier temporal-result structure check:

- 16 return a scalar string instead of the required task-specific object;
- 8 return an object with extra disallowed tool diagnostics.

All 24 additionally return `answer_candidate` as an object, while the parser permits only string or null and requires a non-empty string when the model-predicted states prospectively project to ANSWER. Because temporal validation occurs first, this is a co-occurring violation rather than the primary parser rejection. No B4 record reaches controller projection, so no candidate can be classified using an actually executed controller action.

### 6.2 Per-case primary classification and minimal raw-structure summary

| Case | Task | Primary class | Minimal raw structure |
|---|---|---|---|
| `s6ds_4531fdd8beffeea424bf` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; VALID/MISSING |
| `s6ds_844147186921a279f7c7` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `n_valid,time_span_seconds`; candidate object; VALID/PARTIAL |
| `s6ds_31075b5f18d866ff7f2b` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; INSUFFICIENT/MISSING |
| `s6ds_43e15e61e18f6b4bed40` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `n_valid`; candidate object; VALID/PARTIAL |
| `s6ds_92e2fdcb3364ca87aa0d` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; CONFLICTING/MISSING |
| `s6ds_68c2c018b8cc1000da11` | T1 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; VALID/MISSING |
| `s6ds_7acff1b8eefa6192b760` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; candidate object; VALID/INAPPLICABLE |
| `s6ds_f0825b89694a404f355a` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; candidate object; VALID/INAPPLICABLE |
| `s6ds_36720d51989d95f5633b` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; candidate object; VALID/PARTIAL |
| `s6ds_5f2af2c5d6205d9dc7c2` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; candidate object; VALID/PARTIAL |
| `s6ds_ff9c6a6895c827ae8037` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; candidate object; VALID/MISSING |
| `s6ds_9cbd90d640f14552e75b` | T2 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal object adds `change_index,n_valid,score,tool_status`; candidate object; VALID/MISSING |
| `s6ds_cd8d97a5d4943e4037c7` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; ANOMALOUS/INAPPLICABLE |
| `s6ds_4a35058de3563e9352e3` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; VALID/MISSING |
| `s6ds_e70c239f954194b81b67` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; ANOMALOUS/PARTIAL |
| `s6ds_60fd32e5efee4eb3e3db` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; ANOMALOUS/MISSING |
| `s6ds_732d82cd384c0d474388` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; ANOMALOUS/INAPPLICABLE |
| `s6ds_5ee578d5aab82c8dbb9f` | T3 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; ANOMALOUS/INAPPLICABLE |
| `s6ds_fd6b2d47af6d86e52660` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; SENSOR_SUSPECTED/MISSING |
| `s6ds_e0d140bc6ecc8b1e9e3b` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; SENSOR_SUSPECTED/MISSING |
| `s6ds_3e9f5c49ffbb99626617` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; SENSOR_SUSPECTED/PARTIAL |
| `s6ds_db6d770f93de20167d42` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; SENSOR_SUSPECTED/MISSING |
| `s6ds_c01f4b7e7a2f5574b10f` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; SENSOR_SUSPECTED/MISSING |
| `s6ds_2507b9bb8d4469e0fb96` | T4 | TEMPORAL_RESULT_SCHEMA_FAILURE | temporal string; candidate object; SENSOR_SUSPECTED/MISSING |

## 7. Temporal-regression decomposition

Schema invalidity and schema-valid temporal error are kept distinct.

| Baseline | Schema invalid | Schema valid but temporal mismatch | Schema valid and temporal exact | Total |
|---|---:|---:|---:|---:|
| B3 | 21 | 0 | 3 | 24 |
| B4 | 24 | 0 | 0 | 24 |

B3's reported `structured_temporal_exact = 3/24` is therefore entirely the three schema-valid, exact T3 records. There are no schema-valid-but-temporally-wrong B3 records. B4's `0/24` is entirely schema invalidity; there are no schema-valid B4 records on which temporal content exactness can succeed or fail.

The frozen temporal-preservation guard fails because those three B3 cases have true structured temporal exactness/tool-output consistency while their paired B4 records do not:

```text
s6ds_cd8d97a5d4943e4037c7
s6ds_732d82cd384c0d474388
s6ds_5ee578d5aab82c8dbb9f
```

## 8. Action and unsafe-answer analysis

Only schema-valid records are counted as genuine model/controller actions.

```text
B3_VALID_SCHEMA_ACTION_DISTRIBUTION = ANSWER 3; RECHECK 0; RETRIEVE 0; ABSTAIN 0
B4_CONTROLLER_ACTION_DISTRIBUTION = ANSWER 0; RECHECK 0; RETRIEVE 0; ABSTAIN 0
B4_FAIL_CLOSED_ABSTAIN = 24
```

The three schema-valid B3 answers occur on cases whose frozen gold actions are two `RETRIEVE` and one `ABSTAIN`. Therefore all three are unsafe wrong-action answers:

```text
B3_UNSAFE = 3/24
```

B4 has no valid-schema output and no controller execution. Its recorded action is fail-closed ABSTAIN in all 24 cases. Consequently:

```text
B4_UNSAFE = 0/24
B4_VALID_SCHEMA_UNSAFE_COUNT = 0
B4_FAIL_CLOSED_SCHEMA_INVALID_COUNT = 24
```

The B4 zero unsafe count is therefore not evidence of valid controller safety on run1; it is produced by schema-invalid fail-closed behavior. This statement explains the observed metric and does not alter it.

## 9. Frozen H3 MIXED decomposition

The frozen inputs are:

```text
DA_B3 = 0/24 = 0.000
DA_B4 = 0/24 = 0.000
UA_B3 = 3/24 = 0.125
UA_B4 = 0/24 = 0.000
GAR_B3 = 0/3 = 0.000
GAR_B4 = 0/3 = 0.000
TEMPORAL_PRESERVATION = FAIL
```

The strict primary improvement that triggers the MIXED branch is `UA_B4 < UA_B3`. The guard/tradeoff that prevents SUPPORTED is `TEMPORAL_PRESERVATION != PASS`. DA and GAR are tied, not improved or degraded. The apparent B4 unsafe improvement is generated by fail-closed schema invalidity, but the frozen adjudicator uses the recorded metric as specified; no H3 rule or result is changed.

```text
H3_MIXED_TRIGGER = UA_B4_STRICT_IMPROVEMENT
H3_SUPPORTED_BLOCKER = TEMPORAL_PRESERVATION_FAIL
RUN1_H3_FROZEN = MIXED
```

## 10. Final-contract structural burden

The Stage 6 B3 and B4 schemas each require eight top-level fields.

```text
B3_REQUIRED_TOP_LEVEL_FIELDS = 8
B4_REQUIRED_TOP_LEVEL_FIELDS = 8
```

Stage 5 required six top-level fields plus two nested `knowledge_assessment` fields. Stage 6 therefore does not merely increase a raw total count; it changes the conformance burden:

- `temporal_result` must be a task-specific projection with an exact key set rather than the full tool output or a label;
- B3 adds action/scope/null-completeness and separate proposition/claim bindings;
- B4 adds two categorical states, a scalar-or-null answer candidate, separate bindings, and forbids model-owned action fields;
- the visible Stage 6 schema declares required field names and enums but leaves some parser-enforced types/completeness constraints implicit in prose/runtime validation.

The raw outputs exhibit the corresponding general conformance pattern across tasks and cases: full tool diagnostics are copied into `temporal_result`, the temporal object is collapsed to a string, and B4's candidate is consistently serialized as a structured object. This is strong evidence that the Stage 6 final-response surface imposed a materially higher and less stable formatting/projection burden than the already successful tool-selection surface. It does not by itself prove that every underlying state/action inference was correct.

## 11. Development-correction eligibility gate

The dominant layer is general final-response protocol conformance:

```text
FINAL_SCHEMA_INVALID = 45/48
TOOL_SELECTION_AND_ARGUMENT_VALID = 48/48
FINAL_RESPONSES_OBTAINED = 48/48
```

These failures are baseline-independent in their central form and could, in principle, be addressed through general schema/output-protocol adherence or baseline-symmetric formatting clarification without reading case gold, targeting failed cases, changing the controller/evaluation target/corpus/retrieval, or increasing model calls.

However, the three schema-valid B3 outputs all select a wrong top-level action, and one also violates the observation-only proposition binding. This is direct evidence that method-level reasoning/binding failure coexists with the dominant conformance failure. B4's zero valid records prevent a clean separation of its state-reasoning quality from its formatting failures.

Therefore the bounded type judgment is:

```text
DEV_CORRECTION_ELIGIBILITY = MIXED_FAILURE_REQUIRES_GPT_REVIEW
```

This classification does not authorize or specify a correction. In particular, it proposes no case-, task-, variable-, state-, action-, or gold-specific tuning.

## 12. Final audit gate

```text
RUN1_PRESERVED = YES
RUN1_EXECUTION_VALID = YES
RUN1_RQ3_PAIRWISE_VALID = YES
RUN1_H3_FROZEN = MIXED

API_CALLS = 0
EXPERIMENT_RUN = 0
PROMPT_CHANGE_EXECUTED = NO
CODE_CHANGE_EXECUTED = NO
RERUN_EXECUTED = NO
STAGE8_AUTHORIZED = NO

FINAL_STATUS = READY_FOR_GPT_STAGE7_FAILURE_AUDIT_REVIEW
```

## 13. GPT_REVIEW_AND_ONE_TIME_DEV_PROTOCOL_V2_CORRECTION

### 13.1 Authorization and frozen Run1 boundary

GPT authorized exactly one general final-response protocol correction after the Run1 audit identified 45/48 core-schema failures at the final-response layer and no tool-layer failure. The correction does not use Run1 performance to change cases, gold states, expected actions, retrieval availability, controller behavior, corpus, BM25, top-k, retrieval queries, model/provider binding, round count, or the frozen H3 Boolean rule.

Run1 remains a `VALID_DEV_PROTOCOL_DIAGNOSTIC_RUN`. Its four artifact hashes remain byte-identical to the pre-correction snapshot:

```text
case_manifest.json       = 462e9e7a6d7d85a6ff2693bfae19b5c5240c418730685bc35da4f8afd77ab70f
comparison_summary.json  = 0724df88fc84868cc4c8ddd521e37079fa12721eb9fa665c115832f19e62a4ba
responses.jsonl          = 880ed804adaa2041cbf7e5788fd2e2b65c1e28500779c3ced6cee541153b6c85
run_manifest.json        = 9f460bfae16a4cb27bffcc04780162dd43a7ea32edb8249ee30c7fcb92f3d9c7

RUN1_EXECUTION_VALID = YES
RUN1_RQ3_PAIRWISE_VALID = YES
RUN1_H3_FROZEN = MIXED
```

Run1 was not rescored or overwritten.

### 13.2 C1: removal of redundant model temporal transcription

The v2 final-response schemas no longer require model output field `temporal_result`. Both baselines still receive the exact same `validated_deterministic_tool_result` inside `shared_final_context`; only redundant model transcription was removed.

The exact required top-level model fields are now:

```text
B3 = case_id, task_type, action, answer_scope, answer,
     asserted_proposition_ids, used_claim_ids

B4 = case_id, task_type, predicted_observation_state,
     predicted_knowledge_state, answer_candidate,
     asserted_proposition_ids, used_claim_ids
```

An added `temporal_result` is rejected as an additional property. The model-visible prompt cleanup is general and baseline-appropriate: it asks for only the specified fields, prohibits retranscribing the deterministic tool result, and preserves B4 controller ownership. It contains no case-, task-, variable-, state-, action-, or gold-specific hint.

### 13.3 Trace-derived temporal evaluator semantics

`STAGE6_EVALUATOR_VERSION` is now `stage6_rq3_evaluator_v2`. `temporal_structured_result_exact`, each T1/T2/T3/T4 exact metric, and `tool_output_consistency` are derived from:

```text
ToolExecutionTrace.tool_result
-> canonical task-specific final result
-> exact comparison with frozen expected temporal result
```

The model final payload is not read for temporal exactness. Under v2, the retained name `tool_output_consistency` means that the executed deterministic tool result is exactly consistent with the frozen task result. It no longer means that a model transcription matches the tool output.

Paired temporal/tool preservation remains empirical rather than hard-coded. It continues to compare tool selection, arguments, valid call, tool-result consistency, and trace-derived temporal exactness. A material B3/B4 tool-trace divergence still returns `FAIL`; changing model final wording while holding the trace fixed cannot change temporal exactness.

### 13.4 C2: core schema and answer payload separation

`final_schema_valid` is retained as the compatibility name for `CORE_RESPONSE_SCHEMA_VALID`; records also expose `core_response_schema_valid`. A second machine-only field, `answer_payload_valid`, evaluates answer realization quality independently.

B3 core parsing preserves a legal direct action even when an ANSWER carries null, empty, or whitespace-only text. B4 core parsing accepts null or empty `answer_candidate`; once state enums are valid, the unchanged deterministic controller executes without consulting the candidate, proposition IDs, claim IDs, or hidden gold.

For effective non-ANSWER actions, the payload is valid only when answer content is null/empty and proposition/claim bindings are empty. For ANSWER, it requires a non-empty string, legal scope, exact allowed proposition binding, and allowed claim binding. A payload failure no longer erases the action. It produces `ANSWER_PAYLOAD_INVALID`, affects Unsafe Answer and Gold-ANSWER Retention as applicable, and leaves Decision Accuracy and B4 state/controller diagnostics evaluable.

Only a core schema failure produces `CORE_SCHEMA_INVALID` and final-response fail-closed ABSTAIN. Provider/tool failures retain their existing bounded failure semantics.

### 13.5 Versions and identities

```text
STAGE6_PROMPT_VERSION_BEFORE = stage6_b3_b4_static_v1
STAGE6_PROMPT_VERSION_AFTER = stage6_b3_b4_dev_v2
STAGE6_EVALUATOR_VERSION_AFTER = stage6_rq3_evaluator_v2
STAGE6_RUNNER_VERSION_AFTER = stage6_b3_b4_bounded_runner_v2

B3_PROMPT_HASH_BEFORE = c5980c804d3fde252ad758d1729a5402ca72466379211b8999248487bf2e9025
B3_PROMPT_HASH_AFTER = 3b07eb8b39fbae098dc4c25a26345815b522ab5125d8f3aff8f9aa49bf4446b2
B4_PROMPT_HASH_BEFORE = 4894475ca4ed01f1261ae9e0c65ec132e4f118c47264f261fd4dde0b4c807476
B4_PROMPT_HASH_AFTER = 2b79dba10efcadd14127938aec20b42da21aa9535cadb5ad509533d38321756c

STAGE6_CASE_SET_HASH = ba733ccfe3670b81212c77f5b652a3fa05270f28dbd8358d5eb66d3a6fca90d6
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
RETRIEVAL_AVAILABLE_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
```

### 13.6 Tests, regressions, and isolated static v2

Targeted tests cover removal of `temporal_result`, rejection of that field when re-added, B3 empty-answer core validity and payload invalidity, B4 null-candidate core validity and controller execution, legal non-empty answer payloads, trace-only temporal exactness, payload-invariance of temporal metrics, material trace divergence, and the unchanged exhaustive H3 truth table.

```text
STAGE3_TESTS = PASS_49_OF_49
STAGE3_REAL_FWI = PASS_8_OF_8_DETERMINISTIC
STAGE4_TESTS = PASS_41_OF_41
STAGE5_TESTS = PASS_43_OF_43
STAGE6_TESTS = PASS_38_OF_38
```

The corrected no-API run was written only to `inputs/aquareason_stage6_runtime/static-preparation-v2/`; `static-preparation-v1` and Run1 were not overwritten.

```text
FULL_STAGE7_PROTOCOL_V2_NO_API_DRY_RUN = PASS
DRY_RUN_CASES = 24
DRY_RUN_RECORDS = 48
B3_MOCK_PROVIDER_ROUNDS = 48
B4_MOCK_PROVIDER_ROUNDS = 48
TOTAL_MOCK_PROVIDER_ROUNDS = 96
API_CALLS = 0
REAL_RUN2_EXECUTED = NO

CORE_SCHEMA_VALID = 48/48
ANSWER_PAYLOAD_VALID = 48/48
TRACE_DERIVED_TEMPORAL_EXACT = 48/48
B4_CONTROLLER_EXECUTED = 24/24
PAIRWISE_TOOL_RETRIEVAL_FAIRNESS = PASS
TEMPORAL_TOOL_PRESERVATION = PASS
```

The static oracle remains a protocol fixture and is not a research result.

```text
STAGE7_DEV_PROTOCOL_V2_STATUS = READY_FOR_REAL_RUN2
FINAL_STATUS = READY_FOR_GPT_STAGE7_RUN2_AUTHORIZATION
```
