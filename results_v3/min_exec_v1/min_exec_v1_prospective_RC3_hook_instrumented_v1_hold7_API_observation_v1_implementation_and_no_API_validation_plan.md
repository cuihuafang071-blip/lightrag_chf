# prospective RC3 hook-instrumented v1 hold7 API observation v1 implementation and no-API validation plan

## 1. Stage

```text
stage=bounded_prospective_RC3_hold7_API_observation_implementation_and_no_API_validation_plan_only
APPROVED_STAGE=bounded_prospective_RC3_hold7_API_observation_implementation_and_no_API_validation_plan_only
APPROVED_ARCHITECTURE_DESIGN_SHA=8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702
APPROVED_CLOSEOUT_PLAN_SHA=7b656f6c6147ce9767cb499c0ef34db4480107a103117f37655530e4751bf45c
APPROVED_RUNNER_SHA=5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce
FROZEN_MODEL=Qwen/Qwen2.5-14B-Instruct
STOP_AFTER=implementation_and_no_API_validation_plan_report
```

This stage translates the approved architecture into a future modification, serialization, commit, lifecycle, failure-injection, and staged-validation contract. It is plan-only. It made no code change; created no harness or run directory; executed no Python, project import, AST parser, test, harness, dry-run, replay, provider, network, retrieval, generation, controller, taxonomy, evaluation, or protocol operation; and performed no provider preflight. It did not inspect `.env` or any credential, token, endpoint, base-URL, header, or secret value.

The only file created by this stage is this report. Existing files and artifacts remain byte-for-byte outside this stage's write authority.

## 2. Approved identities

The following identities were observed read-only and matched the approved or upstream-frozen values:

| Authority | Path | Observed SHA-256 | Disposition |
|---|---|---|---|
| architecture design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_architecture_and_partial_persistence_design.md` | `8f06c5d1a953bd51e3f9672bf958c37956c5c6a2fc25bc0496f4f5dd94b11702` | approved identity match |
| closeout/API-observation plan | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_closeout_and_bounded_API_observation_plan.md` | `7b656f6c6147ce9767cb499c0ef34db4480107a103117f37655530e4751bf45c` | approved identity match |
| no-API completion review v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_completion_review_v2.md` | `41a371ad536c6d9999a92c310ac388447f7724b4847a84dc36553e474b2d5d23` | upstream frozen evidence |
| current runner | `run_evidence_constrained_path_tests_v3.py` | `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce` | approved identity match |
| no-API harness | `results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py` | `5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984` | design precedent only |
| no-API implementation note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_implementation_note.md` | `40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09` | design precedent only |
| historical API harness | `results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py` | `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` | immutable historical reference; not reusable authority |
| controller | `evidence_constrained_explanation_controller_v1.py` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` | must remain unchanged |
| taxonomy | `semantic_boundary_taxonomy.py` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` | must remain unchanged |
| evaluation | `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19ddf3c33e358a276559e1f114` | must remain unchanged and disabled in the frozen vector |
| protocol | `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` | must remain unchanged |
| provider wrapper | `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` | must remain unchanged |
| fixed hold7 TSV | `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | exact seven rows/order frozen |
| v4 result | `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md` | `31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527` | counterfactual evidence only |
| v4 completion review | `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_v4_completion_review.md` | `b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57` | counterfactual evidence only |

Frozen order:

```text
1 P30_NEW_01
2 QV3_006
3 P30_NEW_04
4 QV3_013
5 P30_NEW_03
6 QV3_019
7 P30_NEW_05
```

The future implementation must re-observe all implementation-critical identities and freeze the newly created files. An identity mismatch is a stop, not authority to repair or substitute a file.

## 3. Exact runner diff plan

### 3.1 Sole existing-file modification

Only `run_evidence_constrained_path_tests_v3.py` may receive the following narrow future change. No other existing source file may be modified.

1. Extend standard-library imports only as needed for strict recursion: `math`, `Enum`, and `dataclasses.fields`/`dataclasses.is_dataclass`. Existing `json` and `hashlib` remain the JSON and SHA authorities. Do not add a third-party serializer.
2. Add this type authority beside `ProviderCallEnvelope`:

```text
PostControllerRecordSink = Callable[
    [str, int, bytes, str],
    Awaitable[None],
]
```

The positional callback contract is exactly `(sample_id, sequence, record_snapshot_json, record_snapshot_sha256)`. `sample_id` is `str`; `sequence` is one-based `int`; the snapshot is immutable UTF-8 JSON `bytes`; SHA is lowercase 64-hex over those exact bytes; the awaited result is `None`.

3. Immediately after `EvidenceQuestionResult`, add the pure function:

```text
serialize_evidence_question_result_snapshot(
    result: EvidenceQuestionResult,
) -> bytes
```

Its entire contract is section 4. It has no I/O and invokes no project behavior.

4. Add one final keyword-only parameter to `run_records` after the current `provider_call_envelope` parameter:

```text
post_controller_record_sink: PostControllerRecordSink | None = None
```

5. At the current inline construction site (current approved runner lines 6499–6607), change only the ownership/order shape:

```text
current:  results.append(EvidenceQuestionResult(...))
future:   sample_result = EvidenceQuestionResult(...)
          if post_controller_record_sink is not None:
              record_snapshot_json = serialize_evidence_question_result_snapshot(sample_result)
              record_snapshot_sha256 = sha256(record_snapshot_json)
              await post_controller_record_sink(
                  sample_result.record.question_id,
                  run_index,
                  record_snapshot_json,
                  record_snapshot_sha256,
              )
          results.append(sample_result)
```

This is an order contract, not permission to alter constructor arguments. All 66 constructor fields, their values, and their current order remain unchanged. The exact order is:

```text
controller returns
-> selected-answer evidence/non-evidence recheck completes
-> elapsed_seconds captured
-> full sample_result constructed
-> if sink is non-None, serialize exact sample_result
-> hash exact snapshot bytes
-> await sink exactly once
-> only after successful sink return, results.append(sample_result)
-> only after append, loop may advance
```

No `try/except` may swallow a serializer or sink exception. No `finally` may append after failure. A failure before sink acknowledgement prevents current append and prevents the next record from starting.

6. Add one final keyword-only parameter to `async_main` after `provider_call_envelope`:

```text
post_controller_record_sink: PostControllerRecordSink | None = None
```

7. Add exactly one `run_records` keyword binding in `async_main`:

```text
post_controller_record_sink=post_controller_record_sink
```

The object is passed unchanged. There is no CLI flag and no global registration or monkey-patch seam.

### 3.2 Sink-None zero-difference contract

When `post_controller_record_sink is None`:

- the serializer is not called;
- no snapshot bytes or snapshot SHA are constructed;
- no callback or callback-owned I/O occurs;
- the existing constructor is evaluated once with the same arguments;
- the same `EvidenceQuestionResult` object is appended once at the same semantic point;
- exception propagation, list order, return value, `RC1ObservationState`, `write_results`, output rendering, validation-layer reachability, and operation counts remain unchanged;
- `elapsed_seconds` remains captured before result construction as in the approved runner; sink latency is never folded into that field;
- no prompt, retrieval, reranking, narrowing, provider, citation, controller, taxonomy, evaluation, protocol, canonicalization, template, or wrapper statement changes.

Static review must prove the prescribed changed AST nodes and prove all other runner AST/source regions unchanged. Runtime validation must not use the production provider route to establish this contract.

## 4. Serializer schema

### 4.1 Versioned envelope

The serializer output is a closed JSON object:

```text
{
  "schema_version": "evidence_question_result_snapshot_v1",
  "source_map_version": "evidence_question_result_source_map_v1",
  "record": <complete primitive projection of EvidenceQuestionResult>
}
```

No other top-level key is allowed. `record` must contain exactly the following 66 required keys, including `rc1_generation_audit` even when its value is `null`:

```text
record
triples
paths
topic_hints
v3_2_gate_context
v3_2_gate_status
v3_2_primary_evidence_hit
v3_2_semantic_fail_count
v3_2_manual_scoring_ready
v3_2_hard_narrowing_removed_ids
v3_2_direct_prompt_evidence_ids
v3_2_blocked_ids_present_in_prompt
p30_new_05_minimal_fix_applied
p30_new_05_filtered_or_demoted_ids
p30_new_05_fix_reason
raw_top_triples
raw_top_paths
reranked_top_triples
reranked_top_paths
min_rerank_score
evidence_traceability_gate_applied
prompt
answer
citation_constraint_version
raw_citation_constraint_audit
alias_map
raw_alias_answer
detected_aliases
valid_aliases
invalid_aliases
malformed_aliases
direct_global_ids_detected
canonical_citations
canonical_answer
rendered_answer
citation_constraint_status
citation_constraint_blocking
citation_constraint_failure_reasons
citation_format_recoverability_audit_version
citation_format_recoverability_status
citation_format_recoverability_edits
recoverable_citation_validation_answer
recoverable_surface_citation_status
recoverable_surface_citation_failure_reasons
prompt_global_id_leakage_detected
prompt_global_id_leakage_terms
citation_retry_effective_enabled
citation_retry_disabled_reason
retry_on_invalid_ids
max_id_retry
initial_answer
initial_evidence_check
retry_attempts
final_answer
final_evidence_check
id_retry_status
non_evidence_risks
evidence_check
skeleton_template_audit
v3_4_skeleton_template_audit
canonicalization_audit
v3_3_boundary_canonicalization_audit
method_controller_audit
elapsed_seconds
dry_run
rc1_generation_audit
```

Before projection, `dataclasses.fields(EvidenceQuestionResult)` must equal this frozen tuple exactly in membership and declaration order. Missing, extra, renamed, duplicated, or reordered top-level fields fail closed before sink invocation. The serializer must not silently adapt to a later dataclass revision.

### 4.2 Recursive primitive projection

The recursion order and rules are frozen:

1. `None` becomes JSON `null`.
2. An `Enum` instance becomes a recursive projection of `.value`; enum class objects are rejected.
3. A dataclass instance becomes an object containing every declared dataclass field exactly once; field names must be strings. Dataclass classes are rejected. Recursion uses `dataclasses.fields`/`getattr`, not `asdict`, so every value passes the same type gate.
4. A `dict` becomes a JSON object only when every key is an exact `str`; values recurse. Non-string keys fail closed.
5. A `list` preserves order and recurses item by item.
6. A `tuple` becomes a JSON array, preserves order, and recurses item by item.
7. Exact primitives `str`, `bool`, and `int` are retained. Type tests must prevent `bool` from being accidentally treated as an integer branch.
8. A `float` is retained only when finite. `NaN`, positive/negative infinity, or any non-finite value fails closed.
9. `set`, `frozenset`, `Path`, `bytes`, `bytearray`, `memoryview`, generators, iterators, arbitrary mappings/sequences, class objects, and every unknown object type are rejected with a fixed serializer error class/code.

There is no `default=str`, `repr`, string fallback, field dropping, sorting of semantic lists/tuples, set conversion, or answer-text parsing.

### 4.3 Canonical bytes and hash

The only canonical encoding is equivalent to:

```text
json.dumps(
    payload,
    ensure_ascii=False,
    sort_keys=True,
    separators=(",", ":"),
    allow_nan=False,
).encode("utf-8")
```

No trailing newline, BOM, indentation, platform newline, or alternate normalization is added. The sink must independently recompute:

```text
record_snapshot_sha256 = lowercase sha256(record_snapshot_json).hexdigest()
```

and require exact equality with the runner-supplied SHA before decoding or publication. Re-encoding and hashing a parsed object is not a substitute for hashing the supplied bytes.

### 4.4 Source map and no reconstruction

`evidence_question_result_source_map_v1` maps output facts only to paths under `record` or the harness journal. Required examples are:

| Output fact | Sole source |
|---|---|
| sample ID | `record.record.question_id` |
| raw answer | raw event text, hash-equal to `record.raw_alias_answer` |
| selected answer | `record.method_controller_audit.selected_answer` |
| observation final answer | `record.answer`; must equal selected answer |
| legacy ID-retry final surface | `record.final_answer`, explicitly labeled legacy |
| final decision/blockers | `record.method_controller_audit.final_decision` and `.final_blocking_reasons` plus stable blocker fields inside retained audits |
| retry/cache facts | `record.rc1_generation_audit` when non-null |
| request fingerprint | unique prior returned-raw journal event; never synthesized by serializer |

The serializer and sink must not run controller, taxonomy, evaluation, retrieval, reranking, narrowing, provider, parsing of answer prose, Markdown parsing, citation repair, or natural-language reconstruction. Any absent required field is an error; it remains absent/unknown in failure evidence and is never filled.

## 5. Sink commit semantics

### 5.1 Immutable no-replace publication

Every event final is immutable and is published only from a same-directory, fixed-name owned temp. The future implementation contract is:

1. Before temp creation, require the final and temp paths absent and non-symlink.
2. Create temp with exclusive creation; never follow a symlink.
3. Write canonical bytes, flush, and `fsync` the temp file.
4. Recheck temp type and final absence/non-symlink.
5. Atomically publish with a same-directory no-replace primitive. The planned standard-library candidate is hard-link publication from the owned temp to the absent final; it must be proven on the approved filesystem. `os.replace` is prohibited for immutable event finals.
6. `fsync` the parent directory after final-link publication.
7. Remove only the owned temp and `fsync` the parent again for cleanup durability.
8. Never overwrite, rename to an alternate final, retry under another name, resume, or repair.

If atomic no-replace or directory `fsync` cannot be proven on the actual approved filesystem, implementation stops before any no-API execution and before provider planning.

### 5.2 Four distinct sink states

The sink must track, and the validator must inject failure around, these non-collapsible states:

| State | Exact meaning | May count post-controller durable? | May count completed sample? |
|---|---|---:|---:|
| `temp_written` | complete canonical temp bytes were file-`fsync`ed; final absent | no | no |
| `final_link_published` | absent final name was linked atomically; parent durability not confirmed | no; visible is not durable | no |
| `parent_fsync_confirmed` | final link and its containing directory were `fsync`-confirmed | yes, subject to valid binding/hash | no |
| `callback_acknowledged` | cleanup completed and the awaited sink returned normally to the runner in the live process | yes | yes |

The post-controller final file itself records `sample_status=post_controller_record`, not `completed`. Completion is a lifecycle conclusion requiring callback acknowledgement. A later immutable manifest may record acknowledged completions only from live-process evidence; it may not infer acknowledgement from file presence alone.

### 5.3 Failure-point durable state

| Failure/interruption point | Honest durable state |
|---|---|
| before temp exclusive create | no post-controller artifact; current sample not completed |
| during temp write or file `fsync` | final absent; temp absent/incomplete/cleanup-unknown as actually observed; not durable; stop |
| after `temp_written`, before final link | durable temp may remain; final absent; not completed; run ID consumed |
| final-link failure with final absent | temp may remain; no durable post-controller final; stop |
| raced/existing final or symlink | collision; never inspect as owned evidence, never overwrite; run ID consumed; stop |
| after `final_link_published`, before parent `fsync` | final may exist but durability unknown; fixed state `post_controller_commit_unknown`; not completed |
| parent `fsync` failure | final may exist but durability unknown; `post_controller_commit_unknown`; not completed |
| after `parent_fsync_confirmed`, before cleanup/return | post-controller content is durable but callback acknowledgement is unknown; `post_controller_commit_unknown`; not completed |
| temp unlink or cleanup-directory-`fsync` failure | durable final may exist, acknowledgement absent; `post_controller_commit_unknown`; not completed |
| sink raises instead of returning | no callback acknowledgement; if any final exists, `post_controller_commit_unknown`; not completed |
| normal sink return observed by runner | `callback_acknowledged`; current sample may transition to completed and append; no later sample may precede this point |
| process loss with a final present and no trustworthy live acknowledgement record | always `post_controller_commit_unknown`; never directly `completed` |

The fixed literal is exactly:

```text
post_controller_commit_unknown
```

It applies whenever a final exists but either directory durability or callback acknowledgement is uncertain. It must not be converted to completed during read-only review.

## 6. Harness lifecycle

### 6.1 Per-sample state machine

The future harness freezes this forward-only machine:

```text
unstarted
-> intent
-> invoking
-> returned_raw | failed | unknown

returned_raw
-> post_controller_record
-> completed
```

Meanings:

- `intent`: immutable intent is durable before the runner-owned thunk is entered and permanently consumes the sample's only provider-attempt authorization.
- `invoking`: immutable invoking event is durable immediately before the one allowed thunk call.
- `returned_raw`: the exact nonempty `str` returned at the current wrapper/runner boundary is durably published with its hash and request fingerprint. This is not wire-level provider metadata.
- `failed`: a definitive provider exception was observed; no raw return exists.
- `unknown`: timeout, cancellation, connection ambiguity, lost acknowledgement, or process interruption leaves provider outcome ambiguous; the attempt is consumed and never retried.
- `post_controller_record`: a complete, hash-bound snapshot passed schema and raw binding and its final reached `parent_fsync_confirmed`.
- `completed`: the same sink call was acknowledged to the runner. It does not mean the run-level final output or success manifest exists.

Only `returned_raw` may enter controller/post-controller processing. `failed` and `unknown` are terminal for the run. A raw-return publication failure prevents envelope return to the runner, so controller processing does not start. A controller, serializer, binding, or sink failure stops the current sample and leaves every later sample `unstarted`.

### 6.2 Raw and sink binding

The exact join key is:

```text
(frozen_run_id, sequence, sample_id, request_fingerprint)
```

The sink accepts a snapshot only when there is exactly one prior durable `returned_raw` event for the same one-based sequence and sample ID; no other event claims that sequence or sample; the request fingerprint is lowercase SHA-256; runner-supplied snapshot SHA equals the hash of exact bytes; decoded snapshot versions match; `record.record.question_id` equals the callback sample ID; and:

```text
sha256(returned_raw.runner_provider_return_text UTF-8 bytes)
== sha256(record.raw_alias_answer UTF-8 bytes)
```

The raw event SHA binds the complete canonical raw-event bytes, while `raw_answer_sha256` binds the exact returned string. Missing, duplicate, reordered, mismatched, or already-consumed binding fails before sink temp creation.

### 6.3 Run-ID consumption and pre-provider stop

At the first preflight check, the harness must test the complete frozen inventory, including the fixed outside-run pre-provider receipt, proposed run directory, all event directories, every final, every fixed temp, final runner output, terminal manifest, success manifest, result, receipt, and invocation manifest. Any existing path, temp, final, directory, or symlink permanently consumes that run ID and stops. It is never deleted or reused.

A preflight failure before a run directory exists may publish exactly one non-sensitive, identity-bound outside-run receipt using the immutable publication contract. The receipt itself consumes the run ID. If the receipt path already exists or publication is uncertain, emit only a fixed safe code and stop. A runner-created run directory before provider intent also consumes the run ID even if no provider attempt occurs.

The harness must accommodate the current runner's unchanged freshness contract: external preflight proves the run directory absent; `async_main` creates the approved output parent; the first envelope/sink operation verifies it is the newly created exact directory and that all event children remain absent. The harness must not pre-create the runner output directory in conflict with `prepare_rc1_fresh_output`.

### 6.4 Publication conditions

| Artifact | Allowed condition | Forbidden condition |
|---|---|---|
| raw event final | wrapper thunk returned the exact string; raw event reached parent `fsync`; intent/invoking are unique and ordered | failed/unknown provider, raw temp/link/fsync uncertainty, duplicate/reordered attempt |
| post-controller final | unique durable raw exists; schema/SHA/sample/raw binding passed; post-controller final reached parent `fsync` | missing/duplicate/reordered raw, controller failure, serializer failure, any binding mismatch |
| terminal failure manifest | first failure is known, run directory exists, its final/temp are fresh, and publication remains safe | preflight receipt-only stop; collision; attempt to replace success evidence; arbitrary exception text |
| runner final output | `run_records` returned all seven records and unchanged `write_results` succeeded | any sample not completed, any provider failed/unknown, any sink failure, partial hold |
| success completion manifest | seven returned-raw finals, seven post-controller finals, seven callback acknowledgements, seven completed samples, exact order/bindings, all prohibited counts zero, runner final output verified and durability-confirmed, and no terminal failure manifest | any unknown count/state, missing output, final-output write/durability failure, terminal failure, manifest collision |
| bounded result | only after success manifest, or a clearly labeled failure result after terminal manifest; never as a smaller success | partial bundle relabeled pass, missing/unknown facts reconstructed |

If final runner-output durability cannot be confirmed without altering its bytes, success-manifest publication stops. A future static/fake stage must prove a read-only file and parent-directory `fsync`/verification sequence on the approved filesystem; otherwise this remains a blocker.

## 7. Artifact/state schema

### 7.1 Proposed immutable layout

The date/run ID below remains a proposal and must be freshness-reviewed and frozen later:

```text
results_v3/min_exec_v1/
  prospective_RC3_hook_instrumented_v1_hold7_API_observation_20260718_prospective_rc3_hook_instrumented_v1_hold7_api_obs_01/
    run_opened.json
    events/
      001_P30_NEW_01/
        01_intent.json
        02_invoking.json
        03_returned_raw.json | 03_failed.json | 03_unknown.json
        04_post_controller_record.json
      002_QV3_006/...
      003_P30_NEW_04/...
      004_QV3_013/...
      005_P30_NEW_03/...
      006_QV3_019/...
      007_P30_NEW_05/...
    terminal_failure_manifest.json | completion_manifest.json
    operation_counts.json
    observation_result.md
    final_method_hold7_api_output.md
```

No mutable ledger is the sole authority. Immutable event presence is the durable prefix. Any review projection must preserve unknown states and must not rewrite events.

### 7.2 Closed event fields

All event objects include `schema_version`, `stage`, `frozen_run_id`, `sequence`, `sample_id`, `event_type`, approved non-secret identity hashes, `event_payload_sha256`, and their event-specific required fields. Unknown top-level fields fail validation.

`01_intent.json` additionally requires `request_fingerprint`, attempt budget, frozen order SHA, and `provider_attempt_count_for_sample=1`. `02_invoking.json` binds the SHA of the intent. Exactly one of the terminal `03_*` files is allowed. `03_returned_raw.json` requires the exact returned text, `raw_answer_sha256`, request fingerprint, wrapper invocation count `1`, and prior event SHAs. Failed/unknown artifacts use only a fixed sanitized class/code; they contain no exception `repr`, traceback, arbitrary message, environment, headers, endpoint, or secret material.

`04_post_controller_record.json` has this closed surface:

```text
schema_version=prospective_rc3_post_controller_record_v1
stage
frozen_run_id
sequence
sample_id
request_fingerprint
raw_event_sha256
raw_answer_sha256
record_snapshot_sha256
record_snapshot
snapshot_schema_version=evidence_question_result_snapshot_v1
source_map_version=evidence_question_result_source_map_v1
operation_counts
sample_status=post_controller_record
failure_phase=null
```

The file does not claim callback acknowledgement. Terminal/success manifests separately list `callback_acknowledged_samples`, `completed_samples`, `post_controller_commit_unknown_samples`, `failed_sample`, and `unstarted_samples`.

### 7.3 Run terminal schema

The first failure phase is selected from a fixed allowlist, never inferred from prose:

```text
preflight
run_directory_creation
intent_publication
invoking_publication
provider_failed
provider_unknown
raw_temp_write
raw_final_link
raw_parent_fsync
raw_callback_return
controller_or_answer_processing
snapshot_serialization
post_controller_binding
sink_temp_write
sink_final_link
sink_parent_fsync
sink_callback_ack
runner_final_write
runner_final_durability
operation_count_validation
terminal_manifest_write
completion_manifest_write
```

`terminal_failure_manifest.json` records the greatest verified durable prefix and may itself be absent if its publication fails. `completion_manifest.json` records only full success and includes exact SHA-256 inventory for every final artifact. The two manifest finals are mutually exclusive.

## 8. Operation-count schema

Every count is an object, not a bare ambiguous integer:

```text
{
  "value": <nonnegative integer or null>,
  "basis": "observed_event" | "runner_audit" | "static_derived" | "unknown",
  "scope": "run" | "sample",
  "evidence_refs": [<immutable event or source-map references>]
}
```

`null` is required whenever the value cannot be established; it must use `basis=unknown`. Counts must not be inferred from missing files when publication itself may have failed.

| Counter | Definition and basis |
|---|---|
| `process_count` | one approved harness/runner OS process; `observed_event` from receipt/run-open evidence; no child runner or restart |
| `provider_attempt_count` | count of unique durable intent events; `observed_event`; an ambiguous attempt remains counted |
| `provider_invocation_count` | count of unique durable invoking events whose thunk entry was observed; `observed_event`; kept separate from intent |
| `returned_generation_count` | count of wrapper-thunk returns, represented by returned-raw lifecycle; `observed_event`; if raw publication fails after return, return may be recorded in terminal manifest but `raw_durable_count` remains lower |
| `raw_durable_count` | count of `03_returned_raw` finals with parent `fsync` confirmed; `observed_event` |
| `post_controller_durable_count` | count of bound post-controller finals at `parent_fsync_confirmed`; `observed_event`; excludes final-visible/commit-unknown cases |
| `completed_sample_count` | count of samples with live callback acknowledgement; `observed_event`; never inferred from final presence alone |
| `sdk_retry_count` | `runner_audit` from each complete `rc1_generation_audit`; before a record exists, zero may be `static_derived` only from independently frozen SDK closure; otherwise `unknown` |
| `transport_retry_count` | `static_derived` from frozen HTTPX/HTTPCore route closure because runner audit has no distinct transport field; any unclosed source is `unknown` and blocks success |
| `wrapper_network_retry_count` | `runner_audit` when snapshot exists, otherwise independently frozen `static_derived` closure or `unknown` |
| `application_retry_count` | explicit application-level second provider invocation count; `observed_event`; must be zero and is distinct from regeneration |
| `application_regeneration_count` | `runner_audit` when snapshot exists; otherwise `static_derived` route closure or `unknown` |
| `citation_retry_count` | `runner_audit`; also bind `retry_attempts`, `citation_retry_effective_enabled`, and `max_id_retry`; no inferred repair |
| `cache_read_count`, `cache_write_count`, `cache_substitution_count` | `runner_audit` booleans plus `static_derived` route closure; no combined cache count |
| `fallback_count` | `static_derived` from frozen route/harness contract; any reachable provider/model fallback makes value `unknown`/failure, never zero by assumption |
| `triple_retrieval_call_count` | for a sample with durable intent, `static_derived=1` from the triple-family `retrieve_with_topic_rerank` call preceding provider entry; before intent after an interruption, `unknown`; unstarted sample `0` |
| `path_retrieval_call_count` | same rule for path family; never merged with triple retrieval |
| `triple_topic_rerank_stage_count` | `static_derived=1` at the same combined triple call site; label `combined_retrieval_rerank_call=true` to avoid claiming a second function call |
| `path_topic_rerank_stage_count` | same rule for the combined path call site |
| `triple_min_rerank_filter_count`, `path_min_rerank_filter_count` | separate `static_derived=1` per sample that reached durable intent |
| `evidence_traceability_gate_triple_count`, `evidence_traceability_gate_path_count` | `static_derived=0` under the frozen false flag; no generic gate count |
| `v3_2_target_gate_triple_count`, `v3_2_target_gate_path_count` | separate `static_derived` values from the persisted nonempty/empty gate context plus frozen branch; if current sample lacks snapshot, `unknown` |
| `hard_narrowing_triple_count`, `hard_narrowing_path_count` | separate `static_derived=1` for a sample with durable intent |
| `primary_support_supplement_triple_count` | `static_derived=1` for a sample with durable intent; no path equivalent is invented |
| `p30_new_05_filter_triple_count`, `p30_new_05_filter_path_count` | separate `static_derived=1` call counts; whether the fix applied is retained separately from snapshot fields |
| `controller_processing_count` | `observed_event=1` only after post-controller record is durable and callback acknowledged; after raw return without record it is `unknown`, never `0`; unstarted is `0` |
| `taxonomy_evaluation_count` | `static_derived=0` for the disabled validation layer; taxonomy/evaluation results are not recreated |

There is no single `retrieval_count`, `rerank_count`, or `narrowing_count` used as a substitute for the separate family/stage counters. Aggregates may be display-only sums after all components are known and must retain the component values and bases.

## 9. Failure matrix

The future no-API validator must implement the following local-fake matrix. Every row starts from fresh case-local paths, injects exactly one failure, checkpoints the case, stops at first failure, and asserts no network/provider wrapper/secret access.

| Case | Injection/assertion | Required result |
|---|---|---|
| sink-None regression | prescribed runner AST with sink `None`; serializer/sink are unreachable | same constructor/append/return route; zero sink/serializer events |
| seven sink order/uniqueness | seven synthetic finalized snapshots in frozen order with distinct raw events/fingerprints | exactly seven sink calls, sequences 1–7, no duplicate/eighth, each acknowledged before the next starts |
| snapshot completeness | all 66 fields and nested controller/generation audits | exact schema accepted; source-map paths present |
| snapshot immutability | sink receives bytes; mutate source nested list after serialization and attempt sink-side mutation | bytes/hash unchanged; live `sample_result` cannot be mutated through callback |
| unknown/missing type | delete required key; add unsupported set/Path/bytes/unknown object; nonfinite float; non-string dict key | serializer fails closed; no sink temp; no reconstruction/stringification |
| raw hash/fingerprint binding | matching unique raw event and snapshot raw answer | one post-controller final with exact join key and both hashes |
| missing binding | no prior raw event | no sink temp/final; stop |
| duplicate binding | two raw claims for same sequence/sample or reused raw event | no sink temp/final; stop |
| reordered binding | callback sample/sequence differs from next frozen pair | no sink temp/final; later sample unstarted |
| raw-answer mismatch | raw text hash differs from snapshot `raw_alias_answer` | no sink temp/final; fixed binding failure |
| provider definitive failure | fake thunk raises classified definitive exception | intent+invoking+failed only; no raw/sink; later samples unstarted |
| provider unknown | timeout/cancellation/connection ambiguity fake | intent+invoking+unknown only; attempt consumed; no retry |
| raw write failure | fail raw temp write/file fsync | provider return counted if observed; raw durable 0; controller not started; stop |
| raw link failure | fail no-replace link | temp prefix only; raw durable 0; stop |
| raw directory-fsync failure | final visible but durability unknown | raw commit unknown; controller not started; no completed claim |
| controller-before-sink failure | after durable raw, inject answer-processing/controller exception before callback | raw retained; no sink call/final; current failed; later unstarted |
| sink temp failure | fail exclusive create/write/file fsync | no sink final; no append; later unstarted |
| sink link failure | fail no-replace link with final absent | `temp_written`; no durable sink final; no append |
| sink parent-fsync failure | fail after final link | fixed `post_controller_commit_unknown`; not completed; no append/next sample |
| sink ack/cleanup failure | final durable, then fail cleanup or before normal return | fixed `post_controller_commit_unknown`; not completed; later unstarted |
| sink fails at N | parameterize N=1..7 | `<N` acknowledged completions preserved; N has exact durable prefix; callback/provider counts stop at N as applicable; N+1..7 unstarted |
| final write failure | seven raw and acknowledged sink records, then unchanged runner final write fails | no successful runner output; terminal failure manifest allowed; no completion manifest |
| final durability failure | runner returns/output exists but read-only durability confirmation fails | output not accepted as success; terminal failure; no completion manifest |
| terminal-manifest write failure | inject temp/link/fsync failure | prior event prefix unchanged; terminal manifest absent/unknown; never publish success |
| completion-manifest write failure | full prerequisites pass, then success-manifest publication fails | raw/sink/output retained; no success claim/result; run ID consumed |
| no-overwrite final collision | pre-create any planned final | preflight/case stops; existing bytes unchanged |
| temp collision | pre-create fixed sibling temp | stop; no alternate temp/name; existing bytes unchanged |
| symlink collision | final/temp/run-directory/receipt is symlink | stop without following or replacing target |
| concurrent no-replace collision | create final between recheck and link | link fails; raced final not treated as owned evidence |
| retry zero | fake second thunk call plus static SDK/transport/application route audit | second call rejected; every retry class remains separately zero; ambiguity consumes attempt |
| cache/regeneration/fallback | inject or expose any nonzero/reachable route | fail; no success manifest |
| `P30_NEW_04` protection | frozen local stored-answer/controller fixture | preserve primary-evidence/citation/provenance, typed missing-edge and genuine-action rejection-only surfaces; no forced acceptance |
| `QV3_019` protection | frozen local stored-answer/controller fixture | preserve citation/provenance true invariant, typed/relation/genuine-action protections |
| `P30_NEW_05` protection | frozen local stored-answer/controller fixture | exact value/count/order identity for structured, scope, typed, relation, adjacent-drift/unsupported-promotion, and genuine-action blockers |
| `P30_NEW_03` action-code protection | frozen local stored-answer/controller fixture | `action_codes_added=[]`; any permitted occurrence change remains source-bound and removal-only |
| automatic-control protection | seven frozen local fixtures | raw occurrence and decision-emission facts retained separately; `automatic_control_decision_emitted=false` for 7/7 |
| no-network/no-secret | install local fail-fast guards around socket/DNS/HTTP/provider-wrapper and disallow dotenv/config-value access | all network/provider counts 0; no secret/config value read or serialized |

Protection cases execute the current controller at most once per immutable local fixture only in the later exactly-one no-API validation. They are validation evidence, not a way to fill an API artifact. No API artifact may be repaired from those results.

## 10. No-API validation plan

### 10.1 Validator boundary

The future validator is a new versioned file with no import-time execution. Before dynamic project load it verifies raw-byte identities, exact paths, fixed order, approved logical versions, and absence of its own one-shot result directory. It uses only local synthetic/frozen fixtures and fake zero-argument callables. It must not call the real provider wrapper, construct an SDK client, open a socket, resolve DNS, perform HTTP, read `.env`, inspect any credential/configuration value, run retrieval against external systems, generate text, run project dry-run, replay a provider, or create an API observation directory.

The validator records `api=0`, `provider=0`, `network=0`, `generation=0`, `dry_run=0`, and `provider_replay=0`. The stored-answer protection layer is labeled `stored_answer_counterfactual/controller_fixture_validation`, not replay.

### 10.2 Layer order and stop rule

The exact validation layer order is:

```text
identity_and_static_diff
serializer_schema
sink_commit_primitives
provider_envelope_and_raw_publication
sink_binding_and_order
failure_prefix_matrix
operation_count_projection
protected_invariants
no_network_and_interpretation
```

Every declared case begins `unstarted`, transitions to `running`, and checkpoints immediately after `pass` or `failed`. The first failed case marks its layer failed and leaves all later cases/layers unstarted. A checkpoint failure rolls the in-memory pass back and fails closed. No case, layer, or whole validator may be resumed.

### 10.3 Static/runtime split

- AST/text checks prove the exact runner diff, sink-None conditional reachability, serializer/sink/append order, one propagation path, one sink call site, unchanged prompt/retrieval/controller/provider regions, disabled validation layer, and no added route.
- Serializer unit cases use synthetic complete `EvidenceQuestionResult` instances or a structurally exact approved fixture and exercise only the pure serializer.
- Sink/commit/failure cases call the new harness's persistence components directly with fake raw events and immutable snapshot bytes; they do not call `run_records` or a provider.
- Existing one-shot thunk behavior is revalidated only with the local private validation seam and fake callables, never the real observation seam.
- Protected-invariant cases may invoke the current controller once per immutable local stored-answer fixture; their results remain inside the no-API result and cannot populate future provider artifacts.
- `sink=None` behavior is established by AST-preservation plus a local non-provider fixture route if one can be proven not to invoke project dry-run/retrieval/provider. If no such safe runtime route exists, the runtime subcase is marked blocked rather than using dry-run or monkey-patching; static proof remains necessary but is not mislabeled as runtime equivalence.

### 10.4 Exactly-one validation output

After implementation and independent static/hash review, one separately approved command may execute the validator exactly once. It creates one identity-bound validation directory with one execution receipt, case state, immutable failure ledgers/artifacts, result, and completion review input. Any success, failure, crash, existing path, temp, or symlink consumes its validation run ID. No rerun, resume, repair, or second directory is allowed.

Passing requires every matrix case to pass, no first failure, all prohibited operation counts zero, exact inventory/SHA agreement, and no unstarted case. A separate clean read-only completion review must then verify the frozen output. A validator pass is still no-API evidence only.

## 11. Proposed files

### 11.1 Future existing-file modification

```text
run_evidence_constrained_path_tests_v3.py
```

Only the exact section-3 change is permitted.

### 11.2 Future new implementation/review files

```text
results_v3/min_exec_v1/execute_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_implementation_note.md
results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_no_API.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_no_API_validation_result.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_static_review_and_hash_freeze.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_no_API_validation_completion_review.md
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_invocation_manifest.json
```

The outside-run pre-provider receipt and API run directory are prospective execution artifacts, not implementation-stage outputs. Their exact paths, all child finals/temps, and their absence must be frozen later.

The historical API harness and historical no-API bundle remain immutable. The new harness may reuse reviewed design patterns but may not import, edit, or present the old harness as current authority.

## 12. Implementation sequence

Each stage requires its own approved input hashes and hard stop. Failure, uncertainty, collision, or incomplete evidence at any stage prohibits entry to the next stage.

1. **Runner narrow change.** Apply only section 3; create the serializer/type/parameters and inline-constructor refactor. Stop after an implementation note and raw SHA capture. No validator, test, harness, project import, or provider action in this stage.
2. **Serializer/sink fake-validation implementation.** Implement the immutable serializer/sink primitives and all fake cases without executing them. Resolve the hard-link/no-replace, file/parent `fsync`, cleanup, callback-ack, and `post_controller_commit_unknown` contracts. Stop if the platform contract cannot be proven.
3. **API harness implementation.** Create the new identity-gated API harness, lifecycle schemas, pre-provider receipt logic, operation-count projection, failure manifests, and final-output/success conditions. Do not run it, enter preflight, or read provider configuration.
4. **No-API validator implementation.** Create the one-shot validator and complete matrix. Do not execute it. Freeze its exact inventory and case order.
5. **Independent static review/hash freeze.** From raw bytes, independently review runner diff, serializer schema, harness state machine, validator matrix, source identities, filesystem primitives, absence of all proposed execution paths, and canonical invocation manifest. Any unresolved issue stops.
6. **Exactly-one no-API execution.** Only under a new explicit approval, execute the frozen validator once with local fakes/fixtures. Any outcome consumes its run ID; no retry/resume/rerun.
7. **No-API completion review.** Perform a separate read-only review of receipt, inventory, case state, result, ledgers, operation counts, and hashes. No repair or execution. A failure stops.
8. **Later bounded API planning.** Only after a passing completion review may a new task plan a bounded API observation. That later task must separately freeze current hashes and freshness. This report does not authorize provider preflight or API execution.

## 13. Protected invariants

1. The production route remains `async_main -> run_records -> llm_complete_rc1 -> runner-owned invoke_once -> openai_complete_rc_uncached_no_retry`.
2. Prompt, system prompt, retrieval, reranking, narrowing, evidence sources, triples, paths, controller, taxonomy, evaluation, protocol, citation/alias rules, detector thresholds, templates, and wrapper remain unchanged.
3. No prompt stacking, citation repair, detector relaxation, natural-language field recovery, regeneration, fallback, cache substitution, or manual scoring is introduced.
4. Sink `None` is behaviorally inert; sink non-`None` only observes an already-finalized result snapshot.
5. The sink never receives or mutates the live result object.
6. Raw and post-controller facts bind only through run ID, exact order, sample ID, request fingerprint, raw hash, snapshot hash, and immutable event SHAs.
7. One intent authorizes at most one provider thunk call. Failed/unknown/ambiguous attempts are consumed and never retried.
8. A serializer, binding, persistence, sink, append, manifest, or final-output failure cannot trigger provider/retrieval/controller again and cannot start the next sample.
9. Missing/unknown facts remain missing/unknown; a final path is not proof of durability or acknowledgement.
10. `P30_NEW_04`, `QV3_019`, and `P30_NEW_05` checks are rejection-only. They may stop but cannot force acceptance, rewrite an answer, or add a delta.
11. `P30_NEW_03` must have no newly added action code. Any local occurrence effect remains source-bound and removal-only; the plan does not predeclare a fresh-provider occurrence or decision.
12. Raw automatic-control occurrences and `automatic_control_decision_emitted` are distinct retained facts; emission must be false for all seven completed samples.
13. Evaluation/taxonomy validation-layer outputs remain not run under the frozen prospective vector and are never reconstructed.
14. Provider-response model metadata remains unavailable on the unchanged wrapper contract and must be recorded as unobserved, not inferred from the requested model.
15. No partial bundle may be called a smaller success, hold7 pass, RC3 stability, provider determinism, generalization, baseline superiority, full-hold/frozen30 result, or manual score.

## 14. Blocking uncertainties

The plan is complete for minimal-implementation review, but implementation remains blocked until later stages resolve all of the following:

1. The runner type, serializer, sink parameter, and post-controller call site do not yet exist.
2. Full recursive serialization of the current nested dataclass/type surface has not been executed or proven; unsupported-type behavior must pass the closed matrix.
3. Atomic hard-link no-replace publication, file `fsync`, directory `fsync`, cleanup durability, and collision behavior have not been proven on the approved filesystem.
4. Callback acknowledgement cannot be inferred after process loss. The required fail-closed disposition is `post_controller_commit_unknown`; no future review may guess completion.
5. The unchanged runner's final output publication does not itself establish the new success-manifest durability contract. A safe read-only durability confirmation must be proven or success readiness stops.
6. The new API harness, no-API validator, implementation note, static review, invocation manifest, one-shot no-API result, and completion review do not exist and have no approved hashes.
7. The proposed API run ID/path has not been freshly approved. Any receipt, directory, final, temp, or symlink at the later frozen inventory consumes the ID.
8. Provider behavior, returned text, failure classification, response metadata, and all fresh-answer protection outcomes remain unknown by design.

There is no blocker that requires widening this plan to prompt/controller/wrapper changes. If a blocker cannot be closed under the narrow design, the required action is to stop before the next stage.

## 15. Readiness

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_minimal_implementation_review_only
```

This is readiness only to review the exact future runner diff, serializer/sink contracts, API-harness/no-API-validator file proposals, failure matrix, and staged hard stops. It is not code-change authorization by itself, no-API execution authorization, provider-preflight readiness, API readiness, hold7 pass, RC3 stability, manual-scoring readiness, full-hold readiness, frozen30 readiness, or baseline readiness.
