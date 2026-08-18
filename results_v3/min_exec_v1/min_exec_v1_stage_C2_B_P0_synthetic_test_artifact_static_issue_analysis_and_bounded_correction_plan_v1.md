# LightRAG Stage C2-B P0 Synthetic Test Artifact Static Issue Analysis and Bounded Correction Plan v1

## 1. Stage, scope, and hard stop

```text
stage_id=LightRAG_stage_C2_B_P0_synthetic_test_artifact_static_issue_analysis_and_bounded_correction_plan_v1_only
record_id=DMSV_C2B_P0_STATIC_ISSUE_ANALYSIS_BOUNDED_CORRECTION_PLAN@v1
record_type=READ_ONLY_STATIC_ANALYSIS_AND_PROSPECTIVE_CORRECTION_PLAN
analysis_scope=P0_FROZEN_ARTIFACTS_AND_FROZEN_PARENT_PROTOCOLS_ONLY
P0_artifacts_modified=false
P0_modules_imported=false
P0_modules_executed=false
synthetic_case_execution_count=0
network_access=false
candidate_source_access=false
```

This record analyzes static blocking issues and defines a bounded prospective correction. It does not patch the frozen P0 root, create fixtures, run a harness, resolve tools, authorize P1–P4, or authorize real C2-B.

```text
correction_implementation_authorized=false
P1_execution_authorized=false
P2_execution_authorized=false
P3_execution_authorized=false
P4_execution_authorized=false
real_C2B_execution_authorized=false
```

## 2. Frozen input and hash gate

All permitted parent files were read only and their raw SHA-256 values were recomputed.

| Frozen input | Recomputed raw SHA-256 | Gate |
|---|---|---|
| P0 implementation and freeze stage report | `02c67e7defdfdd027a54c8dcc7f7aa4d0016096e3ca756e17e3b8c46065a1ef3` | PASS |
| P0 freeze manifest | `c3d2b1748dd8b0e41851e465446e4db8f39a700b4cc993ee099b4a090d2875b5` | PASS |
| C2-B pre-execution capability preflight plan | `01ca006235732c008b5e8a5d7e8bed36551969d8268070c0705a2e0bb1154d0b` | PASS |
| gate-cardinality and multi-blocker readiness correction | `fa9a914e7c9914e9bed0018583cdb96e6d8f3c82fd4240efb6ca076a15fe81fb` | PASS |
| source-representation/extraction/preflight correction | `46c434ebee86d7615d520d021fd7a5cbd9ac7770f07071320d1db7e4492ec2c4` | PASS |
| C2-B exact-source/excerpt verification plan | `0ae74cabd0e188b7cb434739da0cf5d85cf9296ade884fb9fdc55161832d9e24` | PASS |

Normalized-self identities were also recomputed without changing either file:

```text
P0_manifest_normalized_self_sha256=45f16d379c1f3fe4d3445f9391ba9537f403647038f90d58afc741548872539a
P0_report_normalized_self_sha256=354750df1a57ccfb28ba3ddcf33539d1b004b77649b7191155aa3e1ea449c7c7
frozen_input_hash_gate=PASS
output_path_absent_at_gate=true
```

## 3. Independently confirmed integrity facts

The following facts were confirmed through raw hashing, TSV/JSON parsing, filename enumeration, and static source/control-flow inspection only:

```text
expected_matrix_raw_sha256=193855ba8f42a6720d22572fa545152a48fa2c6474a7c66a3a074e40033cf5e9
fixture_inventory_raw_sha256=ca8460078eedc0034e3d937a81802115a9fb2ece88df244ed67797ffdd826243
fixture_catalog_raw_sha256=bcebe7eaf811e2b016ec089ec9b897fe29cddd09567c9a840534a397c8140d73
code_tool_inventory_raw_sha256=a254b21a4e327320ec3d4da832bf9317fa0f62428c128d2a3bf4c23323814624
file_inventory_raw_sha256=c4df05f5e3f9e4df9602ff17d9fcff299712f962c4abd12f47db8c4ac3e95767
tool_lock_raw_sha256=3b65d07fb90d376c98645649947933fe4f2113c5f070acc7f1c1ee0075ee0a42
canonical_P0_payload_sha256=c6549873afd499a9759790b7ffa4f4fc38287e34c921126f1c3d93c150156280
```

The 18 rows in `file_inventory.tsv` match the current bytes and sizes of all 18 listed payloads. Together with the inventory and manifest envelopes, the governed set is 20 files. The matrix and catalog each contain exactly 57 unique case IDs:

```text
HTTP=14
TRANSIENT=6
ATOMIC=10
HTML=10
PDF=7
LINEAGE=3
COVERAGE=3
MUTATION=2
REPEAT=2
TOTAL=57
duplicate_case_id_count=0
```

However, the actual filesystem root presently contains 21 files. The additional file is not in the governed inventory:

```text
unexpected_path=.DS_Store
unexpected_path_size_bytes=6148
unexpected_path_raw_sha256=a4fe546aeabdb7b94ec89e8ca2d6c4f8f6c2f4067ac50e8626c598c0bd4b7115
unexpected_path_provenance=UNKNOWN_NOT_RECORDED
governed_file_count=20
actual_file_count=21
closed_world_file_set_gate=FAIL
```

The report states that a transient `.DS_Store` was removed before freeze; static evidence cannot determine whether the current file is the same file or a later recreation. No attribution or time is inferred. The payload hashes remain valid, but the root is not currently a closed 20-file set. The correction must therefore bind an exact allowed path set and reject any extra entry before execution.

No runtime capability follows from these integrity facts:

```text
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
```

## 4. Authority-binding analysis

### 4.1 Current blocking behavior

`preflight_harness.load_expected_matrix()` validates cardinality and nonempty fields, but does not bind the raw hash of `expected_results.tsv`. `execute_phase()` accepts caller-selected matrix, catalog, and tool-lock paths, reads them, and begins dispatch without checking their frozen raw hashes, the P0 parent hashes, the 20-path closed-world inventory, or the code-module hashes.

The matrix fields `expected_disposition` and `expected_assertion` are parsed but never supplied to a common result evaluator. Case-specific branches instead hard-code their own expected behavior. A modified matrix can therefore retain 57 IDs while its expected semantics have no effect on the verdict.

`phase_case_ids()` trusts the mutable `gate` column. An altered row can be moved between P1, P2, P3, and P4 or omitted from an invoked phase without violating the current 57-ID check. Because no matrix row is assigned to P4, `execute_phase(phase="P4")` returns an empty result tuple.

The repeat worker is a second execution boundary but receives mutable catalog and tool-lock paths without an independent frozen-authority check.

### 4.2 Required binding layers

The prospective correction must implement all four layers below, in order:

1. **Outer authority gate:** at the first instruction of `execute_phase()`, before synthetic-root mutation, socket construction, materialization, subprocess creation, writer access, or extractor invocation, verify the frozen parent hashes, P0/correction authority identity, exact allowed relative-path set, and raw hashes of matrix, catalog, tool lock, code inventory, and every executable module.
2. **Closed schema and phase gate:** verify exact columns, exact 57 IDs, exact order, immutable case-to-gate mapping, no unknown fields, no duplicate keys, and an exact P4 closure contract. Caller paths must resolve to the bound files; symlink or path substitution must fail closed.
3. **Per-case semantic gate:** dispatch only a bound matrix row. The evaluator must consume a closed machine-readable assertion ID and parameters derived from `expected_disposition` and `expected_assertion`; a case-specific observation cannot declare its own success.
4. **Secondary-process and closure gate:** the repeat worker must independently verify the authority subset it uses. P4 must rebind the same authority and every P1–P3 result/evidence hash before aggregation.

To avoid self-hash recursion, raw hashes of `expected_results.tsv`, catalog, `tool_lock.json`, and the executable modules must be constants in the separately hashed contracts/harness authority record; the P0 manifest then binds those code hashes. The tool lock must not attempt to contain its own raw hash.

### 4.3 Required correction classification

```text
matrix_catalog_tool_lock_raw_binding=HARNESS_BINDING_FIX
parent_and_closed_world_file_set_binding=HARNESS_BINDING_FIX
expected_fields_participate_in_verdict=EXPECTED_MATRIX_FIX,HARNESS_BINDING_FIX
immutable_case_to_gate_mapping=EXPECTED_MATRIX_FIX,HARNESS_BINDING_FIX
repeat_worker_authority_recheck=HARNESS_BINDING_FIX
unexpected_dot_DS_Store_handling=HARNESS_BINDING_FIX
```

All are mandatory before any corrected P0 implementation can be considered ready for execution review.

## 5. P1 HTTP and transient analysis

### 5.1 HTTP-10 Content-Length observation model

The current fixture creates two variants by changing the declared `Content-Length`, but the identity client relies on `http.client.HTTPResponse.read()`. For a declared length longer than the body, an incomplete read can be observed. For a declared length shorter than the body, the library can return exactly the declared bytes and leave the surplus outside the returned entity; the later comparison of declared length with `len(entity)` can therefore accept a truncated observation. The current check does not prove both mismatch directions.

The correction must keep the fixture loopback-only and use a bounded raw-response observation path inside the existing identity client/server roles:

- the server must close the connection after exactly one synthetic response;
- the two variants must be named unambiguously as body-shorter-than-declared and body-longer-than-declared;
- the observer must remove transfer framing, count all entity octets to EOF, and compare that count with the declared length;
- surplus bytes, deficit bytes, malformed framing, or ambiguity must produce the matrix-bound pending result;
- no entity may be passed to transient persistence after either mismatch.

```text
HTTP_10_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
HTTP_10_fix_timing=MANDATORY_BEFORE_P0_CORRECTION_FREEZE
```

### 5.2 TRANSIENT-01, 02, 04, and 06

The current transient cases use catalog bytes directly rather than a representation obtained from the loopback identity client:

- `TRANSIENT-01` compares hashes inside the buffer but does not prove one fetch or integration with the actual atomic writer.
- `TRANSIENT-02` treats any exception from rights denial as success but does not inventory the target/temp directory before and after denial.
- `TRANSIENT-04` checks that a field name is not in a constant whitelist; it does not attempt and audit a denied claim-body read.
- `TRANSIENT-06` echoes a request limit and compares a hash; it has no server request counter and no mutation-on-second-request endpoint, so no-refetch is unproven.

The bounded pure-synthetic correction must:

1. Obtain the buffer bytes from exactly one loopback identity-client response and record the server-side request count.
2. Use a mutation-on-second-request fixture for `TRANSIENT-06`; assert count `1`, original response hash, and no second request.
3. Add an explicit closed whitelist accessor that produces a canonical denial audit record for a claim-bearing field request; string membership alone is insufficient.
4. Snapshot the synthetic target directory by path, inode, mode, size, and hash before and after rights denial; `TRANSIENT-02` passes only when neither target nor temp exists.
5. For rights pass, hand the exact approved buffer bytes and hash to the existing atomic writer interface. This P1 integration observation does not confer P2 capability PASS; any writer failure stops P1, while P2 remains independently required.
6. Bind the transient observation, writer input, and final object with one lineage token so P4 can prove single fetch, no refetch, rights-before-persistence, and byte equality.

No external URL, DNS, inherited proxy, cookie, cache, browser, or real source is needed.

```text
TRANSIENT_01_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX,HARNESS_BINDING_FIX
TRANSIENT_02_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
TRANSIENT_04_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
TRANSIENT_06_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
TRANSIENT_fix_timing=MANDATORY_BEFORE_P0_CORRECTION_FREEZE
```

## 6. P2 atomic analysis

The protected publication primitive remains `renameatx_np(..., RENAME_EXCL)`. No `os.rename`, `os.replace`, copy, hard-link, or alternate publication fallback is permitted.

### 6.1 Case-specific findings

- **ATOMIC-02:** an existing target is created, but the harness does not snapshot and compare its inode, bytes, mode, size, and hash or prove that no temp remains. The corrected case must compare all fields before and after an expected typed `TARGET_EXISTS` failure.
- **ATOMIC-04:** `SHORT_WRITE` is raised before the real write loop. The corrected writer must accept a frozen synthetic syscall adapter that performs an actual partial/zero write at a specified call index. It must prove a typed short-write failure, absent target, and removal of only the uncommitted temp.
- **ATOMIC-07:** `DIRECTORY_FSYNC` is raised before the real directory fsync. The injected adapter must fail the actual directory-fd fsync after successful exclusive publication. The target must remain with the expected inode, bytes, mode, size, and hash, the temp must be absent, and the object must explicitly remain `NOT_FROZEN`.
- **ATOMIC-09:** adding one to an internal byte counter is not an actual post-write verification mismatch. The corrected case must supply a deliberately wrong expected size or hash to the real post-publication verifier. The published object must remain unchanged and unreplaced, but acceptance/freeze must fail.
- **ATOMIC-10:** manually constructing absent/temp/committed states does not test process termination. A bounded child-worker mode inside the existing harness must expose fixed handshakes at operation boundaries. The parent may terminate only that synthetic child, then inventory absent/temp/target states and run deterministic recovery checks.

The ATOMIC-10 boundary set must be finite and frozen: before exclusive temp creation, after creation, after first write, after full write, after file fsync, after `renameatx_np`, after directory fsync, and after post-write verification. Each boundary uses a fresh sentinel-bound synthetic directory. Recovery may remove only an uncommitted temp; it may never remove or replace a published target.

### 6.2 Typed failure and postcondition binding

The current generic exception branch treats nearly any `AtomicWriteError`, `OSError`, or `ValueError` as PASS for non-ATOMIC-01 cases. The correction must require the exact expected typed failure stage, exact operation evidence, and exact postconditions. A failure at the wrong operation is FAIL, not an acceptable rejection.

```text
ATOMIC_02_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
ATOMIC_04_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
ATOMIC_07_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
ATOMIC_09_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
ATOMIC_10_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
atomic_typed_failure_binding=CODE_FIX,EXPECTED_MATRIX_FIX,HARNESS_BINDING_FIX
renameatx_np_RENAME_EXCL_control=NO_FIX_REQUIRED
atomic_fix_timing=MANDATORY_BEFORE_P0_CORRECTION_FREEZE
```

## 7. P3 extractor and lineage analysis

### 7.1 LINEAGE-03

The harness returns PASS for `LINEAGE-03` without invoking the lineage validator. The corrected fixture must submit an explicitly disjoint two-segment request to the real strict lineage API. The API must reject segment cardinality other than one before producing an excerpt identity. A hard-coded PASS is prohibited.

```text
LINEAGE_03_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
```

### 7.2 MUTATION-01 and MUTATION-02

The current mutation branch merely compares two catalog values. It does not mutate a bound extractor manifest, does not invoke the wrapper gate, and does not prove that tool invocation remained zero.

The correction must create a canonical in-memory extractor manifest from the frozen real fields, change exactly one field per existing case, call the wrapper's pre-invocation authority gate, and require a typed identity mismatch. A frozen invocation counter must remain zero. The mutation cases must cover:

- wrapper/module or extractor binary/module hash change; and
- argument, dependency-inventory, or rules-manifest change.

```text
MUTATION_01_02_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX,HARNESS_BINDING_FIX
```

### 7.3 REPEAT-01 and REPEAT-02

The current nested loop starts four clean processes and performs one extraction in each. It does not test two executions within each of two processes. The existing repeat-worker role must accept a frozen run count of two and emit two separately hashed outputs/manifests from the same process. The harness must start exactly two isolated workers and compare all four derived byte streams and manifests.

```text
REPEAT_01_02_fix=CODE_FIX,EXPECTED_MATRIX_FIX,HARNESS_BINDING_FIX
```

### 7.4 PDF page separators and garbled text

The PDF wrapper only performs a partial form-feed check. It does not bind separator count and positions to the known synthetic page count. It also lacks a deterministic garbled-text rule beyond UTF-8 decoding and nonempty text.

The correction must freeze:

- exact native-text extractor arguments and reading-order mode;
- exact expected page count from the synthetic PDF recipe;
- one canonical page-separator byte convention and exact separator positions;
- rejection of invalid UTF-8, U+FFFD, NUL, and forbidden C0 controls other than the explicitly permitted tab, line-feed, and page separator;
- no OCR, parser switch, browser rendering, fallback, or manual repair.

Line-ending or whitespace transformations must be declared in the extractor manifest and included in its hash. Undeclared post-hoc normalization is prohibited.

```text
PDF_separator_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
PDF_garbled_text_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
```

### 7.5 HTML inline-text spacing

The current recursive emitter strips each text/tail node independently and concatenates adjacent inline chunks without a separator. A paragraph such as text–inline-element–text can collapse words.

The correction must use a deterministic token/whitespace state machine that preserves whether a source text-node boundary carried whitespace and emits exactly one ASCII space only when that boundary requires it. One existing HTML case must be revised to include nested inline text with leading/trailing whitespace and exact expected UTF-8 bytes; the 10-case cardinality remains unchanged.

```text
HTML_inline_spacing_fix=CODE_FIX,FIXTURE_FIX,EXPECTED_MATRIX_FIX
```

### 7.6 Extractor manifest and dependency binding

Checking only an `html5lib` version and one `__init__.py` hash, or only the `pdftotext` binary hash, is insufficient. Before any import or subprocess, the corrected wrapper/harness must bind:

- Python binary/version;
- wrapper raw hash;
- parser/extractor version and module/binary hash;
- complete imported distribution/dependency inventory hash;
- PDF dynamic-library inventory hash;
- arguments, charset, entity, visibility, whitespace, reading-order, page-separator, and garbled-text rules;
- relevant catalog case and expected-matrix row hashes.

Any mismatch stops before tool invocation.

```text
extractor_manifest_binding_fix=HARNESS_BINDING_FIX,CODE_FIX
P3_static_code_fixture_fixes_timing=MANDATORY_BEFORE_P0_CORRECTION_FREEZE
```

## 8. P4 capability-closure analysis

P4 cannot remain an empty phase. An empty result proves neither completeness nor closure and cannot implement the frozen five-gate plan.

P4 must be a bounded, non-case closure operation; it must not add a 58th synthetic case. Its canonical input must include:

- all frozen parent, corrected P0 authority, matrix, catalog, tool, code, and closed-world file-set hashes;
- exactly 57 unique case-result records and their evidence hashes;
- gate-order and stop-event evidence for P1, P2, and P3;
- HTTP request counts, transient lineage, atomic operation/fault/postcondition records, extractor invocation counts, manifests, repeat results, and read-coverage evidence;
- tool-availability and independently reviewed tool-lock status;
- the eight frozen candidate IDs, governance dependencies, version dependency, and `effective_T07_coverage=0`;
- the multi-blocker priority and ordering rules from the gate/readiness correction.

P4 must reject missing, extra, duplicate, out-of-order, unbound, or hash-mismatched evidence. It must produce:

```text
technical_capability_status
governance_gate_status
version_gate_status
blocking_reason_set
effective_readiness
P1_aggregate_status
P2_aggregate_status
P3_aggregate_status
P4_closure_status
audit_evidence_sha256
authority_bundle_sha256
real_C2B_execution_authorized=false
next_gate=SEPARATE_EXPLICIT_REAL_C2B_AUTHORIZATION
```

`blocking_reason_set` must preserve every confirmed applicable blocker in frozen order. An unrun downstream gate remains pending; it is not converted into a failure. Technical PASS cannot erase a rights blocker, and a governance blocker cannot erase technical failure evidence. `READY_FOR_LATER_C2B_EXECUTION` is allowed only after all applicable technical gates independently pass and no rights/version blocker remains.

P4's single prospective output is:

```text
P4_output=P4_capability_closure_v1.json
P4_output_count=1
P4_output_class=NEW_BOUNDED_CLOSURE_ARTIFACT
P4_output_publication=ATOMIC_NO_REPLACE_WITH_POST_WRITE_HASH
```

The closure artifact may record fail-closed results. Its existence never grants source access, admission, sealing, or real C2-B execution.

## 9. Tool-availability impact

Current frozen inventory states:

```text
python_status=AVAILABLE_INVENTORIED_NOT_EXECUTED
html5lib_status=UNAVAILABLE_NOT_INSTALLED
pdftotext_status=UNAVAILABLE_NOT_INSTALLED
renameatx_np_symbol_present=true
renameatx_np_runtime_capability_tested=false
```

The static code, fixture, matrix, and authority corrections do not require either missing extractor and can be designed and independently reviewed while the tools remain absent. Their absence must not be treated as a validator defect and must not trigger fallback selection.

Before an authorized P3 execution, a separate bounded tool-capability-resolution stage must either:

- freeze one reviewed `html5lib` distribution and its complete dependency inventory; and
- freeze one reviewed Poppler `pdftotext` binary, version, arguments, and dynamic-library inventory;

or remain fail closed. No installation or resolution occurs in this stage. If tool authority changes after a corrected P0 freeze, the affected tool lock, aggregate inventories, manifest, and normalized-self identities must be re-frozen and independently reviewed before P3.

At the present plan stage, the eight candidates remain `PENDING_PREFLIGHT_VALIDATION`. Only an actually authorized P3 gate may convert confirmed tool unavailability into `BLOCKED_EXTRACTOR_CAPABILITY`.

```text
html5lib_resolution=TOOL_CAPABILITY_RESOLUTION_REQUIRED
pdftotext_resolution=TOOL_CAPABILITY_RESOLUTION_REQUIRED
renameatx_np_runtime_test=NO_FIX_REQUIRED
tool_resolution_timing=LATER_SEPARATE_AUTHORIZED_STAGE_BEFORE_P3
fallback_allowed=false
```

## 10. Issue-to-fix matrix

| Issue | Static finding | Required class | Timing/disposition |
|---|---|---|---|
| A1 matrix/catalog/tool-lock substitution | no frozen raw-hash gate | `HARNESS_BINDING_FIX` | mandatory before corrected P0 freeze |
| A2 expected semantics ignored | expected fields do not determine verdict | `EXPECTED_MATRIX_FIX`, `HARNESS_BINDING_FIX` | mandatory |
| A3 mutable phase assignment | matrix gate column controls dispatch | `EXPECTED_MATRIX_FIX`, `HARNESS_BINDING_FIX` | mandatory |
| A4 secondary worker authority | repeat worker trusts caller paths | `HARNESS_BINDING_FIX` | mandatory |
| A5 unexpected `.DS_Store` | actual root has 21 files, governed set has 20 | `HARNESS_BINDING_FIX` | exact-set rejection mandatory; do not alter historical root |
| B1 HTTP-10 deficit/surplus | short-declared body can be truncated by library model | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| B2 TRANSIENT-01 | no single-fetch or actual writer handoff proof | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX`, `HARNESS_BINDING_FIX` | mandatory |
| B3 TRANSIENT-02 | exception accepted without persistence inventory | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| B4 TRANSIENT-04 | whitelist membership, not denied access/audit | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| B5 TRANSIENT-06 | no request counter or mutation-on-refetch | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| C1 ATOMIC-02 | existing target preservation not measured | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| C2 ATOMIC-04 | fault precedes real write operation | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| C3 ATOMIC-07 | fault precedes real directory fsync | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| C4 ATOMIC-09 | counter mutation is not verifier mismatch | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| C5 ATOMIC-10 | manual states, no process termination | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| C6 broad exception acceptance | wrong failure stage can pass | `CODE_FIX`, `EXPECTED_MATRIX_FIX`, `HARNESS_BINDING_FIX` | mandatory |
| C7 exclusive publication primitive | only `renameatx_np(...,RENAME_EXCL)` path | `NO_FIX_REQUIRED` | protect unchanged |
| D1 LINEAGE-03 | hard-coded PASS, validator bypassed | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| D2 MUTATION-01/02 | catalog inequality only | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX`, `HARNESS_BINDING_FIX` | mandatory |
| D3 REPEAT-01/02 | four processes × one run | `CODE_FIX`, `EXPECTED_MATRIX_FIX`, `HARNESS_BINDING_FIX` | mandatory |
| D4 PDF separator | incomplete count/position rule | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| D5 PDF garbled text | no deterministic control/replacement rule | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| D6 HTML inline spacing | node stripping concatenates inline words | `CODE_FIX`, `FIXTURE_FIX`, `EXPECTED_MATRIX_FIX` | mandatory |
| D7 extractor/dependency identity | partial module/binary binding | `CODE_FIX`, `HARNESS_BINDING_FIX` | mandatory |
| D8 missing HTML/PDF tools | frozen tools unavailable | `TOOL_CAPABILITY_RESOLUTION_REQUIRED` | later separate stage; remain fail closed |
| E1 P4 empty | no closure or aggregate readiness | `CODE_FIX`, `HARNESS_BINDING_FIX` | mandatory |
| E2 closure output | no bounded auditable closure object | `NEW_BOUNDED_CLOSURE_ARTIFACT` | future P4 execution only |

## 11. Protected controls

The correction must not weaken or replace:

```text
preflight_gate_count=5
preflight_gate_order=P0_TEST_ARTIFACT_FREEZE,P1_HTTP_AND_TRANSIENT,P2_ATOMIC_PERSISTENCE,P3_EXTRACTOR_DETERMINISM,P4_CAPABILITY_CLOSURE
synthetic_case_count=57
case_addition_deletion_merge_allowed=false
external_network_allowed=false
loopback_only=true
real_candidate_content_allowed=false
request_accept_encoding=identity
allowed_content_encoding=absent_or_identity
non_identity_content_encoding_result=PENDING
atomic_publication_primitive=renameatx_np_RENAME_EXCL_ONLY
OCR_allowed=false
tool_fallback_allowed=false
browser_rendered_DOM_allowed=false
manual_text_repair_allowed=false
candidate_count=8
effective_T07_coverage=0
real_C2B_execution_authorized=false
```

The historical P0 root, report, manifest, hashes, and the presently observed unexpected file remain read-only evidence. A correction must not rewrite history to make the current root appear clean.

## 12. Bounded correction architecture

The issues are repairable without adding an eighth component family, helper module, case, or fixture-file role. The bounded architecture is:

1. Create a new versioned P0 replacement root; do not modify the historical frozen root.
2. Retain the same 20 logical file roles and exactly 57 case IDs.
3. Correct the existing contracts, materializer, server/client, transient, atomic, HTML/PDF, lineage, repeat-worker, and harness roles as specified above.
4. Revise the existing catalog, expected matrix, and tool lock; regenerate the existing inventories and freeze manifest.
5. Enforce a closed-world 20-path set before any execution. OS metadata and every unlisted file cause failed-stop.
6. Subject the complete replacement root and correction freeze report to independent static review.
7. Resolve/freeze missing extractor tools only in a separate authorized stage; re-freeze affected authority hashes afterward.
8. Authorize P1–P4 separately. P4 produces one bounded closure artifact and still sets `real_C2B_execution_authorized=false`.

```text
repairable_within_original_20_file_role_architecture=true
additional_P0_source_or_helper_file_count=0
additional_synthetic_case_count=0
historical_P0_in_place_patch_allowed=false
prospective_correction_mode=VERSIONED_REPLACEMENT_NO_IN_PLACE_MUTATION
architecture_expansion_required=false
```

## 13. Prospective file-change budget

No prospective file is created by this plan. If a later correction implementation is explicitly authorized, its maximum budget is:

| Prospective group | Count | Responsibility/reason |
|---|---:|---|
| versioned corrected P0 root | 20 | same 20 logical roles; preserves historical freeze while replacing the complete authority set |
| correction implementation/freeze report | 1 | parent hashes, changed-role ledger, raw hashes, static review boundary, and readiness |
| extra helper/source/fixture role | 0 | not required and prohibited by this architecture |
| additional synthetic cases | 0 | existing 57 cases are repaired, not expanded |
| future P4 closure output | 1 | single canonical aggregate/audit/readiness artifact, created only during separately authorized P4 |

The replacement root may change up to all 20 bytesets because inventories and the freeze manifest must bind the corrected code, fixtures, matrix, and tool authority. This is a physical versioned replacement, not a 20-role architecture expansion.

Tool resolution may require one separately reviewed authority record or amendment, but it must bind into the existing `tool_lock.json` role and trigger re-freeze; it must not introduce a parser/extractor fallback module.

## 14. Execution prohibition

During this analysis:

```text
P0_module_import_count=0
P0_module_execution_count=0
synthetic_case_execution_count=0
socket_or_HTTP_execution_count=0
atomic_writer_execution_count=0
extractor_execution_count=0
fixture_materialization_count=0
tool_install_or_upgrade_count=0
DNS_or_external_network_access=false
candidate_page_or_body_access=false
environment_proxy_credential_secret_read=false
```

This plan is not an implementation authorization. No later actor may infer P1, P2, P3, P4, or real C2-B authority from it.

## 15. State unchanged

```text
P0_TEST_ARTIFACT_FREEZE=HISTORICAL_FROZEN_ARTIFACT_WITH_STATIC_BLOCKERS
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
HTTP_capability=NOT_PROVEN
transient_capability=NOT_PROVEN
atomic_no_replace_capability=NOT_PROVEN
HTML_extractor_capability=NOT_PROVEN
PDF_extractor_capability=NOT_PROVEN
effective_T07_coverage=0
```

All eight frozen candidates remain:

```text
technical_capability_status=NOT_RUN
governance_gate_status=AS_FROZEN_IN_BASE_PLAN
version_gate_status=NOT_CHECKED
blocking_reason_set=["PENDING_PREFLIGHT_VALIDATION"]
effective_readiness=PENDING_PREFLIGHT_VALIDATION
```

No candidate is admitted, sealed, verified, source-accessed, or authorized for execution by this plan.

## 16. File changes

Current stage change ledger:

```text
created_file_count=1
modified_existing_file_count=0
deleted_file_count=0
P0_artifact_change_count=0
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_synthetic_test_artifact_static_issue_analysis_and_bounded_correction_plan_v1.md
```

## 17. Identity and readiness

```text
material_id=DMSV_C2B_P0_STATIC_ISSUE_ANALYSIS_BOUNDED_CORRECTION_PLAN@v1
material_type=READ_ONLY_STATIC_ANALYSIS_AND_BOUNDED_CORRECTION_PLAN
static_issue_status=BLOCKING_ISSUES_CONFIRMED
bounded_correction_status=BOUNDED_CORRECTION_ARCHITECTURE_AVAILABLE
architecture_expansion_required=false
next_gate=INDEPENDENT_STATIC_REVIEW_OF_THIS_PLAN_ONLY
plan_normalized_self_sha256=b47aabc3e209b7f821e2efe6bae4a822309289d8712b2fcaed3423ca03939c0a
readiness=ready_for_independent_LightRAG_stage_C2_B_P0_static_issue_analysis_and_bounded_correction_plan_v1_review_only
```

Normalized-self rule: replace only the 64 hexadecimal characters in the unique `plan_normalized_self_sha256` field with 64 ASCII zeroes, preserve every other byte, and compute SHA-256.
