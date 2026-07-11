# Final-method RC1 selective commit and manifest authorization review

## 1. Stage

Stage:

`final_method_RC_selective_commit_and_manifest_creation_authorization_review_only`

This is a read-only commit/tag authorization review. No production or validation code was modified. No git add, commit, tag, reset, checkout, or other git write operation was performed. No harness, API, model, retrieval, replay, or dry-run was run.

The only files created are:

- this review;
- `aquaculture_final_method_v1_0_0_rc1_manifest.provisional.json`.

No dotenv file, secret, provider endpoint value, token, or request-header value was accessed or recorded.

Planned RC/tag identifier:

`aquaculture-final-method-v1.0.0-rc1`

## 2. Current git basis

Current branch:

`aquaculture-v2-experiments`

Current HEAD before selective commit:

`a81188f275052a43dd14dd953dd3f7ffba56fc4d`

HEAD subject/date:

`v3.3 boundary canonicalization negative result closure` — `2026-07-01T20:10:31+08:00`

The validated RC1 state is not represented by current HEAD. Four allowlisted files are tracked-modified, five allowlisted source/validation files are untracked, and three frozen data files are tracked-clean. This is expected before the selective authority commit.

## 3. Twelve-file authority verification

Every required authority file exists at the reviewed path and matches the current validated hash.

| # | Path | SHA256 | Bytes | Git state | Match |
| --- | --- | --- | ---: | --- | --- |
| 1 | `run_evidence_constrained_path_tests_v3.py` | `19c198849571cc036e9d76e28ee4bc655ec47a82404afa33595303fe1e8e2c16` | 311199 | tracked modified | yes |
| 2 | `run_structured_path_tests_v3.py` | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` | 49549 | tracked modified | yes |
| 3 | `run_no_retrieval_tests_v3.py` | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` | 23337 | tracked modified | yes |
| 4 | `evidence_constrained_explanation_controller_v1.py` | `58ef29c5956318eef97607620b95a14998e46ea75f5a52fc9387344a034d6468` | 88455 | untracked authority | yes |
| 5 | `semantic_boundary_taxonomy.py` | `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e` | 24521 | untracked authority | yes |
| 6 | `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` | 64887 | untracked authority | yes |
| 7 | `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` | 12426 | untracked authority | yes |
| 8 | `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` | 11343 | tracked modified | yes |
| 9 | `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | 5569 | tracked clean | yes |
| 10 | `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | 25715 | tracked clean | yes |
| 11 | `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | 12735 | tracked clean | yes |
| 12 | `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py` | `2b2def9eb0e62cfc09c450577a255624227df1a35658b84816dd263a1fbfca24` | 121538 | untracked authority | yes |

Authority result:

`12/12 matched`

Hash mismatches:

`none`

## 4. Data and prompt consistency

Frozen data counts:

- hold7 input: 8 physical lines, 7 data rows;
- triples: 79 physical lines, 78 data rows;
- reasoning paths: 168 physical lines.

Prompt authority:

- generation contract SHA256: `6363962481e1acd4e9ce0edddca0bf247c89de8a9f46f19a79be41e33cd2d489`;
- `build_prompt` source SHA256: `bcbca253ec24d423ea2e19625f4eaf89baefac2e2ac00b32af6f5347a375a052`.

Environment-bound execution protocol:

- `environment_bound_execution_protocol_sha256`: `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`;
- Python executable: `/Library/Frameworks/Python.framework/Versions/3.13/bin/python3`;
- Python version: `3.13.7`;
- OpenAI SDK version: `2.31.0`;
- `provider_determinism_not_guaranteed=true`.

No data, prompt, protocol, or wrapper hash drift was found.

## 5. Import closure and dependency gap review

The evidence runner directly imports the structured and no-retrieval runners, controller, evaluation, protocol, wrapper, and taxonomy. All are in the 12-file authority list.

The wrapper's project-local transitive package dependencies are already tracked in current HEAD. They are unchanged base dependencies, not untracked RC1 source gaps. External Python packages are environment-bound by the recorded Python/OpenAI SDK versions and the eventual commit's existing dependency files.

`minimal_execution_v1.py` and `run_stability_controller.py` are not on the direct single-hold7 evidence-runner import/execution chain and remain correctly excluded.

Untracked dependency gaps:

`none`

## 6. Legacy wrapper review

The completion-wrapper diff is exactly `+99/-0` and contains one hunk immediately after the existing `openai_complete_if_cache` function:

`openai_complete_rc_uncached_no_retry`

No line in the legacy wrapper was edited or deleted. The legacy wrapper stop condition is therefore clear.

Legacy wrapper unintentionally modified:

`no`

## 7. Worktree isolation review

All tracked modifications relevant to RC1 are individually nameable allowlist files. All required untracked authority files are also individually nameable. The large unrelated/generated untracked worktree can be excluded by a literal file-by-file staging operation.

No directory wildcard and no repository-wide add is acceptable. In particular, the future authorized operation must not stage the entire `results_v3` tree.

Current unrelated files do not overlap the exact allowlist paths. The diff is isolatable; the stop condition `current diff contains unisolatable unrelated changes` is not triggered.

## 8. Exact authority commit allowlist

All 12 authority items should enter the same authority commit. Splitting runner/controller/protocol/wrapper/data/harness across commits would make the validated hash set non-atomic and is not recommended.

Authority allowlist count:

`12`

The literal authority paths are exactly the numbered paths in section 3. No additional production, data, or validation file is implied.

The commit must explicitly exclude:

- Python bytecode and cache directories;
- renamed upload copies or numbered duplicate filenames;
- full questions;
- minimal execution and stability controller;
- bulk results;
- historical API/dry-run outputs;
- draft triples/paths;
- secret/local configuration;
- unrelated root reports and tools.

Commit exclude list complete:

`yes`

## 9. Manifest and release-report commit scope

Recommended same-commit documentation allowlist:

1. `results_v3/min_exec_v1/aquaculture_final_method_v1_0_0_rc1_manifest.provisional.json`;
2. this authorization review;
3. `min_exec_v1_final_method_generation_protocol_freeze_contract_and_minimal_RC_source_closure_plan.md`;
4. `min_exec_v1_final_method_generation_protocol_freeze_implementation_and_no_API_validation_report.md`;
5. `min_exec_v1_AO07_invalid_surface_exclusion_implementation_and_full_no_API_validation_report.md`;
6. `min_exec_v1_final_method_release_candidate_freeze_review.md`.

These six files are release documentation/evidence, not additions to the 12-file production/runtime authority count.

Recommended complete selective commit allowlist:

`18 files = 12 authority + 1 provisional manifest + 5 release reports`

Historical observation outputs, dry-runs, replay renderings, and bulk reports must not enter this commit.

## 10. Provisional manifest review

Manifest path:

`results_v3/min_exec_v1/aquaculture_final_method_v1_0_0_rc1_manifest.provisional.json`

Manifest SHA256 before selective commit:

`818fd4c52b0ac38d6ad77eb8475eb6098ac354d4640948ab9c7521910a630298`

The JSON was parsed successfully and contains:

- RC identifier;
- `commit_id=PENDING_SELECTIVE_COMMIT`;
- branch/current HEAD;
- all 12 paths, hashes, sizes, roles, and git states;
- data row/line counts;
- prompt contract and prompt-builder hashes;
- environment-bound protocol hash;
- model and all frozen generation parameters;
- wrapper source hash;
- Python/OpenAI SDK versions;
- fixed sample order;
- all retry/cache/timeout/concurrency values;
- all release-gate counts and first mismatch;
- no-secret declaration;
- limitations and historical authority exclusions.

Provisional manifest complete:

`yes`

## 11. Commit-ID circularity strategy

A file committed in commit A cannot contain commit A's hash without circularity. The provisional manifest therefore intentionally records:

`PENDING_SELECTIVE_COMMIT`

Recommended strategy:

1. create one user-authorized 18-file selective commit A;
2. compute commit A's full ID and the committed provisional-manifest blob/file hash;
3. create an annotated tag pointing to commit A;
4. record commit A ID, provisional manifest SHA256, 12/12 authority result, protocol hash, and gate summary in the annotated tag message;
5. produce a finalized distribution manifest outside the git history, replacing only the pending commit field with commit A ID, and include its SHA256 in the release package/tag evidence record.

This avoids a manifest-only follow-up commit and keeps the tag target equal to the atomic authority commit.

A manifest-only follow-up commit is not recommended for RC1. It would make the tag point to a documentation commit rather than the atomic authority commit and require tracking both authority and manifest commit IDs. Use it only if repository policy requires a committed JSON file to contain the authority commit ID.

## 12. Planned commit and tag templates

Planned commit message:

```text
release(rc1): freeze final-method hold7 authority and generation protocol

- commit the 12-file RC1 authority allowlist atomically
- freeze one-shot no-cache/no-retry generation protocol
- include GP/FA and full no-API release evidence
- record provisional manifest for annotated-tag finalization
```

Planned annotated tag:

`aquaculture-final-method-v1.0.0-rc1`

Planned tag message:

```text
Aquaculture final-method v1.0.0 RC1

authority_commit: <40-character commit A>
provisional_manifest_sha256: <committed manifest SHA256>
environment_bound_execution_protocol_sha256: 4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5
authority_files: 12/12 matched
generation_protocol: 9/9
failure_atomicity: 6/6
existing_no_api_release_gates: PASS
provider_observation_authorized: no
provider_determinism_not_guaranteed: true
```

## 13. Post-commit read-only verification

After a separate user-authorized commit/tag operation, perform only read-only checks before any execution authorization:

1. verify commit parent and exact 40-character commit ID;
2. list commit paths and compare them to the 18-file complete allowlist;
3. verify all 12 authority blobs reproduce manifest hashes and sizes;
4. verify the provisional manifest blob/file hash;
5. confirm no cache, duplicate upload, full-question, minimal/stability, bulk result, historical output, draft data, or local/secret file entered the commit;
6. confirm wrapper diff remains one `+99/-0` dedicated-function addition and legacy wrapper unchanged;
7. verify annotated tag type, target commit, tag name, and exact message fields;
8. verify relevant worktree paths have no post-commit drift;
9. verify the finalized distribution manifest differs from the provisional manifest only in commit-finalization metadata;
10. keep API/model/retrieval/dry-run unauthorized.

No harness or replay rerun is required merely to prove commit object identity when all blobs exactly match the already validated hashes. Any blob mismatch requires stopping and returning to validation authority.

## 14. Stop-condition disposition

| Stop condition | Finding |
| --- | --- |
| authority hash mismatch | not found |
| untracked dependency outside allowlist | not found |
| legacy wrapper accidentally modified | not found |
| data hash change | not found |
| bulk generated file in planned commit | not found |
| secret risk in manifest/review | not found |
| unrelated diff cannot be isolated | not found |

No stop condition is active.

## 15. Readiness

The 12-file authority allowlist is exact and fully matched; source dependency closure is complete; wrapper legacy authority is intact; provisional manifest is valid and complete; unrelated worktree content is isolatable; and the one-commit/annotated-tag strategy avoids commit-ID circularity without a follow-up commit.

Readiness:

`ready_for_user_authorized_RC1_selective_git_commit_and_annotated_tag_creation`
