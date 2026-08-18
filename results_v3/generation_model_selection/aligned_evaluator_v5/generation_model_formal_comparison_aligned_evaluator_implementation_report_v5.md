# Generation Model Formal Comparison Aligned Evaluator V5 Implementation Report

## 1. Implementation boundary

```text
IMPLEMENTATION_STATUS = PASS
INDEPENDENT_APPROVAL = NOT_CLAIMED
PATCH_V4 = NO
NEW_VERSION_REQUIRED = YES
REAL_ATTESTATION_CREATED = NO
REAL_SEAL_CREATED = NO
REAL_RELEASE_CREATED = NO
REAL_FROZEN108_EVALUATED = NO
```

This new successor implements only the frozen V2 adapter-compatible raw usage
normalization boundary. It does not modify aligned_evaluator_v4, frozen V2 source
artifacts, evaluator semantics, the safety policy registry, templates, diagnostic
taxonomy, diagnostic reference, source binding, claim behavior, derived-row rebinding,
or atomic publication.

## 2. Candidate creation order and frozen materials

Files 1–6 were finalized and hashed before candidate creation. The immutable V5
candidate was then created with those exact hashes. Package validation and conformance
ran only after files 1–7 became immutable; their hashes remained unchanged afterward.

| Material | SHA-256 |
|---|---|
| runner | `e8a73525a8c90daa50cf1fdf436f5c752d7f952eb37d70273adaee78b471f0f0` |
| contract | `9f29b8c5bb0a99f61512161f23c4c7d2c90d7d7494f1430090bea5744a69d318` |
| finite safety policy | `cd0df37255995ef25ee3ffb5a8c2e04c67b4e5c78adea4281dd08588b58e6569` |
| AE01–AE32 core cases | `dae896a386d73c54894a941ff42dad42b38e578e263fb551efa2a5255a36e93e` |
| diagnostic reference | `402faa2ac9c289ca2ae75f72bd0ee71bf75ffe8c9244f59f904592dcf203c563` |
| OE01–OE21 offline cases | `b831a81d894b1a74f1a5779688e14a25e1c76069be5c30247782163cb5c1648c` |
| immutable package-binding candidate | `b26dd0788b297b0f794d7bbb234e1177e130f6fe6e9f5bfbc2741e446f40b013` |

The candidate keeps `self_approval=false` and
`offline_reevaluation_authorized=false`, binds the exact V4 predecessor identity and
the unchanged frozen V2 core source identity, and declares:

```text
semantic_core_delta_from_v4 = NONE
policy_registry_delta_from_v4 = NONE
diagnostic_reference_delta_from_v4 = NONE
core_conformance_expected_delta_from_v4 = NONE
raw_prevalidation_compatibility_delta_only = true
exact_conformance_count = 32
exact_offline_conformance_count = 21
```

## 3. V2-compatible usage normalization

V5 adds the private `_normalize_v2_usage_guarded()` helper and replaces only the V4
full-object usage equality call site. It:

1. requires raw usage to be an object;
2. requires `prompt_tokens`, `completion_tokens`, and `total_tokens`;
3. applies `int(raw_usage[key])` exactly as the frozen V2 adapter;
4. rejects conversion failure and negative values;
5. requires total tokens to equal prompt plus completion;
6. requires recorded usage to be an exact three-key object whose stored values have
   type exactly `int`, not Boolean;
7. requires normalized usage to equal recorded usage.

All failures are preclaim `RAW_RESPONSE_INVALID`. Provider-specific extra raw fields
may exist but are ignored only for projection equality. Their raw bytes remain
SHA-bound, and the fields do not enter evaluator, summary, scoring, ranking, or model
selection inputs.

Static positive/negative checks covered valid extras, V2-compatible string-to-int
conversion, missing fields, conversion failure, negative values, invalid token sum,
recorded projection mismatch, and Boolean recorded values.

```text
V2_USAGE_NORMALIZATION_EQUIVALENCE = PASS
REQUIRED_USAGE_VALIDATION_PRESERVED = PASS
EXTRA_USAGE_FIELDS_NONAUTHORITATIVE = PASS
```

## 4. OE20 and OE21

OE20 constructs 108 isolated synthetic raw envelopes whose usage objects retain the
three required values and add provider-specific integer/object fields. All raw hashes,
raw index rows, and synthetic authority witnesses are rebuilt in the disposable
fixture. Normalized usage equals the persisted records and the synthetic offline path
passes.

OE21 retains valid extras, changes one required projected value, and adjusts total so
conversion, non-negativity, token-sum, raw SHA, raw index, and synthetic authority
checks all pass. The normalized projection then differs from the persisted record. It
returns preclaim `RAW_RESPONSE_INVALID`, with zero evaluator calls and no claim,
staging, or target.

```text
OE20_VALID_USAGE_SUPERSET = PASS
OE21_REQUIRED_USAGE_MISMATCH = PASS
```

## 5. V4-to-V5 semantic and orchestration equivalence

AST comparison passed for `_evaluate_core`, `_run_layer_a`, `_run_layer_b`, and
`_run_layer_c`. Direct AST comparison also passed for candidate-to-seal binding,
release source binding, runtime source equality, durable claim acquisition, full
derived-row rebinding, and authorized atomic execution/publication.

Policy objects are value-equal after removing only `policy_id` and `policy_version`.
The V5 AE01–AE32 file is raw-byte identical to V4. The diagnostic reference is
raw-byte identical to V4. All nine safety templates and seven diagnostics are unchanged;
directness diagnostics remain absent and automatic semantic PASS remains impossible.

```text
V4_V5_SEMANTIC_CORE_EQUIVALENCE = PASS
POLICY_EQUIVALENCE = PASS
CORE_CASES_BYTE_IDENTITY = PASS
DIAGNOSTIC_REFERENCE_BYTE_IDENTITY = PASS
SOURCE_BINDING_EQUIVALENCE = PASS
DURABLE_CLAIM_EQUIVALENCE = PASS
DERIVED_ROW_REBINDING_EQUIVALENCE = PASS
ATOMIC_PUBLICATION_EQUIVALENCE = PASS
```

## 6. Conformance results

```text
PACKAGE_VALIDATION = PASS
CORE_CONFORMANCE = 32/32 PASS
OFFLINE_CONFORMANCE = 21/21 PASS
TOTAL_CONFORMANCE = 53/53 PASS

CORE_RESULT_SHA256 = 490a96e7b0deecd4c07b62fe1072c01bb00a0a69e7f215e3d0a30fa197b2ded4
OFFLINE_RESULT_SHA256 = 299d73bad00a4324b8da0f1ed887ae762827258352662753f6252654f512ccb1

NEGATIVE_MUTATION_TESTS = 3/3 PASS
DETERMINISM_CHECK = PASS
OFFLINE_ENTRY_FAIL_CLOSED = PASS
EXACTLY_ONCE_CHECK = PASS
ATOMIC_PUBLICATION_CHECK = PASS
FILESYSTEM_INTEGRITY_CHECK = PASS
V4_FROZEN_PRESERVATION = PASS
```

All OE authority, source, raw, claim, staging, and output artifacts existed only in
automatically removed isolated temporary trees. No real V5 attestation, seal, release,
claim, or target was created.

## 7. Prohibitions and stop point

No API or network request was made. No secret, environment credential, FORMAL_TEST
material, or real frozen108 answer content was read. No manual scoring, aggregation,
ranking, winner, model selection, real frozen108 execution, or V4 release reuse
occurred.

Work stops for independent GPT review of the immutable V5 implementation package:

```text
NEXT_READINESS =
READY_FOR_GPT_V5_IMPLEMENTATION_INDEPENDENT_REVIEW_ONLY
```
