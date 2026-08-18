# LightRAG Stage C2-B Exact-Source and Excerpt Verification Batch v1 Plan: Source Representation, Extraction, and Preflight Boundary Correction

## 1. Correction identity, scope, and hard stop

```text
record_id=LightRAG_stage_C2_B_exact_source_and_excerpt_verification_batch_v1_plan_source_representation_extraction_and_preflight_boundary_correction
record_type=PROVENANCE_AND_SEMANTIC_BOUNDARY_CORRECTION_OVERLAY
record_status=COMPLETE_FOR_INDEPENDENT_REVIEW
created_time=2026-07-24T14:52:56+0800
effective_timezone=Asia/Singapore
base_plan_modified=false
execution_plan_only=true
C2_B_executed=false
network_accessed=false
candidate_page_accessed=false
source_or_excerpt_artifact_created=false
```

This correction overlay closes only four prospective execution boundaries:

1. HTTP source-representation identity;
2. deterministic derivation of text from HTML or PDF source bytes;
3. the parent-child hash relation from source representation through derived text to excerpt;
4. the ordering and persistence boundary between landing-page preflight and claim-bearing source-body access.

It does not authorize C2-B execution and does not replace or modify the base plan. Where the base plan is silent or ambiguous on these four boundaries, this correction is the effective interpretation. All other provisions of the base plan remain unchanged.

Hard stop: this record contains no fetched representation, source body, extracted text, excerpt, support decision, admission, or sealing action.

## 2. Frozen input gate

The following files were read only and recomputed before this output was created:

| Frozen input | Raw SHA-256 | Additional gate | Result |
|---|---|---|---|
| C2-B exact-source/excerpt verification batch v1 plan | `0ae74cabd0e188b7cb434739da0cf5d85cf9296ade884fb9fdc55161832d9e24` | normalized-self SHA-256=`9ab4539b41436e4816c0ab063dc7e105c01a33ecf167dff2356aa80ff422f6b9` | PASS |
| C2-A discovery and registration manifest | `bc938ace473e1d2f9e92bad1451be2a7757df4a7d50b81a435ed9125828dcb4c` | none | PASS |
| C2-A candidate-version and gap-binding correction | `f514c8de829825131cffbfe21416a897b52cd95989d2080d499932bf46240cb4` | none | PASS |

```text
frozen_input_gate=PASS
output_path_absent_at_gate=true
failed_stop_triggered=false
```

If any frozen hash is later shown not to match the file identified here, this overlay is invalid and C2-B remains unauthorized.

## 3. HTTP source-representation identity contract

The prospective request and response contract is:

```text
request_accept_encoding=identity
allowed_content_encoding=absent_or_identity
non_identity_content_encoding_result=PENDING
automatic_content_decoding_allowed=false
text_transcoding_before_source_freeze_allowed=false
```

`source_body_representation` means the exact HTTP entity bytes after HTTP transfer framing has been removed and before any content-coding decoding or text re-encoding. HTTP/1.1 chunk framing, HTTP/2 frames, HTTP/3 frames, transport headers, and transport trailers are not part of the source bytes and must not be saved as source content.

The execution client must disable automatic gzip, Brotli, deflate, or other content decoding. It must send `Accept-Encoding: identity`. A response is eligible for source freezing only when `Content-Encoding` is absent or explicitly `identity`. If the client cannot prove that automatic decompression is disabled, or if a non-identity content encoding is returned, the candidate result is `PENDING`; no reconstructed or recompressed substitute is permitted.

For every landing-preflight or source-body representation, the future execution record must preserve:

- HTTP status;
- requested URL and final URL;
- ordered redirect chain, including each status and target;
- `Content-Type` and all observed charset declarations;
- `Content-Length`, when present;
- `ETag`, when present;
- `Last-Modified`, when present;
- observed `Content-Encoding`;
- raw entity-byte length; and
- raw SHA-256 of the representation.

When `Content-Length` is present and applies to the identity entity representation, its value must agree with the received entity-byte length. A mismatch is `PENDING`. Redirects must remain within the candidate's frozen official-carrier boundary; an out-of-bound redirect is `PENDING`.

No browser cache, HTTP cache, cookie store, service worker, rendered DOM, or environment proxy may define or silently transform the representation.

## 4. Landing preflight and source-body access order

The following identities are distinct:

```text
landing_preflight_representation=TRANSIENT_OFFICIAL_LANDING_ENTITY_BYTES
source_body_representation=FROZEN_OFFICIAL_CLAIM_BODY_ENTITY_BYTES
claim_text_used_in_preflight=false
source_body_persisted_before_rights_gate=false
```

In a separately authorized future execution, exactly one official landing preflight may occur before the rights gate. The preflight parser may inspect only this whitelist:

- title;
- formal identifier;
- version or version banner;
- published date or version date;
- license or rights metadata;
- correction, retraction, expression-of-concern, or supersession links; and
- selected official carrier URL and carrier type.

The preflight must not search, extract, interpret, log, or use claim-bearing text. It must compute and record `landing_preflight_raw_sha256` independently of any later `source_raw_sha256`.

The mandatory sequence is:

1. resolve the frozen official landing URL under the plan's carrier policy;
2. obtain at most one transient landing representation under the HTTP identity contract;
3. compute its raw hash and parse only the whitelist;
4. decide the non-HUMAN machine rights/integrity gate without mapping a HUMAN-ONLY rights enum;
5. if the gate fails or remains unresolved, discard all transient body bytes and set the candidate to `PENDING`;
6. only after the gate passes may the frozen official source-body representation be acquired or persisted;
7. only after the source body is atomically frozen may an independently reviewed extractor operate.

### 4.1 Landing URL differs from source-body URL

The landing and source representations are separate acquisitions with separate hashes. The source-body URL must not be requested until the rights/integrity gate passes.

### 4.2 Landing URL is also the full-text HTML URL

One request may yield the representation used for whitelist-only landing preflight. The full representation may exist only in a bounded volatile buffer during that gate:

```text
same_url_single_fetch_allowed=true
preflight_buffer_persistent_storage_allowed=false
preflight_claim_body_parser_access_allowed=false
```

If the rights/integrity gate passes, the exact same buffered entity bytes may be atomically persisted as the source representation without a second network fetch. The execution record must prove:

```text
landing_preflight_raw_sha256=source_raw_sha256
landing_preflight_entity_byte_length=source_entity_byte_length
```

If the rights gate fails, the buffer must be discarded and no source body may be persisted. If the environment cannot guarantee bounded volatile buffering without disk spill, browser cache, library cache, or swap-controlled persistence evidence, the candidate is `PENDING`. A second fetch may not be silently substituted for the buffered representation because it could produce a different entity.

## 5. Extractor identity and manifest contract

Before any extraction in future authorized execution, the extractor and its complete deterministic configuration must have passed an independent review and then be frozen. At minimum the execution record must contain:

```text
extractor_id
extractor_version
extractor_arguments
extractor_binary_or_module_sha256
source_raw_sha256
extractor_manifest_sha256
derived_text_raw_sha256
```

The canonical extractor manifest binds the extractor identity, exact executable or module hash, arguments, parser and dependency versions, charset decision rules, input source hash, exclusion rules, separator rules, whitespace rules, reading-order mode, and output encoding. Its canonical UTF-8 bytes are hashed as `extractor_manifest_sha256`.

An extractor that has not passed independent review, an extractor whose binary/module hash differs, an unrecorded argument or dependency change, or a need to switch tools yields `PENDING`. No fallback extractor, OCR fallback, browser-render fallback, or manual repair is permitted.

This correction does not select, run, test, or approve an extractor.

## 6. Deterministic HTML-to-text derivation

HTML derivation is permitted only from the frozen `source_raw_sha256` representation and only under a reviewed manifest that fixes all of the following:

### 6.1 Charset

- The accepted output encoding is UTF-8.
- Accepted input labels are restricted to an explicitly reviewed set; at minimum, `utf-8` and `utf8` normalize to UTF-8.
- BOM, HTTP `charset`, and the first applicable in-document charset declaration must be absent or mutually consistent.
- At least one unambiguous charset indication must be present.
- Missing, conflicting, unsupported, malformed, or non-uniquely decodable charset evidence yields `PENDING`.
- Invalid byte sequences may not be replaced silently.

### 6.2 Parser and entity decoding

- The exact HTML parser implementation, version, module/binary SHA-256, and mode are frozen.
- Named and numeric HTML entities are decoded using the frozen parser's specified HTML standard behavior.
- Text nodes are emitted in deterministic document order.
- JavaScript is not executed and a rendered-browser DOM is prohibited.

### 6.3 Exclusion and visibility rules

The frozen rules exclude `script`, `style`, `noscript`, `template`, `svg`, and `canvas` content, plus nodes carrying an explicit `hidden` attribute, `aria-hidden="true"`, or an exactly parsed inline declaration of `display:none`, `visibility:hidden`, or `content-visibility:hidden`.

External stylesheets must not be fetched or applied. If deciding whether claim text is visible depends on external CSS, runtime layout, shadow DOM, or script execution and no unique static derivation is possible, the candidate is `PENDING`.

### 6.4 Separators and whitespace

The reviewed manifest must freeze exact rules. The required baseline is:

- CRLF and CR become LF;
- `<br>` emits LF;
- block boundaries emit LF;
- table cells are separated by TAB and table rows by LF;
- HTML ASCII-whitespace runs within a text segment collapse to one SPACE;
- spaces adjacent to emitted separators are trimmed;
- repeated block separators collapse to one LF, except any separately specified page marker;
- output is UTF-8 with no Unicode normalization or editorial correction unless that behavior was independently reviewed and explicitly frozen before execution.

Any ambiguity or parser-dependent drift that prevents byte-for-byte reproduction yields `PENDING`.

## 7. Deterministic PDF-to-text derivation

PDF derivation is restricted to the native text layer:

```text
OCR_allowed=false
native_text_layer_required=true
tool_switch_allowed=false
```

The reviewed manifest must freeze the exact extractor binary/module SHA-256, version, arguments, dependency versions, page traversal, reading-order mode, line-separator behavior, and output encoding. Pages are processed in ascending page order. Output uses UTF-8 and LF, with a fixed page separator of FORM FEED (`U+000C`) followed by LF; the separator remains part of the derived-text bytes and therefore of all downstream offsets.

If the native text layer is absent, materially garbled, incomplete, non-deterministic, or has unstable reading order; if tables or captions cannot be represented deterministically; or if another tool, OCR, manual transcription, or layout repair would be needed, the candidate is `PENDING`.

## 8. Excerpt parent-child identity

Each excerpt must be one exact, continuous substring of the frozen UTF-8 derived-text bytes. The identity record is:

```text
derived_text_raw_sha256
start_byte_offset
end_byte_offset
excerpt_text_raw_sha256
```

Offsets are zero-based and half-open: `[start_byte_offset,end_byte_offset)`. Re-slicing the derived-text byte array at those offsets must reproduce the excerpt bytes exactly and therefore reproduce `excerpt_text_raw_sha256`.

No manual alteration of spaces, line breaks, hyphenation, punctuation, character forms, or table layout is allowed. A Chinese explanation, translation, annotation, or paraphrase may be stored only as non-identity commentary and is not excerpt content. A table, table cell, figure caption, or other structured carrier may be an excerpt only if it exists in the same frozen derived-text view; otherwise the claim remains `PENDING`.

The effective lineage is:

```text
(source_raw_sha256 + extractor_manifest_sha256)
-> derived_text_raw_sha256
-> [start_byte_offset,end_byte_offset)
-> excerpt_text_raw_sha256
```

The base plan's maximum of two excerpts per candidate remains unchanged. Two excerpts do not permit splicing non-contiguous text into one excerpt.

## 9. NOT_SUPPORTED read-coverage contract

```text
read_coverage_manifest_required=true
incomplete_read_result=PENDING
search_terms_are_evidence=false
```

A `NOT_SUPPORTED` result requires a canonical read-coverage manifest bound to the candidate, effective version, `source_raw_sha256`, `extractor_manifest_sha256`, and `derived_text_raw_sha256`. It must record:

- total derived-text byte length;
- examined section or page ranges;
- sorted, non-overlapping half-open byte intervals examined in the derived text;
- any unexamined intervals;
- navigation search terms, if used;
- an explicit `complete_read_assertion`;
- the scope of the claim family for which absence was assessed; and
- `coverage_manifest_sha256`.

Search terms may navigate the frozen derived text but cannot establish absence or constitute evidence. `NOT_SUPPORTED` is available only when the reviewed coverage rule shows complete reading of all text relevant to the frozen claim family, the examined intervals and section/page ledger are internally consistent, no material relevant interval is unexamined, and `complete_read_assertion=true`. Anything less is `PENDING`.

## 10. Rights-blocked candidates and HUMAN-ONLY boundary

```text
rights_mapping_blocked_candidates=C2A_CAND_0002,C2A_CAND_0005,C2A_CAND_0009,C2A_CAND_0010
rights_mapping_performed_by_this_correction=false
HUMAN_ONLY_rights_enum_filled=false
```

This correction does not resolve license mappings for those candidates. Metadata observed in a future preflight may be hashed and presented for human review, but it cannot be converted by the machine package into `rights_enum_confirmation`.

The following remain `HUMAN-ONLY` and unfilled:

```text
researcher_verifier_id=UNKNOWN_NOT_RECORDED
evidence_role_decision=UNKNOWN_NOT_RECORDED
rights_enum_confirmation=UNKNOWN_NOT_RECORDED
admission_authority_id=UNKNOWN_NOT_RECORDED
source_custodian_id=UNKNOWN_NOT_RECORDED
final_core_eligibility=UNKNOWN_NOT_RECORDED
```

## 11. Frozen substantive controls unchanged

```text
frozen_candidate_set=C2A_CAND_0001,C2A_CAND_0002,C2A_CAND_0004,C2A_CAND_0005,C2A_CAND_0007,C2A_CAND_0008,C2A_CAND_0009,C2A_CAND_0010
frozen_candidate_count=8
effective_T07_coverage=0
T07_shortfall_status=UNRESOLVED_NOT_TO_BE_INFERRED
CAND_0007_version_gate=UNCHANGED_FROM_BASE_PLAN
support_enum=UNCHANGED_FROM_BASE_PLAN
maximum_excerpts_per_candidate=2
automatic_admission=false
automatic_sealing=false
```

For C2A_CAND_0007, the official version banner must still be rechecked exactly as required by the base plan. `PASS_AS_EARLY_ACCESS` remains possible only if the frozen condition remains true; a transition to a final edited version stops that candidate and requires the prospective version-transition correction before source-byte replacement.

This overlay neither adds a PASS type nor weakens any `SUPPORTED`, `PARTIAL`, `NOT_SUPPORTED`, or `PENDING` rule in the base plan.

## 12. Prospective output and hash bindings

In a separately authorized future C2-B execution, each candidate package must distinguish and bind, as applicable:

1. canonical landing-preflight metadata record and `landing_preflight_raw_sha256`;
2. HTTP representation metadata and redirect-chain hash;
3. frozen `source_raw_sha256`;
4. canonical extractor manifest and `extractor_manifest_sha256`;
5. frozen `derived_text_raw_sha256`;
6. zero, one, or two exact excerpt records and their `excerpt_text_raw_sha256` values;
7. read-coverage manifest and `coverage_manifest_sha256` when `NOT_SUPPORTED` is asserted; and
8. the verification-package parent hash specified by the base plan.

No hash may substitute for another layer. In particular, a landing-preflight hash is not a source-body hash unless the same-URL single-buffer equality proof in Section 4.2 is recorded.

## 13. Fail-closed and pending conditions

In addition to the base plan's stop rules, the candidate is `PENDING` if any of the following occurs:

- non-identity content encoding is returned;
- automatic decompression cannot be disabled or proven disabled;
- redirect, content length, or representation identity is inconsistent;
- preflight cannot be isolated from claim-body use;
- rights-gate failure would leave source-body bytes persisted;
- same-URL preflight cannot remain transient without spill or cache;
- charset is missing, conflicting, unsupported, malformed, or ambiguous;
- extractor identity, hash, arguments, dependencies, or review status are not frozen;
- deterministic HTML or PDF text cannot be reproduced;
- OCR, a rendered DOM, another extractor, or manual text repair is required;
- excerpt re-slicing fails byte equality;
- a table or caption does not exist in the frozen derived-text view; or
- a `NOT_SUPPORTED` reading is incomplete or lacks a valid coverage manifest.

No failed candidate may be replaced with a new candidate and no control may be relaxed to preserve batch count.

## 14. State unchanged and prohibited actions

```text
C2_B_execution_authorized=false
C2_B_executed=false
network_accessed=false
candidate_page_accessed=false
PDF_or_HTML_body_accessed=false
extractor_executed=false
extractor_capability_test_executed=false
source_file_created=false
derived_text_file_created=false
excerpt_file_created=false
verification_file_created=false
source_registry_modified=false
KB_or_triples_or_paths_or_questions_modified=false
admission_created=false
sealing_created=false
model_or_API_called=false
secret_read=false
```

Prohibited actions remain: network access; candidate-page access; downloading, reading, saving, caching, or parsing source bodies; executing or testing an extractor; creating source, derived-text, excerpt, or verification artifacts; performing C2-B; changing registry, KB, triples, paths, questions, or tags; admission; sealing; model or API calls; and reading or disclosing `.env`, keys, tokens, base URLs, cookies, credentials, or other secrets.

## 15. File changes

```text
created_file_count=1
modified_existing_file_count=0
deleted_file_count=0
```

Created:

`results_v3/min_exec_v1/min_exec_v1_stage_C2_B_exact_source_and_excerpt_verification_batch_v1_plan_source_representation_extraction_and_preflight_boundary_correction.md`

No other file was created, modified, or deleted by this stage.

## 16. Identity and readiness

```text
correction_payload_status=FROZEN
correction_normalized_self_sha256=0ab8064b08102cc3408abff448fb63269cf8fdf9ed5a14cb0fb385ebb18c884b
readiness=ready_for_independent_LightRAG_stage_C2_B_plan_source_representation_extraction_and_preflight_boundary_correction_review_only
```

The normalized-self SHA-256 is computed over this file's raw bytes with the 64 hexadecimal characters in `correction_normalized_self_sha256` replaced by 64 ASCII zeroes.
