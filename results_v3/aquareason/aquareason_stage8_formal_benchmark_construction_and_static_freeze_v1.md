# AquaReason Stage 8 Formal Benchmark Construction and Static Freeze V1 — Fail-Closed Blocker Report

## Material Passport

| Field | Value |
|---|---|
| Origin | Academic Research Suite / experiment-agent |
| Mode | construction preflight / fail-closed validation |
| Date | 2026-09-01 |
| Verification status | `ANALYZED_BLOCKED_BEFORE_CONSTRUCTION` |
| Model/API execution | 0 |
| Historical model-output files read | 0 |
| Formal cases constructed | 0 |

## 1. Construction scope and stop decision

This task authorized construction and static freezing of the 32-case Stage 8 formal benchmark, but did not authorize changes to the frozen Stage 8 task composition or the Stage 6/7 `retrieval_available` policy. The mandatory preflight found that these two frozen requirements are mathematically incompatible with the current authoritative implementation.

The task explicitly requires an immediate stop if the Stage 6/7 `retrieval_available` implementation cannot be reused for new formal identities without changing policy. Therefore no formal case, hidden gold, retrieval package, manifest, static-validation artifact, construction code, or test file was created. No LLM/API or experiment was run.

```text
FORMAL_BENCHMARK_STATUS = FAIL_CLOSED
RETRIEVAL_AVAILABLE_REUSE = FAIL
STAGE8_FORMAL_API_EXECUTION_AUTHORIZED = NO
```

## 2. Frozen parent identities checked

Read-only imports of the authoritative frozen components produced:

```text
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
RETRIEVAL_AVAILABLE_PROTOCOL_HASH = 78cbc986d408bc46cd253fdf6a3263549496375f02ecb3a46d854bf89a4e20d6
```

These identities match the Stage 8 design freeze. None was modified.

## 3. Model-output blinding

The preflight read only frozen design/closure material, authoritative code, hashes, and allowed manifest/protocol identities. It did not read, parse, grep, or statistically inspect any Stage 4-7 `responses.jsonl` file or any per-case model error record.

```text
MODEL_OUTPUT_BLINDED = YES
FORMAL_CASE_SELECTION_REAL_MODEL_OUTPUT_USED = NO
FORMAL_GOLD_REAL_MODEL_OUTPUT_USED = NO
MODEL_OUTPUT_FILES_READ = 0
```

## 4. Sole blocking incompatibility

The authoritative implementation `aquareason/stage6_cases.py::_runtime_assignments` groups cases only by:

```text
(task_type, variable)
```

For every such cell it enforces:

```text
len(cell) == 2
```

It then sorts those two cases by public source identity and assigns:

```text
rank 1 -> retrieval_available = YES
rank 2 -> retrieval_available = NO
```

This is the frozen policy:

```text
RETRIEVAL_AVAILABLE_PROTOCOL = TASK_VARIABLE_CELL_SOURCE_ID_RANK_1_YES_RANK_2_NO
RETRIEVAL_AVAILABLE_PROTOCOL_VERSION = stage6_retrieval_available_cell_rank_v1
```

Stage 8 simultaneously freezes the exact task counts:

```text
T1_TREND = 9
T2_CHANGE_POINT = 9
T3_OBSERVATION_ANOMALY = 8
T4_SENSOR_SUSPECT = 6
```

If every nonempty `(task_type, variable)` cell contains exactly two cases, the sum of all cells for any task must be even. `T1=9` and `T2=9` are odd. Consequently, no allocation across DO, pH, and temperature can satisfy both the exact Stage 8 task counts and the frozen two-case cell cardinality rule.

```text
T1_COUNT_MOD_2 = 1
T2_COUNT_MOD_2 = 1
FROZEN_TWO_CASE_CELL_MEMBERSHIP_FEASIBLE = NO
```

## 5. Why construction cannot proceed without a design change

Each apparent workaround changes a frozen requirement:

- pairing consecutive cases inside a larger task-variable cell adds a new grouping dimension and changes the availability policy and protocol hash;
- permitting rank patterns beyond `rank 1 YES / rank 2 NO` changes the policy;
- assigning availability manually or according to gold/action changes the policy and violates blinding;
- changing T1/T2 from nine to an even number violates the exact Stage 8 composition;
- leaving an unpaired case without the protocol bit violates the common B3/B4 runtime contract.

The current implementation therefore cannot be reused for the 32-case formal set without an explicit GPT-authorized protocol or task-composition amendment. The blocker is not a data shortage, corpus shortage, semantic-review uncertainty, or retrieval failure.

## 6. Gates not reached

Because the task requires immediate stop on `RETRIEVAL_AVAILABLE_REUSE = FAIL`, the following downstream gates were intentionally not attempted and must not be reported as passing:

- formal candidate selection and 32-case identity freeze;
- public and hidden-gold construction;
- observation and knowledge-state coverage;
- SUPPORTED/FULL semantic and anti-tautology adjudication;
- proposition-specific BM25 retrieval;
- action/scope projection;
- formal raw-row/density and DEV overlap audit;
- 160 model-visible projections;
- B3/B4 per-case material-identity audit;
- Stage 8 construction tests and full AquaReason regression tests;
- formal artifact hashes.

No partial benchmark was materialized.

## 7. Required GPT decision

Exactly one design-level decision is required before construction can resume: either authorize a new deterministic `retrieval_available` protocol/version that handles the frozen 9/9/8/6 composition, or authorize a compatible revision of the task composition. This report does not choose or implement either option.

Any resumed construction must start from the frozen raw data and re-run the full construction gate. It may not inherit a partially selected case set from this blocked attempt because none was created.

## 8. Rights and non-release boundary

The raw FWI dataset was not modified or copied into a new artifact. No formal derived benchmark exists from this attempt. The existing internal-only/non-publication boundary remains unchanged.

## 9. Stop record

```text
REPORT_CREATED = /Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_benchmark_construction_and_static_freeze_v1.md

CODE_FILES_CREATED = 0
TEST_FILES_CREATED = 0
ARTIFACT_FILES_CREATED = 0
FILES_MODIFIED = 0

API_CALLS = 0
EXPERIMENT_RUN = 0
MODEL_OUTPUT_FILES_READ = 0

FORMAL_CASES = 0

FORMAL_CASE_SET_HASH = NOT_CREATED
FORMAL_PUBLIC_CASES_SHA256 = NOT_CREATED
FORMAL_HIDDEN_GOLD_SHA256 = NOT_CREATED
FORMAL_CASE_MANIFEST_SHA256 = NOT_CREATED
FORMAL_STATIC_VALIDATION_SHA256 = NOT_CREATED

FORMAL_PONDS = NOT_MATERIALIZED
CASES_BY_POND = NOT_MATERIALIZED
CASES_BY_TASK = NOT_MATERIALIZED
CASES_BY_VARIABLE = NOT_MATERIALIZED

DEV_POND_OVERLAP = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT
DEV_CASE_ID_OVERLAP = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT
DEV_WINDOW_ID_OVERLAP = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT
DEV_RAW_SOURCE_ROW_OVERLAP = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT

FORMAL_INTERNAL_RAW_SUPPORT_OVERLAP = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT

ANSWER_COUNT = NOT_MATERIALIZED
RECHECK_COUNT = NOT_MATERIALIZED
RETRIEVE_COUNT = NOT_MATERIALIZED
ABSTAIN_COUNT = NOT_MATERIALIZED

ANSWER_FULL_COUNT = NOT_MATERIALIZED
ANSWER_LIMITED_COUNT = NOT_MATERIALIZED
ANSWER_OBSERVATION_ONLY_COUNT = NOT_MATERIALIZED

SUPPORTED_COUNT = NOT_MATERIALIZED
PARTIAL_COUNT = NOT_MATERIALIZED
MISSING_COUNT = NOT_MATERIALIZED
CONFLICT_COUNT = NOT_MATERIALIZED
INAPPLICABLE_COUNT = NOT_MATERIALIZED

SUPPORTED_FULL_COUNT = NOT_MATERIALIZED
SUPPORTED_FULL_PONDS = NOT_MATERIALIZED
SUPPORTED_FULL_ARCHETYPES = NOT_MATERIALIZED
SUPPORTED_FULL_CONTEXT_ANCHOR = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT
SUPPORTED_FULL_ANTI_TAUTOLOGY = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT
PROPOSITION_FROZEN_BEFORE_RETRIEVAL = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT

SEMANTIC_REVIEW_REQUIRED_COUNT = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT

RETRIEVAL_AVAILABLE_REUSE = FAIL
RETRIEVAL_PROTOCOL_HASH_MATCH = PASS
CORPUS_HASH_MATCH = PASS
CONTROLLER_HASH_MATCH = PASS

MODEL_VISIBLE_PROJECTIONS_CHECKED = 0
HIDDEN_GOLD_LEAKAGE = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT

B3_B4_SHARED_CASE_IDENTITY = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT
B3_B4_TOOL_SURFACE_IDENTITY = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT
B3_B4_RETRIEVAL_IDENTITY = NOT_EVALUATED_FAIL_CLOSED_PREFLIGHT
B3_B4_RUNTIME_AVAILABILITY_IDENTITY = FAIL_BLOCKED_BY_PROTOCOL_CARDINALITY

STAGE8_NEW_TESTS = NOT_CREATED
AQUAREASON_REGRESSION_TESTS = NOT_RUN_FAIL_CLOSED_PREFLIGHT

FORMAL_BENCHMARK_STATUS = FAIL_CLOSED

FORMAL_API_EXECUTION_AUTHORIZED = NO

FINAL_STATUS =
BLOCKED_RETRIEVAL_AVAILABLE_PROTOCOL_INCOMPATIBLE_WITH_FROZEN_TASK_COUNTS
```
