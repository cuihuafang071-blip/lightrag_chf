# Generation Model Formal Comparison Aligned Evaluator v4 — Implementation Report

## 1. Implementation boundary

```text
IMPLEMENTATION_STATUS = PASS
INDEPENDENT_APPROVAL = NOT_CLAIMED
REAL_ATTESTATION_CREATED = NO
REAL_SEAL_CREATED = NO
REAL_RELEASE_CREATED = NO
REAL_FROZEN108_EVALUATED = NO
```

This new successor implements only P0-1 candidate/seal/release/runtime exact core-source binding, P0-2 crash-durable claim-parent fsync, and P0-3 full staged derived-row rebinding. It does not modify aligned_evaluator_v3, evaluator semantics, the policy registry, or the diagnostic reference.

## 2. Frozen candidate-bound materials

| Material | SHA-256 |
|---|---|
| runner | `d6420d7163ced771ccb3de030e354a3940b59eac251c5ebac68af8b8d4021ae7` |
| contract | `ed50141feff9013c94939b985d22db591f309ce5c192b2178aea0e548028c49b` |
| finite safety policy | `998d6be769a2b6e00dea859d50cee2065425f290411057180cdf048650604c74` |
| AE01–AE32 core cases | `dae896a386d73c54894a941ff42dad42b38e578e263fb551efa2a5255a36e93e` |
| diagnostic reference | `402faa2ac9c289ca2ae75f72bd0ee71bf75ffe8c9244f59f904592dcf203c563` |
| OE01–OE19 offline cases | `3a6df8832a1c59a8f490fa1fb13f558d3ce345cc04f7544317ad3b33603d8214` |
| immutable package-binding candidate | `6f1de58dedd02ec1eb6892337e5fcfe80a8c63af88ec3a2acf888a6cf635a10f` |

Files 1–6 were finalized and hashed before candidate creation. The immutable candidate was then created with those exact hashes. No candidate-bound file was modified after candidate creation.

## 3. P0-1 exact source binding

The candidate contains the closed twelve-entry `core_v2_source_identity`. The seal and release schemas separately carry the same core object, while `run_manifest` and the four R2/Stage2F materials are confined to `supplemental_source_materials`.

The guarded offline entry now executes, before claim acquisition:

```text
_validate_candidate_to_seal_source_binding()
_validate_release_source_binding()
_compute_runtime_core_v2_source_identity()
_validate_runtime_source_equality()
```

The enforced invariant is:

```text
CANDIDATE == SEAL == RELEASE == RUNTIME SNAPSHOT
```

OE17 supplied an internally valid alternate source B to seal and release while the candidate froze source A. It failed before claim with `CANDIDATE_SEAL_SOURCE_BINDING_INVALID`; claim, staging, target, and evaluation were absent.

## 4. P0-2 crash-durable claim

The exclusive claim path now requires complete write, flush, claim-file fsync, successful close, exact parent-directory open/fsync/close, and only then staging creation and schedule index 1 evaluation.

Exclusive open success is the irrevocable consumption point. Every later claim write/durability failure returns `RELEASE_CLAIM_DURABILITY_FAILED`; the claim is retained, target and staging remain absent, and the release is not retried or reused.

OE18 injected parent-directory fsync failure after claim-file fsync. It observed the required failure, retained claim, no staging or target, and a second invocation returned `RELEASE_ALREADY_CONSUMED`.

## 5. P0-3 full derived-row rebinding

`_validate_derived_row_against_source_and_authority()` now revalidates every staged row against its source record, raw-index row, and the closed nine-hash authority context. It checks source schedule/model/question/repeat/run/hash identity, raw-response hash, Layer A closed vector and reason, Layer B closed template shape and reason, Layer C closed seven-code taxonomy and deterministic order, authoritative disposition/reason, previous hash, and recomputed record hash.

The validator exact-compares all evaluation fields with the in-memory output of the row's sole `_evaluate_core()` call. It does not invoke the evaluator a second time.

OE19 altered a staged `question_id`, recomputed the complete downstream hash chain, and rebuilt the summary so the files were internally self-consistent. Full rebinding rejected it with `DERIVED_RECORDS_INVALID`; the claim remained and no target was published.

## 6. Semantic and material equivalence

AST comparison of `_evaluate_core`, `_run_layer_a`, `_run_layer_b`, and `_run_layer_c` against v3 passed. The policy objects were exactly equal after removing only `policy_id` and `policy_version`; all nine templates, categories, patterns, reasons, normalization, numeric slots, and prohibitions were unchanged.

The AE01–AE32 JSONL is raw-byte identical to v3. The diagnostic reference is raw-byte identical to v3 with the same SHA-256. Directness diagnostics remain absent, the seven active diagnostics are unchanged, and automatic semantic `PASS` remains impossible.

```text
V3_V4_SEMANTIC_CORE_EQUIVALENCE = PASS
POLICY_EQUIVALENCE = PASS
DIAGNOSTIC_REFERENCE_BYTE_IDENTITY = PASS
```

## 7. Conformance results

```text
PACKAGE_VALIDATION = PASS
CORE_CONFORMANCE = 32/32 PASS
OFFLINE_CONFORMANCE = 19/19 PASS
TOTAL_CONFORMANCE = 51/51 PASS

CORE_RESULT_SHA256 = 490a96e7b0deecd4c07b62fe1072c01bb00a0a69e7f215e3d0a30fa197b2ded4
OFFLINE_RESULT_SHA256 = 4715c82bfe03651bc4ddd3fb317a573818d4b0a76f087e7e60fe09dd84db67ae

OE17_SOURCE_SUBSTITUTION_GUARD = PASS
OE18_CLAIM_DURABILITY_GUARD = PASS
OE19_DERIVED_REBINDING_GUARD = PASS

EXACTLY_ONCE_CHECK = PASS
ATOMIC_PUBLICATION_CHECK = PASS
FILESYSTEM_INTEGRITY_CHECK = PASS
V3_FROZEN_PRESERVATION = PASS
```

All OE authority, source, raw-response, claim, staging, and target artifacts existed only in automatically removed isolated temporary trees. The real package remained fail closed because no real v4 attestation, seal, or release exists.

## 8. Prohibitions and stop point

No API or network request was made. No secret, environment credential, prohibited formal-test material, or real frozen108 semantic content was read. No manual scoring, ranking, model selection, real release claim, or derived formal output was created.

Work stops for independent GPT review of the immutable v4 implementation package:

```text
NEXT_READINESS =
READY_FOR_GPT_ALIGNED_EVALUATOR_V4_IMPLEMENTATION_INDEPENDENT_REVIEW_ONLY
```
