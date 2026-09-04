# AquaReason Current Project State, Structure, and Next-Task Audit V1

> Audit date: 2026-09-04
> Project root: `/Users/cuihuafang/projects/LightRAG`
> Audit type: `READ_ONLY_PROJECT_RECONCILIATION + FILE_STRUCTURE_AUDIT + NEXT_TASK_READINESS_AUDIT`
> Research phase: `STAGE9 = PAPER_CLOSURE_AND_MINIMAL_EXPERIMENT_POLISH`
> Experiment/API execution in this audit: `NONE`
> Only artifact created by this audit: this report

## 1. Executive Summary

- `PROJECT_STATE_RECONCILED = YES`.
- AquaReason studies whether deterministic temporal tools, provenance-bound observation evidence, applicability-aware knowledge evidence, heterogeneous evidence states, and a deterministic selective-action controller improve bounded water-quality reasoning and decision reliability.
- Stage0–Stage8 are reconciled. Stage8 remains `CLOSED` and `PRIMARY_FROZEN`.
- The current branch, HEAD, and Stage8 tag agree exactly: `aquareason-v1` at `9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd`, tagged `aquareason-stage8-complete-20260903`.
- No tracked file is modified and no file is staged. The versioned Stage8 code, tests, reports, statistics, and execution manifest match HEAD.
- The local frozen benchmark artifacts have the recorded hashes; the untracked top-level frozen bundle is byte-identical to the local `frozen-v1` copy.
- Stage8 is therefore scientifically and locally intact. Its raw/frozen/runtime inputs remain ignored/local-only by policy, so the Git tag alone is not a self-contained copy of rights-sensitive data or provider runtime.
- `FULL_MANUSCRIPT_DRAFT_V1 = COMPLETE`, but `MANUSCRIPT_SUBMISSION_READY = NO`.
- E3 is complete as a `POST_HOC_SECONDARY_DIAGNOSTIC`; it neither changes Stage8 primary results nor creates a new primary test.
- The only next research experiment worth executing is `E2_SECONDARY_MODEL_B3_B4_CROSS_MODEL_ROBUSTNESS`.
- E2 must not be run yet: the secondary model/provider, compatibility preflight, and frozen E2 execution manifest do not yet exist.
- The repository is logically separated and reproducibility-aware, but archive-heavy: `PROJECT_STRUCTURE_STATUS = STRUCTURALLY_SOUND_BUT_ARCHIVE_HEAVY`.
- Physical reorganization before E2 is not warranted. Logical indexing and a safe Stage9 Git checkpoint are recommended.

## 2. Research Goal

The project asks three falsifiable questions on real aquaculture water-quality time series: whether deterministic temporal tools improve structured trend/change-point/QC reasoning; whether provenance- and applicability-constrained Knowledge Evidence improves knowledge attribution; and whether heterogeneous evidence states plus a frozen controller improve selective decisions relative to ordinary Tools + RAG.

The intended contribution is not a new time-series algorithm, a comprehensive aquaculture knowledge base, generic RAG novelty, automated farm control, or a production-safety guarantee.

The defensible method contribution is the bounded combination of traceable and independently recomputable Observation Evidence, heterogeneous Observation/Knowledge state semantics, controller-owned `ANSWER / RECHECK / RETRIEVE / ABSTAIN` decisions, and hash-bound experimental identities.

The formal scope remains DO, pH, and temperature over T1–T4 tasks in one FWI source, with four formal ponds and 32 fixed challenge cases.

## 3. Current Scientific Status

```text
CURRENT_RESEARCH_PHASE = STAGE9_PAPER_CLOSURE_AND_MINIMAL_EXPERIMENT_POLISH
STAGE8_STATUS = CLOSED
STAGE8_PRIMARY = FROZEN
H1 = SUPPORTED
H2 = NOT_SUPPORTED
H3 = SUPPORTED
NEW_CORE_EXPERIMENT_REQUIRED = NO
CURRENT_SECONDARY_EXPERIMENT_GAP = E2
```

The formal primary result remains unchanged:

- H1: B2 versus B0 structured temporal correctness improved by `+0.625`; Holm-adjusted P1 rejects.
- H2: P2a/P2b/P2c do not reject after Holm correction; favorable descriptive signals do not alter `NOT_SUPPORTED`.
- H3: B4 versus B3 Decision Accuracy improved by `+0.4375`, and Unsafe Answer Rate changed by `-0.40625`; P3/P4 reject after Holm correction.
- B3 and B4 GAR remain `0/8`; the evidence supports decision reliability and unsafe-answer reduction, not general answer-quality improvement.

Stage8 integrity checks performed in this audit:

| Check | Actual state | Decision |
|---|---|---|
| Expected commit | `9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd` | MATCH |
| Expected tag | `aquareason-stage8-complete-20260903` | MATCH; points to expected commit |
| Tracked Stage8 diff from HEAD | none | PASS |
| Public cases SHA256 | `7db3d6fb4978d24c51897b1252d23ed8ac5e23112996297c3edabc7873a493b4` | MATCH |
| Hidden gold SHA256 | `6cb49f7c3e4bd66ff715af6e8589b2a6c07b6afa4ae2f32163c43d49b7acfd5d` | MATCH |
| Case manifest SHA256 | `cc252da64544a73ddee4bccb0e1ab05596c6decde6da7591e035d3c4aa9a6f77` | MATCH |
| Static validation SHA256 | `b376d3cec8edf8877c7248a1e3db5eff85f0e4b877fc89a0841fae08e8ecac99` | MATCH |
| Final statistics SHA256 | `2f9fd39c3987f6fc5f2bce1c09a57dc2a9e752fa02afc9ccc835609d7f0ed542` | MATCH |
| Top-level frozen bundle | four files byte-identical to `frozen-v1` | PASS; local/untracked/sensitive |

The Master Record embeds the older HEAD `7d86e12e2ad1cce920bd00d4ccbfae6223352d79`, because it is a historical Stage8 handover snapshot. The live repository and the later Stage8 checkpoint are authoritative for current Git state. The Master Record must not be rewritten merely to update its embedded SHA.

## 4. Stage0–Stage9 Reconciliation

| Research component | Status | Authoritative artifact | Remaining work |
|---|---|---|---|
| Stage0 | CLOSED | pre-AquaReason freeze boundary; Master Record history | None; keep separate from AquaReason evidence |
| Stage1 | COMPLETE | `aquareason_research_problem_and_benchmark_design_v1.md` | Preserve RQ/H/contribution boundaries |
| Stage2 | COMPLETE_WITH_BOUNDARIES | `aquareason_stage2_fwi_dataset_admission_and_freeze_audit_v1.md` | Rights wording and device-identity limitation only |
| Stage3 | COMPLETE | Stage3 validation report/JSON plus loader/tools/evaluator | No rerun required |
| Stage4 | CLOSED | Stage4 B0-vs-B2 result and closure | None; H1 bounded evidence frozen |
| Stage5 | CLOSED | corrected B1/B2/B3 Run2 closure and Knowledge Evidence records | None; preserve H2 negative result |
| Stage6 | COMPLETE | dual-evidence design, implementation, controller, evaluator | No method change |
| Stage7 | CLOSED | Protocol V2 final DEV closure | None; keep failed/old attempts historical |
| Stage8 | CLOSED; PRIMARY FROZEN | Stage8 tag, formal design/freeze, runtime identities, statistics JSON, final closure | No primary rerun or modification |
| Stage9 manuscript | ACTIVE; DRAFT V1 COMPLETE | outline, literature audit, Methods draft, full manuscript V1 | V2, figures/tables, references, availability, rights, language, journal format |
| Stage9 E3 | COMPLETE; POST_HOC_SECONDARY_DIAGNOSTIC | E3 report and read-only diagnostic script | Integrate bounded E3 text into manuscript V2 |
| Stage9 E2 | NOT_STARTED | Stage9E gap audit defines scope | Select/freeze secondary model; preflight; manifest; local run; review |

There is no Stage10. All remaining work belongs to Stage9.

## 5. Current Manuscript Status

```text
FULL_MANUSCRIPT_DRAFT_V1 = COMPLETE
MANUSCRIPT_SUBMISSION_READY = NO
```

Completed paper work comprises Stage9-A outline/claim map; Stage9-B literature/novelty audit; Stage9-C Methods, Dataset, Benchmark, and Setup draft; Stage9-D full manuscript V1; Stage9-E gap audit; and the E3 diagnostic with paper-update recommendations.

Submission closure still requires secondary-model robustness through E2 unless explicitly waived, manuscript V2 integration, formal figures/tables, reference normalization, Data/Code Availability, FWI rights handling, language polishing, consistency review, and target-journal formatting.

Only E2 is a new model experiment. Figures, tables, references, availability, rights, language, and formatting are manuscript/submission tasks, not “new experiments.”

## 6. E3 Closure

`E3_STATUS = COMPLETE` and `E3_TYPE = POST_HOC_SECONDARY_DIAGNOSTIC`.

| E3 item | Run1 result |
|---|---:|
| Total | 32 |
| Schema valid | 29 |
| Schema invalid | 3 |
| Controller replay | 29/29 |
| Oracle controller contract | 32/32 |
| Actual action correct | 24/29 |
| Gold-O action correct | 24/29 |
| Gold-K action correct | 29/29 |
| Gold-both action correct | 29/29 |
| Rescued by gold O | 0 |
| Rescued by gold K | 5 |
| Observation State action-sensitive errors | 0 |
| Knowledge State action-sensitive errors | 5 |
| Wrong-action unsafe | 0/32 |
| Payload/scope unsafe | 5/32 |

Run2 and Run3 reproduce the same direction: controller replay remains exact, gold-K replacement rescues action errors, gold-O replacement rescues none, and schema/payload failures remain separate channels.

E3 does not establish a causal component effect, does not make hidden gold deployable, does not enter the original Holm family, and does not modify H1/H2/H3.

## 7. Remaining Experiment Gap

```text
NEXT_RESEARCH_TASK = E2_SECONDARY_MODEL_B3_B4_CROSS_MODEL_ROBUSTNESS
```

E2 is the only currently justified experiment because it directly addresses the remaining high reviewer risk: H3 and the B4 schema/state behavior have only been evaluated with one primary model/provider configuration.

| Step | Required output | Current state |
|---|---|---|
| E2-A | secondary model/provider selection | NOT DONE |
| E2-B | static compatibility preflight | NOT DONE |
| E2-C | frozen execution manifest | NOT DONE |
| E2-D | user-local API execution | NOT AUTHORIZED / NOT READY |
| E2-E | secondary result review | BLOCKED ON E2-D |

Frozen E2 scope is B3 only (`32 × 2 = 64` rounds) plus B4 only (`32 × 2 = 64` rounds), totaling 128 provider rounds. It uses one secondary model and one paired execution with no result-driven repeats. It must not expand to B0/B1/B2, a third model, or multiple repeats without later explicit authorization, and must remain secondary directional robustness rather than a Stage8/H3 re-analysis.

## 8. Repository Structure

The following is the current relevant tree, intentionally limited to depth sufficient for structure rather than runtime-record enumeration:

```text
LightRAG/
├── aquareason/
│   ├── core loader/tool/evidence/knowledge modules
│   ├── Stage4/5/6 protocols, evaluators, runners
│   ├── Stage8 formal builder/protocol/runner/statistics
│   ├── run_stage9e_e3_state_error_attribution.py
│   └── __pycache__/
├── tests/aquareason/
│   ├── Stage3–Stage8 contract and runner tests
│   └── __pycache__/
├── inputs/
│   ├── aquareason_stage2_fwi/
│   │   └── Data-Campaign-Data/{.git, csv, 3 xlsx, README}
│   ├── aquareason_stage4_runtime/{provider-smoke, run1, static preparations}
│   ├── aquareason_stage5_runtime/{run1, corrected run2, static preparation}
│   ├── aquareason_stage6_runtime/{Stage7 runs/attempts, static preparations}
│   └── aquareason_stage8_formal/
│       ├── frozen-v1/{public cases, hidden gold, case manifest, validation}
│       ├── execution-preflight-v1/
│       ├── execution-preflight-v2/
│       └── runtime/{formal-run1, formal-run2, formal-run3, zip copies}
├── aquareason_stage8_formal_frozen_v1_bundle/
│   └── exact four-file local copy of frozen-v1
└── results_v3/aquareason/
    ├── Stage1–Stage8 design, validation, closure, and statistics artifacts
    └── Stage9 outline, literature, manuscript, gap, E3, and current audit
```

Observed size/file-count context, excluding interpretive significance:

| Path | Approx. size | Files | Structural meaning |
|---|---:|---:|---|
| `aquareason/` | 2.0 MB | 90 | source plus Python caches |
| `tests/aquareason/` | 868 KB | 54 | tests plus Python caches |
| `inputs/aquareason_stage2_fwi/` | 7.1 MB | 59 | frozen third-party source snapshot |
| Stage4/5/6 runtime combined | 11.2 MB | 50 | historical/local runtime |
| `inputs/aquareason_stage8_formal/` | 11 MB | 78 | frozen benchmark, manifests, three formal runs |
| top-level frozen bundle | 324 KB | 4 | local duplicate including hidden gold |
| `results_v3/aquareason/` before this audit | 908 KB | 31 | reports/statistics, current plus historical |

File count alone is not evidence of structural disorder. Names, stage boundaries, and runtime separation are mostly explicit.

## 9. Directory Role Classification

### DIRECTORY_ROLE_TABLE

| Directory/class | Role classification | Current handling |
|---|---|---|
| `aquareason/` Python sources | ACTIVE_CODE | Keep in place |
| `aquareason/__pycache__/` | RUNTIME_ARTIFACT | Ignore; later cleanup is optional |
| `tests/aquareason/` Python tests | ACTIVE_TEST | Keep in place |
| `tests/aquareason/__pycache__/` | RUNTIME_ARTIFACT | Ignore; later cleanup is optional |
| `inputs/aquareason_stage2_fwi/Data-Campaign-Data/` | FROZEN_INPUT; RIGHTS_SENSITIVE_DATA | Keep fixed; do not publish/move casually |
| `inputs/aquareason_stage4_runtime/` | RUNTIME_ARTIFACT; HISTORICAL_REPORT | Preserve through submission |
| `inputs/aquareason_stage5_runtime/` | RUNTIME_ARTIFACT; HISTORICAL_REPORT | Preserve through submission |
| `inputs/aquareason_stage6_runtime/` | RUNTIME_ARTIFACT; HISTORICAL_REPORT | Preserve through submission |
| `inputs/aquareason_stage8_formal/frozen-v1/` | FROZEN_INPUT; RIGHTS_SENSITIVE_DATA | Immutable local authority |
| `inputs/aquareason_stage8_formal/execution-preflight-v1/` | SUPERSEDED_REPORT | Keep for audit history |
| `inputs/aquareason_stage8_formal/execution-preflight-v2/` | FROZEN_PRIMARY_RESULT | Current execution binding; keep fixed |
| `inputs/aquareason_stage8_formal/runtime/` | FROZEN_PRIMARY_RESULT; LOCAL_ONLY_ARTIFACT | Preserve exact paths and bytes |
| `aquareason_stage8_formal_frozen_v1_bundle/` | FROZEN_INPUT; LOCAL_ONLY_ARTIFACT; RIGHTS_SENSITIVE_DATA | Exclude from safe checkpoint |
| Stage1–Stage8 files in `results_v3/aquareason/` | FROZEN_PRIMARY_RESULT / HISTORICAL_REPORT / SUPERSEDED_REPORT | Keep co-located for now |
| Stage9 outline/literature/methods/manuscript | CURRENT_MANUSCRIPT | Safe checkpoint candidates |
| Stage9 gap audit/current reconciliation | CURRENT_MANUSCRIPT | Safe checkpoint candidates |
| Stage9 E3 report/script | SECONDARY_DIAGNOSTIC | Safe checkpoint candidates |
| `.env` | LOCAL_ONLY_ARTIFACT | Ignored; never checkpoint |

## 10. Result-File Classification

Every file present in `results_v3/aquareason/` before this report, plus this report, is classified below. Classification is logical only; no file was moved, renamed, or deleted.

| File | Classification |
|---|---|
| `aquareason_project_master_record_and_paper_baseline_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_research_problem_and_benchmark_design_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage2_fwi_dataset_admission_and_freeze_audit_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage3_minimal_benchmark_tools_evaluator_validation_v1.md` | HISTORICAL_BUT_KEEP |
| `aquareason_stage3_validation_summary_v1.json` | HISTORICAL_BUT_KEEP |
| `aquareason_stage4_b0_vs_b2_bounded_llm_tool_use_preparation_v1.md` | SUPERSEDED_BUT_KEEP |
| `aquareason_stage4_b0_vs_b2_bounded_llm_tool_use_result_and_closure_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage5_case_level_knowledge_proposition_and_gold_construct_audit_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage5_corrected_b1_b2_b3_real_run2_result_and_closure_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage5_entry_species_culture_system_provenance_resolution_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage5_minimal_knowledge_evidence_b1_b3_design_v1.md` | HISTORICAL_BUT_KEEP |
| `aquareason_stage5_minimal_knowledge_evidence_b1_b3_static_implementation_v1.md` | HISTORICAL_BUT_KEEP |
| `aquareason_stage6_b4_dual_evidence_state_and_selective_action_design_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage6_b4_dual_evidence_static_implementation_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage7_b3_vs_b4_protocol_v2_final_dev_result_and_closure_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage7_run1_final_response_failure_taxonomy_and_dev_gate_v1.md` | HISTORICAL_BUT_KEEP |
| `aquareason_stage8_formal_b0_b4_experiment_design_and_freeze_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage8_formal_b0_b4_runner_static_preflight_and_no_api_dry_run_v1.md` | HISTORICAL_BUT_KEEP |
| `aquareason_stage8_formal_benchmark_construction_and_static_freeze_v1.md` | SUPERSEDED_BUT_KEEP |
| `aquareason_stage8_formal_benchmark_construction_and_static_freeze_v2.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage8_formal_run1_primary_metric_computation_and_result_audit_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage8_formal_run1_primary_metrics_v1.json` | CURRENT_AUTHORITATIVE |
| `aquareason_stage8_formal_runner_execution_binding_bounded_correction_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage8_three_repeat_final_statistics_and_closure_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage8_three_repeat_final_statistics_v1.json` | CURRENT_AUTHORITATIVE |
| `aquareason_stage9_paper_outline_and_claim_evidence_map_v1.md` | CURRENT_MANUSCRIPT |
| `aquareason_stage9_current_literature_and_novelty_collision_audit_v1.md` | CURRENT_MANUSCRIPT |
| `aquareason_stage9c_methods_dataset_benchmark_experimental_setup_draft_v1.md` | CURRENT_MANUSCRIPT |
| `aquareason_stage9d_full_manuscript_draft_v1.md` | CURRENT_MANUSCRIPT |
| `aquareason_stage9e_paper_to_experiment_gap_audit_v1.md` | CURRENT_AUTHORITATIVE |
| `aquareason_stage9e_e3_b4_state_error_attribution_diagnostic_v1.md` | CURRENT_SECONDARY |
| `aquareason_current_project_state_structure_and_next_task_audit_v1.md` | CURRENT_AUTHORITATIVE |

Potential future archive candidates, only after submission and with an index preserving provenance, are the files currently marked `HISTORICAL_BUT_KEEP` or `SUPERSEDED_BUT_KEEP`. No current authoritative, manuscript, or secondary file should be physically archived before E2.

## 11. Git Working-Tree Audit

```text
CURRENT_BRANCH = aquareason-v1
CURRENT_HEAD = 9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd
LATEST_RELEVANT_TAG = aquareason-stage8-complete-20260903
TAG_TARGET = 9bfa3a237cab8d6e66b3ad47cd356998b2d52fdd
TRACKED_MODIFIED = 0
STAGED_FILES = 0
```

Before this audit report was created, Git exposed 11 individual untracked files: seven safe Stage9/E3 files and four files in the top-level frozen bundle. Creating this report adds one safe untracked file, so the post-audit working tree has 12 individual untracked files.

| Stage8-checkpoint successor artifact | Git state before this report | Checkpoint safety |
|---|---|---|
| Stage9-A outline/claim map | UNTRACKED | SAFE CANDIDATE |
| Stage9-B literature/novelty audit | UNTRACKED | SAFE CANDIDATE |
| Stage9-C Methods/setup draft | UNTRACKED | SAFE CANDIDATE |
| Full manuscript draft V1 | UNTRACKED | SAFE CANDIDATE |
| Stage9E gap audit | UNTRACKED | SAFE CANDIDATE |
| E3 report | UNTRACKED | SAFE CANDIDATE |
| E3 script | UNTRACKED | SAFE CANDIDATE |
| This reconciliation audit | NEW/UNTRACKED | SAFE CANDIDATE |
| top-level four-file frozen bundle | UNTRACKED | EXCLUDE; contains hidden gold and restricted derived data |

Ignored/local material confirmed in scope:

- `.env` exists, is untracked, and is ignored by `*.env*`; its contents were not read.
- Raw FWI material under `inputs/` is ignored and rights-sensitive.
- Stage4–Stage8 runtime, including raw provider responses and zip copies, is ignored/local-only.
- Stage8 `frozen-v1` public cases and hidden gold are ignored; only the execution-preflight-v2 manifest is tracked under `inputs/aquareason_stage8_formal/`.
- The top-level frozen bundle is not ignored and is therefore visibly untracked; it must not be accidentally included in a safe checkpoint.
- No secret-like key/token literal was found in the seven existing safe candidate files.

The checkpoint tag is a valid code/report/statistics checkpoint, but deliberately not a complete Git copy of restricted inputs or runtime. Reproducibility therefore depends on the recorded hashes plus preservation of the local rights-sensitive assets.

## 12. Structure Risk Assessment

| Dimension | Rating | Evidence |
|---|---|---|
| CODE_SEPARATION | GOOD | AquaReason code is isolated under `aquareason/`; tests are separate |
| DATA_SEPARATION | ACCEPTABLE | Raw/frozen/runtime are stage-separated, but all live under ignored `inputs/` |
| RESULT_SEPARATION | GOOD | AquaReason reports are isolated under `results_v3/aquareason/` with stage/version names |
| CURRENT_VS_HISTORICAL_DISCOVERABILITY | NEEDS_CLEANUP | current, supporting, historical, and superseded reports share one flat directory |
| REPRODUCIBILITY_SAFETY | ACCEPTABLE | strong hashes/manifests/tag; restricted inputs/runtime are local-only and path-bound |

```text
PROJECT_STRUCTURE_STATUS = STRUCTURALLY_SOUND_BUT_ARCHIVE_HEAVY
```

The main risk is accidental movement, inclusion, or loss of ignored/local-only frozen artifacts—not inability to understand the code/result layout.

## 13. Do-Not-Move List

### DO_NOT_MOVE_LIST

1. `inputs/aquareason_stage2_fwi/Data-Campaign-Data/` and its nested source snapshot identity.
2. `inputs/aquareason_stage8_formal/frozen-v1/` and all four frozen artifacts.
3. `inputs/aquareason_stage8_formal/execution-preflight-v1/` and `execution-preflight-v2/`.
4. `inputs/aquareason_stage8_formal/runtime/formal-run1/`, `formal-run2/`, `formal-run3/`, and their zip copies.
5. `aquareason_stage8_formal_frozen_v1_bundle/`, especially `formal_hidden_gold.jsonl`.
6. `aquareason/stage8_formal_protocol.py`, `stage8_formal_runner.py`, `stage8_formal_cases.py`, and `run_stage8_final_statistics.py`.
7. Hash-bound Stage4–Stage6 protocol/evaluator/provider/controller files listed by the formal execution manifest.
8. `aquareason/stage5_knowledge_corpus_v1.json` and `stage5_retrieval.py`.
9. Stage8 formal design, freeze V2, execution-binding correction, primary metrics, final statistics, and closure reports.
10. Stage9 E3 script/report while manuscript V2 integration is pending.

These paths are bound by one or more of: hardcoded relative paths, runner defaults, test fixtures, manifests, SHA256 identities, report references, selected-run identities, evaluator contracts, or reproducibility provenance.

## 14. Cleanup Recommendation

```text
PHYSICAL_FILE_REORGANIZATION_NOW = NO
LOGICAL_INDEXING_NOW = YES
ARCHIVE_AFTER_SUBMISSION = YES
```

Safe current cleanup is logical: add a future role index; document ignored `inputs/` as required local reproducibility assets; exclude the top-level frozen bundle from broad staging; leave caches ignored; and defer physical archival until after submission and a path-impact review.

No cleanup action was performed in this audit.

## 15. Git Checkpoint Recommendation

```text
GIT_CHECKPOINT_NOW = YES
GIT_CHECKPOINT_RECOMMENDED_BEFORE_E2 = YES
```

Reason: all material Stage9 paper/diagnostic artifacts are untracked. Beginning E2 would add provider/config/runtime state on top of an unversioned manuscript and diagnostic baseline, weakening rollback and provenance.

### SAFE_STAGE9_CHECKPOINT_CANDIDATES

1. `results_v3/aquareason/aquareason_stage9_paper_outline_and_claim_evidence_map_v1.md`
2. `results_v3/aquareason/aquareason_stage9_current_literature_and_novelty_collision_audit_v1.md`
3. `results_v3/aquareason/aquareason_stage9c_methods_dataset_benchmark_experimental_setup_draft_v1.md`
4. `results_v3/aquareason/aquareason_stage9d_full_manuscript_draft_v1.md`
5. `results_v3/aquareason/aquareason_stage9e_paper_to_experiment_gap_audit_v1.md`
6. `results_v3/aquareason/aquareason_stage9e_e3_b4_state_error_attribution_diagnostic_v1.md`
7. `aquareason/run_stage9e_e3_state_error_attribution.py`
8. `results_v3/aquareason/aquareason_current_project_state_structure_and_next_task_audit_v1.md`

`RIGHTS_SENSITIVE_FILES_FOUND_IN_CANDIDATES = NO`.

The E3 script references local hidden-gold/runtime paths but does not embed their payloads, call a provider, or write outputs. The reports contain bounded aggregate results and provenance identities, not raw FWI files, raw provider-response files, `.env`, API keys, or the frozen benchmark files themselves.

Explicit checkpoint exclusions are `.env`/credentials, raw FWI material, all Stage4–Stage8 runtime and provider responses, both Stage8 frozen-data locations, hidden gold, public-case payloads, zip archives, and other rights-sensitive or large local assets.

This audit did not execute `git add`, `git commit`, `git tag`, or `git push`.

## 16. E2 Readiness

```text
E2_STATIC_PREPARATION_READY = YES
E2_API_EXECUTION_READY = NO
```

`E2_STATIC_PREPARATION_READY = YES` means the frozen case set, B3/B4 protocol, controller, evaluator, primary identities, and 128-round scope are sufficient to begin E2-A/E2-B. It does not mean the compatibility preflight has already passed.

Required prerequisites before API execution:

1. Create the recommended safe Stage9 checkpoint or explicitly record why it is deferred.
2. Select exactly one secondary provider/model before seeing results; freeze provider, model ID/version, endpoint identity, and date.
3. Confirm structured JSON response compatibility and the same two-round B3/B4 tool workflow.
4. Confirm whether the provider can match temperature, token limit, streaming, and reasoning-mode constraints; document unavoidable differences.
5. Perform no-API/static construction of both B3 and B4 payloads and verify identical case/tool/retrieval/evidence surfaces.
6. Prove hidden gold and evaluator-only fields are absent from every provider-visible payload.
7. Reuse frozen prompt/schema/controller/evaluator/corpus/case hashes; do not tune after results.
8. If an adapter is unavoidable, isolate and version the minimal provider adapter without modifying method semantics.
9. Freeze a dedicated E2 manifest containing 32 cases, B3/B4 only, two rounds per case, total 128 rounds, output location, retry/transport-failure rules, and stop conditions.
10. Keep E2 outputs in a separate secondary runtime/result namespace; never overwrite Stage8 runs or statistics.
11. Confirm local credentials, endpoint access, budget, and rate constraints without storing or reporting secrets.
12. Predefine result interpretation: favorable direction means secondary robustness; disappearance/reversal means model dependence; neither outcome changes Stage8 H3.

Until items 2–11 are satisfied and the user explicitly authorizes local API execution, E2-D remains closed.

## 17. Current Mainline

```text
Stage8 primary frozen
↓ Full manuscript V1 complete
↓ E3 mechanism diagnostic complete
↓ Current project reconciliation complete
↓ Safe Stage9 local Git checkpoint recommended
↓ E2 secondary-model B3/B4 robustness
↓ Manuscript V2 plus figures/references/availability/rights
↓ Submission closure
```

## 18. Final Gate

```text
PROJECT_STATE_RECONCILED = YES
FILE_STRUCTURE_SAFE_TO_CONTINUE = YES
PHYSICAL_REORGANIZATION_REQUIRED_BEFORE_E2 = NO
STAGE9_GIT_CHECKPOINT_RECOMMENDED_BEFORE_E2 = YES
E2_STATIC_PREPARATION_READY = YES
E2_API_EXECUTION_READY = NO

STAGE8_STATUS = CLOSED_PRIMARY_FROZEN
FULL_MANUSCRIPT_V1 = COMPLETE
E3_STATUS = COMPLETE_POST_HOC_SECONDARY_DIAGNOSTIC
NEXT_RESEARCH_TASK = E2_SECONDARY_MODEL_B3_B4_CROSS_MODEL_ROBUSTNESS
PROJECT_STRUCTURE_STATUS = STRUCTURALLY_SOUND_BUT_ARCHIVE_HEAVY

EXPERIMENT_RUN = NO
API_CALLS = 0
CODE_MODIFIED = NO
FILES_MOVED = 0
FILES_DELETED = 0
GIT_ADD_EXECUTED = NO
GIT_COMMIT_EXECUTED = NO
GIT_TAG_EXECUTED = NO
GIT_PUSH_EXECUTED = NO

FINAL_STATUS = READY_FOR_GPT_CURRENT_PROJECT_RECONCILIATION_REVIEW
```
