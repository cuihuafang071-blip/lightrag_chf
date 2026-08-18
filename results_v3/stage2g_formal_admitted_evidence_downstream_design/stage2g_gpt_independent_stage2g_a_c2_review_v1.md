# GPT Independent Stage2G-A Bounded Correction C2 Review v1

## 1. Review decision

```text
GPT_INDEPENDENT_STAGE2G_A_C2_REVIEW_STATUS =
FAILED_CLOSED_WITH_BOUNDED_PROFILE_VECTOR
_AND_REVIEW_INPUT_CORRECTION_REQUIRED

STAGE2G_A =
NOT_YET_CLOSED_OR_FROZEN

STAGE2G_B_MATERIALIZATION =
NOT_AUTHORIZED

STAGE2G_C_RETRIEVAL_INDEX =
NOT_AUTHORIZED
```

The C2 package substantially corrects the original Stage2G-A mapping and
serialization gaps. Its manifest, correction-output hashes, formal mapping
coverage, and available conformance vectors are internally coherent.

Stage2G-A cannot yet be closed because:

1. the derived node-profile literal does not match the frozen C1 v1 execution
   specification;
2. the machine-readable profile omits a mandatory `control_character_policy`
   section;
3. the conformance-vector TSV does not satisfy the frozen schema and omits two
   required vector families;
4. the retrieval `boundary_bundle` mapping still names only six of the eight
   frozen boundary fields;
5. the nine review-evidence originals and nine review copies were not supplied
   in the current review turn, so substantive independent review of the
   Stage2F-D ledgers and LightRAG code remains incomplete.

These are bounded Stage2G-A specification and review-input defects. They do not
invalidate Stage2F-E, change the admitted population, or authorize Stage2G-B.

## 2. Package and manifest verification

The correction manifest independently recalculates to:

```text
rows = 56
byte size = 15,851
raw SHA-256 =
bcb4b1d0ba2666b56bff79dd3acef2972bd33830a08052a81ee10134ec041067
```

This matches the submitted handoff.

Manifest composition:

```text
FROZEN_CORRECTION_INSTRUCTION = 2
FROZEN_V1_DESIGN_INPUT = 8
FROZEN_AUTHORITY_INPUT = 19
REVIEW_EVIDENCE_ORIGINAL = 9
REVIEW_EVIDENCE_COPY_NON_AUTHORITY = 9
NEW_STAGE2G_A_CORRECTION_OUTPUT = 8
MANIFEST_SELF = 1
TOTAL = 56
```

The manifest self-row correctly excludes its own hash and size. The summary
correctly omits the manifest self-hash.

Of 55 non-self manifest entries:

```text
directly mounted and independently hash/size checked = 34
direct hash mismatches = 0
direct size mismatches = 0
```

All eight non-manifest correction-package outputs match the manifest exactly:

```text
mapping v2:
3d4760a32f0c108219a4ef33a90a4ae967039547fa3abe33844ad32f543aab5a

profile Markdown:
c8d6758adc72054c79eb93b720599558f30c27ab3f38f8771b60bff2ea19a739

profile JSON:
90575b007d34e021015bf36804b174be5adee655154c262853ab804d1081ee5b

conformance vectors:
7ed67fe30ab5bc048d6deb18b2f1458d48d9168721a250531a115c54d6c76d33

invariant matrix v2:
82cd230e46eea6dec7cc7321f04db974843f9c9fa43f11b060a89e7c0a787243

correction note:
59e5a910cc1a946fd1a6e11584075bf5df9fbda1b13bdcfe2074f2fe97fcb274

review-evidence manifest:
75cb8417b076d567b9ba8ccb91b01e0ceef5c8345477eea8ae235536a07060f5

correction summary:
629586464ea352e3ff2e281b9c7a120e02b44ae3ce2837f26450c84821981b34
```

The review-evidence manifest is internally consistent with the correction
manifest for all nine original/copy bindings:

```text
original hash/size records match correction manifest = 9/9
copy hash/size records match correction manifest = 9/9
declared original/copy hashes equal = 9/9
declared original/copy sizes equal = 9/9
```

This verifies package bookkeeping, not the bytes of files that were not uploaded.

## 3. Mapping v2 findings

Independently confirmed:

```text
mapping rows = 124
mapping columns = 18
duplicate mapping IDs = 0
blank mapping cells = 0
```

Explicit mapping families:

```text
MAP-SRC = 17
MAP-CLM = 22
MAP-EVR = 24
MAP-TX = 7
MAP-RET = 22
MAP-RTL = 14
MAP-EDG = 12
MAP-DFM = 2
MAP-ICL = 4
```

Required-field coverage by explicit mapping row or exact source-column binding:

```text
evidence-lineage required fields covered = all
atomic-transaction required fields covered = 7/7
retrieval-record required fields covered = all
retrieval-text labels covered = 14/14
```

The v1 omissions are now explicitly represented, including:

```text
prospective_identity_local_key
claim_key
evidence_visible_token
admission_status
locator_note
pdf_sha256
```

The independent `derived_atomic_transactions` table is now explicitly defined
at one row per formal claim.

### Remaining mapping inconsistency

`MAP-RET-006` defines `boundary_bundle` from only:

```text
support_statement_type
experimental_unit_structure
causal_confounding_boundary
critical_conditions
allowed_conclusion
forbidden_extrapolation
```

The accepted policy and corrected profile define the complete frozen bundle as
eight fields, additionally including:

```text
inferential_status
inferential_null_claim_allowed
```

Those two fields exist elsewhere as record-local mappings and participate in the
canonical fingerprint, which is good. But a field explicitly named
`boundary_bundle` must either contain all eight frozen boundary fields or be
renamed to a six-field semantic-boundary sub-bundle. The current mapping,
profile language, and summary therefore do not describe the same bundle.

## 4. Profile Markdown/JSON findings

The Markdown and JSON are internally consistent on most implemented literals,
field orders, encoding, edge hashing, retrieval hashing, and collision rules.

The JSON itself is deterministically serialized:

```text
UTF-8 without BOM = PASS
LF final newline = PASS
two-space indentation = PASS
recursive lexicographic key ordering = PASS
ensure_ascii false = PASS
```

The canonical retrieval payload contains all eight mandatory boundary fields
separately, and `retrieval_text` does not replace them.

### Blocking profile-literal mismatch

The frozen C1 v1 detailed instruction requires:

```text
derived_identity_profile_version =
stage2g_a_derived_identity_profile_v1
```

The C2 Markdown and JSON instead use:

```text
stage2g_a_derived_node_identity_profile_v1
```

The concise C1 v2 wrapper states that it controls only five corrections and all
other v1 rules remain binding. It did not authorize changing this literal.

This is a deterministic profile-version mismatch. Two compliant implementations
could reject one another's node identity profile even though their encoding
algorithm is otherwise identical.

### Blocking missing JSON section

The frozen C1 v1 instruction requires the machine-readable JSON to contain:

```text
control_character_policy
```

The JSON has no such top-level section.

It contains a C0/C1 prohibition for `derived_generation_id` and prose-level
handling of embedded bytes, but that does not satisfy the required
machine-readable control-character policy for all profile components.

The JSON must explicitly freeze, at minimum:

```text
derived_generation_id controls
derived-node input controls
edge field controls
retrieval authority-value controls
embedded CR/LF/vertical-bar behavior
forbidden or allowed C0/C1 cases
```

## 5. Independent conformance replay

The available 19 vectors contain:

```text
PASS vectors = 14
FAILED_CLOSED vectors = 5
```

Independent replay confirmed:

```text
positive vectors exact payload/hash/token/ID replay = 14/14
negative conditions rejected = 5/5
observed full-hash collisions = 0
observed visible-token collisions = 0
```

The tested behaviors correctly include:

```text
ASCII family and cluster IDs
space, slash, percent, and non-ASCII UTF-8 percent encoding
non-NFC rejection
empty-value rejection
all five allowed edge relation domains
edge domain mismatch rejection
duplicate edge rejection
retrieval SHA-256 and 24-hex token replay
embedded LF and vertical-bar length framing
missing required retrieval field rejection
```

### Blocking vector-schema mismatch

The frozen C1 v1 instruction requires columns including:

```text
profile_component
expected_status
expected_canonical_text_or_hex
```

The actual TSV instead uses:

```text
subject
expected_result
expected_canonical_payload_utf8_hex
```

Additional columns are allowed, but replacing required columns was not
authorized.

### Blocking missing required vector families

The C1 v1 instruction separately requires:

```text
edge relation-type separation for identical node pair
edge source/target order distinction
```

No PASS vector compares the same node pair under different relation types.

`EDG-006` reverses an ASSERTS source/target pair and correctly fails the relation
domain check. It does not demonstrate that two otherwise valid canonical edge
payloads differing only by source/target order produce different hashes and IDs.

Therefore:

```text
required conformance vector families complete = NO
```

The statement `14/14 positive vectors replay` is true for the vectors present,
but it does not establish full compliance with the frozen required vector
families.

## 6. Invariant-matrix findings

The v2 invariant matrix has:

```text
rows = 79
DIN-024 = FINALIZED
```

It correctly keeps graph and retrieval materialization invariants unexecuted and
retains the backend blockers.

However, the following PASS claims are premature because of the defects above:

```text
CIN-006 Markdown and JSON profile consistency
CIN-010 positive conformance vectors replay exactly
CIN-016 node-ID profile required rules frozen
CIN-018 retrieval serialization profile frozen
```

The files are largely internally consistent, but the node-profile literal does
not comply with the frozen instruction, the JSON profile lacks a mandatory
section, and the conformance suite omits required families.

## 7. Review-evidence input gap

The C2 package was designed specifically so that GPT could open and substantively
inspect:

```text
01 Stage2G-A Batch-1 instruction
02 Stage2F-D semantic ledger
03 Stage2F-D locator map
04 lightrag.py
05 base.py
06 namespace.py
07 networkx_impl.py
08 nano_vector_db_impl.py
09 json_kv_impl.py
```

These nine review copies and their nine originals were not uploaded in the
current review turn.

The manifest and evidence manifest prove only the declared hash/size bindings.
They do not allow substantive independent verification of:

```text
104/104 claim-to-semantic joins
208/208 evidence-to-locator joins
63/41 inferential-null split from raw rows
all mapped Stage2F-D source columns
fixed-field custom-KG projection
NetworkX directedness
vector metadata filtering
cross-storage write ordering
persistence callback behavior
namespace handling
rollback and generation-switch absence
```

The conservative Stage2G-B block remains safe. Stage2G-A closure still requires
the nine review-copy files to be supplied for direct inspection.

## 8. Preserved valid authority

No Stage2F authority is changed:

```text
Stage2F-D v2 = AUTHORITATIVE
Stage2F-E0 = CLOSED_AND_FROZEN
Stage2F-E = CLOSED_AND_FROZEN

FORMAL SOURCE = 18
FORMAL CLAIM = 104
FORMAL EVIDENCE_SUPPORT = 208
ATOMIC TRANSACTIONS = 104
```

The following Stage2G-A foundations remain accepted:

```text
layered authority binding
formal identity/admission authority separated from semantic carriers
rebuildable non-authoritative graph and retrieval views
one atomic retrieval transaction per formal claim
inferential-null boundary retention
cluster-based independence counting
expected graph cardinality 366/728
versioned inactive staging
atomic generation-switch requirement
best-effort deletion rejected as rollback
current default LightRAG direct materialization blocked
```

No graph, KB, embedding, index, adapter, model, API, or experiment was created
during this review.

## 9. Required bounded next step

```text
NEXT_READINESS =
READY_FOR_STAGE2G_A_C2
_PROFILE_VECTOR_AND_REVIEW_INPUT
_BOUNDED_CORRECTION_PLANNING_ONLY
```

A bounded correction may:

1. create a versioned corrected profile Markdown and JSON;
2. use the exact frozen node-profile literal or explicitly obtain a new
   instruction-level authorization to supersede it;
3. add the required machine-readable `control_character_policy`;
4. correct the retrieval `boundary_bundle` mapping to all eight fields;
5. create a versioned conformance-vector TSV with the required column schema;
6. add explicit relation-type-separation and source/target-order vectors;
7. update the invariant matrix, correction note, summary, and manifest;
8. provide the nine byte-exact review-copy files for substantive C3 review.

It must not:

```text
modify C2 v1 correction files
modify Stage2G-A v1
modify Stage2F-D, E0, or E
change 18/104/208/104
change 63/41, 16/2, 96/8, or expected 366/728
create graph, KB, embedding, index, adapter, or workspace artifacts
call LightRAG writes
run models, APIs, or experiments
authorize Stage2G-B or Stage2G-C
```

No new Codex execution instruction should be generated until the user confirms
the exact bounded-correction scope, output count, stop conditions, and
independent-review inputs.
