# Final-method release-candidate freeze review

## 1. Stage

Stage:

`final_method_release_candidate_freeze_review_only`

This is a static release-candidate freeze design review. No production or validation code was modified. No file was staged, committed, reset, checked out, or tagged. No harness, API, model, retrieval, replay, or dry-run was run.

The only file created by this review is this report. No dotenv file, secret, or environment-variable value was accessed. Environment-variable names mentioned below come only from source.

Planned RC identifier:

`aquaculture-final-method-v1.0.0-rc1`

## 2. Current validated state

The latest completed no-API validation authority is the AO07 implementation report:

- report SHA256: `636f5fb42cdb5092bded4a9e7de6a11e0444c10c87963e12ce73250b803b36b7`;
- IX: `10/10`;
- AO: `19/19`;
- CP/PB/M18/C01-C02: `7/7`, `8/8`, `3/3`, `2/2`;
- synthetic/method/typed/regressions: `35/35`, `18/18`, `10/10`, `86/86` contract cases;
- immutable hold7 stored replay: `7/7 samples`, `15/15 assertions`;
- valid manual artifact stored replay: `7/7 samples`, `8/8 assertions`;
- automatic-control decision emission: `0` in protected replay observations;
- first mismatch: none.

This proves the current file hashes as a no-API validated source state. It does not prove that the state is committed, tagged, or generation-protocol complete.

## 3. Authoritative file set

### Authoritative production source

The final-method RC source set is:

1. `run_no_retrieval_tests_v3.py` — no-retrieval runner;
2. `run_structured_path_tests_v3.py` — structured-path runner;
3. `run_evidence_constrained_path_tests_v3.py` — evidence-constrained/final-method runner;
4. `evidence_constrained_explanation_controller_v1.py` — final-method decision controller;
5. `semantic_boundary_taxonomy.py` — semantic boundary taxonomy;
6. `evaluation_engine_v1.py` — evaluation layer;
7. `experimental_protocol_v1.py` — protocol serialization;
8. `minimal_execution_v1.py` — three-path orchestrator;
9. `run_stability_controller.py` — direct orchestrator dependency, even though stability is outside the current single-run RC execution boundary.

The ninth file is required for a complete importable orchestrator source closure. Excluding it while committing `minimal_execution_v1.py` would leave an uncommitted direct dependency.

### Validation-only

- `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py` — required IX/AO and no-API release-gate harness;
- `v3_2_definition_compliance_checker.py` — historical v3.2 validation utility, not current final-method production authority;
- AO07 contract/design and implementation reports — release evidence, not executable production.

### Historical/deprecated

- v3.2 canonicalization/skeleton/rollback modes;
- v3.3 boundary canonicalization modes;
- v3.4 conservative skeleton modes;
- targeted promptfix and microfix modes;
- historical stability/baseline control paths when not explicitly selected by the final-method RC command.

These branches remain in the runner for historical reproducibility but must be explicitly disabled in the final-method RC execution manifest. Their presence is not permission to execute them as RC behavior.

### Generated artifacts

- API outputs, dry-run outputs, score JSONL, taxonomy JSONL, protocol logs, summaries, replay renderings, and result reports under `results_v3/`;
- manual/prospective observation directories;
- synthetic and contract-test output records.

Generated artifacts may be included in a separately hashed evidence package only under their actual authority labels. They are not production source.

### Data/knowledge

- frozen RC hold7 input TSV;
- full question TSV when the RC package claims full-dataset capability;
- frozen triples TSV;
- frozen reasoning-path Markdown;
- source/knowledge/reference materials used to derive triples and paths, but not read directly by the final-method runner at runtime.

### Secret/local-only

- credentials and local configuration values;
- local virtual environments;
- editor/OS metadata;
- Python caches and copied pycache trees;
- machine-specific temporary outputs.

Source-visible environment-variable names are `SILICONFLOW_API_KEY`, `SILICONFLOW_BASE_URL`, and `LLM_MODEL`. Their values must never enter the RC commit, manifest, evidence package, or logs.

Authoritative source inventory complete: `yes`.

## 4. Current hashes

### Production and validation

| File | SHA256 |
| --- | --- |
| `run_no_retrieval_tests_v3.py` | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` |
| `run_structured_path_tests_v3.py` | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` |
| `run_evidence_constrained_path_tests_v3.py` | `7760221e70d8fd9dbda8ac7630fe5d68e3559973704346c22e5fa7377896fb6e` |
| `evidence_constrained_explanation_controller_v1.py` | `58ef29c5956318eef97607620b95a14998e46ea75f5a52fc9387344a034d6468` |
| `semantic_boundary_taxonomy.py` | `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e` |
| `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |
| `experimental_protocol_v1.py` | `8324b15db128a1d79d84a9bf6890e4a064cb5d362ecedc36bbe084d29e8ed461` |
| `minimal_execution_v1.py` | `f05d792483d0cbee4744171e5a98fa40207e6cece585bd57dc0f96afcc73358a` |
| `run_stability_controller.py` | `486e5ace9cb8fae237ecd6e556a24ff4f502d229633c593f37d20ffc23735d2d` |
| AO/IX harness | `5dbccaedb4dc7b236bfc5c12b458b876b642ae9608f256e02e8af734e337bede` |
| v3.2 compliance checker | `1e5e29eb7084d41525d42490a6baa7183ed3c95f6998342a992e4162ad1d6b3d` |

### Prompt/contract source authority

- unified generation-contract UTF-8 bytes: `1334`;
- unified generation-contract SHA256: `6363962481e1acd4e9ce0edddca0bf247c89de8a9f46f19a79be41e33cd2d489`;
- `build_prompt()` source SHA256: `bcbca253ec24d423ea2e19625f4eaf89baefac2e2ac00b32af6f5347a375a052`.

The RC execution manifest must additionally record a SHA256 for each fully rendered sample prompt because retrieved evidence and alias maps make the runtime prompt sample-specific.

## 5. Git status and commit gap

Current branch:

`aquaculture-v2-experiments`

Current HEAD:

`a81188f275052a43dd14dd953dd3f7ffba56fc4d`

HEAD subject/date:

`v3.3 boundary canonicalization negative result closure` — `2026-07-01T20:10:31+08:00`

### Tracked modified

- `run_no_retrieval_tests_v3.py` — approximately `+100/-1`;
- `run_structured_path_tests_v3.py` — approximately `+336/-23`;
- `run_evidence_constrained_path_tests_v3.py` — approximately `+3022/-206`.

### Untracked authoritative/validation source

- `evidence_constrained_explanation_controller_v1.py`;
- `semantic_boundary_taxonomy.py`;
- `evaluation_engine_v1.py`;
- `experimental_protocol_v1.py`;
- `minimal_execution_v1.py`;
- `run_stability_controller.py`;
- `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`;
- `v3_2_definition_compliance_checker.py` as historical validation-only utility.

### Untracked authoritative evidence/docs

- AO07 design report;
- AO07 implementation/full no-API validation report;
- this RC freeze review;
- selected manual observation manifest/output if a later evidence package explicitly includes them with historical authority labels.

### Untracked generated/historical volume

The collapsed `results_v3/min_exec_v1/` status currently contains roughly 157 top-level files and 17 top-level artifact directories, in addition to numerous `results_v3/final_min030_stage_result/` reports and outputs. They are not an implicit RC include set.

### Cache/temp/secret exclusions

- every `__pycache__/`, `pycache/`, and `*.pyc`;
- every `.DS_Store`;
- local virtual environments and editor files;
- temporary/backup outputs;
- credentials and local-only configuration values.

### Commit gap conclusion

HEAD does not contain the validated controller, taxonomy, evaluation, protocol, orchestrator, stability dependency, or AO/IX harness at all, and contains older versions of all three runners. Tagging current HEAD would therefore not freeze the validated method. The gap is a release blocker until a user-authorized selective commit is created from an exact include list.

## 6. RC include list

### Planned source commit include

After blockers are resolved and a separate commit authorization is granted, the source commit should include exactly:

1. the nine authoritative production files in section 3;
2. `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`;
3. frozen runtime data:
   - `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`;
   - `aquaculture_questions_v3.tsv` if full-question capability is claimed;
   - `aquaculture_triples_v3.tsv`;
   - `aquaculture_reasoning_paths_v3.md`;
4. the final RC manifest produced after protocol completion;
5. the AO07 contract report, AO07 implementation report, and final freeze review as release-evidence documents.

`v3_2_definition_compliance_checker.py` should be included only if the RC package explicitly promises the historical v3.2 compliance utility; otherwise it remains validation-history material outside the final-method core.

### Planned evidence-package include

- source commit ID and tag;
- exact file-hash manifest;
- no-API release-gate report;
- valid manual observation manifest/output, labeled as pre-RC historical observation because its controller hash differs from the RC controller;
- immutable stored-replay inputs and assertion summary;
- known-limitations and no-secret declarations.

No generated observation becomes a current RC observation merely by being packaged.

RC include list complete: `yes` as a design; not yet committed.

## 7. RC exclude list

Exclude from the RC source commit and current-result authority:

- all caches, OS metadata, local environments, backups, and temporary files;
- bulk historical v3.2/v3.3/v3.4 outputs and reports;
- dry-run output as empirical model evidence;
- invalid/incomplete API observations as successful evidence;
- synthetic/contract tests as empirical model observations;
- score/taxonomy/protocol outputs not generated from the future exact RC commit;
- draft triples and draft paths (`aquaculture_triples_v3_1_draft.tsv`, `aquaculture_reasoning_paths_v3_1_draft.md`);
- unrelated root reports/tools such as general audit reports and annotation utilities unless separately justified;
- any secret/local-only value;
- the entire `results_v3/` tree by wildcard.

The future commit must use a file-by-file allowlist, never `git add .` or an unreviewed directory add.

RC exclude list complete: `yes`.

## 8. Data/knowledge freeze

| Data authority | SHA256 | RC role |
| --- | --- | --- |
| hold7 input TSV | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | required fixed seven-sample scope |
| full questions TSV | `b95ff221fd79eafbab892248c843ba85d6dec1e1ea48c4ee148c5f6b29b69302` | include only if full-question capability is claimed |
| triples v3 | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | authoritative structured evidence |
| reasoning paths v3 | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | authoritative path evidence |

The v3.1 draft triples/path hashes are `4c0c7a…` and `5f9162…`; they are explicitly excluded from RC runtime authority.

The RC manifest must record path, byte hash, row/line count, schema/version label, and whether the file is runtime input or derivation-only knowledge. Knowledge/reference sources must not silently replace the frozen triples/paths after tag creation.

Any data, triples, or paths hash change requires a new RC identifier and rerunning all applicable gates.

## 9. Prompt/model/protocol freeze

The planned RC manifest must contain these mandatory fields:

| Field | Freeze requirement |
| --- | --- |
| RC version | `aquaculture-final-method-v1.0.0-rc1` |
| planned commit ID | placeholder before commit; exact 40-character commit after authorized commit |
| file hashes | every authoritative production, validation, data, and evidence file |
| prompt/contract hash | unified contract hash, `build_prompt()` source hash, and per-sample rendered prompt hashes |
| model literal | exact `Qwen/Qwen2.5-14B-Instruct`, injected by the frozen command; no ambient model selection |
| Python executable/version | exact absolute executable and exact version, reverified at package creation |
| generation parameters | temperature, top_p, max_tokens and every provider generation option |
| timeout/retry/cache | explicit connect/read/total timeout, network retry count/backoff, citation retry, cache read/write/key policy |
| concurrency | exactly `1`, matching serial per-sample awaited execution |
| dataset/triples/paths | absolute or package-relative paths plus hashes and counts |
| output isolation | fresh empty RC-specific directory, no overwrite, no shared cache/output mutation, atomic finalization |
| no-secret declaration | names only; no values, headers, tokens, request dumps, or local config copies |
| release gates | IX, AO, CP, PB, M18, C01/C02, synthetic, method, typed, regressions, stored replay |
| known limitations | the limitations in section 12 and whether each is accepted or blocking |

The existing manual manifest supplies a useful schema precedent and freezes model literal, Python, retry count, fresh output, dataset, triples, and paths. It is not the RC manifest because it records controller SHA256 `cf32a8…`, while the current validated controller is `58ef29…`.

## 10. Generation parameter gaps

Static source review found:

| Parameter | Current explicit freeze status | Disposition |
| --- | --- | --- |
| model literal | runner reads `LLM_MODEL`; historical manual command injects a literal | future RC command/manifest can freeze literal without reading ambient value |
| temperature | absent from all three runner model calls | blocker; separately authorized protocol revision required |
| top_p | absent | blocker; separately authorized protocol revision required |
| max_tokens | absent; protocol labels budget only as `runner-native` | blocker; separately authorized protocol revision required |
| timeout | absent from runner calls and manifest | blocker; separately authorized protocol revision required |
| provider/network retry | no explicit retry/backoff contract | blocker; separately authorized protocol revision required |
| citation invalid-ID retry | final manual command freezes disabled and `max_id_retry=0` | complete for citation retry only |
| cache policy | call delegates to `openai_complete_if_cache`; no explicit cache read/write/key or bypass policy is frozen | blocker; separately authorized protocol revision required |
| concurrency | serial `for ... await llm_complete(...)` behavior; manual package authorizes one process | freeze manifest must record effective concurrency `1`; no code revision required if retained |

The current protocol source records prompts/results and uses abstract `runner-native` token-budget labels. It does not serialize the missing generation parameters. Provider defaults are not an acceptable RC freeze contract because they can drift without a repository diff.

Generation protocol complete: `no`.

## 11. Artifact authority map

| Artifact class | Authority |
| --- | --- |
| `manual_contract_aligned_hold7_API_observation_20260710T134450Z` | valid manual API observation for its own frozen historical source hashes; output SHA256 `594a66…`; not a current RC observation because its controller hash predates the current controller |
| `final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z` | invalid/incomplete observation; output SHA256 `8be4b2…`; never success evidence and never eligible for renaming as RC output |
| `final_method_hold7_prospective_model_binding_corrected_20260710T023502Z` | immutable historical stored-replay source; output SHA256 `5563b3…`; replay authority only |
| historical v3.2/v3.3/v3.4 artifacts | historical design/observation authority only; no current-RC claim |
| stored replay results | deterministic compatibility/regression evidence over stored objects; not a fresh API observation |
| dry-run outputs | prompt, wiring, retrieval, or serialization inspection only; no model-output authority |
| synthetic/contract tests | executable contract evidence only; no empirical dataset/model authority |
| AO07 implementation report | current no-API release-gate evidence for hashes recorded in section 2 |

Artifact names and hashes must remain immutable. A future RC API observation requires a fresh RC-specific directory and manifest referencing the exact tagged commit; historical results cannot be copied or renamed into that directory.

## 12. Known limitations

Blocking limitations:

1. temperature, top_p, max_tokens, timeout, network retry/backoff, and cache policy are not explicitly frozen;
2. validated authoritative source is not represented by current HEAD;
3. the future RC commit ID and tag do not yet exist;
4. no current-RC API observation exists, which is expected because API authorization is outside this review.

Non-blocking code notes, recorded without modification:

- controller contains dead no-op `if material and not bound and not anchors: pass`; it has no decision effect but should be removed only under a separate authorized cleanup with gates rerun;
- `automatic_control_decision_emitted=False` is a design invariant emitted by the controller, not a raw empirical metric. Reports must not interpret the zero count as evidence that a model never produced automation-like text; raw semantic/action audits are the empirical surface.

Other limitations:

- the orchestrator defaults to output locations that may already exist; the RC package must impose fresh-directory/no-overwrite policy externally unless a separate output-isolation revision is authorized;
- historical branches remain present in the runner and depend on exact RC flags being frozen;
- the valid manual observation is pre-RC source evidence, not post-tag model evidence.

## 13. Commit and tag plan

No git write is authorized in this review.

After a separate generation-protocol revision is authorized, implemented, and fully revalidated:

1. recompute every source/data/prompt hash;
2. regenerate the RC freeze review/manifest with no unresolved blocker;
3. verify the worktree allowlist and exclude caches/generated bulk artifacts;
4. create one selective source/data/validation/evidence commit;
5. record its 40-character commit ID into the final manifest in a follow-up manifest-only commit if necessary, or use a signed tag annotation containing the manifest hash;
6. create annotated tag `aquaculture-final-method-v1.0.0-rc1` on the exact validated commit;
7. verify tag target, clean relevant worktree, and hashes without running API;
8. create the evidence package from the tag using the explicit include list.

Planned commit scope:

`nine authoritative production files + AO/IX harness + frozen hold7/questions/triples/paths + final RC manifest/review + selected AO07 release-evidence reports`

The commit must not include the full untracked `results_v3/` tree.

## 14. Post-freeze API authorization boundary

Commit/tag/package creation does not authorize API execution.

A post-freeze API observation requires a new explicit user authorization naming:

- exact RC tag and commit;
- exact model literal and complete generation parameters;
- exact Python executable/version;
- exact dataset/triples/paths hashes;
- exact fresh output directory;
- cache and network retry policy;
- sample scope and concurrency;
- whether the observation is single-run, repeated, or stability-oriented.

Until that authorization exists, allowed post-freeze actions are static hash verification and package inspection only. No historical output may be promoted to a current RC observation.

## 15. Stop conditions

Stop RC commit/tag/package creation if any of the following holds:

- any mandatory generation parameter remains inherited or implicit;
- any authoritative file hash differs from the reviewed/validated set without rerunning gates;
- runner/controller/parser/schema/taxonomy/evaluation/prompt behavior changes without new authorization;
- dataset, triples, or paths hashes change;
- an authoritative dependency remains untracked or outside the selective commit;
- bulk generated results, cache, local config, or secret material enters the include list;
- the commit contains unrelated worktree changes;
- the manifest lacks the exact commit/tag/model/Python/output-isolation/no-secret fields;
- any release gate or stored replay fails after an authorized revision;
- a historical, invalid, dry-run, synthetic, or replay artifact is represented as a fresh RC API result;
- API/model/retrieval execution is attempted without separate post-freeze authorization.

## 16. Readiness

The authoritative source inventory and RC include/exclude design are complete, but the current state is not ready for commit/tag/package creation. Required generation controls are not explicit, and the validated source set is not represented by HEAD.

Freeze blockers:

- explicit temperature;
- explicit top_p;
- explicit max_tokens;
- explicit timeout;
- explicit provider/network retry and backoff;
- explicit cache policy;
- selective authoritative-source commit gap.

Readiness:

`blocked_by_release_candidate_freeze_review_gap`
