# Final-method RC1 selective commit and annotated tag creation report

## 1. Stage

Stage:

`user_authorized_RC1_selective_git_commit_and_annotated_tag_creation`

One selective authority commit and one annotated tag were created under explicit user authorization. No file content was modified before commit/tag creation. This report was created afterward and is not part of the RC1 authority commit.

No git push, API, model, retrieval, dry-run, harness, or replay was performed. No local secret configuration was accessed or recorded.

## 2. Precommit identity

Required branch:

`aquaculture-v2-experiments`

Observed branch:

`aquaculture-v2-experiments`

Required pre-commit HEAD:

`a81188f275052a43dd14dd953dd3f7ffba56fc4d`

Observed pre-commit HEAD:

`a81188f275052a43dd14dd953dd3f7ffba56fc4d`

The planned tag did not exist before any git write. All 12 authority hashes matched, and the provisional manifest SHA256 was:

`818fd4c52b0ac38d6ad77eb8475eb6098ac354d4640948ab9c7521910a630298`

Precommit identity result:

`PASS`

## 3. Staged allowlist

All 18 reviewed paths were passed to separate literal `git add -- <path>` operations. No repository-wide add, directory add, or wildcard was used.

Authority paths submitted for staging: `12`.

Documentation paths submitted for staging: `6`.

The three tracked-clean data files produced no staged diff, as expected:

- frozen hold7 input;
- authoritative triples;
- authoritative reasoning paths.

## 4. Staged changed-path audit

Observed staged changed-path count:

`15`

Observed staged paths:

1. `evaluation_engine_v1.py`;
2. `evidence_constrained_explanation_controller_v1.py`;
3. `experimental_protocol_v1.py`;
4. `lightrag/llm/openai.py`;
5. `results_v3/min_exec_v1/aquaculture_final_method_v1_0_0_rc1_manifest.provisional.json`;
6. `results_v3/min_exec_v1/min_exec_v1_AO07_invalid_surface_exclusion_implementation_and_full_no_API_validation_report.md`;
7. `results_v3/min_exec_v1/min_exec_v1_final_method_RC1_selective_commit_and_manifest_authorization_review.md`;
8. `results_v3/min_exec_v1/min_exec_v1_final_method_generation_protocol_freeze_contract_and_minimal_RC_source_closure_plan.md`;
9. `results_v3/min_exec_v1/min_exec_v1_final_method_generation_protocol_freeze_implementation_and_no_API_validation_report.md`;
10. `results_v3/min_exec_v1/min_exec_v1_final_method_release_candidate_freeze_review.md`;
11. `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`;
12. `run_evidence_constrained_path_tests_v3.py`;
13. `run_no_retrieval_tests_v3.py`;
14. `run_structured_path_tests_v3.py`;
15. `semantic_boundary_taxonomy.py`.

Audit results:

- unexpected staged paths: none;
- staged deletions: none;
- staged diff check: PASS;
- prohibited cache/duplicate/bulk/local files: none;
- provisional manifest still contained `PENDING_SELECTIVE_COMMIT`: yes;
- 12 authority hashes unchanged after staging: yes;
- staged provisional manifest hash unchanged: yes.

## 5. Commit result

Commit message:

`release(rc1): freeze final-method hold7 authority and generation protocol`

Authority commit ID:

`d774551a438679acb136c4bac41868eeab4de448`

Commit parent:

`a81188f275052a43dd14dd953dd3f7ffba56fc4d`

Commit changed-path count:

`15`

Commit changed paths exactly equal the staged list in section 4. Unexpected committed paths:

`none`

Committed provisional manifest SHA256:

`818fd4c52b0ac38d6ad77eb8475eb6098ac354d4640948ab9c7521910a630298`

The manifest was not modified to backfill the commit ID.

## 6. Commit-tree authority verification

All 12 authority paths exist in commit `d774551a438679acb136c4bac41868eeab4de448`. SHA256 values recomputed from commit-tree content are:

| # | Authority path | Commit-tree SHA256 | Match |
| --- | --- | --- | --- |
| 1 | `run_evidence_constrained_path_tests_v3.py` | `19c198849571cc036e9d76e28ee4bc655ec47a82404afa33595303fe1e8e2c16` | yes |
| 2 | `run_structured_path_tests_v3.py` | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` | yes |
| 3 | `run_no_retrieval_tests_v3.py` | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` | yes |
| 4 | `evidence_constrained_explanation_controller_v1.py` | `58ef29c5956318eef97607620b95a14998e46ea75f5a52fc9387344a034d6468` | yes |
| 5 | `semantic_boundary_taxonomy.py` | `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e` | yes |
| 6 | `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` | yes |
| 7 | `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` | yes |
| 8 | `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` | yes |
| 9 | frozen hold7 input | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | yes |
| 10 | authoritative triples | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | yes |
| 11 | authoritative reasoning paths | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | yes |
| 12 | AO/IX/GP/FA validation harness | `2b2def9eb0e62cfc09c450577a255624227df1a35658b84816dd263a1fbfca24` | yes |

Commit-tree authority result:

`12/12 matched`

## 7. Manifest verification

The committed provisional manifest:

- exists at the reviewed path;
- retains `PENDING_SELECTIVE_COMMIT`;
- has SHA256 `818fd4c52b0ac38d6ad77eb8475eb6098ac354d4640948ab9c7521910a630298`;
- remains byte-identical to the precommit reviewed manifest;
- was not followed by a manifest-only commit.

Manifest verification:

`PASS`

## 8. Annotated tag verification

Tag name:

`aquaculture-final-method-v1.0.0-rc1`

Tag object type:

`tag`

Tag target:

`d774551a438679acb136c4bac41868eeab4de448`

The tag is annotated, not lightweight. Its message contains all required fields:

- actual authority commit ID;
- provisional manifest SHA256;
- environment-bound execution protocol SHA256;
- authority `12/12 matched`;
- generation protocol `9/9`;
- failure atomicity `6/6`;
- existing no-API release gates `PASS`;
- provider observation authorization `no`;
- provider determinism guarantee `false`.

Tag verification:

`PASS`

The tag was not pushed.

## 9. Exclusion audit

The commit contains no unexpected paths and no prohibited cache, bytecode, upload duplicate, full-question, minimal/stability, bulk result, historical API/dry-run output, draft data, or local secret/configuration file.

The three tracked-clean authority data files are present in the commit tree through the parent history and match their reviewed hashes; their absence from the changed-path list is correct.

Exclusion audit:

`PASS`

## 10. Worktree status

After commit and tag creation:

- all 12 relevant authority paths are clean relative to the authority commit;
- staged index is empty;
- no post-commit authority drift exists;
- preexisting unrelated historical/untracked files remain present and were not cleaned, reset, staged, or modified;
- 226 unrelated status entries remained before creation of this post-commit report;
- this report is intentionally untracked and must not be appended to the authority commit.

## 11. First mismatch

First mismatch:

`none`

Every precommit, staged, commit-tree, manifest, tag, exclusion, and relevant-worktree check passed.

## 12. Readiness

`ready_for_RC1_post_tag_identity_review_and_fresh_hold7_API_observation_authorization_design`
