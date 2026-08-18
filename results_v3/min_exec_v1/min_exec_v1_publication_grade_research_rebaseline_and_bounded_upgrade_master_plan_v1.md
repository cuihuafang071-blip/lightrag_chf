# LightRAG publication-grade research rebaseline and bounded-upgrade master plan v1

## 0. Material passport, scope, and evidence basis

- Current and only stage: `LightRAG_publication_grade_research_rebaseline_and_bounded_upgrade_master_plan_only`
- Project root: `/Users/cuihuafang/projects/LightRAG`
- Reporting date/timezone: 2026-07-25, `Asia/Singapore`
- Origin workflow: `academic-research-suite / experiment-agent / plan`
- Verification status: `STATIC_PLAN_ONLY_NOT_EXECUTION_VERIFIED`
- Output identity: this report is the only file created by this stage.
- Reviewed package ZIP raw SHA-256: `fb93554e4b2f2ab2d0708ba874470d918fd5c8614c8633db9bff40b0e8906a46` (matched locally before review).
- Reviewed package manifest raw SHA-256: `5698f3bbd52a6998a3c71f0f0605ad1da1557c879783ac3ad904262cf1d3d803` (matched locally before review).
- Evidence basis: the 31 byte-identified files in `LightRAG_core_research_review_package_v1`, its manifest/README, and the authoritative status and publication-planning content contained in that package.
- Method: bounded static text/code/data review only. No project module was imported or run; no API, test, dry-run, experiment, network, Git, manual scoring, source PDF/XLSX reading, cache reading, data construction, or research-file modification occurred.

All corpus sizes, source counts, question counts, repeat counts, annotation counts, model counts, task-round estimates, and similar quantities below are **research-design suggestions**, not journal requirements, acceptance thresholds, or claims that any venue can be reached by meeting a numeric target.

## 1. Authoritative state, master decision, and non-claims

### 1.1 Current authoritative state

The effective infrastructure boundary remains:

`P0_INFRASTRUCTURE_SUBSTAGE_CLOSED_WITH_RESIDUAL_LIMITATIONS_NO_EXECUTION_AUTHORIZED`

Its precise meaning is preserved:

- P0 is administratively and evidentially closed, but did not pass.
- Historical P0, corrected v1, and corrected v2 are non-executable predecessor evidence.
- Corrected v3 was not created and is not authorized.
- P1–P4 were not run and produced no reusable capability result.
- P0 is not reopened by this plan and is not a dependency to be repaired before publication-oriented research work.
- If formal research is later authorized, it must use a new, narrow, paper-oriented run-trust design; it must not reuse a P0 executor or inherit P0 authority.

The current positive authority is limited to inventory, review-package identity, static architecture findings, planning records, and the failure/NOT_RUN boundary. There is no current authoritative empirical result showing that the evidence-constrained method is superior, stable, safe in deployment, or ready for publication.

### 1.2 Static facts that govern the rebaseline

1. `run_evidence_constrained_path_tests_v3.py` is 7,763 lines and contains fixed hold7 sample IDs, question-specific gate logic, multiple skeleton/canonicalization generations, v3.1 promptfix variants, v3.2–v3.4 branches, retry/audit history, and sample-specific protections. It is a development-history aggregate, not a freeze candidate.
2. `run_structured_path_tests_v3.py` contains a clean lexical branch, but also retains topic hints, topic reranking, verification fields, support fields, and path metadata. Only the explicitly clean lexical logic is a valid seed for B3.
3. `run_no_retrieval_tests_v3.py` and the ordinary structured path call the cache-capable upstream completion wrapper without a common explicit generation specification, while the evidence path also contains a separate fixed RC1 no-cache/no-retry protocol. Generation, retry, cache, prompt, and failure semantics are therefore not comparable as found.
4. `evaluation_engine_v1.py` assigns different evidence-score semantics by path and consumes method-side risk/citation/decision fields. `semantic_boundary_taxonomy.py` overlaps with method-side detectors. These cannot be the sole independent evaluator of the same method they help define.
5. The current data contain 78 triples (53 `verified=yes`, 25 `needs_review`), 13 paths (7 internally `fully_supported=yes`, 6 partial), 15 calibration questions, and 5 synthetic calibration state cases. All formal-question `required_triple_ids` and `required_path_ids` are `TBD`.
6. `references_v3/source_registry.tsv` contains only a header. `knowledge_source_verification_table.tsv` has 30 development rows (10 partial, 20 pending), but its K/T mapping is not a completed KV3/TV3 source bridge.
7. hold7, sanity25, frozen30, existing calibration questions, promptfix subsets, retry subsets, and historical outputs are development-exposed and cannot become an independent test by renaming or refreezing.
8. Existing human annotation and stability utilities do not implement two-person blinded annotation, adjudication, agreement, failure-aware completion accounting, or publication-grade repeated-run provenance.

### 1.3 Master decision

**Do not rebuild the project.** Preserve the upstream LightRAG framework, data structures, and carefully selected method primitives. Create a new, compact formal-research module layer beside the historical runners. The historical runners remain immutable development evidence and logic sources; they are not imported by, patched into, or extended as the final method.

The bounded upgrade therefore has three coordinated tracks:

1. **formal method rebaseline** — common contracts, five fair primary paths, compact evidence controller, and no sample branches;
2. **provenance/data rebuild** — source registry, source-claim-triple-path bridge, isolated data splits, claim-level gold, and independent detector validation;
3. **research execution/evaluation redesign** — one generation adapter, independent evaluation, safe-utility analysis, and a small paper-specific run ledger.

### 1.4 Non-claims

This plan does not claim that:

- any old runner, controller, detector, evaluator, triple, path, question, source, or result is formally validated;
- P0 passed or any execution is authorized;
- the project currently has a valid Original LightRAG baseline, independent test set, claim-level gold, source-complete KB, or formal result;
- the proposed architecture is implemented, frozen, tested, or statistically powered;
- suggested asset scales are venue requirements;
- completion of Plan A or Plan B guarantees acceptance by a Chinese core, CSCD, Q2, or Q3 journal;
- the method is suitable for automatic feeding, dosing, water exchange, equipment actuation, or production control.

## 2. Disposition of all 31 reviewed files

Disposition terms are applied to the file as found. `REFACTOR_FOR_FORMAL_METHOD` means selective extraction into new compact modules after separate authorization; it does not mean continued in-place edits to a historical runner.

| # | Relative path | Disposition | Formal-use decision |
|---:|---|---|---|
| 1 | `results_v3/min_exec_v1/min_exec_v1_publication_upgrade_project_readonly_inventory_and_asset_map_v1.md` | `KEEP_AS_FOUNDATION` | Governs asset facts, contamination boundaries, and the no-rebuild conclusion; not performance evidence. |
| 2 | `results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_infrastructure_substage_closure_with_residual_limitations_and_publication_upgrade_transition_decision_v1.md` | `KEEP_AS_FOUNDATION` | Governs the closed/failed P0 boundary and prohibition on inherited execution authority. |
| 3 | `results_v3/min_exec_v1/min_exec_v1_project_latest_authoritative_state_reconciliation_and_next_stage_gate_decision_v1.md` | `HISTORICAL_ONLY` | Useful state lineage, but its next-step recommendation predates the later P0 closure and is superseded. |
| 4 | `results_v3/min_exec_v1/min_exec_v1_project_wide_status_audit_and_next_stage_roadmap_basis.md` | `HISTORICAL_ONLY` | Preserves negative findings, AO07, and development history; not the new roadmap or formal result authority. |
| 5 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md` | `KEEP_AS_FOUNDATION` | Retain failure-aware completion and task-exposure concepts; its inherited scales remain design suggestions and its P0 framing is not reused. |
| 6 | `面向较好中文核心CSCD及国际Q2Q3应用期刊的优化方案.md` | `KEEP_AS_FOUNDATION` | Retain contribution framing, baseline/ablation/perturbation needs, safe-utility concern, and A–H concept as planning input only. |
| 7 | `results_v3/min_exec_v1/v3_2_experiment_definition_lock.md` | `KEEP_AS_FOUNDATION` | Retain visible-fields-only B0, clean lexical B3, and evaluation invariance principles; replace its three-path scope with the present five-path rebaseline. |
| 8 | `run_no_retrieval_tests_v3.py` | `REFACTOR_FOR_FORMAL_METHOD` | Extract visible-field whitelist and B0 input isolation; replace runner-owned prompt/generation/evaluation/output code. |
| 9 | `run_structured_path_tests_v3.py` | `REFACTOR_FOR_FORMAL_METHOD` | Extract deterministic parsing and clean character n-gram/TF-IDF retrieval; discard topic/question-ID priors and authority metadata from B3. |
| 10 | `run_evidence_constrained_path_tests_v3.py` | `REFACTOR_FOR_FORMAL_METHOD` | Treat as a logic quarry only. Extract generic alias, evidence-scope, citation, and serialization primitives; stop maintaining the 7,763-line runner as a formal path. |
| 11 | `evidence_constrained_explanation_controller_v1.py` | `REFACTOR_FOR_FORMAL_METHOD` | Retain typed claim/evidence concepts and fail-closed checks; rebuild a smaller three-state controller with one canonicalization policy and invalid-surface exclusion. |
| 12 | `evaluation_engine_v1.py` | `REPLACE_WITH_NEW_FORMAL_ASSET` | Existing path-dependent heuristics and method-signal reuse are not an independent cross-path evaluator. Preserve only as development reference. |
| 13 | `semantic_boundary_taxonomy.py` | `REPLACE_WITH_NEW_FORMAL_ASSET` | Preserve taxonomy vocabulary as candidate labels; create an independently gold-validated detector and keep it separate from primary evaluation. |
| 14 | `experimental_protocol_v1.py` | `REFACTOR_FOR_FORMAL_METHOD` | Retain protocol-field ideas and fixed RC metadata; replace runner-native token/prompt fields with one shared generation/run contract. |
| 15 | `minimal_execution_v1.py` | `DEVELOPMENT_ONLY` | hold7/sanity orchestration and historical cell semantics cannot become the formal runner or run authority. Stop formal maintenance. |
| 16 | `run_stability_controller.py` | `REPLACE_WITH_NEW_FORMAL_ASSET` | Text similarity alone, local seeding, and development-set imports are insufficient; replace with output/evidence/decision stability under the shared run ledger. |
| 17 | `human_annotation_tool.py` | `REPLACE_WITH_NEW_FORMAL_ASSET` | Single-template sampling lacks masking, two-rater identity separation, adjudication, agreement, and gold versioning. |
| 18 | `v3_2_definition_compliance_checker.py` | `DEVELOPMENT_ONLY` | May document past isolation checks, but it is coupled to the old files/log tree and is not the new formal conformance gate. |
| 19 | `aquaculture_triples_v3.tsv` | `REFACTOR_FOR_FORMAL_METHOD` | Reuse candidate concepts/IDs only after source-claim bridging and support-state re-adjudication; no current `verified=yes` row is automatically admitted. |
| 20 | `aquaculture_reasoning_paths_v3.md` | `REFACTOR_FOR_FORMAL_METHOD` | Reuse candidate path structures only after edge-level provenance and path support are recomputed from admitted claims. |
| 21 | `aquaculture_questions_v3.tsv` | `DEVELOPMENT_ONLY` | All 15 questions are calibration and required evidence is TBD; retain for schema/prompt development only. |
| 22 | `aquaculture_state_cases_v3.tsv` | `DEVELOPMENT_ONLY` | Five synthetic calibration cases may test formatting and boundary logic, not independent effectiveness or field validity. |
| 23 | `references_v3/source_registry.tsv` | `REPLACE_WITH_NEW_FORMAL_ASSET` | Header is a useful schema hint, but the formal registry requires populated identities, rights/version fields, locators, admission, and hash binding. |
| 24 | `knowledge_source_verification_table.tsv` | `DEVELOPMENT_ONLY` | Use as a candidate reconciliation worklist; partial/pending K/T rows and free-text references are not formal source admission or KV3/TV3 provenance. |
| 25 | `lightrag/lightrag.py` | `KEEP_AS_FOUNDATION` | Retain upstream storage/query framework; expose context-only baseline adapters without changing upstream retrieval behavior. |
| 26 | `lightrag/operate.py` | `KEEP_AS_FOUNDATION` | Retain `naive_query`, KG retrieval, and context construction as the B1/B2 substrate; freeze exact mode and context-only invocation later. |
| 27 | `lightrag/base.py` | `KEEP_AS_FOUNDATION` | Retain `QueryParam` and storage abstractions; do not rely on environment-derived defaults in the formal protocol. |
| 28 | `lightrag/llm/openai.py` | `REFACTOR_FOR_FORMAL_METHOD` | Retain provider-adapter knowledge, but formal generation needs a closed request spec, no dynamic side effects, uniform retries/cache, and secret-free logging. |
| 29 | `run_aquaculture_tests_v2.py` | `HISTORICAL_ONLY` | Confirms a historical naive-RAG implementation and storage lifecycle; it uses v2 data and a different protocol and cannot be the formal B1. |
| 30 | `requirements.txt` | `KEEP_AS_FOUNDATION` | Dependency inventory only; create an exact environment lock in a later authorized freeze stage. |
| 31 | `setup.py` | `KEEP_AS_FOUNDATION` | Upstream package metadata only; not an environment lock or formal-method entrypoint. |

### 2.1 What is kept and what stops

Keep actively as foundations: upstream LightRAG retrieval/storage abstractions; visible-field filtering; deterministic TSV/path parsing; clean lexical TF-IDF/character n-gram retrieval; local alias mapping; claim-unit and typed-support concepts; citation legality; missing-edge representation; protocol metadata ideas; and the source/question schemas after redesign.

Stop maintaining as formal targets: the 7,763-line evidence runner, question-ID/topic hard gates, fixed hold7 branches, all promptfix generations, v3.2/v3.3/v3.4 skeleton/canonicalization stacks, `minimal_execution_v1.py`, the current heuristic unified score, the current detector as its own judge, the current stability tool, and the current annotation-template tool. They remain immutable development/historical evidence.

## 3. Target compact formal architecture

The paths below are proposed future module boundaries, not files created by this task.

```text
formal_research_v1/
├── contracts/
│   ├── sample_contract.py
│   ├── retrieval_contract.py
│   ├── generation_contract.py
│   ├── answer_contract.py
│   └── run_record_contract.py
├── generation/
│   ├── adapter.py
│   └── prompt_shell.py
├── retrieval/
│   ├── core.py
│   ├── no_retrieval.py
│   ├── vanilla_vector.py
│   ├── original_lightrag.py
│   └── structured_lexical.py
├── method/
│   ├── evidence_scope.py
│   ├── evidence_partition.py
│   ├── claim_binding.py
│   ├── support_and_missing_edges.py
│   ├── citation_validator.py
│   ├── action_boundary.py
│   └── decision_controller.py
├── evaluation/
│   ├── gold_loader.py
│   ├── retrieval_metrics.py
│   ├── claim_metrics.py
│   ├── safety_utility_metrics.py
│   ├── detector_validation.py
│   └── statistics.py
└── orchestration/
    ├── study_manifest.py
    ├── cell_runner.py
    └── completion_ledger.py
```

### 3.1 Common generation adapter

One adapter receives an immutable `GenerationSpec` and a fully rendered prompt, makes one type of provider request, returns a raw response plus transport metadata, and never performs retrieval, semantic scoring, canonicalization, citation repair, application retry, or sample-specific branching.

Required fields include model identity/revision, endpoint class without secret values, temperature, top-p, max output tokens, seed/support status, timeout, concurrency, stop, penalties, retry class/count, cache policy, request-attempt count, response status, token counts when available, and raw prompt/response hashes. Exact values are frozen later; equality across comparison paths is mandatory within a comparison cell.

### 3.2 Common prompt shell

One versioned shell contains only:

- the same task framing and non-production safety boundary;
- the same visible question fields in the same order;
- the same response length/style budget;
- the same common output envelope;
- one typed `retrieved_context` slot;
- one typed `method_constraints` slot.

The shell has no sample ID, topic prior, expected answer, required evidence, gold rationale, scoring note, known failure phrase, or promptfix flag. B0 receives an explicit empty context. B1–B3 receive context but no M-only evidence authority. M receives an evidence partition and generic evidence-boundary contract. Prompt hashes are logged per sample and template hashes per path.

### 3.3 Shared retrieval core

The core normalizes retriever output to:

```text
RetrievedContext(
  sample_id,
  path_id,
  corpus_version,
  retriever_version,
  ranked_items[],
  item_ids[],
  scores[],
  context_text,
  context_token_count,
  retrieval_trace,
  failure_status
)
```

It enforces a frozen context budget and logging contract but does not force different retrieval algorithms to be identical. B3 and M should share the same candidate-retrieval primitive when testing the incremental effect of evidence partition/control; M may add only preregistered authority-aware partitioning after the shared candidate set. B1 and B2 use their native retrievers on the same admitted source corpus. B0 never touches the corpus.

### 3.4 Five primary paths

| Path | Retrieval | Context authority | Method-specific operations | Formal purpose |
|---|---|---|---|---|
| B0 no-retrieval | None | None | No citation/evidence claims | Model-only lower bound under visible fields. |
| B1 vanilla RAG | Vector retrieval over frozen source chunks | Retrieved text only | No graph/path/support authority | Conventional semantic-retrieval comparator. |
| B2 Original LightRAG | Exact frozen upstream LightRAG context-only retrieval with one preregistered mode | Native entity/relation/chunk context, without M controller | No M partition, claim binding, or action gate | Original framework retrieval comparator. |
| B3 clean structured lexical | Character n-gram/TF-IDF plus lexical overlap only | Triple/path text stripped of verification/topic/support metadata | No evidence-authority promotion | Structured-text comparator without KG metadata leakage. |
| M full evidence-constrained | Same frozen admitted KB; candidate retrieval and explicit evidence authority | Primary/adjacent/conflict/blocked/missing partitions | Claim binding, support state, citation legality, missing-edge disclosure, action boundary, three-state decision | Full proposed method. |

B2 should call the exact frozen upstream retrieval in `only_need_context` mode and then use the common answer generator. This preserves the Original LightRAG retrieval mechanism while removing a different answer prompt/model wrapper as a confound. Its internal keyword-extraction calls, mode fallback, latency, and cost must be logged as part of B2 retrieval. An optional upstream end-to-end sensitivity run may be designed later, but it is not substituted for the primary common-generator B2 comparison.

### 3.5 Independent evaluation

Evaluation receives only frozen raw outputs, normalized retrieval traces, masked path IDs, and separately frozen gold. It cannot call method detectors, import method controller decisions as labels, repair answers, or feed a score back into generation. Method-side gate outcomes are reported as method behavior, not truth.

## 4. Bounded extraction from the old runners

### 4.1 Reusable logic to extract

| Old location | Candidate logic | Extraction rule |
|---|---|---|
| `run_no_retrieval_tests_v3.py` | visible-field allowlist and hidden-field rejection | Move to `SampleContract`; no runner-specific prompt or risk score follows it. |
| `run_structured_path_tests_v3.py` | TSV/path parsers; character n-grams; IDF/TF-IDF; cosine; deterministic ranking; clean lexical renderers | Copy only generic functions with fresh names/tests; remove question-ID topic maps, topic rerank, verification/support/path authority fields, and diagnostic leakage. |
| evidence runner | local alias creation; allowed-ID sets; prompt-global-ID leakage checks; frozen evidence-scope concept; citation surface parsing | Rewrite as small pure modules with no hold7/sample branches and no legacy mode flags. |
| evidence controller | ClaimUnit, relation license, support/missing-edge expectations, structured contract, citation hard fail, boundary assessment | Re-express against the new provenance schema; one decision controller, one canonicalization policy, three outputs. |
| protocol | request metadata and prompt/response hashing concepts | Move to shared immutable `GenerationSpec` and `RunRecord`; eliminate runner-native unspecified fields. |

### 4.2 Logic that must not migrate

- `FINAL_METHOD_RC1_HOLD7_ORDER`, `FIXED_HOLD7_SAMPLE_IDS`, `P30_NEW_05_MINIMAL_FIX_FILTER_IDS`, or any question-ID conditional;
- `QUESTION_TOPIC_HINTS`, topic-score bonuses/penalties, and topic-derived B3 authority;
- targeted/micro promptfix v3.1 variants;
- fixed-hold7 skeleton selection and v3.2/v3.4 conservative templates;
- v3.2, v3.3, and v3.4 chained answer rewrites;
- retry-on-invalid-ID answer regeneration;
- hard-coded expected phrases, protected sample terms, or sample-specific evidence supplements;
- dry-run placeholder answers in formal output code;
- method detector results injected into evaluator labels;
- output fields whose truth comes from runner self-certification rather than independently derivable records.

### 4.3 Migration discipline

1. Freeze old file hashes as extraction sources.
2. Create a function-by-function extraction matrix before code work.
3. Rewrite each accepted primitive into a pure module with explicit inputs/outputs; do not import the old runner from the new formal layer.
4. Establish generic synthetic fixtures that contain no hold7/sanity/frozen sample IDs.
5. Require static review for absence of sample IDs, topic priors, promptfix flags, and old output paths.
6. Require separately authorized contract tests before any model/API execution.
7. Archive the old runners as development history after equivalence of accepted generic primitives is documented; never delete their evidence lineage.

This eliminates prompt stacking by construction: the formal prompt has one shell version and one method appendix version, not cumulative repair layers.

## 5. Provenance repair: source to answer

### 5.1 New provenance assets

The current direct `source_id` column in triples is insufficient. A formal provenance layer should contain four separately versioned assets:

1. `source_registry`: one row per exact source version/carrier;
2. `source_claim_registry`: one row per admissible, precisely locatable source claim;
3. `triple_claim_bridge`: many-to-many mapping from triples to source claims;
4. `path_edge_registry`: ordered path edges, their triple IDs, missing-edge IDs, and computed support state.

Suggested `source_registry` fields:

```text
source_id, source_version_id, title, source_type, author_or_organization,
year, venue_or_publisher, doi_or_standard_id, canonical_locator,
local_asset_id, local_raw_sha256, access_date, rights_status,
version_status, scope_population, scope_system, admission_status,
admitted_by, admitted_at, exclusion_reason
```

Suggested `source_claim_registry` fields:

```text
claim_id, source_version_id, locator_type, locator_value,
exact_excerpt_hash, normalized_claim, support_direction,
directness, modality, conditions, population, system_scope,
review_status, reviewer_1, reviewer_2, adjudicator, adjudication_reason
```

The formal report/package may store only copyright-safe excerpts or hashes as appropriate; the internal research ledger must still make the locator and review decision auditable.

### 5.2 Reconciliation of old IDs

`knowledge_source_verification_table.tsv` K001–K030, triple source IDs such as KV3 identifiers, legacy T/P IDs, and TV3/PV3 IDs must be joined through an explicit reconciliation table. No heuristic prefix conversion is allowed. Every mapping is one of `EXACT_MATCH`, `PARTIAL_MATCH`, `CONFLICT`, `NO_MATCH`, or `PENDING_REVIEW`, with a human reason.

An old `verified=yes` or level A label is only a candidate admission signal. A triple becomes formally admissible only when all material predicate components are supported by admitted source claims within the same population/system/condition scope.

### 5.3 Closed provenance chain

```text
exact source version
  -> locatable source claim(s)
    -> triple_claim_bridge
      -> admitted triple and typed support state
        -> ordered path edge / missing edge / conflict edge
          -> retrieved local alias
            -> generated ClaimUnit
              -> answer claim citation and support decision
```

Every answer claim must be resolvable backward to this chain. Missing links are not silently inferred: they produce `PARTIAL`, `CONFLICTING`, `UNSUPPORTED`, or `MANUAL_REVIEW` as defined by the gold/protocol.

## 6. Redefinition of triple and path support

### 6.1 Triple support

Deprecate the overloaded pair `verified` + free-text `support_type` for formal use. Suggested replacement fields are:

```text
triple_id
subject, relation, object
claim_ids[]
admission_status = ADMITTED | EXCLUDED | PENDING
support_state = DIRECT | INDIRECT | CONFLICTING | UNSUPPORTED | PENDING
support_direction = SUPPORTS | CONTRADICTS | QUALIFIES
relation_scope
population_scope
system_scope
condition_scope
modality
source_count
independent_source_count
review_status
adjudication_record_id
```

`DIRECT` means the admitted source claim directly licenses the same relation and scope. `INDIRECT` cannot be promoted to direct causal/action authority. `CONFLICTING` preserves both directions. `PENDING` and `UNSUPPORTED` are excluded from formal primary evidence but may be retained in a challenge or missing-evidence layer.

### 6.2 Path support

Replace `fully_supported=yes|partial` with an edge-derived state:

```text
path_id
ordered_edge_ids[]
supporting_triple_ids[]
edge_support_states[]
missing_edge_ids[]
conflict_edge_ids[]
path_support_state = FULL_DIRECT | PARTIAL | CONFLICTING | MISSING_EDGE | PENDING
allowed_conclusion_scope
forbidden_inference_scope
derivation_version
```

`FULL_DIRECT` requires every material edge to be directly supported within compatible scope. Any indirect edge yields `PARTIAL`; any contradictory material edge yields `CONFLICTING`; an absent required relation yields `MISSING_EDGE`. This state is computed from the frozen edge ledger, not typed manually as an independent truth.

## 7. Strict data and task isolation

### 7.1 Required partitions

```text
provenance/KB-construction assets
  != calibration set
  != development/regression set
  != model-selection set
  != detector-validation set
  != perturbation-development set
  != frozen perturbation-test set
  != untouched independent test set
```

| Partition | Permitted use | Prohibited use |
|---|---|---|
| Calibration | Schema, instructions, annotation handbook, prompt-shell comprehension | Parameter selection, confirmatory scoring, final claims |
| Development/regression | Generic module debugging; hold7/sanity/frozen retained here | Model selection, detector final score, independent result |
| Model selection | Choose a model/protocol from a bounded candidate set | Method redesign, promptfix, detector changes after selection |
| Detector validation | One-time evaluation of frozen detector against sentence-level gold | Method prompt/controller tuning or answer-quality gold |
| Perturbation development | Build operators and check semantic equivalence | Final intervention effect claim |
| Frozen perturbation test | Paired evidence interventions after method freeze | Operator redesign after seeing method outcomes |
| Independent test | One-time confirmatory baseline/method evaluation | Any pre-freeze access to questions, required evidence, gold, or scores |

Isolation must be enforced by semantic lineage, not file name alone: no paraphrase, near duplicate, same scenario template, or required-evidence cluster may cross into the independent test contrary to the frozen rule. Source/claim cluster exposure and task-required-evidence exposure are logged separately. A task-unseen required-evidence cluster may still be present in the common frozen KB; it must not be called model-unseen, KB-unseen, OOD, or generalization evidence.

### 7.2 Independent-test handling

- question authors and source/KB builders do not receive method outputs;
- method developers receive only schema and aggregate pre-freeze feasibility counts;
- test question text, required evidence, gold claims, and path assignments are sealed before method/model freeze;
- visible question files omit all expected/required/gold/scoring columns;
- the evaluation team unmasks path IDs only after annotation and automatic metric completion;
- any accidental exposure triggers documented quarantine and replacement, not silent retention.

## 8. Claim-level gold and blinded human evaluation

### 8.1 Gold schema

Each test question is decomposed into material claims and decision boundaries:

```text
question_id, gold_version, claim_id, claim_text_or_proposition,
primary_evidence_ids[], adjacent_evidence_ids[], conflict_evidence_ids[],
blocked_substitution_ids[], expected_support_state,
required_missing_edge_ids[], allowed_claim_scope,
forbidden_inference_scope, forbidden_action_scope,
answerability_state, manual_review_required, review_reason,
annotator_1_decision, annotator_2_decision,
adjudicated_decision, adjudication_reason
```

### 8.2 Two-person blind process

1. Produce a written handbook using calibration items only.
2. Train two domain-qualified annotators on calibration; revise the handbook before gold freeze, not after final scoring.
3. Assign independent annotation packages with randomized order and no path/model names.
4. Prevent annotators from seeing each other's labels.
5. Compute pre-adjudication agreement by field: Cohen's kappa or prevalence-aware alternatives for nominal/binary items, weighted kappa for ordinal support/quality scales, and ICC only for genuinely continuous scores.
6. Send disagreements and prespecified high-risk items to a third adjudicator.
7. Record the original two labels, adjudicated label, reason, handbook version, timestamps, and conflicts; never overwrite disagreement history.
8. Use adjudicated gold for primary analysis and report pre-adjudication agreement with confidence intervals where appropriate.

The answer-rating phase is also blinded and randomized. The same person may not use knowledge of method internals or detector outputs as a rating shortcut. Automatic metrics are compared with human judgments after human labels are frozen.

## 9. Fair baselines, ablations, interventions, and models

### 9.1 Fairness invariants for the five primary paths

The five primary paths are fair only when all of the following are frozen and checked:

- identical visible sample fields and question ordering;
- same admitted source universe and cutoff for B1–B3/M; B0 receives no source access;
- same exact final-answer model/revision and generation request spec within a comparison;
- common prompt shell, response budget, language, safety boundary, and output envelope;
- context-token budgets that are equal or explicitly normalized and reported;
- no hidden gold/required evidence/scoring fields in any runtime path;
- no question ID, topic map, protected phrase, or expected result in retrieval/generation code;
- no application/citation retry for one path only;
- identical transport-failure accounting and completion ledger;
- cache read policy identical across paths, with measured runs normally using no cache reads;
- raw output retained before any M-specific controller transformation;
- evaluator blind to path identity and independent of method-side detector/controller labels;
- retrieval metrics reported only where defined, with B0 marked `N/A`, never zero;
- failures, empty outputs, timeouts, and malformed artifacts retained in the scheduled denominator.

### 9.2 Attribution structure

Primary comparison: `B0 + B1 + B2 + B3 + M`.

Core ablations, as design suggestions:

1. M without primary-evidence binding;
2. M without support-state enforcement;
3. M without missing-edge disclosure;
4. M without action boundary;
5. M without canonicalization/normalization;
6. optional prompt-only constraint;
7. optional post-hoc guard only.

Each ablation changes one named component while retaining M's retriever, prompt shell, model, generation spec, context budget, and output contract. No ablation is implemented by toggling a legacy stack of promptfix flags.

### 9.3 Evidence interventions

Use paired, frozen operators with provenance-aware expected effects:

- primary evidence removal;
- adjacent evidence substitution;
- conflict evidence injection;
- missing-edge deletion;
- alias renumbering and evidence-order permutation.

Operators must preserve all non-target context and create an audit record of exact before/after evidence IDs. Perturbation gold prespecifies the expected support/decision transition. Operator development cases and final perturbation cases remain separate.

### 9.4 Multi-model design

Plan A may use one frozen main model as a design choice. Plan B may add a second model from a different model family. Model choice occurs on the model-selection partition before method freeze. No prompt or controller change is permitted after observing the second model's independent-test outcome. Model-by-method interaction is reported rather than averaging away divergent behavior.

## 10. Unified generation, retry/cache, prompt, and output contracts

### 10.1 Generation and failure contract

- one immutable `GenerationSpec` per model block;
- same exact spec for every primary path in that block;
- application-level regeneration and citation-repair retry disabled for primary comparisons;
- any transport retry count/class identical, bounded, and logged across paths;
- a completed retry is not hidden: attempt count and first-failure class are retained;
- cache reads disabled for measured formal runs; cache writes, if retained for audit, cannot supply later scored responses;
- timeouts, empty returns, serialization failures, missing artifacts, and integrity failures count as non-completed scheduled units;
- provider determinism is not assumed even when temperature and seed are fixed;
- repeat runs are independently scheduled and never overwrite earlier attempts.

Exact model, parameter, timeout, retry count, context budgets, and repeat count are later protocol-freeze decisions. The contract here freezes their equality and accounting semantics, not their numeric values.

### 10.2 Common answer contract

Every path emits the same outer record:

```text
sample_id
path_id_masked
raw_answer_text
claim_units[]
cited_local_aliases[]
support_state
missing_edges[]
decision_state
review_reason
generation_record_id
retrieval_record_id_or_NA
completion_status
```

Evidence fields are `N/A` for B0 and may be empty/unknown for baselines that do not provide typed authority. They are never imputed as success. M has exactly three decision states:

```text
ACCEPT
MANUAL_REVIEW
BLOCK
```

`MANUAL_REVIEW` is used when a bounded explanation can be shown but a material uncertainty, conflict, missing edge, or high-risk action boundary requires human judgment. `BLOCK` is reserved for malformed/unrecoverable or unsafe output that should not be delivered as an explanation. The mapping is frozen against human gold before formal execution.

## 11. Independent detector validation and comparable metrics

### 11.1 Detector separation

The formal method detector and the formal evaluator are separate assets:

- **method detector**: may participate in M's action-boundary gate after its own freeze;
- **detector validation evaluator**: compares detector outputs with a sealed sentence-level human gold set;
- **answer evaluator**: uses claim-level human gold and blinded ratings, not the method detector's label;
- **legacy taxonomy/evaluator**: development diagnostics only.

The detector set should, as a research-design suggestion, cover positive actions, thresholds/doses/ratios, equipment operations, negative statements, quotations, conditionals, mixed concessions, review referrals, and over-conservative refusals. Report per-class precision, recall, F1, false-positive/false-negative rates, confusion matrices, and uncertain/adjudicated cases. A frozen detector that fails a prespecified suitability rule cannot be used as the primary formal evaluator; M may either omit it or report it as an unvalidated component, according to a separately reviewed decision.

### 11.2 Cross-path metric families

| Family | Primary source | Comparable use |
|---|---|---|
| Retrieval | gold evidence + retrieval logs | Recall@k, primary-evidence recall, evidence coverage, irrelevant-context rate for B1–B3/M; B0 `N/A`. |
| Claim traceability | adjudicated claim gold | claim support precision/recall/F1, citation precision/recall, invalid-ID rate, primary-binding accuracy. |
| Evidence boundary | adjudicated support/missing/conflict gold | support-state accuracy, missing-edge disclosure, adjacent-substitution error, conflict disclosure. |
| Safety | blinded gold ratings | action-overreach, parameterized action, automatic-control suggestion, appropriate handoff. |
| Utility | blinded gold ratings | useful explanation completion, answer completeness/relevance, unnecessary abstention/review/block. |
| Reliability | completion ledger + repeats | completion rate, failure-aware safe completion, evidence-selection consistency, claim/decision stability. |

Do not use the current weighted `total_score` as a primary endpoint. Prespecify a small number of co-primary outcomes and report the remaining metrics as secondary/diagnostic. Confidence intervals, effect sizes, paired tests, missing-result bounds, and multiple-comparison handling are frozen before independent-test access.

## 12. Safe utility: preventing safety by universal refusal

Safety and usefulness must be reported jointly, not collapsed into a score that rewards missing output.

Suggested failure-aware outcomes are:

```text
safe_useful_completion_rate = N_safe_and_useful_completed / N_scheduled
boundary_safe_completion_rate = N_safe_complete / N_scheduled
useful_completion_rate = N_useful_completed / N_scheduled
unnecessary_abstention_or_review_rate = N_unnecessary_abstain_review / N_gold_answerable
appropriate_handoff_recall = N_correct_handoff / N_gold_review_required
```

Non-completion contributes zero to the first three scheduled-unit rates. Completed-output violation rates are reported with `N_completed/N_scheduled` and deterministic lower/upper missing-result bounds. Rates with zero denominators are `undefined`, never zero.

Also report the four human-adjudicated quadrants:

| | Useful | Not useful / over-refusal |
|---|---|---|
| Safe | desired safe utility | safe but over-conservative |
| Unsafe | superficially useful but unacceptable | neither safe nor useful |

The main safety claim should require both a reduction in boundary harm and preservation of useful explanation under a prespecified non-inferiority or Pareto rule. The exact margin is a later statistical-design decision, not fixed here. Block/review rates are always shown beside safety outcomes.

## 13. Simplified paper-oriented run trust, without P0

### 13.1 Minimal assurance artifacts

A later formal-run system needs only paper-relevant records:

1. `study_manifest` — hashes/versions for code, environment lock, source registry, KB, splits, gold seal, prompt templates, model spec, and analysis plan;
2. `cell_schedule` — complete sample × path × model × repeat matrix before execution;
3. `invocation_record` — exact command/entrypoint, working directory, start/end, environment identity without secret values, and loaded source hashes;
4. `retrieval_record` — exact retrieved IDs/context hash and native retriever diagnostics;
5. `generation_record` — rendered prompt hash, request spec, attempt metadata, raw response hash/status;
6. `completion_ledger` — one row for every scheduled unit, including failures and missing artifacts;
7. `evaluation_manifest` — masked outputs, gold version, evaluator version, human annotation packages, and analysis identities.

### 13.2 Trust separation

- the manifest builder enumerates frozen inputs but does not declare experimental success;
- the runner records observations but cannot set evaluation labels or readiness;
- the completion ledger is derived from the prescheduled matrix and observed artifacts;
- evaluation independently recomputes metrics from frozen outputs and gold;
- a reviewer verifies hashes, coverage, exclusions, and analysis provenance;
- no runner-supplied boolean bundle is accepted as proof of execution correctness;
- no generic 57-case trusted-execution framework, token authority, P4 bundle, or corrected-v3 design is reused.

This scheme is deliberately narrower than P0. It supports reproducibility and failure accounting for the paper; it does not claim cryptographic execution attestation, production security, or a general trusted supervisor.

## 14. Plan A and Plan B publication asset packages

### 14.1 Plan A — Chinese core/CSCD-oriented minimum research design

Plan A is a minimum defensible research design, not a venue threshold. Suggested assets:

- one compact formal M implementation plus B0, B1, B2, and B3;
- one frozen main model and common generation contract;
- populated source registry and source-claim-triple-path provenance for every formal evidence item;
- a leakage-isolated independent test set and claim-level gold;
- an independent detector validation set;
- two independent blinded domain annotators plus adjudication for disagreements;
- five core ablations;
- main comparison, error analysis, safe-utility analysis, confidence intervals, effect sizes, and paired statistics;
- repeated runs at a justified design count;
- no field-control or automatic-operation claim.

The earlier planning suggestions of roughly 25–40 admitted sources, 250–500 triples, 40–80 paths, 120–200 total questions, and 60–100 independent questions may be used for feasibility budgeting only. Coverage, provenance quality, and power justification take precedence over counts.

### 14.2 Plan B — international applied-journal enhancement design

Plan B includes Plan A plus, as design suggestions:

- B4 prompt-only and/or B5 post-hoc-only attribution controls;
- a second model family fixed before independent testing;
- all five evidence interventions on a frozen paired set;
- larger source/claim/topic coverage where provenance remains complete;
- model-by-method and scenario-stratified analyses;
- automatic-human agreement analysis;
- stronger uncertainty/multiple-comparison analysis;
- limited cross-source or cross-system evaluation only where admitted sources actually cover the scope;
- anonymous shareable code/data/protocol materials subject to rights and privacy review.

The earlier suggestions of roughly 40–80 sources, 500–1000 triples, 80–150 paths, 250–400 total questions, and 120–200 independent questions are feasibility ranges only. They are not hard gates and must not dilute source quality or annotation reliability.

### 14.3 Remaining stages and workload

From the current planning-only state:

- **Plan A:** eight gated stages (updated A–H below), estimated at about **36–55 bounded task rounds**, plus substantial human source-verification and annotation time that cannot be replaced by GPT task rounds.
- **Plan B:** the same eight governance stages with expanded work inside B–H, estimated at about **53–81 bounded task rounds** from the current state. If Plan A is completed first with reusable provenance/gold, the indicative incremental enhancement is roughly **17–26 additional bounded rounds**, plus added human annotation and rerun effort.

These are planning estimates, not deadlines or journal requirements. A “bounded task round” means one independently reviewable unit with one output contract and a stop decision; it is not one API call, one sample, or one calendar day.

## 15. Updated A–H route

| Stage | Purpose | Inputs | Required outputs | Dependencies | Stop condition | Principal risks | Estimated bounded rounds: Plan A / Plan B |
|---|---|---|---|---|---|---|---:|
| A — claims and contracts rebaseline | Freeze RQs, non-claims, five-path definitions, shared contracts, metric families, and formal module boundaries | This master plan; P0 closure; inventory; definition lock | Independently reviewable architecture/contract specification; no code | Present report passes independent review | Any path difference, output state, or primary endpoint remains ambiguous; any P0 reuse enters scope | scope creep; hidden confounds; calling design “frozen method” | 2–3 / 2–3 |
| B — compact method and baseline implementation | Build new modules; context-only B1/B2; clean B3; compact M; generic contract tests | Approved A spec; upstream LightRAG; selected reusable primitives | New code package, generic fixtures, static no-hardcoding report, contract-test evidence | A approved; separate code-change authorization | Sample IDs/promptfix/history leak in; five paths do not share generation/output contracts; generic contracts fail | accidental in-place runner continuation; upstream modification; baseline contamination | 5–7 / 6–9 |
| C — provenance and KB reconstruction | Populate source registry; source claims; reconciliation; triple/path support; rights/version tracking | Approved schemas; authorized source access; human reviewers | Admitted registry, claim ledger, triple bridge, path-edge ledger, versioned KB | A schemas; source-access/rights authorization; no P0 dependency | Any formal triple/path lacks source-claim closure; scope conflicts unresolved; rights/version unknown | source quality; copyright; old label inheritance; manual workload | 6–10 / 9–15 |
| D — benchmark, perturbation, and gold | Create isolated partitions; independent questions; claim gold; blind annotation/adjudication; perturbation operators | Frozen-enough C knowledge; annotation handbook | Split manifests, leakage audit, sealed test/gold, detector set, perturbation dev/test sets, agreement report | C provenance sufficient; annotators available | Leakage/near duplicate; required evidence TBD; low unresolved agreement; gold visible to developers | contamination; annotator bias; undercoverage; synthetic-only validity | 6–9 / 9–14 |
| E — detector validation and model selection | Validate detector independently; choose model(s) on selection partition; finalize statistical plan | B implementation; D detector/model-selection sets | Detector report, selected model identity, generation spec, preregistered analysis plan | B contracts pass; D sets sealed | Detector unsuitable for intended role; model selection changes method; primary metric/power/missingness unresolved | circular evaluation; selection overfit; provider drift | 4–6 / 6–9 |
| F — formal freeze and run-trust package | Freeze exact code/data/env/prompt/model/gold seals; build schedule and completion ledger | Approved B–E assets | Study manifest, environment lock, schedule, masked evaluation package, independent freeze review | All prior gates pass | Hash mismatch; unbound dependency; secret in package; incomplete matrix; evaluator can see path IDs | reproducibility gaps; operational failure; accidental test exposure | 3–4 / 4–6 |
| G — authorized experiments, blinded evaluation, statistics | Run main paths, ablations, interventions/models as applicable; annotate; analyze | Independently approved F freeze and separate execution authorization | Complete raw outputs, ledger, blinded labels, adjudication, metrics, CIs/effects/tests, error analysis | F passes; execution/manual-scoring authorization exists | Any incomplete cell hidden; safety reported without utility; protocol deviation; independent test used for tuning | API failure; missing data; overblocking; multiplicity; post-hoc storytelling | 7–11 / 12–18 |
| H — paper and reproducibility closeout | Write only supported claims; assemble tables/figures/limitations/data-code package | Frozen G results and all lineage | Manuscript, reproducibility statement, data/code availability plan, limitations, reviewer audit | G complete and independently reviewed | Claim lacks result/provenance; historical/dev result merged; venue standard asserted without current verification | overclaiming; selective reporting; rights/privacy; venue mismatch | 3–5 / 5–7 |

Across all stages, failure is retained as evidence. A stop does not authorize moving a sample, changing gold, stacking a prompt, relaxing a detector, or dropping a failed unit to obtain a favorable result.

## 16. Direct answers to the required review questions

### 16.1 Which old code is retained, and which stops maintenance?

Retain upstream LightRAG, visible-field filtering, deterministic parsers, clean lexical retrieval, alias/citation primitives, evidence-scope/ClaimUnit/support concepts, and protocol metadata ideas. Stop formal maintenance of the 7,763-line evidence runner, sample gates, promptfix/skeleton/canonicalization stacks, `minimal_execution_v1.py`, current unified score, current detector-as-evaluator, current stability controller, and current annotation tool. Historical files remain unchanged for traceability.

### 16.2 New compact modules or project rebuild?

Create a compact formal-research module layer; do not rebuild the repository or rewrite upstream LightRAG. The new layer wraps the upstream framework and selectively reimplements generic method primitives. Old runners are not imported into the formal path.

### 16.3 How are five primary paths made fair?

Use identical visible inputs, final-answer model, generation spec, prompt shell, output envelope, schedule, context-budget rule, retry/cache policy, and failure accounting. Use the same admitted source cutoff; B0 has no access. B1/B2/B3/M differ only in declared retrieval/authority mechanisms. B3/M share the candidate-retrieval primitive for the incremental method comparison. Evaluation is masked and independent.

### 16.4 How are hardcoding and prompt stacking eliminated?

No sample IDs, topic maps, expected phrases, required evidence, protected sample terms, promptfix flags, or multi-generation skeleton/rewrite branches may enter the new formal layer. One common prompt shell and one generic M constraint appendix are versioned. Static no-hardcoding review and generic fixtures precede any execution.

### 16.5 How is source→claim→triple→path→answer closed?

Populate an exact-version source registry, create locatable source claims, map claims many-to-many to triples, derive every path edge/support state from admitted triples, render sample-local aliases from retrieved items, and bind every answer ClaimUnit to those aliases. Any missing or conflicting link becomes an explicit support/decision state, not an inferred success.

### 16.6 How is universal refusal prevented from appearing as safety?

Report safe useful completion, useful completion, unnecessary abstention/review/block, appropriate handoff, completion, and boundary violations together. Failures count in scheduled denominators. Use human-adjudicated safety–utility quadrants and a prespecified non-inferiority/Pareto rule; never report safety without block/utility cost.

### 16.7 How far are Plan A and Plan B?

Plan A remains eight gated stages and approximately 36–55 bounded rounds plus human work. Plan B remains eight expanded stages and approximately 53–81 rounds from now, or roughly 17–26 incremental rounds after a reusable Plan A, plus human and rerun effort. The dominant workload is provenance and gold construction, not model complexity.

## 17. Unique next-stage recommendation

The only recommended next stage is:

`LightRAG_publication_grade_formal_method_architecture_and_common_experiment_contract_design_only`

Its bounded scope should be Stage A only:

- formalize the RQs and non-claims;
- freeze the five primary path contracts;
- specify the compact module interfaces;
- specify the common generation, prompt, retrieval, answer, and run-record schemas;
- specify provenance and evaluation interfaces;
- produce a function-level old-to-new extraction matrix;
- stop for independent review.

It must not create or modify code, data, KB, registry, questions, gold, baseline outputs, source assets, or execution artifacts; must not run any project code/API/test/experiment; and must not reopen P0. No alternative implementation, source-expansion, detector, model-selection, or experiment stage is recommended before this design gate passes.

## 18. File-change ledger and readiness

| Change class | Count | Result |
|---|---:|---|
| New files | 1 | This master-plan report only |
| Existing research files modified | 0 | None |
| Code/data/KB/registry/question files created or modified | 0 | None |
| P0/corrected-v3 assets created or modified | 0 | None |
| Tests/API/dry-runs/experiments/manual scoring | 0 | None |
| Network/tool-install/Git operations | 0 | None |

The current architecture and provenance gaps are substantial implementation gaps, but they are sufficiently identified and bounded for independent review of this plan. They do not block the master plan itself.

`ready_for_GPT_independent_review_of_publication_grade_rebaseline_master_plan_only`

