# Formal LightRAG KB Minimal Builder Implementation Contract v1

## 1. Status and authority

```text
CURRENT_STAGE = FORMAL_LIGHTRAG_KB_MINIMAL_BUILDER_IMPLEMENTATION_CONTRACT_FREEZE_ONLY
PACKAGE_SCHEMA_VERSION = formal_lightrag_kb_l1_v1
BACKEND_LEVEL = L1_OFFLINE_DETERMINISTIC_VERSIONED
CONTRACT_COMPLETE = YES
```

This document freezes representation-layer implementation details only. It does not alter Stage2F authority, Stage2G semantic mappings, the graph ontology, retrieval architecture, or evidence meaning. It does not authorize or perform a build.

At the package implementation layer, the later Stage2G-B0 compact-JSONL requirement takes precedence over the Stage2G-A generic two-space JSON rule. Stage2G-A formal-ID and semantic-field mappings remain authoritative.

## 2. Frozen input identities

### 2.1 Authority data inputs

The generation descriptor must identify these inputs by the following stable logical identifiers and raw SHA-256 values. Paths are not part of generation identity.

| Authority artifact identifier | Raw SHA-256 |
|---|---|
| `stage2f_d_successor_locator_association_map_v2` | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` |
| `stage2f_d_successor_pre_admission_candidate_ledger_v2` | `675d0bf4a118966367e1b3b605e3b9bbe0c308fc4c62c4ea3ab39d731b93bdeb` |
| `stage2f_e0_source_bibliographic_metadata_ledger_v1` | `39aeccab3b1e633936567f300cba40513fb36a0423b1a76d4af49db32fe42568` |
| `stage2f_e_formal_admission_manifest_v1` | `5bb4f1337f2b173b31902a5cf02f83cd7a51bcde43c7a4e8d48cbce082ea5b52` |
| `stage2f_e_formal_claim_registry_v1` | `b2a51828bf098bc3b6f510899c9ccbe193a43fcecd78768506b984d4888241dd` |
| `stage2f_e_formal_evidence_support_registry_v1` | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` |
| `stage2f_e_formal_source_registry_v1` | `f037c3356d02c27a5262b461e164b33b51b41e38755e2e9e828c5474761d37e4` |
| `stage2f_e_per_claim_atomic_admission_transaction_ledger_v1` | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` |

The exact authority-input array order is ascending lexicographic order of `authority_artifact_id` by unsigned UTF-8 bytes, which is the order shown above.

### 2.2 Design and handoff identities

| Frozen material | Raw SHA-256 |
|---|---|
| Stage2G-A authority schema and mapping | `2e086a2cc8e5c4c1bd27e73d7da880069e036cbade5cd36a72d55f9f532a29b1` |
| Stage2G-A formal-to-derived mapping v2 | `3d4760a32f0c108219a4ef33a90a4ae967039547fa3abe33844ad32f543aab5a` |
| Stage2G-A retrieval policy | `7a096f98542d6a4db8e852b68fbbb1fdf11476e5f95f09410e260645d7ae851d` |
| Stage2G-A acceptance invariants v2 | `82cd230e46eea6dec7cc7321f04db974843f9c9fa43f11b060a89e7c0a787243` |
| Stage2G-A serialization profile | `90575b007d34e021015bf36804b174be5adee655154c262853ab804d1081ee5b` |
| Stage2G-B0 design | `f84e9f14bfd2e4054a99cb5c928f2a3394aeebb58d2d7d8cd8526b890206e02a` |
| Stage2G-B0 independent review | `8fef7e37e3aa030a736b0638a9c5182ee6827b48b33f72a36084506b9fddd3e9` |
| KB input reconciliation | `347f28ce3ac9c968a3d0e8edc53f13bcf288c4b6ce1bd1c2183de04b444c9416` |
| Previous stopped build report | `a2282117f9306a31ae95bac7a675e5d47a7389ab52277564334e8eec076241e5` |

## 3. Universal closed-world schema rules

These rules apply to all eight JSONL files.

```text
SCHEMA_MODEL = CLOSED_WORLD
OPTIONAL_KEYS = NONE
ALLOWED_NULL_KEYS = NONE
UNKNOWN_KEYS = FORBIDDEN
JSON_FLOATS = FORBIDDEN
JSON_BOOLEANS = FORBIDDEN
```

- Every listed key is required exactly once. A missing or extra key fails closed.
- Every upstream TSV value is emitted as a JSON string with its exact Unicode scalar sequence preserved: no trimming, case conversion, Unicode normalization, numeric parsing, or paraphrase.
- Only explicitly identified count fields are JSON integers. Integers are base-10, non-negative, and emitted without leading zeros.
- JSON `null` is forbidden everywhere. Missing authority values are not converted to null.
- Empty lists are forbidden because no schema contains a list.
- Empty objects are forbidden except for the exact graph `properties` cases stated in section 10.
- An empty string is allowed only for these verbatim locator/display fields when the authoritative TSV cell itself is present and empty: `doi_display`, `printed_page_label`, `section`, `table_or_figure`, `result_anchor`, `pdf_artifact_reference`, and `locator_note`. It is forbidden for every other field. The current frozen population must not be changed merely to create or remove empties.
- All keys not expressly listed in the applicable record schema are forbidden. This includes `timestamp`, `created_at`, `updated_at`, `hostname`, `absolute_path`, `run_id`, `build_id`, `build_name`, `build_A`, `build_B`, random UUIDs, embeddings, vector values, retrieval scores, model/provider text, questions, Gold, answers, structured reasoning paths, inferred relations, and generated summaries.
- A path-bearing allowed field may contain only its exact frozen project-relative authority value. An absolute path or a rewritten runtime path fails closed.

For tables below, “required keys” is exhaustive, not illustrative. Key order in source objects is immaterial before serialization because recursive lexicographic ordering is mandatory.

## 4. `sources.jsonl`

| Contract item | Frozen value |
|---|---|
| Required keys | `formal_source_id`, `source_candidate_key`, `source_identity_basis`, `source_full_fingerprint_sha256`, `source_visible_token`, `canonical_identity`, `dataset_family`, `independence_cluster`, `count_eligibility`, `admission_status`, `exact_title_display`, `ordered_authors_display`, `publication_year`, `venue_display`, `doi_display`, `source_artifact_sha256` |
| Optional keys | None |
| Allowed null keys | None |
| Empty-string policy | Only `doi_display` may preserve an authoritative empty string; all others forbidden empty |
| Empty-list/object policy | Forbidden |
| Forbidden keys | Every key outside the required-key set; universal forbidden-field list applies |
| Primary identity key | `formal_source_id` |
| Exact sort key | UTF-8 bytes of `formal_source_id`, ascending |
| Expected rows | 18 |

All fields are JSON strings. Registry fields are copied from the exact formal source row. Display fields and `source_artifact_sha256` come from the exactly joined E0 bibliographic row; `source_artifact_sha256` is `local_fulltext_sha256` renamed and must agree with every admitted evidence row for the source.

## 5. `claims.jsonl`

| Contract item | Frozen value |
|---|---|
| Required keys | `formal_claim_id`, `formal_source_id`, `successor_candidate_key`, `source_candidate_key`, `pre_admission_candidate_fingerprint_sha256`, `claim_full_fingerprint_sha256`, `claim_visible_token`, `dataset_family`, `independence_cluster`, `count_eligibility`, `admission_status`, `factor_identity`, `outcome_identity`, `polarity_or_result_class`, `support_statement_type`, `inferential_status`, `inferential_null_claim_allowed`, `result_locator_fingerprint`, `method_locator_fingerprint`, `experimental_unit_structure`, `causal_confounding_boundary`, `critical_conditions`, `allowed_conclusion`, `forbidden_extrapolation`, `dataset_family_id`, `counting_eligibility`, `retrieval_eligibility` |
| Optional keys | None |
| Allowed null keys | None |
| Empty-string policy | Forbidden for all keys |
| Empty-list/object policy | Forbidden |
| Forbidden keys | Every key outside the required-key set; universal forbidden-field list applies |
| Primary identity key | `formal_claim_id` |
| Exact sort key | UTF-8 bytes of `formal_claim_id`, ascending |
| Expected rows | 104 |

All fields are JSON strings. Formal registry values are copied verbatim. Semantic and boundary values come from the unique Stage2F-D successor row. `result_locator_fingerprint` and `method_locator_fingerprint` are exact renamings of `result_locator` and `method_locator`. `counting_eligibility` is the exact `independence_count_eligibility`. `retrieval_eligibility` is the frozen literal `ELIGIBLE_WITH_BOUNDARY`. Formal and semantic family, cluster, and counting values must agree.

## 6. `evidence_supports.jsonl`

| Contract item | Frozen value |
|---|---|
| Required keys | `formal_evidence_id`, `formal_claim_id`, `formal_source_id`, `prospective_identity_local_key`, `exact_frozen_upstream_locator_association_key`, `claim_key`, `support_role`, `locator_fingerprint_sha256`, `locator_type`, `source_artifact_sha256`, `evidence_full_fingerprint_sha256`, `evidence_visible_token`, `admission_status`, `pdf_artifact_reference`, `pdf_sha256`, `pdf_page_1based`, `printed_page_label`, `section`, `table_or_figure`, `result_anchor`, `source_evidence_text_status`, `locator_status`, `locator_note` |
| Optional keys | None |
| Allowed null keys | None |
| Empty-string policy | Authoritative empty allowed only for `pdf_artifact_reference`, `printed_page_label`, `section`, `table_or_figure`, `result_anchor`, `locator_note`; all others forbidden empty |
| Empty-list/object policy | Forbidden |
| Forbidden keys | Every key outside the required-key set; universal forbidden-field list applies |
| Primary identity key | `formal_evidence_id` |
| Exact sort key | UTF-8 bytes of `formal_evidence_id`, ascending |
| Expected rows | 208 |

All fields are JSON strings, including `pdf_page_1based`; no numeric parsing of an authority cell is performed. The formal evidence row joins exactly one locator row using `exact_frozen_upstream_locator_association_key`. `locator_fingerprint_sha256`, `support_role`, and source/claim bindings must agree with that row. `pdf_sha256` must equal `source_artifact_sha256`.

## 7. `transactions.jsonl`

| Contract item | Frozen value |
|---|---|
| Required keys | `transaction_id`, `claim_key`, `formal_claim_id`, `formal_source_id`, `direct_result_formal_evidence_id`, `method_boundary_formal_evidence_id`, `evidence_count`, `transaction_status` |
| Optional keys | None |
| Allowed null keys | None |
| Empty-string policy | Forbidden for all keys |
| Empty-list/object policy | Forbidden |
| Forbidden keys | Every key outside the required-key set; universal forbidden-field list applies |
| Primary identity key | `transaction_id` |
| Exact sort key | UTF-8 bytes of `formal_claim_id`, ascending |
| Expected rows | 104 |

All fields except `evidence_count` are JSON strings copied verbatim. `evidence_count` is the JSON integer parsed from the authority decimal and must equal `2`. `transaction_status` must equal `COMPLETE_ADMITTED`. The two role-specific evidence IDs are selected by their frozen transaction columns, never row order.

## 8. `retrieval_records.jsonl`

| Contract item | Frozen value |
|---|---|
| Required keys | `record_id`, `formal_claim_id`, `formal_source_id`, `transaction_id`, `direct_result_formal_evidence_id`, `method_boundary_formal_evidence_id`, `direct_result_exact_upstream_locator_key`, `method_boundary_exact_upstream_locator_key`, `source_artifact_sha256`, `successor_candidate_key`, `factor_identity`, `outcome_identity`, `polarity_or_result_class`, `dataset_family_id`, `independence_cluster`, `support_statement_type`, `experimental_unit_structure`, `causal_confounding_boundary`, `critical_conditions`, `allowed_conclusion`, `forbidden_extrapolation`, `inferential_status`, `inferential_null_claim_allowed`, `retrieval_eligibility`, `counting_eligibility`, `admission_status`, `derived_generation_id`, `derived_schema_version`, `retrieval_serialization_profile_version`, `retrieval_text`, `canonical_retrieval_payload_utf8_hex`, `retrieval_full_fingerprint_sha256`, `retrieval_visible_token` |
| Optional keys | None |
| Allowed null keys | None |
| Empty-string policy | Forbidden for all keys |
| Empty-list/object policy | Forbidden |
| Forbidden keys | Every key outside the required-key set; universal forbidden-field list applies |
| Primary identity key | `formal_claim_id`; `record_id` must be identical |
| Exact sort key | UTF-8 bytes of `formal_claim_id`, ascending |
| Expected rows | 104 |

All fields are JSON strings. Frozen literals are:

```text
derived_generation_id = formal_lightrag_kb_l1_generation_v1
derived_schema_version = stage2g_a_formal_derived_schema_v1
retrieval_serialization_profile_version = stage2g_a_retrieval_serialization_profile_v1
retrieval_eligibility = ELIGIBLE_WITH_BOUNDARY
```

`derived_generation_id` is a stable, non-run-specific generation-series identifier. It is not `generation_sha256`, does not depend on Build A/B, and avoids a file-hash cycle.

### 8.1 Exact retrieval text

The common frame is the UTF-8 byte sequence:

```text
field_name|1|utf8_byte_length|value\n
```

`utf8_byte_length` is base-10 with no leading zero except the single digit `0`. The length counts only `value` bytes. No extra delimiter, indentation, or trailing space is permitted. A present authoritative empty allowed by section 3 is framed with presence `1` and length `0`.

`retrieval_text` is the concatenation of these exact outer frames in this order:

1. `[FORMAL_CLAIM_ID]` = `formal_claim_id`
2. `[SOURCE]` = nested source-display frames
3. `[FACTOR]` = `factor_identity`
4. `[OUTCOME]` = `outcome_identity`
5. `[RESULT_CLASS]` = `polarity_or_result_class`
6. `[ALLOWED_CONCLUSION]` = `allowed_conclusion`
7. `[CRITICAL_CONDITIONS]` = `critical_conditions`
8. `[CAUSAL_CONFOUNDING_BOUNDARY]` = `causal_confounding_boundary`
9. `[FORBIDDEN_EXTRAPOLATION]` = `forbidden_extrapolation`
10. `[DIRECT_RESULT_LOCATOR]` = nested locator frames for the exact `DIRECT_RESULT` evidence
11. `[METHOD_BOUNDARY_LOCATOR]` = nested locator frames for the exact `METHOD_BOUNDARY` evidence
12. `[INFERENTIAL_STATUS]` = `inferential_status`
13. `[RETRIEVAL_ELIGIBILITY]` = `retrieval_eligibility`
14. `[COUNTING_ELIGIBILITY]` = `counting_eligibility`

Nested source-display frames, whose complete bytes become the outer `[SOURCE]` value, are ordered: `exact_title_display`, `ordered_authors_display`, `publication_year`, `venue_display`, `doi_display`.

Each nested locator value is ordered: `locator_type`, `pdf_page_1based`, `printed_page_label`, `section`, `table_or_figure`, `result_anchor`.

### 8.2 Retrieval fingerprint

The canonical retrieval payload is the concatenation of common frames using the exact field names and order below. `profile_version` takes the `retrieval_serialization_profile_version` value; `entity_type` is the literal `DERIVED_RETRIEVAL_RECORD`.

```text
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
```

`canonical_retrieval_payload_utf8_hex` is lowercase hexadecimal of the exact payload bytes. `retrieval_full_fingerprint_sha256` is lowercase SHA-256 of those bytes. `retrieval_visible_token` is the uppercase first 24 hexadecimal characters of the full fingerprint. Full-hash collision, visible-token collision for distinct hashes, or duplicate claim record fails closed.

## 9. `evidence_sidecar.jsonl`

| Contract item | Frozen value |
|---|---|
| Required top-level keys | `formal_claim_id`, `formal_source_id`, `transaction_id`, `source_candidate_key`, `successor_candidate_key`, `source_artifact_sha256`, `source_display`, `factor_identity`, `outcome_identity`, `polarity_or_result_class`, `support_statement_type`, `experimental_unit_structure`, `causal_confounding_boundary`, `critical_conditions`, `allowed_conclusion`, `forbidden_extrapolation`, `inferential_status`, `inferential_null_claim_allowed`, `retrieval_eligibility`, `dataset_family_id`, `independence_cluster`, `counting_eligibility`, `admission_status`, `direct_result`, `method_boundary` |
| Optional keys | None, including within nested objects |
| Allowed null keys | None |
| Empty-string policy | Only nested display/locator keys permitted by section 3 may preserve authoritative empty strings |
| Empty-list/object policy | Forbidden |
| Forbidden keys | Every key outside the exact top-level and nested schemas; universal forbidden-field list applies |
| Primary identity key | `formal_claim_id` |
| Exact sort key | UTF-8 bytes of `formal_claim_id`, ascending |
| Expected rows | 104 |

All scalar fields are JSON strings. `source_display` is an object with exactly: `exact_title_display`, `ordered_authors_display`, `publication_year`, `venue_display`, `doi_display`.

`direct_result` and `method_boundary` are objects with exactly:

```text
formal_evidence_id
formal_claim_id
formal_source_id
prospective_identity_local_key
claim_key
support_role
exact_upstream_locator_key
locator_fingerprint_sha256
source_artifact_sha256
evidence_full_fingerprint_sha256
evidence_visible_token
admission_status
locator
```

The `support_role` literals must respectively be `DIRECT_RESULT` and `METHOD_BOUNDARY`. Each `locator` object has exactly:

```text
locator_type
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
```

Each role object is selected by `support_role`, not position. Its claim/source foreign keys must equal the sidecar's top-level IDs, and its `claim_key` must equal the top-level `successor_candidate_key`. Top-level and nested source-artifact hashes must agree. This record is the complete claim-keyed evidence resolver and may not depend on questions, Gold, model answers, or structured paths.

## 10. `graph_nodes.jsonl`

| Contract item | Frozen value |
|---|---|
| Required top-level keys | `node_type`, `node_key`, `properties` |
| Optional keys | None, including within nested objects |
| Allowed null keys | None |
| Empty-string policy | Only property keys permitted by section 3 may preserve authoritative empty strings; node keys never empty |
| Empty-list/object policy | `properties = {}` is required only for `DATASET_FAMILY`; all other empty objects and every empty list forbidden |
| Forbidden keys | Every key outside the exact type-specific envelope; flat `node_id` is forbidden in this B0 structured package |
| Primary identity key | Pair of `node_type` and canonical `node_key` bytes |
| Exact sort key | Tuple `(UTF-8(node_type), canonical_compact_JSON_UTF8(node_key))`, ascending unsigned bytes |
| Expected rows | 366 |

The five exact node-type schemas are:

| `node_type` literal | Exact `node_key` object | Exact `properties` object |
|---|---|---|
| `SOURCE` | `formal_source_id` | `source_identity_basis`, `canonical_identity`, `admission_status`, `dataset_family`, `independence_cluster`, `count_eligibility`, `exact_title_display`, `ordered_authors_display`, `publication_year`, `venue_display`, `doi_display` |
| `CLAIM` | `formal_claim_id` | `formal_source_id`, `factor_identity`, `outcome_identity`, `polarity_or_result_class`, `support_statement_type`, `inferential_status`, `inferential_null_claim_allowed`, `experimental_unit_structure`, `causal_confounding_boundary`, `critical_conditions`, `allowed_conclusion`, `forbidden_extrapolation`, `dataset_family_id`, `independence_cluster`, `counting_eligibility`, `retrieval_eligibility`, `admission_status` |
| `EVIDENCE_SUPPORT` | `formal_evidence_id` | `formal_claim_id`, `formal_source_id`, `support_role`, `locator_type`, `pdf_page_1based`, `printed_page_label`, `section`, `table_or_figure`, `result_anchor`, `admission_status` |
| `DATASET_FAMILY` | `dataset_family_id` | exactly `{}` |
| `INDEPENDENCE_CLUSTER` | `independence_cluster` | `counting_eligibility`, `member_claim_count` |

Every `node_key` contains exactly its one listed string key. All property values are strings except `member_claim_count`, which is a JSON integer equal to the number of distinct member formal claims. Expected type counts are `18 SOURCE`, `104 CLAIM`, `208 EVIDENCE_SUPPORT`, `18 DATASET_FAMILY`, and `18 INDEPENDENCE_CLUSTER`.

Canonical compact JSON for a structured object means recursive lexicographic key sorting, UTF-8, `ensure_ascii=false`, and separators `,` and `:` with no whitespace or final LF.

## 11. `graph_edges.jsonl`

| Contract item | Frozen value |
|---|---|
| Required top-level keys | `relation_type`, `source`, `target`, `properties` |
| Optional keys | None, including within nested objects |
| Allowed null keys | None |
| Empty-string policy | Forbidden |
| Empty-list/object policy | `properties = {}` is required for every relation except `SUPPORTS`; all other empty objects and every empty list forbidden |
| Forbidden keys | Every key outside the exact envelope; flat `src_id` and `tgt_id` are forbidden |
| Primary identity key | Triple of `relation_type`, canonical `source` bytes, canonical `target` bytes |
| Exact sort key | Tuple `(UTF-8(relation_type), canonical_compact_JSON_UTF8(source), canonical_compact_JSON_UTF8(target))`, ascending unsigned bytes |
| Expected rows | 728 |

Every structured reference has exactly `node_type` and `node_key`; its `node_key` obeys the matching exact schema in section 10. Relation domains and properties are:

| `relation_type` | Source type | Target type | Exact `properties` | Expected |
|---|---|---|---|---:|
| `ASSERTS` | `SOURCE` | `CLAIM` | `{}` | 104 |
| `SUPPORTS` | `EVIDENCE_SUPPORT` | `CLAIM` | `{"support_role":"<exact DIRECT_RESULT or METHOD_BOUNDARY>"}` | 208 |
| `LOCATED_IN` | `EVIDENCE_SUPPORT` | `SOURCE` | `{}` | 208 |
| `BELONGS_TO_DATASET_FAMILY` | `CLAIM` | `DATASET_FAMILY` | `{}` | 104 |
| `BELONGS_TO_CLUSTER` | `CLAIM` | `INDEPENDENCE_CLUSTER` | `{}` | 104 |

No other relation type is allowed. Direction is exact. Duplicate identity triples fail closed. A relation endpoint must resolve exactly one graph node whose complete structured identity equals the reference.

## 12. Canonical JSONL serialization and ordering

The following contract applies identically to all eight files:

```text
encoding = UTF-8
BOM = NO
newline = LF
records = one JSON object per physical line
recursive object-key order = ascending Unicode code point order
separators = comma and colon with zero surrounding whitespace
ensure_ascii = false
final newline = EXACTLY_ONE_LF_AFTER_EVERY_RECORD_INCLUDING_LAST
blank lines = FORBIDDEN
trailing spaces = FORBIDDEN
Unicode normalization = FORBIDDEN_FOR_AUTHORITY_STRINGS
invalid Unicode scalar = FAILED_CLOSED
```

The serializer must escape quotation mark, reverse solidus, and control characters as JSON requires. For permitted characters with multiple legal JSON escapes, use the standard short escapes `\b`, `\t`, `\n`, `\f`, `\r`; other U+0000 through U+001F characters use lowercase `\u00xx`. Literal U+007F through U+009F are preserved as UTF-8 because `ensure_ascii=false`; malformed input fails closed. No numeric exponent notation occurs.

The exact output-file order is:

1. `sources.jsonl`
2. `claims.jsonl`
3. `evidence_supports.jsonl`
4. `transactions.jsonl`
5. `retrieval_records.jsonl`
6. `evidence_sidecar.jsonl`
7. `graph_nodes.jsonl`
8. `graph_edges.jsonl`

Each file's exact record sort is frozen in sections 4–11. No language-native object/dictionary comparison may replace canonical-byte comparisons for structured graph keys.

## 13. Generation descriptor and hash

### 13.1 Exact descriptor schema

The canonical generation descriptor is a JSON object with exactly these keys:

```text
authority_inputs
builder_contract
data_files
package_schema_version
```

- `package_schema_version` is the literal `formal_lightrag_kb_l1_v1`.
- `authority_inputs` is an array of exactly eight objects, ordered as section 2.1. Each object has exactly `authority_artifact_id` and `sha256`, both strings.
- `builder_contract` is an object with exactly `contract_artifact_id` and `sha256`. The ID literal is `formal_lightrag_kb_minimal_builder_implementation_contract_v1`; the hash is the lowercase raw SHA-256 of this completed Markdown file.
- `data_files` is an array of exactly eight objects in the file order in section 12. Each object has exactly `byte_size`, `file_name`, `record_count`, and `sha256`. Counts and byte sizes are JSON integers; hashes and names are strings.

Arrays are ordered as specified and never re-sorted by a JSON library. No path, timestamp, host, run/build name, manifest identity, validation-report identity, or `generation_sha256` occurs in the descriptor.

### 13.2 Exact descriptor bytes and generation hash

```text
canonical_generation_descriptor_bytes =
UTF8(JSON(descriptor,
  recursive_keys_sorted_lexicographically=true,
  ensure_ascii=false,
  separators=(comma, colon),
  trailing_LF=false))

generation_sha256 =
lowercase_hex(SHA256(canonical_generation_descriptor_bytes))
```

There is no BOM and no final LF in the bytes hashed. The descriptor is not a separate file. This rule is non-circular because data files exclude `generation_sha256`, and the two control artifacts are excluded from the descriptor.

## 14. Deterministic control artifacts

Both control artifacts are reproducibility-required and must be byte-identical between Build A and Build B.

### 14.1 `package_manifest.json`

Exact top-level keys:

```text
generation_descriptor
generation_sha256
```

`generation_descriptor` is the exact object in section 13; `generation_sha256` is its computed lowercase hash. The file is one canonical compact JSON object serialized with the section 12 JSON rules and exactly one final LF. No other key is permitted.

### 14.2 `validation_report.json`

Exact top-level keys:

```text
checks
generation_sha256
package_schema_version
record_counts
validation_status
```

`package_schema_version` and `generation_sha256` are strings. `validation_status` must be the literal `PASS`; a failed temporary build produces no completed generation or validation report.

`record_counts` has exactly these integer keys: `claims`, `evidence_sidecar`, `evidence_supports`, `graph_edges`, `graph_nodes`, `retrieval_records`, `sources`, `transactions`.

`checks` has exactly these string-valued keys, each with literal value `PASS`:

```text
admission_statuses
canonical_serialization
claim_evidence_binding
claim_source_binding
claim_transaction_binding
counting_splits
duplicate_ids
evidence_role_binding
formal_ids_preserved
generation_hash
graph_domains
input_hashes
locator_binding
no_forbidden_fields
no_generated_semantics
no_host_or_run_metadata
orphans
record_counts
retrieval_sidecar_binding
source_artifact_hash_binding
```

The file is one canonical compact JSON object serialized using section 12 rules and exactly one final LF. Timestamp, duration, hostname, absolute path, run/build identity, and diagnostic free text are forbidden. Failure diagnostics remain outside a completed generation.

## 15. Frozen builder validation obligations

A builder conforming to this contract must fail before publishing a generation unless all of the following replay exactly:

```text
FORMAL_SOURCE = 18
FORMAL_CLAIM = 104
FORMAL_EVIDENCE_SUPPORT = 208
ATOMIC_TRANSACTION = 104
DIRECT_RESULT = 104
METHOD_BOUNDARY = 104
RETRIEVAL_RECORDS = 104
EVIDENCE_SIDECAR = 104
GRAPH_NODES = 366
GRAPH_EDGES = 728

CLAIM_TRANSACTION_BINDING = 104/104 EXACT_ONE_TO_ONE
CLAIM_EVIDENCE_BINDING = 104/104 EXACT_ONE_DIRECT_PLUS_ONE_METHOD
LOCATOR_BINDING = 208/208 EXACT
RETRIEVAL_TO_SIDECAR_BINDING = 104/104 EXACT_ONE_TO_ONE
DUPLICATE_IDS = 0
ORPHANS = 0
```

The frozen 63/41 inferential-null, 16/2 cluster-counting, and 96/8 claim-counting splits must replay. No fuzzy join, row-order join, missing-field completion, model generation, semantic rewrite, ontology expansion, or derived causal/action relation is permitted.

## 16. Gate closure and readiness

```text
EIGHT_JSONL_SCHEMAS_EXACTLY_FROZEN = YES
NULL_EMPTY_POLICY_FROZEN = YES
FORBIDDEN_FIELDS_FROZEN = YES

GRAPH_NODE_ENVELOPE_FROZEN = YES
GRAPH_EDGE_ENVELOPE_FROZEN = YES
STRUCTURED_REFERENCE_FROZEN = YES

ALL_FILE_SORT_KEYS_FROZEN = YES
CANONICAL_JSONL_SERIALIZATION_FROZEN = YES

PACKAGE_SCHEMA_VERSION_FROZEN = YES
GENERATION_DESCRIPTOR_FROZEN = YES
GENERATION_SHA256_RULE_FROZEN = YES

PACKAGE_MANIFEST_DETERMINISTIC = YES
VALIDATION_REPORT_DETERMINISTIC = YES
B0_G2_CLOSED = YES
B0_G5_CLOSED = YES

NEW_KNOWLEDGE_SEMANTICS_INTRODUCED = NO
NEW_SEMANTIC_FIELDS_ADDED = NONE
BLOCKERS = NONE
CONTRACT_COMPLETE = YES

NEXT_READINESS = READY_FOR_FORMAL_LIGHTRAG_KB_BUILDER_AND_DUAL_BUILD_EXECUTION
```

This readiness authorizes only a later separately instructed builder and dual-build execution stage. No builder, KB materialization, embedding, LightRAG insertion, retrieval, API call, or experiment was performed here.
