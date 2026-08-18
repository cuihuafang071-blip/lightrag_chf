# Formal LightRAG KB Input Reconciliation V1

## 1. Stage / objective

```text
CURRENT_STAGE = FORMAL_LIGHTRAG_KB_INPUT_RECONCILIATION_ONLY
OBJECTIVE = RESOLVE_R2_SCOPE_AUTHORITY_AND_NO_FORMAL_TEST_READ_BOUNDARY
KB_BUILD_PERFORMED = NO
EMBEDDING_PERFORMED = NO
RETRIEVAL_PERFORMED = NO
```

This reconciliation addresses only the blocker recorded in
`formal_lightrag_kb_build_entry_decision_v1.md`. It does not reopen the wider KB entry
audit, change the formal evidence population, modify the prior report, or authorize a
KB build.

## 2. Root-cause reconciliation

The prior blocker arose from assigning the frozen R2 question/split blueprint the role
of `KB_SCOPE_SOURCE`. That assignment unnecessarily coupled KB construction to an
artifact containing question, split, and Gold fields, including forbidden
`FORMAL_TEST` content.

The frozen authority layers establish a cleaner separation:

```text
FORMAL_KB_POPULATION = ALL 104 STAGE2F ADMITTED FORMAL CLAIMS
KB_POPULATION_AUTHORITY = STAGE2F-E FORMAL ADMISSION
R2_QUESTION_AND_SPLIT_AUTHORITY = FORMAL_EXPERIMENT_STAGE_ONLY
```

The KB is a complete admitted-evidence substrate, not a question-tailored subset.
Therefore R2 does not select, filter, rewrite, or define the Formal KB population. The
dependency is removed by correcting the responsibility assignment; no evidence,
scope, or frozen design artifact is changed.

## 3. Stage2F standalone population proof

The permitted Stage2F authority files independently establish:

| Formal population | Recomputed count |
|---|---:|
| Source | 18 |
| Claim | 104 |
| EvidenceSupport | 208 |
| AtomicTransaction | 104 |
| `DIRECT_RESULT` supports | 104 |
| `METHOD_BOUNDARY` supports | 104 |

Exact authority identities used in this proof are:

```text
FORMAL_SOURCE = 18
FORMAL_CLAIM = 104
FORMAL_EVIDENCE_SUPPORT = 208
ATOMIC_TRANSACTION = 104
DIRECT_RESULT = 104
METHOD_BOUNDARY = 104
```

| Authority artifact | SHA-256 |
|---|---|
| `stage2f_e_formal_source_registry_v1.tsv` | `f037c3356d02c27a5262b461e164b33b51b41e38755e2e9e828c5474761d37e4` |
| `stage2f_e_formal_claim_registry_v1.tsv` | `b2a51828bf098bc3b6f510899c9ccbe193a43fcecd78768506b984d4888241dd` |
| `stage2f_e_formal_evidence_support_registry_v1.tsv` | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` |
| `stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv` | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` |
| `stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv` | `675d0bf4a118966367e1b3b605e3b9bbe0c308fc4c62c4ea3ab39d731b93bdeb` |
| `stage2f_d_successor_locator_association_map_v2.tsv` | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` |
| `stage2f_e0_source_bibliographic_metadata_ledger_v1.tsv` | `39aeccab3b1e633936567f300cba40513fb36a0423b1a76d4af49db32fe42568` |
| `stage2f_e_formal_admission_manifest_v1.tsv` | `5bb4f1337f2b173b31902a5cf02f83cd7a51bcde43c7a4e8d48cbce082ea5b52` |
| `stage2f_gpt_independent_stage2f_e_final_closure_review_v1.md` | `84d241c88d416e72408741ad41af60af29086610039aabfdf8759271efbdfe96` |

Mechanical validation confirmed:

```text
CLAIM_TRANSACTION_BINDING = 104/104 EXACT_ONE_TO_ONE
CLAIM_EVIDENCE_BINDING = 104/104 EXACT_ONE_DIRECT_PLUS_ONE_METHOD
LOCATOR_BINDING = 208/208 EXACT
SOURCE_ARTIFACT_HASH_BINDING = 208/208 EXACT
DUPLICATE_IDS = 0
ORPHANS = 0
ALLOWED_AUTHORITY_MANIFEST_IDENTITIES = 7/7 PASS
```

Every admitted claim has exactly one `COMPLETE_ADMITTED` transaction, one
`DIRECT_RESULT` evidence support, one `METHOD_BOUNDARY` evidence support, and exact
role-specific locator resolution. Stage2F thus defines a complete KB population without
any question-blueprint join.

## 4. R2 dependency decision

```text
R2_REQUIRED_FOR_KB_BUILD = NO
FORMAL_TEST_REQUIRED_FOR_KB_BUILD = NO
```

All 104 retrieval/sidecar units can be generated directly from the Stage2F claim,
transaction, evidence, semantic, locator, provenance, and admission authorities. R2 is
excluded from the Formal KB build input set.

R2 retains its separate downstream role as the formal experiment's question/split
authority after the KB generation has been built, validated, and frozen. That later
role does not make it a KB knowledge-content or population authority.

## 5. Stage2G-B0 reuse check

The frozen Stage2G design is compatible with this reconciliation and does not require
R2 question or Gold content for package construction:

- its frozen authority table names Stage2F-E registries, the atomic transaction ledger,
  Stage2F-D semantics and locators, Stage2F-E0 metadata, and frozen manifests/hashes;
- it fixes one retrieval unit per complete admitted atomic transaction;
- it requires `retrieval_records.jsonl = 104` and
  `evidence_sidecar.jsonl = 104`, both keyed by `formal_claim_id`;
- it requires 104/104 formal-ID and evidence-binding preservation;
- it forbids model completion, fuzzy matching, borrowing from adjacent claims, inferred
  causal/action relations, embeddings, and question-dependent content generation.

Occurrences of a question set in the Stage2G-B0 design belong to later experiment
binding and thin retrieval invocation, after package construction. They are not
authority inputs to the offline builder.

```text
STAGE2G_B0_REUSE_DECISION = REUSE_FROZEN_L1_OFFLINE_DETERMINISTIC_VERSIONED_DESIGN
EXPECTED_RETRIEVAL_RECORDS = 104
EXPECTED_EVIDENCE_SIDECAR_RECORDS = 104
STAGE2G_R2_BUILD_DEPENDENCY = NONE
```

The frozen design's mandatory implementation gates remain applicable in the next
authorized build stage; no design rewrite is needed here.

## 6. Final authoritative KB input set

```text
FORMAL_KB_AUTHORITATIVE_INPUT_SET_RESOLVED = YES
```

The unique input classes are:

1. **Stage2F-D semantic authority** — the v2 successor semantic ledger, preserving
   factor, outcome, result class, conditions, allowed conclusion, forbidden
   extrapolation, and inferential fields verbatim.
2. **Stage2F-E identity and admission authority** — formal source, claim, and evidence
   registries plus the per-claim atomic transaction ledger.
3. **Stage2F-D locator authority** — the v2 successor locator association map, joined
   only by exact frozen locator identity.
4. **Stage2F-E0/E provenance authority** — bibliographic metadata, formal manifest,
   source-artifact hashes, and the closed/frozen admission decision.
5. **Frozen Stage2G deterministic transformation design** — the accepted Stage2G-A
   mapping/policy/invariants and Stage2G-B0
   `L1_OFFLINE_DETERMINISTIC_VERSIONED` package design/review.

Explicitly excluded from KB build inputs and KB content are:

```text
R2 questions and split records
FORMAL_TEST questions or content
Gold answers and Gold evaluation fields
DEV model answers
manual-scoring artifacts
model-selection answers, diagnostics, and outputs
old v3 triples and reasoning paths
structured-path content
historical baseline/evaluator/model-generated knowledge
```

The final model-selection report may establish only that model selection is closed. It
is not an authority input to KB content, population, provenance, locators, or
transformation.

## 7. FORMAL_TEST isolation rule

```text
KB_BUILD_STAGE:
  FORMAL_TEST_READ = NO
  R2_QUESTION_BLUEPRINT_READ = NO
  QUESTION_DEPENDENT_TAILORING = NO
  GOLD_DEPENDENT_FILTERING_OR_REWRITE = NO

FORMAL_EXPERIMENT_STAGE:
  R2 question/split authority may be consumed only after
  Formal KB build, validation, reproducibility check, and freeze.
```

The future KB builder must not accept an R2 blueprint path, question text, split label,
Gold field, or test-derived selector as an input or configuration option. Its output is
a deterministic projection of all 104 admitted Stage2F claims regardless of later
questions.

This reconciliation did not open the R2 blueprint, any `FORMAL_TEST` question, or any
Gold answer.

## 8. Remaining blockers

```text
BLOCKERS = NONE
```

No Stage2F population or binding gap exists. No Stage2G dependency on R2 question/Gold
content exists. The previous blocker is resolved by excluding R2 question/split
authority from the Formal KB build input set and deferring it to the later formal
experiment stage.

## 9. Readiness

```text
AUTHORITATIVE_INPUT_SET_RESOLVED = YES
R2_REQUIRED_FOR_KB_BUILD = NO
FORMAL_TEST_REQUIRED_FOR_KB_BUILD = NO

NEXT_READINESS = READY_FOR_FORMAL_LIGHTRAG_KB_MINIMAL_BUILD_AND_VALIDATION
```

This readiness authorizes only the next-stage decision to perform the already bounded
minimal offline build and validation. It does not itself create a KB, materialize
JSONL, generate embeddings, create a vector database, insert into LightRAG, perform
retrieval, or start an experiment.
