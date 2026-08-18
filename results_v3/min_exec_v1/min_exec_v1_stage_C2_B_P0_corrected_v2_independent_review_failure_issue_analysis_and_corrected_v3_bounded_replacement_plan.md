# LightRAG Stage C2-B P0 corrected v2 independent-review failure analysis and corrected v3 bounded replacement plan

## 1. Executive conclusion and scope

Current and only stage:

`LightRAG_stage_C2_B_P0_corrected_v2_independent_review_failure_issue_analysis_and_corrected_v3_bounded_replacement_planning_only`

Corrected v2 remains an immutable, byte-valid frozen predecessor, but its
independent static semantic review failed. Its authoritative lifecycle state is:

`FAILED_INDEPENDENT_STATIC_SEMANTIC_REVIEW_RETAINED_AS_PREDECESSOR_EVIDENCE`

The failure is decisive. V2 must not be executed, modified, unfrozen, deleted,
or promoted. This report only analyzes the failure and specifies a bounded v3
replacement design. It creates no v3 directory, code, fixture, manifest,
authorization record, token, case result, or tool result.

## 2. Corrected v2 authoritative identity and failure status

### 2.1 Independently recomputed identity

| Evidence | Raw or aggregate SHA-256 |
|---|---|
| Latest authoritative reconciliation report | `310fa8ebfcd3708fd923a7ec226fe57ca9845b4be25b2363fdbba01f72a401c8` |
| Corrected-v1 manifest | `e4064ceae5b431ddec7679cb0ddfb49d40b38472725607af2a9fdd3168c5f0b9` |
| Corrected-v1 report | `97334df56520c3bbbacc4c2038e1e97f2d4ee6889656434246007dbc0f4876fb` |
| Static issue plan | `518ad1bd38d70218f00f04eee96285ec00234a11cb30b2366a858ad34873ad15` |
| Authority-boundary correction | `6024028261f27b8456e5a4566da8956725059caf3ea27796368f90a82f3f7a38` |
| Corrected-v2 manifest | `f89fff9ef474156740e88bb04a241bcd00a16ce6fa572e77e19b5fcbc4bb6e4d` |
| Corrected-v2 freeze report | `9530fbe959c717fe19dd48c75269ab4fb6f0438934aec0bd77c2f95d96121418` |
| Corrected-v2 file inventory | `5f147488c78b899523448bc14e324d18f5d9f4e432a4763f13e2aaaeed011a83` |
| Corrected-v2 authority bundle | `70100b3b91fcf9d9a215d5df6f5108589bd6bbabe95c1bb8ce493a61b44c3bb2` |
| Corrected-v2 root file-byte aggregate | `3c49853776f5f8ca6d6ad5c41558423c97bbbfb273f749df0fb2783c518dada4` |
| Corrected-v2 root path/mode aggregate | `6f4aada8e141425acd07abbda11b4af85973a78015a6e4ed742c239f266ef196` |

The v2 root still contains exactly three directories and twenty regular files,
with eleven Python module roles and 57 cases. Its frozen bytes and modes are
not disputed. What failed is the execution-semantic trust model.

### 2.2 Review disposition

The previous v2 freeze report's readiness is superseded only as a semantic
gate conclusion. It remains historical evidence of what was created. The
independent review failure establishes:

```text
static_closed_world_file_integrity=PASS
execution_semantic_independence=FAIL
phase_bundle_source_authenticity=FAIL
P4_trusted_input_boundary=FAIL
loaded_module_callable_provenance=FAIL
effective_execution_status=NONEXECUTABLE
```

No local successor exists or is created by this report.

## 3. Why `contract_facts` is still runner self-assertion

### 3.1 The apparent change

V2 removed the literal field name `assertion_passed` from `CaseObservation`.
However, `_observation()` accepts:

```text
contract_facts: Mapping[str, bool]
```

and copies those booleans into canonical evidence. The runner calculates these
booleans after comparing observed values with expected conditions.

### 3.2 The actual trust flow

The central predicate created by `_make_closed_predicate()` performs only:

1. type checks that `contract_facts` is a nonempty mapping of string keys to
   booleans;
2. case ID equality;
3. observed-disposition equality;
4. fixture-parameter hash equality;
5. `all(facts.values())`.

It does not reconstruct any HTTP, transient-memory, atomic-publication,
extractor, lineage, coverage, mutation, or repeat-case assertion from raw
observations.

Therefore the trust flow remains:

```text
runner observes -> runner compares with expectation -> runner emits bool(s)
-> central evaluator checks every emitted bool is true -> PASS
```

Changing one final boolean into a mapping of final booleans does not make the
assertion independent. `contract_facts` is semantically equivalent to
runner-supplied `assertion_passed`, even though it has a different shape and
name.

The fixture hash check also does not repair this problem. It proves which
fixture parameters were passed to the evaluator, but the generic predicate
does not use those parameters to recompute the substantive assertion.

## 4. Case classes that submit comparisons instead of centrally reusable raw observations

All 57 cases reach the shared `all(contract_facts.values())` decision. Some
also retain useful raw fragments, but no class supplies a complete closed raw
observation from which the central registry independently reconstructs the
case outcome.

| Case class | Case IDs | Runner-submitted comparison result | Missing central-recompute evidence |
|---|---|---|---|
| HTTP general | `HTTP-01`–`HTTP-09`, `HTTP-11`–`HTTP-14` | One `case_specific_observed_fact=bool(checks[case_id])` | Exact per-case response schema; raw request headers; complete response headers/status/entity bytes; redirect, framing, validator, cookie/cache, and peer-log fields required by each assertion |
| HTTP length mismatch | `HTTP-10` | `both_variants_pending`, `both_failures_are_length_mismatch`, `both_lengths_differ` | Closed raw response envelopes for both variants, including declared lengths, received bytes/lengths, termination/error state, and central disposition derivation |
| Transient accepted publication | `TRANSIENT-01` | Buffer hash, request count, published hash, and post-write comparisons are precomputed as booleans | Raw buffer metadata, approved-view bytes/hash, request log, writer inputs, syscall/publication record, and snapshots sufficient for central comparison |
| Transient rights block | `TRANSIENT-02` | `rights_gate_blocked`, empty/unchanged inventory, single-request booleans | Raw denial/audit event, before/after path entries, request records, and attempted access parameters |
| Transient capacity/mlock pending | `TRANSIENT-03`, `TRANSIENT-05` | `case_is_expected_pending` and inventory-unchanged boolean | Raw capacity, payload size, mlock result/error code, lifecycle events, and before/after snapshots |
| Transient denied field | `TRANSIENT-04` | Access-denied, audit-count, decision, and no-text booleans | Raw attempted field, returned/error record, full audit record, and buffer state |
| Transient no-refetch | `TRANSIENT-06` | Buffer-hash and single-request comparisons | Both available server representations, actual request log, selected bytes, and buffer metadata |
| Atomic normal | `ATOMIC-01` | `normal_case` and `post_write_verified` booleans | Raw writer steps, syscall results, file and directory fsync outcomes, target/temp snapshots, payload bytes/hash, and central postcondition derivation |
| Atomic two publishers | `ATOMIC-03` | Two-completed, one-success, and target-matches-winner booleans | Full per-publisher raw event streams, errno/stage records, target bytes/hash, and timing-independent central winner verification |
| Atomic termination | `ATOMIC-10` | Four precompared recovery booleans | V2 retains termination records, but central predicate never evaluates them; v3 must centrally inspect every stage, temp/target snapshot, and recovery event |
| Atomic failure variants | `ATOMIC-02`, `ATOMIC-04`–`ATOMIC-09` | `failure_stage_exact` and `postcondition_exact` | Raw injected fault, observed syscall/error stage, errno, before/after temp/target bytes and metadata, fsync/publication events |
| Lineage | `LINEAGE-01`–`LINEAGE-03` | `disposition_matches_case_contract` | Derived bytes, actual excerpt bytes, offsets/segments and exact validator error must be available; v2 stores hashes that cannot be resliced centrally |
| Coverage | `COVERAGE-01`–`COVERAGE-03` | `coverage_disposition_matches` | Total byte length, exact intervals, navigation terms, structural validation events, and central completeness/gap computation |
| HTML extraction | `HTML-01`–`HTML-10` | `extractor_disposition_or_bytes_match` and manifest-present boolean | Exact input bytes, charset observations, parser raw output bytes, hidden/inert traversal facts, invocation/error record, and centrally computed normalized output/disposition |
| PDF extraction | `PDF-01`–`PDF-07` | Same generic extractor comparison | Materialized PDF identity, process exit/stdout/stderr, extracted raw bytes, page separators, token order, garbling facts, and central expected-output comparison |
| Mutation | `MUTATION-01`, `MUTATION-02` | Mutation-rejected and zero-invocations booleans | Exact original/mutated manifests, field delta, verifier error, invocation event log, and ordering evidence showing rejection preceded invocation |
| Repeat | `REPEAT-01`, `REPEAT-02` | Process/run-count and all-records-identical booleans | Four complete per-run raw observation envelopes, their module/tool authority, process identities, outputs and hashes; aggregate counts/hash alone are not enough for central replay |

The problem is not that every evidence field is useless. The problem is that
the decisive comparison has already happened inside the runner and the
central predicate trusts the comparison result.

## 5. Why the 57 registry entries share one generic assertion

V2 constructs the registry with a comprehension:

```text
assertion_id -> _make_closed_predicate(case_id, expected_disposition)
```

All 57 entries are closures returned by the same factory. Their only
case-specific captured values are case ID and expected disposition. Their
substantive truth algorithm is identical: `all(facts.values())`.

Consequences:

- registry cardinality `57` is true, but semantic predicate diversity is not;
- assertion IDs do not bind to 57 independent evidence schemas;
- fixture parameters are hashed but not substantively interpreted;
- an arbitrary set of truthy runner facts is accepted without an exact
  per-case field set;
- unknown or omitted raw measurements cannot be detected;
- the registry cannot replay the assertion from evidence.

V3 may share low-level pure utilities, but every registry entry must bind an
explicit case predicate or an explicit immutable predicate specification with
an exact raw-evidence schema. A universal “all submitted facts are true”
predicate is prohibited.

## 6. Why `PhaseResultBundle` is self-consistent but not source-trusted

### 6.1 What v2 verifies

`verify_phase_bundle()` verifies:

- phase and ordered case IDs;
- result phase labels;
- equality to a supplied authority-bundle hash;
- that `authorization_identity` exists and has length 64;
- each evidence object's self-computed hash;
- attempted count and early-stop shape;
- result-set hash and phase-bundle hash.

These checks detect accidental corruption of a bundle after construction.

### 6.2 Why this is insufficient

All hashes are ordinary unkeyed hashes over fields supplied in the same
object. A caller can construct results, calculate matching evidence hashes,
calculate the result-set hash, and calculate the bundle hash. Internal hash
consistency is not proof that the authorized runner observed the evidence.

The 64-character authorization identity check validates formatting only. It
does not:

- revalidate the phase authorization record;
- bind allowed phase and command;
- bind record raw hash, token ID/commitment, scope, expiry, or independent
  review;
- prove that the identity was returned by the authorization verifier;
- bind a phase-execution receipt to the resulting bundle;
- prove which loaded code produced the bundle.

## 7. Semantic fields and reevaluation missing from `verify_phase_bundle`

For every non-`NOT_RUN` result, v2 does not independently rebind or recompute:

1. the matrix row and its canonical/raw identity;
2. `case_id -> phase -> component -> fixture_ref`;
3. assertion ID and the exact registered predicate identity;
4. fixture case canonical hash and exact fixture parameters;
5. the case-specific closed evidence-schema ID and exact field set;
6. raw observation canonical hash from the schema-normalized raw values;
7. runner module/callable provenance;
8. centrally derived observed disposition;
9. centrally computed predicate result;
10. expected disposition from the matrix;
11. final `PASS`/`FAIL` outcome;
12. expected-assertion text/hash;
13. result identity binding all preceding fields.

For `NOT_RUN` results, it also does not enforce a closed no-observation schema,
the allowed reason code, exact upstream stop identity, or prohibition on
assertion/evidence payload.

The verifier checks an existing `CaseResult`; it does not regenerate the
authoritative `CaseResult` from raw observation plus frozen authority.

## 8. P4 direct-entry and authorization-binding gaps

Two boundaries remain open:

1. `close_capability()` is directly callable with caller-provided
   `phase_bundles`, `P4_authorization_identity`, `authority_bundle_sha256`,
   and `matrix`. The authorization identity and authority hash are bare
   strings at this boundary.
2. The nominal `execute_phase(phase="P4")` path verifies P4 authorization, but
   accepts caller-provided `prior_phase_bundles`. Bundle verification then
   performs only the self-consistency checks described above.

Thus a caller can bypass the nominal P4 entry by calling `close_capability()`,
or can supply self-consistent fabricated bundles to the nominal entry. The
deterministic candidate-ledger logic downstream does not repair untrusted
technical inputs.

V3 must have one authorized public P4 entry. Its internal closure routine must
not accept naked authorization strings and must not be independently usable as
a trust-establishing API.

## 9. Loaded module and callable provenance gap

V2 correctly verifies the eleven frozen source files against
`code_tool_inventory.tsv`. That establishes artifact-byte identity.

It does not establish that the functions actually called are those bytes:

- `preflight_harness.py` performs ambient top-level imports by module name
  before `verify_authority_root()` runs;
- the imported functions are stored as callable objects;
- the code inventory verifier reads files under `artifact_root`, but does not
  compare each loaded module object's `__file__` to that path;
- it does not compare loaded module raw bytes, loaded `MODULE_ID`, or callable
  provenance with the inventory;
- it does not prove that dispatch-table callables are the verified module
  attributes;
- the repeat worker repeats ambient imports and has the same gap.

Therefore frozen file A can be valid while callable B, loaded from a different
path or replaced in memory, is executed. Checking selected sibling paths via
the harness's own `__file__` does not bind all eleven roles.

## 10. Corrected v3 trust architecture

V3 must preserve fail-closed behavior and separate four authorities:

```text
artifact authority
  = exact frozen files, inventories, matrix, fixtures, tools, parents

loaded-code authority
  = exact 11 loaded module objects and verified callable identities

observation authority
  = closed typed raw observation produced by an authorized runner callable

decision authority
  = central case predicate replay plus phase/P4 revalidation
```

No layer may accept the previous layer's conclusion in place of its evidence.

### 10.1 Runner output boundary

Runner output must be a closed typed `RawObservationEnvelope` containing only:

- case ID and evidence-schema ID;
- fixture-case canonical hash;
- runner module/callable provenance identity;
- raw observed measurements, bytes or byte hashes where the schema explicitly
  permits hashes, enumerated event/error codes, counters, ordered event logs,
  and snapshots;
- canonical raw-observation hash.

Runner output must not contain:

```text
passed
assertion_passed
matches_expected
contract_facts
expected_pending
postcondition_exact
disposition_matches_case_contract
coverage_disposition_matches
extractor_disposition_or_bytes_match
```

Equivalent expectation-relative booleans or labels are also prohibited.
Runner code must not read the matrix expected disposition, assertion text, or
central predicate result.

### 10.2 Closed evidence schemas

There must be exactly 57 case-to-schema bindings. Schemas may use shared
category primitives, but each case binding must specify:

- exact required and allowed fields;
- field types, bounds, normalization, order and canonical encoding;
- whether bytes or a hash plus independently available bytes are required;
- allowed raw event/error codes;
- runner role and callable provenance;
- fixture-field dependencies used by the central predicate.

Unknown, missing, duplicate, noncanonical, or expectation-relative fields are
a failed-stop.

### 10.3 Central assertion registry

The registry must bind:

```text
assertion_id
-> case_id
-> evidence_schema_id
-> predicate_id/version
-> deterministic predicate(raw_observation, fixture_parameters, matrix_row)
```

Every predicate must derive observed disposition and assertion truth from raw
evidence. The evaluator then compares the derived disposition with the frozen
matrix and creates the only authoritative `PASS` or `FAIL`.

The registry may call pure shared utilities such as byte equality, interval
coverage, ordered event validation, or file-snapshot comparison. It may not
consume runner-generated conclusion booleans.

## 11. V3 raw-observation requirements by case family

| Family | Minimum centrally reusable raw observation |
|---|---|
| HTTP | Request method/target/headers, complete status/header sequence, raw entity bytes or bound bytes plus length/hash, framing/redirect chain, connection termination, peer/request log |
| Transient | Representation bytes/hash/size, capacity, lock/mlock events and error codes, access attempts, complete audit records, request log, buffer lifecycle, publication inputs/events, before/after snapshots |
| Atomic | Payload identity, operation/fault injection identity, ordered writer/syscall/fsync/publication events, errno/stage, temp/target snapshots and bytes/hashes, publisher/process identities, termination/recovery records |
| HTML | Exact synthetic input bytes, HTTP/meta charset observations, tool manifest identity, invocation record, raw parser output bytes, traversal/visibility observations or deterministic parse representation, error code |
| PDF | Materialized PDF bytes/hash, tool manifest, process arguments/exit/stdout/stderr, extracted bytes, page separators, token order and garbling observations |
| Lineage | Derived bytes, submitted excerpt bytes, exact half-open offsets or segment list, validator raw error/event; central code performs the reslice and equality |
| Coverage | Total length, ordered intervals, navigation terms and raw validation events; central code computes overlap, gaps and completeness |
| Mutation | Original and mutated manifest bytes/canonical forms, exact field delta, verifier failure code, ordered invocation log |
| Repeat | Four complete child raw-observation envelopes, process/run identities, loaded-code/tool authority, outputs and hashes; central code compares them |

If a hash is used instead of bytes, the bytes must be available from another
hash-bound field within the same trusted input set. A hash alone must not make
central reconstruction impossible.

## 12. Phase bundle v3 and mandatory reevaluation

### 12.1 Phase result content

Each attempted case result must retain:

```text
case_id
phase
matrix_row_sha256
fixture_case_sha256
assertion_id
evidence_schema_id
predicate_identity
runner_callable_provenance
raw_observation
raw_observation_sha256
centrally_derived_disposition
central_predicate_result
outcome
case_result_sha256
```

`NOT_RUN` uses a separate closed schema with only phase/case identity, reason,
upstream stop identity and result hash.

### 12.2 Phase authorization evidence

A phase bundle must not reduce authorization to an arbitrary 64-character
string. It must bind independently verifiable evidence:

- detached authorization record bytes and raw hash/pin;
- phase, command, scope, expiry/no-expiry value, review status;
- token ID and token commitment;
- artifact and loaded-module authority identities;
- a supervisor-originated phase-execution receipt or equivalent trusted
  provenance binding the resulting phase-bundle hash.

The exact receipt mechanism belongs to the separately reviewed supervisor
boundary. Until it exists and passes review, phase execution remains
unauthorized.

### 12.3 `verify_phase_bundle_v3`

For each non-`NOT_RUN` result, the verifier must:

1. reverify artifact and loaded-module authority;
2. reverify phase authorization evidence, not a string shape;
3. reload and rebind the exact matrix row and fixture case;
4. validate the exact raw-observation schema;
5. verify runner callable provenance;
6. invoke the registered central predicate again;
7. independently derive disposition and `PASS`/`FAIL`;
8. compare every stored derived field with the recomputed value;
9. recompute case-result, result-set and phase-bundle hashes;
10. revalidate first-failure and complete `NOT_RUN` closure.

A bundle that is merely internally hash-consistent must fail.

## 13. Authorized P4-only entry

V3 must expose one public authorization-gated phase entry. For P4 it must:

- independently verify the P4 authorization record/capability;
- accept only phase bundles accompanied by their phase authorization and
  supervisor provenance evidence;
- call `verify_phase_bundle_v3` for every supplied phase;
- reconstruct missing downstream phases as closed `NOT_RUN` results;
- produce exactly 57 ordered results;
- preserve P1/P2 writer and atomic-dependent raw evidence;
- require P2 full `PASS` and writer identity equality before technical-ready;
- derive the candidate ledger from the verified results and frozen governance
  facts;
- keep `real_C2B_execution_authorized=false`.

Any internal closure helper must require a verifier-issued context object whose
fields are revalidated at the call boundary. It must not accept a naked P4
authorization identity, authority hash, matrix mapping, or unverified bundle
tuple as a trust source.

## 14. Loaded module and callable authority design

### 14.1 Inventory extension

`code_tool_inventory.tsv` must bind, for each of exactly eleven roles:

```text
module_role
module_name
relative_path
size_bytes
raw_sha256
MODULE_ID
required_callable_set
required_callable_set_sha256
callable_provenance_set_sha256
status
```

Callable provenance must at least bind module name, qualified name, exact
resolved code filename, first line, code-object identity/hash under the frozen
Python identity, defaults/keyword defaults where relevant, and callable-set
membership.

### 14.2 Controlled loading

V3 must not rely on ambient name-based imports for trusted execution. The
separately reviewed supervisor/loader must:

1. verify artifact bytes before import;
2. load from exact frozen paths under collision-resistant versioned module
   names, or prebind an explicit module object map;
3. reject preexisting conflicting `sys.modules` entries;
4. verify every loaded module's `__file__`, raw bytes, `MODULE_ID`, and
   required callable provenance;
5. pass the verified module/callable map to the harness;
6. ensure dispatch callables are object-identical to attributes of the
   verified modules;
7. repeat the binding in child/repeat-worker processes.

The bootstrap/root-of-trust loader itself must be part of the independent
supervisor review. V3 must fail closed when that loader authority is absent.

### 14.3 Single-use truth

V3 must retain:

`single_use_runtime_enforcement=NOT_IMPLEMENTED_NOT_AUTHORIZED`

Loaded-code and source-provenance binding must not be misrepresented as
single-use token consumption.

## 15. Properties from v2 that v3 must preserve

The following v2 properties are substantively useful and must remain:

- exact first-failure early stop;
- explicit `NOT_RUN` rows for the rest of the failed phase;
- downstream phase execution prohibition;
- P4 reconstruction of exactly 57 ordered statuses;
- exact eight-candidate allowlist;
- deterministic rights/version/T07 blocker derivation;
- P1/P2 writer identity retention and P2 gate;
- `real_C2B_execution_authorized=false`;
- tools unresolved and all phases `NOT_RUN` at freeze;
- no alternate parser/extractor/OCR/fallback;
- detached parent, manifest, inventory, matrix, catalog and tool identities;
- no claim of runtime single-use enforcement.

Preservation means revalidated behavior under the new trust model, not copying
v2 bytes or conclusions without review.

## 16. Expected v3 structure and cardinality

The bounded v3 target is:

```text
directory_count=3
file_count=20
Python_module_role_count=11
case_count=57
additional_case_count=0
additional_module_role_count=0
```

No new case or module role is presently justified. The necessary changes fit
within the existing roles and metadata files.

Any proposed cardinality change during implementation must stop before
creation and provide:

1. the exact new/removed path or case;
2. why none of the existing roles can carry the requirement;
3. predecessor and changed-identity impact;
4. updated closed-world and review implications;
5. separate project-lead authorization.

Without that authorization, cardinality is immutable.

## 17. V2-to-v3 per-file change plan

| Existing role/path | Planned v3 treatment |
|---|---|
| `README.md` | Replace v2 semantic claims with raw-observation, central-replay, phase-source, loaded-module and supervisor boundaries; preserve all NOT_RUN/tool truths |
| `code/excerpt_lineage_read_coverage.py` | Return raw slice/offset/interval observations and enumerated validation events only; remove any expectation-relative result from runner-facing APIs |
| `code/html_extractor_wrapper.py` | Expose raw tool availability, manifest, invocation, parse/output bytes and error observations; central registry derives disposition and expected-text equality |
| `code/identity_representation_client.py` | Preserve transport role but expose a closed raw request/response/framing/redirect envelope; no expected-case comparison |
| `code/loopback_http_fixture_server.py` | Produce closed raw request, peer, response-sequence and framing logs bound to case/run identity |
| `code/macos_atomic_no_replace_writer.py` | Emit ordered raw operation/syscall/fsync/publication events and snapshots; do not label an expected postcondition as satisfied |
| `code/pdf_extractor_wrapper.py` | Expose raw process/tool/output/page-separator/error observation; central predicate evaluates order, bytes and pending/reject conditions |
| `code/preflight_contracts.py` | Add 57 closed evidence-schema bindings, expanded code/callable inventory verification, controlled-loaded-module authority, verifiable phase authorization/receipt schemas, and v3 authority identities |
| `code/preflight_harness.py` | Remove `contract_facts` and equivalents; implement exact registry binding, central disposition/outcome derivation, phase-result replay, trusted P4 entry, and deterministic closure |
| `code/repeat_extractor_worker.py` | Use controlled module map and independently reverify loaded-code plus phase authorization; return four complete raw run envelopes without precomputed equality |
| `code/synthetic_fixture_materializer.py` | Return closed raw materialization identity and event evidence; bind its loaded callable; no assertion result |
| `code/transient_buffer_boundary.py` | Expose raw memory-lock, capacity, access, audit, lifecycle and zeroization observations with closed error codes |
| `code_tool_inventory.tsv` | Extend to exact module path/size/raw hash, `MODULE_ID`, callable set and callable-provenance identities for all eleven roles |
| `expected_results.tsv` | Preserve 57 IDs/order; add or version-bind `evidence_schema_id` and `predicate_identity`; expected disposition remains central-only input |
| `file_inventory.tsv` | Regenerate for the complete v3 twenty-file payload with raw/normalized-self rules |
| `fixture_inventory.tsv` | Preserve 57 IDs; regenerate only if catalog bytes change, with all canonical case hashes rebound |
| `fixtures/synthetic_fixture_catalog.json` | Preserve synthetic-only 57 cases; add only raw expected parameters genuinely required for central replay, never runner result fields |
| `p0_freeze_manifest.md` | Bind v2 predecessor manifest/report, this failure-analysis plan, changed identities, exact structure, extended inventories, registry/schema identities, all NOT_RUN/tool/single-use truths |
| `tool_inventory.md` | Preserve unavailable-tool facts and record that no tool was installed or tested; update only version-specific governance identity |
| `tool_lock.json` | Preserve `html5lib`/`pdftotext` unavailable and tool resolution deferred; rebind wrapper hashes/manifests if wrapper bytes change |

Because controlled loading may require removal of ambient cross-module imports,
all eleven Python files must be reviewed for change even if some final raw
bytes can remain identical. The final changed/unchanged set must be computed,
not assumed.

## 18. Blocker-to-repair mapping

| Decisive v2 blocker | Required v3 repair | Proof required at static review |
|---|---|---|
| Runner submits `contract_facts` booleans | Closed typed raw observation only; ban conclusion fields and expectation access in runners | AST/data-flow scan plus 57 schema table |
| Generic `all(facts.values())` registry | Exact assertion→case→schema→predicate binding; central predicate uses raw evidence and fixture/matrix | 57-entry registry inventory; no fallback/factory truth aggregation |
| Phase verifier checks self-hashes only | Re-evaluate every attempted result from raw observation; independently derive disposition/outcome | Static call graph showing mandatory replay and all field rebindings |
| Authorization identity length-only check | Reverify raw phase authorization evidence and supervisor receipt; bind phase/command/scope/token/authority | Closed authorization/receipt schema and verifier data flow |
| Caller-provided bundles accepted | Accept only bundles with independently verified phase provenance; reject internally consistent fabrication | P4/phase signatures and negative static construction analysis |
| Direct `close_capability()` string trust | Single public authorized P4 entry; internal closure receives revalidated verifier context only | Export/signature/call-graph audit |
| Frozen files not bound to loaded modules | Controlled path loader and 11-role live module/callable provenance verification | Inventory schema plus `__file__`, raw hash, `MODULE_ID`, callable identity checks |
| Repeat child repeats ambient imports | Child process independently verifies exact loaded module/callable set and authorization evidence | Worker static call graph and inventory coverage |

## 19. Independent static acceptance matrix for v3

| Gate | Static acceptance requirement | Fail condition |
|---|---|---|
| Parent/freeze | New root only; v2 and earlier roots byte/mode unchanged; predecessor hashes exact | Any in-place edit or parent mismatch |
| Cardinality | Exactly 3 directories, 20 files, 11 module roles, 57 cases | Any unexplained delta |
| Runner vocabulary | No `passed`, `matches_expected`, `contract_facts`, expected-relative booleans or aliases in observation schemas/runner outputs | Any runner conclusion field |
| Runner data flow | Runner functions cannot read matrix expected disposition/assertion/predicate outcome | AST dependency from expected data to observation |
| Evidence schemas | Exactly 57 closed case bindings; exact fields/types/canonicalization; no fallback | Missing/extra/open schema |
| Registry | Exactly 57 assertion IDs, each bound to case/schema/predicate identity | Shared generic truth aggregation or unregistered fallback |
| Predicate semantics | Predicates consume raw evidence plus fixture/matrix and derive disposition/truth | Trust in runner comparison |
| CaseResult | Matrix, fixture, schema, predicate, provenance, raw observation, derived fields and result hash all bound | Any unbound semantic field |
| Phase replay | Every non-NOT_RUN case is schema-validated and centrally reevaluated during phase verification | Verification only compares stored fields/hashes |
| NOT_RUN | Separate closed schema; exact reason/stop chain; no assertion observation | Arbitrary NOT_RUN payload or gap |
| Phase authorization | Raw record/pin, phase/command/scope/expiry/token commitment, artifact/module authority and supervisor receipt reverified | Length-only or caller string trust |
| Bundle source | Phase bundle hash bound to independently verified execution provenance | Self-consistency alone accepted |
| P4 entry | One authorization-gated public entry; no direct naked-string closure path | Callable bypass exists |
| P4 closure | Exactly 57 ordered statuses; missing downstream phases deterministically NOT_RUN | Partial or caller-selected result set |
| Writer gate | P1/P2 raw writer identity and atomic evidence retained; P2 full PASS and identities equal before technical-ready | READY without both conditions |
| Candidate ledger | Exact eight IDs; rights/version/T07 facts and readiness derived internally | Caller-supplied blocker/readiness |
| Loaded modules | All 11 module `__file__`, raw hash, `MODULE_ID`, callable set/provenance match inventory | Any ambient/shadowed/unbound callable |
| Child process | Repeat worker repeats loaded-code and authorization verification | Parent-only trust |
| Tool truth | Both tools unavailable, resolution deferred, no result | Availability or execution claim |
| Single-use truth | Exact `NOT_IMPLEMENTED_NOT_AUTHORIZED` status | Claim of implemented consumption |
| Static-only review | AST, JSON/TSV, path/mode/hash and forbidden-flow scans only | Import, execution, socket/tool/case access |

Independent review must fail if a design passes cardinality/hash checks but
still permits a caller or runner to manufacture the decisive semantic truth.

## 20. Bounded v3 implementation sequence

If this plan is independently approved, a separately authorized v3 creation
stage should:

1. rehash this plan, v2 manifest/report, reconciliation report and both
   correction parents;
2. failed-stop if the v3 root/report exists or any predecessor root changed;
3. freeze the exact v3 evidence schemas and loaded-module/callable inventory
   schema before code editing;
4. refactor helper roles to raw-observation APIs;
5. implement central predicates and eliminate runner expectation access;
6. implement phase replay and authorization/source provenance verification;
7. close the single authorized P4 path;
8. regenerate inventories, manifest and authority bundle;
9. run only allowed static AST/schema/path/hash scans;
10. freeze files `0444`, v3 directories `0555`;
11. create one external freeze report and stop for independent review.

This sequence does not authorize any phase execution or tool resolution.

## 21. Explicit non-execution boundary

This analysis did not and does not authorize:

- v3 directory or code creation;
- importing any project module;
- running any of the 57 cases;
- socket, HTTP, writer, fork, termination, parser or extractor activity;
- tool installation, upgrade, substitution or discovery;
- authorization record, token, receipt or capability creation;
- real candidate or source access;
- C2-B verification, admission, sealing, source-registry or KB/data changes;
- publication-grade rebaseline, model selection, API execution or experiments;
- Git mutation.

Tool and phase truth remains:

```text
html5lib_status=UNAVAILABLE_NOT_INSTALLED
pdftotext_status=UNAVAILABLE_NOT_INSTALLED
tool_resolution=DEFERRED
P1=NOT_RUN
P2=NOT_RUN
P3=NOT_RUN
P4=NOT_RUN
single_use_runtime_enforcement=NOT_IMPLEMENTED_NOT_AUTHORIZED
real_C2B_execution_authorized=false
```

## 22. Readiness

The v2 failure is fully analyzed and a bounded, reviewable v3 replacement plan
is defined. No implementation is included.

`ready_for_GPT_independent_review_of_corrected_v3_bounded_replacement_plan_only`
