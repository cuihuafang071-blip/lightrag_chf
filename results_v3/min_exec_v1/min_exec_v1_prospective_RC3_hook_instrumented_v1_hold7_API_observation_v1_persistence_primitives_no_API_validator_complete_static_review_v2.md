# RC3 no-API validator complete static review v2

## 1. Stage, scope, and method

Stage:

`prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_complete_static_review_v2_only`

This was an independent, complete, read-only static review of the corrected validator and its frozen contracts. No prior review conclusion was inherited. The review covered both the expected-to-observed correction and the complete original validator surface. The validator, persistence module, runner, notes, and designs were not modified. No validator, case, test, failure injection, provider/API operation, or execution stage was run.

The only file created by this task is this report.

## 2. Frozen input and output-absence gate

The report path was absent before review. Every applicable frozen input matched exactly:

| Identity | Exact path | Observed/frozen SHA-256 | Gate |
|---|---|---|---|
| corrected validator | `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py` | `aa52e112e69ce4576841e0bf53914dc5cceea42ed34fcade241e2fb1a58a4d4b` | MATCH |
| source correction note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_expected_to_observed_source_correction_note.md` | `b1969ef9fb738df65c0605b4f008223daee15666c8e11477fa4aa005eb73f4c9` | MATCH |
| expected-to-observed correction design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_expected_to_observed_correction_design.md` | `eacb2e3bc2634fc52862763fefec45242936dfe123c93e9a7326554ed2530fe4` | MATCH |
| old failed validator static review | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_static_review.md` | `b04a44304df349ac30b5b2489ce43ce0e73d98ffec1f35a23cdf2603e6e7fbb6` | MATCH |
| old validator byte identity | in-memory frozen old validator bytes | `05c39be4fd459f9b5300ae4941b172acd12e5e4e6dcc7ffe2e1a88dbb35a7cd9` | MATCH |
| implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_implementation_note.md` | `a2174ae8cf95ee1b9039c1242a9a13970fe000cbf424cec2ed7bdb299e8f4527` | MATCH |
| original validator design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_design.md` | `1d49e53f77970ae7709ce2efded8fbb79771eb5367222a3621fe87b7954250cf` | MATCH |
| corrected persistence module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` | MATCH |
| exception-mapping source correction note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_source_correction_note.md` | `6b985bf038b025e0745cf700e775ca11b429b97c048dbeed634f73d272a7a2d9` | MATCH |
| complete static review v3 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v3.md` | `99ecdcc9cec66a0bc61940daa7fdb29a02207098977b538d9f38016633d6edba` | MATCH |
| exception-mapping correction plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_correction_plan.md` | `b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17` | MATCH |
| directory-fsync clarification | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_directory_fsync_error_contract_design_clarification.md` | `abb2dcc404c79fb96834b78506dc4306f83077faf2b67531fccb1b672ee72a2a` | MATCH |
| interface/module-boundary correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` | MATCH |
| runner raw-byte identity input | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | MATCH |

The source correction note's raw and normalized self-identities both matched. Its substantive claim that the plan contains only selector/path roles and that visible labels are independently derived does not match the corrected source; that inconsistency is part of Blocking Finding B1.

## 3. AST and compile-only result

- UTF-8 source read: PASS.
- `ast.parse(source, filename, mode="exec")`: PASS; 26,319 AST nodes.
- `compile(source, path, "exec")`: PASS; returned an object of exact type `code`.
- Code object execution: NO. It was immediately discarded.
- `import` of validator, persistence, runner, or project modules by this review: NO.
- `py_compile`, `compileall`, `exec`, `eval`, validator/case/test execution: NO.

AST/compile success establishes only parser/compiler acceptance. It does not override the semantic blockers below.

## 4. Exact correction diff and reverse reconstruction

The corrected raw bytes were compared with the retained frozen old raw bytes using standard-library textual diffing in memory only.

- frozen old size: 136,494 bytes;
- corrected size: 177,562 bytes;
- raw line diff hunks: 32;
- in-memory inverse reconstructed SHA-256: `05c39be4fd459f9b5300ae4941b172acd12e5e4e6dcc7ffe2e1a88dbb35a7cd9`;
- reconstructed bytes equal frozen old bytes: PASS;
- disk writes or temporary files used for reconstruction: none.

Added definitions, exactly the design section 13.1 set:

- `SampleRuntimeObservation`
- `InjectionRuntimeObservation`
- `RuntimeObservation`
- `ObservationSourcePlan`
- `_register_owner_observation_subject()`
- `_capture_lifecycle_observation()`
- `_capture_visibility_facts_no_follow()`
- `_derive_visible_prefix()`
- `_capture_runtime_observation()`
- `_compare_primary_field()`

Added constant: only `OBSERVATION_SOURCE_PLANS`.

Modified definitions, exactly the design section 13.2 syntactic set:

- `CaseContext`
- `_assert_injection()`
- `_closed_case_observation()`
- `_error_observation()`
- `_expect_same_local_exception()`
- `_first_failure_object()`
- `_plan_claim_owner()`
- `_publish_generic()`
- `_run_cases()`
- `_run_family_a()`
- `_success_observation()`
- `_validate_primary_observation()`

No definition or constant was removed; no pre-existing constant changed. Imports/constants before `CaseSpec`, `CaseSpec`, `OwnerFixture`, `InjectionRecord`, `CASE_SPECS`, snapshot blocks, family B-F, dispatch, manifest validation, inventory, audit, CLI/identity, writer, claims, and `main()` matched the old bytes. Removing the single A011 registration statement in memory made family A byte-identical to the old function. Design section 13.3 byte preservation: PASS.

## 5. 99-spec and 99-plan audit

`CASE_SPECS`:

- count 99; unique case IDs 99;
- exact first/last `A001`/`F007`;
- ordinals exactly 1-99;
- family counts A=14, B=11, C=14, D=29, E=24, F=7;
- exact source bytes unchanged from the frozen old validator;
- every case ID is present in exactly one corresponding family function; union equals all 99 specs;
- dispatch has exactly six handlers and `_run_cases()` has one dispatch call.

The frozen actions and expected values remain aligned with the original validator design tables because the complete `CASE_SPECS` and family B-F bytes are unchanged, family A differs only by A011 observation registration, and a fresh source/design row audit found no missing, extra, reordered, substituted, or merged case.

`OBSERVATION_SOURCE_PLANS`:

- count 99; unique IDs 99;
- case-ID order exactly equals `CASE_SPECS`;
- domains are exactly `case`, `standard`, `generic`, `directory`;
- lifecycle selectors are exactly `NONE`, `S1`, `S2`, `ALL7`;
- B004 is the sole S2 row; C001/F007 are the sole ALL7 rows.

Structural cardinality is PASS. Semantic selector closure is FAIL: `visibility_variant` values such as `planned_run_absent`, `raw_invalid`, `published_generic`, `linked_unconfirmed`, `cleanup_incomplete`, and `target_visible` encode expected visible/state outcomes rather than only neutral path roles, and the reducer consumes them to choose labels.

## 6. Dataclass contract

All four new types are `@dataclass(frozen=True, slots=True)`. AST field order and annotations exactly match the correction design:

- `SampleRuntimeObservation`: 5 fields;
- `InjectionRuntimeObservation`: 5 fields;
- `RuntimeObservation`: 19 fields in the frozen order;
- `ObservationSourcePlan`: `case_id`, `visibility_domain`, `visibility_variant`, `lifecycle_selector`.

Type/field/decorator contract: PASS. The semantic use of `visibility_variant` fails the selector-only constraint independently of its declared type.

## 7. Complete `spec.expected_*` audit

There are exactly 36 `spec.expected_*`/`context.spec.expected_*` AST occurrences on 36 source lines.

`comparison_expected`:

- `_expect_persistence_error()`: class, code, phase, commit (lines 851, 856, 861, 868);
- `_assert_injection()`: target matches and injected actions (lines 1908, 1913);
- existing family assertions: A code/phase (2126-2127), B code/phase (2203-2204), C visible prefix/provider state (2445, 2449), generic visible prefix (2978);
- `_case_expected_object()`: all eleven expected fields (3340-3350);
- `_run_cases()`: aggregate injection hits (3522).

`manifest_expected`:

- `_case_manifest_entry()`: all eleven named expected fields (3363-3376).

No third textual classification exists. `_success_observation`, `_error_observation`, `_capture_runtime_observation`, `_capture_lifecycle_observation`, `_capture_visibility_facts_no_follow`, `_derive_visible_prefix`, `_closed_case_observation`, and `_first_failure_object` contain no `spec.expected_*`. `_closed_case_observation` arguments are exactly `actual`, `case_directory`, `operation_delta`.

The literal `spec.expected_*` cleanup is PASS. End-to-end expected-to-actual independence is nevertheless FAIL because `OBSERVATION_SOURCE_PLANS.visibility_variant` is a parallel case-indexed expected-visibility channel used by the actual reducer.

## 8. Lifecycle, null, injection, and exception audit

Expected null:

- `_compare_primary_field()` returns without comparing only when expected is null;
- the independent runtime object is built before comparison and retains actual exception/lifecycle/injection values;
- no expected null is copied into `RuntimeObservation`.

Lifecycle:

- the only owner constructions are `_plan_claim_owner()` and manual A011; both register the exact owner/layout;
- central capture occurs after dispatch and the explicit injection-restored check;
- `_capture_lifecycle_observation()` calls public `owner.lifecycle_view()` once, requires seven rows, verifies sequence/sample identity, and stores all seven rows;
- NONE requires no owner; S1 uses sample 1; B004/S2 uses sample 2;
- ALL7 constructs provider/sink/ack value sets over all seven rows, requires each set size one, then reduces the common value. C001/F007 cannot be inferred from sample 7 alone.

Injection:

- every `_assert_injection()` call is outside its `_patch_os_callable()` context, so the wrapper has been restored;
- actual callable name, total calls, target matches, and injected actions are copied from `InjectionRecord`;
- per-case aggregate delta is read from the actual counter delta;
- validation enforces `total_calls >= target_matches == injected_actions == aggregate_delta` and primary-hit equality;
- the 23 manifest injection cases have expected count one; all others zero.

Exceptions:

- persistence exception fields originate from the caught actual object;
- local exception identity remains `error is expected`;
- local tag is selected by exact caught class from the closed six-class map;
- success/error helpers contain no expected prefix or lifecycle value.

These subcontracts pass, subject to the visibility and partial-failure blockers.

## 9. Visibility and special-case audit

The collector itself is no-follow: it uses `scandir`, `child.stat(follow_symlinks=False)`, records kind/device/inode, and recurses only into actual directories. Standard exact-tree matching rejects unknown/ambiguous names and derives the dynamic candidate set for `R0/E0/I1/V1/RR1/PF1/PU1/ACK1-ACK7`.

Actual special-condition checks exist for:

- B008/B009 optional empty events residual;
- D003 duplicate raw no-follow hashes;
- D007 symlink kind and target;
- D008 actual full-file/lifecycle hash mismatch;
- D009 actual request binding mismatch;
- D010 actual raw-answer binding mismatch;
- E001-E023 path kind/closure, inode, actual error/commit state, and target visibility;
- F005 actual final/temp same inode and actual `final_link_published` commit.

However, most non-`exact_standard` labels are not produced by a single fact-only classifier. `_derive_visible_prefix()` first selects a branch from `plan.visibility_variant` and then returns a fixed label: examples include `planned_run_absent -> Q0`, `run_directory_symlink -> R0`, `sample_directory_symlink -> E0`, `raw_removed -> V1`, `raw_invalid -> RR1*`, `hardlink_race -> GT`, `linked_unconfirmed -> GL`, `cleanup_incomplete -> GDT`, and `published_generic -> GD`. D008-D010 additionally use `plan.case_id` to choose which integrity condition must be observed before returning the same fixed label.

The actual assertions make a wrong filesystem shape fail, but they do not make the label independent of the case-indexed plan. A parallel plan value still preselects both the accepted fact pattern and the returned label. Therefore Q0/R0/E0/I1/V1/RR1/PF1/PU1/ACKn/RR1*/GT/GL/GDT/GD derivation as a whole is FAIL even though the `exact_standard` candidate branch is fact-driven.

## 10. First-failure and stop audit

Normal success ordering is dispatch -> restoration check -> actual capture -> primary validation -> closed serialization -> PASS counter. Remaining cases become `NOT_RUN` after the first failure. No retry/resume/repair/cleanup path exists.

There is an additional fail-closed defect in partial observation:

- `_run_cases()` sets `capture_attempted = True` before calling `_capture_runtime_observation()`;
- central capture reads lifecycle first, then visibility;
- if visibility/reduction raises after lifecycle was successfully observed, assignment to `actual` never completes;
- the exception branch does not attempt a partial capture because `capture_attempted` is already true;
- fallback then writes null for visible prefix and every lifecycle scalar even though an owner subject existed and its lifecycle had already been safely observable.

This violates the correction design's requirement to retain safely captured actual partial fields and to use null only where the subject did not exist or capture failed before that field became observable. It does not fabricate PASS, and the suffix still becomes `NOT_RUN`, but the first-failure observed record is not a faithful partial actual observation.

## 11. Full original validator surface audit

- Import closure: top-level imports are only the allowed standard library; the sole project import is the persistence module inside `main()` after audit-guard installation.
- CLI: exactly three required non-abbreviated options; all checked as lowercase 64-hex.
- Identity/root order: CLI/manifest -> source/design/frozen/static-review identity -> fixed-output absence -> audit guard -> persistence import/identity -> exclusive root/cases creation.
- Audit: import/network/process/dynamic-code boundaries remain present; source search found no environment, secret, endpoint, base URL, provider API, retrieval, generation, subprocess, or dynamic loading path in validator/persistence.
- Snapshot: exactly 66 unique fields; category sets remain byte-identical; local canonical JSON/raw-alias construction is unchanged and does not call runner/controller serialization.
- Dispatch: exactly six family handlers and exactly all 99 case IDs.
- Injection context/factories/actions: byte-identical protected code; only `persistence.os` callable attributes are patched, wrappers restore in `finally`, and identity/no-leak checks remain.
- Counters/PASS: a case increments PASS only after capture and primary validation; aggregate PASS additionally requires 99 passed, zero failed/not-run, no first failure, and all prohibited counters zero. Because visibility actual is not independent, this condition is not sufficient for readiness.
- Inventory: recursive no-follow relative inventory; symlink targets must remain relative/in-root; entries are closed by kind and sorted; aggregate outputs are not inventoried, preventing self-reference.
- Writer: canonical, exclusive temp, full-write, file-fsync, inode/size/SHA checks, no-replace hard link, parent fsync, owned-temp unlink, cleanup parent fsync; fixed order inventory -> case state -> result -> receipt last.
- Receipt/claims: receipt denotes attempt closure and carries PASS/FAILED_STOP; claims explicitly set hold7/provider/RC3 passed to false.
- Entrypoints/roots: one `if __name__ == "__main__"` entry, one fixed root, no backup root, retry, resume, repair, replay, or alternate execution chain.
- Reachability/name audit: all added branches are reachable through one of the 99 explicit plan rows; AST/compile and manual def-use review found no obvious NameError or uninitialized local in the added successful paths. Semantic reachability exposes the two blockers rather than curing them.

## 12. Required 24-item conclusions

| # | Conclusion |
|---:|---|
| 1 | **FAIL.** All SHAs/output scope passed, but the source correction note's independence claim is contradicted by the plan-driven reducer. |
| 2 | **PASS.** AST parse and compile-only succeeded; code object was not executed. |
| 3 | **PASS.** 32-hunk closed diff, strict in-memory reverse reconstruction, old SHA equality, and section 13.3 protected bytes were verified. |
| 4 | **PASS (syntactic surface).** Added/modified definition sets exactly match sections 13.1/13.2. |
| 5 | **PASS.** Exact unchanged 99-case `CASE_SPECS`, A001-F007, ordinal/family/order/action chain. |
| 6 | **FAIL / B1.** Plans are 99:99 but `visibility_variant` encodes expected visible/state outcomes, not only neutral subject/path selectors. |
| 7 | **PASS.** New dataclass frozen/slots, fields, types, and order match design. |
| 8 | **FAIL end-to-end / B1.** All literal `spec.expected_*` occurrences are correctly classified, but the case-indexed plan is an equivalent expected-visibility input to the actual reducer. |
| 9 | **PASS.** Expected null only skips primary comparison; runtime actual remains constructed/serialized when available. |
| 10 | **PASS for central completed capture.** Exact owners register; public lifecycle view supplies seven rows after action/restoration. Partial-capture loss is item 19. |
| 11 | **PASS.** NONE/S1/B004-S2/C001-F007-ALL7 rules are implemented; ALL7 evaluates all seven rows. |
| 12 | **FAIL / B1.** No-follow facts are real, but plan variant/case ID preselect accepted fact pattern and output label. |
| 13 | **FAIL / B1.** `exact_standard` is uniquely fact-classified, but the full vocabulary contains many selector-fixed labels. |
| 14 | **FAIL as a complete contract / B1.** The named special cases perform real checks, but their final label remains selected by variant/case mapping. |
| 15 | **PASS.** Restored actual `InjectionRecord`, callable/total/matches/actions, and actual delta consistency are enforced. |
| 16 | **PASS.** Actual caught exception fields; exact-class local tag; object identity preserved. |
| 17 | **FAIL / B1.** Comparator structure is correct, including null skip, but `actual.visible_prefix` is not independent of the plan. |
| 18 | **PASS.** Serializer accepts no CaseSpec/expected and preserves the 13-key observed schema. |
| 19 | **FAIL / B2.** First-failure capture can discard already observable lifecycle state and emit all-null lifecycle fallback after visibility capture raises. NOT_RUN suffix remains correct and no PASS is fabricated. |
| 20 | **PASS.** Success/error helpers return no expected prefix/lifecycle. |
| 21 | **FAIL for aggregate sufficiency / B1.** Counters and PASS ordering are real, but a plan-self-certified visible value can satisfy validation and contribute to PASS. |
| 22 | **PASS.** Imports, CLI, gates, audit, root, actions, snapshot, injection, writer/inventory/receipt-last remain the original byte-preserved contract and were re-reviewed. |
| 23 | **PASS.** No second entry/root/chain, retry/resume/repair/fallback, or provider/hold7/RC3 pass claim. |
| 24 | **FAIL.** No obvious NameError was found, but reachable added branches contain B1 and the first-failure path contains B2; AST/compile success cannot justify PASS. |

## 13. Blocking findings

### B1 — parallel expected visibility encoded in plan and used to select observed labels

Severity: deterministic readiness blocker; first blocker.

Evidence:

- `ObservationSourcePlan.visibility_variant` is populated per case with outcome-semantic values at source lines 424-523.
- `_derive_visible_prefix()` branches on that value at lines 1434-1713 and returns fixed vocabulary labels within those branches.
- D008-D010 select the required integrity condition from `plan.case_id` at lines 1567-1577.

Impact:

The implementation removed direct `spec.expected_visible_prefix` reads but introduced a parallel case-indexed expected-condition channel. Actual filesystem facts are checked only against the pattern selected by that channel, after which the corresponding observed label is returned. This fails the correction design's prohibition on expected values selecting an actual prefix and the v2 requirement that case ID/plan variant must not decide visibility. The expected-to-observed self-certification loop is therefore not completely removed.

### B2 — partial first-failure state is discarded after a capture-stage exception

Severity: deterministic first-failure observation blocker found during required impact review.

Evidence:

- normal capture is marked attempted before invocation at lines 3517-3518;
- lifecycle is captured before visibility at lines 1729-1744;
- a thrown visibility assertion leaves `actual` null;
- lines 3545-3558 suppress a second/partial attempt when `capture_attempted` is true;
- lines 3565-3580 emit null lifecycle/visibility fallback.

Impact:

An owner may exist and its lifecycle may already have been read successfully, yet the first-failure observed record erases those actual values. This contradicts the frozen partial-observation/null contract.

No source correction or execution was performed after either finding.

## 14. File-change inventory and diff checks

Created by this task, and only this file:

`results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_complete_static_review_v2.md`

Existing files modified/deleted by this task: none.

Exact-path status was inspected. `git diff --no-index --check /dev/null <corrected-validator>` emitted no whitespace-error diagnostic. The report received the same no-index diff-check after its final content was frozen.

## 15. Explicitly not performed

No validator/persistence/project import, code-object execution, `py_compile`, `compileall`, validator/case/test/pytest run, failure injection, one-shot root, case directory, JSON artifact, receipt, temporary path, source modification, formatting, repair, retry, replay, resume, API/provider/network/retrieval/generation operation, or environment/secret/endpoint/base-URL read was performed.

## 16. Report identity

For the embedded reproducible identity, replace the 64 hexadecimal characters after `normalized_self_sha256=` with 64 ASCII zeroes and hash the resulting final UTF-8 bytes. Directly embedding the final raw whole-file SHA would be circular; the actual final raw SHA is frozen and reported out of band in the task handoff after the final write.

`normalized_self_sha256=4d3627e69c286b982cde3827b038e20e3f745723d8bf242deab9738e5f024baf`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 17. Readiness

`prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_complete_static_review_v2_failed_stop`
