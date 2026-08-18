# Generation Model Formal Comparison Minimal Successor Contract v1

## Stage and authority

```text
CURRENT_STAGE =
MINIMAL_SUCCESSOR_PUBLIC_GUARD_OVERRIDE
_BOUNDED_CORRECTION_ONLY

API_EXECUTION = NOT_AUTHORIZED
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
AUTHORIZATION_DIGEST = UNSEALED_ZERO_DIGEST
retry = 0
regeneration = 0
```

This isolated successor implements the reviewed Decision v2 only. It does not modify or invoke V7, add semantic policy material, or implement a provider/execution adapter. Provider, scheduler, network, and formal 108-call runtime behavior remain outside this package and are not claimed equivalent.

## Deterministic hard gates

The evaluator validates, in order: frozen-input projection and model-visible payload equality; the closed 12-field public response schema; formal ID existence/order and claim-evidence binding; the 16-row directness exact map and allowed evidence scope; mechanically projected hidden categorical/caveat/action contracts; whole-string NFKC, invalid Unicode and resource limits. A failure returns:

```text
HARD_GATE_FAILED / NOT_EVALUATED
```

No hard-gate failure is converted to `PASS`, `BLOCK`, or `REVIEW_REQUIRED`.

## Mechanical hidden projection

The hidden contract is independently reconstructed from the frozen R2 `QUESTION_BLUEPRINT` categorical and ID fields plus the Stage2F ledger/registry/locator bindings. The projection covers support level, required conditions, missing edges, required/optional/prohibited caveats, action boundary, allowed claim/evidence/transaction IDs, and binding contracts. The independently projected rows are ordered-exact compared with the embedded rows. Any categorical, action, caveat, or ID difference fails closed as:

```text
HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH
```

The embedded expected row is never returned as the projection result.

## Model-visible payload equality

The model-visible payload has exactly these three top-level keys:

```text
formal_evidence_transactions
output_schema
question_visible_input
```

For each frozen question it contains the formal claim/source/evidence/transaction IDs; complete applicability conditions; the ordered `DIRECT_RESULT` and `METHOD_BOUNDARY` evidence; and the complete closed 12-field public JSON schema, including the closed binding object, field types, enumerations, and array limits. The validator compares these values mechanically with frozen R2 and Stage2F inputs. Successor scoring policy must not change model-visible input semantics.

## Semantic policy boundary

Text units are only field, array item, binding conclusion fragment, or a sentence delimited by the policy's frozen terminal punctuation. Coordination and contrast terms never split a unit. Exact BLOCK uses `re.fullmatch` against exactly one frozen policy row and never uses substring governors, distance, attachment priority, an open ontology, residual extraction, or cross-unit pair composition.

The existing ambiguity detector is retained only as a diagnostic generator after authoritative disposition already equals `REVIEW_REQUIRED`. Its signals cannot grant `PASS` or `BLOCK`, cannot change disposition or authoritative reason, and cannot enter ranking or selection.

For hard-gate-valid output, aggregation is exactly:

```text
any independently verified exact prohibited block -> BLOCK
else -> REVIEW_REQUIRED
```

Unknown and ordinary safe-looking free text cannot automatically `PASS`. Exact BLOCK precedence is retained. Ambiguity diagnostics are computed only for the final `REVIEW_REQUIRED` branch and are non-authoritative.

## Unicode and resource contract

Normalization is whole-string NFKC. Invalid scalar values, forbidden controls/noncharacters, and any Unicode `M*` mark lacking a preceding letter/number base in the current attached token are rejected as `MODEL_OUTPUT_UNICODE_INVALID`; whitespace and punctuation terminate the eligible base. The frozen depth, string, array, and aggregate resource limits remain hard gates.

## Closed generation record and hash chain

`GENERATION_ATTEMPT` is a closed object. Required fields and types cover `record_type`, run/schedule/model/question/repeat identity, input/prompt/schema/parameter hashes, start/end/latency/usage/cost, HTTP/API/model-output status, safe reason, parsed response, automatic gate result, previous-record hash, and record hash. Missing fields, unknown fields, wrong types, invalid hashes, or an invalid previous-record link are rejected. Offline conformance and the future formal diagnostic facade call the same guarded evaluator and the same private record builder. Raw parsed model response content is preserved unchanged. No test-only scorer or builder is permitted.

## Independent package authority and guarded facade

Expected package identity comes only from the separate, non-self-referential material:

```text
generation_model_formal_comparison_minimal_successor_package_binding_authority_v1.json
APPROVAL_STATUS = PENDING_GPT_INDEPENDENT_APPROVAL
```

The authority binds exact raw-byte SHA-256 values for runner, contract, unchanged policy, and conformance cases; exact conformance row count; and the approved guarded-entry allowlist. The runner contains no self-declared expected package hashes. Hash self-consistency is not treated as independent identity proof.

Before using scorer/package material, every approved public path must validate the independent authority structure and then exact package material identity. The approved public surface is exactly:

```text
evaluate_guarded
projection_check_guarded
future_formal_diagnostic_guarded
```

These three public signatures accept no package-material override. Each public call reads the actual package files from disk, validates their exact hashes against the independent authority, fails closed on mismatch, and only then invokes its private core. Therefore the material presented by a formal caller cannot differ from the disk material checked by the common gate:

```text
GUARD_VALIDATED_MATERIAL = ACTUALLY_USED_PACKAGE_MATERIAL
PUBLIC_GUARDED_OVERRIDE_PARAMETER = ABSENT
```

Material override remains available only to the existing private identity-validation helper for isolated mutation tests. It is not in `__all__`, is not reachable through a public guarded facade, and is not a formal execution interface. A separate targeted negative test temporarily mutates the real policy file under `try/finally`, requires all three public entries to return `PACKAGE_MATERIAL_MISMATCH`, restores the original bytes, and verifies the restored exact SHA-256.

The evaluator, projection, payload reconstruction, ambiguity diagnostics, aggregation, and record builder are private/non-formal cores. Python does not make them technically uncallable; direct core use is restricted to isolated unit checks and is not a formal path. Any authority, byte-hash, row-count, case-ID, or allowlist mismatch fails closed before scorer material use.

## Honest shared-core identity boundary

Targeted offline validation may claim only:

```text
SHARED_CORE_FUNCTION_IDENTITY
SHARED_EVALUATOR_RESULT_OBJECT
SHARED_RECORD_BUILDER
```

These labels mean the offline suite and guarded diagnostic facade reference the same in-process private parser/gates/matcher/aggregator/evaluator and record builder behind the common gate, and produce equal result/record objects for the same frozen input. They do not assert provider, scheduler, environment, output transport, network, or full formal-runtime equivalence.

## Frozen experiment protections

The successor verifies, but never modifies, the frozen R2 selector and Stage2F transaction/evidence/locator material. It preserves the 12 DEV questions, 3 candidate models, 3 repeats, 108-call ceiling, formal IDs/binding, hidden projection, Unicode/resource limits, authorization fail-closed mechanism, record/hash-chain, retry=0, and regeneration=0. It does not create execution authorization, seal a digest, call a provider, score manually, rank models, or execute the formal comparison.

## Targeted offline conformance

```text
EXACT_CONFORMANCE_ROWS = 36
```

Each JSONL row independently freezes a complete input, expected hard-gate vector, expected disposition/reason, and expected exact-template, diagnostic, or error marker. Hard-gate failures remain `NOT_EVALUATED`; exact prohibited units remain `BLOCK`; all other hard-gate-valid free text is `REVIEW_REQUIRED`. Existing ambiguity markers remain diagnostic only. The row count remains 36, including a safe-looking text and a lexicon-unknown action that cannot PASS. The suite invokes guarded public paths; direct private-core use is limited to isolated mutation/schema checks. This targeted result is not semantic closure or model-comparison readiness.
