# AquaReason Full-Repository Historical Boundary and Reorganization Audit V1

> Audit date: 2026-09-04
> Repository: `/Users/cuihuafang/projects/LightRAG`
> Audit mode: `FULL_REPOSITORY_READ_ONLY_HISTORICAL_BOUNDARY_AUDIT`
> Current research phase: `STAGE9 = PAPER_CLOSURE_AND_MINIMAL_EXPERIMENT_POLISH`
> Mutation boundary: only this report was created
> Experiment/API/model execution: none

## 1. Executive Decision

The repository root is visually and navigationally cluttered, but the current AquaReason implementation is already technically isolated. The clutter comes primarily from three completed legacy aquaculture experiment generations, their root-level scripts/data, a very large old `results_v3` audit chain, upstream LightRAG product code, and local runtime living in one repository.

The central decisions are:

```text
RESEARCH_LINES_IDENTIFIED = 4
IS_AQUAREASON_AN_ITERATION_OF_OLD_LIGHTRAG = NO
LEGACY_METHOD_CODE_REQUIRED_BY_AQUAREASON = NO
LEGACY_DATA_REQUIRED_BY_AQUAREASON = NO
LEGACY_RESULTS_REQUIRED_FOR_CURRENT_PAPER = NO

PROJECT_ROOT_BOUNDARY_CLARITY = POOR
CURRENT_REPOSITORY_NEEDS_PHYSICAL_REORGANIZATION = NO
PHYSICAL_REORGANIZATION_SAFE_NOW = NO
LOGICAL_BOUNDARY_AUDIT_SUFFICIENT_BEFORE_E2 = YES
POST_SUBMISSION_ARCHIVE_RECOMMENDED = YES
```

The `NO` reorganization decision is time-specific: physical movement is not needed or safe before E2 and manuscript submission. It does not mean the root is tidy or that post-submission archival has no value.

The safe near-term intervention is a logical boundary plus an exact Stage9 checkpoint allowlist. The repository must not be “cleaned” by moving old files merely because AquaReason does not import them; old runners, manifests, reports, tags, absolute paths, and frozen reproducibility records bind many of those files to their current locations.

No source, test, input, existing result, report, runtime, or Git reference was changed by this audit.

## 2. Current AquaReason Scientific State

Current AquaReason authority overrides every old README, plan, index, or paper draft that still describes Evidence-Constrained LightRAG as the “current project.”

```text
CURRENT_PROJECT = AQUAREASON
CURRENT_STAGE = STAGE9_PAPER_CLOSURE_AND_MINIMAL_EXPERIMENT_POLISH
STAGE8 = CLOSED_PRIMARY_FROZEN
H1 = SUPPORTED
H2 = NOT_SUPPORTED
H3 = SUPPORTED
FULL_MANUSCRIPT_V1 = COMPLETE
E3 = COMPLETE_POST_HOC_SECONDARY_DIAGNOSTIC
NEXT_EXPERIMENT = E2_SECONDARY_MODEL_B3_B4_CROSS_MODEL_ROBUSTNESS
```

AquaReason's actual research chain is:

```text
real aquaculture water-quality time series
→ deterministic temporal tools
→ traceable Observation Evidence
→ bounded Knowledge Evidence
→ heterogeneous Observation/Knowledge states
→ deterministic controller
→ ANSWER / RECHECK / RETRIEVE / ABSTAIN
```

The current authority set begins at `results_v3/aquareason/`, `aquareason/`, `tests/aquareason/`, and `inputs/aquareason_*`. It does not begin at the root `RESEARCH_PROJECT_INDEX.md`, whose “current” project and branch describe the earlier NR/SP/EC line.

The current Git authority remains:

| Field | Actual value |
|---|---|
| Branch | `aquareason-v1` |
| HEAD | `9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd` |
| Relevant tag | `aquareason-stage8-complete-20260903` |
| Tracked modified | 0 |
| Staged | 0 |

This audit neither reopens Stage8 nor recalculates any formal statistic.

## 3. Repository Top-Level Inventory

### TOP_LEVEL_DIRECTORY_INVENTORY

There are 111 top-level entries excluding `.git`: 24 directories and 87 files. Including `.git`, there are 112 entries.

| Top-level directory | Approx. size | Primary role | Current boundary |
|---|---:|---|---|
| `.github/` | 32 KB | SHARED_INFRASTRUCTURE | upstream repository automation |
| `.idea/` | 36 KB | LOCAL_RUNTIME | IDE metadata; manual review only |
| `.venv/` | 730 MB | LOCAL_RUNTIME | local environment; ignored |
| `__pycache__/` | 1.5 MB | LOCAL_RUNTIME | disposable cache later |
| `aquareason/` | 2.0 MB | ACTIVE_AQUAREASON | current code namespace |
| `aquareason_stage8_formal_frozen_v1_bundle/` | 324 KB | FROZEN_ARTIFACT; RIGHTS_SENSITIVE | untracked; hidden gold present |
| `assets/` | 156 KB | SHARED_INFRASTRUCTURE | upstream UI asset |
| `docs/` | 8 KB | SHARED_INFRASTRUCTURE | upstream LightRAG docs |
| `examples/` | 196 KB | SHARED_INFRASTRUCTURE | upstream provider/storage examples |
| `inputs/` | 29 MB | ACTIVE_AQUAREASON; LOCAL_RUNTIME; RIGHTS_SENSITIVE | current FWI/frozen/runtime inputs |
| `lightrag/` | 6.6 MB | SHARED_INFRASTRUCTURE | upstream LightRAG package |
| `lightrag_hku.egg-info/` | 96 KB | SHARED_INFRASTRUCTURE / generated metadata | not AquaReason method code |
| `lightrag_webui/` | 904 KB | SHARED_INFRASTRUCTURE | upstream web UI |
| `rag_storage/` | 60 KB | LOCAL_RUNTIME | earliest LightRAG demo store |
| `rag_storage_aquaculture/` | 292 KB | LOCAL_RUNTIME; LEGACY_RESEARCH | V1 store |
| `rag_storage_aquaculture_v2/` | 2.5 MB | LOCAL_RUNTIME; LEGACY_RESEARCH | V2 store |
| `references_v3/` | 124 KB | LEGACY_RESEARCH; RIGHTS_SENSITIVE | old V3 evidence verification assets |
| `reproduce/` | 24 KB | SHARED_INFRASTRUCTURE | upstream reproduction helpers |
| `results/` | 164 KB | LEGACY_RESEARCH | V1 results |
| `results_v2/` | 1.6 MB | LEGACY_RESEARCH | V2 results |
| `results_v3/` | 112 MB | MIXED | legacy V3 plus current AquaReason |
| `source/` | 29 MB | LEGACY_RESEARCH; RIGHTS_SENSITIVE | old formal evidence source workspace |
| `source fulltexts/` | 46 MB | LEGACY_RESEARCH; RIGHTS_SENSITIVE | ignored third-party full texts |
| `tests/` | 908 KB | MIXED | AquaReason tests plus upstream test |

### Root-file inventory summary

The 87 loose root files comprise 25 Python files, 33 Markdown files, 11 TSV files, 4 text files, package/build/config files, `.env`, and `.DS_Store`.

Their dominant roles are:

- `LEGACY_RESEARCH`: 24 root research Python files excluding `setup.py`; V1/V2/V3 knowledge, triples, reasoning paths, test questions, state cases, plans, rubrics, audit notes, and logs.
- `SHARED_INFRASTRUCTURE`: `README*`, `LICENSE`, `setup.py`, requirements, Docker/service/config examples, manifest, and Git configuration.
- `LOCAL_RUNTIME`: `.env`, `.DS_Store`, `.venv/`, `__pycache__/`, and RAG stores.
- `ACTIVE_AQUAREASON`: no current AquaReason source is loose at root; current code is correctly namespaced under `aquareason/`.

The absence of a current root entrypoint and the presence of stale old “current project” indexes are why a newcomer can select the wrong project even though AquaReason itself is separated.

## 4. Historical Research-Line Map

### RESEARCH_LINE_TABLE

Four executed research/experiment lines are distinguishable. V1, V2, and V3 are successive generations of the old aquaculture Evidence-Constrained LightRAG program; AquaReason is a separate line.

| Research line | Original objective | Main code | Main inputs | Main results | Current status | Relationship to AquaReason | Can archive later? |
|---|---|---|---|---|---|---|---|
| LEGACY_V1_AQUACULTURE_RAG_BASELINES | Compare naive LightRAG, structured paths, and early evidence-constrained answers on small aquaculture questions | root `run_aquaculture_tests.py`, `run_structured_path_tests.py`, `run_evidence_constrained_path_tests.py`, demos | `aquaculture_knowledge.txt`, early triples/paths, `test_questions.txt`, RAG stores | `results/`, phase reports | CLOSED; HISTORICAL | no runtime or paper-result dependency | yes, after submission/path review |
| LEGACY_V2_EXPLANATION_CLOSED_LOOP | Validate a 30-question plus 13-state-case experimental/scoring loop for water-quality–feeding explanations | root `*_v2.py`, state-case runners, scoring scripts | V2 knowledge/triples/paths/questions/cases | `results_v2/` | CLOSED; SUPERSEDED_BY_V3_FOR_PAPER | no dependency; historical process evidence only | yes, as a complete V2 package |
| OLD_EVIDENCE_CONSTRAINED_LIGHTRAG_V3_FORMAL | Build publication-grade Penaeus-vannamei evidence governance, formal KB, and NR/SP/EC experiments | root V3 runners plus `minimal_execution_v1.py`, controller/evaluator/protocol; 103 scripts under non-Aqua `results_v3` | root V3 data; `references_v3/`; `source*`; formal registries/KB | non-Aqua `results_v3/`, formal three-path tag/results | CLOSED and FROZEN | governance ideas only; not current method/data/result evidence | yes, but only as a frozen, indexed unit |
| AQUAREASON | Test deterministic temporal tools, traceable observation evidence, bounded knowledge evidence, dual states, and controller-owned selective action | `aquareason/` | FWI plus `inputs/aquareason_*`; internal bounded corpus | `results_v3/aquareason/` | ACTIVE STAGE9; Stage8 frozen | current independent project | no archive before submission |

Two other repository elements are not counted as executed research lines:

- `lightrag/` and related web/API code are the upstream software framework/shared infrastructure.
- `AquaFeed-Agent` appears only as an unselected feasibility audit; its multimodal core was not implemented or executed.

The historical project count is therefore three completed old experiment chains plus one current independent chain.

## 5. AquaReason vs Legacy Boundary

```text
IS_AQUAREASON_AN_ITERATION_OF_OLD_LIGHTRAG = NO
```

This `NO` is based on implementation and evidence identity, not branding preference:

- AquaReason has an independent Python package, tests, dataset loader, temporal tools, benchmark, evaluator, runner, knowledge corpus, retrieval implementation, dual-state controller, frozen inputs, and statistics.
- Its task unit is a real water-quality time-series case, not the old static water-quality–feeding QA/state-case item.
- Its baselines are B0–B4, not NR/SP/EC.
- Its data are FWI continuous monitoring records, not old questions/triples/paths/formal KB.
- Its primary metrics and hypotheses are H1/H2/H3 under Stage8, not the old human-scored correctness/relevance/boundary or formal three-path claim matrix.
- No AquaReason module imports `lightrag` or a root legacy research module.
- Old empirical results are not used to compute or justify current H1/H2/H3.

The relationship is conceptual and infrastructural only: AquaReason reused lessons about hashes, manifests, structured output, provider abstraction, fail-closed validation, logging, reproducibility, and narrow claim boundaries.

Repository co-location and shared engineering ideas do not make AquaReason an incremental experiment of the old method.

## 6. Legacy Dependency Audit

### AQUAREASON_LEGACY_DEPENDENCY_TABLE

| Legacy asset | Referenced by | Reference type | Runtime dependency | Paper evidence dependency | Can move now? | Can archive later? | Risk |
|---|---|---|---:|---:|---:|---:|---|
| `lightrag/` package | no AquaReason import | shared repository ancestry only | NO | NO | NO | keep as shared upstream | old V1–V3 and package tooling use it |
| root V1/V2/V3 runners | no AquaReason import | none | NO | NO | NO | YES, after path review | old scripts cross-import and use root-relative paths |
| root legacy knowledge/triples/paths/questions/cases | no AquaReason open/read call | none | NO | NO | NO | YES, with owning chain | heavily referenced by legacy runners/reports |
| `rag_storage*` | no AquaReason reference | none | NO | NO | NO | YES, after legacy reproducibility decision | local stores may be rebuildable but are historical runtime |
| `results/` | no AquaReason reference | none | NO | NO | NO | YES | V1 audit trail |
| `results_v2/` | no AquaReason reference | none | NO | NO | NO | YES | V2 scoring/audit trail |
| non-Aqua `results_v3/` formal chain | no AquaReason import/read | historical boundary only | NO | NO | NO | YES as frozen package | manifests/tags/absolute paths make piecemeal moves unsafe |
| `references_v3/` and `source*` | no AquaReason read | none | NO | NO | NO | REVIEW_MANUALLY | rights-sensitive and old evidence-lineage critical |
| `research_direction_evaluation/aquareason_direction_feasibility_audit_v1.md` | Master Record and Stage2 audit | pre-Stage1 historical design citation | NO | NO for current empirical claims | NO | YES after reference repair | one document-reference edge |
| old formal three-path tag/results | Master Record boundary language only | project separation/provenance | NO | NO | NO | preserve/tag | demonstrates what AquaReason is not |

```text
AQUAREASON_LEGACY_DEPENDENCIES_FOUND = 1_DOCUMENT_REFERENCE_ONLY
LEGACY_RUNTIME_DEPENDENCIES_FOUND = 0
LEGACY_METHOD_CODE_REQUIRED_BY_AQUAREASON = NO
LEGACY_DATA_REQUIRED_BY_AQUAREASON = NO
LEGACY_RESULTS_REQUIRED_FOR_CURRENT_PAPER = NO
```

The single document-reference edge is useful historical provenance, not a computational dependency or current-paper evidence dependency.

## 7. Shared Infrastructure

The following must be distinguished from old research-method logic:

| Infrastructure class | Location/pattern | AquaReason relationship |
|---|---|---|
| Upstream package/build | `lightrag/`, `setup.py`, requirements, Docker files | co-located; not imported by AquaReason |
| Provider abstraction idea | old LightRAG adapters; AquaReason `stage4_provider.py` | idea reused; current implementation is standalone |
| Logging/records | old structured JSON/JSONL manifests and runtime logs | pattern reused; current schemas are independent |
| Hash utilities | repeated SHA256/canonical serialization patterns | concept reused; implemented inside AquaReason |
| Structured output | old NR/SP/EC response contracts | governance lesson only; schemas differ |
| Source registry/provenance | old Stage2F registries and formal KB | design precedent only; current corpus/evidence identities differ |
| Statistical discipline | old cluster/reproducibility scripts | practice reused; current six-test statistics are independent |
| Git tags/freezes | old formal tags and current Stage8 tag | common governance mechanism, separate identities |

AquaReason is therefore self-contained at runtime while sharing a repository and a research-engineering culture with its predecessor.

## 8. Code Directory Audit

### Current AquaReason code

- `aquareason/` contains 31 top-level Python files, including the untracked E3 diagnostic script, plus one bounded knowledge-corpus JSON.
- `tests/aquareason/` contains 18 tracked Python test files; caches are ignored.
- Static import inspection found only Python standard-library imports and `aquareason.*` relative/internal imports.
- No `from lightrag`, `import lightrag`, root legacy-runner import, or old evaluator/controller import exists in current AquaReason code/tests.

### Legacy research code

For this audit, `LEGACY_CODE_FILES` is operationally defined as root research Python files excluding `setup.py`, plus Python scripts inside non-Aqua `results_v3/`. It excludes upstream `lightrag/`, examples, web UI, generic package tests, and AquaReason.

```text
ROOT_LEGACY_RESEARCH_PYTHON = 24
RESULTS_V3_LEGACY_RESEARCH_PYTHON = 103
LEGACY_CODE_FILES = 127
AQUAREASON_ACTIVE_CODE_FILES = 31
```

Important legacy code clusters are:

- V1/V2 root runners that import `lightrag` and use root-relative knowledge/results/RAG-store paths.
- V3 root runners that import `lightrag.llm`, root V3 TSV/Markdown assets, and `results_v3/final_min030_stage_result/` inputs.
- final-method/controller/evaluator/protocol modules at root.
- generation-model selection, formal-KB construction, formal-three-path, validation, and minimal-execution scripts under `results_v3/`.

These files are inactive for AquaReason but not safe to move individually because they remain internally connected within the old frozen line.

## 9. Inputs/Data Audit

| Asset group | Data type | Rights sensitive | Reproducibility critical | Path bound | Hash bound | Currently used by AquaReason |
|---|---|---:|---:|---:|---:|---:|
| `inputs/aquareason_stage2_fwi/Data-Campaign-Data/` | raw external FWI snapshot | YES | YES | YES | YES | YES |
| `inputs/aquareason_stage4_runtime/` | DEV provider responses/manifests | YES/LOCAL | YES for Stage4 history | YES | YES | not for E2; current historical evidence |
| `inputs/aquareason_stage5_runtime/` | DEV provider responses/manifests | YES/LOCAL | YES for Stage5 history | YES | YES | E3 no; Master Record references |
| `inputs/aquareason_stage6_runtime/` | Stage7 responses/manifests | YES/LOCAL | YES | YES | YES | historical support only |
| `inputs/aquareason_stage8_formal/frozen-v1/` | public benchmark, hidden gold, manifests | YES | CRITICAL | YES | YES | YES |
| `inputs/aquareason_stage8_formal/execution-preflight-v2/` | current formal execution manifest | bounded metadata | CRITICAL | YES | YES | YES |
| `inputs/aquareason_stage8_formal/runtime/` | Run1–Run3 provider responses/results | YES/LOCAL | CRITICAL | YES | YES | YES for E3/audit |
| top-level frozen bundle | duplicate public/hidden/manifest/validation | YES | local backup only | referenced as bundle identity | byte-identical | not used by runner |
| `aquareason/stage5_knowledge_corpus_v1.json` | bounded current knowledge corpus | bounded provenance | CRITICAL | module-adjacent | YES | YES |
| root V1/V2/V3 data files | legacy knowledge/questions/triples/paths/cases | mixed | legacy only | YES | mixed | NO |
| `references_v3/` | old V3 verification notes/PDF/web captures | YES for full texts | legacy critical | YES | mixed | NO |
| `source/` | old formal evidence source workspace | YES | legacy critical | YES | YES in old manifests | NO |
| `source fulltexts/` | third-party full texts | YES | legacy provenance | YES | mixed | NO |
| `rag_storage*` | legacy LightRAG/KG/vector caches | local/runtime | legacy only | YES | generally NO | NO |

The highest-protection groups are FWI raw data, Stage8 frozen inputs, hidden gold, Stage8 runtime, provider responses, and the current knowledge corpus. None should be moved or staged by a broad Git command.

The old V1/V2/V3 data are not AquaReason data. Similar aquaculture terminology does not imply a dependency.

## 10. Results Audit

### RESULTS_DIRECTORY_BOUNDARY_MAP

| Results namespace | Files observed | Research ownership | Current-paper use | State | Future treatment |
|---|---:|---|---|---|---|
| `results/` | 7 | Legacy V1 | none | historical | archive as V1 unit after submission |
| `results_v2/` | 40 including `.DS_Store`; 39 tracked | Legacy V2 | none | closed/superseded | archive as V2 unit after submission |
| loose files at `results_v3/` root | 81 | Legacy V3 iterative runs/scoring | none | mostly historical/superseded | archive only with index and path review |
| `results_v3/final_min030_stage_result/` | 563 | Legacy V3/V3.1–V3.4 | none | dense development history | preserve; later archive as one package |
| `results_v3/min_exec_v1/` | 561 | Legacy V3 final-method convergence | none | detailed audit/runtime history | preserve; later archive as one package |
| `results_v3/stage2e*`, `stage2f*`, `stage2g*` | multiple registries/audits | Legacy V3 evidence governance | none | authoritative for old line | do not split; archive with old formal line |
| `results_v3/r2_formal_experiment_scope/` | 6 | Legacy V3 | none | frozen old scope | preserve/tag |
| `results_v3/generation_model_selection/` | 289 | Legacy V3 | none | frozen old model selection | preserve/tag |
| `results_v3/formal_lightrag_kb/` | 47 | Legacy V3 | none | frozen old KB | preserve/tag; rights review |
| `results_v3/final_method/` | 10 | Legacy V3 | none | frozen old EC method | preserve/tag |
| `results_v3/formal_three_path/` | 43 | Legacy V3 | none | closed formal NR/SP/EC | preserve/tag |
| `results_v3/reproducibility_validation/` | 2 | Legacy V3 | none | clean-clone validation | preserve with tag |
| `results_v3/research_direction_evaluation/` | 2 | transition/candidate audits | historical context only | bridge | keep until post-submission reference review |
| `results_v3/aquareason/` before this report | 32 | Current AquaReason | YES | mixed Stage1–Stage9 authority | keep in place |

Using a conservative non-cache definition, 1,853 files exist under `results/`, `results_v2/`, and non-Aqua `results_v3/`. This number includes old scripts, manifests, ledgers, and reports because those namespaces use “results” as complete research workspaces.

```text
LEGACY_RESULT_FILES = 1853
```

The old `results_v3/README.md` and root `RESEARCH_PROJECT_INDEX.md` remain accurate for the frozen old NR/SP/EC line but are stale as repository-wide “current project” entrypoints. They must be treated as legacy indexes, not silently edited during Stage9.

## 11. Runtime Audit

Runtime is spread across 12 logical groups relevant to the research history:

1. `rag_storage/` — generic earliest LightRAG demo store.
2. `rag_storage_aquaculture/` — V1 aquaculture store.
3. `rag_storage_aquaculture_v2/` — V2 aquaculture store.
4. loose V3 API/dry-run outputs at `results_v3/` plus their immediate iterative companions.
5. `results_v3/final_min030_stage_result/` execution/scoring development chain.
6. `results_v3/min_exec_v1/` cell runs, API observations, and dry-run records.
7. `results_v3/generation_model_selection/formal_execution_*`.
8. `results_v3/formal_lightrag_kb/lightrag_workspace_v1/`.
9. `results_v3/formal_three_path/` formal/stability execution artifacts.
10. `inputs/aquareason_stage4_runtime/`.
11. `inputs/aquareason_stage5_runtime/` plus Stage6/Stage7 DEV runtime as one AquaReason DEV-history class.
12. `inputs/aquareason_stage8_formal/runtime/`.

```text
RUNTIME_ARTIFACT_GROUPS = 12
```

This is a logical audit grouping, not a count of every run directory. Runtime files were not enumerated case-by-case.

Current AquaReason runtime alone occupies approximately 22 MB across Stage4–Stage8 inputs. The old runtime/result workspaces are substantially larger and more numerous, especially the 112 MB `results_v3/` tree.

Runtime is not a safe delete category. Some caches are disposable, but stored provider observations, manifests, selected-run identities, and frozen outputs are evidence.

## 12. Git/Ignore Audit

Git state before this report:

```text
TRACKED_TOTAL = 2210
TRACKED_ACTIVE_AQUAREASON = 75
TRACKED_LEGACY_OR_SHARED = 2135
UNTRACKED_SAFE = 8
UNTRACKED_SENSITIVE = 4
IGNORED_TOTAL = 24483
TRACKED_MODIFIED = 0
STAGED = 0
```

After this report is created, `UNTRACKED_SAFE = 9` and total individual untracked files are 13.

### Git-state classification

| Class | Assets | Decision |
|---|---|---|
| TRACKED_ACTIVE | 31 AquaReason files, 18 AquaReason tests, 25 AquaReason result files, Stage8 preflight-v2 manifest | protected current authority |
| TRACKED_LEGACY | root V1/V2/V3, non-Aqua results, old data indexes, old formal code/results | preserve; do not confuse with current |
| TRACKED_SHARED | upstream `lightrag`, web UI, examples, packaging/docs | not AquaReason method evidence |
| UNTRACKED_SAFE | nine exact Stage9/audit files after this report | exact checkpoint allowlist only |
| UNTRACKED_SENSITIVE | four top-level frozen-bundle files | never include in broad staging |
| IGNORED_REQUIRED_FOR_REPRODUCTION | FWI, AquaReason frozen/runtime inputs, legacy source/fulltexts/RAG stores, some formal runtime | preserve locally; rights and manifest controls apply |
| IGNORED_DISPOSABLE_RUNTIME | `__pycache__`, `.pyc`, `.DS_Store` | `SAFE_CLEANUP_LATER`, not now |
| IGNORED_LOCAL_ENVIRONMENT | `.venv`, `.env`, IDE/cache state | do not inspect secrets; manual lifecycle only |

Ignored count is dominated by `.venv` (24,014 entries). Other ignored groups include `inputs` (130 entries as seen by the parent Git index), ignored result/runtime files, caches, full texts, RAG stores, and local metadata.

`.env` is ignored and was not read. No secret payload was inspected or copied into this report.

## 13. Path/Hash/Manifest Binding Audit

### Current AquaReason bindings

| Binding | Bound location/identity | Consequence |
|---|---|---|
| Dataset defaults/tests | `inputs/aquareason_stage2_fwi/Data-Campaign-Data` | DO_NOT_MOVE |
| Stage8 construction output | `inputs/aquareason_stage8_formal/frozen-v1` | DO_NOT_MOVE |
| Stage8 runner defaults | frozen-v1, dataset root, execution-preflight-v2 | DO_NOT_MOVE |
| Stage8 statistics constants | Stage8 runtime, design, accepted Run1 JSON, final JSON/report | DO_NOT_MOVE |
| E3 diagnostic constants | Stage8 runtime/frozen-v1/final statistics JSON | DO_NOT_MOVE |
| Knowledge loader | module-adjacent `stage5_knowledge_corpus_v1.json` | DO_NOT_MOVE |
| Test fixtures | FWI root, frozen-v1, preflight-v1/v2 | DO_NOT_MOVE |
| Formal manifest hashes | benchmark files, source modules, prompts, schemas, corpus, controller, evaluator | DO_NOT_MODIFY_OR_MOVE |
| Paper authority index | absolute/current repository paths | move only after reference repair |

No hardcoded user-absolute path was found in active AquaReason Python code. Code derives `REPO_ROOT` from `__file__` and then uses hardcoded repository-relative locations. Many AquaReason reports record absolute paths as provenance, which still makes relocation undesirable during submission closure.

### Legacy bindings

- Root V1/V2/V3 runners use hardcoded root-relative knowledge, triples, paths, questions, result directories, and RAG stores.
- Old `results_v3` runners bind final-min030, minimal-execution, formal-KB, formal-three-path, validation, and model-selection paths.
- Old manifests and freeze reports record content hashes and path identities.
- Old clean-clone reproducibility uses tag `aquaculture-formal-three-path-v1.0.0` and exact historical locations.
- 114 legacy research-side files contain an absolute-path pattern; many more contain relative path references.
- Existing old indexes explicitly warn against moving frozen files merely to beautify the directory.

Therefore, lack of AquaReason dependency does not equal safe-to-move. It only means old assets can eventually be archived as coherent historical packages after their own path/tag/reproducibility review.

## 14. Root Clutter Audit

| Root asset class | Classification | Why it appears cluttered | Current action |
|---|---|---|---|
| `aquareason/`, `tests/aquareason/`, `inputs/aquareason_*` | ACTIVE_AQUAREASON | current project is nested among old root assets | KEEP_IN_PLACE |
| top-level Stage8 frozen bundle | FROZEN_ARTIFACT; RIGHTS_SENSITIVE | duplicate sits beside source tree | DO_NOT_MOVE; exclude from Git allowlist |
| 24 root research Python files | LEGACY_RESEARCH | three generations share flat root | ARCHIVE_AFTER_SUBMISSION as chain packages |
| root aquaculture knowledge/triples/paths/questions/cases | LEGACY_RESEARCH | versions coexist by suffix | MOVE_AFTER_PATH_REVIEW only |
| old root plans/logs/rubrics/reports | LEGACY_RESEARCH; SAFE_ARCHIVE_CANDIDATE | obsolete “current” language | ARCHIVE_AFTER_SUBMISSION |
| `lightrag/`, UI, examples, packaging | SHARED_INFRASTRUCTURE | upstream product and study coexist | KEEP_IN_PLACE unless repo split is later chosen |
| `results/`, `results_v2/`, non-Aqua `results_v3/` | LEGACY_RESEARCH | full workspaces rather than concise outputs | preserve now; archive by research line later |
| `rag_storage*` | LOCAL_RUNTIME | three stores at root | REVIEW_MANUALLY after legacy snapshot |
| `.env`, `.venv`, `.idea` | LOCAL_RUNTIME | machine-local state visible at root | ignored; no automatic delete |
| `__pycache__`, `.DS_Store` | SAFE_DELETE_CANDIDATE | generated clutter | SAFE_CLEANUP_LATER only |
| `source/`, `source fulltexts/`, legacy PDFs | RIGHTS_SENSITIVE | evidence assets coexist with code | REVIEW_MANUALLY; no broad archive/publication |

`SAFE_DELETE_CANDIDATE` is intentionally limited to generated caches and `.DS_Store`. No research result, response, manifest, RAG store, source document, `.venv`, or IDE workspace is approved for deletion by this audit.

Root clutter is therefore a discoverability problem first, not proof of corrupted experimental structure.

## 15. Reorganization Risk Assessment

```text
ROOT_PHYSICAL_REORGANIZATION_NOW = NO
LEGACY_RESULTS_ARCHIVE_NOW = NO
LEGACY_CODE_ARCHIVE_NOW = NO
AQUAREASON_INTERNAL_REORGANIZATION = NO
POST_SUBMISSION_ARCHIVE = YES
```

| Risk dimension | Rating | Reason |
|---|---|---|
| Current-project selection | HIGH | stale root/old results indexes still claim old NR/SP/EC is current |
| AquaReason import ambiguity | LOW | package and imports are isolated |
| Wrong runner selection | MEDIUM | many root legacy runners coexist with current package runners |
| Path breakage from moving legacy | HIGH | root-relative/absolute references and old manifests are widespread |
| Stage8 breakage from moving current | HIGH | paths, hashes, tests, manifests, and E3 bind exact locations |
| Rights leakage during broad staging | HIGH | untracked frozen bundle includes hidden gold; ignored inputs contain FWI/runtime |
| Result-output collision for E2 | LOW if manifest is frozen | no E2 path exists yet; choose a new explicit namespace |
| Value of immediate physical cleanup | LOW | no current code dependency ambiguity requires it |

The safest current decision is to leave bytes and paths untouched, use this report as the logical boundary, checkpoint exact safe Stage9 files, and postpone physical archival until the manuscript and E2 are closed.

## 16. Current Project Index

### CURRENT_PROJECT_INDEX

A future contributor should use the following five-minute map:

| Question | Current answer |
|---|---|
| What is the current project? | AquaReason, independent of old NR/SP/EC |
| What is the scientific objective? | auditable temporal evidence plus dual-state selective action on real water-quality time series |
| Where is current code? | `aquareason/` |
| Where are current tests? | `tests/aquareason/` |
| Where is current raw data? | `inputs/aquareason_stage2_fwi/Data-Campaign-Data/` — rights-sensitive |
| Where is the frozen benchmark? | `inputs/aquareason_stage8_formal/frozen-v1/` — includes hidden gold |
| Where is primary runtime? | `inputs/aquareason_stage8_formal/runtime/` — local-only/provider responses |
| Where is formal execution authority? | `inputs/aquareason_stage8_formal/execution-preflight-v2/` plus Stage8 runner/protocol |
| Where are current formal results? | `results_v3/aquareason/` Stage8 statistics/closure |
| Where is the paper? | `aquareason_stage9d_full_manuscript_draft_v1.md` in current results directory |
| Where is E3? | E3 report in current results plus `aquareason/run_stage9e_e3_state_error_attribution.py` |
| What are the old projects? | V1 in `results/`; V2 in `results_v2/`; V3 NR/SP/EC in non-Aqua `results_v3/` plus root legacy assets |
| What cannot be touched? | FWI, frozen-v1, hidden gold, Stage8 runtime, current corpus, manifests, hash-bound code/results |
| What is next? | E2: one secondary model, B3/B4 only, 128 provider rounds after static preflight |
| What should be read first? | current state audit, Master Record, gap audit, E3 report, then this boundary audit |

The root `RESEARCH_PROJECT_INDEX.md` and `results_v3/README.md` are old-line indexes. Their continued presence is historical evidence, not the current navigation authority.

## 17. Future Target Structure

This is conceptual only; no directory should be created from it during Stage9:

```text
LightRAG/
├── aquareason/                         # current method/code only
├── tests/aquareason/                   # current tests
├── inputs/
│   └── aquareason_*                    # current restricted/frozen/runtime data
├── results_v3/
│   └── aquareason/                     # current results and manuscript
├── project_index/
│   └── current_aquareason_index        # future logical entrypoint
├── legacy/
│   └── evidence_constrained_lightrag/
│       ├── v1/
│       ├── v2/
│       └── v3_formal_nr_sp_ec/
├── restricted_legacy_sources/          # policy-controlled, not public by default
├── lightrag/                            # shared/upstream software if retained
└── docs/                                # shared software documentation
```

Before adopting any such structure after submission:

1. freeze the final Stage9/E2/submission state;
2. export a complete old-line path/reference manifest;
3. decide whether archival should be a directory move, a separate branch/tag, or a separate repository;
4. preserve old tags as immutable reproduction identities;
5. separate rights-sensitive sources/runtime from public archive content;
6. repair only current navigation references, not historical report prose;
7. validate all current and selected legacy reproduction commands in a temporary checkout.

A separate archival repository or frozen release may be safer than mass-moving legacy paths inside the current branch.

## 18. Action Matrix

### REORGANIZATION_ACTION_MATRIX

| Asset | Current role | Current location | Proposed future action | Earliest safe time | Risk |
|---|---|---|---|---|---|
| AquaReason source | active method | `aquareason/` | DO_NOT_MOVE | not during current paper | HIGH |
| AquaReason tests | active contracts | `tests/aquareason/` | DO_NOT_MOVE | not during current paper | HIGH |
| FWI snapshot | current external data | Stage2 input | DO_NOT_MOVE | only after rights/path redesign | HIGH |
| Stage8 frozen-v1 | primary benchmark/gold | Stage8 input | DO_NOT_MOVE | never without new version/manifest | CRITICAL |
| Stage8 runtime | primary provider evidence | Stage8 input runtime | DO_NOT_MOVE | after publication retention policy, if ever | CRITICAL |
| Stage8 bundle | sensitive duplicate | root bundle | REVIEW_MANUALLY | after checkpoint and rights decision | HIGH |
| Stage9 reports/manuscript | current paper | AquaReason results | KEEP_IN_PLACE | through submission | HIGH |
| E3 script/report | current secondary diagnostic | current code/results | KEEP_IN_PLACE | through submission | HIGH |
| V1 root code/data/results | historical line | root plus `results/` | ARCHIVE_AFTER_SUBMISSION | after final submission checkpoint | MEDIUM/HIGH |
| V2 root code/data/results | historical line | root plus `results_v2/` | ARCHIVE_AFTER_SUBMISSION | after final submission checkpoint | MEDIUM/HIGH |
| V3 root code/data | frozen old formal line | root | MOVE_AFTER_PATH_REVIEW | after submission | HIGH |
| old `results_v3` formal chain | frozen old evidence/results | non-Aqua results_v3 | ARCHIVE_AFTER_SUBMISSION | after tag/path validation | HIGH |
| old transition audits | historical governance | research-direction dirs | KEEP_IN_PLACE then archive | after AquaReason paper references freeze | MEDIUM |
| `references_v3/` | old evidence sources | root directory | REVIEW_MANUALLY | after rights inventory | HIGH |
| `source/`, `source fulltexts/` | old restricted sources | root directories | REVIEW_MANUALLY | after rights inventory | CRITICAL |
| RAG stores | legacy runtime | three root dirs | REVIEW_MANUALLY | after rebuild/snapshot decision | MEDIUM |
| upstream LightRAG package | shared software | `lightrag/`, UI, examples | KEEP_IN_PLACE | until repository-split decision | MEDIUM |
| `.venv`, `.env`, `.idea` | local environment | root | REVIEW_MANUALLY | independent maintenance window | MEDIUM |
| `__pycache__`, `.pyc` | generated cache | multiple dirs | DELETE_CACHE_ONLY | later authorized cleanup | LOW |
| `.DS_Store` | generated metadata | multiple dirs | DELETE_CACHE_ONLY | later authorized cleanup | LOW |

No `DELETE` action is authorized for research assets. `ARCHIVE_AFTER_SUBMISSION` means preserve as an indexed, recoverable unit, not remove.

## 19. Pre-E2 Checkpoint Allowlist

The previous eight safe candidates remain valid. This report is the ninth candidate because it contains paths, counts, classifications, and aggregate facts but no secret, hidden-gold payload, raw FWI rows, or raw provider responses.

### SAFE_PRE_E2_CHECKPOINT_ALLOWLIST

1. `results_v3/aquareason/aquareason_stage9_paper_outline_and_claim_evidence_map_v1.md`
2. `results_v3/aquareason/aquareason_stage9_current_literature_and_novelty_collision_audit_v1.md`
3. `results_v3/aquareason/aquareason_stage9c_methods_dataset_benchmark_experimental_setup_draft_v1.md`
4. `results_v3/aquareason/aquareason_stage9d_full_manuscript_draft_v1.md`
5. `results_v3/aquareason/aquareason_stage9e_paper_to_experiment_gap_audit_v1.md`
6. `results_v3/aquareason/aquareason_stage9e_e3_b4_state_error_attribution_diagnostic_v1.md`
7. `aquareason/run_stage9e_e3_state_error_attribution.py`
8. `results_v3/aquareason/aquareason_current_project_state_structure_and_next_task_audit_v1.md`
9. `results_v3/aquareason/aquareason_full_repository_historical_boundary_and_reorganization_audit_v1.md`

```text
SAFE_PRE_E2_CHECKPOINT_FILES = 9
RIGHTS_SENSITIVE_CHECKPOINT_FILES = 0
```

Explicit exclusions:

- `aquareason_stage8_formal_frozen_v1_bundle/` and all four files within it;
- `.env`, credentials, provider configuration containing secrets;
- raw FWI data and all ignored `inputs/` content;
- hidden gold, frozen public cases, runtime manifests/responses, zip archives;
- legacy sources/full texts, legacy RAG stores, and large old runtime;
- every file not explicitly listed above.

Future staging must use exact file paths. `git add .` and `git add -A` are unsafe and prohibited by the checkpoint design.

This audit did not execute any Git write operation.

## 20. E2 Readiness

No repository reorganization is required before E2. The active code path is unambiguous when E2 names the `aquareason` runner/protocol explicitly.

| Potential blocker | Finding | E2 consequence |
|---|---|---|
| active code path ambiguity | none inside `aquareason/` | no blocker |
| legacy dependency ambiguity | zero runtime dependencies | no blocker |
| wrong runner selection | many legacy root runners exist | mitigate with exact module/path in manifest |
| provider adapter collision | old LightRAG adapters coexist | E2 must use/version an AquaReason-specific adapter |
| result output collision | no E2 namespace frozen yet | preflight must select a new non-Stage8 output path |
| path overwrite risk | high if Stage8 paths are reused | manifest must reject Stage8/runtime destinations |
| uncheckpointed Stage9 state | nine safe files untracked after this report | checkpoint recommended before E2 execution |

```text
E2_STATIC_PREPARATION_READY = YES
E2_API_EXECUTION_READY = NO
```

Static preparation may proceed after this audit because the current package, frozen benchmark, B3/B4 protocols, evaluator, and dependency boundary are clear. API execution remains closed until:

1. the safe Stage9 checkpoint is made by exact allowlist;
2. one secondary provider/model is selected and frozen;
3. structured-output and two-round B3/B4 compatibility pass static preflight;
4. provider-visible payloads are proven free of hidden gold;
5. a dedicated E2 manifest freezes 32 cases, B3/B4 only, 128 rounds, error rules, hashes, and a non-colliding output path;
6. local credentials/budget are confirmed without recording secrets;
7. the user explicitly authorizes API execution.

Legacy code need not be moved to prevent wrong-runner risk; exact E2 commands and manifest identities are sufficient and safer.

## 21. Final Decision

```text
TOP_LEVEL_ENTRIES = 111_EXCLUDING_DOT_GIT
RESEARCH_LINES_IDENTIFIED = 4

AQUAREASON_ACTIVE_CODE_FILES = 31
LEGACY_CODE_FILES = 127
LEGACY_RESULT_FILES = 1853
RUNTIME_ARTIFACT_GROUPS = 12

AQUAREASON_LEGACY_DEPENDENCIES_FOUND = 1_DOCUMENT_REFERENCE_ONLY
IS_AQUAREASON_AN_ITERATION_OF_OLD_LIGHTRAG = NO
LEGACY_METHOD_CODE_REQUIRED_BY_AQUAREASON = NO
LEGACY_DATA_REQUIRED_BY_AQUAREASON = NO
LEGACY_RESULTS_REQUIRED_FOR_CURRENT_PAPER = NO

PROJECT_ROOT_BOUNDARY_CLARITY = POOR
CURRENT_REPOSITORY_NEEDS_PHYSICAL_REORGANIZATION = NO
PHYSICAL_REORGANIZATION_SAFE_NOW = NO
LOGICAL_BOUNDARY_AUDIT_SUFFICIENT_BEFORE_E2 = YES
POST_SUBMISSION_ARCHIVE_RECOMMENDED = YES

ROOT_PHYSICAL_REORGANIZATION_NOW = NO
LEGACY_RESULTS_ARCHIVE_NOW = NO
LEGACY_CODE_ARCHIVE_NOW = NO
AQUAREASON_INTERNAL_REORGANIZATION = NO
POST_SUBMISSION_ARCHIVE = YES

SAFE_PRE_E2_CHECKPOINT_FILES = 9
RIGHTS_SENSITIVE_CHECKPOINT_FILES = 0

E2_STATIC_PREPARATION_READY = YES
E2_API_EXECUTION_READY = NO

FILES_MOVED = 0
FILES_DELETED = 0
CODE_MODIFIED = NO
EXPERIMENT_RUN = NO
API_CALLS = 0
GIT_ADD_EXECUTED = NO
GIT_COMMIT_EXECUTED = NO
GIT_TAG_EXECUTED = NO
GIT_PUSH_EXECUTED = NO

FINAL_STATUS = READY_FOR_GPT_FULL_REPOSITORY_BOUNDARY_REVIEW
```
