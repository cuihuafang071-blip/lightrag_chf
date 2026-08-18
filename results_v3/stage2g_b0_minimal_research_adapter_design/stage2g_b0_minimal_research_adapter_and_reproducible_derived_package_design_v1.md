# Stage2G-B0 Minimal Research Adapter and Reproducible Derived Package Design v1

## 1. Decision and scope

```text
Stage2G-A =
CLOSED_WITH_RESIDUAL_IMPLEMENTATION_PREREQUISITES

CURRENT_STAGE =
STAGE2G_B0_MINIMAL_RESEARCH_ADAPTER
_AND_REPRODUCIBLE_DERIVED_PACKAGE_DESIGN_ONLY

BACKEND_LEVEL = L1_OFFLINE_DETERMINISTIC_VERSIONED
STAGE2G_B0_IMPLEMENTATION = NOT_AUTHORIZED
STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
EXPERIMENT = NOT_AUTHORIZED
```

The sole objective is to define an offline, deterministic, rebuildable package
that is sufficient for thesis comparison experiments. This is not a production
backend design.

This document does not modify, reopen, or correct Stage2G-A. Its accepted
architecture and historical reviews remain unchanged.

## 2. Explicit non-goals

This stage does not design or authorize:

- Neo4j or another production graph database;
- cross-graph/KV/vector ACID transactions;
- online generation switching or a rollback service;
- LightRAG core-code changes;
- an adapter prototype;
- embeddings or a formal retrieval index;
- model or API calls;
- baseline or thesis experiments;
- production availability, concurrency, or disaster recovery.

## 3. Frozen authority inputs

The future builder is read-only over these authority classes:

| Authority class | Required source |
|---|---|
| Identity and admission | Stage2F-E source, claim, evidence registries |
| Atomic transaction | Stage2F-E per-claim atomic transaction ledger |
| Claim semantics and boundaries | Stage2F-D successor ledger v2 |
| Evidence locators | Stage2F-D locator association map v2 |
| Source display metadata | Stage2F-E0 bibliographic metadata ledger |
| Input identity and integrity | Stage2F-E/E0 manifests and frozen hashes |

Every join uses an exact frozen key. Zero matches, multiple matches, foreign-key
disagreement, role disagreement, or hash disagreement fails the build. Fuzzy
text matching, row-order joins, model completion, and borrowing from adjacent
claims are forbidden.

Expected admitted inputs:

```text
sources = 18
claims = 104
evidence_supports = 208
atomic_transactions = 104
DIRECT_RESULT evidence = 104
METHOD_BOUNDARY evidence = 104
```

## 4. Minimal derived package

### 4.1 Isolation layout

Each build uses a new caller-supplied run directory:

```text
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

`build_run_id` is operational isolation only and is excluded from package
content. A target run directory must not already exist. A future builder writes
to a sibling temporary directory, validates completely, and then performs one
same-filesystem rename to the final run directory. It never overwrites or
mutates a completed generation.

There is no active pointer, hot switch, online namespace, or rollback service.
A failed temporary build is not a generation. Existing completed generations
remain untouched.

### 4.2 Canonical serialization

All eight data files use canonical JSON Lines:

- UTF-8 without BOM and LF line endings;
- one JSON object per line and a final LF;
- object keys sorted recursively;
- compact separators;
- `ensure_ascii = false`;
- no floats, timestamps, host paths, random values, or run IDs;
- exact authority strings are preserved without trimming, case folding, or
  Unicode normalization;
- JSON-required escaping represents tabs, CR, LF, quotation marks, backslashes,
  and control characters deterministically;
- invalid Unicode scalar input fails closed.

Records are sorted by these stable keys:

| File | Sort key | Expected rows |
|---|---|---:|
| `sources.jsonl` | `formal_source_id` | 18 |
| `claims.jsonl` | `formal_claim_id` | 104 |
| `evidence_supports.jsonl` | `formal_evidence_id` | 208 |
| `transactions.jsonl` | `formal_claim_id` | 104 |
| `retrieval_records.jsonl` | `formal_claim_id` | 104 |
| `evidence_sidecar.jsonl` | `formal_claim_id` | 104 |
| `graph_nodes.jsonl` | `node_type`, then structured `node_key` | 366 |
| `graph_edges.jsonl` | `relation_type`, source reference, target reference | 728 |

### 4.3 Generation identity

For each data file, compute SHA-256 over its exact bytes. Construct a canonical
generation descriptor containing:

```text
package_schema_version
sorted authority input path identifiers and SHA-256 values
sorted data-file names, row counts, byte sizes, and SHA-256 values
```

`generation_sha256` is SHA-256 over that canonical descriptor. The descriptor
excludes the run directory, timestamps, `package_manifest.json`, and
`validation_report.json`, avoiding self-reference and allowing two independent
builds to produce the same generation identity.

`package_manifest.json` records the descriptor and generation hash.
`validation_report.json` records deterministic validator results only.

## 5. Package records

### 5.1 Formal mirrors

`sources.jsonl`, `claims.jsonl`, `evidence_supports.jsonl`, and
`transactions.jsonl` are normalized read-only projections. They retain every
formal ID, admission status, frozen join key, evidence role, locator key, and
source-artifact hash needed for exact resolution.

They are derived data, not replacement authority.

### 5.2 Retrieval record

There is exactly one retrieval record per complete atomic transaction. Its
`record_id` and `formal_claim_id` are the formal claim ID. Each record
contains:

- formal source, claim, and both role-specific evidence IDs;
- both exact upstream locator keys;
- factor, outcome, and result class;
- support statement type and experimental unit structure;
- causal/confounding boundary and critical conditions;
- allowed conclusion and forbidden extrapolation;
- inferential status and inferential-null permission;
- dataset family, independence cluster, and counting eligibility;
- admission status and source-artifact SHA-256;
- deterministic `retrieval_text` containing the formal claim ID visibly.

The record contains no embedding, score, model text, or inferred relationship.

### 5.3 Evidence sidecar

`evidence_sidecar.jsonl` is keyed uniquely by `formal_claim_id`. Each of its
104 records contains a complete resolver bundle:

```text
formal_claim_id
formal_source_id
source display metadata
direct_result evidence object
method_boundary evidence object
role-specific locator objects
allowed_conclusion
forbidden_extrapolation
inferential_status
inferential_null_claim_allowed
dataset_family_id
independence_cluster
counting_eligibility
source_artifact_sha256
```

The sidecar is the only package surface used to expand a retrieved claim into
its evidence transaction. A retrieval hit that cannot resolve exactly one
sidecar record is rejected.

### 5.4 Graph view

The graph remains an offline research view. Formal source, claim, and evidence
nodes retain formal IDs. Dataset-family and independence-cluster nodes use
structured keys:

```json
{"node_type":"DATASET_FAMILY","node_key":{"dataset_family_id":"<exact value>"}}
{"node_type":"INDEPENDENCE_CLUSTER","node_key":{"independence_cluster":"<exact value>"}}
```

Structured references avoid requiring a production flat-node-ID profile.
Edges contain structured source and target references and exactly one of:

```text
ASSERTS = 104
SUPPORTS = 208
LOCATED_IN = 208
BELONGS_TO_DATASET_FAMILY = 104
BELONGS_TO_CLUSTER = 104
TOTAL = 728
```

No causal, action, or feeding-change edge is inferred.

## 6. Minimal future builder boundary

Only after separate authorization may a builder implement four modules:

1. `normalizer`: exact authority joins and canonical projections;
2. `validator`: all fail-closed checks in section 7;
3. `retrieval_projection_builder`: 104 deterministic retrieval records;
4. `evidence_resolver`: exact `formal_claim_id` sidecar lookup.

The builder may use the standard library and local files. It does not import or
write through LightRAG.

## 7. Validator contract

A generation is valid only if all checks pass:

### Population and uniqueness

```text
18 / 104 / 208 / 104 formal package rows
104 retrieval records
104 evidence sidecar records
366 graph nodes
728 graph edges
duplicate formal IDs = 0
duplicate retrieval or sidecar claim IDs = 0
duplicate typed graph records = 0
```

### Foreign keys and evidence roles

- every claim resolves one source;
- every evidence row resolves the same claim and source;
- every transaction resolves one claim, one source, and exactly two evidence
  records;
- each transaction has exactly one `DIRECT_RESULT` and one
  `METHOD_BOUNDARY`;
- every evidence locator key resolves exactly one locator row;
- evidence, locator, and source-artifact hashes agree.

### Boundary and counting safety

- all required boundary fields are present as machine fields;
- `allowed_conclusion` and `forbidden_extrapolation` are never synthesized;
- inferential status, retrieval eligibility, and counting eligibility remain
  separate;
- family and cluster assignments agree with frozen inputs;
- expected 63/41, 16/2, and 96/8 splits replay exactly;
- no derived causal or action relation exists.

### Serialization and integrity

- formal IDs are preserved verbatim;
- canonical ordering and JSON serialization replay;
- every data-file hash and generation hash recomputes;
- the manifest lists exactly the eight data files;
- no host-specific or run-specific value occurs in package content.

Any failure produces no completed generation.

## 8. Thin LightRAG retrieval boundary

LightRAG is an optional future recall engine only:

```text
question
→ LightRAG candidate retrieval
→ exact formal_claim_id extraction
→ evidence_resolver sidecar lookup
→ complete admitted evidence transaction
```

The future thin adapter may submit `retrieval_text` to an isolated LightRAG
workspace through an existing public interface. It must not modify LightRAG
core code. A candidate is usable only when one exact admitted
`formal_claim_id` is recovered and resolves one sidecar record.

LightRAG text, entity fields, graph fields, scores, and generated summaries are
never evidence authority. Ranking may change candidate order but cannot modify
formal IDs, evidence roles, locators, boundaries, or counting status.

No LightRAG insertion, embedding, or retrieval validation is authorized by this
design.

## 9. Reproducibility and experiment binding

Before read-only retrieval testing, the same frozen inputs must be built twice
under different run directories. Acceptance requires:

```text
eight data files byte-identical = 8/8
record order identical = YES
data-file SHA-256 values identical = 8/8
generation_sha256 identical = YES
retrieval records identical = 104/104
formal ID and evidence bindings identical = 104/104
```

A future experiment run must bind:

- `generation_sha256`;
- model provider, exact model identifier, and relevant decoding parameters;
- prompt file path and SHA-256;
- question-set path and SHA-256;
- method path and version;
- retrieval configuration and deterministic seed where applicable;
- code revision or source-package hash.

Experiment metadata is external to the generation and cannot change its hash.

## 10. Research-stage sequence

```text
B0 design approval
→ minimal offline builder authorization
→ two-build reproducibility validation
→ small read-only claim-ID retrieval validation
→ separate decision on formal experiment preparation
```

The small retrieval validation stops at:

```text
question
→ retrieved formal_claim_id
→ resolved complete evidence transaction
```

It does not generate a final answer or run baseline comparisons.

## 11. Residual prerequisite disposition

The five prerequisites transferred from Stage2G-A are handled proportionately:

- G2B0-P01: no flat derived node ID is required by the L1 structured graph
  package; any future LightRAG-facing token is adapter-local and non-authority;
- G2B0-P02: canonical JSON escaping is the offline package control-character
  rule; a backend-specific profile is required only if a backend is selected;
- G2B0-P03: the sidecar and retrieval record explicitly carry the complete
  boundary fields rather than relying on an ambiguously named bundle;
- G2B0-P04: builder conformance focuses on two-build byte identity, joins,
  roles, counts, boundaries, and hashes, not production edge-token profiles;
- G2B0-P05: substantive LightRAG code review is required only before the
  optional thin-adapter retrieval step, not before offline package building.

## 12. Design review and stop

Internal scope review:

```text
production backend introduced = NO
LightRAG core modification required = NO
online transaction or switch required = NO
authority replaced by derived package = NO
evidence sidecar defined = YES
offline version isolation defined = YES
validator contract defined = YES
experiment generation binding defined = YES
implementation or experiment performed = NO
```

```text
STAGE2G_B0_MINIMAL_DESIGN_STATUS =
COMPLETED_PENDING_INDEPENDENT_REVIEW

NEXT_READINESS =
READY_FOR_INDEPENDENT_REVIEW_OF_STAGE2G_B0_MINIMAL_DESIGN_ONLY
```

Independent review must decide whether this L1 design is sufficient and
proportionate to the paper. It does not authorize implementation.
