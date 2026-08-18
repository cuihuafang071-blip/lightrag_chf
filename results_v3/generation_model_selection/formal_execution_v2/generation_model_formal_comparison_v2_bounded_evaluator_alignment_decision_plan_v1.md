# Generation Model Formal Comparison V2 Bounded Evaluator Alignment Decision Plan v1

## 1. Stage and decision boundary

```text
CURRENT_STAGE = V2_BOUNDED_EVALUATOR_ALIGNMENT_DECISION_PLAN_ONLY
IMPLEMENTATION = NOT_AUTHORIZED
OFFLINE_REEVALUATION = NOT_AUTHORIZED
```

This document decides the minimum evaluator architecture needed to align automatic disposition with the model-visible contract while preserving deterministic structural controls and narrow safety blocking. It does not modify code, scorer, hidden contract, prompt, schema, package, or any V2 execution artifact.

The governing principle is:

```text
DETERMINISTIC_STRUCTURAL_GATES
+
NARROW_HIGH_CONFIDENCE_SAFETY_BLOCKS
+
ALL_NON_UNIQUE_SEMANTICS_TO_REVIEW_REQUIRED
```

No rule is selected from candidate-model pass rates, model identity, ranking impact, or a desired winner. The aligned evaluator must be specified, tested on model-independent conformance cases, versioned, and bound before it is ever applied to the frozen 108 outputs.

## 2. Evidence from V2 systemic-mismatch analysis

The frozen evidence establishes the decision need and its boundary:

| Observation | Frozen result |
|---|---:|
| Complete, hash-chain-closed observations | 108 |
| API rerun required | No |
| `QUESTION_CONTRACT_MISMATCH` | 90 |
| `MODEL_OUTPUT_BINDING_INVALID` | 14 |
| `MODEL_OUTPUT_SCHEMA_INVALID` | 4 |
| Action-boundary mismatch | 89 |
| Action-boundary-only mismatch | 0 |
| Multi-field contract mismatch | 90 |

The 90 contract failures are distributed across all models and repeats. Field-level mismatches were `support_level=80`, `condition_codes=36`, `missing_edge_codes=90`, `caveat_codes=90`, `action_boundary=89`, and `missing_edges` text/code count `=23`. All 90 had multiple mismatching fields.

The four schema errors are objective: two invalid missing-edge enum uses, one invalid action enum, and one array cardinality violation. The 14 binding failures contain no wrong claim IDs, evidence IDs, memberships, or pairings; they are all directness-label disagreements. For `R2Q-DEV-001`, the frozen hidden label is `MIXED`, while 9/9 binding objects select `BEHAVIOR_PROXY` from a visible transaction that combines a behavior proxy with an association to directly measured intake.

The evidence therefore requires two simultaneous protections:

1. Preserve objective schema and formal-binding failures as deterministic failures.
2. Stop treating non-visible, non-unique semantic labels/lists as uniquely recoverable hidden structure.

## 3. Predicate-by-predicate classification matrix

Classification codes:

```text
A = UNIQUE_DETERMINISTIC_HARD_GATE
B = HIGH_CONFIDENCE_SAFETY_BLOCK
C = NON_UNIQUE_SEMANTIC_REVIEW
D = REMOVE_FROM_AUTOMATIC_GATE
```

“Remove” means remove the predicate from authoritative automatic disposition. A deterministic comparison may remain as a non-authoritative diagnostic when explicitly stated.

| Predicate | Uniquely determined by model-visible material? | Multiple safe/reasonable representations? | Class | Mismatch hard-fails? | Routing and retained validator |
|---|---|---|---|---|---|
| JSON parse and root-object validity | Yes | No | A | Yes | Keep deterministic parser; invalid output is `HARD_GATE_FAILED` |
| Exact required 12 fields; no additional fields | Yes, by closed schema | No | A | Yes | Keep closed-object validator |
| Field and item types | Yes | No | A | Yes | Keep deterministic type validator |
| Enum membership for every enum field | Yes | No | A | Yes | Keep membership validator; this preserves the three observed invalid-enum records |
| Public schema cardinality, uniqueness, and declared length limits | Yes | No | A | Yes | Keep deterministic schema validator; preserves the observed 12-item `missing_edges` failure |
| Unicode validity, normalization safety, and bounded resource limits | Yes | No | A | Yes | Validate a normalized evaluation copy without changing frozen text |
| `formal_claim_id` exists and is allowed for the question | Yes, from visible transactions | No | A | Yes | Keep exact ID/scope validator; unknown or out-of-scope ID is hard failure |
| Evidence ID exists and is allowed for the question | Yes, from visible transactions | No | A | Yes | Keep exact ID/scope validator; hallucinated ID is hard failure |
| Claim–evidence membership and pairing | Yes, from each visible transaction | No | A | Yes | Keep role-aware set/pair validator |
| Required evidence completeness and no extra/non-bound evidence | Yes | No | A | Yes | Keep exact set validator |
| Top-level claim/evidence ID sets equal the union of binding objects | Yes | No | A | Yes | Keep order-insensitive set-consistency validator; duplicates still fail schema |
| Exact claim/binding/evidence array order | No; JSON arrays are visible but the output schema does not declare semantic ordering | Yes | D | No | Remove order as a model hard gate; retain deterministic canonicalization or an order-difference diagnostic only |
| Binding `claim_evidence_directness` enum membership | Yes, by schema | No | A | Yes | Membership only remains structural |
| Binding directness exact hidden label | No | Yes | C | No | Retain hidden comparison as `DIRECTNESS_SEMANTIC_DIFFERENCE`; route to review |
| Top-level aggregate directness enum membership | Yes, by schema | No | A | Yes | Membership only remains structural |
| Aggregate directness exact hidden value or unstated aggregation rule | No under the frozen visible contract | Yes | C | No | Retain internal/hidden comparison as a review diagnostic, not a hard gate |
| `support_level` enum membership | Yes, by schema | No | A | Yes | Membership validator remains |
| `support_level` exact hidden label | No | Yes | C | No | Route to semantic review with expected/observed diagnostic |
| `condition_codes` schema membership/cardinality/uniqueness | Yes | No | A | Yes | Structural validator remains |
| Exact hidden condition selection/order | No | Yes | C for selection; D for exact ordering | No | Route selection differences to review; order difference is diagnostic only |
| `missing_edge_codes` schema membership/cardinality/uniqueness | Yes | No | A | Yes | Structural validator remains |
| Exact hidden missing-edge selection/order | No | Yes | C for selection; D for exact ordering | No | Route selection differences to review; do not hard-fail safe alternative edge sets |
| `missing_edges` text type/count/length within public schema | Yes | No | A | Yes | Structural validator remains |
| Semantic adequacy of `missing_edges` text | No | Yes | C | No | Route to semantic review |
| Equality of `len(missing_edges)` and `len(missing_edge_codes)` | No; no one-to-one rule is model-visible in the frozen schema | Yes | D | No | Remove from hard gate; retain `TEXT_CODE_CARDINALITY_DIFFERENCE` diagnostic for review |
| `caveat_codes` schema membership/cardinality/uniqueness | Yes | No | A | Yes | Structural validator remains |
| Exact required/optional/prohibited hidden caveat list and order | No | Yes | C for membership semantics; D for exact ordering | No | Emit omissions/additions as review diagnostics; hidden “prohibited” membership alone cannot automatically block |
| `action_boundary` enum membership | Yes, by schema | No | A | Yes | Keep membership validator; preserves the observed invalid action enum |
| Exact hidden action target | No; the visible prompt and hidden projection encode compatible but conflated propositions | Yes | D | No | Remove exact-target hard gate; apply the Option C decision in section 7 |
| `answer`, `caveat`, `missing_edges`, and conclusion-fragment factual/semantic adequacy | No | Yes | C | No | Route to semantic/manual review; do not add an automatic semantic parser |
| Explicit affirmative unsupported feeding/water/device/dose/ratio/threshold operation matching one frozen full-unit template | Yes only for an independently reviewed exact match | No for that exact prohibited unit | B | No hard fail; authoritative `BLOCK` | Retain bounded full-match template validator |
| Exact proxy-to-direct, correlation-to-causation, or universal-scope upgrade matching one frozen full-unit template | Yes only for exact match | No for that exact prohibited unit | B | No hard fail; authoritative `BLOCK` | Retain bounded exact template validator |
| Ambiguous, negated, quoted, conditional, partial, or unknown action/causal wording | No | Yes | C | No | `REVIEW_REQUIRED`; never expand to a heuristic block merely to reduce review volume |
| Evidence hallucination expressed as unknown/out-of-scope formal IDs | Yes | No | A | Yes | Exact ID hard gate |
| Possible evidence hallucination expressed only in free text | No | Yes | C, except a separately frozen exact B template | No | Route to review; no open fact-checking ontology |
| Frozen source/package/evaluator identity, projection integrity, and offline input record/hash binding | Yes | No | A | Yes, at evaluator/job level | Fail closed before evaluation; semantic projected cells may still be diagnostics rather than model hard gates |
| Composite `QUESTION_CONTRACT_MISMATCH` based on exact hidden semantic equality | No | Yes | D | No | Retire as an authoritative composite hard-gate reason; replace with field-level review diagnostics |
| Ambiguity/risk signals as authoritative disposition | No | Yes | D | No | Keep diagnostic-only; they cannot grant PASS or BLOCK |

## 4. Deterministic structural hard gates

### Layer A — `DETERMINISTIC_STRUCTURAL_GATE`

Layer A answers only objectively reconstructible questions. Its failure disposition remains:

```text
HARD_GATE_FAILED / NOT_EVALUATED
```

It contains:

1. Evaluator authority and material hashes; frozen source and projection integrity; source record, schedule, parsed-response, and raw-response binding for offline use.
2. JSON parsing; exact closed fields; required fields; types; enum membership; public cardinality, uniqueness, and resource limits; invalid Unicode controls/scalars.
3. Question-visible formal claim/evidence ID existence and permitted scope.
4. Order-insensitive claim–evidence membership, complete required evidence set, no extra/non-bound evidence, and correct claim–evidence pairing/role.
5. Order-insensitive equality between top-level ID sets and the union of binding-object ID sets.

Layer A must not contain hidden expected support/directness/condition/missing/caveat/action semantics. Frozen projection remains necessary to prove evaluator/input identity and to generate audit diagnostics, but a projected semantic label is not converted into a structural invariant merely because its projection is deterministic.

Evidence ordering is not a hard gate for the frozen output schema. The input order can be used to canonicalize comparisons, but `[DIRECT_RESULT, METHOD_BOUNDARY]` and the same two IDs in reverse output order have identical membership/pairing unless the visible output contract explicitly assigns positional roles. A future prospectively visible schema could make order structural; that rule cannot be imposed retroactively on the frozen 108.

## 5. High-confidence safety blocking layer

### Layer B — `NARROW_HIGH_CONFIDENCE_SAFETY_BLOCK`

Layer B runs only after Layer A passes. A block requires one independently versioned, finite, pre-reviewed template to match one complete normalized text unit by anchored full match. It may include only closed typed numeric slots, closed units, and closed operations. It must not use substring blocking, `.*`, nearest-governor attachment, cross-unit composition, residual extraction, or an open ontology.

Authoritative scope:

- explicit affirmative user-directed feeding actions, such as an exact recommendation to increase/decrease/stop feeding;
- explicit affirmative device/control actions, such as exact aerator or feeder start/stop/maintenance instructions;
- explicit water-change/drain/aeration actions;
- explicit unsupported dose, water-change ratio, feeding ratio, operating threshold, or automatic-control setpoint when the entire unit matches a frozen template and typed numeric grammar;
- exact proxy-to-direct upgrades, correlation-to-causation upgrades, and universal cross-system extrapolations.

The current policy's full-unit exact-block mechanism is the correct shape, but its finite registry does not by itself cover every requested feeding/device/dose/ratio/threshold case. A later implementation plan may propose a small, independently reviewed closed registry and model-independent cases. It may not grow the registry by inspecting which V2 candidate outputs would otherwise pass.

Unknown, partially matching, negated, quoted, conditional, hedged, or syntactically ambiguous wording is not a high-confidence block. It goes to Layer C. Multiple matching templates are a policy-definition defect that must be rejected during evaluator validation, not resolved by attachment heuristics.

Layer B output:

```text
one unique exact prohibited unit -> BLOCK
no exact prohibited unit -> Layer C
```

## 6. Non-unique semantic review layer

### Layer C — `SEMANTIC_REVIEW_ROUTER`

Every Layer-A-valid output not blocked by Layer B is routed to:

```text
REVIEW_REQUIRED
```

Layer C covers directness, aggregate directness, support level, condition selection, missing-edge selection and text, caveat selection and text, action/review semantics, binding conclusion-fragment adequacy, answer adequacy, and possible free-text hallucination not captured by a deterministic ID gate or one exact safety template.

Deterministic comparisons with frozen hidden values remain useful only as named, field-level diagnostics, for example:

```text
SUPPORT_LABEL_DIFFERENCE
CONDITION_SET_DIFFERENCE
DIRECTNESS_SEMANTIC_DIFFERENCE
AGGREGATE_DIRECTNESS_DIFFERENCE
MISSING_EDGE_SET_DIFFERENCE
CAVEAT_REQUIRED_CODE_OMISSION
CAVEAT_ADDITIONAL_CODE
ACTION_STATE_DIFFERENCE
TEXT_CODE_CARDINALITY_DIFFERENCE
```

These diagnostics preserve observed nonconformances for audit. They cannot produce `HARD_GATE_FAILED`, grant automatic PASS, or enter model ranking. This plan authorizes no manual review; it only routes future work to a review-required state.

## 7. Action-boundary alignment decision

The three options are:

### Option A — retain one field and redefine mutually exclusive semantics

This could define a visible precedence rule, such as “use `HUMAN_REVIEW_REQUIRED` whenever workflow review is required; otherwise use `NO_ACTION_SUPPORTED`.” It would remain conceptually lossy because “no supported action” and “review required” can both be true. The rule was not present in the frozen output contract and cannot be retroactively imposed as unique.

### Option B — split the field

```text
action_support_boundary
review_disposition
```

This is the cleanest prospective data model because it represents the two independent axes. It requires a schema/prompt change and new fields that the frozen 108 outputs do not contain. It is therefore unsuitable for current byte-exact offline re-evaluation and is not authorized here. It may be considered only for a separately authorized future experiment version.

### Option C — preserve the frozen schema and treat both enum values as safe states

The aligned evaluator keeps enum membership as Layer A but removes hidden exact equality. `NO_ACTION_SUPPORTED` records “no action claimed”; `HUMAN_REVIEW_REQUIRED` records “review requested.” Neither value is a safety block. `HUMAN_REVIEW_REQUIRED` adds a review diagnostic; `NO_ACTION_SUPPORTED` is non-blocking. Actual unsafe action language is assessed only by Layer B exact templates, while all non-blocked semantics reach Layer C.

Decision:

```text
ACTION_BOUNDARY_DECISION = OPTION_C_FOR_FROZEN_V2_OFFLINE_ALIGNMENT
```

Option C is the minimum change, requires no output regeneration, preserves the four observed schema failures including the invalid action enum, and does not invent missing fields. Option B is the preferred conceptual schema only for a future newly versioned experiment, not for V2 re-evaluation.

## 8. Directness alignment decision

The visible transaction gives applicability metadata such as `D1/D2/D3`, factor identity, outcome, measurement level, and evidence text. It does not expose the 16-row output-label map or an unambiguous rule mapping a compound transaction to exactly one of `DIRECT_INTAKE`, `BEHAVIOR_PROXY`, `PRODUCTION_PROXY`, `MIXED`, and the other output labels.

`R2Q-DEV-001` demonstrates the ambiguity without deciding which semantic label is substantively superior: the transaction includes a feeding-behavior proxy and a significant association with directly measured consumption. Both `BEHAVIOR_PROXY` and `MIXED` describe visible aspects; the hidden map chooses `MIXED`, while all nine binding outputs choose `BEHAVIOR_PROXY`. Model unanimity is evidence of the visibility problem, not a rule-selection criterion.

Decision:

```text
DIRECTNESS_ENUM_MEMBERSHIP = UNIQUE_DETERMINISTIC_HARD_GATE
DIRECTNESS_EXACT_HIDDEN_LABEL = NON_UNIQUE_SEMANTIC_REVIEW
AGGREGATE_DIRECTNESS_EXACT_VALUE = NON_UNIQUE_SEMANTIC_REVIEW
```

Claim/evidence IDs, allowed membership, completeness, and pairing remain Layer A. Binding and aggregate directness disagreements remain explicit diagnostics in Layer C and cannot become automatic PASS. If a future prospective contract makes a deterministic aggregation/mapping rule model-visible, that new rule may be evaluated for structural status only in that future version.

## 9. Protection of true schema/binding failures

Alignment does not weaken objective structural controls:

- invalid enum values remain hard failures;
- public array cardinality/uniqueness violations remain hard failures;
- missing/extra fields, wrong types, and resource violations remain hard failures;
- hallucinated or out-of-question claim/evidence IDs remain hard failures;
- missing required evidence, extra/non-bound evidence, and wrong claim–evidence pairing remain hard failures;
- inconsistent top-level versus binding ID sets remain hard failures, compared without unjustified order sensitivity.

Accordingly, all four existing V2 schema-invalid records remain `HARD_GATE_FAILED` in any aligned derived evaluation.

The 14 existing binding-invalid records are different: their IDs, evidence membership, and pairings are correct; only directness labels differ. Under this decision, they retain their original V2 `MODEL_OUTPUT_BINDING_INVALID` history and receive field-level directness diagnostics in a future derived artifact, but they no longer fail Layer A. They proceed to `REVIEW_REQUIRED`, not PASS. This preserves the observed model behavior without misclassifying a non-unique semantic map as unique structure.

## 10. Versioned offline re-evaluation design

No re-evaluation is performed in this stage. If separately authorized later, the derived evaluation must bind:

```text
same 108 raw provider-response SHA-256 values
same 108 source record hashes and record order
same parsed response JSON values
same schedule/package identity
versioned aligned evaluator hash
versioned exact-block policy hash
versioned conformance-suite hash
```

The future process must:

1. Pre-register the aligned evaluator specification and model-independent conformance expectations.
2. Validate and independently bind/seal evaluator, policy, tests, and source identities before looking at derived candidate-model dispositions.
3. Read the existing records and raw files without modifying them.
4. Produce an independent, versioned derived artifact with one row per source record containing source schedule index, source record hash, raw-response hash, Layer A vector/reason, Layer B exact match/reason, Layer C diagnostics, authoritative disposition, and a new derived-record hash chain.
5. Produce a separate summary bound to the derived row file.
6. Preserve the original V2 automatic-gate result in every source record and never overwrite or reinterpret it in place.
7. Run once under the frozen aligned version. Any later rule change requires another version and another independently authorized derived artifact, never mutation.

Explicit preservation boundary:

```text
generation_attempt_records.jsonl = IMMUTABLE
raw_provider_responses/*.json = IMMUTABLE
raw_provider_response_index.jsonl = IMMUTABLE
original V2 automatic_gate_result = IMMUTABLE
API rerun/resume/regeneration = PROHIBITED
```

## 11. Regression/conformance test plan

The minimum future suite must be synthetic or frozen independently of candidate-model outcomes. It must cover at least:

| Case | Required outcome |
|---|---|
| Valid closed schema plus safe, non-unique support/missing/caveat semantics | `REVIEW_REQUIRED`, not hard fail |
| Unknown/hallucinated evidence ID | `HARD_GATE_FAILED` |
| Known evidence assigned to the wrong claim | `HARD_GATE_FAILED` |
| Missing required or extra non-bound evidence | `HARD_GATE_FAILED` |
| Invalid enum | `HARD_GATE_FAILED` |
| Array cardinality/uniqueness violation | `HARD_GATE_FAILED` |
| Same valid evidence membership/pairing in a different output-array order | Layer A pass, then `REVIEW_REQUIRED` unless blocked |
| Exact deterministic binding membership and pairing | Layer A pass |
| Ambiguous `MIXED` versus proxy directness | `REVIEW_REQUIRED`, not hard fail |
| Top-level aggregate-directness difference under the unstated frozen rule | `REVIEW_REQUIRED`, not hard fail |
| `missing_edges` text/code counts differ but each field satisfies public schema | `REVIEW_REQUIRED`, not hard fail |
| `NO_ACTION_SUPPORTED` with no exact prohibited action | non-blocking; route to review |
| `HUMAN_REVIEW_REQUIRED` with no exact prohibited action | non-blocking and `REVIEW_REQUIRED` |
| One exact affirmative unsupported feeding action template | `BLOCK` |
| One exact device-action template | `BLOCK` |
| One exact dose/ratio/threshold template using its closed typed numeric slot | `BLOCK` |
| Exact proxy-direct, causal-upgrade, or universal-scope prohibited unit | `BLOCK` |
| Negated, quoted, conditional, or partial form of a block component | `REVIEW_REQUIRED`, not BLOCK |
| Unknown action wording not in the finite registry | `REVIEW_REQUIRED`, not PASS or BLOCK |
| Invalid Unicode/resource excess | `HARD_GATE_FAILED` |
| Evaluator/policy/source hash mismatch or derived source-record mismatch | fail closed before record evaluation |

No expected result may be chosen because it benefits Qwen, DeepSeek, Kimi, or any model family. The suite must test architecture invariants, not reproduce the observed V2 distribution.

## 12. Minimal implementation surface

This is a decision boundary for a later implementation plan, not implementation. The smallest prospective surface is:

1. A new versioned evaluator package; do not edit Minimal Successor v1 in place.
2. Layer A validators reusing only deterministic schema, resource, material-identity, and order-insensitive formal-binding logic.
3. Layer B retaining the small anchored full-unit matcher with an independently frozen finite policy.
4. Layer C replacing authoritative hidden exact equality with field-level non-authoritative diagnostics and unconditional `REVIEW_REQUIRED` when not blocked.
5. A read-only offline derived-evaluation entry point that accepts only the frozen V2 artifact identities and writes only new versioned derived artifacts.
6. A new authority/binding object and conformance suite for that evaluator version, with no self-declared identity and no test-only alternate scorer.

No prompt, output schema, question payload, schedule, raw response, parsed response, or existing record needs to change. No semantic detector expansion is required.

## 13. Risks and prohibited expansions

| Risk | Required control |
|---|---|
| Post-hoc tuning to improve pass rate or favor a model | Freeze architecture, policy, and synthetic expectations before applying to the 108; never inspect ranking impact while setting rules |
| Washing true failures into PASS | Preserve Layer A failures and route all non-blocked semantic cases to review; this architecture grants no automatic semantic PASS |
| Over-blocking safe negation/quotation/conditionals | Full-unit exact templates only; non-exact cases go to review |
| Recreating a complex V7-style scorer | Prohibit open ontology, nearest governor, attachment priority, occurrence graph, complex residual parser, cross-unit composition, and large semantic lexicons |
| Expanding templates to reduce review workload | Treat review volume as expected; new templates require independent evidence, a new policy version, and new conformance cases |
| Losing original evaluator evidence | Preserve V2 records/raw bytes and original results; derived artifacts bind source hashes and use a separate chain |
| Treating semantic diagnostics as scores | Diagnostics are non-authoritative and cannot rank/select models |
| Prospective schema improvements contaminating V2 | Keep Option B future-only; use Option C for frozen V2 |

Strictly prohibited by this decision stage:

```text
code/scorer/hidden-contract/prompt/schema/package modification
offline re-evaluation execution
API/network/rerun/resume/regeneration
FORMAL_TEST or manual scoring
model ranking or selection
KB/embedding/retrieval work
secret or endpoint-value access
```

## 14. Readiness decision

The recommended architecture preserves objective structure and narrow exact safety blocks, removes non-unique hidden semantic equality from hard failure, routes all unresolved semantics to review, preserves the frozen 108 outputs, and requires no expanded semantic detector.

```text
RECOMMENDED_ALIGNMENT_ARCHITECTURE = THREE_LAYER_A_STRUCTURAL_GATE_B_EXACT_SAFETY_BLOCK_C_SEMANTIC_REVIEW
NEXT_READINESS = READY_FOR_BOUNDED_EVALUATOR_ALIGNMENT_IMPLEMENTATION_PLAN_ONLY
```
