# AquaReason Final Research Asset Freeze and Git Provenance Audit V1

## 1. Audit Scope and Non-Mutation Guarantee

Audit ID: `AQUAREASON_FINAL_RESEARCH_ASSET_FREEZE_AND_GIT_PROVENANCE_PHASE_A_V1`  
Audit date: `2026-09-07`  
Project root: `/Users/cuihuafang/projects/LightRAG`  
Mode: `READ_ONLY_GIT_PROVENANCE_AND_FINAL_SCIENTIFIC_ASSET_AUDIT`

This audit inspected Git identity, tracked/untracked state, research code, tests, reports, manifests, runtime boundaries, ignore rules, file identities, and credential-risk indicators. It did not run Stage3, Stage4, Stage5, Stage7, Stage8, E2, E3, or S1 verification; it made no API/provider/model call; and it did not alter any existing scientific asset.

```text
GIT_ADD = NO
GIT_COMMIT = NO
GIT_TAG = NO
GIT_PUSH = NO
EXPERIMENT_RUN = NO
API_CALLS = 0
PROVIDER_CALLS = 0
MODEL_CALLS = 0
FILES_CREATED = 1
FILES_MODIFIED = 0
```

The sole created file is this audit. All proposed Phase B commands in Section 18 are text only and were not executed. No secret value was printed or copied into this report.

## 2. Current Scientific Authority State

The current authority state was confirmed from the complete research map, post-S1 handoff, S1 closure and independent review, Draft V2, final gap check, E3 authority, and E2 V2 closure.

```text
PROJECT = AquaReason
STAGE8 = CLOSED_AND_FROZEN
H1 = SUPPORTED
H2 = NOT_SUPPORTED
H3 = SUPPORTED
E3 = CLOSED
E2_V2 = CLOSED
E2_CROSS_MODEL_ROBUSTNESS = SUPPORTED
S1_OBSERVATION_EVIDENCE_FORMAL_VERIFICATION = CLOSED_PASS
S1_TECHNICAL_VERIFICATION = PASS
S1_INDEPENDENT_REVIEW = PASS
STOP_EXPERIMENT_EXPANSION = YES
S2 = DEFER
S3 = DEFER
S4 = DEFER
SCIENTIFIC_NARRATIVE_CLOSED = YES
SUBMISSION_PREPARATION_READY = YES
SUBMISSION_READY = NO
```

S1 remains a supplementary C1 bounded executable contract verification, not a new primary experiment, H4, external gold standard, mathematical proof, or causal performance test. Its denominators remain separate: current bounded Stage3 regression `49/49`; historical initial report `40/40` with `HISTORICAL_ROSTER_UNAVAILABLE`; natural FWI internal cases `8/8`; Stage8 existing trace replay `288/288` records; mutation coverage `8 methods / 9 directed scenarios`. These units are not pooled.

The frozen scientific chain remains:

```text
Water-quality time series
-> deterministic temporal tools
-> Observation Evidence
-> Knowledge Evidence
-> heterogeneous Observation / Knowledge State
-> frozen deterministic controller
-> ANSWER / RECHECK / RETRIEVE / ABSTAIN
```

## 3. Current Git Identity

### Branch

`aquareason-v1`; the local branch is two commits ahead of `personal/aquareason-v1`.

### HEAD

`7f0674dcc8ac7bfdf72c5673c377b2dde02f445a`  
Subject: `research: checkpoint AquaReason manuscript V1 and E3 before E2`

### Existing tags

- Tag pointing at current HEAD: `aquareason-pre-e2-manuscript-v1-20260904`.
- Stage8 tag: `aquareason-stage8-complete-20260903`.
- Stage8 commit: `9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd`.
- The Stage8 commit is an ancestor of current HEAD.
- Proposed tag `aquareason-scientific-freeze-post-s1-20260907` does not currently exist.

### Worktree status

Before this report was created, `git status --short` contained 31 `??` entries and no tracked modifications; these represented 47 untracked, non-ignored files because Git collapsed two untracked directories. After creating this report, the expected state is 32 `??` entries / 48 untracked, non-ignored files, still with zero tracked modifications. The index is empty.

```text
TRACKED_MODIFIED_COUNT = 0
STAGED_COUNT = 0
WORKTREE_STATUS = UNTRACKED_ASSETS_PRESENT; NO_TRACKED_MODIFICATIONS
```

## 4. Scientific Asset Inventory

The four classes used below are exclusive primary dispositions for the audited asset. Class A is the final scientific freeze set; Class B is retained locally but not committed; Class C must never be staged; Class D is historical or superseded and not needed in the final-freeze delta.

| Asset | Current state | Classification | Audit determination |
|---|---|---|---|
| `aquareason/` Stage3 core: `data.py`, `tools.py`, `evidence.py`, `benchmark.py`, `evaluator.py`, `run_stage3_validation.py` | tracked, unchanged | CLASS A | Minimal deterministic Observation Evidence and evaluator chain. |
| Stage4 code: `stage4_cases.py`, `stage4_protocol.py`, `stage4_provider.py`, `stage4_evaluator.py`, `run_stage4_bounded.py`, `run_stage4_provider_smoke.py` | tracked, unchanged | CLASS A | Required historical implementation provenance for H1 workflow. |
| Stage5 code/corpus: `knowledge.py`, `stage5_cases.py`, `stage5_protocol.py`, `stage5_retrieval.py`, `stage5_evaluator.py`, `stage5_knowledge_corpus_v1.json`, `run_stage5_bounded.py` | tracked, unchanged | CLASS A | Knowledge Evidence and frozen bounded retrieval surface supporting H2/C2 context. |
| Stage6 code: `stage6_cases.py`, `stage6_controller.py`, `stage6_protocol.py`, `stage6_evaluator.py`, `run_stage6_bounded.py` | tracked, unchanged | CLASS A | Frozen heterogeneous state/controller/evaluator implementation. |
| Stage8 code: `stage8_formal_cases.py`, `stage8_formal_protocol.py`, `stage8_formal_runner.py`, `stage8_retrieval_available.py`, `run_stage8_formal_construction.py`, `run_stage8_final_statistics.py` | tracked, unchanged at tagged chain | CLASS A | Formal benchmark protocol and statistics infrastructure. |
| E3 code/report | tracked at current HEAD | CLASS A | Closed offline post-hoc diagnostic; no new experiment. |
| E2 V2 current implementation, minimal dependencies, one V2 test, frozen manifest, small run metadata, and closure | untracked/ignored mix | CLASS A | Required for the closed secondary RQ3-only robustness result; exact files are in Section 6. |
| Stage3/4/5/6/8 tests already under `tests/aquareason/` | 18 tracked, unchanged | CLASS A | Includes the current three-module Stage3 49-test roster, Stage6 controller tests, and Stage8 formal validation tests. |
| S1 package | 16 files, untracked; two `.log` files ignored | CLASS A | Thirteen technical-manifest members plus manifest, independent review, and closure. |
| Stage8 copied `formal_case_manifest.json` and `formal_static_validation_summary.json` | untracked, not ignored | CLASS A | Small machine-readable identity and static-validation metadata without raw observation arrays. |
| Stage8 copied `formal_public_cases.jsonl` and `formal_hidden_gold.jsonl` | untracked, not ignored | CLASS C | Contain observation-window material and/or source-row references; rights-sensitive derived records. |
| Stage9F Draft V2 | untracked | CLASS A | Frozen scientific manuscript state, not submission-formatted final manuscript. |
| Stage9F final gap check | untracked | CLASS A | Final scientific-closure/gap authority. |
| Complete research map and post-S1 handoff | untracked | CLASS A | Current authority routing and stopping boundary. |
| Historical E2 V1 adapters, recovery/diagnostic scripts, their tests, and no-API/failure reports | untracked | CLASS D | Superseded by E2 V2; retain history locally but do not add to final-freeze delta. |
| Provider runtimes and responses under `inputs/aquareason_stage*` | ignored, local | CLASS B | Preserve local execution provenance; do not commit full runtime. |
| Raw FWI dataset | ignored, local | CLASS C | Rights unresolved; never add. |
| `.env`, caches, `.DS_Store`, temporary files | ignored or local | CLASS C | Credential and repository-hygiene denylist. |

Tracked research-scope inventory totals are 32 files under `aquareason/`, 18 under `tests/aquareason/`, 33 under `results_v3/aquareason/`, and one tracked Stage8 execution manifest under `inputs/`, for 84 already-tracked scoped files. File existence alone was not treated as sufficient for Class A.

## 5. Tracked / Modified / Untracked Classification

### TRACKED_UNCHANGED

- All 84 already-tracked AquaReason-scoped files are unchanged.
- The Master Record, all current Stage8 design/construction/Run1/statistics authorities, Stage8 final statistics JSON, E3 script/report, core Stage3-8 code, and 18 established tests are already committed.
- `inputs/aquareason_stage8_formal/execution-preflight-v2/formal_execution_protocol_manifest.json` is the only tracked file under the AquaReason input roots.

### TRACKED_MODIFIED

None.

### UNTRACKED_RESEARCH_ASSETS

- The 33 exact Phase B allowlist files in Section 6, including this report.
- Historical/superseded E2 files listed in Class D are research history, not final-freeze candidates.

### UNTRACKED_LOCAL_ONLY

- Full runtime material is ignored rather than shown by ordinary `git status`.
- Historical E2 no-API/preflight/failure materials remain untracked and should remain outside the final-freeze commit.

### UNTRACKED_DANGEROUS

- `.env` exists, is ignored, is not tracked, and was treated as secret-bearing without reading or reporting its values.
- `aquareason_stage8_formal_frozen_v1_bundle/formal_public_cases.jsonl` and `formal_hidden_gold.jsonl` are untracked and **not ignored**. This is the principal Phase B blocker.
- `.DS_Store` files exist but are ignored.

## 6. Final Scientific Freeze Allowlist

`EXACT_PHASE_B_ALLOWLIST` contains 33 files. The count is file-based, not directory-entry-based. Already-tracked Class A files need no `git add`; they enter the eventual tag through ancestry.

### E2 V2 implementation and test

1. `aquareason/run_stage9e_e2_v2_offline_statistics.py` — closed-result offline verification/statistics implementation.
2. `aquareason/stage9e_e2_v2.py` — frozen E2 V2 execution/manifest implementation.
3. `aquareason/stage9e_e2_siliconflow_provider.py` — provider adapter imported by E2 V2; no credential value embedded by the audited prefix scan.
4. `aquareason/stage9e_e2_siliconflow_runner.py` — runner/context dependency imported by E2 V2 and offline statistics.
5. `tests/aquareason/stage9e_e2_v2_tests.py` — focused V2 contract test; other E2 V1 tests are historical-only.

### Stage8 safe machine-readable freeze metadata

6. `aquareason_stage8_formal_frozen_v1_bundle/formal_case_manifest.json` — 32-case identities/hashes and frozen protocol metadata; no raw observation arrays.
7. `aquareason_stage8_formal_frozen_v1_bundle/formal_static_validation_summary.json` — small deterministic static-freeze summary.

### E2 V2 minimal ignored metadata

8. `inputs/aquareason_stage9_e2_siliconflow_qwen_v2/frozen-v1/e2_v2_execution_manifest.json` — frozen E2 execution/analysis/conclusion contract and hashes.
9. `inputs/aquareason_stage9_e2_siliconflow_qwen_v2/runtime/paired-run1-attempt1/case_manifest.json` — case order/set hashes only.
10. `inputs/aquareason_stage9_e2_siliconflow_qwen_v2/runtime/paired-run1-attempt1/run_manifest.json` — run identity, provider settings, artifact hashes, and validity; no raw response body.
11. `inputs/aquareason_stage9_e2_siliconflow_qwen_v2/runtime/paired-run1-attempt1/run_summary.json` — 274-byte bounded run summary.

### Current reports and manuscript authorities

12. `results_v3/aquareason/aquareason_stage9e_e2_v2_paired_run1_attempt1_statistics_and_closure_v1.md` — final E2 V2 statistics/closure.
13. `results_v3/aquareason/aquareason_stage9f_full_manuscript_draft_v2.md` — scientific manuscript state only; not submission ready.
14. `results_v3/aquareason/aquareason_stage9f_final_submission_gap_check_v1.md` — final gap authority.
15. `results_v3/aquareason/aquareason_complete_experiment_and_research_map_v1.md` — current complete authority map.
16. `results_v3/aquareason/aquareason_post_s1_submission_handoff_v1.md` — stopping gate and submission-preparation handoff.

### S1 complete bounded verification package

17. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/artifact_manifest.json` — binds 13 technical members.
18. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/closure.md` — final stopping gate.
19. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/formal_verification_report.md` — technical authority.
20. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/independent_review.md` — independent-context software review.
21. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/mutation_test_inventory.csv` — 8-method/9-scenario inventory.
22. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/protected_input_identity.json` — protected-input identity hashes.
23. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_case_checks.csv` — bounded per-case checks.
24. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_current_summary.json` — current Stage3 summary identity.
25. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_evidence_and_checks.json` — manifest-bound bounded evidence/check output.
26. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_test_inventory.csv` — exact 49-test roster.
27. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_tests.log` — manifest-bound test record; force-add required because `*.log` is ignored.
28. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_validation_stdout.log` — manifest-bound, byte-identical validation summary record; force-add required.
29. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage8_trace_checks.csv` — 288 existing trace-replay records.
30. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/supplementary_verification_matrix.csv` — seven-dimension publication-facing matrix.
31. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/verification_summary.json` — small machine-readable summary.
32. `results_v3/aquareason/s1_observation_evidence_formal_verification_v1/verify_s1.py` — bounded verifier retained for reproducibility; not executed in this audit.

### This audit

33. `results_v3/aquareason/aquareason_final_research_asset_freeze_and_git_provenance_audit_v1.md` — Phase A provenance authority.

## 7. Local-Only Research Archive

`LOCAL_ONLY_COUNT = 7` aggregated entries:

1. `inputs/aquareason_stage4_runtime/` — full provider/runtime records.
2. `inputs/aquareason_stage5_runtime/` — full provider/runtime records.
3. `inputs/aquareason_stage6_runtime/` — Stage6/Stage7 local runtime and invalid-attempt history.
4. `inputs/aquareason_stage8_formal/runtime/` — 15 accepted runs, invalid technical attempt, response files, and ZIP archives.
5. `inputs/aquareason_stage9_e2_secondary_model/`, `inputs/aquareason_stage9_e2_siliconflow_compatibility_confirmation/`, `inputs/aquareason_stage9_e2_siliconflow_http400_diagnostic/`, and `inputs/aquareason_stage9_e2_siliconflow_qwen/` — E2 V1/preflight/failure history.
6. `inputs/aquareason_stage9_e2_siliconflow_qwen_v2/runtime/paired-run1-attempt1/provider_rounds.jsonl` — 128 full provider rounds; local only.
7. `inputs/aquareason_stage9_e2_siliconflow_qwen_v2/runtime/paired-run1-attempt1/responses.jsonl` — 64 full response records; local only.

Only the four minimal E2 V2 metadata files in Class A should cross the ignored `inputs/` boundary by exact force-add. Full runtime, journals, and raw responses must not.

## 8. Explicit Git Denylist

`EXPLICIT_PHASE_B_DENYLIST` has 12 aggregated entries:

| # | Denied path/pattern | Present now? | Reason |
|---:|---|---|---|
| 1 | `inputs/aquareason_stage2_fwi/Data-Campaign-Data/` | YES, ignored, untracked | Raw FWI; redistribution rights unresolved. |
| 2 | `aquareason_stage8_formal_frozen_v1_bundle/formal_public_cases.jsonl` | YES, untracked, not ignored | Derived observation windows; rights-sensitive. |
| 3 | `aquareason_stage8_formal_frozen_v1_bundle/formal_hidden_gold.jsonl` | YES, untracked, not ignored | Hidden gold with source-row references; rights-sensitive. |
| 4 | `inputs/aquareason_stage*/**/provider_rounds.jsonl` | YES, ignored | Full request/response transport journal. |
| 5 | `inputs/aquareason_stage*/**/responses.jsonl` and raw response/body dumps | YES, ignored | Full provider output; no final-freeze necessity. |
| 6 | `.env`, `.env.*`, `*.env*` except reviewed public examples | `.env` YES, ignored | Credential-bearing files. |
| 7 | `*credential*`, `*secret*`, `*token*`, private key files, provider key stores | No confirmed in AquaReason allowlist | Secret material is always denied. |
| 8 | Request dumps containing authorization headers or bearer values | No secret-valued candidate confirmed; term-bearing runtime exists | Transport/authentication boundary. |
| 9 | `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.cache/` | YES in repository; ignored | Generated cache. |
| 10 | `.DS_Store` | YES; ignored | OS metadata. |
| 11 | `*.swp`, `*.swo`, `*~`, editor temporary files | None found in audited scope | Temporary, non-scientific. |
| 12 | Large derived windows, full execution journals, runtime ZIPs, debug dumps, and nonessential caches | YES | Rights/size/privacy/no-scientific-necessity boundary. |

No Phase B command may use `git add .`, `git add -A`, `git add aquareason/`, `git add results_v3/aquareason/`, or any runtime directory wildcard.

## 9. Secret / Credential Safety Audit

- `.env` exists at repository root, is ignored by `.gitignore:14`, and is not tracked. Its value content was not printed or copied. Risk classification: `LOCAL_SECRET_FILE_PRESENT`.
- Repository-wide tracked prefix scan found no tracked OpenAI/DeepSeek/SiliconFlow-style key candidate and no long bearer-value candidate.
- Untracked tests contain long bearer-shaped **test placeholders** in historical E2 V1 test fixtures; those tests are Class D and are not allowlisted.
- Generic keyword matches (`API_KEY`, `TOKEN`, `AUTHORIZATION`, provider names) occur in code, tests, reports, and manifests as environment-variable names, protocol fields, or documentation. Keyword presence alone was not treated as a credential value.
- AquaReason runtimes contain files mentioning authentication/secret-related terms, but the path-only prefix scan found no secret-value candidate. They remain Class B/C regardless and are not allowlisted.
- No tracked secret risk was found by the safe path/pattern scan. This is not a substitute for a dedicated pre-publication secret scanner.

```text
SECRET_OR_CREDENTIAL_RISK_FOUND = YES (ignored local .env exists)
TRACKED_SECRET_RISK_FOUND = NO
SECRET_VALUES_REPORTED = NO
```

## 10. FWI Rights and Raw-Data Git Boundary

`inputs/aquareason_stage2_fwi/Data-Campaign-Data/` exists locally. No file under it is tracked by the parent repository. The root `inputs/` rule ignores it, and its own `.gitignore` additionally excludes confidential pond mapping patterns and private/source-data directories.

```text
FWI_RIGHTS_STATUS = UNRESOLVED
RAW_FWI_TRACKED = NO
RAW_FWI_IGNORED = YES
RAW_FWI_IN_ALLOWLIST = NO
PUBLIC_REPOSITORY_ACCESS_IS_REDISTRIBUTION_PERMISSION = NO
```

The copied Stage8 public/hidden JSONL files are also excluded because public cases materialize derived observation windows and hidden gold contains row-level source references. The safe Class A Stage8 files contain only identities, hashes, counts, protocol metadata, and validation summaries.

## 11. Runtime and Provider Artifact Boundary

All `inputs/aquareason_stage*` roots are ignored by the root `inputs/` rule, except one previously force-tracked Stage8 execution-preflight manifest. Total local sizes observed were approximately: Stage2 7.1 MB, Stage4 2.1 MB, Stage5 3.9 MB, Stage6 5.2 MB, Stage8 11 MB, E2 V1 3.6 MB plus small diagnostics, and E2 V2 3.4 MB.

E2 V2 contains six files. Four small metadata files are allowlisted: 61,580-byte frozen execution manifest; 1,105-byte case manifest; 1,311-byte run manifest; and 274-byte run summary. The 128-round `provider_rounds.jsonl` and 64-record `responses.jsonl` remain local-only. The E2 run manifest's stored hashes matched all four referenced artifacts, but the two large/raw artifacts are represented only by their hashes in the committed metadata.

Historical failed/invalid E2 and Stage7 runtime remains local provenance and is not required by the final scientific freeze.

## 12. .gitignore Coverage Audit

| Boundary | Coverage | Evidence / limitation |
|---|---|---|
| Raw FWI | PASS | Root `inputs/` ignores the full raw-data root; raw files are not tracked. |
| `.env` / secrets | PASS for `.env` naming | `*.env*` ignores the present root `.env`. Generic arbitrary secret filenames still require denylist discipline. |
| Runtime | PASS | Root `inputs/` ignores AquaReason runtime roots. |
| Provider raw output | PASS when stored under `inputs/` | `provider_rounds.jsonl` and `responses.jsonl` under runtime roots are ignored. |
| Python/test caches | PASS | `__pycache__`, `*.py[cod]`, `.pytest_cache`, and common caches are ignored. |
| OS metadata | PASS | `.DS_Store` is ignored. |
| Top-level Stage8 copied derived records | **FAIL** | `formal_public_cases.jsonl` and `formal_hidden_gold.jsonl` are not ignored because the copied bundle is outside `inputs/`. |
| Editor temporary files | PARTIAL | Current rules do not explicitly cover all `*.swp`/`*~` forms; none were found in the audited scope. |

```text
PHASE_B_PREREQUISITE = ADD_EXPLICIT_IGNORE_PROTECTION_FOR_STAGE8_PUBLIC_AND_HIDDEN_JSONL_THEN_REAUDIT_STATUS
```

Recommended later ignore semantics are to ignore the entire top-level copied bundle and explicitly unignore only `formal_case_manifest.json` and `formal_static_validation_summary.json`. This audit does not modify `.gitignore`.

## 13. Final Authority Hash Check

SHA-256 was computed read-only:

| Authority | SHA-256 |
|---|---|
| E2 V2 final statistics/closure | `c7af232d429198f2e3769e3a1bba9901f419d31c9d75fa469dca83b3acd38979` |
| S1 closure | `803729b07952f4a21a7b8f672c45363ba2ad57fea9fb80adf8a6e54ae3577c0c` |
| S1 independent review | `e27609c1ab0a00ec87841f9bcda7ea7c53627f108312071b5e80cb781dfdc92a` |
| S1 artifact manifest | `3604cdfabfcaa195e74f8836f4bd3e6b2ed7f89504ab51665856043dd79878f0` |
| Complete experiment/research map | `0124ebdc9568277ff1912e9034d12f299a44e86e33c639dd7d70c57d345abfc6` |
| Draft V2 | `e46523b2a435979faf39c6ffffc81455f2beec3a6d71c0cd52d43830d911bc56` |
| Final gap check | `51874d110ae6c272e2fde1ce3d429ff1cc9172b0e9ae5dd60a1e39b8d55b70cf` |
| Post-S1 handoff | `a81bdae0613cd9b6075db751bff46074348b6f573a1611f6bd15793dabad7672` |
| E3 report | `2b33fcbdf595549922f5e2006290ea84829883fa36a6b6063733add10dd970bb` |

All 13 members of the S1 technical artifact manifest matched their declared hashes. The manifest and independent-review hashes also match the values recorded in S1 closure. E2 V2 run-manifest hashes matched its case manifest, provider rounds, responses, and run summary. No raw dataset-wide hash operation was performed.

```text
FINAL_AUTHORITY_HASH_CHECK = PASS
S1_MANIFEST_MEMBERS = 13/13 MATCH
```

## 14. Git Provenance Completeness

### Stage8

Committed and tagged at `9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd` by `aquareason-stage8-complete-20260903`. Current HEAD descends from it. Core code, tests, formal reports/statistics, and the tracked execution-preflight V2 manifest have Git provenance. The raw/derived formal data and runtime intentionally remain outside Git; safe copied case-manifest/static-summary metadata is still untracked.

### E3

The E3 script and final report are committed at current HEAD `7f0674dcc8ac7bfdf72c5673c377b2dde02f445a`, tagged `aquareason-pre-e2-manuscript-v1-20260904`. Provenance: `COMMITTED`.

### E2

E2 V2 implementation, focused test, frozen manifest, minimal run metadata, and final closure currently exist only in the worktree/ignored input area. Provenance: `WORKTREE_ONLY_UNTRACKED`. Historical E2 V1 files are also untracked but are not part of the final-freeze delta.

### Stage9F

Draft V2 and final gap check exist only in the worktree. Draft V1 and earlier Stage9 authorities are committed at current HEAD, but they do not replace V2. Provenance: `WORKTREE_ONLY_UNTRACKED`.

### S1

The complete 16-file S1 package exists and is internally hash-consistent, but none is committed. Two manifest members are ignored by the generic log rule. Provenance: `WORKTREE_ONLY_UNTRACKED_OR_IGNORED`.

The current Git chain is therefore:

```text
Stage8 COMMITTED+TAGGED
-> E3 COMMITTED+HEAD_TAGGED
-> E2 V2 WORKTREE_ONLY
-> Stage9F WORKTREE_ONLY
-> S1 WORKTREE_ONLY
-> current map/handoff WORKTREE_ONLY
```

`SCIENTIFIC_ASSET_CHAIN_COMPLETE = NO` for current Git provenance. A correctly bounded Phase B commit would close the final-authority provenance gap while preserving raw/right-sensitive data outside Git.

## 15. Phase B Readiness Gate

| Gate | Result |
|---|---|
| Exact allowlist | PASS: 33 files |
| Exact denylist | PASS: 12 aggregated entries |
| No tracked secret | PASS |
| No raw FWI inclusion | PASS |
| No unexplained tracked scientific modification | PASS: zero modified |
| Final authority set identified | PASS |
| Commit scope bounded | PASS |
| No ambiguous full-runtime inclusion | PASS |
| No unprotected rights-sensitive accidental-add surface | **FAIL**: two top-level Stage8 JSONL files are unignored |

```text
PHASE_B_READY = NO
BLOCKER = GITIGNORE_DOES_NOT_PROTECT_TOP_LEVEL_STAGE8_PUBLIC_AND_HIDDEN_DERIVED_JSONL
REMEDIATION = SEPARATELY_AUTHORIZE_IGNORE_HARDENING; RECHECK_STATUS_AND_SECRET_BOUNDARY; THEN EXECUTE_ONLY_THE_EXACT_ALLOWLIST
```

This is an engineering provenance blocker only. It does not reopen or alter any scientific conclusion.

## 16. Proposed Commit Message

```text
freeze AquaReason post-S1 scientific research assets
```

The wording intentionally does not claim submission readiness, publication finality, or camera readiness.

## 17. Proposed Scientific Freeze Tag

```text
PROPOSED_FINAL_TAG = aquareason-scientific-freeze-post-s1-20260907
```

The name does not collide with an existing tag and follows the existing lowercase `aquareason-...-YYYYMMDD` style. Current HEAD is an appropriate pre-Phase-B baseline but not the final tag target; the tag must point to the separately authorized Phase B commit, not to current HEAD.

## 18. Exact Proposed Phase B Commands

The following commands are proposed only. They must not be executed until the Section 15 prerequisite is resolved and a separate Phase B authorization is given.

Normal, non-ignored allowlist:

```bash
git add -- \
  aquareason/run_stage9e_e2_v2_offline_statistics.py \
  aquareason/stage9e_e2_siliconflow_provider.py \
  aquareason/stage9e_e2_siliconflow_runner.py \
  aquareason/stage9e_e2_v2.py \
  tests/aquareason/stage9e_e2_v2_tests.py \
  aquareason_stage8_formal_frozen_v1_bundle/formal_case_manifest.json \
  aquareason_stage8_formal_frozen_v1_bundle/formal_static_validation_summary.json \
  results_v3/aquareason/aquareason_stage9e_e2_v2_paired_run1_attempt1_statistics_and_closure_v1.md \
  results_v3/aquareason/aquareason_stage9f_full_manuscript_draft_v2.md \
  results_v3/aquareason/aquareason_stage9f_final_submission_gap_check_v1.md \
  results_v3/aquareason/aquareason_complete_experiment_and_research_map_v1.md \
  results_v3/aquareason/aquareason_post_s1_submission_handoff_v1.md \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/artifact_manifest.json \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/closure.md \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/formal_verification_report.md \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/independent_review.md \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/mutation_test_inventory.csv \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/protected_input_identity.json \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_case_checks.csv \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_current_summary.json \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_evidence_and_checks.json \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_test_inventory.csv \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage8_trace_checks.csv \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/supplementary_verification_matrix.csv \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/verification_summary.json \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/verify_s1.py \
  results_v3/aquareason/aquareason_final_research_asset_freeze_and_git_provenance_audit_v1.md
```

Exact force-add exceptions for reviewed, small, ignored artifacts only:

```bash
git add -f -- \
  inputs/aquareason_stage9_e2_siliconflow_qwen_v2/frozen-v1/e2_v2_execution_manifest.json \
  inputs/aquareason_stage9_e2_siliconflow_qwen_v2/runtime/paired-run1-attempt1/case_manifest.json \
  inputs/aquareason_stage9_e2_siliconflow_qwen_v2/runtime/paired-run1-attempt1/run_manifest.json \
  inputs/aquareason_stage9_e2_siliconflow_qwen_v2/runtime/paired-run1-attempt1/run_summary.json \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_tests.log \
  results_v3/aquareason/s1_observation_evidence_formal_verification_v1/stage3_validation_stdout.log
```

Mandatory staged review:

```bash
git diff --cached --stat
git diff --cached --name-status
git diff --cached --check
git status --short
```

Only after verifying that the staged set is exactly the 33-file allowlist:

```bash
git commit -m "freeze AquaReason post-S1 scientific research assets"
git tag -a aquareason-scientific-freeze-post-s1-20260907 -m "AquaReason post-S1 scientific research asset freeze"
```

```text
COMMANDS_PROPOSED_ONLY = YES
COMMANDS_EXECUTED = NO
PUSH_PROPOSED = NO
```

## 19. Remaining Submission-Preparation Work

Even after a future Phase B commit/tag, `SUBMISSION_PREPARATION_READY != SUBMISSION_READY`. Remaining work includes:

- final figures, legends, panels, source-data mapping, and visual QA;
- complete verified references and target-journal formatting;
- FWI rights/redistribution determination and rights-safe release scope;
- final Data Availability and Code Availability statements;
- institutional/author ethics determination;
- funding, competing interests, and author-contribution statements;
- author metadata, reporting checklists, supplementary-file rules, and submission-system fields.

These items do not authorize new experiments and do not change H1/H2/H3, E2, E3, or S1.

## 20. Final Decision

```text
FINAL_DECISION = PHASE_A_AUDIT_COMPLETE; SCIENTIFIC_STATE_UNCHANGED; PHASE_B_NOT_READY_UNTIL_IGNORE_BOUNDARY_IS_HARDENED_AND_RECHECKED
PHASE_B_READY = NO
SCIENTIFIC_ASSET_CHAIN_COMPLETE = NO (CURRENT_GIT); PROPOSED_ALLOWLIST_IDENTIFIED
STOP_EXPERIMENT_EXPANSION = YES
GIT_ADD_EXECUTED = NO
GIT_COMMIT_EXECUTED = NO
GIT_TAG_EXECUTED = NO
GIT_PUSH_EXECUTED = NO
```
