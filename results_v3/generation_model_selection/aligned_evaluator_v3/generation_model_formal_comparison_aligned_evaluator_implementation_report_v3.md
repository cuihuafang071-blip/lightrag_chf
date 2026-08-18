# Generation Model Formal Comparison Aligned Evaluator v3 — Implementation Report

## 1. Implementation boundary

```text
CURRENT_STAGE = BOUNDED_ALIGNED_EVALUATOR_OFFLINE_ENTRY_SUCCESSOR_IMPLEMENTATION_ONLY
IMPLEMENTATION_STATUS = PASS
INDEPENDENT_APPROVAL = NOT_CLAIMED
REAL_FROZEN108_OFFLINE_REEVALUATION_AUTHORIZED = NO
```

Exactly eight authorized core files were created in the new `aligned_evaluator_v3` directory. No aligned_evaluator_v1/v2, Minimal Successor, formal_execution_v2, frozen run, prompt, schema, execution package, or raw provider-response artifact was modified. No API, network, secret, manual-scoring, ranking, or selection operation occurred.

## 2. Frozen candidate-bound materials

| Material | Raw-byte SHA-256 |
|---|---|
| runner | `e578fdd4e2da7d8aa36e9f2c70b504bbd2bdba5f0c080db153a2852bf47fd355` |
| contract | `27230bf1f8a2049acca35253b48d065c7cea353e6a9b488ac2ef2c548f7de437` |
| finite safety policy | `bec701358a306dd095ea7db18d3548a8c9f6aa29a6dc54d3552269976bdead2d` |
| AE01–AE32 cases | `dae896a386d73c54894a941ff42dad42b38e578e263fb551efa2a5255a36e93e` |
| diagnostic reference | `402faa2ac9c289ca2ae75f72bd0ee71bf75ffe8c9244f59f904592dcf203c563` |
| OE01–OE16 cases | `ec19b9a43be00a7bf1652607ddd95725ca030f6dcf5ba22359625fe67c8075c4` |
| immutable package-binding candidate | `2e48819e4608ce239284c332d6bb5580061fb39af07b141500957b668b3d9753` |

Files 1–6 were frozen before candidate creation. The candidate was then created with those exact hashes and was not modified. All six candidate bindings were rehashed after conformance and passed.

## 3. v2 semantic-core equivalence

Static AST comparison established exact equality for `_run_layer_a`, `_run_layer_b`, and `_evaluate_core`. The policy registry is value-identical to v2 after removing version identity fields: the same nine categories, templates, numeric slots, surfaces, terminators, normalization, and forbidden matcher features are retained.

Layer C authoritative behavior remains `REVIEW_REQUIRED / SEMANTIC_REVIEW_REQUIRED` after Layer A pass and Layer B no-match. The sole approved delta is omission of `DIRECTNESS_SEMANTIC_DIFFERENCE` and `AGGREGATE_DIRECTNESS_DIFFERENCE`; AE10 and AE11 preserve routing while expecting no directness diagnostic. No automatic semantic `PASS` is representable.

```text
V2_SEMANTIC_CORE_EQUIVALENCE = PASS
DIRECTNESS_DIAGNOSTICS_PRESENT = NO
```

## 4. Diagnostic-reference rebuild

The stored reference is canonical JSON plus one LF and binds the four exact R2/Stage2F provenance materials. OE01 rebuilt all 12 fixed question rows from those sources, validated transaction/claim/evidence/locator closure, and required byte/value equality before evaluating the synthetic records. The active fields are support, condition, missing-edge, required caveat, and action boundary only; text/code cardinality remains output-internal.

```text
DIAGNOSTIC_REFERENCE_REBUILD = PASS
REFERENCE_QUESTION_COUNT = 12
DIRECTNESS_REFERENCE_FIELDS = OMITTED
```

## 5. Guarded conformance results

The final no-override public conformance entry returned:

```text
CORE_CONFORMANCE = 32/32 PASS
CORE_RESULT_SHA256 = 490a96e7b0deecd4c07b62fe1072c01bb00a0a69e7f215e3d0a30fa197b2ded4
OFFLINE_CONFORMANCE = 16/16 PASS
OFFLINE_RESULT_SHA256 = d96cdd4060d648dab958b330d6b319987e764a025ce9d87b8bfb884ef146cd12
NEGATIVE_CORE_MATERIAL_MUTATIONS = 3/3 PASS
DETERMINISM = PASS
FILESYSTEM_INTEGRITY = PASS
```

OE01 and OE16 each exercised the same public `run_frozen108_offline_guarded()` against isolated deterministic 108-record fixtures. OE02–OE15 covered closed authority validation, source schedule/record order, duplicate raw paths, raw/parsed identity, reference drift, output target/claim exclusion, postclaim evaluator failure, and staged record/summary tampering.

Exactly-once and failure semantics passed: preclaim failures left neither claim nor target; postclaim failures retained the exclusive claim, removed staging, and exposed no target; success published exactly two verified artifacts by same-filesystem atomic directory rename; second invocation failed `RELEASE_ALREADY_CONSUMED`.

```text
NEGATIVE_AUTHORITY_SOURCE_RAW_TESTS = PASS
EXACTLY_ONCE_CHECK = PASS
ATOMIC_PUBLICATION_CHECK = PASS
```

## 6. Real-entry fail-closed result

The real package has no attestation, preauthorization seal, or frozen108 release. Calling the real offline entry stopped at:

```text
OFFLINE_REEVALUATION_NOT_AUTHORIZED
```

It did not validate real raw response contents, create a release claim, stage or publish output, or evaluate any real frozen record. All authority/source/raw/output materials used by OE01–OE16 existed only inside automatically removed temporary trees.

```text
REAL_ATTESTATION_CREATED = NO
REAL_SEAL_CREATED = NO
REAL_RELEASE_CREATED = NO
REAL_RELEASE_CLAIM_CREATED = NO
REAL_DERIVED_OUTPUT_CREATED = NO
REAL_FROZEN108_EVALUATED = NO
```

## 7. Preservation verification and stop point

All six exact predecessor-v2 hashes in the candidate were revalidated after conformance. The execution package, generation record chain, raw index, and completion-status hashes also matched their frozen candidate values. The conformance integrity snapshot detected no mutation of files 1–7 or the bound source identities. No FORMAL_TEST or real raw provider-response semantics were read.

```text
V1_V2_FROZEN_SOURCE_PRESERVATION = PASS
CORE_FILES_CREATED = 8
NEXT_READINESS = READY_FOR_GPT_ALIGNED_EVALUATOR_V3_IMPLEMENTATION_INDEPENDENT_REVIEW_ONLY
```

Work stops here. This report is not an approval, seal, or release and does not authorize frozen108 offline re-evaluation.
