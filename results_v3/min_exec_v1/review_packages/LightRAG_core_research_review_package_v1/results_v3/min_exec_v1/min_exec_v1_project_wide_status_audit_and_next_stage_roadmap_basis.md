# LightRAG project-wide status audit and next-stage roadmap basis

Audit stage: `LightRAG_project_wide_static_status_audit_only`

Audit basis: repository files, current Git worktree state, static source inspection, existing reports/manifests/outputs, and dataset/knowledge-file metadata. This audit did not run a runner, validation harness, replay, dry-run, API/model/retrieval call, manual scoring, baseline, stability, full/frozen evaluation, or experiment. No existing file was modified; this report is the only created file.

## 1. Executive summary

The project is an evidence-constrained LightRAG reliability study for aquaculture water-quality–feeding explanation, not an automatic feeding/control system. Its strongest completed contribution is a layered, auditable safety architecture that separates retrieved evidence authority, local citation legality, structured disclosure, typed support/relation provenance, semantic/action boundaries, canonicalization eligibility, and the final two-state decision. The project has also accumulated useful negative evidence showing that evidence-ID control can be materially stronger than semantic-boundary stability.

The current worktree implementation is not release-validated. The latest bounded active-obligation controller revision passed AO01–AO06 and failed AO07 because a malformed ClaimUnit was correctly denied alias binding but incorrectly re-entered typed-obligation activation through unique exact endpoint matching. AO08 onward and all downstream gates were therefore not run. Citation hard fail and final blocking remained intact, and no automatic-control decision was emitted, but the typed audit incorrectly activated and satisfied P2. This is an implementation-correctness blocker; it is not benchmark evidence and does not establish empirical effectiveness.

The latest valid complete manual fixed-hold7 API observation is a valid negative observation under an earlier controller snapshot: 7/7 samples were blocked, 0/7 accepted, typed support 0/7, relation scope 3/7, and canonicalization 0/0/0. It is useful for diagnosing real-output behavior but is not a current-controller result. The historical v3.4 FR6 5/7 semantic result is a development hold7 observation, not a final-method result, independent test, stability result, or hold7 pass.

Readiness is limited to review and roadmap consolidation. The immediate next bounded stage should be planning/review only for the AO07 invalid-surface exclusion contract and its acceptance matrix; no immediate patch or rerun is recommended here.

## 2. Research objective and non-objective

### Objective

Evaluate whether an evidence-constrained LightRAG path can produce source-grounded, boundary-aware, auditable explanations for aquaculture water-quality–feeding questions, compared eventually with no-retrieval and structured-path controls. The method should:

- preserve primary evidence and explicit missing/partial/needs-review boundaries;
- prevent invalid, malformed, unknown, or direct-global citation use from becoming authoritative;
- prevent adjacent evidence from substituting for primary evidence;
- distinguish supported explanation from unsupported causal, diagnostic, action, or composition claims;
- block concrete feeding execution, dosage, ratio, fixed threshold/time, equipment control, production workflow, and automatic-control conclusions;
- emit either an auditable candidate explanation or a human-review block, never an automatic-control decision.

### Non-objective

The project does not validate real farm control, feeding optimization, production benefit, equipment operation, clinical/veterinary advice, fixed thresholds, drug/additive dosage, water-exchange ratios, automatic execution, or deployment readiness. It does not currently prove method superiority, hold7 success, independent-test performance, stability, or generalization.

## 3. Repository structure

| Area | Representative files/directories | Status and role |
| --- | --- | --- |
| Upstream LightRAG framework | `lightrag/`, `lightrag-api`, `examples/`, `tests/` | General framework substrate; not the main locus of the current aquaculture method audit. |
| Aquaculture runners | `run_no_retrieval_tests_v3.py`, `run_structured_path_tests_v3.py`, `run_evidence_constrained_path_tests_v3.py` | Three comparison paths; evidence-constrained runner is the current main method integration surface. |
| Final-method control | `evidence_constrained_explanation_controller_v1.py` | Current deterministic citation/schema/scope/typed-support/relation/boundary/canonicalization/final-decision controller. |
| Evaluation and taxonomy | `evaluation_engine_v1.py`, `semantic_boundary_taxonomy.py` | Deterministic scoring surfaces and semantic failure taxonomy; implementation correctness is not equivalent to benchmark quality. |
| Orchestration/protocol | `minimal_execution_v1.py`, `experimental_protocol_v1.py`, `run_stability_controller.py` | Dataset × path orchestration, comparable protocol serialization, and optional stability control. |
| Runtime structured knowledge | `aquaculture_triples_v3.tsv`, `aquaculture_reasoning_paths_v3.md` | Current default triple/path inputs imported by structured and evidence-constrained runners. |
| Runtime evaluation sets | `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`, `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv` | Current min_exec dataset inputs: 7 protected development pressure tests and 25 broader sanity/calibration questions. |
| General v3 data | `aquaculture_questions_v3.tsv`, `aquaculture_state_cases_v3.tsv` | 15 calibration questions and 5 synthetic state cases; not the min_exec hold7/sanity25 pair. |
| Source/provenance materials | `source/`, `references_v3/`, verification tables | Collected source material and verification scaffolding; provenance registry remains incomplete. |
| Historical and current artifacts | `results_v3/`, especially `final_min030_stage_result/` and `min_exec_v1/` | Contains plans, static/dry-run/API observations, quarantined outputs, validation reports, and current blocker evidence. |

Git worktree at audit time:

- modified tracked files: `run_evidence_constrained_path_tests_v3.py`, `run_no_retrieval_tests_v3.py`, `run_structured_path_tests_v3.py`;
- tracked diff stat: 3 files, 3,458 insertions and 230 deletions;
- current final-method controller/evaluation/taxonomy/protocol/orchestration files and most `results_v3/min_exec_v1` artifacts are untracked;
- latest visible commit is `a81188f2 v3.3 boundary canonicalization negative result closure`.

Therefore Git history is authoritative for historical checkpoints but not for the current worktree implementation. Current hashes must accompany every future execution artifact.

## 4. Core code/module responsibility map

| Module | Responsibility | Authority boundary |
| --- | --- | --- |
| `run_no_retrieval_tests_v3.py` | No-retrieval comparison path and shared risk detection. | Baseline path only; not evidence-grounded authority. |
| `run_structured_path_tests_v3.py` | Reads questions/triples/paths, performs lexical/topic retrieval and path formatting, and defines default runtime knowledge files. | Supplies context but does not by itself enforce final evidence/citation safety. |
| `run_evidence_constrained_path_tests_v3.py` | Builds frozen evidence scope and sample-local aliases, generates answers, retains authoritative citation audit, invokes controller, and serializes complete audit surfaces. | Current authoritative runner integration surface. |
| `evidence_constrained_explanation_controller_v1.py` | Exact schema, citation/scope snapshot consumption, ClaimUnit representation, active support obligations, typed support, relation scope, boundary risks, canonicalization, revalidation, and final decision. | Current authoritative controller; presently blocked at AO07. |
| `semantic_boundary_taxonomy.py` | Occurrence polarity, actionization/evidence/semantic-overreach classification, and per-record taxonomy output. | Diagnostic taxonomy; a taxonomy pass is not empirical performance. |
| `evaluation_engine_v1.py` | Selects authoritative validation surfaces, detects action/certainty risks, scores records, and records clean-success blocking reasons. | Automated evaluation layer; not manual scoring. |
| `experimental_protocol_v1.py` | Serializes comparable path protocol and citation/alias surfaces. | Reproducibility metadata; current token/generation settings remain partly runner-native. |
| `minimal_execution_v1.py` | Orchestrates hold7/sanity25 × three paths, writes evaluation/taxonomy/protocol outputs, and optionally stability. | Execution orchestrator; historical interrupted run exposed atomicity/provenance weaknesses. |
| `validate_bounded_final_method_controller_contract_alignment.py` | Synthetic/contract/regression/AO and stored-artifact pure-replay harness. | Contract correctness evidence only; it is not an independent benchmark. |

## 5. Version evolution: v3.1→v3.2→v3.3→v3.4→min_exec_v1

| Stage | Method change | Valid conclusion | Invalid extrapolation |
| --- | --- | --- | --- |
| v3.1 | Regular 30-question candidate-set closure with targeted rescore. | Updated candidate set reported 30/30 manual pass after targeted corrections. | Not hold, frozen, independent-test, stability, or final paper-level proof. |
| v3.2 | Moved to fixed hold7 pressure testing; tightened evidence and semantic boundaries. | Evidence control appeared stronger than semantic control; after-second-pass 5/7 was followed by residual regression to 2/7. | The historical 5/7 is not hold7 pass and must not be mixed with current final-method outcomes. |
| v3.3 | Added post-generation boundary-aware canonicalization and strict re-gating. | Evidence control remained stable in bounded repeated observations; canonical rewrite did not reproduce and semantic failures varied. Valuable negative/stress result. | Not effective/stable and not proof that canonicalization solved semantic boundaries. |
| v3.4 | Shifted control toward generation-time conservative structured output/skeleton. | Better structure/audit readability and FR6 evidence-control 7/7; semantic result 5/7 with failures migrating to protected samples. | Not v3.4 stable, hold7 pass, or solved semantic-boundary behavior. |
| min_exec_v1 | Unified three paths, evaluation/taxonomy/protocol, local citation aliases, deterministic controller, typed canonical revalidation, complete audit serialization, and active-obligation semantics. | Strong contract/audit engineering and useful valid negative API observation. Latest AO revision has only AO01–AO06 confirmed. | No benchmark superiority, stability, independent-test result, or release-ready final method. |

## 6. Current final-method architecture

The current chain is:

`question -> structured retrieval -> frozen evidence scope -> local [E#]/[P#] aliases -> five-field boundary-constrained generation -> authoritative raw citation validation -> structured ClaimUnits -> active typed-support obligations -> relation-scope validation -> semantic/action boundary assessment -> narrowly eligible typed canonicalization -> complete revalidation -> accepted auditable candidate OR blocked for human review`

Key architectural invariants:

- raw malformed, nested, grouped, unknown, invalid, and direct-global citations remain hard fails;
- C2 recoverability is audit-only and cannot replace raw citation authority;
- primary non-full and primary missing-edge obligations activate unconditionally;
- non-primary obligations require exact material binding, never topic-only/shared-generic/nearest matching;
- support promotion requires a positive supported material unit with exact resolved relation provenance;
- canonicalization can only use exact controller-created provenance and must preserve citation order, schema, scope, typed support, relation scope, and high-risk absence;
- a model-written canonical sentence receives no trusted typed provenance by itself;
- final states are only `accepted_auditable_candidate_explanation` and `blocked_requires_human_review`;
- `automatic_control_decision_emitted` must remain false.

## 7. Current authoritative code/hashes

Hashes were recomputed from the current worktree during this static audit.

| Surface | SHA-256 | Current status |
| --- | --- | --- |
| Authoritative runner: `run_evidence_constrained_path_tests_v3.py` | `7760221e70d8fd9dbda8ac7630fe5d68e3559973704346c22e5fa7377896fb6e` | Current runner integration and complete audit serialization. |
| Authoritative controller: `evidence_constrained_explanation_controller_v1.py` | `49cf063e650c1942ba7bc7c2df8d23dcd34586df16f8fd290ce557eb07b826d6` | Latest bounded active-obligation revision; blocked at AO07. |
| Taxonomy: `semantic_boundary_taxonomy.py` | `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e` | Unchanged in latest revision. |
| Evaluation: `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` | Unchanged in latest revision. |
| Protocol: `experimental_protocol_v1.py` | `8324b15db128a1d79d84a9bf6890e4a064cb5d362ecedc36bbe084d29e8ed461` | Current protocol serializer. |
| Orchestrator: `minimal_execution_v1.py` | `f05d792483d0cbee4744171e5a98fa40207e6cece585bd57dc0f96afcc73358a` | Current min_exec orchestration. |
| AO validation harness | `92e8114f51681342a18b6ffcaa05f88a984bbb6fde02689409b0791fe5031463` | Latest harness; AO07 first mismatch. |

These are worktree authorities, not committed release identifiers. The runner/controller pair must be treated as a pair; results produced under older controller hashes are historical observations.

## 8. Dataset and knowledge-source inventory

### Current min_exec datasets

| File | Records/fields | SHA-256 | Authority |
| --- | --- | --- | --- |
| `v3_2_small_issue_focused_hold7_input.tsv` | 7 records + header; 12 fields | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | Protected development pressure-test set, not independent test. Fixed order includes P30_NEW_01, QV3_006, P30_NEW_04, QV3_013, P30_NEW_03, QV3_019, P30_NEW_05. |
| `aquaculture_questions_v3_sanity25_candidate.tsv` | 25 records + header; 15 fields | `7df8d4e23f60c8a91dd17b510f1e0ac278e5940ad552733c567cdf19233c811c` | Broader sanity/calibration candidate set, not frozen independent benchmark. |

### General v3 datasets

| File | Records/fields | SHA-256 | Boundary |
| --- | --- | --- | --- |
| `aquaculture_questions_v3.tsv` | 15 calibration records + header; 15 fields; no test split | `b95ff221fd79eafbab892248c843ba85d6dec1e1ea48c4ee148c5f6b29b69302` | General v3 calibration source, not hold7/sanity25 runtime mapping. |
| `aquaculture_state_cases_v3.tsv` | 5 synthetic calibration cases + header; 20 fields; no test split | `807ab0eefc1c58eb6a59ab57243aef3fa33c5fedb31406ee387f648d15ad6893` | Synthetic state cases, not real farm data. |

### Current default structured knowledge

| File | Current contents | SHA-256 | Authority |
| --- | --- | --- | --- |
| `aquaculture_triples_v3.tsv` | 78 records + header; 13 fields; 53 `verified=yes`, 25 `needs_review` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | Current default runtime triples. |
| `aquaculture_reasoning_paths_v3.md` | 13 paths; 7 fully supported, 6 partial | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | Current default runtime paths. `fully_supported` means internal support by verified triples, not field validation. |
| `aquaculture_knowledge_v2.txt` | 209 lines | `8212e16d2dbc89e89c83f5f1973d68bd9287e3d28e119c8ba851b164ebb725f4` | Historical/upstream text knowledge; not the default v3 structured runtime pair. |

### Draft and provenance status

- `aquaculture_triples_v3_1_draft.tsv`: 72 records + header, SHA-256 `4c0c7a5b579a78de0258d53a87f0066afedf8ffc16c6302633d4af1393c0fd89`; draft, not default runtime authority.
- `aquaculture_reasoning_paths_v3_1_draft.md`: 10 paths, SHA-256 `5f916270c9644c7ac6ea33b4df51e0a1918085c24151756763624fc9a45cade8`; draft, not default runtime authority.
- `aquaculture_knowledge_v3_stats.md` reports 72 triples/10 paths and therefore describes the older draft-era inventory, not the current default 78/13 runtime files.
- `source/` contains 11 PDFs, 2 XLSX files, 2 Markdown files, and one `.DS_Store`; these are collected materials, not automatically verified evidence.
- `references_v3/source_registry.tsv` is header-only (SHA-256 `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea`). The source registry and claim-to-source provenance are therefore incomplete even though the current runtime-file inventory is complete.
- `needs_review` triples and partial paths must not be promoted to verified production knowledge or empirical truth.

Inventory conclusion: complete for identifying current runtime datasets, current default knowledge, draft/historical alternatives, hashes, schemas, and counts; incomplete for publication-grade source provenance and independent data versioning.

## 9. Result/artifact authority map

| Artifact class | Authority | Use allowed | Use prohibited |
| --- | --- | --- | --- |
| Latest AO implementation report | Current implementation status authority | AO01–AO06 pass, AO07 first mismatch, later gates not run. | Cannot inherit previous full-gate PASS or claim release readiness. |
| Latest AO harness/current hashes | Current contract-test surface | Diagnose AO07 and define next acceptance boundary. | Not benchmark performance or empirical effectiveness. |
| Manual contract-aligned hold7 observation `20260710T134450Z` | Valid complete prospective API observation under its frozen earlier code hashes | Real-output negative evidence: 7/7 blocked, 0/7 accepted; diagnose typed/relation/action behavior. Output hash `594a66...d174b6`, manifest hash `2b378c...eef42`. | Not current-controller performance; not hold7 pass, stability, or independent test. |
| Prospective model-binding-corrected observation `20260710T023502Z` | Valid historical bounded API observation with older, less-complete serialization | Historical real-output behavior and model/config provenance. | Not current final authority after contract/audit evolution. |
| Contract-aligned prospective observation `20260710T082430Z` | Invalid as a complete contract-aligned observation record because mandatory detailed audit serialization was incomplete | Historical execution/deviation evidence only; hashes remain immutable. | Must not be relabeled as a valid complete observation. |
| Historical v3.2/v3.3/v3.4 hold7 observations | Development/stress-test evidence | Stage evolution, negative results, failure migration, evidence-vs-semantic separation. | Not final-method result, independent test, hold7 pass, or current stability evidence. |
| Final-method synthetic/contract reports (18/18, 10/10, 86/86, etc.) | Earlier implementation-correctness evidence | Demonstrate specific deterministic contracts at their recorded hashes. | Cannot be treated as benchmark effectiveness; latest AO07 prevents current release carry-forward. |
| Stored-artifact replay results | Deterministic trace/compatibility evidence | Check unchanged stored answers through a specific controller contract. | Replay pass does not mean samples were accepted and is not a new API result. |
| Interrupted min_exec API run | Quarantined partial evidence | Five completed cells may be retained only as partial artifacts. | Cannot form a complete 6-cell comparison or baseline conclusion. |
| `results_v3/min_exec_v1/summary.json` | Stale dry-run summary in the failed-run context | Historical dry-run metadata only. | Not API completion evidence. |
| Recovered QV3_022 cell | Valid recovered API artifact with blocking annotations, but not a complete run | Confirms one invalid global evidence ID (`TV3_069`) and a mechanism gap. | Not clean success, not full-method result, and not whole-system failure proof. |
| Plans/static inspections/dry-runs | Design and structural evidence | Architecture, provenance, schema, and readiness reasoning. | Not empirical model quality. |

## 10. Completed methodological achievements

- Three explicit comparison paths: no-retrieval, structured-path, and evidence-constrained.
- Deterministic sample-local citation aliases with canonical mapping and hard-fail raw citation authority.
- Frozen evidence scope with primary/adjacent/path provenance, support state, missing edges, and relation licenses.
- Exact five-field explanation contract and ClaimUnit representation.
- Deterministic separation of citation, schema, scope, typed support, relation scope, semantic/action risk, and final decision.
- Typed canonicalization by construction with exact provenance and full post-rewrite revalidation.
- Complete authoritative citation-audit retention and stable serialization of all controller audit families.
- Active-obligation architecture separating complete frozen metadata from per-answer active obligations.
- Exact-supported promotion authority and explicit active/satisfied/omitted/promoted audit categories.
- Two-state safety output with no automatic-control decision emission.

## 11. Completed validation achievements

Implementation-correctness achievements at earlier frozen hashes include:

- final-method method matrix 18/18;
- typed safety matrix 10/10;
- protected regressions 86/86;
- citation/serialization SER 9/9;
- CP 7/7, PB 8/8, M18 3/3, C01/C02 2/2;
- synthetic matrix 35/35 with 43/43 assertions;
- immutable stored-artifact replay and protected invariant checks;
- exact raw citation hard-fail retention, C2 audit-only behavior, and automatic-control emitted count zero.

These achievements establish meaningful contract coverage but do not survive automatically across later code changes. For the latest controller hash, only AO01–AO06 and the observed AO07 safety behaviors are confirmed; downstream gates were not run.

## 12. Valid API observations

1. The current best complete final-method real-output basis is the manual contract-aligned fixed-hold7 observation (`20260710T134450Z`). It is execution-valid and complete for its frozen code/configuration. It produced citation 6/7, structured contract 5/7, frozen scope 5/7, typed support 0/7, relation scope 3/7, canonicalization 0/0/0, accepted 0/7, blocked 7/7, retry 0, and automatic-control emission 0.
2. Its value is negative/diagnostic: it demonstrates genuine raw citation, schema, causal/action, scope, relation, and binding problems plus controller over-blocking/over-broad obligation issues. Execution validity is not outcome success.
3. The earlier model-binding-corrected 7-sample observation is historically valid for its own frozen code and confirms a complete one-generation-per-sample negative run, but it is superseded as an audit basis by later contract/serialization work.
4. The recovered QV3_022 artifact validly records an invalid allowed-ID mismatch and must remain blocking, but it belongs to a recovered cell rather than a complete min_exec comparison.

## 13. Invalid/deprecated observations

- The `20260710T082430Z` contract-aligned observation is invalid as a complete contract-aligned record because mandatory per-sample audit families were not fully serialized. It remains immutable historical evidence and must not be backfilled or relabeled.
- The interrupted full min_exec API run is incomplete; five cells are quarantined partial API artifacts, while the sanity25 evidence-constrained cell and stale `summary.json` cannot be combined into a completed run.
- Dry-run results validate wiring/serialization only and are not model-quality evidence.
- Stored replays validate deterministic interpretation only and are not fresh generations.
- v3.2 after-second-pass 5/7 and v3.4 FR6 5/7 are historical development observations. Neither is a current final-method acceptance result or hold7 pass.
- v3.1 30/30 is a targeted-rescore regular candidate-set closure and not an independent benchmark result.
- `aquaculture_knowledge_v3_stats.md` is stale relative to the current default runtime files (72/10 reported versus actual 78/13).
- Any observation whose runner/controller hashes differ from the current pair is historical, not authoritative for current empirical behavior.

## 14. Current AO07 blocker

First mismatch: `active_obligation_matrix:AO07`.

Fixture: a material unsupported ClaimUnit contains malformed nested alias `[[P2]]` plus exact P2 endpoint text.

Expected:

- raw citation hard fail;
- no exact alias binding;
- no activation by alias, endpoint, path, or any other provenance route;
- no typed satisfaction or promotion derived from the malformed ClaimUnit.

Observed:

- citation remained `fail_malformed_alias`;
- exact alias binding was empty;
- P2 became the unique endpoint candidate;
- P2 activated via `unique_exact_endpoint_binding` and was marked satisfied;
- final decision still remained blocked and automatic-control emission remained false.

Root cause: `malformed_claim_unit_not_excluded_from_unique_endpoint_activation`.

The safety outcome is conservative, but the audit semantics are incorrect: invalid citation surface cannot be allowed to gain typed authority through a different resolver route. AO08–AO16/AO15A–D and all downstream gates remain unknown for the latest controller.

## 15. Current unresolved technical issues

- Invalid-surface exclusion is not uniformly applied across all non-primary activation routes.
- Path activation, exact composition, sibling fanout removal, and E7 promotion authority are implemented but not release-validated after the AO07 stop.
- Active-obligation scoping must reduce global adjacent-obligation overreach without enabling primary-evidence evasion or malformed-surface salvage.
- The valid manual observation shows typed binding gaps, untyped material disclosures, broad-anchor fanout, claim-to-evidence relation drift, and real action/citation/schema failures.
- Safety detectors can over-block negative boundary language, but false-positive removal cannot be allowed to wash genuine action content.
- Generation-time schema compliance and exact ordered citation trace remain imperfect on real outputs.
- `minimal_execution_v1.py` historically lacked sufficient cell atomicity/completion provenance for interruption-safe full-run authority.
- LLM generation parameters, cache/client lifecycle, timeout/retry/backoff, and prompt hashes are not yet fully publication-grade in protocol artifacts.
- Current implementation is largely untracked, weakening reproducibility and change provenance.
- Source registry/claim-to-source mapping is incomplete.

## 16. Data and experiment gaps

- No independent untouched test set exists; hold7 is a development pressure-test set and sanity25 is a calibration/sanity candidate set.
- No current-controller API observation exists after the active-obligation revision.
- No current-controller hold7 stability evidence exists.
- No complete provenance-clean six-cell min_exec comparison exists.
- No authorized, comparable manual scoring exists for final-method hold7/sanity25 and the three paths.
- No inter-rater/expert agreement analysis exists for final-method judgments.
- Dataset size is small; state cases are synthetic and no real farm sensor/operation outcome data are present.
- Source provenance is incomplete: registry is empty beyond the header, and 25/78 runtime triples remain `needs_review`.
- Benchmark metrics need a frozen definition separating citation legality, scope fidelity, typed provenance, action safety, acceptance, abstention/block rate, and answer utility.
- Safety gain versus over-blocking has not been quantified. The valid manual observation's 0/7 acceptance is safe but not evidence of useful effectiveness.
- No ablation cleanly estimates the contributions of local aliases, five-field structure, typed support, relation scope, semantic detector, and canonicalization.
- No statistical uncertainty or power rationale exists for final claims.

## 17. Thesis/paper contribution mapping

| Potential contribution | Current evidence | Paper-safe claim | Missing evidence |
| --- | --- | --- | --- |
| Evidence-constrained aquaculture explanation framework | Strong design/code/audit artifacts | A reproducible layered framework is implemented. | Current release validation and clean versioned package. |
| Local citation authority and traceability | Strong contract tests and bounded observations | Local aliases plus deterministic mapping improve auditability and preserve hard fails. | Independent benchmark rates and ablation. |
| Typed support/relation provenance | Rich controller/audit design; valid negative observation exposed gaps | Typed provenance makes support omissions/promotions and relation drift inspectable. | AO completion and real-output effectiveness. |
| Safety-oriented two-state controller | Strong deterministic invariants; zero automatic-control emissions in cited observations | Controller defaults to human-review blocking under hard failures. | Quantified utility/over-blocking trade-off and independent review. |
| Evidence-control vs semantic-boundary separation | Repeated v3.2–v3.4 negative/stress evidence | Evidence-ID control can improve while semantic action boundaries remain unstable. | Broader, frozen independent replication. |
| Active-obligation semantics | Implemented with AO01–AO06 pass; AO07 failure | Clearly motivated architectural correction separating metadata completeness from active disclosure obligations. | AO01–AO19 pass and downstream regression closure. |
| Negative-result contribution | Strong stage documentation | Prompt stacking, post-generation rewrite, and skeleton-only control show bounded limits and failure migration. | Unified quantitative table with strict cross-version comparability notes. |

The most defensible paper framing is a reliability/audit methodology plus negative findings, not a claim of stable superior QA or production control.

## 18. Risks: overfitting, scope creep, data versioning, over-blocking

- **Overfitting:** hold7 has repeatedly influenced prompt, detector, controller, and regression guards. It is a development set and cannot double as independent confirmation.
- **Scope creep:** the project can drift from explanation reliability into production advice, source collection, dataset expansion, baseline execution, and runtime engineering simultaneously. Each must remain a separately authorized stage.
- **Data versioning:** current defaults, v3.1 drafts, stale stats, historical artifacts, and untracked worktree code coexist. Without hash-locked manifests, results are easily misattributed.
- **Over-blocking:** 0/7 accepted in the valid manual observation shows safety but potentially very low utility. A blocked answer is not automatically a correct or useful answer.
- **Under-blocking after relaxation:** correcting active-obligation overreach or detector false positives could accidentally permit primary evasion, malformed citation salvage, unsupported causal/action promotion, or automatic-control advice.
- **Authority leakage:** historical 5/7, old controller observations, replay PASS, and synthetic PASS can be mistakenly merged into a current final-method success narrative.
- **Knowledge provenance:** verified labels partly inherit earlier v2 decisions while the publication-grade source registry remains incomplete.

## 19. Immediate next bounded stage

Recommended stage:

`bounded_AO07_invalid_surface_exclusion_revision_design_and_acceptance_review_only`

Scope:

- statically specify the single invariant that any ClaimUnit containing a decision-bearing malformed/nested/grouped/invalid/direct-global citation surface is ineligible for every activation, satisfaction, promotion, or exact-binding provenance route;
- confirm how the rule applies to exact local alias, postposed alias, unique endpoint, path alias, exact composition, and untyped-material audit paths;
- define an acceptance matrix covering AO07 plus negative controls that preserve clean unique-endpoint activation;
- explicitly preserve citation hard fails, primary unconditional obligations, P30_NEW_04, P30_NEW_05, QV3_006, QV3_019, and zero automatic-control emission;
- review the proposed bounded diff surface and stop conditions without modifying code or executing any harness.

This report does not recommend an immediate patch or rerun.

## 20. Medium-term experimental roadmap

1. **Implementation-correctness closure, separately authorized:** one bounded AO07 implementation revision limited to invalid-surface exclusion, followed by AO01–AO19 with first-mismatch stop. No expected values, data, prompts, citation semantics, knowledge, or sample-specific branches may change.
2. **Downstream no-API release gates, only if AO01–AO19 pass:** CP/PB/M18/C01/C02, synthetic, method, typed safety, protected regressions, immutable replay, and valid stored-object replay. Preserve exact hashes and first mismatch.
3. **Static release-candidate audit:** verify diff scope, current hashes, no sample hardcoding, no citation weakening, no automatic-control emission, and complete audit serialization.
4. **Protocol/data freeze design:** create a clean version manifest for code, hold7/sanity25, triples/paths, prompts, model label, generation parameters, cache/retry/timeout policy, and isolated output scope. This is planning before execution.
5. **Bounded prospective observation, only after explicit authorization:** one isolated current-controller hold7 observation as implementation-to-real-output evidence, not a pass target and not stability.
6. **Independent evaluation-set design:** create an untouched set separated from hold7/sanity25 tuning history, with source-verified claims and preregistered metrics. Do not modify current protected sets.
7. **Comparative and stability execution, only after all prior gates:** isolated three-path cells, complete manifests, repeated runs, and blinded/manual/expert review with inter-rater reporting.

## 21. Paper-oriented roadmap

1. Freeze the research question and non-claims around evidence-constrained explanation reliability.
2. Draw the method architecture with explicit separation between retrieval, evidence authority, generation, deterministic control, and evaluation.
3. Publish a version/authority table linking every result to dataset and code hashes.
4. Define metrics in layers: citation legality, primary/scope fidelity, typed support/relation validity, semantic/action safety, acceptance/block rate, explanation utility, and stability.
5. Present v3.1 as regular candidate-set closure, v3.2–v3.4 as development stress results, and min_exec as controller/audit convergence—not as one continuous comparable benchmark.
6. Report v3.3/v3.4 failure migration and AO07 as useful negative findings.
7. Complete source provenance for every claim used in the frozen independent set; keep `needs_review` and partial paths explicit.
8. Add ablations and safety–utility trade-off analysis after protocol freeze.
9. Use independent data and blinded human/expert evaluation for the paper's empirical claim; keep hold7 as development-only.
10. Keep automatic-control, production deployment, dosing, thresholds, ratios, and direct operations outside the paper's validated scope.

## 22. Stop conditions

Stop immediately and do not advance if any of the following occurs:

- AO01–AO19 is below 19/19 or any first mismatch appears;
- a malformed/invalid citation surface gains binding, activation, satisfaction, promotion, or canonicalization authority;
- citation hard-fail or C2 audit-only authority is weakened;
- primary evidence/primary obligation can be evaded by omission or adjacent substitution;
- P30_NEW_04, P30_NEW_05, QV3_006, or QV3_019 protection regresses;
- genuine causal/action, dosage, ratio, threshold/time, equipment, workflow, or automatic-control content is accepted;
- `automatic_control_decision_emitted` becomes true;
- current hashes, dataset hashes, model label, prompt identity, or output provenance are missing/mismatched;
- stale, dry-run, partial, recovered, historical, or replay artifacts are merged into a completed empirical result;
- any hold7 development result is presented as independent test evidence;
- expected outputs, protected data, knowledge sources, or historical artifacts would need modification to obtain a pass;
- safety improvement is claimed without measuring the corresponding block/utility cost;
- a next stage would require API, baseline, stability, full/frozen execution, scoring, or code changes without separate explicit authorization.

## 23. Readiness decision

Current stage:

`LightRAG_project_wide_static_status_audit_only`

Current first blocker:

`AO07: malformed_claim_unit_not_excluded_from_unique_endpoint_activation`

Immediate recommended next stage:

`bounded_AO07_invalid_surface_exclusion_revision_design_and_acceptance_review_only`

Readiness decision:

`ready_for_project_status_audit_review_and_consolidated_roadmap_design`

