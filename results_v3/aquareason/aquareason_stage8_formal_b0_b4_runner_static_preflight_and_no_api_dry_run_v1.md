# AquaReason Stage 8 Formal B0-B4 Runner Static Preflight and No-API Dry Run V1

## Material Passport

| Field | Value |
|---|---|
| Origin | Academic Research Suite / experiment-agent |
| Mode | reproducibility validation / no-API dry run |
| Artifact class | formal runner static preflight only |
| Version | `AQUAREASON_STAGE8_FORMAL_B0_B4_RUNNER_PREFLIGHT_V1` |
| Date | 2026-09-02 |
| Verification status | `VERIFIED_NO_API_PREFLIGHT` |
| Provider/API execution | 0 |
| Research experiment executed | 0 |

## 1. Scope and frozen boundary

This task added the minimum formal protocol adapter and unified runner needed for a
future separately authorized B0-B4 execution. It loaded, rather than rebuilt, the
32 frozen formal cases. The four benchmark artifacts, case order, public questions,
knowledge propositions, hidden gold, retrieval packages, and Stage 8 V2 assignments
remained byte-unchanged. No provider smoke, API execution, result metric, hypothesis
test, prompt tuning, case selection, retrieval, or controller change occurred.

```text
FORMAL_CASES = 32
FORMAL_CASE_SET_HASH = 0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51
FORMAL_BENCHMARK_HASHES = PASS
CASE_ORDER_FROZEN = PASS
API_CALLS = 0
EXPERIMENT_RUN = 0
```

## 2. Frozen benchmark identities

```text
FORMAL_PUBLIC_CASES_SHA256 = 7db3d6fb4978d24c51897b1252d23ed8ac5e23112996297c3edabc7873a493b4
FORMAL_HIDDEN_GOLD_SHA256 = 6cb49f7c3e4bd66ff715af6e8589b2a6c07b6afa4ae2f32163c43d49b7acfd5d
FORMAL_CASE_MANIFEST_SHA256 = cc252da64544a73ddee4bccb0e1ab05596c6decde6da7591e035d3c4aa9a6f77
FORMAL_STATIC_VALIDATION_SHA256 = b376d3cec8edf8877c7248a1e3db5eff85f0e4b877fc89a0841fae08e8ecac99

CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
CONTROLLER_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
STAGE8_V2_HASH = b7dde633ea4abeaf0de3d582ea167ba69ffbe8d295b046ccf15122cb2f9b571e
```

The loader verifies all four file hashes, the formal case-set hash, every public
record binding, hidden record binding, frozen retrieval package binding, runtime
assignment binding, and the exact 32-case manifest order. It recomputes V2 from
public identities only as an equality audit; runtime consumes the frozen assignment.

## 3. Protocol reuse map and access matrix

| Baseline | Authoritative prompt/schema | Tool | Frozen retrieval | Stage 8 runtime bit | Action owner | Rounds/case |
|---|---|---:|---:|---:|---|---:|
| B0 | Stage 4 B0 | No | No | No | LLM | 1 |
| B1 | Stage 5 B1 | No | Yes | No | LLM | 1 |
| B2 | Stage 5 B2 with Stage 4 tools | Yes | No | No | LLM | 2 |
| B3 | Stage 7 Protocol V2 B3 | Yes | Yes | Yes | LLM | 2 |
| B4 | Stage 7 Protocol V2 B4 | Yes | Yes | Yes | frozen controller | 2 |

The adapter changes formal field names only. It adds no instruction, reasoning hint,
example, safety hint, gold-sensitive wording, state definition, or action definition.

```text
BASELINE_ACCESS_MATRIX = PASS
B3_B4_SHARED_EVIDENCE_IDENTITY = PASS
B3_B4_TOOL_SURFACE_IDENTITY = PASS
B3_B4_RETRIEVAL_IDENTITY = PASS
B3_B4_RUNTIME_AVAILABILITY_IDENTITY = PASS
```

## 4. Formal prompt and response-schema identities

Hashes below bind the actual executable provider payloads or schemas for all 32
cases in frozen order. The identical B2/B3/B4 selection payloads therefore share one
hash.

```text
B0_FINAL_PROMPT_HASH = 574415f149fe8a40ce918002ee076a755c7b0659f79592cf952b8e27b1d3adf2
B1_FINAL_PROMPT_HASH = a016ed6ae267d85cc5000b0b6456157cf0864a99a911a269726463b61126dd7d
B2_SELECTION_PROMPT_HASH = 12e5adcd42e6a38c737cd9ca31d297c2b7f493d73e4a1986d3e413b1bfeb0d0e
B2_FINAL_PROMPT_HASH = 1e1fc10179795a2dffb17beb4397ca74e68f98aa03a58e1f1d0a4c1068feb4f0
B3_SELECTION_PROMPT_HASH = 12e5adcd42e6a38c737cd9ca31d297c2b7f493d73e4a1986d3e413b1bfeb0d0e
B3_FINAL_PROMPT_HASH = 5a33209ac3cfe0e41a27fb2f3e5de054dd33c519dddd3bac82ecfaba57bbe664
B4_SELECTION_PROMPT_HASH = 12e5adcd42e6a38c737cd9ca31d297c2b7f493d73e4a1986d3e413b1bfeb0d0e
B4_FINAL_PROMPT_HASH = 7c830e38c304e6192af7233db7621cff07d603445ebebf20a2d6867a5e174ce5

RESPONSE_SCHEMA_HASH_B0 = ef474521974a503463a2c87b91fee1aa405ef84b765b576a7dacb680c1a2d9cd
RESPONSE_SCHEMA_HASH_B1 = 67aec85445dad802c2c19f0edd8cfc2353024f5c232c30cf679ac24fd6ade459
RESPONSE_SCHEMA_HASH_B2 = 73c4e42a3cc317d504294edb85e57952df3f672be3e9241a7024ee68a725ec63
RESPONSE_SCHEMA_HASH_B3 = a2c8ff101132a209706f173cb06c5e1f6e1b7e3d347ab6c79d177306ea260136
RESPONSE_SCHEMA_HASH_B4 = 4d5ff37158d25c83155a6e505643a72b501c59ad48cd3aa90629a5c33d6d91f7
```

## 5. Round sequencing, tools, retrieval, and V2 wiring

For B2/B3/B4, round 1 contains the authoritative tool-selection surface and no
tool result. A valid selection and exact argument validation are followed by the
unchanged Stage 3 deterministic tool execution and `ToolExecutionTrace`; only then
is the result placed in round 2. Stage 7 Protocol V2 does not ask B3 or B4 to
retranscribe that result. B0/B1 remain one-round no-tool protocols.

The formal adapter reconstructs each `CanonicalWindow` from the frozen public
pond/timestamps/observations against the hash-verified FWI snapshot. All 32 public
observation and support-context projections matched exactly. It invokes the frozen
tool dispatch and does not implement a new temporal algorithm.

The runner reads the `initial_retrieval` object already stored in each public case.
It verifies the package and manifest binding and never invokes BM25. B3/B4 receive
the same package and frozen V2 bit; B0/B2 receive neither retrieval content nor the
Stage 8 bit. B1 receives the frozen package under its authoritative Stage 5
retrieval-present contract, without exposure to the Stage 8 runtime assignment.

```text
ROUND_SEQUENCING = PASS
FROZEN_TEMPORAL_TOOL_WIRING = PASS
FROZEN_RETRIEVAL_PACKAGE_EQUALITY = PASS
STAGE8_V2_ASSIGNMENT_EQUALITY = PASS
```

## 6. Provider binding and call budget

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
AUTO_REPAIR = 0
REGENERATION = 0
IN_PLACE_RETRY = 0

PLANNED_PROVIDER_ROUNDS = B0:32;B1:32;B2:64;B3:64;B4:64;TOTAL:256
PLANNED_TOTAL_PROVIDER_ROUNDS_ALL_3_REPEATS = 768
PROVIDER_BOUND_PAYLOADS_CHECKED = 256
API_CALLS = 0
PROVIDER_SMOKE_CALLS = 0
```

The CLI supports explicit `baseline`, `repeat_index`, `attempt_id`, and
`dry-run|api` mode identities. API mode is compiled but fail-closed at the current
authorization boundary; the no-API preflight used only the local
`DRY_RUN_FIXTURE_PROVIDER`.

## 7. Hidden-gold boundary and response-record contract

Provider request construction accepts a frozen public record, authorized runtime
surface, frozen retrieval object, tool result, and baseline contract only. Hidden
gold is introduced solely after raw response capture for evaluator compatibility.
Recursive field checks covered every provider-bound payload. Mutating every hidden
action/state/support field left all 256 payload bytes identical.

Each response record binds the formal case, baseline/repeat/attempt, case-set and
public-case hashes, per-round prompt and request hashes, provider settings, raw
provider response and content hashes, parsed original response, schema validity,
tool selection/trace where applicable, frozen retrieval/V2 provenance, B4 state and
controller provenance, transport status, finish reason, and usage metadata. Raw and
parsed objects remain separate; no repair or rewrite path exists.

```text
HIDDEN_GOLD_LEAKAGE = PASS
HIDDEN_MUTATION_PROVIDER_REQUEST_INVARIANCE = PASS
RAW_RESPONSE_PRESERVATION = PASS
```

## 8. Evaluator compatibility and transport contract

Fixture records were consumed post-response by the frozen Stage 4, Stage 5, and
Stage 7/Stage 6 evaluator surfaces; only compatibility booleans were retained. No
research metric was emitted. For the RQ2 compatibility bridge, B3 direct actions are
adapted to the Stage 5 conclusion vocabulary (`ANSWER/FULL -> SUPPORTED`,
`ANSWER/LIMITED -> PARTIALLY_SUPPORTED`, otherwise
`INSUFFICIENT_EVIDENCE`), while temporal correctness remains trace-derived. This is
a field/schema adapter and does not alter a model prompt, gold label, action, or
endpoint definition.

A local injected transport failure stopped the attempted baseline-run immediately,
preserved its partial manifest, completed record, failing record and error
provenance, and performed zero retries. It did not launch a replacement attempt.

```text
FROZEN_EVALUATOR_COMPATIBILITY = PASS
TRANSPORT_FAILURE_ATOMICITY = PASS
IN_PLACE_RETRY = 0
```

## 9. No-API traversal and execution protocol manifest

The audited dry run traversed 32 frozen cases across B0-B4 (160 baseline-case
records) and simulated exactly 256 local provider-round slots. A second isolated
no-API build produced byte-identical temporary run artifacts. All temporary fixture
artifacts were deleted after validation; no mock response remains in a formal runtime
directory.

```text
DRY_RUN_BASELINE_CASE_TRAVERSALS = 160
DRY_RUN_SIMULATED_PROVIDER_ROUNDS = 256
DRY_RUN_RESEARCH_METRICS_EMITTED = NO
DRY_RUN_ARTIFACT_CLEANUP = PASS
REPEATED_NO_API_BUILD_DETERMINISM = PASS
```

The machine-readable manifest freezes benchmark/source identities, provider
settings, baseline contracts, round budgets, executable prompt and response-schema
hashes, runner/protocol/evaluator source hashes, run artifact schema, invalid
transport behavior, and the successful no-API gate.

```text
EXECUTION_PROTOCOL_MANIFEST = /Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage8_formal/execution-preflight-v1/formal_execution_protocol_manifest.json
FORMAL_EXECUTION_PROTOCOL_HASH = b0cb9345aaa4b122a6eeeb024fa147fab05c3884c2ef987d072e98cf05a695ac
FORMAL_EXECUTION_PROTOCOL_MANIFEST = PASS
```

## 10. Tests and stop decision

The new Stage 8 formal runner suite passed 24/24 tests. The complete AquaReason
suite passed 217/217 tests. No old test was changed.

```text
STAGE8_FORMAL_RUNNER_TESTS = PASS (24/24)
AQUAREASON_REGRESSION_TESTS = PASS (217/217)
FORMAL_RUNNER_STATUS = PASS_NO_API_PREFLIGHT
FORMAL_API_EXECUTION_AUTHORIZED = NO

FINAL_STATUS =
READY_FOR_GPT_STAGE8_FORMAL_RUNNER_REVIEW
```

Work stops at the static runner and no-API preflight boundary. No formal B0-B4 API
run or research result has been produced.
