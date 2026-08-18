# RC1 post-tag identity and fresh hold7 API observation authorization plan

## 1. Stage

Stage:

`RC1_post_tag_identity_review_and_fresh_hold7_API_observation_authorization_design_only`

This is a static post-tag identity and execution-authorization design. No API, model, retrieval, dry-run, harness, or replay was run. No output directory was created. No git write operation or code/data modification was performed.

Only this plan and the provisional execution manifest were created. No secret, provider endpoint value, token, or request-header value was read or recorded.

## 2. Post-tag identity review

| Identity | Required | Observed | Result |
| --- | --- | --- | --- |
| branch | `aquaculture-v2-experiments` | same | PASS |
| HEAD | `d774551a438679acb136c4bac41868eeab4de448` | same | PASS |
| tag object type | annotated `tag` object | `tag` | PASS |
| tag target | authority commit | `d774551a438679acb136c4bac41868eeab4de448` | PASS |
| committed provisional manifest | `818fd4c5…` | exact match | PASS |
| required tag fields | complete | complete | PASS |

The annotated tag records the authority commit, provisional manifest hash, environment-bound protocol hash, 12/12 authority result, GP/FA counts, existing gate pass, no provider-observation authorization, and provider determinism limitation.

HEAD/tag identity pass:

`yes`

## 3. Authority tree and worktree review

All 12 authority paths were read from the tagged commit tree and independently SHA256-verified:

| Authority | SHA256 result |
| --- | --- |
| evidence runner | `19c198849571cc036e9d76e28ee4bc655ec47a82404afa33595303fe1e8e2c16` |
| structured dependency runner | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` |
| no-retrieval dependency runner | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` |
| controller | `58ef29c5956318eef97607620b95a14998e46ea75f5a52fc9387344a034d6468` |
| taxonomy | `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e` |
| evaluation | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |
| protocol | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` |
| completion wrapper | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` |
| frozen hold7 input | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` |
| frozen triples | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` |
| frozen paths | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` |
| validation harness | `2b2def9eb0e62cfc09c450577a255624227df1a35658b84816dd263a1fbfca24` |

Authority tree result:

`12/12 matched`

The same 12 working-tree paths have no diff from the authority commit.

Worktree authority drift:

`no`

## 4. Runtime/protocol identity

Observed runtime identity:

- Python executable: `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3`;
- Python version: `3.13.7`;
- OpenAI SDK version: `2.31.0`;
- reproduced protocol SHA256: `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`.

These exactly match the tagged protocol authority.

Python/SDK/protocol identity pass:

`yes`

## 5. Fixed observation scope

The only authorized sample order is:

1. `P30_NEW_01`;
2. `QV3_006`;
3. `P30_NEW_04`;
4. `QV3_013`;
5. `P30_NEW_03`;
6. `QV3_019`;
7. `P30_NEW_05`.

The observation is one process, one serial pass, one generation per sample, zero provider/SDK retry, zero wrapper/network retry, zero application regeneration, zero citation retry, and zero cache read/write.

Fixed sample order pass:

`yes`

No stability, baseline, full-question, resume, append, overwrite, failed-sample rerun, parameter-removal retry, or alternate-model fallback is authorized.

## 6. Fresh output preflight

Proposed directory:

`/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01`

Proposed final output:

`/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/final_method_hold7_api_output.md`

Sibling temp:

`/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/final_method_hold7_api_output.md.tmp`

Static checks, without creation:

- directory currently absent: yes;
- final output currently absent: yes;
- sibling temp currently absent: yes.

The user must rerun the same three absence checks immediately before manual execution. If any path exists, stop and design a new unique directory; do not delete, reuse, resume, append, or overwrite.

## 7. Unique manual command

The following is the sole authorized manual command. It checks only that the two required runtime inputs are present and nonempty; it does not print or serialize their values. It does not set or read an ambient model binding.

```bash
test -n "${SILICONFLOW_API_KEY:-}" && test -n "${SILICONFLOW_BASE_URL:-}" && /Library/Frameworks/Python.framework/Versions/3.13/bin/python3 /Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v3.py --questions /Users/cuihuafang/projects/LightRAG/results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --triples /Users/cuihuafang/projects/LightRAG/aquaculture_triples_v3.tsv --paths /Users/cuihuafang/projects/LightRAG/aquaculture_reasoning_paths_v3.md --output /Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/final_method_hold7_api_output.md --sample-ids P30_NEW_01,QV3_006,P30_NEW_04,QV3_013,P30_NEW_03,QV3_019,P30_NEW_05 --top-k-triples 10 --top-k-paths 4 --final-method-convergence-mode --final-method-rc1-protocol --skip-dotenv --disable-validation-layer --max-id-retry 0 --concurrency 1
```

Exact command prepared:

`yes`

This plan does not execute or authorize any altered command.

## 8. Frozen generation protocol

The command selects the committed RC1 protocol:

- model `Qwen/Qwen2.5-14B-Instruct`;
- temperature `0.0`;
- top_p `1.0`;
- max_tokens `2048`;
- stream `False`;
- requested seed `0`;
- frequency penalty `0.0`;
- presence penalty `0.0`;
- stop `None`;
- n `1`;
- timeout `180.0` seconds;
- SDK retry `0`;
- wrapper/network retry `0`;
- application regeneration `0`;
- citation retry `0`;
- concurrency `1`;
- cache read/write `False`;
- fresh output required;
- sample rerun forbidden;
- `provider_determinism_not_guaranteed=true`.

Any provider rejection or network failure terminates the whole observation. Parameters must not be removed and the sample must not be rerun.

## 9. Provisional execution manifest

Manifest path:

`results_v3/min_exec_v1/aquaculture_final_method_v1_0_0_rc1_API_observation_manifest.provisional.json`

Manifest SHA256:

`532e93b1681ab9beaddf80a4a4d0252f2fabf1bfda0a092705c5d523d8fb9545`

The manifest records:

- pending user manual execution status;
- provider observation attempted false;
- tag/commit and 12 authority hashes;
- execution protocol and environment-bound hash;
- every non-secret generation/retry/cache/timeout/concurrency value;
- Python/OpenAI SDK identity;
- fixed sample order;
- exact command and proposed paths;
- no-secret declaration;
- stop conditions;
- post-run review requirements.

It contains no credential value, provider endpoint value, token, request header, or local secret configuration.

## 10. Immediate pre-execution stop conditions

The user must stop without running the command if any of the following occurs immediately before execution:

- HEAD or annotated tag identity differs;
- any authority path/hash or worktree authority file drifts;
- Python, OpenAI SDK, or protocol hash differs;
- proposed directory, final output, or temp exists;
- a required runtime input presence check fails;
- the command has been edited;
- sample order/scope differs;
- any retry, regeneration, cache, concurrency, stability, baseline, full-question, resume, append, overwrite, rerun, or fallback behavior is enabled.

After the first provider/network/application failure, the observation is failed. Do not run the command again and do not run the remaining/failed sample separately.

## 11. Post-run artifact review contract

After the single manual command returns successfully, a separately authorized read-only artifact review must verify:

### Output atomicity and completeness

- final output exists;
- sibling temp is absent;
- exactly seven sample sections exist;
- sample order equals the frozen order;
- there is no duplicate, missing, resumed, or appended sample.

### Generation audit

- global protocol version/hash match;
- every sample records `provider_attempt_count=1`;
- SDK/wrapper/application/citation retry counts are all zero;
- timeout is 180 seconds and concurrency is one;
- cache read/write are false;
- every rendered prompt hash is present and structurally valid;
- requested seed and provider nondeterminism limitation are both recorded;
- Python/OpenAI SDK identity matches.

### Method audit aggregation

Report, without manual scoring:

- citation statuses and blockers;
- typed-support active/satisfied/omitted/promotion/untyped statistics;
- relation-scope pass/failure categories;
- semantic and genuine-action categories;
- final decision counts split into accepted and blocked;
- automatic-control raw-surface detections separately from controller `automatic_control_decision_emitted` values.

Controller emission zero is a design field and must not be interpreted as proof that raw model text contained no automation-like surface.

### Protected samples

- `QV3_006`: causal/feeding/action protection;
- `P30_NEW_04`: primary evidence, primary missing-edge, relation/action protection;
- `QV3_019`: malformed citation/no-salvage protection;
- `P30_NEW_05`: exact E7 authority, sibling-fanout exclusion, primary/off-topic/conflict/relation/action protection.

The review must not repair, rerun, manually score, or rename the artifact into a passing result.

## 12. Execution status and readiness

Execution attempted:

`no`

First mismatch:

`none`

All post-tag identity and freshness checks passed, and the exact one-shot command/manifest are complete.

Readiness:

`ready_for_user_manual_single_RC1_fresh_hold7_API_observation`
