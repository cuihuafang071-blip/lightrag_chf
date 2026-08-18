# GPT Independent Stage2G-B0 Minimal Design Review v1

## 1. Decision

```text
GPT_INDEPENDENT_STAGE2G_B0_MINIMAL_DESIGN_REVIEW_STATUS =
PASS_WITH_MANDATORY_IMPLEMENTATION_GATES

STAGE2G_B0_MINIMAL_DESIGN =
CLOSED_AND_FROZEN

STAGE2G_B0_IMPLEMENTATION =
NOT_AUTHORIZED

STAGE2G_B_MATERIALIZATION =
NOT_AUTHORIZED

EXPERIMENT =
NOT_AUTHORIZED
```

The proposed `L1_OFFLINE_DETERMINISTIC_VERSIONED` design is sufficient and
proportionate for the thesis evidence-constrained LightRAG comparison workflow.

It correctly avoids production-grade backend construction while preserving the
properties the research actually needs:

- deterministic authority joins;
- immutable versioned build directories;
- lossless formal-ID and evidence-lineage recovery;
- one retrieval record and one evidence sidecar per formal claim transaction;
- offline graph and retrieval projections;
- two-build byte-level reproducibility;
- explicit experiment-to-generation binding;
- optional LightRAG use as recall only.

No additional Stage2G-B0 design correction package is required.

## 2. File verification

```text
lines = 401
bytes = 13,359
UTF-8 final LF = YES

raw SHA-256 =
f84e9f14bfd2e4054a99cb5c928f2a3394aeebb58d2d7d8cd8526b890206e02a
```

These values match the submitted handoff.

## 3. Research proportionality

The design stays within the engineering level required by the paper:

```text
BACKEND_LEVEL =
L1_OFFLINE_DETERMINISTIC_VERSIONED
```

It does not require:

```text
production graph database
cross-store ACID transactions
online active-generation switching
automatic rollback service
concurrent writers
LightRAG core modification
high availability
disaster recovery
```

This is the correct boundary for a thesis whose purpose is to compare evidence
traceability, explanation quality, safety boundaries, unsupported extrapolation,
and answer stability.

## 4. Accepted package architecture

The eight canonical JSONL data files are accepted:

```text
sources.jsonl
claims.jsonl
evidence_supports.jsonl
transactions.jsonl
retrieval_records.jsonl
evidence_sidecar.jsonl
graph_nodes.jsonl
graph_edges.jsonl
```

Expected rows:

```text
18 / 104 / 208 / 104
104 retrieval records
104 sidecar records
366 graph nodes
728 graph edges
```

The following principles are accepted:

```text
formal authority remains read-only
derived package is non-authoritative and rebuildable
one build uses one new run directory
completed generations are immutable
failed temporary builds are not generations
LightRAG is optional recall only
formal_claim_id resolves the complete evidence transaction
```

## 5. Accepted reproducibility contract

The two-build requirement is appropriate:

```text
eight data files byte-identical = 8/8
record order identical = YES
file SHA-256 identical = 8/8
generation_sha256 identical = YES
retrieval records identical = 104/104
formal-ID/evidence bindings identical = 104/104
```

This provides sufficient research-grade reproducibility without requiring an
online transactional platform.

## 6. Mandatory implementation gates

The following items must be frozen in the future minimal-builder instruction and
implementation contract. They do not require reopening or correcting the B0
design document.

### G1. Stable authority identifiers

The generation descriptor must not hash machine-specific absolute paths.

Use stable logical authority artifact identifiers plus raw SHA-256 values, for
example:

```text
stage2f_e_formal_claim_registry_v1
stage2f_d_successor_pre_admission_candidate_ledger_v2
```

Project-relative display paths may be recorded outside the content identity, but
must not make two machines produce different `generation_sha256` values.

### G2. Exact descriptor and package-schema serialization

Before implementation, freeze:

```text
package_schema_version literal
generation-descriptor JSON schema
descriptor field order
UTF-8 / LF / no-BOM rules
recursive key sorting
compact separators
authority-input ordering
data-file ordering
```

`package_manifest.json` and `validation_report.json` must also use deterministic
serialization. The generation hash must be independently reproducible from the
documented descriptor bytes.

### G3. Structured graph sort keys

The current phrases:

```text
node_type, then structured node_key
relation_type, source reference, target reference
```

are architecturally valid but not executable sort definitions.

The builder contract must sort structured keys and references by their canonical
compact-JSON UTF-8 bytes, after the type/relation field. No language-native
dictionary comparison or insertion order may be used.

### G4. Retrieval and sidecar completeness

The validator requires inferential status, retrieval eligibility, and counting
eligibility to remain separate, but the retrieval-record field list does not
explicitly name `retrieval_eligibility`.

The implementation schema must require it.

Because `evidence_sidecar.jsonl` is the only expansion surface for a retrieved
claim, each sidecar record must also retain the complete machine-readable claim
and boundary bundle needed by the evidence-constrained prompt, including at
least:

```text
factor
outcome
result_class
support_statement_type
experimental_unit_structure
causal_confounding_boundary
critical_conditions
allowed_conclusion
forbidden_extrapolation
inferential_status
inferential_null_claim_allowed
retrieval_eligibility
counting_eligibility
admission_status
```

This prevents a sidecar lookup from depending on a second lossy projection.

### G5. Explicit JSONL record schemas

The implementation instruction must provide exact required-field schemas for all
eight JSONL files. Optional fields, null handling, authoritative empty strings,
and forbidden fields must be explicit.

This is an implementation contract requirement, not a reason to generate another
architecture document.

## 7. LightRAG boundary

Substantive LightRAG code review is not required before building and validating
the offline package.

It becomes mandatory only before the separately authorized thin-adapter step.

The thin adapter may proceed only if it proves:

```text
one retrieved candidate exposes one exact formal_claim_id
formal_claim_id resolves one sidecar record
ranking cannot alter authority fields
workspace is isolated
LightRAG internal IDs never replace formal IDs
```

No LightRAG insertion, embedding, or retrieval test is authorized by this review.

## 8. Current authority and next readiness

```text
Stage2F-D v2 = AUTHORITATIVE
Stage2F-E0 = CLOSED_AND_FROZEN
Stage2F-E = CLOSED_AND_FROZEN
Stage2G-A = CLOSED_WITH_RESIDUAL_IMPLEMENTATION_PREREQUISITES

Stage2G-B0 minimal design =
CLOSED_AND_FROZEN
```

Next readiness:

```text
NEXT_READINESS =
READY_FOR_MINIMAL_OFFLINE_BUILDER
_TASK_DESIGN_AND_USER_CONFIRMATION_ONLY
```

The next task may design a bounded builder implementation containing only:

```text
normalizer
validator
retrieval projection builder
evidence resolver
```

It must stop before:

```text
LightRAG insertion
embedding generation
retrieval validation
model/API execution
baseline comparison
formal experiment
```

No implementation is authorized by this review.
