# Formal LightRAG KB Build Entry Decision V1

## 1. Stage / scope

```text
CURRENT_STAGE = FORMAL_LIGHTRAG_KB_BUILD_STAGE_ENTRY_DECISION_ONLY
PRIMARY_GENERATION_MODEL = moonshotai/Kimi-K2.7-Code
GENERATION_MODEL_SELECTION_STATUS = COMPLETE_AND_FROZEN
EXECUTION_MODE = READ_ONLY_DECISION
KB_BUILD_PERFORMED = NO
EMBEDDING_PERFORMED = NO
RETRIEVAL_PERFORMED = NO
```

This decision does not reopen generation-model selection and does not authorize a KB
build, embedding generation, LightRAG insertion, retrieval, answer generation,
baseline execution, or a three-path experiment. It fixes the smallest evidence
substrate and build contract needed for a later separately authorized stage.

## 2. Research necessity

The formal KB is needed as a common, auditable evidence-retrieval substrate for the
Evidence-Constrained LightRAG arm of the frozen comparison:

```text
No-Retrieval
vs
Structured Path
vs
Evidence-Constrained LightRAG
```

Its research function is limited to recovering an admitted claim together with its
complete two-role evidence transaction, exact provenance, conditions, and forbidden
extrapolation boundary. This supports measurement of evidence traceability,
claim-evidence binding, explanation quality, missing-edge disclosure, unsupported
extrapolation control, action/safety boundaries, and repeat stability.

The KB is not an action-policy system. It must not encode or generate feed quantities,
water-change ratios or frequencies, drug doses, device operations, fixed setpoints, or
automatic-control policies.

## 3. Authoritative input inventory

### 3.1 Unique KB authority set

| Authority role | Exact artifact | Rows | SHA-256 | Authority status |
|---|---|---:|---|---|
| Formal source identity and admission | `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_source_registry_v1.tsv` | 18 | `f037c3356d02c27a5262b461e164b33b51b41e38755e2e9e828c5474761d37e4` | Stage2F-E closed and frozen |
| Formal claim identity and admission | `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_claim_registry_v1.tsv` | 104 | `b2a51828bf098bc3b6f510899c9ccbe193a43fcecd78768506b984d4888241dd` | Stage2F-E closed and frozen |
| Formal evidence-support identity, role, and upstream locator key | `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_evidence_support_registry_v1.tsv` | 208 | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` | Stage2F-E closed and frozen |
| Atomic transaction identity and two-role binding | `results_v3/stage2f_formal_evidence_admission/stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv` | 104 | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` | Stage2F-E closed and frozen |
| Exact claim semantics and frozen boundaries | `results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv` | 104 | `675d0bf4a118966367e1b3b605e3b9bbe0c308fc4c62c4ea3ab39d731b93bdeb` | Stage2F-D v2 authoritative semantic carrier |
| Evidence locator objects | `results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_d_successor_locator_association_map_v2.tsv` | 208 | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` | Stage2F-D v2 authoritative locator carrier |
| Source display metadata | `results_v3/stage2f_formal_evidence_admission/stage2f_e0_source_bibliographic_metadata_ledger_v1.tsv` | 18 | `39aeccab3b1e633936567f300cba40513fb36a0423b1a76d4af49db32fe42568` | Stage2F-E0 frozen metadata carrier |
| Input identity and integrity | `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_admission_manifest_v1.tsv` | 24 manifest rows | `5bb4f1337f2b173b31902a5cf02f83cd7a51bcde43c7a4e8d48cbce082ea5b52` | Frozen non-circular manifest |
| Admission invariant evidence | `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_admission_invariant_audit_v1.tsv` | 22 | `02eec6214b56d815c76f4f54b2b6a39a0b78ae72e77e40eba4c0e147e10d9585` | 22/22 PASS |
| Admission closure authority | `results_v3/stage2f_formal_evidence_admission/stage2f_gpt_independent_stage2f_e_final_closure_review_v1.md` | N/A | `84d241c88d416e72408741ad41af60af29086610039aabfdf8759271efbdfe96` | `CLOSED_AND_FROZEN`; active blockers 0 |

The authoritative content and provenance assignments are fixed as follows:

```text
KB_CONTENT_SOURCE =
stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv
joined exactly through stage2f_e_formal_claim_registry_v1.tsv

KB_PROVENANCE_SOURCE =
stage2f_e_formal_source_registry_v1.tsv
+ stage2f_e_formal_claim_registry_v1.tsv
+ stage2f_e_formal_evidence_support_registry_v1.tsv
+ stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv
+ stage2f_e0_source_bibliographic_metadata_ledger_v1.tsv
+ stage2f_e_formal_admission_manifest_v1.tsv

KB_LOCATOR_SOURCE =
stage2f_d_successor_locator_association_map_v2.tsv
joined through exact_frozen_upstream_locator_association_key

KB_SCOPE_SOURCE =
r2_formal_experiment_evidence_and_question_blueprint_v1.tsv
+ penaeus_vannamei_lightrag_gpt_independent_r2_final_freeze_review_v1.md
STATUS = FROZEN_BUT_CURRENTLY_UNSAFE_TO_READ_UNDER_THIS_STAGE_BOUNDARY
```

The R2 blueprint has SHA-256
`18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5`; its
independent freeze authority has SHA-256
`0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921`.
They co-locate evidence-scope fields with forbidden `FORMAL_TEST` question and Gold
content. The scope authority therefore cannot be consumed under the current blanket
`NO FORMAL_TEST` read rule without an explicit, deterministic scope-only read contract
or a separately frozen scope-only authority artifact. No such artifact is created here.

### 3.2 Supporting frozen design and stage-closure inputs

These artifacts govern transformation or confirm stage closure; they are not KB
knowledge content:

| Role | Artifact | SHA-256 | Decision |
|---|---|---|---|
| Minimal adapter/package design | `stage2g_b0_minimal_research_adapter_and_reproducible_derived_package_design_v1.md` | `f84e9f14bfd2e4054a99cb5c928f2a3394aeebb58d2d7d8cd8526b890206e02a` | Reuse frozen L1 design |
| Independent B0 review | `stage2g_gpt_independent_stage2g_b0_minimal_design_review_v1.md` | `8fef7e37e3aa030a736b0638a9c5182ee6827b48b33f72a36084506b9fddd3e9` | PASS with mandatory implementation gates |
| Final model-selection report | `generation_model_formal_comparison_final_unblinded_aggregation_and_model_selection_v1.md` | `555ba836f88c1d21b6d350b2fd3d9dca95faf43f09ae9f37ce1bb9356a514a46` | Selection closed; not KB content |

### 3.3 Read-only closure results

```text
FORMAL_SOURCE = 18
FORMAL_CLAIM = 104
FORMAL_EVIDENCE_SUPPORT = 208
ATOMIC_TRANSACTION = 104
DIRECT_RESULT = 104
METHOD_BOUNDARY = 104
DUPLICATE_FORMAL_IDS = 0
ORPHANS = 0
CLAIM_EVIDENCE_BINDING = 104/104 EXACT
LOCATOR_BINDING = 208/208 EXACT
SOURCE_ARTIFACT_HASH_BINDING = 208/208 EXACT
```

## 4. Explicit excluded sources

The following are prohibited as KB content, provenance authority, retrieval text, or
sidecar input:

- `aquaculture_triples_v3.tsv` and `aquaculture_reasoning_paths_v3.md`;
- old sanity/hold7 materials, old temporary v3 triples or paths, and historical
  prompt-generated knowledge;
- historical model answers, baseline outputs, evaluator outputs, evaluator
  diagnostics, DEV model-selection answers, and manual-scoring results;
- any question, Gold answer, scoring contract, or answer-bearing field from
  `FORMAL_TEST`;
- secrets, `.env`, API keys, tokens, credentials, and provider/base URLs.

No old-v3 knowledge, model answer, evaluator content, or structured reasoning path was
accepted into the authority set.

## 5. Minimal KB object / relationship model

The minimum logical object model is exactly the five requested frozen objects:

```text
Source
Claim
EvidenceSupport
AtomicTransaction
Locator
```

The exact relationships are:

```text
Source --asserts--> Claim
Claim --is bound by exactly one--> AtomicTransaction
AtomicTransaction --contains exactly one--> Claim
AtomicTransaction --contains exactly two--> EvidenceSupport
EvidenceSupport --has role--> DIRECT_RESULT | METHOD_BOUNDARY
EvidenceSupport --resolves exactly one--> Locator
EvidenceSupport --belongs to the same--> Claim and Source
```

This is the logical authority chain described compactly as
`Source → Claim → EvidenceSupport → AtomicTransaction → Locator/provenance`; the
transaction is the all-or-none binding record, while the locator is attached to its
role-specific evidence support.

No ontology is added. In the frozen B0 graph projection, `Source`, `Claim`, and
`EvidenceSupport` may be graph nodes; `AtomicTransaction` remains a required normalized
record/claim property and `Locator` remains an evidence property/sidecar object. This
storage choice does not remove either logical object or its identity.

No inferred entity, LLM-supplied relationship, causal edge, action edge, or unfrozen
concept hierarchy is permitted.

## 6. Model-visible vs provenance fields

### 6.1 Retrieval/document text

One document unit equals one complete admitted atomic transaction. Its model-retrieval
text uses a versioned, fixed-label, deterministic concatenation of exact frozen values:

```text
[FORMAL_CLAIM_ID]
[SOURCE]
[FACTOR]
[OUTCOME]
[RESULT_CLASS]
[ALLOWED_CONCLUSION]
[CRITICAL_CONDITIONS]
[CAUSAL_CONFOUNDING_BOUNDARY]
[FORBIDDEN_EXTRAPOLATION]
[DIRECT_RESULT_LOCATOR]
[METHOD_BOUNDARY_LOCATOR]
[INFERENTIAL_STATUS]
[RETRIEVAL_ELIGIBILITY]
[COUNTING_ELIGIBILITY]
```

Values are copied verbatim or rendered by one frozen deterministic display rule. They
are not summarized or rewritten. The document text contains no full reasoning answer,
action recommendation, model answer, Gold answer, embedding, score, or inferred edge.

### 6.2 Metadata / provenance / deterministic binding

The following remain exact machine fields even if some are also displayed in fixed
labels:

```text
formal_source_id
formal_claim_id
direct_result_formal_evidence_id
method_boundary_formal_evidence_id
transaction_id
successor_candidate_key
both exact upstream locator keys
both locator fingerprints and locator roles
source_artifact_sha256
dataset_family_id
independence_cluster
inferential_status
inferential_null_claim_allowed
retrieval_eligibility
counting_eligibility
admission_status
derived_schema_version
generation_sha256
```

Full fingerprints, local filesystem paths, manifest hashes, raw provenance bundles,
transaction commit state, and run-directory paths are metadata only and are excluded
from embedding text by default. A retrieval candidate becomes usable only after its
exact `formal_claim_id` resolves exactly one sidecar record containing the complete
transaction and role-specific locators.

## 7. Claim / evidence preservation rules

The future deterministic builder must fail closed unless all of these rules hold:

1. Preserve every formal ID byte-for-byte; do not trim, normalize case, or regenerate.
2. Preserve the exact one-claim, two-evidence transaction with one `DIRECT_RESULT` and
   one `METHOD_BOUNDARY` support.
3. Copy `allowed_conclusion`, `forbidden_extrapolation`, `critical_conditions`,
   `causal_confounding_boundary`, and inferential fields verbatim.
4. Never merge claims to create a new fact or bridge neighboring transactions.
5. Never turn partial support into complete support, correlation into causation, or a
   proxy into direct measurement.
6. Never fill a missing edge or produce a feeding, water, dose, threshold, equipment,
   maintenance, or automatic-control action.
7. Deterministic concatenation may change layout only; it may not change meaning.
8. Zero joins, multiple joins, foreign-key disagreement, evidence-role disagreement,
   or locator/artifact-hash disagreement aborts the build.

## 8. Structured Path isolation rule

```text
FORMAL_KB = admitted claim/evidence retrieval substrate
STRUCTURED_PATH = independent comparison path
```

The Formal KB must not contain a prewritten reasoning chain, complete answer, Gold
answer, structured-path output, missing-edge resolution, or prescribed conclusion
beyond the frozen per-claim authority fields. Structured Path artifacts cannot be KB
inputs or retrieval documents. Both methods may reference the same formal IDs, but the
KB may expose only one complete admitted transaction at a time through deterministic
retrieval text and exact sidecar resolution. This prevents the LightRAG arm from
receiving a pre-solved reasoning path.

## 9. Reuse assessment of existing Stage2G-B0 materials

```text
BACKEND_LEVEL = L1_OFFLINE_DETERMINISTIC_VERSIONED
STAGE2G_B0_REUSE_DECISION = REUSE_FROZEN_DESIGN_ONLY
EXISTING_RETRIEVAL_RECORDS_JSONL = 0
EXISTING_EVIDENCE_SIDECAR_JSONL = 0
EXISTING_B0_MATERIALIZED_OUTPUT_FILES = 0
```

The frozen B0 design is directly reusable and already requires 104 retrieval records,
104 sidecar records, exact formal IDs, role-specific evidence binding, canonical JSONL,
and two-build reproducibility. There is no existing materialized retrieval JSONL or
evidence sidecar to accept as a Formal KB build source. The next authorized build must
materialize them from the latest frozen authority set; it must not invent a new
transformation architecture.

The independent B0 review's implementation gates remain mandatory:

- stable logical authority identifiers rather than absolute-path-dependent generation
  identity;
- an exact package schema/version and canonical descriptor serialization;
- canonical compact-JSON byte ordering for structured graph keys;
- explicit `retrieval_eligibility` and a complete sidecar boundary bundle;
- exact required-field schemas, null/empty rules, and forbidden fields for all eight
  JSONL files.

## 10. Minimal build design

This is a design only; no step below was executed.

### 10.1 Read order and transformation

1. Verify frozen manifests, closure decisions, row counts, byte sizes, and SHA-256
   values before transforming anything.
2. Read the 18 formal sources and resolve exactly one bibliographic metadata row for
   each frozen source key.
3. Read the 104 formal claims and resolve each claim to exactly one Stage2F-D v2
   semantic row through `successor_candidate_key` and its frozen fingerprints.
4. Read the 208 formal evidence supports and resolve each to exactly one locator by
   exact upstream locator key, role, locator fingerprint, and source artifact hash.
5. Read the 104 transactions and require one claim plus exactly one role-specific
   evidence support of each type.
6. After the scope-source conflict is reconciled, validate the R2 evidence/scope
   contract through an approved field allow-list; never copy question or Gold text into
   the package.
7. Materialize exact normalized mirrors, one deterministic retrieval record per claim,
   and one complete sidecar record per claim.
8. Serialize canonical UTF-8/LF JSONL using recursively sorted keys, compact separators,
   `ensure_ascii=false`, stable row sort keys, and no timestamp, host path, random value,
   or run ID in content.
9. Validate fully, compute each file SHA-256 and `generation_sha256`, then atomically
   rename the completed temporary generation.
10. Rebuild from the same frozen inputs under a second run directory and require byte
    identity before any later LightRAG insertion decision.

### 10.2 Unit granularity and output layout

```text
DOCUMENT_UNIT = ONE_COMPLETE_ATOMIC_TRANSACTION_PER_FORMAL_CLAIM
RETRIEVAL_RECORDS = 104
EVIDENCE_SIDECAR_RECORDS = 104

results_v3/stage2g_b0_build_runs/
  <build_run_id>/
    generation/
      package_manifest.json
      validation_report.json
      sources.jsonl
      claims.jsonl
      evidence_supports.jsonl
      transactions.jsonl
      retrieval_records.jsonl
      evidence_sidecar.jsonl
      graph_nodes.jsonl
      graph_edges.jsonl
```

The eight JSONL data files are the accepted B0 package. Manifest and validation report
are deterministic control artifacts. The package is non-authoritative and rebuildable;
the Stage2F sources remain read-only authority. This build stops before embedding,
LightRAG insertion, or retrieval.

## 11. Minimal validation checklist

A completed build is acceptable only when every item passes:

```text
[ ] FORMAL_SOURCE_COUNT = 18
[ ] FORMAL_CLAIM_COUNT = 104
[ ] FORMAL_EVIDENCE_SUPPORT_COUNT = 208
[ ] ATOMIC_TRANSACTION_COUNT = 104
[ ] DIRECT_RESULT = 104; METHOD_BOUNDARY = 104
[ ] retrieval_records = 104; evidence_sidecar = 104
[ ] graph_nodes = 366; graph_edges = 728
[ ] source/claim/support/transaction loss = 0
[ ] formal IDs preserved verbatim = PASS
[ ] claim-to-evidence binding exact = 104/104
[ ] evidence-to-locator binding exact = 208/208
[ ] source artifact hash agreement = 208/208
[ ] duplicate IDs/records = 0
[ ] orphan foreign keys/sidecars/locators = 0
[ ] generated or paraphrased knowledge = 0
[ ] old-v3 source inclusion = 0
[ ] structured-path answer leakage = 0
[ ] FORMAL_TEST question/Gold leakage = 0
[ ] causal/proxy/directness/support-level promotion = 0
[ ] new action or control relation = 0
[ ] eight data files byte-identical across two builds = 8/8
[ ] record order and 104 retrieval bindings identical = PASS
[ ] every output has SHA-256 and one reproducible generation identity = PASS
```

No complex production database, online rollback system, or unrelated infrastructure is
required.

## 12. Risks / blockers

### Blocking issue: scope authority conflicts with the no-FORMAL_TEST read boundary

The frozen R2 scope authority combines evidence-scope data with `FORMAL_TEST` question
and Gold content in the same artifacts. During this entry audit, the allowed R2 final
freeze report was opened and its body exposed such test descriptions. Those descriptions
were not used, copied into this report, or transformed into KB content, but the strict
read prohibition was nevertheless triggered. Accordingly:

```text
FORMAL_TEST_READ = YES
FORMAL_TEST_USED_AS_KB_CONTENT = NO
```

Before build authorization, governance must reconcile this conflict by specifying one
of the following without changing the frozen scope semantics:

1. an explicit deterministic column/section allow-list for scope-only validation of the
   existing frozen artifacts; or
2. a separately frozen, hash-bound scope-only authority artifact that contains no
   question, Gold, answer, or other `FORMAL_TEST` content.

This report does not create that artifact, silently waive the prohibition, or proceed to
build. The B0 implementation gates listed above are mandatory future build-contract
requirements, but the authority joins themselves are currently closed and exact.

## 13. Readiness decision

The Stage2F evidence authority, five-object logical model, claim/evidence preservation
rules, B0 transformation, excluded sources, and validation contract are resolved. The
authoritative input set as a whole is not executable under the present access boundary
because its required R2 scope source is co-mingled with forbidden `FORMAL_TEST` content
and the strict boundary was triggered in this audit.

```text
AUTHORITATIVE_INPUT_SET_RESOLVED = NO
STAGE2G_B0_REUSE_DECISION = REUSE_FROZEN_DESIGN_ONLY_NO_EXISTING_OUTPUT
BLOCKERS = R2_SCOPE_AUTHORITY_AND_NO_FORMAL_TEST_READ_BOUNDARY_REQUIRE_RECONCILIATION
NEXT_READINESS = BLOCKED_PENDING_FORMAL_KB_INPUT_RECONCILIATION
```

No KB, embedding, vector index, LightRAG workspace, retrieval result, or experiment was
created or executed.
