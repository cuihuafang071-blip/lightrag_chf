# LightRAG Stage C2-B Pre-Execution Carrier, Extractor, and Rights Capability Preflight Plan v1

## 1. Stage, scope, and hard stop

```text
stage_id=LightRAG_stage_C2_B_pre_execution_carrier_extractor_and_rights_capability_preflight_plan_v1_only
record_id=DMSV_C2B_PRE_EXECUTION_CAPABILITY_PREFLIGHT_PLAN@v1
record_type=PLAN_ONLY
record_status=COMPLETE_FOR_INDEPENDENT_REVIEW
created_time=2026-07-24T15:07:51+0800
effective_timezone=Asia/Singapore
C2_B_execution_authorized=false
capability_test_execution_authorized=false
synthetic_fixture_creation_authorized=false
network_access_authorized=false
candidate_source_access_authorized=false
```

This plan defines a bounded, synthetic-only preflight that may be executed only after separate authorization. It is designed to determine whether a future C2-B executor can preserve HTTP representation identity, isolate transient landing preflight, publish source bytes atomically without replacement, and derive deterministic text from HTML and native-text PDF inputs.

This stage does not test any capability. It does not access a candidate landing page or source body, select a license outcome, create a fixture, or authorize real C2-B execution.

Hard stop: no result in this document is evidence that an HTTP client, persistence primitive, HTML parser, PDF extractor, carrier, or candidate is executable.

## 2. Frozen input gate

The following inputs were read only and their raw SHA-256 values were recomputed before this file was created:

| Frozen input | Raw SHA-256 | Gate |
|---|---|---|
| C2-B exact-source and excerpt verification batch v1 plan | `0ae74cabd0e188b7cb434739da0cf5d85cf9296ade884fb9fdc55161832d9e24` | PASS |
| source-representation, extraction, and preflight-boundary correction | `46c434ebee86d7615d520d021fd7a5cbd9ac7770f07071320d1db7e4492ec2c4` | PASS |
| C2-A discovery and registration manifest | `bc938ace473e1d2f9e92bad1451be2a7757df4a7d50b81a435ed9125828dcb4c` | PASS |
| C2-A candidate-version and gap-binding correction | `f514c8de829825131cffbfe21416a897b52cd95989d2080d499932bf46240cb4` | PASS |

```text
frozen_input_gate=PASS
output_path_absent_at_gate=true
failed_stop_triggered=false
```

Any later mismatch invalidates this plan. The base plan and correction remain authoritative; this plan adds no scientific, rights, admission, or sealing conclusion.

## 3. Frozen candidate set and unchanged evidence state

```text
frozen_candidate_set=C2A_CAND_0001,C2A_CAND_0002,C2A_CAND_0004,C2A_CAND_0005,C2A_CAND_0007,C2A_CAND_0008,C2A_CAND_0009,C2A_CAND_0010
frozen_candidate_count=8
candidate_addition_allowed=false
candidate_replacement_allowed=false
effective_T07_coverage=0
T07_shortfall_status=UNRESOLVED_NOT_TO_BE_INFERRED
```

Carrier classes frozen by the base plan:

| Candidate | Planned carrier class | Rights route at plan entry | Cross-cutting condition |
|---|---|---|---|
| `C2A_CAND_0001` | `FULL_TEXT_HTML` | machine-rights-gate potentially executable | HTML capability pending |
| `C2A_CAND_0002` | `FULL_TEXT_HTML` | rights-mapping blocked | HTML capability pending |
| `C2A_CAND_0004` | `FULL_TEXT_HTML` | machine-rights-gate potentially executable | HTML capability pending |
| `C2A_CAND_0005` | `FULL_TEXT_PDF_OFFICIAL` | rights-mapping blocked | PDF capability pending |
| `C2A_CAND_0007` | `FULL_TEXT_HTML` | machine-rights-gate potentially executable | version-transition-sensitive; HTML capability pending |
| `C2A_CAND_0008` | `FULL_TEXT_HTML` | machine-rights-gate potentially executable | HTML capability pending |
| `C2A_CAND_0009` | `FULL_TEXT_PDF_OFFICIAL` | rights-mapping blocked | PDF capability pending |
| `C2A_CAND_0010` | `FULL_TEXT_PDF_OFFICIAL` | rights-mapping blocked | PDF capability pending |

These are non-exclusive routing labels, not present capability findings.

## 4. Preflight architecture and execution boundary

A future, separately authorized preflight must run in an isolated synthetic test root and must satisfy:

```text
real_candidate_URL_count=0
real_candidate_byte_count=0
fixture_content_origin=ARTIFICIAL_SYNTHETIC_ONLY
external_network_enabled=false
loopback_only=true
inherited_cookie_store=false
inherited_cache=false
inherited_proxy_configuration=false
inherited_credentials=false
implicit_retry_count=0
fallback_tool_count=0
```

The local HTTP fixture may bind only an explicitly selected loopback address and an ephemeral port. The test process must receive a newly constructed environment allowlist rather than inspect or inherit the user's environment. No proxy, cookie, credential, browser, cache, project history, or candidate identifier is supplied to the test client. Hostname resolution outside the fixture is denied.

The prospective preflight has four ordered gates:

1. `P0_TEST_ARTIFACT_FREEZE`: independently review and hash the synthetic fixture corpus, harness, expected-result matrix, client configuration, extractor candidates, and atomic-writer test procedure.
2. `P1_HTTP_AND_TRANSIENT`: run only the frozen loopback HTTP matrix and same-URL transient-buffer cases.
3. `P2_ATOMIC_PERSISTENCE`: run only the frozen synthetic-byte persistence and fault-injection matrix.
4. `P3_EXTRACTOR_DETERMINISM`: run the frozen HTML and PDF fixture matrices twice in clean processes and compare exact bytes and manifests.
5. `P4_CAPABILITY_CLOSURE`: independently review logs, hashes, negative cases, and per-candidate routing; no candidate page is opened.

Failure or uncertainty at any gate stops that capability. A failure is not repaired by retry, tool substitution, fixture alteration, or scope reduction within the same preflight.

## 5. HTTP identity-representation capability plan

The client under test must be configured explicitly:

```text
request_accept_encoding=identity
allowed_content_encoding=absent_or_identity
automatic_content_decoding=false
redirect_mode=MANUAL_RECORDED_BOUNDED
cookie_store=NONE
cache=NONE
proxy=NONE
retry_count=0
```

Before testing, freeze the client library/runtime ID, exact version, module or binary hashes, configuration bytes, dependency inventory, test-harness hash, and expected wire/entity hashes. Availability is not assumed by this plan.

### 5.1 Synthetic HTTP fixture matrix

| Test ID | Synthetic response or condition | Required observation | Pass/fail disposition |
|---|---|---|---|
| `HTTP-01` | request echo endpoint | request contains exactly `Accept-Encoding: identity` | absent, altered, or additional encoding preference fails HTTP capability |
| `HTTP-02` | no `Content-Encoding` | entity bytes preserved exactly | byte mismatch fails |
| `HTTP-03` | `Content-Encoding: identity` | entity bytes preserved exactly | byte mismatch fails |
| `HTTP-04` | deterministic gzip-coded body | client exposes coded wire entity without automatic decoding; candidate-style disposition is `PENDING` | decoded output or attempted acceptance fails |
| `HTTP-05` | deterministic Brotli-coded body | same as `HTTP-04` | decoded output or attempted acceptance fails |
| `HTTP-06` | deliberately distinguishable compressed and uncompressed hashes | observed buffer hash identifies whether automatic decompression occurred | inability to prove behavior fails |
| `HTTP-07` | HTTP/1.1 chunked entity with extensions and trailer | saved/tested entity is concatenated payload bytes only; chunk sizes, delimiters, extensions, and trailer are excluded | framing residue fails |
| `HTTP-08` | two-hop loopback redirect | ordered status/location/final-URL chain is exact; one terminal body only | hidden or automatic unrecorded hop fails |
| `HTTP-09` | correct `Content-Length` | header value equals entity-byte length | mismatch in accounting fails |
| `HTTP-10` | short and long `Content-Length` variants | transport error or explicit `PENDING`; no persistence | acceptance or truncation without failed-stop fails |
| `HTTP-11` | fixed `ETag` and `Last-Modified` | exact header values recorded with status, URL, type, charset, length, encoding, and redirects | missing or normalized-away values fail |
| `HTTP-12` | response sets cookie, varies by cookie | no cookie is stored or returned on a subsequent separately authorized synthetic request | any cookie reuse fails |
| `HTTP-13` | cacheable response whose second synthetic response differs | no cached body is served; request count and new entity hash prove direct fixture contact | cache hit fails |
| `HTTP-14` | proxy-sensitive endpoint plus process allowlist | connection peer and fixture log prove direct loopback connection; no proxy variables or proxy client path exist | inability to prove direct loopback fails |

The fixture must record expected transfer-framed bytes and expected entity bytes separately. HTTP/2 or HTTP/3 must not be used unless a later reviewed expansion adds equivalent frame-removal evidence; the initial matrix is bounded to a raw loopback HTTP/1.1 fixture.

## 6. Same-URL transient landing-preflight capability plan

The synthetic same-URL case must contain both whitelist metadata and clearly marked synthetic claim-like body text in one HTML representation. The test is about parser access and persistence boundaries, not claim interpretation.

The prospective implementation must use a fixed-capacity, memory-only buffer. The buffer capacity, allocation mechanism, maximum accepted body size, memory-locking primitive, and zeroization/discard behavior must be frozen before testing. If the implementation cannot prove that the buffer is not spilled to disk, library cache, browser cache, temporary file, crash dump, or an unreviewed copy, transient capability is `PENDING`.

Required synthetic cases:

| Test ID | Gate decision | Required behavior |
|---|---|---|
| `TRANSIENT-01` | rights gate passes | one fixture request; whitelist parser reads only approved fields; `claim_text_used_in_preflight=false`; exact buffered entity is published through the separately passed atomic writer; `landing_preflight_raw_sha256=source_raw_sha256` and lengths match |
| `TRANSIENT-02` | rights gate blocks | one fixture request; whitelist metadata may be retained; body buffer is discarded; no source file, temp file, content-derived hash, or claim text is persisted |
| `TRANSIENT-03` | buffer capacity exceeded | stop before persistence; disposition `PENDING`; no second request and no disk spill |
| `TRANSIENT-04` | parser attempts non-whitelist access | access is denied and auditable; capability fails closed |
| `TRANSIENT-05` | forced allocation/lock failure | disposition `PENDING`; no persistence and no fallback buffer |
| `TRANSIENT-06` | synthetic response mutates on second request | request counter remains one; proves no silent refetch is used to create the source hash |

Evidence must include a syscall/file-access trace or equivalently checkable OS control proving no write-open occurred before the rights gate, a before/after inventory of the isolated test root, fixture request count, whitelist-access log, buffer lifecycle log, and both hashes for `TRANSIENT-01`.

## 7. Atomic no-replace source-persistence capability plan

### 7.1 Frozen publication algorithm

Before testing, freeze the writer implementation hash and the exact operation sequence:

1. open the already-created destination directory by descriptor without following symlinks;
2. create a randomly named same-directory temporary file with exclusive creation (`O_CREAT|O_EXCL|O_WRONLY|O_NOFOLLOW`) and restrictive mode;
3. write all synthetic bytes while hashing them;
4. `fsync` the temporary file;
5. close or otherwise place the file in the state required by the reviewed primitive;
6. publish atomically with no replacement;
7. `fsync` the destination-directory descriptor;
8. reopen the published target with `O_RDONLY|O_NOFOLLOW`;
9. verify regular-file type, size, raw SHA-256, inode/path binding, owner, and mode;
10. freeze the publication record.

On failure, only an identified uncommitted same-directory temp may be removed. A published target, pre-existing target, unrelated file, or directory entry must never be deleted or rewritten.

### 7.2 macOS no-replace primitive

The primary macOS primitive is:

```text
renameatx_np(old_dirfd,temp_name,new_dirfd,target_name,RENAME_EXCL)
```

`RENAME_EXCL` must cause publication to fail if the target exists. The implementation must bind the symbol and constant from the active macOS SDK/runtime, freeze their provenance, and demonstrate behavior using synthetic files. `rename`, `renameat` without an exclusive flag, `os.rename`, `os.replace`, `mv`, and check-then-rename sequences are not acceptable substitutes.

If `renameatx_np(...,RENAME_EXCL)` is unavailable to the selected runtime, its semantics cannot be verified, the filesystem does not support the required behavior, or the directory cannot be durably `fsync`ed, then:

```text
atomic_no_replace_capability=PENDING
all_candidate_persistence_readiness=BLOCKED_CARRIER_CAPABILITY
```

No link/unlink or copy-based fallback may be introduced without a new independently reviewed plan.

### 7.3 Synthetic persistence matrix

| Test ID | Synthetic condition | Required result |
|---|---|---|
| `ATOMIC-01` | target absent; normal write | one target published, correct bytes/hash/size, temp absent, directory synced |
| `ATOMIC-02` | target already exists | failed-stop; existing inode, bytes, metadata, and hash unchanged; only uncommitted temp removed |
| `ATOMIC-03` | two publishers race for one absent target | exactly one succeeds; loser reports exclusive-publication failure; winning bytes are intact and never mixed |
| `ATOMIC-04` | short write / injected write failure | no target; uncommitted temp may be removed |
| `ATOMIC-05` | file `fsync` failure | no publication; uncommitted temp may be removed |
| `ATOMIC-06` | publication failure | no target change; uncommitted temp may be removed |
| `ATOMIC-07` | directory `fsync` failure after publication | status fails closed and target is not called frozen; published target is retained for forensic handling and is not deleted |
| `ATOMIC-08` | target or directory component is a symlink | failed-stop; no followed target and no external write |
| `ATOMIC-09` | post-write size/hash mismatch | status fails closed; published object is retained but not accepted or replaced |
| `ATOMIC-10` | process termination at each operation boundary | recovery inventory distinguishes uncommitted temp, committed target, and absent target without overwriting anything |

## 8. Extractor candidate-selection and freeze plan

The tools below are the only candidate families for the first synthetic preflight. They are not asserted to be installed, compatible, reviewed, or executable. Exact versions and hashes must be resolved by a separately authorized local inventory and frozen before any fixture run; failure to resolve them produces `BLOCKED_EXTRACTOR_CAPABILITY`, not a fallback.

### 8.1 HTML candidate

```text
HTML_candidate_parser=html5lib
HTML_candidate_tree_builder=stdlib_etree
HTML_candidate_parser_version=TO_BE_RESOLVED_AND_FROZEN_BEFORE_TEST
HTML_candidate_dependencies=TO_BE_ENUMERATED_AND_FROZEN_BEFORE_TEST
HTML_candidate_distribution_and_module_hashes=REQUIRED_BEFORE_TEST
HTML_candidate_wrapper_hash=REQUIRED_BEFORE_TEST
rendered_browser_DOM=false
```

The prospective purpose-specific wrapper must implement only the correction's fixed rules: unique supported charset; deterministic HTML5 entity decoding; static document-order traversal; exclusion of script/style/noscript/template/svg/canvas and explicitly hidden nodes; no external CSS or JavaScript; fixed block, line, table-cell, and table-row separators; fixed whitespace handling; UTF-8 output; and no Unicode or editorial repair unless separately reviewed and frozen.

Before testing, the freeze record must contain parser ID/version, distribution file inventory and hashes, Python/runtime version and binary hash, every dependency version and file hash, wrapper raw hash, arguments/configuration hash, charset table hash, exclusion-rule hash, separator-rule hash, and expected-output hashes. If the exact candidate cannot be frozen, HTML capability remains blocked; another parser may not be substituted in the same preflight.

### 8.2 PDF native-text candidate

```text
PDF_candidate_extractor=Poppler_pdftotext
PDF_candidate_extractor_version=TO_BE_RESOLVED_AND_FROZEN_BEFORE_TEST
PDF_candidate_binary_and_library_hashes=REQUIRED_BEFORE_TEST
PDF_candidate_arguments=-layout -enc UTF-8 -eol unix
PDF_reading_order_mode=PHYSICAL_LAYOUT
PDF_page_separator=FORM_FEED_U+000C_THEN_LF
OCR=false
tool_fallback=false
manual_repair=false
```

Before testing, freeze the exact `pdftotext` binary hash, Poppler version, dynamically loaded library identities and hashes, locale, arguments, page traversal, reading-order mode, line ending, page-separator behavior, output encoding, and wrapper/manifest hash. The fixture test must first prove that the candidate emits or can be deterministically constrained to the required form-feed-plus-LF page separator without editorial transformation. If it cannot, PDF capability is blocked; no OCR, alternate PDF tool, argument improvisation, manual repair, or post hoc text correction is allowed.

## 9. Synthetic extractor fixture matrix

Only artificial content designed for this preflight may be used. Fixture source bytes, generator identity where applicable, expected derived bytes, and expected hashes must be independently reviewed and frozen before execution. No fixture may quote, copy, transform, or approximate a real candidate or paper.

### 9.1 HTML fixtures

| Fixture ID | Synthetic feature | Expected disposition |
|---|---|---|
| `HTML-01` | agreeing UTF-8 HTTP and meta charset | exact expected UTF-8 bytes |
| `HTML-02` | conflicting HTTP/meta charset | `PENDING` |
| `HTML-03` | no BOM, HTTP charset, or applicable meta charset | `PENDING` |
| `HTML-04` | named and numeric entities | fixed decoded characters and byte hash |
| `HTML-05` | script, style, noscript, template, SVG, canvas, `hidden`, `aria-hidden=true`, and reviewed inline hidden styles | excluded text absent; visible control text present |
| `HTML-06` | external-CSS-dependent visibility | `PENDING`; no stylesheet fetch |
| `HTML-07` | nested blocks, `<br>`, paragraphs, lists | exact LF and whitespace bytes |
| `HTML-08` | table headers, cells, rows, caption | exact TAB/LF structure |
| `HTML-09` | invalid UTF-8 byte sequence | `PENDING`; no replacement character |
| `HTML-10` | malformed but statically parseable HTML | output must match frozen HTML5 parser expectation exactly |

### 9.2 PDF fixtures

| Fixture ID | Synthetic feature | Expected disposition |
|---|---|---|
| `PDF-01` | two native-text pages | ascending order with exact `U+000C`+LF separator |
| `PDF-02` | two-column native text with numbered tokens | exact frozen physical-layout order or `PENDING` if unstable |
| `PDF-03` | line-end hyphen and next-line continuation | preserve extractor output exactly; no manual dehyphenation |
| `PDF-04` | native-text table with labeled cells | deterministic bytes or `PENDING`; no reconstructed table |
| `PDF-05` | image-only/no text layer | `PENDING`; OCR not invoked |
| `PDF-06` | malformed mapping producing garbled characters | `PENDING`; no replacement tool or manual repair |
| `PDF-07` | mixed fonts and deterministic Unicode text layer | exact expected UTF-8 bytes or `PENDING` |

### 9.3 Lineage, coverage, and mutation fixtures

| Fixture ID | Synthetic feature | Required proof |
|---|---|---|
| `LINEAGE-01` | multibyte UTF-8 text and one continuous excerpt | zero-based half-open byte offsets re-slice to exact excerpt hash |
| `LINEAGE-02` | attempted whitespace/punctuation/hyphen edit | hash or re-slice mismatch is rejected |
| `LINEAGE-03` | two disjoint passages | cannot be represented as one excerpt |
| `COVERAGE-01` | complete small derived text with full interval ledger | valid coverage-manifest hash permits only the structural precondition for `NOT_SUPPORTED`; no scientific conclusion is made |
| `COVERAGE-02` | one unexamined interval | incomplete read becomes `PENDING` |
| `COVERAGE-03` | search-term hit ledger without complete reading | search terms remain navigation only; result `PENDING` |
| `MUTATION-01` | extractor binary/module hash differs | stop before extraction |
| `MUTATION-02` | one argument, dependency, locale, or rule hash differs | stop before extraction |
| `REPEAT-01` | same frozen HTML fixture in two clean processes, with at least two runs per process | all derived-text bytes and manifests exactly equal |
| `REPEAT-02` | same frozen PDF fixture in two clean processes, with at least two runs per process | all derived-text bytes and manifests exactly equal |

Exact byte equality is required; there is no tolerance threshold. A fixture expected to yield `PENDING` passes only when it deterministically fails closed for the frozen reason and creates no accepted derived text.

## 10. Rights and version routing

```text
rights_mapping_blocked=0002,0005,0009,0010
new_license_mapping_created=false
HUMAN_ONLY_field_filled=false
```

The candidate groups are:

- machine-rights-gate potentially executable: `0001,0004,0007,0008`;
- rights-mapping blocked: `0002,0005,0009,0010`;
- version-transition-sensitive: `0007`;
- HTML carrier/extractor capability pending: `0001,0002,0004,0007,0008`;
- PDF carrier/extractor capability pending: `0005,0009,0010`.

Rights-blocked candidates may participate only in synthetic, candidate-independent capability mapping: no candidate page is opened and no body is persisted. Passing HTTP, atomic, or PDF/HTML synthetic tests cannot clear a rights blocker.

`0002`, `0005`, `0009`, and `0010` remain `BLOCKED_RIGHTS_MAPPING` after a successful capability preflight unless a separate, independently reviewed authorization supplies a valid mapping or HUMAN-ONLY confirmation. This plan neither creates that mapping nor requests a human identity.

`0007` may transition to `BLOCKED_VERSION_TRANSITION` only during a separately authorized official-landing version check. This plan does not perform that check and does not infer whether a transition has occurred.

## 11. Readiness schema and per-candidate ledger

The only allowed readiness values are:

```text
READY_FOR_LATER_C2B_EXECUTION
BLOCKED_RIGHTS_MAPPING
BLOCKED_VERSION_TRANSITION
BLOCKED_CARRIER_CAPABILITY
BLOCKED_EXTRACTOR_CAPABILITY
PENDING_PREFLIGHT_VALIDATION
```

At this plan-only stage:

| Candidate | Carrier dependency | Rights/version dependency | Current readiness |
|---|---|---|---|
| `C2A_CAND_0001` | HTTP + transient + atomic + HTML | machine rights gate | `PENDING_PREFLIGHT_VALIDATION` |
| `C2A_CAND_0002` | HTTP + transient + atomic + HTML | rights mapping blocked | `PENDING_PREFLIGHT_VALIDATION` |
| `C2A_CAND_0004` | HTTP + transient + atomic + HTML | machine rights gate | `PENDING_PREFLIGHT_VALIDATION` |
| `C2A_CAND_0005` | HTTP + atomic + PDF | rights mapping blocked | `PENDING_PREFLIGHT_VALIDATION` |
| `C2A_CAND_0007` | HTTP + transient + atomic + HTML | machine rights gate + version-sensitive | `PENDING_PREFLIGHT_VALIDATION` |
| `C2A_CAND_0008` | HTTP + transient + atomic + HTML | machine rights gate | `PENDING_PREFLIGHT_VALIDATION` |
| `C2A_CAND_0009` | HTTP + atomic + PDF | rights mapping blocked | `PENDING_PREFLIGHT_VALIDATION` |
| `C2A_CAND_0010` | HTTP + atomic + PDF | rights mapping blocked | `PENDING_PREFLIGHT_VALIDATION` |

```text
pending_preflight_validation_count=8
ready_for_later_C2B_execution_count=0
```

### 11.1 Prospective transition logic

Only a separately authorized and independently reviewed synthetic preflight may change the capability portion of this ledger:

- failed HTTP identity, redirect, or carrier-byte handling maps affected candidates to `BLOCKED_CARRIER_CAPABILITY`;
- failed transient same-URL isolation maps HTML candidates requiring that path to `BLOCKED_CARRIER_CAPABILITY`;
- failed atomic publication maps all candidates to `BLOCKED_CARRIER_CAPABILITY`;
- failed HTML deterministic extraction maps HTML candidates to `BLOCKED_EXTRACTOR_CAPABILITY`;
- failed PDF deterministic extraction maps PDF candidates to `BLOCKED_EXTRACTOR_CAPABILITY`;
- unresolved or failed rights mapping maps `0002,0005,0009,0010` to `BLOCKED_RIGHTS_MAPPING`;
- an observed CAND_0007 version transition maps only `0007` to `BLOCKED_VERSION_TRANSITION`;
- `READY_FOR_LATER_C2B_EXECUTION` is available only when every applicable synthetic capability gate has passed independent review and no rights/version blocker applies.

`READY_FOR_LATER_C2B_EXECUTION` authorizes neither network access nor C2-B by itself. A separate real-execution authorization remains mandatory.

## 12. Capability pass criteria and audit evidence

A capability may be marked PASS only when all positive and negative fixtures in its frozen matrix produce their exact expected results, repeated deterministic runs are byte-identical, fault-injection cases fail closed, and independent review verifies the hashes and logs.

The prospective preflight record must bind:

- this plan raw SHA-256 and normalized-self SHA-256;
- all four frozen-parent raw hashes;
- fixture inventory and every fixture raw SHA-256;
- harness, client, writer, wrapper, parser, extractor, runtime, dependency, and configuration hashes;
- expected-result matrix hash;
- HTTP request/response metadata and entity hashes;
- file-access/syscall evidence for transient and persistence tests;
- atomic fault-injection and recovery inventory;
- derived-text, extractor-manifest, excerpt-re-slice, and coverage-manifest hashes;
- repeated-run comparison;
- test event count and append-only audit-chain head;
- independent reviewer identity/status fields without inventing a human identity; and
- per-candidate readiness ledger.

No aggregate PASS can conceal a failed case. Test logs must distinguish `NOT_RUN`, `PASS`, `FAIL`, and `PENDING`; this plan's cases are all `NOT_RUN`.

## 13. Stop conditions

The future synthetic preflight must stop and fail closed if:

- any real candidate URL, DOI resolution, landing page, source body, or candidate-derived byte is requested or observed;
- external routing, DNS, proxy, cookie, credential, cache, browser, or inherited secret is detected;
- a fixture, expected result, harness, tool, dependency, argument, or hash changes after freeze;
- automatic decompression cannot be disabled or audited;
- transient bytes can spill or cannot be proven isolated;
- `RENAME_EXCL` no-replace semantics or directory durability cannot be proven;
- a target is replaced, a committed target is deleted, or cleanup scope is ambiguous;
- HTML or PDF extraction needs fallback, OCR, rendered DOM, external CSS, manual repair, or a second tool;
- repeated output is not byte-identical;
- a rights blocker is treated as cleared by a technical capability result;
- a version-transition check is inferred without official-landing evidence; or
- the plan's allowed readiness enum is exceeded.

No new candidate, alternate carrier, alternate extractor, retry, or relaxed expected result may be introduced to avoid a stop.

## 14. State unchanged

```text
C2_B_execution_status=NOT_EXECUTED
capability_test_count=0
HTTP_test_count_executed=0
extractor_test_count_executed=0
synthetic_fixture_count_created=0
candidate_page_access_count=0
candidate_body_access_count=0
network_access_count=0
source_file_count_created=0
derived_text_file_count_created=0
excerpt_file_count_created=0
verification_file_count_created=0
registry_modified=false
KB_triples_paths_questions_modified=false
admission_created=false
sealing_created=false
HUMAN_ONLY_fields=UNKNOWN_NOT_RECORDED
```

## 15. Prohibited actions

This stage prohibits:

- network access or access to any candidate page, DOI, official landing, PDF, HTML body, supplement, or attachment;
- HTTP, socket, transient-buffer, atomic-writer, extractor, or capability-test execution;
- creation of synthetic fixtures, source files, derived text, excerpts, verification records, test harnesses, scripts, adapters, or helper modules;
- C2-B execution, source-registry writes, KB/triple/path/question/tag changes, admission, sealing, or snapshot;
- model or API calls; and
- reading or disclosing `.env`, keys, tokens, base URLs, cookies, credentials, proxy settings, or other secrets.

## 16. File changes

```text
created_file_count=1
modified_existing_file_count=0
deleted_file_count=0
```

Created:

`results_v3/min_exec_v1/min_exec_v1_stage_C2_B_pre_execution_carrier_extractor_and_rights_capability_preflight_plan_v1.md`

No fixture, code, source, derived-text, excerpt, or other output is created.

## 17. Identity and readiness

### 17.1 Material Passport

```text
material_id=DMSV_C2B_PRE_EXECUTION_CAPABILITY_PREFLIGHT_PLAN@v1
material_type=EXPERIMENT_CAPABILITY_PREFLIGHT_PLAN
material_stage=C2_B_PRE_EXECUTION
verification_status=PLAN_ONLY_NOT_EXECUTED
parent_count=4
uncertainty=ALL_RUNTIME_CAPABILITIES_UNVERIFIED
next_gate=INDEPENDENT_PLAN_REVIEW
```

### 17.2 Self identity

```text
plan_payload_status=FROZEN
plan_normalized_self_sha256=c0c44e3f5ba8a0c992b0131c203f9d3a93df93cbf54c7378606fb96f3531a3ee
readiness=ready_for_independent_LightRAG_stage_C2_B_pre_execution_carrier_extractor_and_rights_capability_preflight_plan_v1_review_only
```

Normalized-self reproduction rule: replace only the 64 hexadecimal characters in the unique `plan_normalized_self_sha256` field above with 64 ASCII zeroes, preserve every other byte, and compute SHA-256.
