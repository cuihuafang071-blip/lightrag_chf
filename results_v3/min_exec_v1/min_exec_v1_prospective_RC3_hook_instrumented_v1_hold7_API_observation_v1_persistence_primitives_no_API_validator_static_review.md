# RC3 persistence primitives no-API validator static review

## 1. Stage and scope

```text
task=RC3 persistence primitives no-API validator static review
stage=prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_static_review_only
scope=independent_complete_read_only_static_review_of_frozen_validator_and_implementation_note
validator_imported=false
persistence_or_project_module_imported=false
validator_or_case_executed=false
compiled_code_object_executed=false
provider_API_network_retrieval_generation_used=false
source_modified_or_repaired=false
execution_stage_entered=false
```

The review used exact-path `stat`, SHA-256 hashing, exact-path Git status/diff checks, read-only source inspection, standard-library AST analysis, `ast.parse`, and `compile(source, path, "exec")` compile-only. It did not use `exec`, `eval`, `py_compile`, `compileall`, pytest, a harness, a dry-run, a replay, a retry, a temporary root, a case directory, an execution artifact, an environment/configuration/secret read, or any API/provider/network operation.

The sole authorized report path was absent at the initial gate. No one-shot root, case artifact, JSON artifact, receipt, or temporary directory was created by this review.

## 2. Frozen SHA gate

All ten exact-path identities required by the task and frozen design matched their required raw SHA-256 values before this report was created.

| Identity | Exact path | Required and observed SHA-256 | Result |
|---|---|---|---|
| validator | `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py` | `05c39be4fd459f9b5300ae4941b172acd12e5e4e6dcc7ffe2e1a88dbb35a7cd9` | MATCH |
| implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_implementation_note.md` | `a2174ae8cf95ee1b9039c1242a9a13970fe000cbf424cec2ed7bdb299e8f4527` | MATCH |
| validator design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_design.md` | `1d49e53f77970ae7709ce2efded8fbb79771eb5367222a3621fe87b7954250cf` | MATCH |
| corrected persistence module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` | MATCH |
| source correction note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_source_correction_note.md` | `6b985bf038b025e0745cf700e775ca11b429b97c048dbeed634f73d272a7a2d9` | MATCH |
| complete static review v3 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v3.md` | `99ecdcc9cec66a0bc61940daa7fdb29a02207098977b538d9f38016633d6edba` | MATCH |
| exception-mapping correction plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_exception_mapping_correction_plan.md` | `b0d69b26da29521031ee7f73f5e381d048dc84dfeb68ca71cfde6c87acaebd17` | MATCH |
| directory-fsync clarification | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_directory_fsync_error_contract_design_clarification.md` | `abb2dcc404c79fb96834b78506dc4306f83077faf2b67531fccb1b672ee72a2a` | MATCH |
| interface/module-boundary Correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` | MATCH |
| runner raw-byte identity input | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | MATCH |

The implementation note's eight-input table, validator identity, two-file implementation-stage creation scope, three explicit identity arguments, no-execution statement, and downstream static-review-only readiness are internally consistent with the frozen design and the observed raw identities. Exact-path Git status showed pre-existing workspace state (`run_evidence_constrained_path_tests_v3.py` modified and the reviewed chain files untracked); raw SHA gates, rather than repository tracking state, were authoritative. Exact-path `git diff --check` / `git diff --no-index --check` produced no whitespace-error output for the inspected changed source paths.

## 3. AST and compile-only result

```text
validator_utf8_decode=PASS
ast.parse=PASS
ast_module_top_level_nodes=140
compile(source,path,"exec")=PASS
created_object_type=code
code_object_executed=false
```

The compile result was not passed to `exec`, `eval`, a loader, an import mechanism, or any other execution path.

## 4. Import and entry topology

Static AST inspection found the top-level imports at validator lines 1-16 to be `__future__`, `argparse`, `asyncio`, `contextlib`, `dataclasses`, `hashlib`, `json`, `math`, `os`, `pathlib`, `stat`, `sys`, `threading`, `time`, and typing helpers. The only project import is the exact persistence import at line 3146. `main()` installs the audit guard at line 3145, performs that import at line 3146, closes the import window at line 3147, and verifies the loaded file path/SHA at lines 3148 and 3000-3012. No runner/controller/taxonomy/evaluation/protocol/provider-wrapper/third-party import, dynamic loader, `exec`, `eval`, environment lookup, dotenv access, endpoint lookup, or second import chain was found.

The source has one `main()` and one `if __name__ == "__main__"` entry at lines 3133-3170. It declares exactly the three required value-bearing identity options at lines 2923-2931, disables abbreviation, requires each value, and applies the exact lowercase 64-hex predicate at lines 462-467. The default argparse help action is an informational parser control action, not a fourth identity value or an alternate execution chain.

The preclaim chain is source identity -> all frozen inputs/design identity -> static-review identity -> fixed-output absence at lines 2934-2997, followed by the guarded persistence import/loaded identity check and the single exclusive fixed-root `os.mkdir` at lines 3145-3151. `sys.dont_write_bytecode = True` is set before import. No persistent output occurs in the source before the fixed-root claim.

## 5. 99-case manifest and dispatch audit

The manifest is the single `CASE_SPECS` tuple at lines 268-368. Read-only AST literal extraction, without importing or executing the validator, produced:

| Family | Required IDs / ordinals | Count | Manifest | Dispatch literals |
|---|---:|---:|---|---|
| A | `A001-A014` / 001-014 | 14 | exact | exact |
| B | `B001-B011` / 015-025 | 11 | exact | exact |
| C | `C001-C014` / 026-039 | 14 | exact | exact |
| D | `D001-D029` / 040-068 | 29 | exact | exact |
| E | `E001-E024` / 069-092 | 24 | exact | exact |
| F | `F001-F007` / 093-099 | 7 | exact | exact |

The count is exactly 99; ordinals are exactly consecutive 1-99; IDs are unique; first/last are `A001`/`F007`; the family counts are `14,11,14,29,24,7`; and the source's own manifest validator enforces the same invariants at lines 2502-2534. The statically reconstructed canonical runtime manifest is 54,405 bytes with SHA-256 `a32d3eb4fc94bdd56e96a18efa79f9b2268ceab1182a6463ecae7a73e885fd70`.

Each of the 99 literal rows was compared with design section 10 for action/purpose, exception class, code, phase, commit state, local propagated exception tag, visible-prefix base, owner/provider/sink/ack expectation, and injection count. The 23 injection rows are exactly `B008,B009,B010,C002,E009,E010,E011,E012,E013,E014,E015,E016,E017,E018,E019,E020,E021,E022,E023,F001,F002,F003,F005`; all other rows specify zero injection hits.

`_dispatch_case()` contains exactly six handlers, A-F, at lines 2487-2499. Static case-ID extraction from the six family handlers found exact per-family equality with the manifest: 99 unique IDs, no missing ID, no extra ID, and no cross-family duplicate. The family handlers terminate in an `unknown_case` failure and there is no second dispatch table, substitute family, merged external chain, or additional case runner.

## 6. Eighteen-point conclusions

1. **Frozen identity, file scope, note consistency — PASS.** All ten raw SHA values match; the review output was initially absent; the implementation note is internally consistent; this task created only this report.
2. **AST and compile-only — PASS.** Both checks succeeded; the code object was explicitly not executed.
3. **Import closure/order — PASS (static).** The import set is closed to the design-permitted standard library plus the one persistence import, which occurs after audit-guard installation.
4. **CLI and identity gates — PASS (static).** Three required value-bearing identity options, exact lowercase 64-hex validation, and source/design/static-review raw identity checks are present.
5. **Gate/claim order — PASS (static).** Identity and absence gates precede the exclusive fixed-root claim; no source-level persistent output precedes it.
6. **99-case manifest — PASS as a manifest-definition audit.** All rows and frozen expected metadata align with design section 10. This does not validate the later observed/status certification, which is blocked below.
7. **Six-family dispatch — PASS (static).** Coverage is exactly the 99 manifest cases with no extra or missing dispatch ID.
8. **Expected-to-observed independence — FAIL; first definite blocker.** Runtime owner/provider/sink/ack state is not the source of the primary or serialized observed fields. Details and impact are in section 7.
9. **66-field snapshot — PASS (static structure).** Validator `SNAPSHOT_FIELDS` is exactly equal in order and membership to both the frozen persistence `_SNAPSHOT_RECORD_FIELDS` and frozen runner `_EVIDENCE_QUESTION_RESULT_SNAPSHOT_FIELDS`; all three contain 66 unique fields. Category sets are pairwise disjoint, contain no unknown field, leave 16 default-string fields, preserve nested `record.question_id`, bind `raw_alias_answer` to the returned raw string, and use the frozen canonical JSON settings. No runner serializer/controller call or import is present.
10. **Audit guard / prohibited boundary — reviewed statically after the blocker.** The source installs the guard before the project import and has explicit import, socket connect/bind/listen, process/shell, and post-import compile/exec rejection branches at lines 2871-2920. Static AST inspection of both validator and persistence found no environment/secret/dotenv/endpoint/network/process/dynamic-load call. No runtime coverage claim is made in this stage.
11. **Failure injection — reviewed statically after the blocker.** All call sites patch only `persistence.os` names from the permitted set; the context manager saves/restores the exact callable in `finally`, checks wrapper identity, tracks target/actions, and `_run_cases` checks for leakage. Target predicates, ordinal gates, bounded concurrency waits, and per-case hit checks are source-visible. They were not executed.
12. **Expected failures — structurally sourced from caught objects, but final observation closure is blocked.** `_expect_persistence_error` reads the actual exception type and `.code/.phase/.commit_state`; local provider failures require object identity. Expected failures are represented as validator case observations, not production success. However the final closed observation cannot be accepted because item 8 backfills other observed fields from the manifest.
13. **First unexpected result / NOT_RUN — PASS (static control flow).** `_run_cases` stops dispatch after the first failure and appends only `NOT_RUN` records for the remaining suffix; no retry/resume/repair/cleanup chain exists.
14. **Counters — reviewed statically after the blocker.** Operation counters are incremented at actual call/transition sites and injection hits are checked from per-case deltas. Audit-covered prohibited events increment the relevant counter. Nevertheless `cases_passed` and the aggregate result consume the invalid primary-observation decision from item 8, so counters cannot rescue readiness.
15. **Artifact inventory — PASS for no-follow/relative/no-self-reference mechanics (static).** Traversal uses `scandir`, `lstat`/`follow_symlinks=False`, no-follow file hashing, validator-root-relative paths, case-ID validation, kind closure, race checks, lexical sorting, and inventories only `cases/`, excluding aggregate JSON self-reference. It was not executed.
16. **Aggregate writer/order — PASS (static).** Canonical bytes, exclusive temp creation, full-write loop, file fsync, temp/final inode-size-SHA verification, hard-link no-replace, parent fsync, owned-temp verification/unlink, cleanup parent fsync, and fixed inventory -> case_state -> result -> outside receipt-last order are present at lines 584-621 and 3030-3129.
17. **Receipt/claims — PASS for attempt-closure semantics (static).** Receipt publication is last and carries `PASS|FAILED_STOP`; the local claims explicitly set provider/hold7/RC3 pass booleans false. No positive provider/hold7/RC3 pass claim is made. The item-8 blocker can still corrupt a would-be aggregate `PASS`, so execution readiness fails.
18. **No alternate path/leakage — PASS (static topology).** No additional value-bearing CLI, alternate root, second entry point, second execution chain, dynamic load, permissive fallback, traceback/repr/default-string exception serialization, retry, replay, or repair path was found. Unexpected top-level exceptions are reduced to exit code 1.

Items 9-18 were checked only to establish the read-only impact range after the first definite blocker. They do not override, waive, or downgrade that blocker and do not authorize execution.

## 7. Blocking finding

### First definite blocker: expected-to-observed self-certification

At validator lines 2596-2615, `_validate_primary_observation()` constructs `expected = _case_expected_object(spec)`, but then fills these purportedly observed fields directly from the same manifest specification:

```text
owner_activation_state = spec.expected_owner_state
provider_state = spec.expected_provider_state
sink_state = spec.expected_sink_state
callback_acknowledged = spec.expected_acknowledged
injection_target_hits = spec.expected_injection_target_hits
```

It compares that constructed object back to `expected`. At lines 2622-2644, `_closed_case_observation()` again writes `spec.expected_owner_state`, `spec.expected_provider_state`, `spec.expected_sink_state`, and `spec.expected_acknowledged` into the serialized `observed` record. The visible-prefix helpers also return `spec.expected_visible_prefix` at lines 1142-1167 instead of carrying a measured prefix value.

This is not merely a reporting-label issue. Source impact tracing shows that cases with non-null expected lifecycle fields do not uniformly read the corresponding runtime lifecycle state. The absent owner-activation reads include `B011`, `C002`, `C003`, `D003-D025`, `D027`, `E009`, and `F007`; `D028`, `D029`, and `F007` do not read their expected sink/ack state, and `C003` does not read its expected provider state. `C001` checks only the sequence-7 sample's sink/ack lifecycle while its `ACK7` condition covers seven samples. Other cases do contain direct lifecycle assertions, but the task contract expressly forbids using partial case assertions to waive non-runtime observed fields.

Consequently a case can have expected owner/provider/sink/ack values copied into `observed`, satisfy the primary equality for those fields without observing them, be marked `PASS` at lines 2705-2722, increment `cases_passed`, and feed a would-be aggregate `PASS`/receipt. That defeats the independent validator claim required by the frozen design. Per the task's explicit rule, this is a definite blocker.

No source was changed and no validator/case was run after finding it.

## 8. File-change inventory

Created by this static-review task, and only this file:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_static_review.md
```

Modified, overwritten, deleted, executed, or created by this task: no validator source, persistence/project module, frozen document, runner, one-shot root, case directory, JSON artifact, receipt, completion review, temp file, or temp directory.

## 9. Report identity

Embedding a raw whole-file SHA-256 value inside the same file changes the raw bytes and cannot provide a non-circular final-file digest. This report therefore carries a reproducible normalized self-hash: replace the 64 hexadecimal characters after `normalized_self_sha256=` with 64 ASCII zeroes, hash the resulting final UTF-8 bytes without further normalization, and compare with the value below. The actual final raw-file SHA-256 is computed after the bytes are frozen and supplied in the task handoff.

```text
normalized_self_sha256=97090ab287c518ed193677847aa9101f2a6929f89c4bc0d5dc528f0a88ab5f21
actual_final_raw_sha256=reported_out_of_band_after_final_write
```

## 10. Readiness

```text
prospective_RC3_hold7_API_observation_persistence_primitives_no_API_validator_static_review_failed_stop
```

This failed-stop authorizes no fix, validator import/execution, one-shot root, case, JSON artifact, receipt, completion review, API/provider/network activity, harness design, or RC3 progression.
