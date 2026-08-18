# Stage2G-A Bounded Mapping, Derived-ID Profile, and Review-Evidence Correction — Codex Instruction v1

## 0. Document control

~~~text
DOCUMENT_ROLE =
STAGE2G_A_BOUNDED_CORRECTION_INSTRUCTION

DOCUMENT_VERSION = v1

TRIGGER_REVIEW_STATUS =
FAILED_CLOSED_WITH_BOUNDED_MAPPING
_AND_REVIEW_EVIDENCE_CORRECTION_REQUIRED

CURRENT_STAGE =
STAGE2G_A_BOUNDED_CORRECTION_PLANNING_ONLY

INSTRUCTION_STATUS =
READY_FOR_STAGE2G_A_BOUNDED_CORRECTION_EXECUTION
_USER_AUTHORIZATION_REQUIRED

STAGE2G_A_BOUNDED_CORRECTION_EXECUTION =
NOT_AUTHORIZED_BY_THIS_DOCUMENT

STAGE2G_A = NOT_YET_CLOSED_OR_FROZEN
STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
~~~

Creation of this instruction is a planning action only. Execution requires a
separate explicit user authorization.

## 1. Correction batch model

~~~text
CORRECTION_BATCH_C1 =
CREATE_THIS_ONE_INSTRUCTION_ONLY

CORRECTION_BATCH_C2 =
CREATE_VERSIONED_BOUNDED_CORRECTION
_AND_COMPLETE_REVIEW_EVIDENCE_PACKAGE_ONLY

CORRECTION_BATCH_C3 =
GPT_INDEPENDENT_REVIEW
_FREEZE_OR_RETURN_FOR_REVISION
~~~

Every correction batch has a mandatory stop.

Batch C2 may end only as:

~~~text
STAGE2G_A_BOUNDED_CORRECTION_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

STAGE2G_A = NOT_YET_CLOSED_OR_FROZEN
~~~

Only Batch C3 may declare Stage2G-A closed and frozen, and only after PASS.

## 2. Correction objective

Correct the three independent-review blocker groups without changing the frozen
18/104/208/104 formal population or performing materialization:

1. complete the normative formal-to-derived mapping;
2. freeze independently reproducible derived node, edge, and retrieval
   serialization/identity rules;
3. provide the nine previously missing independent-review inputs as byte-exact,
   explicitly non-authoritative review copies;
4. finalize the invariant matrix and produce a non-circular correction package.

This is a bounded design correction. It is not a redesign of the accepted
layered authority, atomicity, inference, independence, isolation, or
fail-closed backend principles.

## 3. Immutable v1 correction basis

All existing Stage2G-A v1 files are read-only correction inputs:

~~~text
stage2g_a_downstream_materialization_architecture_and_isolation_design_only_codex_instruction_v1.md
stage2g_a_authority_schema_and_field_mapping_v1.md
stage2g_a_formal_to_derived_field_mapping_v1.tsv
stage2g_a_inference_independence_and_retrieval_policy_v1.md
stage2g_a_isolation_transaction_and_rollback_contract_v1.md
stage2g_a_acceptance_invariant_matrix_v1.tsv
stage2g_a_design_summary_v1.md
stage2g_a_design_manifest_v1.tsv
~~~

Their directory is:

~~~text
/Users/cuihuafang/projects/LightRAG/
results_v3/stage2g_formal_admitted_evidence_downstream_design/
~~~

Rules:

- do not edit, overwrite, rename, move, delete, or reserialize any v1 file;
- v2 mapping and invariant artifacts supersede v1 only for the corrected
  normative surface;
- v1 remains historical correction evidence;
- no v1 manifest row may be retroactively changed;
- the correction manifest must bind all v1 files by current hash and size.

## 4. Accepted design decisions that must remain unchanged

The correction must preserve:

~~~text
IDENTITY_AND_ADMISSION_AUTHORITY =
Stage2F-E formal registries

SEMANTIC_AND_LOCATOR_AUTHORITY =
Stage2F-D v2 frozen semantic and locator artifacts

SOURCE_METADATA_AUTHORITY =
Stage2F-E0 frozen metadata and provenance artifacts

DERIVED_GRAPH =
NON_AUTHORITATIVE_REBUILDABLE_VIEW

RETRIEVAL_PROJECTION =
NON_AUTHORITATIVE_REBUILDABLE_VIEW

formal SOURCE / CLAIM / EVIDENCE_SUPPORT =
18 / 104 / 208

atomic transactions = 104
inferential-null-allowed claims = 63
dataset families / independence clusters = 18 / 18
count-eligible / unresolved clusters = 16 / 2
count-eligible / unresolved claims = 96 / 8

VALIDATED_EXPECTED_GRAPH_NODES = 366
VALIDATED_EXPECTED_GRAPH_EDGES = 728
~~~

The 366/728 values remain expected materialization invariants, not created graph
facts.

The correction must not resolve the two unresolved clusters or change any
inferential, retrieval, counting, formal admission, or upstream semantic value.

## 5. Exact Batch C2 output allowlist

Batch C2 may create exactly 18 files: nine correction-package files and nine
byte-exact review-evidence copies.

### 5.1 Nine correction-package files

In the Stage2G-A design directory:

~~~text
1. stage2g_a_formal_to_derived_field_mapping_v2.tsv
2. stage2g_a_derived_identity_and_retrieval_serialization_profile_v1.md
3. stage2g_a_derived_identity_and_retrieval_serialization_profile_v1.json
4. stage2g_a_derived_identity_and_retrieval_conformance_test_vectors_v1.tsv
5. stage2g_a_acceptance_invariant_matrix_v2.tsv
6. stage2g_a_bounded_mapping_and_derived_id_correction_note_v1.md
7. stage2g_a_independent_review_evidence_manifest_v1.tsv
8. stage2g_a_bounded_correction_summary_v1.md
9. stage2g_a_bounded_correction_manifest_v1.tsv
~~~

### 5.2 Nine byte-exact review-evidence copies

Create exactly one review-input subdirectory:

~~~text
stage2g_a_independent_review_inputs_v1/
~~~

It may contain exactly:

~~~text
01_stage2g_a_batch1_instruction.md
02_stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv
03_stage2f_d_successor_locator_association_map_v2.tsv
04_lightrag.py
05_base.py
06_namespace.py
07_networkx_impl.py
08_nano_vector_db_impl.py
09_json_kv_impl.py
~~~

Every copy must be byte-identical to its original. No banner, comment, path
rewrite, line-ending normalization, encoding conversion, formatting, or
annotation may be inserted into a review copy.

Review copies are:

~~~text
REVIEW_EVIDENCE_COPY_NON_AUTHORITY
~~~

They do not supersede or replace the original Stage2F-D or LightRAG files.

### 5.3 Output-count rule

~~~text
CORRECTION_PACKAGE_FILES = 9
REVIEW_EVIDENCE_COPY_FILES = 9
BATCH_C2_CREATED_FILES = 18
BATCH_C2_CREATED_DIRECTORIES = 1
~~~

The Batch C1 correction instruction is a frozen governance input and is not part
of the 18 Batch C2 files.

The future GPT independent correction review is a Batch C3 post-manifest decision
artifact and must not be created during Batch C2.

## 6. Create-only preflight

Before any C2 write:

1. check all nine correction-package targets are absent;
2. check the review-input subdirectory is absent;
3. check all nine original review sources exist;
4. capture read-only worktree status;
5. verify v1 manifest, v1 package, Stage2F-D, E0, and E inputs;
6. recompute the accepted 18/104/208/104 and 63/41, 16/2, 96/8 values.

~~~text
if any correction target exists:
    FAILED_CLOSED
    create nothing

if review-input directory exists:
    FAILED_CLOSED
    create nothing

if any review source is missing:
    FAILED_CLOSED
    create nothing
~~~

The existing dirty worktree is not itself a blocker. It must be preserved.

## 7. Mandatory mapping v2 corrections

The v2 mapping must retain the v1 TSV schema and may add explicit columns where
needed for serialization profile references, record grain, or review coverage.
Every proposed normalized-package, graph, lineage-sidecar, and retrieval field
must have an explicit row.

### 7.1 Complete EVIDENCE_SUPPORT lineage

At minimum, v2 must explicitly map:

~~~text
formal_evidence_id
formal_claim_id
formal_source_id
prospective_identity_local_key
exact_frozen_upstream_locator_association_key
claim_key
support_role
locator_fingerprint_sha256
locator_type
source_artifact_sha256
evidence_full_fingerprint_sha256
evidence_visible_token
admission_status
pdf_artifact_reference
pdf_sha256
pdf_page_1based
printed_page_label
section
table_or_figure
result_anchor
source_evidence_text_status
locator_status
locator_note
~~~

No field may be treated as covered merely because it appears in prose outside
the normative mapping matrix.

### 7.2 Complete atomic transaction table

The normalized logical table derived_atomic_transactions must have explicit
mapping rows for:

~~~text
transaction_id
formal_claim_id
formal_source_id
direct_result_formal_evidence_id
method_boundary_formal_evidence_id
evidence_count
transaction_status
~~~

Grain:

~~~text
one row per formal_claim_id
expected rows = 104
~~~

Every mapping must point to the frozen atomic transaction ledger and state the
foreign-key and role validations required.

### 7.3 Complete retrieval record

The logical CLAIM_TRANSACTION retrieval record must explicitly map:

~~~text
record_id
formal_claim_id
formal_source_id
direct_result_formal_evidence_id
method_boundary_formal_evidence_id
successor_candidate_key
direct_result_exact_upstream_locator_key
method_boundary_exact_upstream_locator_key
source_artifact_sha256
dataset_family_id
independence_cluster
inferential_status
inferential_null_claim_allowed
retrieval_eligibility
counting_eligibility
admission_status
derived_generation_id
derived_schema_version
retrieval_serialization_profile_version
retrieval_text
boundary_bundle
~~~

Each evidence key must be selected by the exact support_role, not by row order.

The retrieval admission_status is copied from the formal claim only after
validating that the source, claim, and both evidence supports are ADMITTED.

derived_generation_id, derived_schema_version, and serialization profile version
are design-governance fields. They must never be presented as frozen upstream
content.

### 7.4 Label-level retrieval mapping

The mapping must include one explicit row for every retrieval-text label:

~~~text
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
~~~

Each row must state:

- exact authority file and source column or deterministic display field;
- exact join;
- role selection, when applicable;
- missing-value behavior;
- newline and escaping rule;
- whether the value participates in retrieval serialization fingerprinting;
- whether it is embedded text or machine-only metadata.

MULTIPLE_ALLOWLISTED_INPUTS without label-level rows is not sufficient.

### 7.5 Mapping coverage audit

Batch C2 must perform a read-only coverage audit:

~~~text
required evidence-lineage fields omitted = 0
required atomic-transaction fields omitted = 0
required retrieval metadata fields omitted = 0
required retrieval label mappings omitted = 0
mapping rows without authority or design provenance = 0
model-inferred mapping rows = 0
~~~

The results must appear in v2 invariant matrix, correction note, and summary.

## 8. Derived node-ID profile

The profile must be frozen in both normative Markdown and machine-readable JSON.
The two representations must agree exactly.

### 8.1 Profile literal

~~~text
derived_identity_profile_version =
stage2g_a_derived_identity_profile_v1
~~~

### 8.2 Dataset-family and independence-cluster IDs

Input is the exact frozen upstream string.

Validation and encoding rules:

1. input must be a Unicode string containing at least one Unicode scalar value;
2. null and empty string fail closed;
3. input must already be Unicode NFC; non-NFC input fails closed and is not
   silently normalized;
4. no trimming, case folding, whitespace collapse, or punctuation replacement;
5. encode the exact NFC string as UTF-8 without BOM;
6. retain only RFC3986 unreserved ASCII bytes:
   A–Z, a–z, 0–9, hyphen, period, underscore, tilde;
7. encode every other byte as percent plus two uppercase hexadecimal digits;
8. a literal percent byte is not safe and becomes percent-25;
9. family ID is DFM: plus encoded value;
10. cluster ID is ICL: plus encoded value;
11. never truncate;
12. backend length incompatibility fails closed;
13. exact upstream string remains a separate property.

Collision checks:

~~~text
duplicate typed family IDs from distinct inputs = FAILED_CLOSED
duplicate typed cluster IDs from distinct inputs = FAILED_CLOSED
collision with any formal node ID = FAILED_CLOSED
cross-type collision after prefixing = FAILED_CLOSED
~~~

The conformance vectors must cover ASCII, space, percent, slash, non-ASCII NFC,
non-NFC rejection, empty rejection, and type-prefix separation.

## 9. Derived edge-ID materialization profile

### 9.1 Profile literal and namespace

~~~text
derived_edge_identity_profile_version =
stage2g_a_derived_edge_identity_profile_v1

edge_id_namespace = DGE-
~~~

### 9.2 Canonical field order

~~~text
1. profile_version
2. entity_type
3. relation_type
4. source_node_id
5. target_node_id
~~~

Fixed values:

~~~text
profile_version = stage2g_a_derived_edge_identity_profile_v1
entity_type = DERIVED_EDGE
~~~

### 9.3 Canonical serialization

Use the Stage2F-E0-style length-framed serialization:

~~~text
field_name|presence_flag|utf8_byte_length|value\n
~~~

Rules:

- field names are the fixed ASCII names above;
- presence_flag is 1 for all five required fields;
- byte length is base-10 ASCII with no leading zero except zero itself;
- separator is ASCII vertical bar;
- line ending is LF only;
- final field also ends in LF;
- encoding is UTF-8 without BOM;
- values must be non-empty;
- relation_type must be one frozen allowed relation literal;
- source and target IDs must pass their node-ID validators;
- no whitespace trimming or Unicode normalization is performed during edge
  serialization; non-NFC derived IDs have already failed node-ID validation.

### 9.4 Hash and visible ID

~~~text
full_edge_fingerprint =
lowercase hexadecimal SHA-256 of canonical UTF-8 payload bytes

visible_edge_token =
first 24 hexadecimal characters of full fingerprint, uppercase

derived_edge_id =
DGE- plus visible_edge_token
~~~

Store:

~~~text
derived_edge_id
full_edge_fingerprint_sha256
profile_version
relation_type
source_node_id
target_node_id
canonical_payload_utf8_hex
~~~

Collision rules:

~~~text
full SHA-256 collision across different canonical payloads = FAILED_CLOSED
visible 24-hex collision across different full hashes = FAILED_CLOSED
duplicate canonical edge payload = deterministic duplicate, deduplicate exactly once
same source and target with distinct relation type = distinct payload and ID
~~~

No backend internal edge key may replace derived_edge_id in the normalized
package or lineage sidecar.

## 10. Retrieval serialization profile

### 10.1 Profile literal

~~~text
retrieval_serialization_profile_version =
stage2g_a_retrieval_serialization_profile_v1
~~~

### 10.2 Text label order

Use exactly the 14 labels listed in Section 7.4, in that order.

### 10.3 Value canonicalization

The profile JSON and Markdown must freeze:

- exact authority field for each label;
- deterministic SOURCE display subprofile;
- exact DIRECT_RESULT and METHOD_BOUNDARY role selection;
- string encoding as UTF-8 without BOM;
- LF line endings;
- no model paraphrase;
- no trimming, case folding, or Unicode normalization of frozen field values;
- handling of embedded CR/LF and other control characters;
- exact missing-value policy.

Recommended fail-closed policy:

~~~text
required authority field missing = FAILED_CLOSED
required role missing or duplicated = FAILED_CLOSED
required formal ID missing = FAILED_CLOSED
required governance version missing = FAILED_CLOSED
optional frozen field explicitly empty = encode a profile-defined empty marker
~~~

The profile must choose and freeze one unambiguous escaping method. JSON string
escaping is acceptable only if the JSON profile fixes UTF-8 output, non-ASCII
handling, escape forms, separators, and key order. A length-framed labeled format
is also acceptable if fully specified.

### 10.4 Retrieval fingerprint

The profile must define a canonical retrieval payload distinct from display text,
including:

~~~text
profile_version
derived_schema_version
record_id
formal_source_id
direct_result_formal_evidence_id
method_boundary_formal_evidence_id
direct_result_exact_upstream_locator_key
method_boundary_exact_upstream_locator_key
source_artifact_sha256
dataset_family_id
independence_cluster
inferential_status
inferential_null_claim_allowed
retrieval_eligibility
counting_eligibility
admission_status
retrieval_text
~~~

The profile must freeze field order, length framing, encoding, hash algorithm,
full fingerprint representation, visible token length/case if one is used, and
collision handling.

The formal_claim_id remains record_id. A retrieval fingerprint does not replace
the formal ID.

## 11. Machine-readable profile JSON requirements

The JSON file must contain:

~~~text
profile_document_version
node_id_profile
edge_id_profile
retrieval_serialization_profile
allowed_node_types
allowed_relation_types
field_orders
encoding
normalization
percent_encoding
length_framing
hashing
visible_token
collision_policy
missing_value_policy
control_character_policy
~~~

Serialization of the JSON profile itself must be deterministic:

- UTF-8 without BOM;
- LF final newline;
- two-space indentation;
- object keys sorted lexicographically;
- ensure_ascii false;
- no trailing spaces.

Markdown and JSON inconsistencies are blocking.

## 12. Conformance test vectors

The TSV must include at least:

~~~text
vector_id
profile_component
input_json
expected_status
expected_canonical_text_or_hex
expected_full_sha256
expected_visible_token
expected_derived_id
notes
~~~

Required vector families:

1. dataset family ASCII;
2. cluster ASCII;
3. space encoding;
4. percent encoding;
5. slash encoding;
6. non-ASCII NFC encoding;
7. non-NFC fail-closed;
8. empty fail-closed;
9. each of the five relation types;
10. edge relation-type separation for identical node pair;
11. edge source/target order distinction;
12. retrieval payload with both evidence roles;
13. retrieval field containing embedded newline;
14. retrieval missing required field failure;
15. visible-token replay.

All PASS vectors must be independently recomputable using only the profile.
Failure vectors must not have fabricated hashes or IDs.

## 13. Acceptance invariant matrix v2

The v2 matrix must copy still-valid v1 invariants, preserve their IDs where
semantics are unchanged, and add correction invariants.

Mandatory changes:

~~~text
DIN-024 = FINALIZED
original Batch 2 files = 7
original v1 manifest valid = YES
~~~

Add at least:

~~~text
mapping evidence-lineage omissions = 0
mapping atomic-transaction omissions = 0
mapping retrieval-metadata omissions = 0
mapping retrieval-label omissions = 0

node-ID profile required rules frozen = PASS
edge-ID canonical profile frozen = PASS
retrieval serialization profile frozen = PASS
Markdown/JSON profile consistency = PASS
conformance PASS vectors replay = all/all
failure vectors rejected = all/all
profile collisions = 0

review evidence originals present = 9/9
review evidence copies present = 9/9
review evidence copy hash matches = 9/9
review evidence copy size matches = 9/9

correction files created = 18
v1 files modified = 0
authority files modified = 0
materialization artifacts created = 0
~~~

All expected graph or retrieval materialization invariants remain
NOT_EXECUTED_BY_DESIGN.

## 14. Independent-review evidence package

The nine original-to-copy bindings are:

| Copy | Original |
|---|---|
| 01_stage2g_a_batch1_instruction.md | Stage2G-A Batch 1 design-only instruction |
| 02_stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv | Stage2F-D v2 successor semantic ledger |
| 03_stage2f_d_successor_locator_association_map_v2.tsv | Stage2F-D v2 locator map |
| 04_lightrag.py | lightrag/lightrag.py |
| 05_base.py | lightrag/base.py |
| 06_namespace.py | lightrag/namespace.py |
| 07_networkx_impl.py | lightrag/kg/networkx_impl.py |
| 08_nano_vector_db_impl.py | lightrag/kg/nano_vector_db_impl.py |
| 09_json_kv_impl.py | lightrag/kg/json_kv_impl.py |

The review evidence manifest must include:

~~~text
evidence_id
evidence_class
original_path
copy_path
original_sha256
copy_sha256
original_byte_size
copy_byte_size
hash_match
size_match
review_purpose
authority_status
~~~

Every hash_match and size_match must be YES.

The correction summary must state that the GPT reviewer still must open and
independently inspect these files. Copy verification is not itself substantive
independent review.

## 15. Correction note

The correction note must:

- quote the independent-review decision status without claiming PASS;
- enumerate every omitted v1 mapping field;
- identify all mapping v2 additions by mapping ID family;
- describe the provenance-grain rule retained from v1;
- describe node-ID, edge-ID, and retrieval profile decisions;
- report conformance vector results;
- report review evidence 9/9 copy integrity;
- explain that v1 files were not modified;
- state that accepted v1 architecture remains unchanged;
- list remaining Stage2G-B capability blockers;
- state that correction completion remains pending independent review.

## 16. Correction summary

The summary must report:

1. v1 correction basis and independent-review failure status;
2. exact new output counts;
3. mapping coverage results;
4. profile literals and serialization decisions;
5. conformance results;
6. review evidence integrity;
7. unchanged 18/104/208/104 and 63/41, 16/2, 96/8;
8. unchanged expected 366/728;
9. zero v1 or authority modifications;
10. zero materialization, model, API, adapter, graph, KB, embedding, or index
    outputs;
11. remaining backend capability blockers;
12. pending GPT independent review status.

The summary must omit the correction-manifest self-hash.

## 17. Non-circular correction manifest

The correction manifest is created last.

Required columns:

~~~text
entry_type
path
raw_sha256
byte_size
validation_status
commit_status
notes
~~~

Required entry types:

~~~text
FROZEN_CORRECTION_INSTRUCTION
FROZEN_V1_DESIGN_INPUT
FROZEN_AUTHORITY_INPUT
REVIEW_EVIDENCE_ORIGINAL
REVIEW_EVIDENCE_COPY_NON_AUTHORITY
NEW_STAGE2G_A_CORRECTION_OUTPUT
MANIFEST_SELF
~~~

All eight non-manifest correction-package files and all nine review copies must
be frozen before the manifest is created.

The manifest self-row excludes its own hash and byte size. The manifest terminal
SHA-256 is report-only.

The future GPT correction review is post-manifest and must not be inserted
retroactively.

## 18. Batch C2 execution order

~~~text
1. verify explicit C2 user authorization
2. verify all 18 target files and review directory are absent
3. capture read-only worktree status
4. verify v1 correction basis and frozen authority
5. recompute accepted formal and governance counts
6. create nine byte-exact review copies
7. verify copy hash and size equality 9/9
8. create mapping v2
9. create profile Markdown and JSON
10. generate and independently replay conformance vectors
11. create invariant matrix v2
12. create correction note
13. create review evidence manifest
14. cross-check all corrected artifacts
15. create correction summary without manifest hash
16. freeze and hash all 17 non-manifest C2 files
17. create correction manifest last
18. verify exactly 18 C2 files and one review subdirectory
19. verify no v1, authority, legacy, or unrelated file changed
20. report pending GPT independent review and stop
~~~

No correction output may be generated by a model from missing authority content.
All corrections are deterministic specifications or evidence copies.

## 19. Immediate stop conditions

Stop without partial output when preflight finds:

- any correction target already exists;
- the review evidence directory already exists;
- a source review file is missing;
- a v1 or authority hash mismatch;
- a formal count or exact join regression;
- an ambiguous mapping authority;
- a required field that cannot be traced deterministically;
- a Markdown/JSON profile conflict;
- a conformance vector mismatch;
- a review copy hash or size mismatch;
- a need to modify any existing file;
- a need to create any non-allowlisted file.

If a failure occurs after C2 creation starts, do not overwrite, delete, or conceal
partial outputs. Report exact partial state for a separately authorized bounded
recovery decision.

## 20. Prohibited actions

Still prohibited:

~~~text
create graph nodes or edges
create or modify a KB
generate embeddings
create vector or retrieval indexes
call any LightRAG write interface
initialize a LightRAG workspace
create an adapter prototype or fixture
modify Stage2F-D, E0, or E
modify any Stage2G-A v1 file
change 18/104/208/104
change inferential or independence decisions
run a model or API
run an experiment
enter Stage2G-B or Stage2G-C
~~~

Git prohibitions remain:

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

No Git staging, commit, branch, push, tag, or pull request is authorized.

## 21. Required C2 terminal report

On successful correction execution:

~~~text
STAGE2G_A_BOUNDED_CORRECTION_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

STAGE2G_A = NOT_YET_CLOSED_OR_FROZEN

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2G_A
_BOUNDED_CORRECTION_REVIEW_ONLY

STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
~~~

The terminal report must list all 18 new files, correction-manifest hash and
size, mapping and conformance results, review evidence 9/9 integrity, unchanged
formal counts, and absence of materialization artifacts.

## 22. Batch C1 terminal state

Creation of this instruction establishes only:

~~~text
CORRECTION_BATCH_C1_CREATED_FILES = 1

CURRENT_STAGE =
STAGE2G_A_BOUNDED_CORRECTION_PLANNING_ONLY

INSTRUCTION_STATUS =
READY_FOR_STAGE2G_A_BOUNDED_CORRECTION_EXECUTION
_USER_AUTHORIZATION_REQUIRED

STAGE2G_A_BOUNDED_CORRECTION_EXECUTION = NOT_AUTHORIZED
STAGE2G_A = NOT_YET_CLOSED_OR_FROZEN
STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
~~~
