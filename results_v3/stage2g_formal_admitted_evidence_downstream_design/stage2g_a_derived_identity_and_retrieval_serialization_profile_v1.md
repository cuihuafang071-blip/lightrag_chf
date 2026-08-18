# Stage2G-A Derived Identity and Retrieval Serialization Profile v1

## 1. Status

~~~text
profile_document_version =
stage2g_a_derived_identity_and_retrieval_profile_v1

derived_schema_version =
stage2g_a_formal_derived_schema_v1

materialization_performed = NO
~~~

This profile freezes deterministic design rules only.

## 2. Derived generation contract

~~~text
authority = future Stage2G-B frozen build plan
required_at_materialization_time = YES
Stage2G-A actual value = NOT_ASSIGNED
encoding = UTF-8 without BOM
normalization = NFC
empty = forbidden
C0 and C1 control characters = forbidden
exact format = MUST_BE_FROZEN_BY_STAGE2G_B
~~~

derived_generation_id is required retrieval metadata at materialization time but
is excluded from retrieval content fingerprinting so identical authority content
does not change identity solely because a generation is rebuilt.

## 3. Common encoding

- Text encoding: UTF-8 without BOM.
- Framing line ending: LF byte 0A.
- No trimming, case folding, whitespace collapse, or punctuation replacement.
- Frozen upstream values are preserved as parsed Unicode scalar sequences and
  are not Unicode-normalized by this profile.
- Derived dataset-family and cluster inputs must already be NFC.
- A missing required field fails closed.
- A present frozen field whose authoritative value is empty is encoded with
  presence flag 1 and byte length 0.

## 4. Length framing

All canonical framed fields use:

~~~text
field_name|presence_flag|utf8_byte_length|value\n
~~~

Rules:

- field_name is the exact ASCII profile field name;
- presence_flag is ASCII 1 for every required or present field;
- utf8_byte_length is unsigned base-10 ASCII with no leading zero;
- separators are ASCII vertical bars;
- value is the exact UTF-8 byte sequence;
- every frame, including the last, ends with LF;
- embedded vertical bars, CR, LF, or other bytes in a value are unambiguous
  because parsers consume the declared byte length.

## 5. Formal node validation

~~~text
SOURCE = ^SRC-[0-9A-F]{24}$
CLAIM = ^CLM-[0-9A-F]{24}-[0-9A-F]{24}$
EVIDENCE_SUPPORT =
^EVR-[0-9A-F]{24}-[0-9A-F]{24}-[0-9A-F]{24}$
~~~

Formal IDs are copied verbatim and never replaced by derived IDs.

## 6. Dataset-family and cluster node IDs

Profile:

~~~text
node_identity_profile_version =
stage2g_a_derived_node_identity_profile_v1
~~~

Input rules:

1. input is the exact frozen upstream string;
2. null or empty fails closed;
3. input must already be NFC; non-NFC fails closed;
4. encode as UTF-8 without BOM;
5. retain only RFC3986 unreserved ASCII bytes:
   A-Z a-z 0-9 hyphen period underscore tilde;
6. every other byte becomes percent plus two uppercase hexadecimal digits;
7. a literal percent becomes percent-25;
8. never truncate.

Output:

~~~text
DATASET_FAMILY = DFM: plus encoded value
INDEPENDENCE_CLUSTER = ICL: plus encoded value
~~~

The exact upstream value is stored separately.

Any collision between distinct inputs, between node types, or with a formal ID
fails closed. Backend length incompatibility fails closed.

## 7. Derived edge identity

~~~text
derived_edge_identity_profile_version =
stage2g_a_derived_edge_identity_profile_v1

edge_id_namespace = DGE-
entity_type = DERIVED_EDGE
~~~

Allowed relation types and domains:

| relation_type | source type | target type |
|---|---|---|
| ASSERTS | SOURCE | CLAIM |
| SUPPORTS | EVIDENCE_SUPPORT | CLAIM |
| LOCATED_IN | EVIDENCE_SUPPORT | SOURCE |
| BELONGS_TO_DATASET_FAMILY | CLAIM | DATASET_FAMILY |
| BELONGS_TO_CLUSTER | CLAIM | INDEPENDENCE_CLUSTER |

Canonical field order:

~~~text
profile_version
entity_type
relation_type
source_node_id
target_node_id
~~~

profile_version is the derived edge identity profile version literal. All five
fields are non-empty and use common length framing.

Hashing:

~~~text
full_edge_fingerprint_sha256 =
lowercase hexadecimal SHA-256 of canonical payload bytes

visible_edge_token =
uppercase first 24 hexadecimal characters of the full hash

derived_edge_id =
DGE- plus visible_edge_token
~~~

Store the ID, full hash, profile version, relation type, source ID, target ID, and
canonical_payload_utf8_hex.

Collision and duplicate rules:

~~~text
different payloads with same full hash = FAILED_CLOSED
different full hashes with same visible token = FAILED_CLOSED
duplicate canonical edge within one generation = FAILED_CLOSED
same node pair with different relation type = distinct payload and ID
~~~

Whole-generation replay may reuse or reject only by exact completed-manifest
identity.

## 8. Retrieval text serialization

~~~text
retrieval_serialization_profile_version =
stage2g_a_retrieval_serialization_profile_v1
~~~

Each label is an exact field_name in common length framing. Label order:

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

SOURCE is a nested common-framed value with this order:

~~~text
exact_title_display
ordered_authors_display
publication_year
venue_display
doi_display
~~~

Each locator label is a nested common-framed value selected by exact support_role
and ordered:

~~~text
locator_type
pdf_page_1based
printed_page_label
section
table_or_figure
result_anchor
~~~

No model paraphrase is allowed. A required row, role, or field missing or
duplicated fails closed. Present authoritative empty fields are encoded as
presence 1, length 0.

## 9. Canonical retrieval payload

~~~text
retrieval_entity_type = DERIVED_RETRIEVAL_RECORD
~~~

Canonical field order:

~~~text
profile_version
entity_type
derived_schema_version
record_id
formal_source_id
direct_result_formal_evidence_id
method_boundary_formal_evidence_id
direct_result_exact_upstream_locator_key
method_boundary_exact_upstream_locator_key
source_artifact_sha256
successor_candidate_key
dataset_family_id
independence_cluster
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
retrieval_text
~~~

profile_version is the retrieval serialization profile version literal.
entity_type is DERIVED_RETRIEVAL_RECORD.
derived_schema_version is stage2g_a_formal_derived_schema_v1.
record_id is formal_claim_id.

The eight boundary fields are separate machine fields and participate directly
in the canonical payload. retrieval_text does not replace them.

Hashing:

~~~text
retrieval_full_fingerprint_sha256 =
lowercase hexadecimal SHA-256 of canonical retrieval payload bytes

retrieval_visible_token =
uppercase first 24 hexadecimal characters of the full hash
~~~

The visible token is a derived retrieval identifier only and never replaces
formal_claim_id.

Hash and token collision handling is fail closed under the same full-hash and
visible-token rules as derived edges.

## 10. Required retrieval metadata outside the content fingerprint

~~~text
formal_claim_id
derived_generation_id
canonical_retrieval_payload_utf8_hex
retrieval_full_fingerprint_sha256
retrieval_visible_token
~~~

formal_claim_id equals record_id. derived_generation_id must satisfy the future
Stage2G-B contract before materialization.

## 11. Machine-readable authority

The paired JSON profile is normative together with this document:

~~~text
stage2g_a_derived_identity_and_retrieval_serialization_profile_v1.json
~~~

JSON serialization:

- UTF-8 without BOM;
- ensure_ascii false;
- two-space indentation;
- all object keys lexicographically sorted at every depth;
- LF final newline;
- no trailing spaces.

Any Markdown/JSON conflict fails closed.

## 12. Conformance

The paired TSV contains PASS and fail-closed vectors for node encoding, all five
relations, duplicate edges, direction/domain checks, full hashes, visible
tokens, embedded newline handling, and missing retrieval fields.

All PASS hashes and IDs must replay exactly. All failure vectors must fail before
an ID is accepted.

~~~text
MATERIALIZATION = NOT_PERFORMED
STAGE2G_B = NOT_AUTHORIZED
~~~
