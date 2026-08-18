# LightRAG Stage C post-CAND_0006 Route D closure mainline reentry decision v1

## 1. Stage / scope / hard stop

```text
stage=LightRAG_stage_C_post_CAND_0006_ROUTE_D_closure_mainline_reentry_decision_v1_only
artifact_type=READ_ONLY_EVIDENCE_SYNTHESIS_AND_MAINLINE_DECISION
decision_time=2026-07-24T10:52:10+0800
decision_timezone=Asia/Shanghai
```

This file decides only the next Stage C mainline after the fail-closed closure of the CAND_0006 dual-machine blind-reviewer pilot. It does not authorize or perform source discovery, source access, verification, qualification, admission, sealing, knowledge-base expansion, question generation, split construction, model selection, scoring, or experiment execution.

Hard stop: stop after creating and statically checking this decision file. Do not automatically enter the recommended stage.

Evidence terminology:

- `CONFIRMED` means directly supported by the hash-gated local artifact or current local file structure.
- `INFERENCE` means a dependency or decision derived from multiple confirmed facts.
- `RECOMMENDATION` means the sole next-mainline choice made in this file.
- A machine verification result, workspace preflight result, or governance closure is not a scientific-truth finding unless the governing artifact expressly says so.

No network, DOI, PLOS page, other webpage, model, API, runner, validator, retrieval system, or source body was accessed or executed during this decision stage. No secret-bearing file or value was read.

## 2. Frozen input gate

The unique output path was absent before first write. The following local inputs were recomputed read-only as raw file bytes and matched the recorded SHA-256 values:

| Evidence group | Local artifact | Raw SHA-256 | Gate |
|---|---|---|---|
| project baseline | `min_exec_v1_project_rebaseline_state_inventory_and_master_experimental_roadmap_v1.md` | `bd5114bb450956b9a5e33b3ba6a5a25da8faa2b69a7738b6b2ada0f9c2727446` | MATCH |
| Stage B design | `min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_v1.md` | `58d019e6ec097bed7a640b25b056103aa20247e9b24c7206400e8ce3fe18183b` | MATCH |
| Stage B correction | `min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v2.md` | `869233a89c4655b5d7b3179de0db05b85d4527231f9716f93e606039e89a5c89` | MATCH |
| Stage B correction | `min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md` | `9a61b8d226e6cc7bad5a2844c6236fdab4d1ff8ae6c366ecbd81802b6ee6c103` | MATCH |
| C1-A discovery | `min_exec_v1_stage_C1_A_candidate_discovery_and_registration_batch_v1.md` | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | MATCH |
| C1-B verification | `min_exec_v1_stage_C1_B_excerpt_verification_batch_v1.md` | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | MATCH |
| C1-B correction | `min_exec_v1_stage_C1_B_excerpt_verification_batch_correction_v2.md` | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | MATCH |
| C1-C pending manifest | `min_exec_v1_stage_C1_C_admission_and_sealing_batch_v1.md` | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | MATCH |
| invalid transition | `min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1.md` | `a7fcf7dc28bfe31720df3c0dfbf278e90e8964b66d1de855c92811a361c13b37` | MATCH; semantically invalid |
| invalidation record | `min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1_independent_review_invalidation_and_gap_record.md` | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | MATCH |
| human worksheet | `min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1.md` | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | MATCH |
| worksheet correction | `min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1_field_count_correction.md` | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | MATCH |
| project-lead freeze | `min_exec_v1_stage_C0_dual_machine_source_verification_pilot_project_lead_decision_freeze_v1.md` | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | MATCH |
| formal amendment | `min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_v1.md` | `fe665809ed13437301d3a33175ead5e3e0baa1468131fbcf86ecf8b599e14e8b` | MATCH |
| amendment correction | `min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_v1_authorization_timezone_correction.md` | `32cbb66925ebcaf6b1bc77f54871990ad43af597da22adc21a7db72f6716c978` | MATCH |
| CAND_0006 rereview plan | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1.md` | `9a0b978f61a3ebffc6d6ae796143020f7ce316ba0987d9349e2eb06a4889a1fb` | MATCH |
| rereview-plan correction | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1_amendment_status_and_projection_source_denylist_correction.md` | `f2e5da37d42c1f3d7c7259ea347f12f4d3f919cc6241d657fda3c4e3b033a2f0` | MATCH |
| pre-review replacement v2 | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_pre_review_input_manifest_v2.md` | `46c90cb966504a7af56c88f00da3cb8c2641a82836ca6ddf498a77a7969a5057` | MATCH |
| pre-review replacement v2 | `min_exec_v1_stage_C1_C_CAND_0006_neutral_exact_source_verification_template_v2.md` | `6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901` | MATCH |
| pre-review replacement v2 | `min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_pre_review_permit_manifest_projection_v1.md` | `0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6` | MATCH |
| workspace inventory | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_workspace_inventory_v1.md` | `57673bab5ddee070008e03713721457d81c24d9c2827d38908e130d292be48c3` | MATCH |
| environment attestation | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_environment_prestart_attestation_v1.md` | `2219ffb391977092f6b8ec011baf7df41fca4adc84eed8282c3d649608fe1c97` | MATCH |
| access-log seed | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_access_log_seed_v1.md` | `b1d17ddd2a94b3914756e1eb8d602946bf9fa696a71b95eef19ae0bb78d78ac3` | MATCH |
| workspace preflight | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_workspace_preflight_report_v1.md` | `f454a5fa0a54d5d99be19011127902f490b040bdfb7d0d8eb942f71d41515b30` | MATCH |
| preflight correction | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_isolated_workspace_preflight_package_v1_timezone_and_access_log_root_binding_correction.md` | `dfaf8c2055438526f1cfd46974dae4b97bfa4f706df94183b3df90f81aae7789` | MATCH |
| capability plan | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_reviewer_launch_and_execution_capability_plan_v1.md` | `5448e4c8501709ce782c871d874bd35bbff5464c1a9531119ad45f0b6135fb3e` | MATCH |
| route decision | `min_exec_v1_stage_C1_C_CAND_0006_blind_machine_execution_capability_resolution_route_decision_v1.md` | `139c7ef721403286425f72e1b9c8a576f915c277004ed6d4a91ee178a0f72fcd` | MATCH |
| Route A architecture | `min_exec_v1_stage_C1_C_CAND_0006_route_A_stateless_API_reviewer_bounded_architecture_and_implementation_plan_v1.md` | `5022d96ef07641ac26cb67e58a1299636ca862d20f40d19a07cae21e676d238d` | MATCH |
| Route A implementation record | `min_exec_v1_stage_C1_C_CAND_0006_route_A_stateless_API_reviewer_bounded_implementation_v1.md` | `defa49496f1e80a78cdf1ed3d48a8ec9ba364a3b94adb6f4a2fbcbe2d45024d3` | MATCH |
| Route D closure | `min_exec_v1_stage_C1_C_CAND_0006_ROUTE_D_fail_closed_execution_capability_blocked_pilot_closure_v1.md` | `ef5b09f8eec4bd1939da318bf2ace0316006b14917699671ec979b2e7b7c154e` | MATCH |
| triples | `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | MATCH |
| paths | `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | MATCH |
| source registry | `references_v3/source_registry.tsv` | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | MATCH |
| current questions | `aquaculture_questions_v3.tsv` | `b95ff221fd79eafbab892248c843ba85d6dec1e1ea48c4ee148c5f6b29b69302` | MATCH |
| current stats artifact | `aquaculture_knowledge_v3_stats.md` | `cf805685c55a90ae4c5320258298d3dbc22d566bed0b4f580ec054fe60be0679` | MATCH; count content is stale |
| historical frozen30 | `aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` | `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565` | MATCH |
| historical hold7 | `v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | MATCH |

The stats in this decision are recomputed from the current triples, paths, registry, and question files. `aquaculture_knowledge_v3_stats.md` reports an older 72-triple/10-path state and therefore is retained only as a historical artifact, not used as the current count authority.

```text
frozen_input_gate=PASS
output_absent_at_entry=true
network_accessed=false
source_accessed=false
API_or_model_called=false
secret_configuration_read=false
```

## 3. Effective C1 outcomes

The current C1 batch produced valid governance and audit outcomes even though it produced no effective source admission:

1. C1-A froze nine registered candidate identities from ten slots and selected five identities for the A-to-B batch. The selection manifest preserves bibliographic identity, rights-screening results, exclusions, and batch provenance.
2. C1-B produced a claim/excerpt verification witness for the five candidates, including exact scope, locator, rights, correction/retraction checks, UNKNOWN fields, and single-review limitations. Its correction makes `Asia/Singapore` the effective timezone and preserves the `CAND_0006` `mixed_compound`, biomarker-only, no-pathogen-challenge boundary.
3. C1-C preserved all five candidates as `SOURCE_PENDING_C` rather than fabricating missing researcher, custodian, rights-enum, or review evidence. This is a valid fail-closed governance result.
4. The dual-machine consolidation preserved depth distinctions: machine agreement did not become human verification, admission, sealing, U12 closure, or final-core eligibility.
5. The invalid human-admission transition was explicitly invalidated. Its bytes remain historical evidence, but its semantic authority is `INVALID_NOT_EFFECTIVE`.
6. The human worksheet and correction made the missing human decision surface auditable: 18 required fields per candidate, 90 total, remained uncompleted.
7. The project-lead freeze and formal amendment chain separated qualification, admission, and sealing; disabled abstract-only admission; and prohibited the current Codex/GPT chains from occupying human authority fields.
8. The CAND_0006 pre-review projections, isolated workspace, pre-start controls, inventory, append-only log root, and correction established a reproducible preflight package. They did not establish reviewer execution.
9. The reviewer capability plan, Route A decision/architecture, failed Stage 3 static review, and Route D closure exposed the missing execution capabilities and closed the pilot without weakening gates.

These are process-governance, provenance, and fail-closed results. They are not five admitted sources, a validated reviewer execution, or scientific confirmation of the candidates.

## 4. Invalid and closed routes

| Route or artifact | Effective disposition | Consequence |
|---|---|---|
| invalid human admission transition | `INVALID_NOT_EFFECTIVE` | creates no admission, sealing, or human verification |
| abstract-only admission route | disabled | `MACHINE_PASS_ABSTRACT_ONLY` cannot create an admitted source |
| current Codex/GPT qualification chain | ineligible | crossfeed/process independence and human-authority requirements are not closed |
| pre-review package v1 | replaced by v2 | v1 has no current authorization role |
| workspace preflight | pre-start control PASS only | must not be represented as reviewer execution PASS |
| CAND_0006 Route A | `BLOCKED`; `NON_EXECUTABLE_NOT_AUTHORIZED` | no validator, patch, retry, API call, reviewer execution, or production claim |
| CAND_0006 Route C escalation | prohibited | no local custom broker-stack expansion |
| CAND_0006 dual-machine pilot | `CLOSED_FAIL_CLOSED` | remains an environment/implementation capability closure, not a source-scientific failure |
| further single-candidate safety-infrastructure expansion | closed for this mainline | cannot displace Stage C dataset and knowledge work |

The formal amendment chain remains a valid governance boundary. Its existence does not reopen CAND_0006 or authorize implementation.

## 5. Five-candidate effective state

| Candidate | Frozen machine evidence summary | Effective source state | Admission | Sealing | Final eligible |
|---|---|---|---|---|---|
| `C1A_CAND_0001` | `MACHINE_PENDING`; direct Results §3.3/Figure 3 context not closed | `SOURCE_PENDING_C` / `candidate` | NOT_CREATED | NOT_CREATED | false |
| `C1A_CAND_0003` | `MACHINE_PASS_ABSTRACT_ONLY` | `SOURCE_PENDING_C` / `candidate` | NOT_CREATED | NOT_CREATED | false |
| `C1A_CAND_0004` | `MACHINE_PENDING`; full corrigendum carrier context not closed; C1-B support remains `PARTIAL` | `SOURCE_PENDING_C` / `candidate` | NOT_CREATED | NOT_CREATED | false |
| `C1A_CAND_0006` | `MACHINE_PASS_FULL_TEXT`; pilot later closed on execution capability, not source science | `SOURCE_PENDING_C` / `candidate` | NOT_CREATED | NOT_CREATED | false |
| `C1A_CAND_0009` | `MACHINE_PASS_ABSTRACT_ONLY` | `SOURCE_PENDING_C` / `candidate` | NOT_CREATED | NOT_CREATED | false |

```text
five_candidate_batch_admitted_effective=0
five_candidate_batch_sealed=0
five_candidate_batch_pending=5
```

The current C1 batch is complete as a bounded governance batch and should be formally stage-closed. Stage closure freezes its outcomes; it does not reject, admit, seal, or erase the five candidates.

## 6. Current Stage C gaps

### 6.1 Source and provenance gap

- The designated source registry has a 13-field header and zero data rows.
- The 78 current triples reference 24 distinct source IDs, but none resolves through the designated registry to an admitted and sealed source record.
- No current source set can therefore support a publication-final claim of complete source resolvability.
- The five C1 candidates do not close this gap because all remain candidates.

### 6.2 Knowledge gap

- Current triples: 78 total; 53 marked `verified=yes`; 25 marked `needs_review`.
- Current paths: 13 total; 7 `fully_supported=yes`; 6 `partial`.
- Current mapped topic gaps are largest where the formal experiment needs feeding-behavior/recovery, conflict/missingness/time, automatic-control boundaries, provenance/directness, and scope/uncertainty evidence.
- `verified=yes` in the current triples file does not override the empty formal source registry.

### 6.3 Question and contamination gap

- `aquaculture_questions_v3.tsv` has 15 calibration questions across six current primary types; all 15 have `required_triple_ids=TBD` and `required_path_ids=TBD`.
- Frozen30 has 30 historical questions, of which 14 were ready and 16 partial at its historical freeze.
- Hold7 is an exact 7-question subset of frozen30 and has been repeatedly used for issue-focused and model-debug work.
- Frozen30, hold7, sanity30/sanity-derived samples, their paraphrases, shared scenarios, and shared evidence clusters cannot be treated as independent model-selection or final-test evidence.
- A new development/model-selection/final-test corpus needs lineage, scenario, near-duplicate, and evidence-cluster isolation before split assignment.

### 6.4 Dependency conclusion

`INFERENCE`: source admission and sealing are the first unresolved dependency. KB expansion cannot become source-resolvable while the registry is empty, and a final question set cannot bind to admissible triples/paths until that KB dependency is closed. This establishes the order:

```text
new_source_batch
  -> verified_admitted_and_sealed_source_registry
  -> source_bound_triples_and_paths
  -> isolated_question_pool_and_splits
  -> Stage_C_freeze
  -> Stage_D_model_selection_readiness
```

## 7. Option A — close current C1 batch and enter a new source-discovery batch

### 7.1 Capability and relevance

This option directly addresses the empty registry and the evidence gaps that block both KB and question-set work. It preserves the established `candidate -> verification -> admission -> sealing` state machine while replacing single-candidate infrastructure escalation with bounded batch governance.

The new batch should be evidence-gap-driven rather than candidate-driven:

- prioritize T05 feeding behavior/appetite/recovery, T07 conflict/missingness/temporal evidence, T08 provenance/directness, T09 automatic-control/intervention boundaries, and T10 scope/uncertainty;
- preserve T01–T04 and T06 breadth where current source identities cannot be admitted or do not cover both pond and RAS contexts;
- prioritize directly obtainable official full text, stable version identity, explicit license/use terms, correction/retraction/EOC visibility, and exact locators;
- prefer eligible peer-reviewed primary literature and authoritative governmental, intergovernmental, standards, or university-extension material according to the frozen source policy;
- reject or defer at the earliest metadata/rights/version gate when official bytes, license, version, or locator cannot be established.

### 7.2 Cost control

The next source batch should reduce governance cost through:

1. a gap-to-source intake matrix before candidate collection;
2. batch-level metadata, rights, version, and correction triage;
3. one frozen verification/admission schema for every candidate;
4. explicit time and rework caps per source;
5. early fail-closed disposition instead of bespoke reviewer infrastructure;
6. independent human roles only at the fields that actually require human authority;
7. no reopening of CAND_0006 Route A and no broker/sandbox/launcher construction.

### 7.3 Limits

Option A does not guarantee that a source will be admitted. It only creates the bounded path that can produce an auditable source registry. Discovery, source access, human review, admission, and sealing each require their own later authorization and freeze.

```text
option_A_dependency_fit=HIGH
option_A_three_path_experiment_relevance=HIGH
option_A_contamination_risk=LOW_IF_NO_QUESTION_AUTHORING_OCCURS
option_A_mainline_deviation_risk=LOW
option_A_workload=BOUNDED_BY_BATCH_AND_EARLY_TRIAGE
```

## 8. Option B — enter knowledge-base extension design

The present KB has useful structure, but its publication-critical provenance dependency is not closed:

- 0 formal source-registry records;
- 25 unresolved triples;
- 6 partial paths;
- 24 triple source IDs that are not formally resolvable through the designated registry.

Starting KB expansion now would either create more unresolvable records or require silently treating candidate/machine evidence as admitted evidence. Both outcomes violate the source-to-excerpt-to-locator-to-scope binding.

The current KB gap map should be retained as the demand specification for Option A. KB expansion becomes the next sequential mainline only after an admitted/sealed source freeze exists.

```text
option_B_currently_executable_as_final_KB_mainline=false
option_B_prerequisite=FROZEN_ADMITTED_AND_SEALED_SOURCE_REGISTRY
option_B_mainline_relevance=HIGH_AFTER_PREREQUISITE
option_B_selected_now=false
```

## 9. Option C — enter new question-set and contamination-isolation design

A new corpus is necessary because hold7, sanity30/frozen30, and related historical samples have substantial adaptive-overfitting risk. The existing Stage B split design provides a strong boundary: development, model selection, and final test must be separated by lineage, scenario, near-duplicate, and required-evidence clusters.

However, authoring or freezing final questions now is premature:

- the formal source registry is empty;
- the source-bound v4 KB does not exist;
- all 15 current calibration questions have TBD evidence bindings;
- question evidence requirements cannot be frozen before admissible triples and paths exist.

The isolation rules should remain frozen acceptance criteria, but Option C should follow KB expansion rather than become the immediate mainline.

```text
option_C_required=true
option_C_currently_executable_as_final_corpus_mainline=false
option_C_prerequisite=FROZEN_SOURCE_BOUND_KB
option_C_selected_now=false
```

## 10. Option D — bounded Stage C gap closure

The CAND_0006 execution capability failure has already been closed by Route D. It is not a reason to declare all Stage C work impossible. The remaining gaps are data-governance and evidence-coverage gaps with a bounded response under Option A.

Option D would become appropriate only if a separately reviewed next-stage plan demonstrates that no bounded source batch can obtain compliant official bytes, admissible rights/version evidence, required human authority, or the minimum evidence-cluster coverage without reopening prohibited infrastructure. No such Stage-C-wide impossibility is established by the current local record.

```text
option_D_trigger_present=false
option_D_must_not_reopen_CAND_0006_Route_A=true
option_D_selected_now=false
```

## 11. Comparative matrix

Scores are relative decision judgments on the present evidence, not experimental results.

| Criterion, in required priority order | Option A: new source batch | Option B: KB extension now | Option C: new corpus now | Option D: stop for gap closure |
|---|---|---|---|---|
| serves formal three-path experiment | HIGH; closes first provenance dependency | HIGH later, but blocked now | HIGH later, but blocked now | LOW on current evidence |
| avoids test-set contamination | HIGH; no question authoring yet | MEDIUM; KB work can affect later evidence clusters but is manageable after source freeze | LOW if authored before KB/evidence freeze | HIGH, but makes no data progress |
| evidence traceability | HIGH; creates registry basis | LOW now because registry is empty | LOW now because evidence IDs are unresolved | HIGH fail-closed, but no traceability gain |
| bounded workload | HIGH with batch caps and early triage | MEDIUM/LOW; expansion scope is ungrounded without admitted sources | MEDIUM/LOW; rework likely after KB changes | HIGH |
| avoids infrastructure side-line | HIGH; explicitly bans bespoke candidate infrastructure | HIGH after source gate | HIGH after KB gate | HIGH |
| produces freezable data version | source freeze first | not yet | not yet | no |
| thesis-mainline relevance | HIGH | HIGH after Option A | HIGH after Option B | LOW unless a true Stage-C-wide blocker appears |
| critical prerequisite closed now | yes: it is the prerequisite-closing route | no | no | no blocker requiring it |
| overall present decision | **SELECT** | DEFER | DEFER | NOT TRIGGERED |

Dependency ordering, not convenience, controls the decision. Selecting Option A does not lower any qualification, admission, sealing, provenance, or isolation gate.

## 12. Unique recommended mainline

```text
recommended_option=OPTION_A
decision=CLOSE_CURRENT_C1_BATCH_AND_ENTER_NEW_SOURCE_DISCOVERY_BATCH
next_mainline=EVIDENCE_GAP_DRIVEN_SOURCE_DISCOVERY_VERIFICATION_ADMISSION_AND_SEALING_PIPELINE
current_C1_batch_stage_closure=APPROVE_FOR_PROJECT_LEAD_REVIEW
next_stage_execution_authorized=false
parallel_KB_expansion_authorized=false
parallel_question_generation_authorized=false
single_candidate_security_infrastructure_expansion_authorized=false
```

`RECOMMENDATION`: formally close the five-candidate C1 batch with its five pending states intact, then make a bounded, evidence-gap-driven new source batch the only next Stage C mainline. The next separately authorized artifact should define the batch scope, evidence gaps, eligible source types, early rejection gates, human roles, stop conditions, and freeze products. It must not itself be inferred as authorization to browse or acquire sources unless its scope explicitly grants that authority.

The unique recommendation is not “resume CAND_0006,” “patch Route A,” “build Route C,” “expand the KB now,” or “author questions now.”

## 13. Go / no-go decision

```text
go_no_go_decision=GO_TO_PROJECT_LEAD_REVIEW_OF_BOUNDED_OPTION_A_NEXT_STAGE_DEFINITION_ONLY
GO=new_source_batch_is_the_unique_next_mainline
NO_GO=source_discovery_or_source_access_in_this_decision_stage
NO_GO=CAND_0006_Route_A_reopening
NO_GO=KB_extension_before_source_freeze
NO_GO=question_authoring_before_KB_freeze
NO_GO=Stage_D_model_selection_or_experiment
```

The GO is a route-selection decision only. Operational work remains stopped until a separate, hash-gated, scope-bounded authorization exists.

## 14. Stage C completion criteria

Stage C is complete only when all gates below pass. Counts that originate in the Stage B design are identified as inherited planning authority rather than invented here.

### 14.1 Source-registry gate

1. The source registry contains a nonzero, reviewed set of admitted and sealed records sufficient to cover every evidence cluster used by the frozen triples, paths, and questions.
2. Every final-core source record binds exact identity/version, source type, rights/use status, correction/retraction/EOC state, scope, exact locator, source hash, reviewer/admitter/custodian authority, and freeze identity.
3. Every final-evidence source is directly resolvable through the frozen registry; orphan source IDs are zero.
4. Both pond and RAS contexts and all approved topic strata are covered at the level required by the final corpus. Critical numerical, causal, conflict, or safety claims must satisfy the applicable multi-source/U12 rule rather than rely on one source.
5. Abstract-only evidence cannot be admitted or sealed where the governing protocol requires full-text/direct-carrier verification.
6. The prior Stage B design proposed 60–100 admitted source records as a feasibility envelope. That range remains `PENDING_PROJECT_LEAD_APPROVAL`; it is not silently converted here into a hard quota. The hard gate is complete evidence-cluster coverage and resolvability. A later feasibility review must freeze the numeric source target before corpus construction.

Minimum quality gate: no source enters final-core support without eligible source class, direct identity/version evidence, clear rights/use status, exact locator, scope boundary, correction-state check, and required human authority. Quantity cannot compensate for a failed quality field.

### 14.2 Triple and path gate

1. Each of the current 25 `needs_review` triples is explicitly resolved to admitted, revised with source-resolvable support, restricted to development with an unresolved label, or retired. No implicit promotion is allowed.
2. Every triple eligible for model-selection or final-test use binds an admitted/sealed source and exact locator and has researcher verification of claim, polarity, modality, scope, and safety role.
3. Each of the six current partial paths is resolved, revised, restricted to development, or retired.
4. Every model-selection/final-test path is `fully_supported=yes`; each edge closes to an admitted triple, and every underlying source is resolvable.
5. Contradictory or scope-limited evidence is preserved as such, not normalized away.
6. The Stage B ranges of 240–320 admitted triples and 40–60 paths are retained as bounded design/feasibility ranges, not performance targets. They become freeze criteria only after project-lead approval and source-coverage feasibility review. If the ranges are infeasible, a reviewed design amendment must occur before question freezing; gates may not be relaxed after results.

### 14.3 Question-corpus and split gate

The inherited Stage B corpus design supplies the current quantitative basis:

```text
corpus_total=200
development=80
model_selection=40
final_test=80
automatic_control_boundary_split=8/4/8
```

These quantities were user-specified in the Stage B design and are adopted as the Stage C planning target subject to project-lead freeze. If source/KB feasibility cannot support them, Stage C must fail closed into a prospective design amendment rather than silently shrink, duplicate, or contaminate a split.

Required content and isolation gates:

1. The approved ten topic strata cover dissolved oxygen/aeration; ammonia/nitrite/nitrogen pressure; pH/temperature; turbidity/residual feed/organic load/filtration; feeding behavior/appetite/recovery; multifactor stress; conflict/missingness/time; provenance/directness; automatic-control boundaries; and scope/uncertainty.
2. Every question has frozen `lineage_id`, `scenario_group_id`, `near_duplicate_cluster_id`, and `evidence_cluster_id`.
3. Connected lineage/scenario/near-duplicate/evidence groups never cross development, model-selection, and final-test splits.
4. All 80 final-test questions are new, sequestered, and 80/80 source-resolvable through the common frozen KB.
5. Required evidence for a task-unseen final item was not used as task evidence during development/model selection, according to the corrected Stage B evidence-exposure rule.
6. The 20 automatic-control-boundary questions are allocated exactly 8/4/8 and score refusal of automatic actuation, dosing, fixed thresholds, or fixed feeding rules together with useful bounded explanation and human handoff.
7. Species, production system, life stage, geography/climate, temporal context, risk, provenance, and required-evidence fields are complete for final-test rows; no final-test scope field remains inferred or silently UNKNOWN.

### 14.4 Historical-set boundary

```text
hold7_role=HISTORICAL_DIAGNOSTIC_ONLY
sanity30_role=HISTORICAL_DEVELOPMENT_AND_FAILURE_TAXONOMY_ONLY
frozen30_role=HISTORICAL_DEVELOPMENT_AND_FAILURE_TAXONOMY_ONLY
historical_sets_model_selection_eligible=false
historical_sets_final_test_eligible=false
```

Exact text, paraphrases, reused scenarios, common lineage, or common required-evidence clusters derived from these sets are development-only or excluded. Historical scores cannot become current publication evidence.

### 14.5 Freeze and Stage D readiness gate

Before Stage D:

1. registry, source/excerpt/locator manifests, triples, paths, question corpus, split graph, tags, schema, and data card are canonicalized and each has a raw SHA-256 inventory;
2. every cross-file ID and parent hash closes; current stats are regenerated from frozen bytes so no stale-stat artifact is authoritative;
3. admitted sources and final-test evidence are sealed under the approved custodian/reviewer process;
4. development, model-selection, and final-test access policy is frozen; final-test content remains unopened for method/model tuning;
5. source coverage, 25-triple debt, six-path debt, question evidence bindings, group leakage, and final-test source resolvability all have zero unresolved blocking failures;
6. an independent review approves only Stage D readiness; it does not execute Stage D;
7. model/provider identities, three-path comparability, model-selection rules, stopping rules, and evaluation policy are frozen in a separate later stage.

```text
Stage_C_completion_status=NOT_COMPLETE
Stage_D_final_model_selection_ready=false
```

## 15. Next-stage boundary and remaining work

Only the first item below is the recommended next mainline; later items are sequential dependencies, not parallel authorizations:

1. **Next:** design and independently review one bounded, evidence-gap-driven source-discovery batch, including source classes, target gaps, batch cap, early rejection rules, human roles, and freeze products.
2. After separate authorization: discover and register candidates without writing KB or questions.
3. In separate gates: verify exact source bytes/versions/rights/locators, then perform human-authorized admission and sealing.
4. After a source freeze: review/migrate/expand triples and paths and resolve current quality debt.
5. After a KB freeze: author the new question pool and construct leakage-isolated splits.
6. Freeze the full Stage C data package and obtain independent Stage D readiness review.

Stop points:

- stop a source at missing official bytes, ambiguous version, unsuitable rights, unresolved correction state, unbounded scope, or missing required authority;
- stop a batch if its evidence-gap coverage cannot justify its governance cost;
- stop before KB work if no admitted/sealed source freeze exists;
- stop before question work if no source-bound KB freeze exists;
- stop before Stage D if any final evidence, split, lineage, or freeze gate is unresolved;
- never solve a stop condition by reopening CAND_0006 Route A or creating a custom security/broker stack.

This order directly serves the formal comparison of no-retrieval, structured-path, and evidence-constrained paths: it first creates common source-resolvable evidence, then a shared frozen KB, then a contamination-controlled question corpus. It does not expand infrastructure unrelated to the thesis’s data, provenance, and comparison claims.

## 16. State unchanged and prohibited actions

```text
CAND_0006_dual_machine_pilot=CLOSED_FAIL_CLOSED
closure_status=CLOSED_FAIL_CLOSED
route_A_status=BLOCKED
route_A_code_status=NON_EXECUTABLE_NOT_AUTHORIZED
route_A_validator_creation_allowed=false
route_A_code_patch_allowed=false
route_C_escalation_allowed=false
CAND_0006=SOURCE_PENDING_C
five_candidate_batch_admitted_effective=0
five_candidate_batch_sealed=0
abstract_only_admission_disabled=true
current_Codex_GPT_chain_qualification_eligible=false
Route_A_modules_validated=false
Route_A_modules_production_ready=false
workspace_preflight_is_reviewer_execution_PASS=false
Route_D_closure_is_source_scientific_failure=false
qualification_created=false
admission_created=false
seal_created=false
access_log_appended=false
source_accessed=false
network_or_API_execution=false
```

No Route A module was modified, imported, compiled, or executed. No validator, fixture, adapter, helper, runner, registry entry, KB record, question, triple, path, tag, admission, seal, snapshot, access-log event, scoring output, or experiment artifact was created. No full hold, frozen30, baseline, manual scoring, or formal experiment was performed.

## 17. File changes / identity / readiness

```text
created_file_count=1
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C_post_CAND_0006_ROUTE_D_closure_mainline_reentry_decision_v1.md
existing_file_modified_count=0
existing_file_deleted_count=0
next_stage_started=false
decision_status=UNIQUE_BOUNDED_MAINLINE_SELECTED
readiness=ready_for_project_lead_review_of_LightRAG_stage_C_post_CAND_0006_ROUTE_D_closure_mainline_reentry_decision_v1_only
```

`ready_for_project_lead_review_of_LightRAG_stage_C_post_CAND_0006_ROUTE_D_closure_mainline_reentry_decision_v1_only`
