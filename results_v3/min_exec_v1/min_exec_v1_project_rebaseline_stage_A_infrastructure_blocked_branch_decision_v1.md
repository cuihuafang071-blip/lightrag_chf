# LightRAG Stage A infrastructure blocked-branch decision v1

## 0. Stage, scope, and decision

- Stage: `LightRAG_project_rebaseline_stage_A_infrastructure_blocked_branch_decision_only`.
- Scope: design-decision record only. No code, data, or historical artifact was modified, deleted, moved, repaired, replaced, or overwritten.
- Frozen decision: `decision=A3_defer_persistence_validator_branch_pending_final_method_architecture`.
- This record freezes a dependency decision, not an execution authorization.

## 1. Entry gate and frozen evidence

The sole output path was absent before the first write. All five required frozen inputs matched their required raw SHA-256 identities exactly.

| Frozen input | Exact path | Required and measured raw SHA-256 | Gate |
|---|---|---|---|
| rebaseline report | `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_state_inventory_and_master_experimental_roadmap_v1.md` | `bd5114bb450956b9a5e33b3ba6a5a25da8faa2b69a7738b6b2ada0f9c2727446` | MATCH |
| validator complete static review v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_complete_static_review_v2.md` | `6e1379c3a951f81eed47ddfec65b9be26a32e5db29591b28ca2ecf597765dec8` | MATCH |
| blocked validator, C11 | `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py` | `aa52e112e69ce4576841e0bf53914dc5cceea42ed34fcade241e2fb1a58a4d4b` | MATCH |
| persistence module, C10 | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` | MATCH |
| runner, C03 | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | MATCH |

The complete static review establishes two deterministic blockers:

- B1: the 99-entry observation plan carries outcome-semantic `visibility_variant` values, and `_derive_visible_prefix()` uses the plan/case selection to choose fixed observed labels after checking the preselected pattern. The observed visibility value is therefore not independent; aggregate PASS could consume an expected-to-observed self-certification channel.
- B2: central capture is marked attempted before capture completes. If visibility capture raises after lifecycle state was read, the fallback discards that available partial actual state and emits null lifecycle fields, so first-failure reporting is not contract-complete.

Therefore C11 remains blocked and C10 has no executable no-API validation result.

## 2. Stage A three-option comparison

| Option | Meaning | Current benefit | Current cost/risk | Stage A disposition |
|---|---|---|---|---|
| A1 | Repair the current validator under a new design | Could preserve the current persistence approach and eventually test its runtime semantics | Prematurely fixes validation architecture before the final method, execution cell, and durability requirements are frozen; would keep B1/B2 work on the near-term critical path | Not selected; no repair is authorized now |
| A2 | Abandon the persistence-validation branch and remove persistence from formal-experiment scope | Immediately removes the blocked branch and its future validation burden | Permanently narrows final-method options before interruption recovery, partial-result handling, exactly-once behavior, and artifact-integrity needs are known | Not selected; persistence is deferred, not abandoned |
| A3 | Defer the persistence-validator branch pending final method architecture | Preserves C10/C11 and their audit history while removing the blocked branch from the Stage B, C, and D near-term critical path | Requires an explicit Stage E re-entry decision and, if repair/replacement is chosen, a complete new assurance chain | **Selected and frozen** |

## 3. Decision and rationale

`decision=A3_defer_persistence_validator_branch_pending_final_method_architecture`

A3 is selected because the current blocker concerns a deferred persistence-validation branch, while Stage B dataset/knowledge-base audit and extension design, Stage C data/knowledge implementation and freeze, and Stage D model-selection protocol design do not require persistence runtime execution. Deferral preserves the frozen source, validator, negative findings, and audit lineage without allowing B1/B2 to block those design dependencies.

A1 is not chosen now because the final method architecture, final execution cell, and persistence requirements are not yet frozen. A2 is not chosen because the same missing requirements prevent a defensible permanent removal decision. A3 preserves all later choices without claiming that the current branch is valid.

For Stages B, C, and D, a non-persistence experimental route is only a planning and dependency boundary. It does not approve the current runner, any historical wrapper, or any non-persistence execution.

## 4. Frozen current-state table

| Asset or evidence | Frozen current state | Explicitly not established |
|---|---|---|
| C03 current runner | Current reusable final-method candidate; modified versus Git HEAD; identity frozen at `dacd21c...`; not execution-authorized | Not a frozen final method; not approved to run |
| C04 controller | Reusable controller candidate; modified versus Git HEAD; not frozen for formal experiment and not execution-authorized | Not a final controller contract; no formal-experiment readiness |
| C10 persistence module | `status=source_static_reviewed_runtime_validation_UNKNOWN`; corrected frozen source with static-review evidence only | Must not be described as no-API validated, execution-ready, or durable in practice |
| C11 validator | `status=blocked_not_executable`; `blockers=B1,B2`; `execution_authorized=false` | Not runnable, passed, repaired, or authorized |
| C12 historical prospective wrapper | Historical wrapper; does not import C10 and is not the persistence-enabled execution chain | Not a validated replacement and not approved to run |
| hold7 / D10 | Repeatedly used diagnostic pressure set with severe adaptive-overfitting risk; historical results are negative or mixed | Not an independent holdout, final test, or hold7 PASS |
| frozen30 / D09 | Historical development/model-debug/model-observation set; bytes frozen as historical authority | Not an independent final test and not newly authorized for use |
| historical runner/controller results | Preserved immutable provenance, including negative/mixed observations and bounded historical evidence | No historical PASS is inherited as current readiness; no causal or generalization claim is created |
| RC3 v4 replay | Counterfactual controller replay of immutable RC2 provider output passed 7/7 under its recorded narrow wording | Not a fresh provider/model observation, provider acceptance, hold7 PASS, or stability result |
| minimal-execution result/log corpus | Historical artifacts whose API/dry-run mode is `UNKNOWN` where the schema lacks an authoritative discriminator | Not ledger-grade causal evidence and not an authorization basis |

No status in this table supersedes the rebaseline report. Current runner, controller, persistence, validator, hold7, frozen30, and historical-result interpretations remain exactly bounded by that report.

## 5. Deferred branch disposition and Stage E re-entry

The persistence-validator branch is removed from the near-term critical path of Stage B, Stage C, and Stage D. Dataset/knowledge-base audit, dataset/knowledge-base extension design and later separately authorized implementation, and model-selection protocol design do not depend on C10/C11 runtime operation.

Persistence may be reconsidered only at Stage E. Minimum re-entry conditions are all of the following:

1. the dataset and knowledge base are frozen;
2. the final model is selected and frozen;
3. the final method and exact execution cell are explicit;
4. interruption recovery, partial-result retention, exactly-once semantics, and artifact-integrity requirements are frozen.

Stage E must make a fresh, explicit choice among exactly these alternatives:

1. `repair current branch`;
2. `bounded simpler replacement`;
3. `remove persistence from final execution scope`.

No Stage E choice is inherited automatically from A3, C10, C11, a historical wrapper, a prior static review, or a non-persistence planning route.

If Stage E chooses repair or replacement, that branch still requires its own complete and independently gated sequence:

`design -> implementation -> static review -> no-API validation`

The current B1/B2 failure result and audit history must not be skipped, erased, reclassified as PASS, or treated as satisfied by a replacement.

## 6. Preservation and non-action decision

This task does not repair, revert, delete, move, overwrite, or otherwise change C10, C11, C03, C04, C12, or any historical artifact. The complete audit chain, including B1/B2 and the failed-stop validator review, remains intact.

## 7. Current prohibitions

A3 is not approval to run the current runner, controller, persistence module, validator, historical wrapper, harness, or a non-persistence route. The following remain prohibited:

- validator, runner, controller, wrapper, case, test, harness, dry-run, replay, retry, repair, failure-injection, persistence, or API/provider/network execution;
- any Qwen2.5 hold7 observation;
- full hold, hold7, hold5, frozen30, baseline, or three-path execution;
- data expansion implementation, including adding or modifying any question, triple, path, source, or tag;
- model selection execution, manual scoring, or statistical execution;
- fixing B1/B2 or changing C10/C11 and their audit chain;
- treating any historical result, wrapper, replay, static review, or non-persistence route as execution authorization.

## 8. Unique next stage

The next and only stage that may be approved is:

`LightRAG_stage_B_dataset_knowledge_base_audit_and_extension_design_only`

Stage B is design-only. It must not add or modify any question, triple, path, source, or tag; must not select or run a model; and must not execute an API, runner, validator, harness, retrieval, generation, or data-expansion implementation.

Before Stage B can freeze its design, the user must decide at least:

- research claim and study scope;
- target species and aquaculture/farming system scope;
- target sample sizes and partition roles;
- expert availability, qualifications, review load, and adjudication conditions;
- source-admission, provenance, quality, recency, rights, and exclusion rules;
- budget and any constraints that materially affect the audit/extension design.

No Stage C, D, E, F, G, or H implementation or execution is authorized by this record.

## 9. File-change inventory

Created by this task, and only this file:

`results_v3/min_exec_v1/min_exec_v1_project_rebaseline_stage_A_infrastructure_blocked_branch_decision_v1.md`

Existing files modified: none.

Existing files deleted, moved, replaced, repaired, reverted, or overwritten: none.

Code files changed: none. Data files changed: none. Historical artifacts changed: none.

## 10. Verification and identity

Only output-absence checking, raw SHA-256 checks, frozen-file reading, and exact-path read-only Git status/diff inspection were used. No AST, compile, import, code execution, validator/test/harness execution, API/network operation, environment/secret read, or data operation was performed.

Directly embedding a file's final raw SHA-256 inside the same raw bytes is circular. The final raw SHA-256 is therefore reported out of band in the final handoff after this file is frozen. The reproducible in-file identity below is computed by replacing the 64 hexadecimal characters after `normalized_self_sha256=` with 64 ASCII zeroes and hashing the resulting final UTF-8 bytes.

`normalized_self_sha256=665d1c898444ecc916a2656e7056c0bb8391cff9d066a77b06e1ca3514cd1586`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 11. Readiness

`ready_for_LightRAG_stage_B_dataset_knowledge_base_audit_and_extension_design_only`
