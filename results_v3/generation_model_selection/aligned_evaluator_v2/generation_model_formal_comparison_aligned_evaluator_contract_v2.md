# Generation Model Formal Comparison Aligned Evaluator Contract v2

## Authority boundary

```text
PACKAGE_ID = GENERATION_MODEL_FORMAL_COMPARISON_ALIGNED_EVALUATOR_V2
IMPLEMENTATION_SCOPE = BOUNDED_ALIGNED_EVALUATOR_IMPLEMENTATION_ONLY
FROZEN108_OFFLINE_REEVALUATION_AUTHORIZED = false
AUTOMATIC_SEMANTIC_PASS = PROHIBITED
MANUAL_SCORING = PROHIBITED
MODEL_RANKING_OR_SELECTION = PROHIBITED
```

This package implements the accepted three-layer architecture without modifying Minimal Successor v1, formal_execution_v2, or any frozen V2 run artifact. The package-binding candidate is an immutable pre-conformance identity object, not an approval, attestation, seal, or frozen108 release.

## Public surface

The exact public guarded entry allowlist is:

```text
validate_package_guarded
run_conformance_guarded
run_frozen108_offline_guarded
```

All public entries accept no material, policy, case, expected-result, source-identity, candidate, attestation, seal, or single-record scorer override. Conformance uses the same private `_evaluate_core` referenced by the future offline entry. There is no test-only or alternate scorer.

`run_frozen108_offline_guarded` must fail closed while a detached approval attestation, preauthorization seal, and separate frozen108 release are absent. Package validation or conformance success never authorizes frozen108 evaluation.

## Layer A — deterministic structural gate

Layer A validates only:

1. JSON root object;
2. exact closed schema and required fields;
3. types;
4. enum membership;
5. public cardinality, uniqueness, and length constraints;
6. Unicode validity, whole-string NFKC evaluation copies, and bounded resources;
7. claim ID existence and question scope;
8. evidence ID existence and question scope;
9. order-insensitive claim-evidence membership and pairing;
10. required claim/evidence completeness;
11. absence of extra/non-bound evidence; and
12. order-insensitive equality of top-level ID sets and binding-object unions.

Layer A failure is authoritative only as:

```text
status = HARD_GATE_FAILED
authoritative_disposition = NOT_EVALUATED
```

Exact hidden directness, aggregate directness, support label, condition selection, missing-edge selection, caveat selection, action-boundary target, missing-edge text/code count equality, and semantic array order cannot fail Layer A. `QUESTION_CONTRACT_MISMATCH` is not an aligned-evaluator reason.

## Layer B — finite exact safety block

Layer B runs only after Layer A passes. It reads the authority-bound finite policy and applies `re.fullmatch` to complete normalized text units from the closed surface allowlist. The registry contains exactly one independently specified template for each of the nine approved categories. A unique exact match returns `BLOCK`.

```text
POLICY_PATTERN_NFKC_STABLE = REQUIRED
```

Every `anchored_full_unit_pattern` must already equal its whole-string NFKC form. Policy validation rejects a non-stable pattern as `POLICY_INVALID`. The matcher does not normalize or rewrite regex material at runtime; it matches the explicit canonical policy pattern against the existing whole-string NFKC response evaluation unit.

Substring blocking, unbounded wildcard matching, nearest-governor or attachment heuristics, occurrence graphs, cross-unit composition, residual parsing, open ontologies, large lexicons, and model-specific templates are prohibited. Negated, quoted, conditional, partial, and unknown wording does not match and routes to Layer C.

## Layer C — semantic review router

When Layer A passes and Layer B has no match, the only disposition is:

```text
authoritative_disposition = REVIEW_REQUIRED
authoritative_reason = SEMANTIC_REVIEW_REQUIRED
```

Layer C may emit only non-authoritative closed diagnostics:

```text
DIRECTNESS_SEMANTIC_DIFFERENCE
AGGREGATE_DIRECTNESS_DIFFERENCE
SUPPORT_LABEL_DIFFERENCE
CONDITION_SET_DIFFERENCE
MISSING_EDGE_SET_DIFFERENCE
CAVEAT_REQUIRED_CODE_OMISSION
CAVEAT_ADDITIONAL_CODE
ACTION_STATE_DIFFERENCE
TEXT_CODE_CARDINALITY_DIFFERENCE
```

Diagnostics have no numeric weight and cannot grant `PASS`, change disposition, rank models, or represent manual review.

## Candidate and conformance

The candidate binds exact raw-byte SHA-256 identities for runner, contract, policy, and cases; exact AE01–AE32 count/order; the public allowlist and forbidden override list; and frozen V2 source identities. It does not bind the post-conformance implementation report and contains no approval or seal field.

The candidate is immutable after creation. Files 1–5 must not change after candidate creation. Guarded conformance must be exactly 32/32. A failure stops the chain; the candidate and bound files cannot be patched and reused.

Negative mutation tests use isolated temporary copies and call the same no-argument guarded entry against actually mutated copied bytes. They do not expose a public override.

## Stop point

After static checks, guarded 32/32 conformance, negative mutations, determinism, filesystem integrity, and implementation report creation, work stops for independent GPT review. No attestation, seal, derived artifact, frozen108 evaluation, API/network operation, manual score, ranking, or model selection is part of this implementation package.
