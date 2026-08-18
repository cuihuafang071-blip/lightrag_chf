# bounded prospective RC3 hold7 API observation persistence primitives implementation note

## 1. Stage and stop point

```text
stage=bounded_prospective_RC3_hold7_API_observation_persistence_primitives_implementation_only
stop_point=frozen_persistence_module_and_public_interface_not_uniquely_specified
```

This stage stopped fail-closed before persistence source creation or modification. The frozen documents specify persistence behavior, artifact semantics, and the later full-harness path, but they do not uniquely specify a persistence-primitives filename/module boundary or a complete public persistence API. The task explicitly prohibits inventing those items and prohibits creating the complete API harness in this stage.

## 2. Input files and verified SHA-256 identities

All five required frozen identities were re-observed from raw file bytes before any write. Every value matched.

| Input | Path | Required and observed SHA-256 | Result |
|---|---|---|---|
| runner | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | match |
| runner implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_note.md` | `c3a6711674f422568d38f744f50b52a13c80dce2f4b4acc715cbf645572651e5` | match |
| implementation/no-API validation plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_and_no_API_validation_plan.md` | `9ae54c345ae0988b3a594d510595d9ead679c715b4a5a7e5c43547939d723bed` | match |
| architecture design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_architecture_and_partial_persistence_design.md` | `8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702` | match |
| runner sink/serializer static review | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_runner_sink_serializer_static_review.md` | `c3753cdb4e7421aec50447da73013a312486a0ddb89fa18bcd894b2e0ca83ac1` | match |

The upstream closeout/bounded-observation plan was also observed at its document-bound identity:

| Input | Path | Observed SHA-256 | Result |
|---|---|---|---|
| no-API closeout/bounded API observation plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_closeout_and_bounded_API_observation_plan.md` | `7b656f6c6147ce9767cb499c0ef34db4480107a103117f37655530e4751bf45c` | match |

## 3. Created or modified files and final SHA handling

Created in this stage:

- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_note.md`

Modified in this stage:

- none.

Persistence source files created in this stage:

- none.

The final SHA-256 of this note is captured only after its bytes are finalized and is reported in the stage handoff. It cannot be embedded in the note itself without changing the bytes whose SHA is being reported. No later edit is authorized after that final hash capture.

The runner remained at SHA-256 `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e`; it was not modified by this stage.

## 4. Persistence public interface and responsibility boundary

No persistence public interface was implemented because the frozen documents do not uniquely define one.

The frozen responsibility boundary is nevertheless clear and remains controlling:

1. The provider-envelope layer may persist only attempt intent, invoking state, the exact raw string returned at the runner/provider-wrapper boundary, or definitive failed/ambiguous unknown state.
2. The post-controller layer may persist only the runner-created immutable `record_snapshot_json` bytes, their runner-supplied SHA-256 after independent exact-byte verification, and the frozen sample/journal identity binding.
3. The persistence layer must not call, copy, replace, or reimplement controller, taxonomy, citation, typed-support, relation, scope, semantic-boundary, RC3 occurrence, evaluation, retrieval, provider, or answer parsing behavior.
4. The persistence layer must not reserialize or alter runner-supplied snapshot bytes and must not reconstruct missing fields from natural-language answers.

The missing specification is implementation-critical: there is no frozen persistence module name distinct from the future harness, no frozen exported function/class names, no signatures for run initialization, provider-event publication, raw-event lookup/binding, post-controller sink construction, transition tracking, or error types/codes, and no uniquely specified ownership boundary between those primitives and the later harness.

## 5. Provider envelope state model

The frozen, unimplemented model is:

```text
unstarted
-> intent
-> invoking
-> returned_raw | failed | unknown
```

`intent` must be durably published before thunk invocation and permanently consume the one-attempt authorization. `invoking` must be durable immediately before entering the thunk. A nonempty returned string permits one immutable `returned_raw` event. A definitive provider exception permits only `failed`; timeout, cancellation, connection ambiguity, lost acknowledgement, or invoking-state interruption permits only `unknown`. Failed or unknown attempts are consumed and are never retried. No implementation of these transitions was created.

## 6. Post-controller sink input and validation

The already frozen runner callback input remains:

```text
(sample_id: str,
 sequence: int,
 record_snapshot_json: bytes,
 record_snapshot_sha256: str) -> Awaitable[None]
```

Any future persistence implementation must, before decoding or creating a sink temp file:

- require the exact next one-based hold7 pair in this order: `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05`;
- recompute lowercase SHA-256 over the exact supplied bytes and require equality with the supplied SHA;
- require exactly one prior durable `returned_raw` event for the same sequence and sample, with no competing sequence/sample claim;
- bind the request fingerprint from that raw event rather than synthesize it;
- decode only after exact-byte SHA verification, require the frozen snapshot/schema/source-map versions, and require `record.record.question_id == sample_id`;
- require SHA-256 identity between the prior exact raw returned text encoded as UTF-8 and `record.raw_alias_answer` encoded as UTF-8;
- publish the original snapshot bytes as the snapshot authority without reserialization or mutation.

No sink implementation or binding lookup was created.

## 7. Atomic write, conflict rejection, and partial/failure semantics

The frozen publication contract requires a fixed same-directory temp and final, absence and non-symlink checks, exclusive temp creation, complete write plus file `fsync`, rechecks, hard-link no-replace publication, parent-directory `fsync`, owned-temp removal, and cleanup directory `fsync`. Existing/raced finals, temps, or symlinks must be rejected without overwrite, alternate naming, resume, repair, or replacement.

The distinct post-controller commit states must remain:

```text
temp_written
final_link_published
parent_fsync_confirmed
callback_acknowledged
```

A visible final is not by itself proof of durability or callback acknowledgement. Any final with uncertain parent durability or missing live callback acknowledgement remains exactly `post_controller_commit_unknown` and is not completed. A partial durable prefix is evidence only; it is never a clean or smaller success. Write, validation, collision, transition, cleanup, or callback errors must propagate and stop later samples. No atomic-publication primitive was implemented.

## 8. Mapping to frozen architecture and implementation plan

| Frozen requirement | This stage disposition |
|---|---|
| Two-hook separation between provider raw facts and post-controller snapshot facts | preserved by making no widening implementation |
| Exact runner snapshot bytes and independent SHA verification | contract recorded; implementation blocked |
| Exact one-based fixed hold7 order and immutable join identity | contract recorded; implementation blocked |
| Fresh isolated run directory and immutable event layout | not created; implementation blocked |
| Same-directory exclusive temp plus atomic hard-link no-replace publication | contract recorded; primitive/API unspecified |
| Four sink commit states and `post_controller_commit_unknown` | contract recorded; implementation blocked |
| No controller/taxonomy/citation/typed/relation/scope/boundary/RC3 duplication | satisfied; none added |
| No answer-text parsing or snapshot reserialization | satisfied; none added |
| No overwrite, retry, resume, regeneration, alternate path, or swallowed failure | satisfied; none added |
| Implementation sequence stage 2 before full harness stage 3 | stopped because stage-2 file/module/API is not uniquely frozen |

The plan proposes `results_v3/min_exec_v1/execute_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1.py` as a future API-harness implementation file. It separately orders “serializer/sink fake-validation implementation” before “API harness implementation”, but it does not state whether the partial primitives must live in that future harness file, nor does it define a separate primitives file. Creating the proposed file now would therefore choose a module boundary and partial-harness surface not uniquely authorized by the frozen text.

## 9. Explicitly not run or performed

- no project module import or execution;
- no Python interpreter, serializer execution, AST parse, compile, or `py_compile`;
- no test, `pytest`, unit test, validator, fake case, failure injection, harness, dry-run, or replay;
- no provider preflight, API, provider, network, retrieval, generation, retry, regeneration, or cache path;
- no `.env`, credential, token, key, base URL, endpoint, header, secret, or environment-value inspection;
- no controller, taxonomy, evaluation, protocol, citation, typed, relation, scope, semantic-boundary, or RC3 occurrence execution;
- no run directory, event directory, provider artifact, snapshot artifact, simulated artifact, receipt, manifest, or observation output;
- no static review or next-stage validation.

Only permitted raw SHA/stat, exact-path status/diff checks, exact-text reads/checks, and this note creation were performed.

## 10. Blocking findings

Blocking finding: the frozen architecture/plan does not uniquely specify all three items required by the task's fail-closed gate:

1. **Persistence filename:** no distinct persistence-primitives file is named. The only proposed new Python file is the future complete API harness.
2. **Module boundary:** the plan separates persistence-primitives implementation from later full-harness implementation but does not say whether primitives belong in the harness file or a separate module.
3. **Public interface:** behavior and schemas are specified, but exported callable/type names, signatures, construction inputs, transition/publication methods, lookup/binding interface, and fixed exception surface are not.

These omissions permit multiple materially different implementations and cannot be resolved without inventing design. Therefore no persistence code may be created under the current frozen authority.

## 11. Readiness

```text
prospective_RC3_hold7_API_observation_persistence_primitives_implementation_failed_stop
```

This is a failed implementation stop caused by an under-specified frozen implementation boundary. It is not persistence-primitives validation, harness readiness, provider/API readiness, a hold7 pass, RC3 stability, a fresh-provider pass, or authorization to enter API execution.
