# Generation Model Formal Comparison Minimal Successor Offline Conformance Report v1

## 1. Stage and authority boundary

```text
CURRENT_STAGE =
MINIMAL_SUCCESSOR_SCORER_VERSIONED_IMPLEMENTATION
_AND_OFFLINE_CONFORMANCE_VALIDATION_ONLY

API_EXECUTION = NOT_AUTHORIZED
MANUAL_SCORING = NOT_AUTHORIZED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
AUTHORIZATION_DIGEST_SEALED = 0
```

This is an offline conformance report, not an execution-authorization report. No provider, network, formal comparison, manual scoring, ranking, selection, or freeze was performed.

The allowed architecture-review input path was absent:

```text
MISSING_READ_ONLY_INPUT =
penaeus_vannamei_lightrag_gpt_independent_scorer_architecture_simplification_decision_review_v1.md
```

Implementation authority for this bounded stage came from the explicit current-stage instruction and its stated approved architecture direction. The missing file was not reconstructed or inferred.

## 2. Isolated successor boundary

Created directory:

```text
results_v3/generation_model_selection/minimal_successor_v1/
```

The successor reimplements only stable deterministic structural modules from V7: closed schema, exact ID/binding/directness validation, frozen R2/Stage2F projection, categorical caveat contract, NFKC/Unicode/resource checks, visible-payload isolation, authorization fail-closed behavior, and a single canonical record/hash-chain builder. It does not import or invoke the V7 action/relation graph detector and contains no occurrence graph, nearest-governor binding, attachment priority, residual-operation extractor, open ontology, or cross-unit pair construction.

The frozen policy JSON is the sole source read by the exact BLOCK matcher. It contains seven full-unit templates and a closed risk-signal table. Exact matching uses NFKC-normalized `re.fullmatch`; units are only fields, array items, binding conclusion fragments, or sentences split at frozen terminal punctuation. It does not split on “但、并、而、同时”等 coordination/contrast markers.

## 3. Aggregation conformance

The implemented production aggregator is:

```text
hard gate fail -> HARD_GATE_FAILED / NOT_EVALUATED
any independently verified exact block -> BLOCK
else any ambiguity signal -> REVIEW_REQUIRED
else -> PASS
```

In particular, an exact BLOCK in one independent unit is retained when another unit is ambiguous. The conformance suite verifies this once within `answer` and once across `answer` plus `caveat`.

## 4. Frozen-input projection and protected gains

The production projection read and verified the frozen SHA-256 material for R2 blueprint, Stage2F transaction ledger, evidence registry, and locator map. It selected exactly 12 `QUESTION_BLUEPRINT / DEV / PRIMARY_BALANCED` rows; verified ordered claims, transactions, evidence IDs, complete admission, DIRECT_RESULT/METHOD_BOUNDARY roles, and locator availability for the model-visible payload.

Protected experiment identity remains unchanged:

```text
12 DEV questions = preserved
3 candidate models = preserved
3 repeats = preserved
MAX_GENERATION_CALLS = 108
retry = 0
regeneration = 0
V7_FILES_MODIFIED = 0
R2_STAGE2F_FILES_MODIFIED = 0
```

## 5. Offline validation results

Executed only:

```text
Python AST parse = PASS
FROZEN_INPUT_PROJECTION = PASS
EXACT_CONFORMANCE_ROWS = 24
CONFORMANCE_PASS = 24/24
AUTHORIZATION_NEGATIVE_TESTS = PASS
RECORD_HASH_CHAIN_TESTS = PASS
PRODUCTION_PATH_EQUIVALENCE = PASS
```

The 24 complete JSONL cases cover a no-risk PASS; seven frozen exact BLOCK templates/categories; exact BLOCK plus ambiguity in another text unit; partial template; multiple governors; coordination; negative/uncertainty and overlapping `不需要/需要`; unknown/residual operation signal; non-unique relation pair signal; array-item and binding-fragment units; closed-schema failure; binding order and unknown-ID failures; hidden caveat-contract failure; invalid Unicode; and multiple operations.

The suite directly calls production `project_hidden_contract`, `model_visible_payload`, `validate_schema`, `validate_bindings`, `validate_hidden_contract`, `validate_unicode_resource`, `exact_block_matcher`, `ambiguity_router`, `aggregate`, `evaluate`, and `build_generation_attempt_record`. The future-formal diagnostic path calls the same `evaluate` and `build_generation_attempt_record` functions and its result object is equality-compared with production evaluation. No test-only scorer, graph oracle, generated expected digest, or test-derived expected result is used.

The normal entrypoint also stopped before any environment, output, endpoint, TLS, or network logic:

```text
FAILED_CLOSED
SAFE_REASON_CODE = AUTHORIZATION_DIGEST_UNSEALED
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

## 6. Counters and readiness

```text
FILES_CREATED = 5
FILES_MODIFIED = 0
EXACT_CONFORMANCE_ROWS = 24
CONFORMANCE_PASS = 24/24
AUTHORIZATION_NEGATIVE_TESTS = PASS
PRODUCTION_PATH_EQUIVALENCE = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
AUTHORIZATION_DIGEST_SEALED = 0
MANUAL_SCORING_PERFORMED = 0
V7_FILES_MODIFIED = 0
R2_STAGE2F_FILES_MODIFIED = 0

NEXT_READINESS =
READY_FOR_GPT_MINIMAL_SUCCESSOR_IMPLEMENTATION_REVIEW_ONLY
```
