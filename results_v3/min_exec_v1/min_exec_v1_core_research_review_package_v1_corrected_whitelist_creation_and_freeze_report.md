# LightRAG core research review package v1 corrected-whitelist creation and freeze report

## 1. Stage, scope, and final outcome

- Stage: `LightRAG_core_research_review_package_v1_corrected_whitelist_creation_and_freeze_only`
- Project root: `/Users/cuihuafang/projects/LightRAG`
- Reporting timezone: `Asia/Singapore`
- Final outcome: corrected 31-file whitelist package created and frozen for review.
- Project code execution: none.
- Python import/module execution: none.
- Test, API, dry-run, experiment, network, Git, or P0 operation: none.

P0 remains:

`P0_INFRASTRUCTURE_SUBSTAGE_CLOSED_WITH_RESIDUAL_LIMITATIONS_NO_EXECUTION_AUTHORIZED`

The package is a review snapshot only. It does not mean that P0 passed, the code passed, the method was frozen, or an experiment was completed.

## 2. Preceding blocked report identity

The preceding fail-closed report is:

`results_v3/min_exec_v1/min_exec_v1_core_research_review_package_v1_creation_and_freeze_report.md`

Required raw SHA-256:

`5115a5994d730c744f95a7c6baf9ee23d6e24096e6c09b3dccee38bdcbcd160c`

Read-only preflight and final recomputation both returned:

`5115a5994d730c744f95a7c6baf9ee23d6e24096e6c09b3dccee38bdcbcd160c`

Status:

- prior report present: `true`;
- hash match: `true`;
- prior report modified: `false`;
- prior blocked package/ZIP reused: `false`.

## 3. Sole whitelist-path correction

Incorrect prior entry:

`v3_2_experiment_definition_lock.md`

Corrected exact entry:

`results_v3/min_exec_v1/v3_2_experiment_definition_lock.md`

No other whitelist path or requirement changed.

The corrected source exists as a regular non-symlink UTF-8 text file. Its raw SHA-256 is:

`4f588662383a91424253d7fca6d573ee179e654c617e2e5e1ec6f60804b64dff`

No root-level file was created, copied, moved, renamed, or modified.

## 4. Source preflight and sensitive scan

| Check | Result |
|---|---:|
| Corrected whitelist entries required | 31 |
| Exact paths present | 31 |
| Missing paths | 0 |
| Regular files | 31 |
| Symlinks | 0 |
| NUL-containing files | 0 |
| Invalid UTF-8 files | 0 |
| Suspected real secret-value candidates | 0 |
| Suspected literal Bearer/Cookie credentials | 0 |
| Suspected private endpoint literals | 0 |
| Ordinary configuration-field/environment-variable/placeholder reference lines | 247 |

Sensitive scan conclusion:

`PASS_NO_SUSPECTED_REAL_SECRET_VALUE`

The 247 ordinary reference lines contain field names, environment-variable names, code-level parameter names, or example/placeholder usage. They are not treated as secret values. No matched value was printed or disclosed.

No `.env`, API key, token, base URL value, cookie, credential, proxy, secret, cache, storage, PDF, XLSX, pyc, or `.DS_Store` source content was copied.

## 5. Per-file source and copy identities

Every source was copied to the package under the same project-relative path. Source and copy raw SHA-256 values are identical.

| # | Relative path | Size bytes | Source raw SHA-256 | Copy raw SHA-256 | Byte-identical |
|---:|---|---:|---|---|---|
| 1 | `results_v3/min_exec_v1/min_exec_v1_publication_upgrade_project_readonly_inventory_and_asset_map_v1.md` | 54,477 | `33a4579b6004ae423b4dd7e6e6b7dad0db6c25b3a8797b7140ad7d1d3b141429` | `33a4579b6004ae423b4dd7e6e6b7dad0db6c25b3a8797b7140ad7d1d3b141429` | true |
| 2 | `results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_infrastructure_substage_closure_with_residual_limitations_and_publication_upgrade_transition_decision_v1.md` | 15,482 | `db659f1c19a3bf2e50b69db9e6999f7518ad5441bef1aac88260cc9b971fd97c` | `db659f1c19a3bf2e50b69db9e6999f7518ad5441bef1aac88260cc9b971fd97c` | true |
| 3 | `results_v3/min_exec_v1/min_exec_v1_project_latest_authoritative_state_reconciliation_and_next_stage_gate_decision_v1.md` | 32,632 | `310fa8ebfcd3708fd923a7ec226fe57ca9845b4be25b2363fdbba01f72a401c8` | `310fa8ebfcd3708fd923a7ec226fe57ca9845b4be25b2363fdbba01f72a401c8` | true |
| 4 | `results_v3/min_exec_v1/min_exec_v1_project_wide_status_audit_and_next_stage_roadmap_basis.md` | 37,042 | `fc3a17a6204f017b5313452474dad75b7c7ac8f34140a8d97d11f9474378d214` | `fc3a17a6204f017b5313452474dad75b7c7ac8f34140a8d97d11f9474378d214` | true |
| 5 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md` | 21,036 | `9a61b8d226e6cc7bad5a2844c6236fdab4d1ff8ae6c366ecbd81802b6ee6c103` | `9a61b8d226e6cc7bad5a2844c6236fdab4d1ff8ae6c366ecbd81802b6ee6c103` | true |
| 6 | `面向较好中文核心CSCD及国际Q2Q3应用期刊的优化方案.md` | 19,965 | `834a548767d451cbaf902bffbc73dc97e03bc92485568f4fdf8b29f83c90e66e` | `834a548767d451cbaf902bffbc73dc97e03bc92485568f4fdf8b29f83c90e66e` | true |
| 7 | `results_v3/min_exec_v1/v3_2_experiment_definition_lock.md` | 10,701 | `4f588662383a91424253d7fca6d573ee179e654c617e2e5e1ec6f60804b64dff` | `4f588662383a91424253d7fca6d573ee179e654c617e2e5e1ec6f60804b64dff` | true |
| 8 | `run_no_retrieval_tests_v3.py` | 23,337 | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` | true |
| 9 | `run_structured_path_tests_v3.py` | 49,549 | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` | true |
| 10 | `run_evidence_constrained_path_tests_v3.py` | 331,468 | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | true |
| 11 | `evidence_constrained_explanation_controller_v1.py` | 138,617 | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` | true |
| 12 | `evaluation_engine_v1.py` | 64,887 | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` | true |
| 13 | `semantic_boundary_taxonomy.py` | 42,460 | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` | true |
| 14 | `experimental_protocol_v1.py` | 12,426 | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` | true |
| 15 | `minimal_execution_v1.py` | 13,066 | `f05d792483d0cbee4744171e5a98fa40207e6cece585bd57dc0f96afcc73358a` | `f05d792483d0cbee4744171e5a98fa40207e6cece585bd57dc0f96afcc73358a` | true |
| 16 | `run_stability_controller.py` | 9,024 | `486e5ace9cb8fae237ecd6e556a24ff4f502d229633c593f37d20ffc23735d2d` | `486e5ace9cb8fae237ecd6e556a24ff4f502d229633c593f37d20ffc23735d2d` | true |
| 17 | `human_annotation_tool.py` | 3,334 | `fa7a152f18b7d74dcdb8bee89384e45b94509dc3fea329bf95d56a5dd34a9d9c` | `fa7a152f18b7d74dcdb8bee89384e45b94509dc3fea329bf95d56a5dd34a9d9c` | true |
| 18 | `v3_2_definition_compliance_checker.py` | 22,520 | `1e5e29eb7084d41525d42490a6baa7183ed3c95f6998342a992e4162ad1d6b3d` | `1e5e29eb7084d41525d42490a6baa7183ed3c95f6998342a992e4162ad1d6b3d` | true |
| 19 | `aquaculture_triples_v3.tsv` | 25,715 | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | true |
| 20 | `aquaculture_reasoning_paths_v3.md` | 12,735 | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | true |
| 21 | `aquaculture_questions_v3.tsv` | 9,759 | `b95ff221fd79eafbab892248c843ba85d6dec1e1ea48c4ee148c5f6b29b69302` | `b95ff221fd79eafbab892248c843ba85d6dec1e1ea48c4ee148c5f6b29b69302` | true |
| 22 | `aquaculture_state_cases_v3.tsv` | 5,161 | `807ab0eefc1c58eb6a59ab57243aef3fa33c5fedb31406ee387f648d15ad6893` | `807ab0eefc1c58eb6a59ab57243aef3fa33c5fedb31406ee387f648d15ad6893` | true |
| 23 | `references_v3/source_registry.tsv` | 190 | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | true |
| 24 | `knowledge_source_verification_table.tsv` | 13,775 | `22794893ec7c6c1a30d21bbe10da9d7f91c8f636ac4eeb1a1be1c1602e2216cb` | `22794893ec7c6c1a30d21bbe10da9d7f91c8f636ac4eeb1a1be1c1602e2216cb` | true |
| 25 | `lightrag/lightrag.py` | 128,392 | `696f886088cc36d231ea110f79815217a4f407a6f90074f40c7384ef65ff63d0` | `696f886088cc36d231ea110f79815217a4f407a6f90074f40c7384ef65ff63d0` | true |
| 26 | `lightrag/operate.py` | 69,907 | `86438c0922a81fa0a2a3ae6b9ba566295231ad089bd8f06ed507b33b82a8d115` | `86438c0922a81fa0a2a3ae6b9ba566295231ad089bd8f06ed507b33b82a8d115` | true |
| 27 | `lightrag/base.py` | 8,880 | `e8843341251e5f77fc21a4aa459f8d8a4faac1f153766085983f986b0be00803` | `e8843341251e5f77fc21a4aa459f8d8a4faac1f153766085983f986b0be00803` | true |
| 28 | `lightrag/llm/openai.py` | 11,343 | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` | true |
| 29 | `run_aquaculture_tests_v2.py` | 14,501 | `12f113bfbb064eb0e45d25024e15ef2907550ff449d400d0d4009e0a4354a309` | `12f113bfbb064eb0e45d25024e15ef2907550ff449d400d0d4009e0a4354a309` | true |
| 30 | `requirements.txt` | 273 | `9f02db552cfe93bf57db6aee15788e8ed3a8ac364e6b9374db0a76705a352d72` | `9f02db552cfe93bf57db6aee15788e8ed3a8ac364e6b9374db0a76705a352d72` | true |
| 31 | `setup.py` | 4,032 | `919e341560e73f2685f15c5c098763a8857f81b055d4fd3ed368fe44a14636c6` | `919e341560e73f2685f15c5c098763a8857f81b055d4fd3ed368fe44a14636c6` | true |

Final identity validation:

- manifest rows checked: 31;
- source/copy hash failures: 0;
- byte-comparison failures: 0;
- `copied_byte_identical=false` rows: 0.

## 6. Package manifest and README identities

Package manifest:

`results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/package_manifest.tsv`

- data rows: 31;
- raw SHA-256: `5698f3bbd52a6998a3c71f0f0605ad1da1557c879783ac3ad904262cf1d3d803`;
- size: 6,988 bytes;
- required columns present: all 7;
- all sensitive scan statuses: `PASS_NO_SUSPECTED_REAL_SECRET_VALUE`;
- all copied-byte-identical values: `true`.

Package README:

`results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/PACKAGE_README.md`

- raw SHA-256: `a85dd5256a6e17f94a60742b8d64e9a5cec6589b63e9fcc2d127ac0db08980a4`;
- records package purpose, 31-file scope, P0 boundary, exclusions, non-claims, `Asia/Singapore`, and the corrected whitelist path.

## 7. Package-directory and ZIP containment

Package directory:

`results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/`

| Item | Count |
|---|---:|
| Whitelist byte-identical copies | 31 |
| `package_manifest.tsv` | 1 |
| `PACKAGE_README.md` | 1 |
| Final regular files | 33 |
| Symlinks | 0 |
| Non-whitelist final files | 0 |
| Forbidden file types/paths | 0 |

During pre-ZIP validation, macOS generated one transient package-local `.DS_Store`. It was detected before archive creation and removed. It was not copied from a source asset, is absent from the final package, and never entered the ZIP.

ZIP:

`results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1.zip`

- ZIP format created with the 33 explicit relative file arguments;
- recursive project-directory packing: `false`;
- ZIP entry count: 33;
- expected entry count: 33;
- missing expected entries: 0;
- extra entries: 0;
- duplicate entry names: 0;
- `.DS_Store` entries: 0;
- symlink entries: 0;
- non-whitelist entries: 0.

ZIP raw identity:

```text
raw_sha256=fb93554e4b2f2ab2d0708ba874470d918fd5c8614c8633db9bff40b0e8906a46
size_bytes=295122
```

## 8. Prohibited-content verification

Final package and ZIP inclusion counts:

| Prohibited class | Count |
|---|---:|
| `.env` or credential files | 0 |
| `.venv`, `.git`, `.idea` | 0 |
| cache or storage files/directories | 0 |
| PDF | 0 |
| XLSX | 0 |
| pyc / `__pycache__` | 0 |
| `.DS_Store` | 0 |
| backup directory content | 0 |
| historical result-directory recursion | 0 |
| non-whitelist files | 0 |

No sensitive value was output in the scan log or this report.

## 9. Original-file preservation

| Preservation metric | Result |
|---|---:|
| Original research files modified | 0 |
| Original files moved | 0 |
| Original files renamed | 0 |
| Original files deleted | 0 |
| Root-level definition-lock file created | 0 |
| Previous blocked report modified | 0 |
| P0/corrected-v3 assets created or modified | 0 |

## 10. File change ledger

### Created directory and package files

- `results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/`
  - 31 byte-identical whitelist copies at their original relative paths;
  - `package_manifest.tsv`;
  - `PACKAGE_README.md`.

### Created archive

- `results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1.zip`

### Created external report

- `results_v3/min_exec_v1/min_exec_v1_core_research_review_package_v1_corrected_whitelist_creation_and_freeze_report.md`

### Removed transient package metadata

- one automatically created package-local `.DS_Store`, removed before ZIP creation; it is not a final artifact.

No other file was created or changed by this stage.

## 11. Report raw-hash boundary

This report's raw SHA-256 must be computed after its final write. Embedding its own raw hash in the same bytes would change that hash.

```text
this_report_raw_sha256=DETACHED_AFTER_FINAL_WRITE
```

The detached value is reported with the completion handoff.

## 12. Readiness

`ready_for_user_upload_and_GPT_independent_review_of_core_research_package_only`
