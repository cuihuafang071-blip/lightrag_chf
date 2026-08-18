# RC2 selective commit and annotated tag creation

## Stage

`one_RC2_selective_commit_and_annotated_tag_creation_only`

## Precommit identity

- Branch: `aquaculture-v2-experiments`
- Precommit HEAD and RC1 authority commit: `d774551a438679acb136c4bac41868eeab4de448`
- RC1 annotated tag `aquaculture-final-method-v1.0.0-rc1` peeled target: `d774551a438679acb136c4bac41868eeab4de448`
- RC2 tag did not exist before creation.
- Index was empty before staging.
- All seven frozen SHA256 values matched before staging.

## Staged allowlist audit

Exactly seven paths were staged with one explicit `git add -- <seven paths>` command. The staged names matched the allowlist exactly. The staged diff had no delete or rename; `git diff --cached --check` passed.

## Commit result

- Commit: `56b6f9d3868a1d7cc178ea920f69e8ac7f595478`
- Parent: `d774551a438679acb136c4bac41868eeab4de448`
- Message: `feat(final-method): freeze RC2 acceptance contract`
- Changed paths: 7

## Commit-tree authority verification

| Path | Tree SHA256 | Match |
| --- | --- | --- |
| `evidence_constrained_explanation_controller_v1.py` | `9fc07b68c1d150a7c628abd50304ce70d3c098496611bcf412c4d868e1f0e93e` | yes |
| `run_evidence_constrained_path_tests_v3.py` | `49eca7c428fec6033bd1f303ab0cfcef0b06e5f72114216b50b43649681c938e` | yes |
| `semantic_boundary_taxonomy.py` | `63c7f259bd0340d2560f7577a9f006f117c298d58831be274fa5c465202912dc` | yes |
| `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py` | `e4af2efef1a76015268744a00012f5de823e89588775501d2e89fcc2a3b55005` | yes |
| `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_design.md` | `80509a10fe84ac2126a0a6a943205424dd336ac060f5dd297d757bb51dded9ea` | yes |
| `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_implementation_plan.md` | `d9d8bb21da91a940fa4fd9ad6ed282b20d80b6eea89e7cfee8d9167d28d40167` | yes |
| `results_v3/min_exec_v1/min_exec_v1_RC2_DA12_target_isolation_fixture_correction_and_full_no_API_validation_report.md` | `8ad7496a6e946a6d1160f8c0b63013c4ffaf870aa68cba8747145f2ce57f0a9a` | yes |

## Annotated tag verification

- Name: `aquaculture-final-method-v1.0.0-rc2`
- Object type: `tag`
- Peeled target: `56b6f9d3868a1d7cc178ea920f69e8ac7f595478`
- Message: `Final method RC2 acceptance contract release candidate`
- RC1 tag remains unchanged at `d774551a438679acb136c4bac41868eeab4de448`.

## Exclusion and worktree audit

No non-allowlisted path appears in the commit tree diff. The explicitly excluded intermediate implementation report, freeze review, and provisional manifest remain untracked. The pre-existing untracked historical/generated worktree files were neither deleted nor overwritten. This report and the final manifest are newly created after commit/tag and are not staged or committed.

## Operation audit

No test, API/model/retrieval call, dry-run, replay, manual scoring, or push occurred.

## First mismatch

None.

## Readiness

`ready_for_RC2_post_tag_identity_review_and_fresh_hold7_API_observation_authorization_design`

