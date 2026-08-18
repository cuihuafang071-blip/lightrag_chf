# LightRAG Stage C2-B P0 corrected v2 tools-unresolved versioned replacement bounded correction and freeze

## 1. Executive result

The bounded corrected-v2 replacement was created and statically frozen at:

`results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/`

Final state:

```text
P0_corrected_v2_tools_unresolved=CREATED_AND_STATICALLY_FROZEN_PENDING_INDEPENDENT_REVIEW
exact_directory_count=3
exact_file_count=20
Python_module_role_count=11
total_case_count=57
additional_case_count=0
additional_module_role_count=0
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
real_candidate_access=false
real_C2B_execution_authorized=false
```

No historical P0 or corrected-v1 byte was modified. No created module was
imported or executed. No case, socket, HTTP request, writer, fork termination,
extractor, authorization record, token, tool installation, candidate access,
registry/KB/data change, model, or experiment was performed.

## 2. Pre-creation failed-stop inputs

All required frozen inputs independently matched before v2 creation:

| Input | Required and observed raw SHA-256 | Result |
|---|---|---|
| Authoritative reconciliation report | `310fa8ebfcd3708fd923a7ec226fe57ca9845b4be25b2363fdbba01f72a401c8` | MATCH |
| Corrected-v1 manifest | `e4064ceae5b431ddec7679cb0ddfb49d40b38472725607af2a9fdd3168c5f0b9` | MATCH |
| Corrected-v1 report | `97334df56520c3bbbacc4c2038e1e97f2d4ee6889656434246007dbc0f4876fb` | MATCH |
| Static issue plan | `518ad1bd38d70218f00f04eee96285ec00234a11cb30b2366a858ad34873ad15` | MATCH |
| Authority-boundary correction | `6024028261f27b8456e5a4566da8956725059caf3ea27796368f90a82f3f7a38` | MATCH |

The v2 root and this external report did not exist at the pre-creation gate.

The historical P0 and corrected-v1 roots were independently summarized before
and after the operation. Their byte and mode aggregates remained identical:

| Root | File-byte aggregate SHA-256 | Path/mode aggregate SHA-256 |
|---|---|---|
| Historical P0 | `9399822cda44d41db7bf0fd5c5428e7df316109cb53fc889b22a503e92901034` | `a2d6e35304661758fef6836ec62be44e402883ae0291c8e2d6af4cce7287fd95` |
| Corrected v1 | `20972720332692d9c4a96b4795ceae2ff30b649a6e7e94b70fb57e590c5b95f6` | `87a9ab7f801feeb56dfa6edbe1602afd5f9c43b2f79737c8591a0d8b3df1980d` |

## 3. Final closed-world identities

```text
exact_20_path_closed_world_set_sha256=58ef73778bcc1f32788c3a530ef6dd51121b565877a2e354a84aaf23ab98fbe9
replacement_manifest_raw_sha256=f89fff9ef474156740e88bb04a241bcd00a16ce6fa572e77e19b5fcbc4bb6e4d
manifest_normalized_self_sha256=fd8d0e028fed8c08513b2065eb73d17b745dc103bc7602399904b461806bdaad
executable_module_inventory_sha256=23b256421679b5a561ae1546999349d8ee3d357181bd6625322aa1b64a3f8d97
file_inventory_raw_sha256=5f147488c78b899523448bc14e324d18f5d9f4e432a4763f13e2aaaeed011a83
file_inventory_normalized_self_sha256=7beab7f43811c7ae5a74ea5dca2132f9992bf5bd8c70c08b7bb13bf7c05e80d4
expected_matrix_raw_sha256=1b1541e365cd7aba66b7dff06aca65eb3f87a9c0524a08fc5a13b5eddc78e525
fixture_inventory_raw_sha256=0ebb30091bca418366f9561e906b7e4d3ef51cd4767c8cbe1e3df6f354346415
fixture_catalog_raw_sha256=15f5f1e812550790d3f0150d3c64ad82cac8024a48dd0d48bf22a38614902517
tool_lock_raw_sha256=067e919789d8dffe16b9e9493433af2db9b98c3d77abec4847dc031bc355c4db
authority_bundle_sha256=70100b3b91fcf9d9a215d5df6f5108589bd6bbabe95c1bb8ce493a61b44c3bb2
root_file_byte_aggregate_sha256=3c49853776f5f8ca6d6ad5c41558423c97bbbfb273f749df0fb2783c518dada4
root_path_mode_aggregate_sha256=6f4aada8e141425acd07abbda11b4af85973a78015a6e4ed742c239f266ef196
```

The authority bundle uses schema `C2B_P0_AUTHORITY_BUNDLE_v2` and binds the
final raw manifest, raw file inventory, code inventory, fixture inventory,
matrix, catalog, tool lock, exact path set, authoritative reconciliation
report, corrected-v1 manifest/report, and both correction parents.

## 4. Exact payload inventory

| Relative path | Size | Raw SHA-256 or normalized self identity |
|---|---:|---|
| `README.md` | 3180 | `2fb1b48e3b725cc016811da81b0b09b0ef99ba67233fe9c02b2b463c7b69fad3` |
| `code/excerpt_lineage_read_coverage.py` | 3906 | `427915c19e94161a8b9b29fe842cd61764bfea58980054c22468d9ccdf34242c` |
| `code/html_extractor_wrapper.py` | 8280 | `3ab10d9b1548cd554b1779bb4439df264be4f3555d14169cd6c488b45f3c2814` |
| `code/identity_representation_client.py` | 8054 | `7880d5fa8f17c2724b5d247c659dc559f27fe4c9e7f8fb49f2e8d5b3c913d007` |
| `code/loopback_http_fixture_server.py` | 6235 | `3d7ed44c5d067bbfd24ff13d022aa9660fb43f5230b71c838b326b3f056469a5` |
| `code/macos_atomic_no_replace_writer.py` | 8761 | `c00f604182ccd53ce79ef1d52a3cea7933fb361f1e7f678cc514cab4be7a1be4` |
| `code/pdf_extractor_wrapper.py` | 5805 | `46393bfe9239fdc9e52414897c9f0a062b795625cb65ef3b958ec3d0d096af19` |
| `code/preflight_contracts.py` | 31980 | `4a0f84718d608c32e9bd977192ba9a9b73cac7ffe2bfbebc6c877bebc02707ed` |
| `code/preflight_harness.py` | 59451 | `25e41eef4644228d198c63a47674ab4d8c86e3a1f9c899e6363f8de58e11578c` |
| `code/repeat_extractor_worker.py` | 5004 | `520ddb7c0f55f7de1c9c19638d21d59f3156d7879ac7cbcfa03330710ff3267c` |
| `code/synthetic_fixture_materializer.py` | 5335 | `fc69850c1335cd92ca4b60bd651b534db20884e9d8d8d6f7d977a0f47590d493` |
| `code/transient_buffer_boundary.py` | 5915 | `5f49427d59b6f2c85b89b425fd534828ea4b5af74190d868e641825b1afab140` |
| `code_tool_inventory.tsv` | 1540 | `23b256421679b5a561ae1546999349d8ee3d357181bd6625322aa1b64a3f8d97` |
| `expected_results.tsv` | 7106 | `1b1541e365cd7aba66b7dff06aca65eb3f87a9c0524a08fc5a13b5eddc78e525` |
| `file_inventory.tsv` | 2284 | normalized `7beab7f43811c7ae5a74ea5dca2132f9992bf5bd8c70c08b7bb13bf7c05e80d4`; raw `5f147488c78b899523448bc14e324d18f5d9f4e432a4763f13e2aaaeed011a83` |
| `fixture_inventory.tsv` | 4682 | `0ebb30091bca418366f9561e906b7e4d3ef51cd4767c8cbe1e3df6f354346415` |
| `fixtures/synthetic_fixture_catalog.json` | 9571 | `15f5f1e812550790d3f0150d3c64ad82cac8024a48dd0d48bf22a38614902517` |
| `p0_freeze_manifest.md` | 8503 | normalized `fd8d0e028fed8c08513b2065eb73d17b745dc103bc7602399904b461806bdaad`; raw `f89fff9ef474156740e88bb04a241bcd00a16ce6fa572e77e19b5fcbc4bb6e4d` |
| `tool_inventory.md` | 2442 | `11aa322c9236410464cbc828786b9e348d43ed4327b80aaed137a5ac055fda88` |
| `tool_lock.json` | 2311 | `067e919789d8dffe16b9e9493433af2db9b98c3d77abec4847dc031bc355c4db` |

## 5. Authority semantics correction

The execution authority verifier now fails closed unless it independently:

1. enumerates exactly the frozen three directories and twenty files;
2. requires files `0444`, directories `0555`, regular single-link files, and
   no dotfile, symlink, hardlink, special file, case collision, or Unicode
   normalization collision;
3. verifies all eleven `code_tool_inventory.tsv` rows against actual module
   paths, sizes, and raw bytes;
4. verifies all twenty `file_inventory.tsv` rows against actual payload bytes,
   using explicit normalized-self rules only for the inventory and manifest;
5. recomputes every one of the 57 catalog-case canonical hashes and matches
   the fixture inventory;
6. validates matrix order, phase mapping, 57 unique assertion IDs, catalog,
   tool lock, manifest identities, and all five frozen parent hashes;
7. recomputes the final detached authority bundle.

Validating only the raw inventory files is no longer sufficient.

## 6. Central assertion registry correction

`CaseObservation` no longer has a case-supplied assertion-result field. Case
runners emit canonical evidence and an evidence hash.

A closed registry maps exactly the 57 matrix assertion IDs to 57 case-bound
deterministic predicates over:

- canonical observation evidence;
- the observed disposition;
- the canonical frozen fixture-parameter hash.

The evaluator rejects an unregistered assertion ID. There is no missing,
extra, default, or fallback registry entry. Only the central evaluator creates
`PASS` or `FAIL`.

## 7. PhaseResultBundle and early-stop correction

P1, P2, and P3 now return an immutable `PhaseResultBundle` containing:

```text
phase
authorization_identity
authority_bundle_sha256
ordered_case_results
attempted_case_count
stop_case_id
stop_reason
remaining_NOT_RUN_count
phase_result_set_sha256
phase_bundle_sha256
```

Every case result retains canonical evidence and `evidence_sha256`.

On the first central `FAIL`, no later case in that phase is dispatched. Every
remaining case is deterministically materialized as `NOT_RUN` with the stop
identity. A downstream phase is rejected unless its complete predecessor
bundle prefix exists and every predecessor result is `PASS`.

## 8. P4 trusted closure and candidate derivation

P4 no longer accepts caller-created result tuples or a caller-created
governance ledger. Its only result input is an ordered prefix of
`PhaseResultBundle` objects.

P4 verifies:

- phase order and exact phase case order;
- authority-bundle identity and authorization identity form;
- each evidence hash, result-set hash, and bundle hash;
- attempted count, first-failure identity/reason, and complete `NOT_RUN` tail;
- absence of downstream phase bundles after an upstream stop.

It fills every unexecuted downstream phase with `NOT_RUN`, yielding exactly 57
ordered `PASS`/`FAIL`/`NOT_RUN` results.

P1 and P2 writer identities and atomic-result evidence remain in the closure.
P2 must be fully `PASS`, and writer module identities must agree, before
`TECHNICALLY_READY` can be derived.

The candidate ledger is derived internally for exactly:

```text
C2A_CAND_0001
C2A_CAND_0002
C2A_CAND_0004
C2A_CAND_0005
C2A_CAND_0007
C2A_CAND_0008
C2A_CAND_0009
C2A_CAND_0010
```

Frozen derivation facts:

```text
rights_mapping_blocked=C2A_CAND_0002,C2A_CAND_0005,C2A_CAND_0009,C2A_CAND_0010
version_sensitive=C2A_CAND_0007
effective_T07_coverage=0
```

Technical status comes only from verified phase bundles. Blocking reasons and
effective readiness are deterministic outputs, not caller inputs.
`real_C2B_execution_authorized` is fixed to `false`.

## 9. Authorization truth boundary

Static authorization validation now binds:

- exact scope `P0_SYNTHETIC_PREFLIGHT_ONLY`;
- the exact phase/command pairs `P1_EXECUTE` through `P4_EXECUTE`;
- a closed `P0EXEC-...` token-ID format;
- a 64-hex SHA-256 token commitment and the actual opaque token bytes;
- either a parseable UTC expiry or `NO_EXPIRY_EXPLICIT`;
- independent-review status and every authority/parent identity.

This successor does not claim runtime single-use consumption:

```text
single_use_runtime_enforcement=NOT_IMPLEMENTED_NOT_AUTHORIZED
```

Any runtime single-use mechanism requires a later independent supervisor stage.
No authorization record or token was created here.

## 10. Tool and execution state

```text
html5lib_status=UNAVAILABLE_NOT_INSTALLED
pdftotext_status=UNAVAILABLE_NOT_INSTALLED
tool_resolution=DEFERRED
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
all_candidate_readiness=PENDING_PREFLIGHT_VALIDATION
```

No alternative tool was searched, selected, installed, or executed.

## 11. Changed identity set

Raw-byte comparison with corrected v1 gives exactly eight changed logical
files:

```text
README.md
code/preflight_contracts.py
code/preflight_harness.py
code_tool_inventory.tsv
file_inventory.tsv
p0_freeze_manifest.md
tool_inventory.md
tool_lock.json
```

The other twelve roles are byte-identical to corrected v1. No module role or
case was added.

## 12. Static validation performed

Allowed static checks completed:

- Python AST parse: `11/11 PASS`;
- JSON schema/closed-object parse: `PASS`;
- TSV field/count/uniqueness parse: `PASS`;
- exact 57-case matrix/catalog/inventory correspondence: `PASS`;
- exact 57-assertion closed-registry correspondence: `PASS`;
- no case-supplied assertion-result field: `PASS`;
- P4 phase-bundle-only signature and no caller governance ledger: `PASS`;
- early-stop full phase `NOT_RUN` construction: `PASS`;
- downstream phase prefix guard: `PASS`;
- candidate ID/frozen-fact deterministic derivation: `PASS`;
- authorization scope/phase/command/expiry/token static contract: `PASS`;
- forbidden parser/extractor/copy/replace/retry/manual fallback scan: `PASS`;
- exact path/type/link/collision/inventory/hash check: `PASS`;
- normalized-self and detached raw authority recomputation: `PASS`;
- final file mode `0444` and v2 directory mode `0555`: `PASS`.

One automatically present `.DS_Store` in the newly created v2 root was caught
by the pre-freeze closed-world check and removed before freeze. The final root
contains no dotfile and exactly twenty files. No historical path was affected.

## 13. File change ledger

| Change | Count | Scope |
|---|---:|---|
| New frozen v2 directories | 3 | v2 root, `code/`, `fixtures/` |
| New frozen v2 files | 20 | exact manifest path set |
| New external report | 1 | this file |
| Existing project files modified | 0 | none |
| Historical P0/corrected-v1 files modified | 0 | none |
| Authorization records/tokens created | 0 | none |
| Cases/tools/network/model/experiment operations | 0 | none |
| Git operations | 0 | none |

## 14. Gate and readiness

Corrected v2 is a static frozen successor pending independent review. It does
not authorize tool resolution, P1–P4, real candidate access, admission,
sealing, registry/KB/data changes, model selection, or experiments.

`ready_for_independent_LightRAG_stage_C2_B_P0_corrected_v2_tools_unresolved_versioned_replacement_review_only`
