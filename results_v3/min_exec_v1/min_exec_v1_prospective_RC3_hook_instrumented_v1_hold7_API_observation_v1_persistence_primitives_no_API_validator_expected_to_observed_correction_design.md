# RC3 no-API validator expected-to-observed correction design

## 1. Stage and closed scope

```text
task=RC3 no-API validator expected-to-observed correction design
stage=prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_expected_to_observed_correction_design_only
goal=freeze_one_minimal_statically_reviewable_expected_to_observed_correction_contract
python_creation_or_modification=prohibited_in_this_stage
validator_or_case_execution=prohibited
AST_or_compile_or_import=prohibited
STOP_AFTER=this_design_document
```

This stage creates only this design document. It does not modify the validator, persistence module, runner, or any existing file; create a source-correction note, root, case, JSON artifact, receipt, or temporary directory; use a provider/API/network/retrieval/generation path; or enter source correction, static review, or execution.

The sole output path was absent at the initial gate. Read-only work was limited to exact-path `stat`, `shasum`, Git status/diff checks, `rg`/`sed`, and standard-library text handling. No AST, compile, import, `exec`, validator, case, test, failure injection, environment/configuration/secret/endpoint read, or project code execution occurred.

## 2. Frozen input gate

All eleven exact-path frozen inputs matched before this document was created.

| Identity | Exact path | Required and observed SHA-256 |
|---|---|---|
| validator | `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py` | `05c39be4fd459f9b5300ae4941b172acd12e5e4e6dcc7ffe2e1a88dbb35a7cd9` |
| validator static review | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_static_review.md` | `b04a44304df349ac30b5b2489ce43ce0e73d98ffec1f35a23cdf2603e6e7fbb6` |
| implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_implementation_note.md` | `a2174ae8cf95ee1b9039c1242a9a13970fe000cbf424cec2ed7bdb299e8f4527` |
| validator design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_design.md` | `1d49e53f77970ae7709ce2efded8fbb79771eb5367222a3621fe87b7954250cf` |
| corrected persistence module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` |
| source correction note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_source_correction_note.md` | `6b985bf038b025e0745cf700e775ca11b429b97c048dbeed634f73d272a7a2d9` |
| complete static review v3 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v3.md` | `99ecdcc9cec66a0bc61940daa7fdb29a02207098977b538d9f38016633d6edba` |
| exception-mapping correction plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_correction_plan.md` | `b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17` |
| directory-fsync clarification | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_directory_fsync_error_contract_design_clarification.md` | `abb2dcc404c79fb96834b78506dc4306f83077faf2b67531fccb1b672ee72a2a` |
| interface/module-boundary Correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` |
| runner raw-byte identity input | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` |

Any mismatch or pre-existing output would have required `prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_expected_to_observed_correction_design_failed_stop` without creating this file.

## 3. Frozen defect and correction boundary

The frozen defect is limited to the validator's observation plumbing:

- `_success_observation()` and `_error_observation()` assign `spec.expected_visible_prefix` to an observed field.
- `_validate_primary_observation()` assigns `spec.expected_owner_state`, `spec.expected_provider_state`, `spec.expected_sink_state`, `spec.expected_acknowledged`, and `spec.expected_injection_target_hits` to the primary observed object before comparing that object with expected.
- `_closed_case_observation()` assigns four lifecycle fields from `spec.expected_*` to serialized `observed`.
- `_expect_same_local_exception()` assigns the manifest's expected local tag instead of deriving the tag from the caught object's actual closed local class.
- The unexpected-failure branch writes an all-null observed lifecycle/visibility record rather than serializing the safely captured actual partial state.

The correction removes only this expected-to-observed data flow. It does not redesign case actions, expected values, persistence behavior, filesystem fault actions, or output formats.

## 4. Independent runtime observation model

The later source correction must add frozen internal immutable structures equivalent to the following contract. Exact class names are frozen; field order is frozen. These are validator-internal runtime objects and do not change an artifact schema.

```text
SampleRuntimeObservation
  sequence: int
  sample_id: str
  provider_state: str
  sink_state: str | null
  callback_acknowledged: bool

InjectionRuntimeObservation
  callable_name: str | null
  total_calls: int
  target_matches: int
  injected_actions: int
  aggregate_delta: int

RuntimeObservation
  exception_class: str | null
  code: str | null
  phase: str | null
  commit_state: str | null
  propagated_local_exception_tag: str | null
  visible_prefix: str
  owner_activation_state: str | null
  provider_state: str | null
  sink_state: str | null
  callback_acknowledged: bool | null
  injection_target_hits: int
  owner_failure_code: str | null
  owner_failure_phase: str | null
  owner_failure_commit_state: str | null
  owner_provider_terminal_code: str | null
  sample_observations: tuple[SampleRuntimeObservation, ...]
  visible_entries: tuple[str, ...]
  visible_conditions: tuple[str, ...]
  injection: InjectionRuntimeObservation
```

All structures must be frozen/slot-backed dataclasses. Construction must use only caught runtime objects, `owner.lifecycle_view()`, no-follow path observations, actual publication receipts/milestones, actual `InjectionRecord` values, and actual operation-counter deltas. They must not accept an expected value as an observed-field argument.

`CaseContext` may be extended only with validator-local capture slots for the actual owner/layout, last actual publication receipt, and restored injection snapshot. An `ObservationSourcePlan` may be added for each case, but it is closed to subject selection: case ID, visibility domain/path roles, lifecycle scalar selector (`1`, `2`, or `ALL7`), and permitted case-owned additional path roles. It must contain no expected exception, state, prefix label, Boolean, or hit count.

## 5. Absolute prohibition on self-certification

The corrected source must satisfy all of these mechanically reviewable rules:

1. No actual-observation constructor, collector, reducer, serializer, or first-failure observed builder may read `spec.expected_*`.
2. No `spec.expected_*` value may be assigned to an `observed`, `actual`, `RuntimeObservation`, lifecycle, visibility, exception, local-tag, or injection field.
3. No expected value may be passed as an argument to an actual-observation producer.
4. No expected value may select an actual state value or an actual prefix label.
5. No observed field may be a constant merely because the case manifest expects that constant.
6. No comparison may compare expected with a value derived from the same expected object.
7. `spec.expected_*` may occur only in `_case_expected_object`, `_case_manifest_entry`, and explicit comparison/assertion expressions. Existing per-case comparison helpers may retain it only on the expected operand. It may not occur in `_success_observation`, `_error_observation`, `_capture_runtime_observation`, `_capture_lifecycle_observation`, `_derive_visible_prefix`, `_closed_case_observation`, or the observed side of `_first_failure_object`.

The correction note must include an exact textual search inventory of every remaining `spec.expected_` occurrence and classify each as `manifest_expected` or `comparison_expected`. Any third classification is a failed-stop.

## 6. One frozen null semantic

For every primary field, an expected value of JSON/Python null has exactly one meaning:

```text
expected null = this field is not required to participate in the primary expected-vs-actual comparison for this case
```

It does not mean “copy null into observed,” “do not observe,” or “actual must be null.” Actual observation is always recorded when its runtime subject exists:

- if an owner exists, activation, owner-failure fields, and all seven sample lifecycle rows are recorded even where the corresponding expected scalar is null;
- if the selected sample has a real null sink state, actual sink state is null;
- if no owner was constructed, owner/sample scalar fields are actual null and `sample_observations` is empty;
- actual exception fields are null only when no exception was caught or the caught local exception has no persistence code/phase/commit;
- actual local tag is null only when no recognized local exception object was caught;
- actual injection fields are integers even for non-injection cases.

The comparator iterates the eleven primary fields. A non-null expected value requires exact type-and-value equality with independent actual. A null expected value is skipped only by the primary comparator; actual is still serialized. This does not weaken the pre-existing action contract: `_expect_persistence_error()` must continue exact checking of actual class/code/phase/commit, including an expected null commit state; no-exception actions must still return normally; `_expect_same_local_exception()` must still require object identity. Thus the frozen null meaning changes no case action or expected contract.

## 7. Lifecycle capture and scalar reduction

Every case that constructs an owner must register that exact owner in `CaseContext`. `_capture_lifecycle_observation(owner)` calls the public `owner.lifecycle_view()` exactly once after case action completion and after injection restoration, and captures:

- `activation_state.value`;
- actual owner failure code, phase, commit state, and provider terminal code, each null only when the view contains null;
- all seven samples in frozen sequence/sample-ID order, with actual provider state, actual sink commit state or null, and actual acknowledgement Boolean.

No private session field may substitute for lifecycle state. Private session access already frozen for isolated case actions remains an action detail only.

The matrix freezes a scalar selector:

- `S1`: scalar provider/sink/ack fields come from sample sequence 1.
- `S2`: they come from sample sequence 2; used only by B004, whose attempted identity is sequence 2.
- `ALL7`: all seven sample rows must be present with exact frozen identities, and each of provider state, sink state, and acknowledgement must be identical across all seven before a scalar common value is emitted. C001 and F007 use `ALL7`; checking sample 7 alone is prohibited.
- `NONE`: no owner exists; owner and scalar sample fields are actual null and no lifecycle call is made.

All owner-present cases retain all seven `sample_observations` regardless of which scalar selector is used. Existing action-specific owner failure assertions remain and may not be weakened.

## 8. Actual visible-prefix derivation

`visible_prefix` must be returned only by `_derive_visible_prefix(actual_visibility)` after a no-follow observation of the actual case-local subject. The function must not accept a `CaseSpec`, expected prefix, or expected entry set. It consumes only the source plan's path roles, `lstat`/`scandir(..., follow_symlinks=False)` facts, exact relative names, object kinds, inode relations, actual caught commit state, actual publication receipt, and actual raw-binding integrity result.

### 8.1 Standard subject

For the planned run subject under `case/base`, the unique labels are derived as follows:

- `Q0`: no valid planned run directory and no durable module child. Matrix-listed collision/symlink roles are recorded in `visible_conditions`, never hidden.
- `R0`: a real runner-owned run directory with no durable `run_opened.json`/sample event, or a matrix-listed early run-slot/event residual with no durable module event; its exact kind/residual is recorded as a condition.
- `E0`: actual real `events/` plus actual regular `run_opened.json`, no temp, and no sample final.
- `I1`: `E0` plus actual sample-1 real directory and regular durable `01_intent.json`, no invoking/terminal/post temp or final.
- `V1`: `I1` plus actual regular durable `02_invoking.json`, no terminal/post artifact.
- `RR1`, `PF1`, `PU1`: `V1` plus exactly the corresponding actual regular terminal, with competing terminals/temps absent unless the matrix explicitly registers the actual addition.
- `ACKn`: exact samples 1 through n each have actual regular intent/invoking/returned-raw/post-controller finals, no temps or competing terminals, and the captured lifecycle for every included sample is `callback_acknowledged`; later samples are unstarted and absent.
- `RR1*`: the actual returned-raw role is present but fails actual no-follow regular-file, full-file hash, canonical payload hash, request binding, or raw-answer integrity. The failing actual fact is recorded in `visible_conditions`; a case ID or expected label alone cannot produce `RR1*`.

### 8.2 Generic/directory subject

- `GT`: actual regular owned temp exists and final is absent.
- `GL`: actual temp and final are regular and the same inode; actual caught commit state is `final_link_published`; first parent fsync is not confirmed.
- `GDT`: actual temp and final remain after actual first parent-fsync confirmation; cleanup is incomplete.
- `GD`: actual final is regular, temp is absent, and an actual success receipt or actual cleanup-fsync failure path proves first parent-fsync confirmation and completed unlink.
- Generic `Q0`: neither generic temp nor final is present; any matrix-listed collision/symlink remains an explicit condition.
- Directory-helper `Q0`: label applies to the generic module-prefix vocabulary only; actual target absence/presence and kind are always an explicit condition.

Any inventory not mapping uniquely to one label plus exactly the matrix-listed conditions is an unexpected validator failure. Unknown names, unexpected temps, extra terminals, wrong object kinds, or ambiguous mappings may not fall back to an expected label.

### 8.3 Required additional conditions

Symlink, collision, duplicate raw identity, competing terminal, residual temp, corrupt raw binding, optional B008/B009 events residual, and directory-helper visible-target facts are independently read and compared exactly with the matrix. Artifact paths remain relative and no symlink is followed.

## 9. Injection and exception observation

For every injection case, `_assert_injection()` must snapshot the restored actual `InjectionRecord` into `CaseContext`; it must not construct a count from expected. The runtime invariant is:

```text
total_calls >= target_matches
target_matches == injected_actions
target_matches == per-case aggregate injection_target_hits delta
callable_name is the actually patched persistence.os attribute
wrapper is restored before observation capture
```

The primary `injection_target_hits` is the actual `target_matches`. It is then compared with the non-null manifest expected count. Non-injection cases must have actual null callable name and all four integer counts equal zero. Existing exactly-once target comparisons remain; failure actions and targets do not change.

Persistence exception fields continue to come only from the caught `PersistencePrimitiveError` object: actual class name, `.code.value`, `.phase.value`, and actual `.commit_state.value` or null. Local provider exceptions must remain the exact preconstructed object by identity. The local tag is derived by a closed actual-type table (`LocalDefinitiveError` -> `definitive`, and likewise timeout/cancellation/connection/acknowledgement/unclassified); it may not be copied from the manifest. B008 uses the actually caught second-call concurrency error as primary and retains the actual first-thread error as detail; B009 uses the actually caught inner reentrant error as primary and the actual outer error as detail; B011 uses the actually caught later latched error as primary and retains the actual first missing-run error as detail. No exception text, repr, or traceback is added.

## 10. Corrected function responsibilities

`_validate_primary_observation(spec, actual)` must:

1. require `actual` to be the exact runtime observation type;
2. build expected only with `_case_expected_object(spec)`;
3. read all eleven primary values only from `actual`;
4. skip only expected-null fields under section 6;
5. compare every non-null expected field with exact type and value;
6. enforce matrix lifecycle selector, visible conditions, injection consistency, and closed field set;
7. return no replacement or rewritten observation.

`_closed_case_observation(actual, case_directory, operation_delta)` must:

1. accept no `CaseSpec` and no expected object;
2. serialize the eleven primary fields only from already validated `actual`;
3. use the actual operation delta and actual artifact refs;
4. preserve the existing closed observed artifact schema exactly;
5. never re-read runtime state and never fill from expected.

`_success_observation()` may retain its existing call signature for minimal call-site change, but it may use `spec` only for a stable case ID/detail label; it returns an actual no-exception outcome with null exception fields and no visibility/lifecycle values. `_error_observation()` may retain its signature but may only carry values already extracted from an actual caught object. Central capture completes visibility/lifecycle/injection after dispatch. Neither helper may read any `spec.expected_*`.

## 11. First-failure actual-state contract

After the first unexpected result and after any injection `finally` restoration, `_run_cases` must attempt exactly one read-only partial runtime capture from the registered actual subjects. The failed case's `observed` object is serialized from that partial actual capture, not an all-null expected-shaped template. A field is null only if its runtime subject truly does not exist or safe capture failed before that field became observable. The stable first failure may identify unavailable fields by validator-owned assertion/category outside the closed observed object; it may not insert expected values.

`_first_failure_object()` may retain the expected side from `_case_expected_object(spec)`, clearly under `expected`. Its `observed` side must come only from the actual runtime observation or sanitized caught unexpected exception class/state. It must not copy expected values, exception text, repr, traceback, absolute path, or environment data. The first failure still stops dispatch and the remaining suffix remains `NOT_RUN`.

## 12. Complete 99-case observation-source matrix

This matrix is normative. Every row covers all eleven primary fields.

Legend:

- Exception columns are `EC` (exception_class), `CD` (code), `PH` (phase), `CM` (commit_state), `LT` (propagated_local_exception_tag).
- `N` means actual no-exception/null value from the completed action outcome, never a manifest fill.
- `P` means the corresponding value is extracted from the actual caught persistence exception; existing helper comparison remains exact, including actual-null commit.
- `L` in `EC` means actual caught local class name; `T` in `LT` means tag derived from the actual local class after object-identity verification. Its `CD/PH/CM` are actual null (`N`).
- `V` names the actual subject and required derived label/conditions. `S` is the standard run/event subject, `G` the generic publisher subject, `D` the directory-helper subject, and `C` case scaffolding/collision paths. Every label is derived under section 8 and compared with the manifest's non-null expected prefix; conditions are independently required.
- `O` is actual owner activation plus actual owner-failure fields from one `lifecycle_view()`; `-` means no owner exists and actual lifecycle fields are null.
- `PS`, `SS`, and `AK` are actual provider, sink, and acknowledgement scalars selected from the same captured seven-row lifecycle: `1` = S1, `2` = S2, `A` = ALL7, `-` = no owner. Expected-null primary fields are skipped but these actual values remain recorded.
- `I0` means actual no-wrapper/null-name and four zero counts. `I1` means actual restored InjectionRecord plus actual aggregate delta under section 9. Both compare actual hit count with expected 0/1.

| Case | EC | CD | PH | CM | LT | V: actual subject -> label and required condition | O | PS | SS | AK | I |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A001 | N | N | N | N | N | C -> Q0; no planned run path | - | - | - | - | I0 |
| A002 | P | P | P | P | N | C -> Q0; relative base creates nothing | - | - | - | - | I0 |
| A003 | P | P | P | P | N | C -> Q0; lexical-dotdot base creates nothing | - | - | - | - | I0 |
| A004 | P | P | P | P | N | C -> Q0; invalid run ID creates nothing | - | - | - | - | I0 |
| A005 | P | P | P | P | N | C -> Q0; invalid fingerprint creates nothing | - | - | - | - | I0 |
| A006 | P | P | P | P | N | C -> Q0; wrong identity pair creates nothing | - | - | - | - | I0 |
| A007 | N | N | N | N | N | S -> Q0; real base, planned run absent, claim inode actual | - | - | - | - | I0 |
| A008 | P | P | P | P | N | S -> R0; actual pre-existing real run-dir collision, no child | - | - | - | - | I0 |
| A009 | P | P | P | P | N | C -> Q0; actual base symlink retained/no-follow | - | - | - | - | I0 |
| A010 | P | P | P | P | N | C -> Q0; actual receipt symlink retained/no-follow, run absent | - | - | - | - | I0 |
| A011 | N | N | N | N | N | S -> Q0; before/after actual inventory equal | O | 1 | 1 | 1 | I0 |
| A012 | P | P | P | P | N | S -> Q0; planned run actually absent | O | 1 | 1 | 1 | I0 |
| A013 | P | P | P | P | N | S -> R0; run slot is actual symlink, no module child | O | 1 | 1 | 1 | I0 |
| A014 | N | N | N | N | N | S -> RR1 exact actual tree/types/durability | O | 1 | 1 | 1 | I0 |
| B001 | N | N | N | N | N | S -> Q0; no activation I/O | O | 1 | 1 | 1 | I0 |
| B002 | N | N | N | N | N | S -> RR1 exact | O | 1 | 1 | 1 | I0 |
| B003 | P | P | P | P | N | S -> Q0; run absent/no sink artifact | O | 1 | 1 | 1 | I0 |
| B004 | P | P | P | P | N | S -> R0 exact; no activation/thunk | O | 2 | 2 | 2 | I0 |
| B005 | P | P | P | P | N | S -> RR1 exact; no second terminal/temp | O | 1 | 1 | 1 | I0 |
| B006 | P | P | P | P | N | S -> RR1 exact; sequence-2 unstarted/absent | O | 1 | 1 | 1 | I0 |
| B007 | P | P | P | P | N | S -> ACK1 exact; no second post temp/final | O | 1 | 1 | 1 | I0 |
| B008 | P | P | P | P | N | S -> R0; actual optional empty events residual only, no run-opened/intent | O | 1 | 1 | 1 | I1 |
| B009 | P | P | P | P | N | S -> R0; actual optional empty events residual only, no run-opened/intent | O | 1 | 1 | 1 | I1 |
| B010 | P | P | P | P | N | S -> R0 exact; events/run-opened absent | O | 1 | 1 | 1 | I1 |
| B011 | P | P | P | P | N | S -> Q0; run absent and later call adds no I/O | O | 1 | 1 | 1 | I0 |
| C001 | N | N | N | N | N | S -> ACK7 exact; seven actual lifecycle rows all acknowledged | O | A | A | A | I0 |
| C002 | P | P | P | P | N | S -> I1 exact; intent final regular/durable and invoking absent | O | 1 | 1 | 1 | I1 |
| C003 | N | N | N | N | N | S -> RR1 exact | O | 1 | 1 | 1 | I0 |
| C004 | L | N | N | N | T | S -> PF1 exact | O | 1 | 1 | 1 | I0 |
| C005 | L | N | N | N | T | S -> PU1 exact | O | 1 | 1 | 1 | I0 |
| C006 | L | N | N | N | T | S -> PU1 exact | O | 1 | 1 | 1 | I0 |
| C007 | L | N | N | N | T | S -> PU1 exact | O | 1 | 1 | 1 | I0 |
| C008 | L | N | N | N | T | S -> PU1 exact | O | 1 | 1 | 1 | I0 |
| C009 | L | N | N | N | T | S -> PU1 exact | O | 1 | 1 | 1 | I0 |
| C010 | P | P | P | P | N | S -> PU1 exact; fallback unknown actual, no competitor | O | 1 | 1 | 1 | I0 |
| C011 | P | P | P | P | N | S -> PU1 exact; fallback unknown actual, no competitor | O | 1 | 1 | 1 | I0 |
| C012 | P | P | P | P | N | S -> PU1 exact; no returned-raw | O | 1 | 1 | 1 | I0 |
| C013 | P | P | P | P | N | S -> PU1 exact; no returned-raw | O | 1 | 1 | 1 | I0 |
| C014 | L | N | N | N | T | S -> PF1 exact; terminal mutex and samples 2-7 actual unstarted | O | 1 | 1 | 1 | I0 |
| D001 | N | N | N | N | N | S -> RR1 exact and actual raw hashes/bindings valid | O | 1 | 1 | 1 | I0 |
| D002 | P | P | P | P | N | S -> V1; actual returned-raw removed, no snapshot temp | O | 1 | 1 | 1 | I0 |
| D003 | P | P | P | P | N | S -> RR1 plus actual duplicate sample-2 raw identity | O | 1 | 1 | 1 | I0 |
| D004 | P | P | P | P | N | S -> RR1 plus actual failed-terminal competitor | O | 1 | 1 | 1 | I0 |
| D005 | P | P | P | P | N | S -> RR1 plus actual unknown-terminal competitor | O | 1 | 1 | 1 | I0 |
| D006 | P | P | P | P | N | S -> RR1 plus actual terminal temp residual | O | 1 | 1 | 1 | I0 |
| D007 | P | P | P | P | N | S -> RR1*; actual returned-raw symlink/target, no-follow | O | 1 | 1 | 1 | I0 |
| D008 | P | P | P | P | N | S -> RR1*; actual full-file SHA invalid | O | 1 | 1 | 1 | I0 |
| D009 | P | P | P | P | N | S -> RR1*; actual request binding invalid | O | 1 | 1 | 1 | I0 |
| D010 | P | P | P | P | N | S -> RR1*; actual raw-answer integrity invalid | O | 1 | 1 | 1 | I0 |
| D011 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D012 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D013 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D014 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D015 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D016 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D017 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D018 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D019 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D020 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D021 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D022 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D023 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D024 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D025 | P | P | P | P | N | S -> RR1 exact; snapshot artifact absent | O | 1 | 1 | 1 | I0 |
| D026 | P | P | P | P | N | S -> ACK1 exact; no second temp/final | O | 1 | 1 | 1 | I0 |
| D027 | P | P | P | P | N | S -> ACK1 exact; no second write | O | 1 | 1 | 1 | I0 |
| D028 | N | N | N | N | N | S -> ACK1 exact; actual snapshot splice/hash condition | O | 1 | 1 | 1 | I0 |
| D029 | N | N | N | N | N | S -> ACK1 exact; actual 18/15/7 closed-schema condition | O | 1 | 1 | 1 | I0 |
| E001 | P | P | P | P | N | G -> Q0 plus actual pre-existing final collision, no temp | - | - | - | - | I0 |
| E002 | P | P | P | P | N | G -> Q0 plus actual pre-existing temp collision, no final | - | - | - | - | I0 |
| E003 | P | P | P | P | N | G -> Q0 plus actual parent symlink, no-follow/no child | - | - | - | - | I0 |
| E004 | P | P | P | P | N | G -> Q0 plus actual temp symlink retained | - | - | - | - | I0 |
| E005 | P | P | P | P | N | G -> Q0 plus actual final symlink retained/no temp | - | - | - | - | I0 |
| E006 | P | P | P | P | N | S -> R0 plus actual events symlink; run-opened absent | O | 1 | 1 | 1 | I0 |
| E007 | P | P | P | P | N | S -> R0 plus actual run-opened final symlink; events absent | O | 1 | 1 | 1 | I0 |
| E008 | P | P | P | P | N | S -> R0 plus actual run-opened temp symlink; events absent | O | 1 | 1 | 1 | I0 |
| E009 | P | P | P | P | N | S -> E0 plus actual sample-directory symlink; no intent | O | 1 | 1 | 1 | I1 |
| E010 | P | P | P | P | N | G -> GT plus actual competing final and owned temp | - | - | - | - | I1 |
| E011 | P | P | P | P | N | G -> Q0; actual temp/final absent | - | - | - | - | I1 |
| E012 | N | N | N | N | N | G -> GD; actual complete payload and success receipt | - | - | - | - | I1 |
| E013 | P | P | P | P | N | G -> GT; actual temp residual/final absent | - | - | - | - | I1 |
| E014 | P | P | P | P | N | G -> GT; actual temp residual/final absent | - | - | - | - | I1 |
| E015 | P | P | P | P | N | G -> GT; actual temp residual/final absent | - | - | - | - | I1 |
| E016 | P | P | P | P | N | G -> GT; actual owned temp present and final absent | - | - | - | - | I1 |
| E017 | P | P | P | P | N | G -> GL; actual same-inode temp/final, no parent confirmation | - | - | - | - | I1 |
| E018 | P | P | P | P | N | G -> GL; actual same-inode temp/final, parent fsync failed | - | - | - | - | I1 |
| E019 | P | P | P | P | N | G -> GDT; actual first parent confirmation and temp/final remain | - | - | - | - | I1 |
| E020 | P | P | P | P | N | G -> GD; actual final only, cleanup durability unknown | - | - | - | - | I1 |
| E021 | P | P | P | P | N | D -> Q0; actual target absent | - | - | - | - | I1 |
| E022 | P | P | P | P | N | D -> Q0 plus actual newly visible real directory, no cleanup | - | - | - | - | I1 |
| E023 | P | P | P | P | N | D -> Q0 plus actual newly visible real directory, no cleanup | - | - | - | - | I1 |
| E024 | N | N | N | N | N | G -> GD; actual receipt inode/SHA/size and both parent fsyncs | - | - | - | - | I0 |
| F001 | P | P | P | P | N | G -> GT; actual temp only | - | - | - | - | I1 |
| F002 | P | P | P | P | N | G -> GL; actual same-inode temp/final, no parent confirmation | - | - | - | - | I1 |
| F003 | P | P | P | P | N | G -> GDT; actual durable final and temp remains | - | - | - | - | I1 |
| F004 | N | N | N | N | N | S -> ACK1 exact | O | 1 | 1 | 1 | I0 |
| F005 | P | P | P | P | N | S sink-publisher -> GL; actual post final/temp plus RR1 base, repeated view unchanged | O | 1 | 1 | 1 | I1 |
| F006 | L | N | N | N | T | S -> PF1 exact; samples 2-7 actual unstarted | O | 1 | 1 | 1 | I0 |
| F007 | N | N | N | N | N | S -> ACK7 exact; seven actual lifecycle rows all acknowledged | O | A | A | A | I0 |

The matrix contains exactly A001-A014, B001-B011, C001-C014, D001-D029, E001-E024, and F001-F007 in ordinals 1-99. No row may be omitted, grouped away in source, or supplied by a fallback observation plan.

## 13. Exact later source-correction surface

The only later source-correction outputs may be:

1. modify `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py`;
2. create `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_expected_to_observed_source_correction_note.md`.

No other file may be created, modified, deleted, formatted, or overwritten.

### 13.1 Functions/types permitted to be added

- `SampleRuntimeObservation`
- `InjectionRuntimeObservation`
- `RuntimeObservation`
- `ObservationSourcePlan`
- one exact 99-entry `OBSERVATION_SOURCE_PLANS` selector-only table
- `_register_owner_observation_subject()`
- `_capture_lifecycle_observation()`
- `_capture_visibility_facts_no_follow()`
- `_derive_visible_prefix()`
- `_capture_runtime_observation()`
- `_compare_primary_field()`

No other new type, function, CLI, entry point, root, writer, serializer, loader, fallback, retry, or execution chain is allowed.

### 13.2 Existing definitions permitted to change

- `CaseContext`: add only actual runtime capture slots.
- `_plan_claim_owner()`: register the exact created owner/layout in context.
- `_run_family_a()`: only A011 may register its manually constructed owner/layout; all action logic stays unchanged.
- `_publish_generic()`: retain and register only the actual returned publication receipt on success.
- `_expect_same_local_exception()`: derive local tag from the actual caught class after the unchanged object-identity check.
- `_assert_injection()`: after existing comparisons, register a value copy of the actual restored record and actual delta source; no target/action changes.
- `_success_observation()` and `_error_observation()`: remove expected-derived fields and return only actual outcome data.
- `_validate_primary_observation()`: implement section 10 comparison only.
- `_closed_case_observation()`: accept/serialize only validated actual observation.
- `_first_failure_object()`: use actual partial observation on its observed side.
- `_run_cases()`: assemble actual after dispatch/restoration, compare it, serialize it, and capture actual partial state on first failure.

No family action, condition, injected OSError/action, provider thunk, classifier, filesystem mutation, or case order may change.

### 13.3 Definitions required to remain byte-for-byte unchanged

The source correction must preserve exact bytes for:

- all imports and constants through `FROZEN_SAMPLE_IDS`, all frozen input/path identities, `CaseSpec`, `OwnerFixture`, `InjectionRecord`, and the exact 99-entry `CASE_SPECS` tuple;
- `_is_lower_sha256`, hashing/canonical JSON/no-follow readers, fixture writers, and the aggregate atomic writer;
- `_expect_persistence_error()` and its actual exception class/code/phase/commit checks;
- approved identity construction, classifier, provider thunk/call wrappers, runner-directory creation, fingerprints/raw text;
- `SNAPSHOT_FIELDS`, all snapshot category sets, `_snapshot_record`, `_snapshot_bytes`, sink and sample completion functions: the 66-field order, categories, raw alias binding, and canonical bytes remain exact;
- tree walking, standard/generic prefix assertion helpers, `_assert_owner_state`, failure-injection context manager and every injection factory/action/target;
- family B-F functions in full; family A except the one A011 registration statement; family dispatch and manifest validation;
- operation/prohibited counter key sets, artifact inventory, audit guard, three-option CLI, source/design/static-review identity gate, fixed-output absence gate, loaded persistence verification, claims, aggregate output/receipt writer, and `main()`;
- fixed root, case, aggregate, receipt paths and schemas; canonical output order and one-shot claim.

If a required correction cannot be made within the permitted changed definitions while preserving these byte-unchanged surfaces, the later stage must failed-stop rather than broaden scope.

## 14. Protected contracts

The correction must not change:

- any of the 99 case actions, ordinals, IDs, expected exception/local/prefix/lifecycle/injection values, pass predicates, dispatch order, or stop behavior;
- the persistence module or its interface;
- the runner/controller serializer or the validator-local 66-field snapshot;
- CLI options, identity gates, audit guard, import order, root claim, one-shot paths, artifact schemas, writer, inventory, or receipt;
- failure-injection callable, target, action, once-only requirement, restoration, concurrency gate, or no-leak rule;
- first-unexpected-result -> remaining `NOT_RUN`, no retry/resume/repair/cleanup, or receipt-last semantics.

The internal observation structures add no artifact key. Existing closed observed records retain exactly the same serialized keys; only their value provenance changes from expected-derived to actual-derived.

## 15. Reverse reconstruction and delivery proof

The later source-correction stage must gate on all SHA values in section 2 and absent authorized outputs. After applying only the approved textual hunks in memory and writing the corrected validator once, it must:

1. record the new raw validator SHA-256;
2. hold the corrected validator raw bytes in memory;
3. remove/reverse exactly the approved correction hunks in memory, without touching the on-disk corrected file and without a temp file;
4. require the reconstructed byte string to be byte-for-byte equal in SHA-256 to the frozen old validator:

```text
05c39be4fd459f9b5300ae4941b172acd12e5e4e6dcc7ffe2e1a88dbb35a7cd9
```

5. require that no unapproved byte remains in the reverse diff;
6. record the old-SHA reverse-reconstruction PASS, the exact changed function/type list, and the two-file output inventory in the source-correction note.

That stage remains source-correction-only: no AST, compile, import, validator/case/test execution, root, JSON artifact, receipt, API/provider/network activity, repair loop, or static-review claim is permitted.

## 16. Claims and non-authorization

This design addresses only the expected-to-observed self-certification mechanism. It does not establish that the corrected source is syntactically valid, that any case passes at runtime, that filesystem injections work, that all 99 cases pass, or that provider/API/hold7/RC3 behavior passes. A separately authorized correction must be followed by a separately frozen static review. Execution is not authorized by this design or its readiness.

## 17. File scope and report identity

Created in this stage, and only this file:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_expected_to_observed_correction_design.md
```

For a reproducible embedded self-identity, replace the 64 hex characters after `normalized_self_sha256=` with 64 ASCII zeroes and hash the resulting final UTF-8 bytes. The final raw whole-file SHA-256 is computed after the bytes are frozen and reported in the task handoff, avoiding circular raw self-embedding.

```text
normalized_self_sha256=c8b6b02e66bea87cd06e570a948384d3e0080680a718dd523630d0c880203542
actual_final_raw_sha256=reported_out_of_band_after_final_write
```

## 18. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_expected_to_observed_source_correction_only
```

This readiness authorizes only the exact two-file source-correction scope in section 13. It does not authorize AST, compile, import, validator execution, any case, static review, one-shot output, receipt, API/provider/network access, or later progression.
