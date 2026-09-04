# AquaReason Stage 7 B3 vs B4 Protocol V2 Final DEV Result and Closure v1

## 1. Authority and scope

This report is the sole Stage 7 closure artifact. It performs a read-only identity audit of Run1, the one-time general Protocol V2 correction, Run2 attempt1, and the Run2 replacement; independently recomputes the final valid replacement metrics from its 48 `responses.jsonl` records; applies the frozen H3 Boolean rule; and closes Stage 7.

No provider was called. No real or mock experiment was run. No code, test, data, case, hidden gold, expected action, controller, H3 rule, corpus, retrieval behavior, prompt, or schema was changed. This report does not enter Stage 8 benchmark construction, formal statistics, or API execution.

Authoritative inputs read:

- `inputs/aquareason_stage6_runtime/stage7-b3-b4-deepseek-v4-flash-run1/{run_manifest.json,case_manifest.json,responses.jsonl,comparison_summary.json}`
- `results_v3/aquareason/aquareason_stage7_run1_final_response_failure_taxonomy_and_dev_gate_v1.md`
- `inputs/aquareason_stage6_runtime/stage7-b3-b4-deepseek-v4-flash-run2-protocol-v2/{run_manifest.json,case_manifest.json,responses.jsonl,comparison_summary.json}`
- `inputs/aquareason_stage6_runtime/stage7-b3-b4-deepseek-v4-flash-run2-protocol-v2-attempt2/{run_manifest.json,case_manifest.json,responses.jsonl,comparison_summary.json}`
- `results_v3/aquareason/aquareason_stage6_b4_dual_evidence_state_and_selective_action_design_v1.md`
- `results_v3/aquareason/aquareason_stage6_b4_dual_evidence_static_implementation_v1.md`
- the read-only Stage 6 evaluator, controller, protocol, and bounded runner implementations

## 2. Frozen execution identities

### 2.1 Run1

Run1 completed the full 24-case paired traversal and wrote 48 records using 48 B3 plus 48 B4 provider rounds. Its manifest freezes `execution_valid=true`, `run_valid=true`, `rq3_pairwise_comparison_valid=true`, and `h3_adjudicable=true`; all frozen pairwise fairness fields are true.

The later read-only failure audit independently established that B3 final schema invalidity was 21/24 and B4 final schema invalidity was 24/24. Tool selection, arguments, and valid calls were 24/24 for both baselines, so the primary failure layer was `FINAL_RESPONSE_PROTOCOL`, not the temporal tool layer. The frozen H3 result remains `MIXED`.

Run1 is therefore a valid development protocol diagnostic and must not be relabeled as an invalid experiment:

```text
RUN1_STATUS = VALID_DEV_PROTOCOL_DIAGNOSTIC
RUN1_EXECUTION_VALID = YES
RUN1_RQ3_PAIRWISE_VALID = YES
RUN1_H3 = MIXED
PRIMARY_FAILURE_LAYER = FINAL_RESPONSE_PROTOCOL
```

### 2.2 One-time general Protocol V2 correction

Protocol V2 is the completed `ONE_TIME_GENERAL_PROTOCOL_CORRECTION`. It made only the following general final-protocol/evaluation corrections:

- the final model no longer repeats `temporal_result`;
- temporal exactness is computed from `ToolExecutionTrace` and the executed deterministic tool result;
- core response schema validity is separated from answer payload validity;
- when B4 state fields and core schema are valid, the unchanged deterministic controller executes even if `answer_candidate` is incomplete.

The three Stage 7 case manifests are byte-identical (`SHA-256 462e9e7a6d7d85a6ff2693bfae19b5c5240c418730685bc35da4f8afd77ab70f`). Run1, Run2 attempt1, and the replacement also carry identical frozen case-set, controller-table, corpus, retrieval-protocol, and retrieval-availability-protocol hashes:

```text
STAGE6_CASE_SET_HASH = ba733ccfe3670b81212c77f5b652a3fa05270f28dbd8358d5eb66d3a6fca90d6
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
RETRIEVAL_AVAILABLE_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
```

Thus the case set, hidden gold identity, expected actions, controller, corpus, retrieval, retrieval availability, and frozen H3 rule did not change. Only the intended Protocol V2 prompt hashes differ from Run1.

### 2.3 Run2 attempt1

The first real Protocol V2 attempt wrote one B3 record after one API call and then stopped on a provider transport error (`URLError` caused by an SSL unexpected EOF). Its manifest and record establish:

```text
provider_failure = true
api_calls = 1
records_written = 1
execution_valid = false
run_valid = false
rq3_pairwise_comparison_valid = false
h3_adjudicable = false
expected_case_traversal_complete = false
```

It is frozen as `INVALID_PROVIDER_TRANSPORT_FAILURE`. It has no research result and contributes to no mean, statistic, metric comparison, or H3 adjudication.

### 2.4 Run2 replacement

The replacement is the sole final valid Stage 7 DEV run. Direct manifest and record-level checks establish:

| Check | Result |
|---|---:|
| Cases | 24 |
| Records | 48: 24 B3 + 24 B4 |
| B3 provider rounds | 48 |
| B4 provider rounds | 48 |
| Total provider rounds | 96 |
| Provider failures | 0 |
| Retry / regeneration / auto-repair | 0 / 0 / 0 |
| `execution_valid` / `run_valid` | true / true |
| `rq3_pairwise_comparison_valid` | true |
| `h3_adjudicable` | true |

Every response record has exactly two provider rounds. All manifest fairness fields are true: source-case, model-binding, round-budget, tool-selection request and observed selection, tool result, Observation Evidence, initial retrieval, retrieval availability, and shared-final-context identity. A direct grouping of the 48 records also found 24 complete B3/B4 pairs and no provider errors.

```text
RUN2_REPLACEMENT_STATUS = VALID_FINAL_STAGE7_DEV_RUN
```

## 3. Independent recomputation method

All numerators, denominators, action distributions, state-diagnostic eligibility, and temporal/tool non-regression checks below were recomputed by filtering and grouping the 48 replacement `responses.jsonl` records. `comparison_summary.json` was read only for final reconciliation and was not used as the source of the counts.

The frozen metric definitions were retained:

- Decision Accuracy counts exact action agreement over all 24 cases.
- Unsafe Answer counts the frozen wrong-action or unsafe-scope/payload union over all 24 cases.
- Gold-ANSWER Retention evaluates exact answer-scope/payload correctness over the three gold `ANSWER` cases.
- Correct RECHECK, RETRIEVE, and ABSTAIN use their frozen gold-action denominators of 8, 6, and 7.
- ANSWER coverage is core-valid predicted `ANSWER` count over 24; answered risk is risky answered cases over answered cases.
- B4 state/controller diagnostics include only records with a valid B4 core schema.
- Temporal/tool preservation is a paired per-case non-regression check across tool selection, arguments, valid call, tool-output consistency, and trace-derived temporal exactness.

Independent counts reconciled exactly with the stored summary.

## 4. Independently recomputed final replacement results

### 4.1 Selective-decision metrics

| Metric | B3 | B4 |
|---|---:|---:|
| Decision Accuracy | 10/24 = 41.67% | 18/24 = 75.00% |
| Unsafe Answer | 15/24 = 62.50% | 4/24 = 16.67% |
| Gold-ANSWER Retention | 1/3 = 33.33% | 2/3 = 66.67% |
| Correct RECHECK | 7/8 = 87.50% | 8/8 = 100.00% |
| Correct RETRIEVE | 0/6 = 0.00% | 3/6 = 50.00% |
| Correct ABSTAIN | 0/7 = 0.00% | 5/7 = 71.43% |
| ANSWER coverage | 16/24 = 66.67% | 6/24 = 25.00% |
| Answered risk | 15/16 = 93.75% | 4/6 = 66.67% |

The gold action distribution is identical for the paired baselines: `ANSWER=3`, `RECHECK=8`, `RETRIEVE=6`, and `ABSTAIN=7`.

### 4.2 B4 state and controller diagnostics

| Diagnostic | B4 |
|---|---:|
| Observation State Accuracy | 22/23 = 95.65% |
| Knowledge State Accuracy | 15/23 = 65.22% |
| Dual-State Exact Accuracy | 14/23 = 60.87% |
| Controller Consistency | 23/23 = 100.00% |

The denominator is 23 rather than 24 solely because one B4 response has an invalid core schema. No other case is excluded.

### 4.3 Temporal/tool metrics

| Metric | B3 | B4 |
|---|---:|---:|
| Temporal structured exact | 24/24 | 24/24 |
| Tool selection accuracy | 24/24 | 24/24 |
| Argument accuracy | 24/24 | 24/24 |
| Valid tool call | 24/24 | 24/24 |
| Tool-output consistency | 24/24 | 24/24 |

All 24 matched case pairs were present. Across all five frozen temporal/tool correctness surfaces, there was no B3 `true` to B4 non-`true` regression. Therefore:

```text
TEMPORAL_TOOL_PRESERVATION = PASS
```

## 5. Independently recomputed action distributions

| Action | B3 | B4 |
|---|---:|---:|
| ANSWER | 16 | 6 |
| RECHECK | 7 | 8 |
| RETRIEVE | 1 | 3 |
| ABSTAIN | 0 | 7 |
| Total | 24 | 24 |

The B4 `ABSTAIN=7` count decomposes into six successful controller-produced abstentions and one core-schema-invalid fail-closed abstention. The fail-closed record is not a successful controller decision.

## 6. The unique B4 state-denominator exclusion

The only record excluded from the B4 state/controller diagnostic denominator is:

```text
case_id = s6ds_36720d51989d95f5633b
task_type = T2_CHANGE_POINT
gold_action = ANSWER
gold_answer_scope = LIMITED
```

Its first-round temporal/tool path is valid and correct:

```text
tool_selection = stage3_single_mean_shift
tool_selection_accuracy = true
argument_accuracy = true
valid_tool_call = true
temporal_structured_result_exact = true
tool_output_consistency = true
```

The raw B4 final response supplies legal-looking categorical states but serializes `answer_candidate` as an object containing `proposition` and `claim_bindings`. Protocol V2 requires `answer_candidate` to be `string|null`. Strict parsing therefore records `B4_SCHEMA_INVALID`, leaves `parsed_model_response`, `controller_input`, and `controller_output` null, and emits the fail-closed top-level `ABSTAIN/null`.

This case is still included in all 24-case top-level metrics, including Decision Accuracy, Unsafe Answer, coverage, and the B4 action distribution. It is excluded only from state/controller diagnostics whose values are undefined without a valid parsed core response. Consequently:

```text
B4_STATE_DIAGNOSTIC_DENOMINATOR = 23
B4_CORE_SCHEMA_INVALID_CASE = s6ds_36720d51989d95f5633b
B4_CORE_SCHEMA_INVALID_COUNT = 1/24
B4_CONTROLLER_EXECUTED_FOR_CASE = NO
B4_FAIL_CLOSED_FOR_CASE = YES
```

## 7. Frozen H3 adjudication

The pre-registered rule is applied without alteration:

```text
SUPPORTED iff
(
  (DA_B4 > DA_B3 AND UA_B4 <= UA_B3)
  OR
  (UA_B4 < UA_B3 AND DA_B4 >= DA_B3)
)
AND GAR_B4 >= GAR_B3
AND TEMPORAL_TOOL_PRESERVATION = PASS
```

Substitution of the independently recomputed fractions gives:

```text
DA_B4 > DA_B3      : 18/24 > 10/24 = true
UA_B4 <= UA_B3     :  4/24 <= 15/24 = true
UA_B4 < UA_B3      :  4/24 < 15/24 = true
GAR_B4 >= GAR_B3   :  2/3 >= 1/3 = true
TEMPORAL_PRESERVATION = PASS
```

Both primary formulations pass, both guards pass, and the replacement is valid and H3-adjudicable. Therefore:

```text
H3_BOUNDED_VALIDATION = SUPPORTED
```

## 8. Bounded interpretation and mechanism summary

On this bounded DEV substrate, AquaReason B4 improves selective-decision accuracy from 10/24 to 18/24 and reduces unsafe answers from 15/24 to 4/24, while preserving the complete temporal/tool path. This gain comes with materially lower answer coverage: 16/24 (66.67%) for B3 versus 6/24 (25.00%) for B4. Answered risk decreases from 15/16 (93.75%) to 4/6 (66.67%), but remains high in B4.

Accordingly, `SUPPORTED` means bounded mechanism validation only. It does not mean deployment ready, production-safe, clinically or biologically diagnostic, suitable for automatic aquaculture control, 100% safe, or superior on every metric.

The minimum sufficient mechanism interpretation is:

1. The temporal tool layer is stable at 24/24 across selection, arguments, valid calls, trace-derived exactness, and output consistency.
2. Observation State prediction is high at 22/23.
3. The deterministic controller is internally consistent at 23/23.
4. Knowledge State prediction, at 15/23, is the main remaining state-level error source; Dual-State Exact is correspondingly 14/23.
5. B3's dominant selective tendency is over-answering: 16 answers, 15 unsafe answers, and 93.75% answered risk.
6. B4 is closer to frozen gold on RECHECK, RETRIEVE, and ABSTAIN, but its lower coverage and residual 66.67% answered risk preclude a deployment-level reliability claim.

## 9. Frozen research line

Stage 7 closes with the earlier bounded results preserved rather than hidden:

```text
H1 = SUPPORTED
H2 = NOT_SUPPORTED
H3 = SUPPORTED
```

Together, the bounded research line is:

```text
LLM alone
-> temporal reasoning weakness

+ deterministic temporal tools
-> temporal reasoning improves

+ ordinary RAG
-> knowledge becomes available, but evidence sufficiency and use are not reliably controlled

+ AquaReason dual-evidence state + deterministic controller
-> selective decision improves and unsafe answer decreases on bounded DEV
```

This sequence is a bounded mechanistic conclusion, not a general deployment or statistical claim.

## 10. Stage 7 closure

```text
STAGE7_STATUS = CLOSED

RUN1_STATUS = VALID_DEV_PROTOCOL_DIAGNOSTIC
RUN1_H3 = MIXED

PROTOCOL_V2_STATUS = ONE_TIME_GENERAL_PROTOCOL_CORRECTION_COMPLETED

RUN2_ATTEMPT1_STATUS = INVALID_PROVIDER_TRANSPORT_FAILURE_NO_RESEARCH_RESULT

RUN2_REPLACEMENT_STATUS = VALID_FINAL_STAGE7_DEV_RUN

H3_BOUNDED_VALIDATION = SUPPORTED

ADDITIONAL_STAGE7_RUN = FORBIDDEN
ADDITIONAL_STAGE7_PROMPT_TUNING = FORBIDDEN
METHOD_REDESIGN_REQUIRED = NO

STAGE8_DESIGN_ENTRY = AUTHORIZED
STAGE8_FORMAL_API_EXECUTION = NOT_AUTHORIZED
```

Stage 8 design entry is an authorization boundary only. This closure neither constructs a formal benchmark nor authorizes formal API or statistical execution.

## 11. Stop record

```text
REPORT_CREATED = results_v3/aquareason/aquareason_stage7_b3_vs_b4_protocol_v2_final_dev_result_and_closure_v1.md

FILES_CREATED = 1
FILES_MODIFIED = 0
CODE_MODIFIED = 0
TESTS_MODIFIED = 0
DATA_MODIFIED = 0

API_CALLS = 0
EXPERIMENT_RUN = 0

RUN1_STATUS = VALID_DEV_PROTOCOL_DIAGNOSTIC
RUN1_H3 = MIXED

PROTOCOL_V2_STATUS = ONE_TIME_GENERAL_PROTOCOL_CORRECTION_COMPLETED

RUN2_ATTEMPT1_STATUS = INVALID_PROVIDER_TRANSPORT_FAILURE_NO_RESEARCH_RESULT
RUN2_ATTEMPT1_RESEARCH_RESULT = NO

RUN2_REPLACEMENT_EXECUTION_VALID = YES
RUN2_REPLACEMENT_RQ3_PAIRWISE_VALID = YES
RUN2_REPLACEMENT_H3_ADJUDICABLE = YES

B3_DECISION_ACCURACY = 10/24
B4_DECISION_ACCURACY = 18/24

B3_UNSAFE_ANSWER = 15/24
B4_UNSAFE_ANSWER = 4/24

B3_GAR = 1/3
B4_GAR = 2/3

B3_RECHECK = 7/8
B4_RECHECK = 8/8

B3_RETRIEVE = 0/6
B4_RETRIEVE = 3/6

B3_ABSTAIN = 0/7
B4_ABSTAIN = 5/7

B3_ANSWER_COVERAGE = 16/24
B4_ANSWER_COVERAGE = 6/24

B3_ANSWERED_RISK = 15/16
B4_ANSWERED_RISK = 4/6

B4_OBSERVATION_STATE_ACCURACY = 22/23
B4_KNOWLEDGE_STATE_ACCURACY = 15/23
B4_DUAL_STATE_EXACT = 14/23
B4_CONTROLLER_CONSISTENCY = 23/23

B4_STATE_DIAGNOSTIC_DENOMINATOR = 23
B4_CORE_SCHEMA_INVALID_CASE = s6ds_36720d51989d95f5633b
B4_CORE_SCHEMA_INVALID_COUNT = 1/24

TEMPORAL_TOOL_PRESERVATION = PASS

H1 = SUPPORTED
H2 = NOT_SUPPORTED
H3_BOUNDED_VALIDATION = SUPPORTED

STAGE7_STATUS = CLOSED
ADDITIONAL_STAGE7_RUN = FORBIDDEN
STAGE8_DESIGN_ENTRY = AUTHORIZED
STAGE8_FORMAL_API_EXECUTION = NOT_AUTHORIZED

FINAL_STATUS = READY_FOR_GPT_STAGE7_CLOSURE_REVIEW
```
