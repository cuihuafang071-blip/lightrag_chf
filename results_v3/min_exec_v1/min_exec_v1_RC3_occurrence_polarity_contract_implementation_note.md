# RC3 occurrence-polarity contract implementation note

## 1. Stage

Stage: `RC3_occurrence_polarity_contract_bounded_implementation_only`.

This note records an implementation precondition failure. No source was modified and no execution, test, replay, dry-run, provider call, or Git write was performed.

## 2. Files inspected

- `results_v3/min_exec_v1/min_exec_v1_RC3_occurrence_polarity_bounded_design_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_RC2_fresh_hold7_API_observation_issue_classification_and_stage_closure_decision.md`
- `results_v3/min_exec_v1/min_exec_v1_RC2_fresh_hold7_API_observation_artifact_review.md`
- `results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md`
- `semantic_boundary_taxonomy.py`
- `evidence_constrained_explanation_controller_v1.py`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

## 3. Version-gate precondition result

First mismatch: `version_gate_not_available_without_cross_surface_change`.

The shared `classify_action_occurrences` entry point currently accepts only `text`, `field`, and `claim_unit_id`. It has no acceptance-contract, taxonomy-contract, or classifier-version input that can distinguish an RC3 evaluation from RC2 behavior.

The controller has explicit acceptance-contract routing only for RC1 and RC2. Its RC2 path calls `classify_action_occurrences(unit.text, field=unit.field, claim_unit_id=unit_id)` without a version argument. The runner selects RC1 or RC2 risk/controller paths and similarly has no existing RC3 path or version propagation. Therefore a taxonomy-only classifier behavior change would silently alter the existing RC2 path rather than be explicitly RC3-gated.

Adding an RC3 version input or an RC3 dispatch route requires a controller and/or runner change, which is outside the sole allowed source file. The approved bounded contract requires explicit version gating and RC1/RC2 preservation, so changing `semantic_boundary_taxonomy.py` alone is not authorized.

## 4. Exact code surface modified

None. `semantic_boundary_taxonomy.py` was not modified.

## 5. Contract activation logic

No activation logic was implemented. The inspected RC2 classifier already receives field and ClaimUnit context and has authoritative action literal, missing predicate, and semantic-clause mechanisms. A future RC3 implementation could use those authorities to assess a `missing_edges` same-sentence coordinated missing-evidence continuation, but it first needs an explicit RC3 version to reach that behavior without changing RC2.

## 6. Contract refusal logic

No refusal logic was implemented. The required future refusal conditions remain unchanged: cross-sentence/punctuation boundaries; contrast or concession; recommendation, obligation, command, or management assertion; a new subject or independent positive predicate; mixed concession plus action; and an unparseable connector must retain the ordinary hard result.

## 7. Audit fields added or reused

No fields were added or changed. Existing occurrence audit fields include literal and clause spans, field, ClaimUnit ID, polarity, hard status, and reason. The approved RC3 design additionally requires predicate, connector, literal, and sentence span audit for any future activation/refusal; adding that versioned audit without a version gate would also risk changing RC2 audit semantics.

## 8. RC1/RC2 compatibility preservation

RC1 and RC2 source behavior is preserved because no source changed. A taxonomy-only change would not satisfy this section: the controller currently imports the RC2 polarity classifier version and invokes the shared classifier on its RC2 path, while the runner also calls the shared classifier for the RC2 risk surface. There is no existing RC3 routing boundary to contain a new behavior.

## 9. Protected-sample invariants

No protected behavior changed. The following remain required for any future authorized cross-surface version-gating design:

- P30_NEW_04 genuine positive management action remains hard/blocking.
- QV3_013 independent missing-edge, promotion, adjacent-drift, unlicensed-composition, and genuine-action blockers remain.
- QV3_019 genuine management action and independent citation/typed/relation blockers remain.
- P30_NEW_05 primary-substitution, trace, adjacent/conflict, and genuine-action guards remain.
- P30_NEW_01 and QV3_006 retain independent typed, missing-edge, or disclosure blockers.
- Citation, structure, typed, relation, scope, attachment, acceptance, and automatic-control contracts remain untouched.

## 10. Static inspection findings

- The RC2 occurrence classifier is shared and field-aware, not sample-ID-based.
- The controller's RC2 path is explicitly selected by `final_method_rc2_acceptance_contract_v1`; unsupported contract versions raise an error.
- The runner propagates only RC1 versus RC2 selection to its controller call and RC2 risk detector selection.
- A new RC3-only result cannot be selected through the inspected existing signatures.
- No tests were executed; this note reports no inferred test outcome.

## 11. First mismatch

`version_gate_not_available_without_cross_surface_change`

Stopping at this point complies with the requirement not to extend the modification surface. No attempt was made to emulate a gate from field text, sample ID, a fixed Chinese sentence, or an implicit global taxonomy version.

## 12. Readiness decision

`RC3_occurrence_polarity_implementation_not_completed_stop`

Before an implementation can be reconsidered, a separately authorized design must define an explicit RC3 contract-routing surface that preserves RC1 and RC2 behavior. That work is not authorized in this stage.
