# RC3 no-API validator expected-to-observed source correction note

## 1. Stage and scope

Stage:

`bounded_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_expected_to_observed_source_correction_only`

This source-correction-only stage changed only the independent runtime-observation plumbing authorized by the frozen correction design. It did not modify the persistence module, runner, any design/review document, the 99-case expected/action contract, the 66-field snapshot, CLI/identity/audit/root/writer/receipt surfaces, or family B-F. It did not perform static review or authorize execution.

## 2. Frozen input gate

The correction design and all eleven inputs frozen by its section 2 matched before the validator was modified and before this note was created.

| Identity | Exact path | Frozen SHA-256 |
|---|---|---|
| old validator | `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py` | `05c39be4fd459f9b5300ae4941b172acd12e5e4e6dcc7ffe2e1a88dbb35a7cd9` |
| correction design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_expected_to_observed_correction_design.md` | `eacb2e3bc2634fc52862763fefec45242936dfe123c93e9a7326554ed2530fe4` |
| validator static review | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_static_review.md` | `b04a44304df349ac30b5b2489ce43ce0e73d98ffec1f35a23cdf2603e6e7fbb6` |
| implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_implementation_note.md` | `a2174ae8cf95ee1b9039c1242a9a13970fe000cbf424cec2ed7bdb299e8f4527` |
| original validator design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_design.md` | `1d49e53f77970ae7709ce2efded8fbb79771eb5367222a3621fe87b7954250cf` |
| corrected persistence module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` |
| exception-mapping source correction note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_source_correction_note.md` | `6b985bf038b025e0745cf700e775ca11b429b97c048dbeed634f73d272a7a2d9` |
| complete static review v3 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v3.md` | `99ecdcc9cec66a0bc61940daa7fdb29a02207098977b538d9f38016633d6edba` |
| exception-mapping correction plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_correction_plan.md` | `b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17` |
| directory-fsync clarification | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_directory_fsync_error_contract_design_clarification.md` | `abb2dcc404c79fb96834b78506dc4306f83077faf2b67531fccb1b672ee72a2a` |
| interface/module-boundary correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` |
| runner raw-byte identity input | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` |

The authorized correction-note path was absent at the gate. The validator matched the required old SHA at the gate.

## 3. Corrected validator identity and reverse reconstruction

Corrected validator raw SHA-256:

`aa52e112e69ce4576841e0bf53914dc5cceea42ed34fcade241e2fb1a58a4d4b`

The old validator raw bytes were retained in memory before the first modification. A standard-library textual `SequenceMatcher` identified 32 raw line hunks. The in-memory inverse replaced only those approved added/modified definition or constant hunks with the frozen old byte slices. It did not write a temporary file, did not modify the corrected validator, and used no normalization.

Reverse result:

- reconstructed byte length: exactly the frozen old byte sequence;
- reconstructed SHA-256: `05c39be4fd459f9b5300ae4941b172acd12e5e4e6dcc7ffe2e1a88dbb35a7cd9`;
- byte-for-byte equality with the retained frozen old bytes: `PASS`;
- removed definitions: none;
- added existing constants: only `OBSERVATION_SOURCE_PLANS`;
- modified pre-existing constants: none;
- unapproved residual byte delta after the closed definition/constant audit: none.

## 4. Exact source-correction surface

Added frozen/slot-backed types:

- `SampleRuntimeObservation`
- `InjectionRuntimeObservation`
- `RuntimeObservation`
- `ObservationSourcePlan`

Added selector table:

- one and only one `OBSERVATION_SOURCE_PLANS`, with 99 explicit unique rows in exact `A001` through `F007` / ordinal order;
- table values contain only case identity, visibility subject/variant roles, and lifecycle selector; no expected exception, state, prefix label, Boolean, or hit count is stored.

Added functions:

- `_register_owner_observation_subject()`
- `_capture_lifecycle_observation()`
- `_capture_visibility_facts_no_follow()`
- `_derive_visible_prefix()`
- `_capture_runtime_observation()`
- `_compare_primary_field()`

Modified existing definitions, and only these definitions:

- `CaseContext`
- `_plan_claim_owner()`
- `_run_family_a()` (one A011 owner/layout registration statement only)
- `_publish_generic()`
- `_expect_same_local_exception()`
- `_assert_injection()`
- `_success_observation()`
- `_error_observation()`
- `_validate_primary_observation()`
- `_closed_case_observation()`
- `_first_failure_object()`
- `_run_cases()`

No function, class, or constant was removed. A textual inverse of the one A011 registration statement made the complete `_run_family_a()` block byte-identical to the frozen old block.

## 5. Runtime observation correction

- Every owner case registers the actual owner/layout. Central observation calls that owner's actual `lifecycle_view()` once and records all seven frozen sample rows. `B004` reduces S2; `C001` and `F007` require `ALL7` equality before emitting the scalar; all other owner cases reduce S1.
- Expected null has the single frozen meaning “skip this primary comparison.” Actual owner/sample/exception/injection values are still recorded whenever their runtime subject exists.
- Visible-prefix reduction starts from recursive no-follow `scandir`/`stat(follow_symlinks=False)` facts. It enforces actual subject-name/type closure, symlink/collision/residual-temp conditions, inode relations, actual commit/receipt milestones, and actual raw-event hash/request/raw-answer binding conditions before returning a unique label.
- D008, D009, and D010 respectively require actual full-file-hash, request-binding, and raw-answer-binding failures before `RR1*` is emitted. D003 verifies the actual duplicate raw bytes by independent no-follow hashes.
- Injection observation comes from the restored actual `InjectionRecord` and the actual per-case aggregate counter delta. The consistency contract is `total_calls >= target_matches == injected_actions == aggregate_delta`.
- Local exception tags come from the caught object's closed exact-class map after the unchanged object-identity assertion.
- `_closed_case_observation()` accepts no `CaseSpec` and serializes only validated actual values. The first-failure observed object is built from an already captured `RuntimeObservation` or sanitized actual partial state; it does not backfill expected values.

## 6. 99-case source-plan and protected-surface text audit

Read-only standard-library text checks established:

- `CASE_SPECS`: 99 unique entries, exact `A001`-`F007` order, ordinal 1-99 contiguous, and byte-identical to the frozen old source;
- `OBSERVATION_SOURCE_PLANS`: 99 unique entries, exact case-ID order equal to `CASE_SPECS`;
- design matrix: 99 unique rows; all 99 plan visibility domains and lifecycle selectors matched the normative matrix;
- lifecycle selectors: `ALL7` only for C001/F007, S2 only for B004, S1 for 63 cases, NONE for 33 cases;
- 55 fixed-variant label branches matched the matrix with zero mismatches; the other 44 `exact_standard` rows derive their label by unique matching of the actual no-follow tree and actual lifecycle/raw facts;
- imports/constants before `CaseSpec`, `CaseSpec`, `OwnerFixture`, `InjectionRecord`, the exact `CASE_SPECS`, snapshot definitions, family B-F, dispatch/manifest validation, injection context manager, identity/audit/inventory/writer/CLI/main blocks were byte-identical to the frozen old source;
- family A became byte-identical after removing the single approved A011 registration line in memory.

This is a source-correction text audit only, not the separately authorized complete static review v2.

## 7. Exhaustive `spec.expected_` inventory

The final validator contains exactly 36 textual occurrences on 36 lines. All are on an expected operand/expected object or manifest field. No actual producer, collector, reducer, serializer, or first-failure observed builder contains one.

`comparison_expected` (25 occurrences):

- line 851, `_expect_persistence_error()`: `spec.expected_exception_class`, expected operand against actual caught class;
- line 856, `_expect_persistence_error()`: `spec.expected_code`, expected operand against actual caught code;
- line 861, `_expect_persistence_error()`: `spec.expected_phase`, expected operand against actual caught phase;
- line 868, `_expect_persistence_error()`: `spec.expected_commit_state`, expected operand against actual caught commit state;
- line 1908, `_assert_injection()`: `context.spec.expected_injection_target_hits`, expected operand against actual target matches;
- line 1913, `_assert_injection()`: `context.spec.expected_injection_target_hits`, expected operand against actual injected actions;
- lines 2126-2127, `_run_family_a()`: `spec.expected_code` and `spec.expected_phase`, expected operands in the existing actual owner-state assertion;
- lines 2203-2204, `_run_family_b()`: `spec.expected_code` and `spec.expected_phase`, expected operands in the existing actual owner-state assertion;
- lines 2445 and 2449, `_run_family_c()`: `spec.expected_visible_prefix` and `spec.expected_provider_state`, expected operands in existing actual prefix/owner assertions;
- line 2978, `_publisher_injection_case()`: `spec.expected_visible_prefix`, expected operand in the existing actual generic-prefix assertion;
- lines 3340-3350, `_case_expected_object()`: the eleven `spec.expected_*` fields form only the comparator/first-failure `expected` object;
- line 3522, `_run_cases()`: `spec.expected_injection_target_hits`, expected operand against the actual aggregate counter delta.

`manifest_expected` (11 occurrences):

- lines 3363-3376, `_case_manifest_entry()`: the eleven `spec.expected_*` fields serialize only the manifest's named `expected_*` keys.

Third classification: none.

## 8. File-change closure and diff checks

Only these two authorized paths were written by this stage:

1. modified: `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py`;
2. created: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_expected_to_observed_source_correction_note.md`.

Exact-path `git status` identifies the validator as untracked in the existing worktree; the correction note is likewise an authorized new path. No other path was passed to `apply_patch`. Exact-path `git diff --check` and `git diff --no-index --check /dev/null <validator>` emitted no whitespace-error diagnostic.

## 9. Explicitly not performed

No AST operation, compile, `py_compile`, `compileall`, import, validator/case/test/pytest execution, failure injection, one-shot root, case directory, JSON artifact, receipt, temporary file/directory, API/provider/network/retrieval/generation activity, environment/secret/endpoint read, repair/retry/resume/cleanup, static review, or execution-stage transition was performed.

This correction removes only the expected-to-observed self-certification dataflow. It does not claim syntax validity, 99-case runtime success, provider/API success, hold7 success, RC3 success, or execution readiness.

## 10. Note identity

For reproducible embedded self-identity, replace the 64 hexadecimal characters after `normalized_self_sha256=` with 64 ASCII zeroes and hash the resulting final UTF-8 bytes. The raw final whole-file SHA-256 is reported out of band after the final write.

`normalized_self_sha256=10f38fe0f7629382cd79ccdea402be48d9167bd21696d9546878ad3f4a15bd68`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 11. Readiness

`ready_for_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_complete_static_review_v2_only`
