# Stage2G-A Isolation, Transaction, and Rollback Contract v1

## 1. Status

~~~text
CONTRACT_CLASS = DESIGN_ONLY
BACKEND_CAPABILITY_DEPENDENT = YES
MATERIALIZATION_TRANSACTION_EXECUTED = NO
LIGHTRAG_WORKSPACE_CREATED = NO
~~~

This contract defines conditions a future Stage2G-B must satisfy. It is not an
implementation plan or authorization.

## 2. Isolation zones

### 2.1 Authority zone

All Stage2F-D v2, Stage2F-E0, and Stage2F-E files are immutable read-only inputs.
They must never be copied over, normalized in place, or used as a working
database.

### 2.2 Legacy zone

Historical triples, reasoning paths, questions, experiment results, review
packages, backups, old KB files, and old vector workspaces are neither authority
inputs nor write targets.

### 2.3 Stage2G-A design zone

The current directory is limited to the one Batch 1 instruction and seven Batch
2 design files. Graph, KB, embedding, index, model, adapter, fixture, and sample
materialization files are forbidden here.

### 2.4 Future Stage2G-B generation zone

A future implementation must use a new, versioned generation root and a unique
namespace prefix. The logical form is:

~~~text
stage2g_b_generation/
  generation_id/
    normalized_package/
    graph_projection/
    retrieval_projection/
    lineage_sidecar/
    validation/
    generation_manifest
    completion_marker
~~~

This is a logical contract only. No such directory was created.

## 3. Explicit write allowlist rule

Every future execution must have a predeclared file, namespace, and backend
allowlist. No glob-based broad write target is permitted.

For the current Stage2G-A Batch 2, the only writes are the seven named design
files in the instruction. Existing targets cause a fail-closed stop.

## 4. Current default LightRAG capability disposition

| Requirement | Result | Evidence summary | Stage2G-B disposition |
|---|---|---|---|
| Lossless typed nodes across graph/vector | LOSSY | custom-KG rebuilds fixed node fields; vector meta_fields filters more fields | BLOCKED |
| Complete evidence lineage | LOSSY | custom-KG fixed fields omit formal lineage | BLOCKED |
| Formal node IDs | PASS | entity_name can equal formal ID | Retain but not sufficient |
| Directed relation semantics | LOSSY | default NetworkXStorage creates nx.Graph | BLOCKED |
| Cross-storage atomic commit | UNSUPPORTED | sequential writes plus independent callbacks | BLOCKED |
| Namespace isolation | SUPPORTED | working_dir and namespace_prefix determine default files | Required with unique values |
| Generation switch | UNSUPPORTED | no active-generation pointer in inspected core | BLOCKED |
| Reliable rollback | UNSUPPORTED | no coordinated undo; partial state may be persisted | BLOCKED |
| Idempotent replay | UNKNOWN | partial deterministic IDs do not prove end-to-end replay | BLOCKED |
| Partial-write detection | UNSUPPORTED | no custom-KG transaction ledger or checked callback result set | BLOCKED |

Other storage backends are UNKNOWN and remain blocked until a separately scoped
review establishes their behavior.

## 5. Required future architecture

The preferred architecture is:

~~~text
formal authority inputs
→ deterministic normalized derived package
→ isolated versioned generation
→ complete structural and semantic validation
→ immutable generation manifest
→ atomic active-generation switch
→ rebuildable backend projections
~~~

Status:

~~~text
BACKEND_CAPABILITY_DEPENDENT
~~~

A backend that lacks a reliable atomic namespace/alias switch and rollback must
produce:

~~~text
FAILED_CLOSED_FOR_STAGE2G_B_IMPLEMENTATION
~~~

Best-effort deletion after a partial write is not rollback.

## 6. Future materialization transaction

### 6.1 Preflight

Required checks:

- explicit Stage2G-B authorization;
- all authority hashes and sizes match frozen manifests;
- all formal-source, claim, and evidence joins pass;
- output generation ID is new;
- staging targets are absent;
- backend capability requirements are PASS/SUPPORTED;
- exact schema and adapter versions are frozen;
- formal and legacy zones are read-only;
- no unresolved UNKNOWN capability is required by the execution path.

### 6.2 Deterministic build plan

The build plan must freeze:

~~~text
generation_id
input manifest hashes
schema version
mapping version
adapter version
backend type and version
namespace prefix
serialization version
expected node and edge counts
expected retrieval record count
expected lineage count
~~~

All derived rows are sorted by typed ID. All fingerprints use versioned,
length-prefixed canonical payloads.

### 6.3 Staging

The complete generation is written only into a unique inactive namespace.
Nothing is written to the active generation. The staging namespace must not share
file names, prefixes, collections, tables, graph names, or vector namespaces with
legacy or active data.

### 6.4 Validation

Validation must cover:

- 18/104/208 formal population;
- 104 complete atomic transactions;
- expected schema cardinalities;
- every formal ID present;
- every evidence lineage record complete;
- exactly-one family and cluster per claim;
- 63 inferential-null flags retained;
- 16/2 cluster eligibility split;
- 96/8 claim eligibility split;
- no model-inferred fields;
- no fuzzy or row-order joins;
- graph direction and relation type retained;
- backend records reversible to normalized package IDs;
- manifest hash and byte-size closure;
- absence of writes outside staging.

### 6.5 Commit

Commit eligibility exists only after the inactive generation is immutable and all
blocking validations pass.

Commit must be an atomic change of a small active-generation reference, alias, or
pointer. For filesystem storage this requires a same-filesystem atomic replacement
with directory and parent durability specified. For a remote backend it requires
a native atomic alias or transaction whose semantics have been reviewed.

No record-by-record copy into the active namespace is an atomic generation
switch.

### 6.6 Post-commit verification

After the switch:

- read the active generation reference;
- verify it names the committed immutable generation;
- verify the generation manifest;
- perform read-only count and ID checks;
- record commit status separately from validation status.

### 6.7 Rollback

Rollback changes the active-generation reference back to the previous immutable,
validated generation. It does not delete the failed generation during the
critical recovery path.

Rollback authority, reason, old generation ID, new generation ID, and hashes must
be recorded. Deletion or retention policy is a later housekeeping stage.

## 7. Crash and recovery matrix

| Crash point | Required observable state | Recovery |
|---|---|---|
| Before staging | Active generation unchanged | Restart preflight |
| During normalized package build | Incomplete inactive generation, no completion marker | Quarantine generation; do not activate |
| During graph/vector projection | Incomplete inactive generation, no completion marker | Quarantine generation; do not activate |
| During validation | Inactive generation only | Resume read-only validation or quarantine |
| Before active switch | Old active generation remains active | Retry only after full revalidation |
| During atomic switch | Either old or new complete reference, never a mixed record set | Read reference and verify manifest |
| After switch before receipt | New generation may be active and complete | Reconcile pointer and manifest; do not rebuild blindly |
| Post-commit verification failure | New generation immutable but not trusted | Atomically switch back to previous generation |

## 8. Idempotent replay contract

End-to-end idempotence is currently UNKNOWN for the inspected LightRAG path.
A future adapter must prove:

1. identical authority inputs and versions produce identical normalized bytes;
2. identical normalized bytes produce identical typed node and edge IDs;
3. repeated staging never mutates an active generation;
4. a completed generation is reused or rejected by exact manifest identity;
5. a partial generation cannot be mistaken for complete;
6. relation identity includes relation type and unambiguous boundaries;
7. content-equal but formally distinct records do not collapse.

## 9. Partial-write detection

Every future generation requires:

~~~text
generation_state = BUILDING | VALIDATING | VALIDATED | COMMITTED | QUARANTINED
completion_marker = written only after all immutable generation files are frozen
validation_status = separate field
commit_status = separate field
~~~

Absence of a completion marker means the generation is not activatable.

## 10. Current code-specific hazards

The current inspected default path has these design hazards:

- LightRAG construction creates working_dir if absent;
- chunk ID derives from cleaned content, allowing formally distinct identical
  content to collapse;
- entity graph fields are fixed by custom-KG projection;
- entity vector metadata omits some graph fields;
- relationship vector identity derives from src_id plus tgt_id without relation
  type or delimiter;
- default NetworkX storage is undirected;
- writes occur across chunks, nodes, edges, and vectors in separate steps;
- exception handling may still invoke persistence callbacks after partial update;
- callback return values are not used as a transaction decision;
- no active-generation switch or transaction ledger is present.

Therefore current ainsert_custom_kg is not approved as the Stage2G-B
materialization boundary.

## 11. Dirty-worktree constraints

Prohibited:

~~~text
git add -A
git add .
git clean
git reset --hard
git checkout -- .
git restore .
repository-wide formatting
bulk rename
delete untracked files
modify unrelated files
~~~

Only the read-only Git commands allowed by the Batch 1 instruction may be used.

## 12. Stage2G-B entry requirements

Before Stage2G-B can be authorized, a new instruction must:

- select an exact backend and adapter;
- resolve LOSSY, UNSUPPORTED, and UNKNOWN capability findings;
- freeze generation-switch semantics;
- freeze reliable rollback;
- define a no-write conformance validator;
- define exact materialization outputs;
- obtain separate user authorization.

~~~text
CURRENT_STAGE2G_B_READINESS =
BLOCKED_PENDING_BACKEND_AND_ADAPTER_CONTRACT

STAGE2G_B_AUTHORIZATION = NO
~~~
