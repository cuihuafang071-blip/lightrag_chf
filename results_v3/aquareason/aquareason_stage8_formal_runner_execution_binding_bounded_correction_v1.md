# AquaReason Stage 8 formal runner execution-binding bounded correction v1

## Scope and outcome

This bounded correction changed only the Stage 8 formal runner execution binding and its tests. It did not change benchmark construction, frozen benchmark artifacts, prompts, response schemas, provider semantics, retrieval, controller, evaluators, gold, availability, baseline definitions, or research metrics.

Result: **PASS**.

- The source-mutation API switch was removed.
- API mode is fail closed unless the caller supplies all three runtime conditions: `mode=api`, `allow_api=true`, and an acknowledgement equal to the fully verified manifest hash.
- The CLI formal execution path now verifies the full manifest contract before API provider creation.
- A verified execution context, and then an explicitly authorized execution context, are required by the API execution layer.
- Run manifests and response records carry `execution_protocol_integrity_verified` and `verified_execution_protocol_hash`.
- No API, DeepSeek, provider smoke, or formal B0-B4 experiment run was performed.

## Enforced execution contract

`verify_execution_protocol_manifest(...)` now checks, before any API provider is created:

1. Canonical self-hash of the manifest with `formal_execution_protocol_hash` excluded.
2. Exact SHA-256 identities of all four frozen benchmark artifacts.
3. Formal case-set hash, case count, and case-order hash.
4. Current corpus, retrieval protocol, controller, and Stage 8 Protocol V2 hashes.
5. Provider settings, baseline access matrix, protocol authority map, and planned round counts.
6. Freshly recomputed prompt-template identities.
7. Freshly recomputed response-schema identities.
8. Exact source-file set and current on-disk SHA-256 for every source listed by the execution protocol.
9. Manifest, runner, and protocol-adapter versions.
10. The stable runtime-only API authorization policy.

Any mismatch raises before provider construction and yields zero API calls.

## Runtime authorization

The former `FORMAL_API_EXECUTION_AUTHORIZED = False` source gate no longer exists. Authorization is obtained only from the current verified manifest and an exact runtime acknowledgement. The future formal API command therefore requires no source, prompt, schema, or manifest mutation:

```text
--mode api
--allow-api
--acknowledge-execution-protocol-hash 9b4e001d55325b668a1fd2fabd1fef9e7c5c7f996c66758985fdd594c991f631
```

This report does not authorize that command and it was not executed.

## Manifest succession

Historical v1 was retained byte-for-byte:

- Path: `inputs/aquareason_stage8_formal/execution-preflight-v1/formal_execution_protocol_manifest.json`
- File SHA-256: `798e053745c1b2693ef6606a27bcb6deb3ba76de447c250ea815e577e924dfb4`
- Historical protocol hash: `b0cb9345aaa4b122a6eeeb024fa147fab05c3884c2ef987d072e98cf05a695ac`
- Current verifier result: expected rejection as historical-only.

Successor v2:

- Path: `inputs/aquareason_stage8_formal/execution-preflight-v2/formal_execution_protocol_manifest.json`
- File SHA-256: `1b6c267fe344fc778fce9ea027e2fdf61373fe5c85e721e36a34aeda1542763b`
- `FORMAL_EXECUTION_PROTOCOL_HASH_V2`: `9b4e001d55325b668a1fd2fabd1fef9e7c5c7f996c66758985fdd594c991f631`
- Manifest version: `stage8_formal_execution_protocol_manifest_v2`
- Runner version: `stage8_formal_b0_b4_runner_v2`
- Current full verification: PASS.

## Frozen-identity audit

- `FORMAL_CASE_SET_HASH`: `0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51`
- `formal_case_order_hash`: `4fdb6587a740870e017259adc9accaeee434cef8dbae4672600dd86b8d01bd63`
- `formal_case_manifest.json`: `cc252da64544a73ddee4bccb0e1ab05596c6decde6da7591e035d3c4aa9a6f77`
- `formal_hidden_gold.jsonl`: `6cb49f7c3e4bd66ff715af6e8589b2a6c07b6afa4ae2f32163c43d49b7acfd5d`
- `formal_public_cases.jsonl`: `7db3d6fb4978d24c51897b1252d23ed8ac5e23112996297c3edabc7873a493b4`
- `formal_static_validation_summary.json`: `b376d3cec8edf8877c7248a1e3db5eff85f0e4b877fc89a0841fae08e8ecac99`
- Corpus hash: `3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8`
- Retrieval protocol hash: `54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0`
- Controller hash: `0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e`
- Stage 8 V2 hash: `b7dde633ea4abeaf0de3d582ea167ba69ffbe8d295b046ccf15122cb2f9b571e`

All eight prompt-template hashes and all five response-schema hashes were recomputed and exactly matched the frozen v1 values. No prompt or schema identity changed.

Prompt-template hashes:

- `B0_FINAL_PROMPT_HASH = 574415f149fe8a40ce918002ee076a755c7b0659f79592cf952b8e27b1d3adf2`
- `B1_FINAL_PROMPT_HASH = a016ed6ae267d85cc5000b0b6456157cf0864a99a911a269726463b61126dd7d`
- `B2_SELECTION_PROMPT_HASH = 12e5adcd42e6a38c737cd9ca31d297c2b7f493d73e4a1986d3e413b1bfeb0d0e`
- `B2_FINAL_PROMPT_HASH = 1e1fc10179795a2dffb17beb4397ca74e68f98aa03a58e1f1d0a4c1068feb4f0`
- `B3_SELECTION_PROMPT_HASH = 12e5adcd42e6a38c737cd9ca31d297c2b7f493d73e4a1986d3e413b1bfeb0d0e`
- `B3_FINAL_PROMPT_HASH = 5a33209ac3cfe0e41a27fb2f3e5de054dd33c519dddd3bac82ecfaba57bbe664`
- `B4_SELECTION_PROMPT_HASH = 12e5adcd42e6a38c737cd9ca31d297c2b7f493d73e4a1986d3e413b1bfeb0d0e`
- `B4_FINAL_PROMPT_HASH = 7c830e38c304e6192af7233db7621cff07d603445ebebf20a2d6867a5e174ce5`

Response-schema hashes:

- `B0 = ef474521974a503463a2c87b91fee1aa405ef84b765b576a7dacb680c1a2d9cd`
- `B1 = 67aec85445dad802c2c19f0edd8cfc2353024f5c232c30cf679ac24fd6ade459`
- `B2 = 73c4e42a3cc317d504294edb85e57952df3f672be3e9241a7024ee68a725ec63`
- `B3 = a2c8ff101132a209706f173cb06c5e1f6e1b7e3d347ab6c79d177306ea260136`
- `B4 = 4d5ff37158d25c83155a6e505643a72b501c59ad48cd3aa90629a5c33d6d91f7`

## No-API preflight

- Status: `PASS_NO_API_PREFLIGHT`
- Baseline-case dry traversals: 160
- Simulated provider rounds: 256
- Provider-bound payloads checked: 256
- Schema-valid records: PASS
- Frozen evaluator compatibility: PASS
- Hidden-gold leakage guard and hidden-mutation invariance: PASS
- B3/B4 shared evidence, tool surface, retrieval, and runtime availability identity: PASS
- Raw response preservation: PASS
- Transport failure atomicity and no in-place retry: PASS
- Temporary artifact cleanup: PASS
- Repeated-build determinism: PASS
- `API_CALLS = 0`
- `PROVIDER_SMOKE_CALLS = 0`
- `EXPERIMENT_RUN = 0`

## Tests

New execution-binding tests cover required cases A-N plus verified identity recording. They verify missing `--allow-api`, missing acknowledgement, wrong acknowledgement, canonical hash mutation, runner and protocol source SHA mismatch, prompt mismatch, schema mismatch, provider-settings mismatch, case-order mismatch, successful no-network authorization, no source mutation, v1 rejection, and v2 acceptance.

- Targeted Stage 8 runner and binding tests: 39 tests, PASS.
- Entire AquaReason regression suite: 232 tests, PASS in 602.616 seconds.
- Python compilation check for changed runner and tests: PASS.

## Files

- Code modified: `aquareason/stage8_formal_runner.py`
- Existing test modified to follow the replacement authorization contract without weakening fail-closed coverage: `tests/aquareason/stage8_formal_runner_tests.py`
- Test created: `tests/aquareason/stage8_formal_execution_binding_tests.py`
- Manifest created: `inputs/aquareason_stage8_formal/execution-preflight-v2/formal_execution_protocol_manifest.json`
- Report created: `results_v3/aquareason/aquareason_stage8_formal_runner_execution_binding_bounded_correction_v1.md`
- Historical v1 manifest modified: NO.
- Benchmark files modified: NO.

## Final gate

- `BENCHMARK_FILES_MODIFIED = NO`
- `PROMPT_HASHES_UNCHANGED = PASS`
- `RESPONSE_SCHEMA_HASHES_UNCHANGED = PASS`
- `API_AUTHORIZATION_REQUIRES_SOURCE_MUTATION = NO`
- `EXPLICIT_RUNTIME_API_GATE = PASS`
- `EXECUTION_MANIFEST_INTEGRITY_ENFORCED = PASS`
- `SOURCE_HASH_ENFORCEMENT = PASS`
- `PROMPT_HASH_ENFORCEMENT = PASS`
- `SCHEMA_HASH_ENFORCEMENT = PASS`
- `PROVIDER_SETTINGS_ENFORCEMENT = PASS`
- `CASE_ORDER_ENFORCEMENT = PASS`
- `STALE_V1_MANIFEST_REJECTED_BY_CURRENT_RUNNER = PASS`
- `NEW_V2_EXECUTION_MANIFEST = PASS`
- `API_CALLS = 0`
- `ALL_NEW_TESTS = PASS`
- `ALL_AQUAREASON_REGRESSIONS = PASS`
