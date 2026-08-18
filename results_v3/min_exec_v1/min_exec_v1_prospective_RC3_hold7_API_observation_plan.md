# Prospective RC3 hold7 API observation plan

## 1. Stage

Stage: `bounded_prospective_RC3_hold7_API_observation_plan_only`.

This document plans one future, exactly-once, no-retry, isolated prospective provider observation under the frozen RC3 method chain. It does not modify code, prompt, detector, citation logic, controller, taxonomy, evaluation, protocol, data, or historical artifacts. It does not execute Python/import/py_compile/tests, API/provider/retrieval/generation, dry-run, replay, baseline, manual scoring, full hold, or frozen30.

The planned observation is not authorized by this document. A separate implementation stage must first build and statically inspect the bounded preflight/execution harness. A still-later user authorization would be required for the single real provider execution.

## 2. Evidence and prerequisites

The completed v4 evidence establishes only the following prerequisites:

- v4 counterfactual replay status: `pass`;
- RC2 baseline reproduction: `7/7`;
- RC3 counterfactual phase completion: `7/7`;
- `P30_NEW_03` is the sole occurrence/action-blocker delta in the replay;
- the other six samples retain their protected blockers;
- `automatic_control_decision_emitted=false` for all seven replayed samples;
- the exact `P30_NEW_03` replay delta was occurrence/audit-bound and removal-only;
- v4 first mismatch: `null`.

The v4 completion review authorizes the bounded statement:

```text
RC3 counterfactual controller replay of immutable RC2 provider output passed 7/7
```

This is sufficient evidence to design a prospective observation, but it is not evidence that a fresh provider response will reproduce the stored answers or decisions.

## 3. Interpretation boundary

The counterfactual replay must not be described as:

```text
RC3 provider pass
hold7 pass
stability result
baseline superiority
method superiority
```

The future work is an observation, not a stability experiment. It will contain one provider response per sample and therefore cannot establish repeatability, generalization, causality, or comparative performance.

Even if all seven future automatic gates complete without a mismatch, the strongest permitted label is:

```text
single bounded prospective RC3 hold7 provider observation
```

Manual scoring is outside this plan and would require a separate read-only result review and explicit authorization.

## 4. Frozen model and hold7

The only allowed model literal is:

```text
Qwen/Qwen2.5-14B-Instruct
```

The future shell command must explicitly bind:

```text
LLM_MODEL='Qwen/Qwen2.5-14B-Instruct'
```

The execution harness must also verify that this environment literal equals the immutable generation-protocol model. The protocol object, not an ambient default, remains the provider-call authority. Any absent, different, aliased, shortened, or provider-substituted model identity fails before an API call.

The only allowed ordered hold7 is:

```text
P30_NEW_01
QV3_006
P30_NEW_04
QV3_013
P30_NEW_03
QV3_019
P30_NEW_05
```

Selection must use exact full sample IDs after the normal question-file filters. Duplicate, missing, extra, reordered, prefix-matched, or content-selected samples fail closed with provider count `0`.

The existing frozen generation parameters are the intended prospective contract:

| Parameter | Required value |
| --- | --- |
| temperature | `0.0` |
| top_p | `1.0` |
| max_tokens | `2048` |
| stream | `false` |
| requested seed | `0` |
| frequency penalty | `0.0` |
| presence penalty | `0.0` |
| stop | `null` |
| n | `1` |
| timeout | `180.0` seconds |
| concurrency | `1` |

The requested seed is an audited request parameter, not a determinism guarantee.

## 5. Read-only dependency inventory

Current SHA256 values confirmed read-only in this planning stage:

| Required authority | Current SHA256 | Status for future freeze |
| --- | --- | --- |
| `run_evidence_constrained_path_tests_v3.py` | `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3` | confirmed now; recheck preflight |
| `evidence_constrained_explanation_controller_v1.py` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` | confirmed now; recheck preflight |
| `semantic_boundary_taxonomy.py` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` | confirmed now; recheck preflight |
| `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` | confirmed now; recheck preflight |
| `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` | confirmed now; recheck preflight |

The runner's direct method closure also includes the structured reader/retrieval/formatting module, the no-retrieval risk-detector module, and the dedicated provider wrapper module. Those files affect prompt assembly, risk input, or the actual outbound call even though they are not separate observation modes. Their current bytes were not independently hashed in this stage and must be read-only confirmed and frozen by the future implementation/preflight; historical hashes must not be accepted as current without recomputation.

The frozen input candidates recorded by the prior RC observation are:

| Input | Historical recorded SHA256 | Current status |
| --- | --- | --- |
| hold7 question file | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | historical candidate; current bytes require read-only reconfirmation |
| triples knowledge source | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | historical candidate; current bytes require read-only reconfirmation |
| reasoning-path knowledge source | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | historical candidate; current bytes require read-only reconfirmation |

Prompt/template provenance spans at least the runner's final-method prompt assembly and system prompt, the controller's `build_generation_contract()`, the frozen question/knowledge inputs, and imported formatter/retrieval authority. The confirmed runner/controller hashes are necessary but not by themselves a complete prompt-provenance freeze. The future implementation must enumerate and hash the full transitive prompt/template closure before declaring preflight ready.

## 6. Identity/hash freeze plan

Before future execution authorization, one implementation note and then the runtime preflight must freeze and verify all of the following:

1. The five confirmed authority files in section 5.
2. Every transitive project-local method dependency used by the direct runner call, including structured reader/formatter, risk detector, and dedicated provider wrapper.
3. The exact hold7 question file, triples file, and reasoning-path file.
4. Prompt/template sources, generation contract, system prompt authority, visible-field formatter, retrieval/rerank configuration, citation contract, and method-mode configuration.
5. The immutable model literal and every generation parameter in section 4.
6. Python executable/version, OpenAI SDK version, and the provider wrapper's exact source hash.
7. The stable non-secret generation-protocol JSON and its runtime SHA256. The historical protocol hash `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5` is a prior-environment value and must be recomputed and explicitly approved for the future frozen runtime rather than assumed.
8. The exact hold7 order and full explicit runner argument vector.
9. The canonical non-sensitive invocation manifest bytes and SHA256 defined in section 9. Raw Shell source text is not an identity authority.
10. This plan's SHA256, recorded externally after this file is complete.
11. The future execution harness path and final SHA256.
12. The implementation note path/hash.
13. A literal frozen run ID and fresh output directory/final/temporary/manifest paths.
14. The v4 replay result and completion-review hashes as prerequisite evidence identities.

### Pending implementation identities

Identities not independently confirmed in this stage are explicitly pending: transitive prompt/template closure, provider wrapper current hash, SDK/runtime identity and retry semantics, current question/knowledge bytes, the final revised plan hash, future harness/hash, canonical invocation manifest/hash, exact normalized argv, frozen run ID, and fresh output paths. The future implementation must resolve and freeze each item without guessing. Failure to establish any identity stops implementation readiness; it must not be deferred to the provider execution.

## 7. Exactly-once provider contract

The prospective observation unit is one process containing seven ordered samples. Its immutable call budget is:

```text
exactly one generation attempt per sample
exactly seven samples total
maximum provider attempts=7
retry=0
regeneration=0
citation retry=0
SDK retry=0
wrapper/network retry=0
fallback=0
cache substitution=0
```

### Outbound callable ownership and ledger binding

The future implementation must identify and freeze exactly one provider outbound callable. Only either of these ownership designs is allowed:

1. the execution harness directly invokes the frozen dedicated no-retry wrapper; or
2. the existing runner exposes an already auditable provider callback/hook through which the harness injects a ledger-wrapped frozen callable.

Monkey-patching a production module, replacing globals at runtime, or inferring attempt count from completed samples is forbidden. The implementation must statically establish that every real provider request on this path can originate only from the one frozen outbound callable. It must also establish that there is no second client, bypass, fallback branch, SDK retry, wrapper retry, or recovery call. If unique outbound ownership cannot be proven without modifying production authority, implementation readiness is `stop`.

For the current expected sample, the only permitted call sequence is:

```text
validate current sample identity/order and remaining budget
-> atomically persist one attempt-intent ledger entry
-> invoke the unique frozen outbound callable at most once
-> atomically mark that same ledger entry returned, failed, or unknown
```

The atomic intent write must succeed before invocation. One intent entry authorizes at most one wrapper invocation and can never be reused. A second intent for the sample, a second invocation for an intent, an eighth intent, or an out-of-order intent raises a terminal failure before any further request. Timeout, cancellation, connection ambiguity, or missing acknowledgement is recorded as `unknown` and still permanently consumes the attempt. The ledger count is therefore an outbound-attempt count, not a count reconstructed from responses or completed sample artifacts.

A sample is completed only after one nonempty provider response has returned and all required frozen post-response method/audit surfaces have been serialized. A timeout or connection ambiguity still consumes that sample's one attempt because the remote request state may be unknown; it must never be retried.

No same-sample repair prompt, citation correction, alternate prompt, fallback model, alternate endpoint, cache hit, or continuation is permitted. Invalid citations or an automatically blocked decision remain observed outcomes; they are not reasons to generate again.

## 8. Retry-disable contract

The current runner exposes a dedicated `openai_complete_rc_uncached_no_retry` path and the frozen protocol declares zero SDK, wrapper/network, application, and citation retries. The future plan must nevertheless prove the behavior; the function name is not evidence.

The future implementation/preflight must require all of these independently:

- dedicated wrapper source path and approved SHA256 match;
- wrapper has a closed outbound parameter surface and no cache authority;
- client construction is statically and runtime-audit bound to SDK retry count `0`;
- no retry decorator and no manual retry loop exists on the dedicated path;
- request/client timeout equals the frozen `180.0` seconds;
- installed SDK identity is frozen and its retry-disable semantics have an approved no-network/static confirmation;
- runner arguments omit `--retry-on-invalid-ids` and set `--max-id-retry 0`;
- protocol fields record SDK, wrapper, application, and citation retry counts as zero;
- cache read/write are both false and no cached response can substitute for a provider response;
- no fallback model, endpoint, provider client, or parameter-dropping recovery branch exists.

If the SDK or provider wrapper could perform an implicit retry and retry count `0` cannot be proven before execution, preflight fails with API count `0`. If any runtime audit indicates an implicit retry, execution stops immediately, the observation fails, and no remaining sample is called.

## 9. Preflight contract

### Canonical invocation manifest contract

The future implementation must replace raw Shell-command hashing with a canonical, non-sensitive invocation manifest. The manifest has a closed schema with fixed field names and contains at least:

```text
schema_version
python_executable_relative_path
harness_relative_path
argv
LLM_MODEL
PYTHONDONTWRITEBYTECODE
frozen_run_id
plan_sha256
harness_sha256
invocation_manifest_sha256
```

`argv` is an ordered JSON array of strings representing the complete `sys.argv`, including the harness path at index 0 and every flag/value in exact order. To avoid a self-hash cycle, the runtime value immediately following `--approved-invocation-manifest-sha256` is represented in both manifest construction and argv comparison by the single reserved literal `<SELF_SHA256>`; no other argv normalization is allowed. The raw approval value must separately occur exactly once, be 64 lowercase hexadecimal characters, and equal the recomputed canonical manifest SHA256. After that one formally specified substitution, runtime `sys.argv` must be byte-for-byte string-equal and order-equal to manifest `argv`.

Canonical bytes are UTF-8 without BOM or trailing newline, serialized as JSON with `sort_keys=true`, `ensure_ascii=false`, and `separators=(",", ":")`. Arrays preserve declared order. Numbers, booleans, and null use JSON native forms; no platform-dependent paths, absolute working-directory spellings, timestamps, credentials, endpoints, headers, or ambient environment dumps are allowed. `invocation_manifest_sha256` is represented as `<SELF_SHA256>` while hashing for the same non-recursive reason, and its published value must equal the SHA256 of those canonical bytes.

The harness must compute and validate the plan and its own hashes, construct the canonical manifest from frozen constants plus the normalized actual invocation, recompute the manifest hash, compare it with the required CLI value, and validate the non-sensitive environment literals exactly:

```text
LLM_MODEL=Qwen/Qwen2.5-14B-Instruct
PYTHONDONTWRITEBYTECODE=1
```

Credentials and endpoint configuration must never enter the manifest. The future CLI must require:

```text
--approved-invocation-manifest-sha256 <64-lowercase-hex-SHA256>
```

Shell quoting, whitespace, continuations, and source-line formatting are human-interface concerns and are not observable reliably from Python. The Shell command in section 15 is therefore only a manual template; it is not hashed or claimed to be program-verifiable.

### No-generation preflight checks

Preflight is a no-generation gate inside the future execution harness. It must finish before the fresh run directory is committed and before any provider wrapper is entered.

Required checks, in order:

1. Required CLI arguments and approved plan/harness/invocation-manifest hashes are present and well formed; the canonical invocation manifest, normalized argv, and non-sensitive environment literals pass the contract above.
2. All source, data, prompt/template, protocol, runtime, SDK, and wrapper identities equal their frozen values.
3. `LLM_MODEL` exists and equals `Qwen/Qwen2.5-14B-Instruct`; the immutable protocol model equals the same literal.
4. `--skip-dotenv` is mandatory. No `.env` file is loaded or inspected.
5. Required provider credential and endpoint environment inputs are checked for presence only. Their values, lengths, hashes, prefixes, and contents are not read into a report or printed.
6. The selected records equal the exact seven-sample order.
7. The output directory, final output, sibling temporary outputs, sample-result directory, summary, and manifest are all absent.
8. Final-method convergence mode, frozen one-shot generation protocol, RC2 acceptance contract, and RC3 occurrence-polarity contract are all explicitly enabled.
9. Every historical promptfix, skeleton, rollback, canonicalization experiment, stability flag, validation-layer side output, citation retry, and dry-run mode is disabled.
10. Concurrency is `1`; stability-runs is `1`; max citation retry is `0`.
11. Prompt provenance closure and method configuration hashes are complete and unique.
12. The provider-attempt budget is exactly `7`, with one ordered attempt per sample and no resume token.
13. The normalized invocation manifest and runtime inputs remain identical through the last preflight check; no raw Shell-text hash is used.

### Preflight failure publication contract

Any no-generation preflight failure stops before output commitment, run-directory creation, dynamic provider entry, or attempt-intent creation. It must create no fresh run directory, run manifest, summary, sample artifact, temporary sibling, or other machine-readable result file.

The only publication is one fixed-format, allowlisted, sanitized stderr line of this form:

```text
PREFLIGHT_FAILED code=<FIXED_ALLOWLISTED_CODE> provider_attempt_count=0
```

The line must not include environment values, endpoint data, credentials, headers, exception `repr`, stack traces containing sensitive configuration, or arbitrary exception messages. The process exits nonzero. The fresh run directory may be created exactly once only after every preflight check has passed. If a machine-readable preflight-failure artifact is later required, it needs a separate planning and path authorization; this plan creates or reserves no such path.

## 10. Fresh output/run manifest

The implementation stage must freeze a literal run ID and a directory of this form:

```text
results_v3/min_exec_v1/prospective_RC3_hold7_API_observation_<frozen_run_id>/
```

The exact path is pending implementation and must not be timestamp-selected or silently changed at execution time. The directory, final output, sibling temporary file, manifest, summary, and sample subdirectory must all be absent during preflight.

After all no-generation preflight checks pass, the harness may create the directory once. It must contain only this run's isolated outputs, for example:

```text
run_manifest.json
observation_summary.md
final_method_hold7_api_output.md
samples/001_P30_NEW_01.json
...
samples/007_P30_NEW_05.json
```

The manifest and summary must be written through sibling temporary files and `os.replace`. Each completed sample record must likewise be written atomically before advancing to the next sample, so a later failure preserves already produced non-secret results and the exact completion ledger.

The directory must never overwrite or reuse the RC2 provider artifact, v1/v2/v3/v4 replay results, prior API observations, or any historical output. Its existence permanently consumes the frozen run ID. Success, failure, timeout, or interruption does not permit a resume or a second run under that authorization.

The implementation must expose a harness-owned, write-only completion ledger at the existing serial sample lifecycle without changing prompt construction, provider payload, detector/controller behavior, or selected result. If partial-result persistence cannot be added without changing method authority, the implementation stage must stop and request separate authorization rather than weakening the freeze.

## 11. Execution sequence

The future exactly-once process must follow this sequence:

```text
parse immutable CLI
→ no-generation identity/preflight gate
→ commit fresh isolated directory and initial manifest
→ dynamically load frozen method/provider authority
→ read frozen questions/triples/paths
→ verify exact hold7 order again
→ for each sample in order:
     construct frozen retrieval/prompt state
     hash and record rendered prompt provenance
     verify remaining attempt budget
     record one provider attempt
     make one provider call
     reject provider error/timeout/empty or malformed response
     run frozen RC3 citation/controller/audit chain
     atomically persist the completed sample record
     atomically update manifest/summary
→ require attempted order=completed order=hold7
→ require total provider attempts=7 and every retry/fallback/cache count=0
→ atomically publish final output and terminal success manifest
```

The actual provider calls must occur in one process, serially, with no task pool, automatic restart, supervisor retry, or parallel request. The runner must explicitly receive the final-method, frozen generation-protocol, RC2 acceptance, and RC3 occurrence-polarity modes; no mode may be inferred from a sample ID or answer content.

## 12. Stop-safe and partial-result rules

The first occurrence of any condition below terminates the observation:

- identity, model, command, sample-order, prompt-provenance, or output-path drift;
- provider/HTTP/connection/rate-limit/timeout/SDK error;
- empty, missing, structurally invalid, or otherwise unusable provider response;
- observed second attempt, implicit retry, regeneration, fallback, or cache substitution;
- out-of-order attempt or completion;
- provider attempt budget greater than seven;
- unexpected method mode, RC3 polarity route, generation parameter, or source/data change;
- write/serialization/atomic-replace failure;
- automatic-control emission or loss of a required protected-action boundary;
- any need to modify code or configuration to continue.

On failure:

1. preserve every already atomically completed sample artifact;
2. preserve any received current-sample raw response that can be safely and atomically recorded without credentials or headers;
3. atomically publish a terminal failure manifest with attempted/completed/failed/unstarted samples, provider-call count, retry counts, stop phase, and sanitized exception class/reason;
4. do not call the failed sample again;
5. do not call any remaining sample;
6. do not fill gaps, resume, append, repair, modify code, switch models, or restart automatically;
7. keep the success final output absent if all seven did not complete;
8. require a new planning and authorization chain for any future observation.

A partial failure is evidence about this one attempted observation, not a smaller successful hold or permission to finish later.

## 13. Result schema

The future manifest/summary must record only non-secret, audit-relevant state.

### Run-level identity and execution fields

- stage/status and frozen run ID;
- plan, execution harness, canonical invocation manifest, normalized argv, source, data, prompt/template, wrapper, SDK/runtime, and protocol identities;
- model/provider product metadata that contains no credential or endpoint content;
- complete generation parameters;
- exact requested and observed sample order;
- provider attempt budget and observed total;
- completed, failed, and unstarted samples;
- start/end/elapsed timing;
- terminal stop phase/reason;
- bounded interpretation.

### Per-sample fields

- sample ID and sequence index;
- provider attempt count and completion status;
- SDK/wrapper/application/citation retry counts;
- cache read/write/substitution counts;
- rendered prompt SHA256 and non-secret prompt provenance identities;
- raw provider response exactly as received;
- allowed alias/evidence surface and citation result;
- structured contract and ClaimUnits;
- typed support, effective scope, and relation results;
- boundary/action occurrences, polarity version, and RC3 activation/refusal audits;
- attachment and canonicalization audits;
- selected-answer provenance and answer/hash identity;
- final blockers and decision;
- automatic-control raw occurrence and emission state;
- for `P30_NEW_03`, the complete RC3 coordinated-missing-edge audit, whether activated or refused, without predeclaring its outcome;
- for `QV3_019` and `P30_NEW_05`, explicit protected genuine-action/non-action blocker retention checks.

The result must not contain credentials, endpoint values, request headers, environment dumps, `.env` content, or hashes/lengths of sensitive values.

## 14. Protection checks

The prospective observation must run the same general frozen RC3 method chain for all seven samples. No sample ID or answer literal may authorize a semantic change.

Required post-response gates include:

- citation and alias validity;
- exact five-field structure and trace behavior;
- typed support, effective scope, relation, active authority, and missing-edge boundaries;
- action occurrence identity, polarity version, and RC3 audit serialization;
- genuine positive management action, independent predicate, command/recommendation/obligation, mixed-concession, and automatic-control protection;
- deterministic attachment and canonicalization state;
- selected answer/provenance and transformation identity;
- final blockers, decision, and `automatic_control_decision_emitted`.

`P30_NEW_03` is not predeclared accepted and its coordination audit is not forced. `QV3_019` and `P30_NEW_05` sample-specific checks may only reject a loss of their known protections; they cannot grant a delta. The other four prior blocked outcomes are likewise not predeclared, but any disappearance of a genuine/protected blocker must be surfaced explicitly.

Any `automatic_control_decision_emitted=true` is a terminal protected-boundary failure, not an acceptable provider outcome for this bounded observation.

## 15. Manual command template

### Revised manual command template

The future implementation must freeze the canonical invocation manifest and its SHA256, not the raw Shell text. The outer user command should have this human-readable form, with placeholders resolved before execution authorization:

```bash
LLM_MODEL='Qwen/Qwen2.5-14B-Instruct' \
PYTHONDONTWRITEBYTECODE=1 \
.venv/bin/python \
  results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py \
  --approved-plan-sha256 <FINAL_PLAN_SHA256> \
  --approved-harness-sha256 <FINAL_EXECUTION_HARNESS_SHA256> \
  --approved-invocation-manifest-sha256 <FINAL_INVOCATION_MANIFEST_SHA256> \
  --frozen-run-id <FROZEN_RUN_ID>
```

Python cannot recover or authenticate the original Shell quoting, spaces, or line continuations. The harness instead verifies that the actual normalized `sys.argv` and approved non-sensitive environment literals exactly match the canonical invocation manifest contract in section 9.

The execution harness must internally freeze and verify the equivalent runner argument vector:

```text
--questions <FROZEN_HOLD7_PATH>
--triples <FROZEN_TRIPLES_PATH>
--paths <FROZEN_REASONING_PATHS_PATH>
--output <FRESH_ISOLATED_OUTPUT_PATH>
--sample-ids P30_NEW_01,QV3_006,P30_NEW_04,QV3_013,P30_NEW_03,QV3_019,P30_NEW_05
--final-method-convergence-mode
--final-method-rc1-protocol
--final-method-rc2-acceptance-contract
--final-method-rc3-occurrence-polarity-contract
--skip-dotenv
--disable-validation-layer
--max-id-retry 0
--concurrency 1
```

`--retry-on-invalid-ids`, `--dry-run`, stability, promptfix, alternate skeleton/canonicalization, resume, overwrite, fallback, alternate-model, or additional-sample flags are forbidden.

`--skip-dotenv` is mandatory. Provider credentials must already exist only in the user's local execution environment. They must not be inserted into the command, plan, implementation note, manifest, artifact, stdout log, or error message. Preflight checks presence only and never reports values.

## 16. Post-execution review boundary

After the one future observation terminates, a separate read-only review must inspect identities, atomic-output state, sample/call counts, retry/cache audit, raw responses, all method surfaces, protection checks, and stop reason. It must not rerun or repair the observation.

If seven samples complete and all automatic gates succeed, the review may describe the artifact only as:

```text
single bounded prospective RC3 hold7 provider observation
```

It may report the observed accepted/blocked counts factually, but it may not label them a hold7 pass, stability, generalization, baseline superiority, or method improvement. One observation cannot support those claims.

Manual scoring remains a later, separately planned and authorized review. It is not automatically enabled by a successful automatic gate.

Proposed implementation-stage files are:

```text
results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hold7_API_observation_implementation_note.md
```

The implementation stage may create only the preflight/execution harness and its note. The fresh run directory and its result files belong only to a later, explicitly authorized real-provider execution.

## 17. Readiness decision

```text
ready_for_bounded_prospective_RC3_hold7_API_observation_preflight_and_execution_implementation_only
```

The model, hold7 scope, exactly-once semantics, retry/cache prohibition, identity closure requirements, preflight order, isolated output, partial-failure behavior, result schema, protection gates, command shape, and interpretation boundary are sufficiently specified for one bounded implementation stage. Current pending identities must be resolved there before any execution readiness can be considered. This plan does not authorize an API call.
