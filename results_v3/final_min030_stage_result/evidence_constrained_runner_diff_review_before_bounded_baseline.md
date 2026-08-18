# Evidence-constrained Runner Diff Review Before Bounded Baseline

## 1. Phase and Scope

Current phase: `evidence-constrained runner diff review before bounded baseline only`.

This review statically examines the local diff in `run_evidence_constrained_path_tests_v3.py` to decide whether it can be accepted as the evidence-constrained runner state for a future bounded baseline comparison. This is not baseline execution, not evidence-constrained execution, not no-retrieval execution, not structured-path execution, not API execution, not dry-run, not 3-run stability testing, not manual scoring, not full hold, not frozen30, and not code modification.

This review does not authorize baseline execution. Even if the runner state is accepted, future execution still requires separate explicit user authorization.

## 2. Files / Commands Inspected

Read-only inspection covered:

- `results_v3/final_min030_stage_result/worktree_review_before_bounded_baseline_execution.md`
- `results_v3/final_min030_stage_result/bounded_baseline_pre_execution_final_review.md`
- `results_v3/final_min030_stage_result/bounded_baseline_comparison_instruction.md`
- `results_v3/final_min030_stage_result/v3_4_D_static_inspection.md`
- `results_v3/final_min030_stage_result/v3_4_FR3_bounded_implementation_note.md`
- `results_v3/final_min030_stage_result/v3_4_FR4_static_inspection.md`
- `results_v3/final_min030_stage_result/v3_4_FR5_bounded_dry_run_inspection.md`
- `results_v3/final_min030_stage_result/v3_4_FR6_bounded_api_observation_inspection.md`
- `results_v3/final_min030_stage_result/v3_4_H_phase_closure_partial_negative_observation.md`
- `results_v3/final_min030_stage_result/baseline_minimal_cli_safety_patch_static_inspection.md`
- `run_evidence_constrained_path_tests_v3.py`
- `git status --short`
- `git diff --stat -- run_evidence_constrained_path_tests_v3.py`
- `git diff -- run_evidence_constrained_path_tests_v3.py`
- targeted read-only `rg` and `sed` checks for argparse flags, v3.4 skeleton/template logic, audit fields, semantic detector, evidence-control logic, `load_dotenv`, `require_env`, and output serialization

No `.env`, API key, base_url, token, secret, credential file, or secret value was read or output.

## 3. Diff Overview

Diff stat for `run_evidence_constrained_path_tests_v3.py`:

- `1 file changed, 483 insertions(+), 6 deletions(-)`.

Observed diff type:

- Contains `--skip-dotenv`: yes.
- Contains guarded dotenv loading with `if not args.skip_dotenv: load_dotenv()` before `require_env()`: yes.
- Contains v3.4 skeleton/template flag `--v3-4-use-conservative-skeleton-template`: yes.
- Contains v3.4 audit dataclass and audit result fields: yes.
- Contains v3.4 conservative skeleton/template selection logic: yes.
- Contains v3.4 generation-time prompt construction changes: yes.
- Contains v3.4 final answer structure changes: yes.
- Contains v3.4 dry-run placeholder behavior: yes.
- Contains answer output / serialization changes: yes, conditional on `v3_4_use_conservative_skeleton_template`.
- Contains detector relaxation: no evidence found; prior v3.4 static inspections explicitly report no detector relaxation.
- Contains evidence-control weakening: no evidence found; prior v3.4 static/API inspections report evidence-control checks preserved.
- Contains scoring/manual scoring change: no evidence found; manual scoring remains unauthorized.

The diff is behavior-relevant for the evidence-constrained path when the v3.4 flag is enabled. It is not a trivial CLI-only patch.

## 4. Mapping to v3.4 Reviewed Artifacts

### `v3_4_D_static_inspection.md`

Covered diff elements:

- Original v3.4 conservative skeleton/template implementation in `run_evidence_constrained_path_tests_v3.py`.
- `--v3-4-use-conservative-skeleton-template` default-off flag.
- `V34SkeletonTemplateAudit`.
- v3.4 five-field skeleton.
- protected hold7 trigger conditions.
- prompt insertion before generation.
- post-generation audit rather than rewrite.
- conditional v3.4 output serialization.
- preservation of strict re-gating.
- no detector relaxation.
- no evidence-control weakening.

Not covered there:

- Later FR3 neutral wording revision.
- Later `--skip-dotenv` addition.

### `v3_4_FR3_bounded_implementation_note.md`

Covered diff elements:

- Narrow v3.4 generation-time wording neutralization revision.
- `V34_NEUTRAL_ACTION_CATEGORY_RULES`.
- tighter v3.4 sample-type requirements for ammonia-management, water-exchange/recovery, filtering-maintenance, pH-health/stress, and conflict-boundary guards.
- final answer structure wording alignment with neutral-category requirements.
- preservation of detector severity, P0/P1/P2 priority, evidence ID extraction, blocked-ID checks, primary evidence checks, adjacent evidence checks, retrieval/rerank, triples, paths, questions, source tags, historical outputs, and env/secret behavior.

Not covered there:

- Later baseline-specific `--skip-dotenv` review.

### `v3_4_FR4_static_inspection.md`

Covered diff elements:

- Static inspection of FR3 wording-neutralization implementation.
- Confirmation that v3.4 flag remains opt-in.
- Confirmation that default-off path remains structurally protected.
- Confirmation that v3.4 metadata output remains conditional on the v3.4 flag.
- Confirmation of no changes to semantic detector severity, P0/P1/P2 priority, `detect_chinese_forbidden_semantic_risks`, `_semantic_priority_for_term`, evidence ID extraction, allowed IDs, blocked IDs, primary evidence checks, adjacent evidence checks, evidence hallucination handling, invalid evidence ID handling, `build_v3_2_gate_status`, or strict re-gating.

Not covered there:

- Baseline instruction-level decision about using v3.4 only for hold7.

### `v3_4_FR5_bounded_dry_run_inspection.md`

Covered diff elements:

- Structural routing of fixed hold7 samples into the v3.4 skeleton path.
- v3.4 skeleton triggering 7/7 in the bounded hold7 dry-run.
- protected sample guard triggering 7/7.
- five-field placeholder output and v3.4 audit serialization.
- FR3 neutral wording rules present in generated prompt text.
- no detector/evidence-control modification during FR5.

Boundary:

- FR5 was a historical no-API dry-run artifact. It does not prove real model quality or semantic-boundary success.

### `v3_4_FR6_bounded_api_observation_inspection.md`

Covered diff elements:

- Single bounded hold7 API observation with v3.4 skeleton enabled.
- v3.4 skeleton enabled 7/7 and protected guard triggered 7/7.
- corrected five-field skeleton 7/7.
- v3.4 audit sections serialized.
- evidence-control preserved in that observation: invalid IDs 0, hallucination 0, blocked IDs in prompt 0, missing primary evidence 0, adjacent evidence substitution 0.
- semantic-boundary remained mixed: 5/7 pass, 2/7 fail.

Boundary:

- This does not prove stability, hold7 pass, semantic-boundary solution, or manual-scoring readiness.

### `v3_4_H_phase_closure_partial_negative_observation.md`

Covered interpretation:

- v3.4 is closed as partial improvement / negative-stress observation.
- skeleton structure is structurally effective.
- evidence-control is stable in bounded observations but not a full-hold claim.
- semantic-boundary remains unresolved and not stable.
- v3.4-G, manual scoring, full hold, frozen30, and baseline execution are not authorized by v3.4 closure.
- v3.4 should be interpreted as improved structure/auditability, not as hold7 pass or semantic-boundary success.

### Coverage conclusion

The behavior-changing v3.4 diff is covered by the prior v3.4 static, dry-run, API-observation, and closure artifacts. The `--skip-dotenv` portion is not a v3.4 behavior change, but it is covered by the later bounded-baseline secret-handling/final-review chain and is present in the current runner with default behavior preserved unless the flag is explicitly used.

No unmapped behavior-changing evidence-constrained runner diff was identified in this review.

## 5. Flag-dependent Behavior Check

Regular 30q future command:

- The planned regular 30q evidence-constrained command does not include `--v3-4-use-conservative-skeleton-template`.
- In current code, `--v3-4-use-conservative-skeleton-template` uses `action="store_true"`, so v3.4 logic is default-off.
- `select_v3_4_conservative_skeleton_template()` returns a disabled audit when the flag is not enabled.
- v3.4 prompt text is inserted only when `v3_4_skeleton_template.skeleton_enabled` is true.
- v3.4 final answer structure branch is used only when `v3_4_skeleton_template.skeleton_enabled` is true.
- v3.4 metadata and audit output sections are serialized only when `v3_4_use_conservative_skeleton_template` is true.

Conclusion for regular 30q: it should follow the ordinary evidence-constrained path, with no v3.4 skeleton/template prompt or v3.4 output sections.

Hold7 future command:

- The planned hold7 evidence-constrained command includes `--v3-4-use-conservative-skeleton-template`.
- The current code additionally requires fixed hold7 scope for v3.4 skeleton activation.
- This matches the bounded instruction's design: hold7 is the boundary stress component after v3.4, and the v3.4 skeleton/template is used there as the post-v3.4 evidence-constrained state.

Default behavior:

- v3.4 logic default-off: confirmed.
- `--skip-dotenv` default-off: confirmed; without `--skip-dotenv`, non-dry-run still loads `.env` before `require_env()`.
- With `--skip-dotenv`, the runner uses existing environment variables only and still calls `require_env()`.
- Default behavior is not materially changed for regular 30q command templates that omit the v3.4 flag.

## 6. Detector / Evidence-control / Scoring Check

No unreviewed detector/evidence-control/scoring weakening was found.

Detector checks:

- No detector relaxation was identified.
- `v3_4_D_static_inspection.md` and `v3_4_FR4_static_inspection.md` both report detector severity was not relaxed.
- `v3_4_FR4_static_inspection.md` specifically reports no FR3 modifications to `detect_chinese_forbidden_semantic_risks` or `_semantic_priority_for_term`.
- P0/P1/P2 severity and priority changes were not identified.

Evidence-control checks:

- No evidence-control weakening was identified.
- Prior v3.4 inspections report preservation of evidence ID extraction, allowed IDs, blocked-ID checks, primary evidence checks, adjacent evidence checks, evidence hallucination handling, invalid ID handling, and strict re-gating.
- Current source still calls evidence checks, semantic risk detection, primary evidence hit, adjacent evidence check, blocked-ID check, and `build_v3_2_gate_status` after generation.

Scoring/manual scoring checks:

- No scoring or manual-scoring change was identified.
- `v3_4_FR6_bounded_api_observation_inspection.md` records `manual_scoring_ready` fields as automatic gate/audit outputs, not manual scoring authorization.
- Manual scoring remains disallowed unless separately authorized.

Blocking issue from detector/evidence-control/scoring review: no.

## 7. Prompt / Output Behavior Check

Prompt behavior:

- v3.4 skeleton/template prompt wording is inserted only when the v3.4 skeleton audit is enabled.
- The audit is enabled only when `--v3-4-use-conservative-skeleton-template` is passed, rollback mode is not active, and the records match fixed hold7 scope.
- For the planned regular 30q evidence-constrained command, no v3.4 prompt text should be inserted.
- For the planned hold7 evidence-constrained command, v3.4 prompt text should be inserted and is aligned with the post-v3.4 boundary stress comparison design.

Output behavior:

- v3.4 run metadata and v3.4 audit fields are serialized only when `v3_4_use_conservative_skeleton_template` is true.
- The regular 30q command should not receive v3.4 output sections.
- The hold7 command should receive v3.4 audit sections, which improves interpretability but also means hold7 output format is not identical to regular 30q output.

Interpretability:

- This output difference is acceptable if documented as path/scope-specific: regular 30q is ordinary evidence-constrained comparison, while hold7 is post-v3.4 boundary stress comparison.
- The comparison must not treat v3.4 audit fields as manual scoring or as proof of semantic-boundary success.
- Future summary should clearly separate evidence-control results from semantic-boundary outcomes.

## 8. Acceptance Assessment

Current runner state is acceptable as the future bounded baseline evidence-constrained path state after user review, subject to explicit execution authorization.

Acceptance conditions:

- v3.4 logic default-off: yes.
- regular 30q does not enable v3.4 flag: yes, per current bounded instruction.
- hold7 enables v3.4 flag in a way consistent with post-v3.4 boundary stress comparison: yes.
- no unreviewed detector/evidence-control/scoring weakening: yes.
- `--skip-dotenv` is available and guarded dotenv loading is present: yes.
- behavior-changing v3.4 diff maps to prior v3.4 reviewed artifacts: yes.
- non-claims are preserved in v3.4 closure and bounded-baseline instruction: yes.

Residual risks:

- The runner state is still uncommitted local code, so future execution should record the local runner state and flags.
- v3.4 hold7 behavior remains a partial/negative-stress observation, not a stable pass.
- The hold7 v3.4 audit output changes interpretability and must be separated from regular 30q results.
- API availability and model behavior are not tested by this review.

No unreviewed blocking issue was found.

## 9. Options

Selected option: `Option A: accept_current_evidence_constrained_runner_state_for_bounded_baseline_after_user_review`.

Rationale:

- The large v3.4 diff is explainable and mapped to prior v3.4 implementation, static inspection, dry-run inspection, API observation inspection, and phase closure artifacts.
- The v3.4 behavior is default-off and only activated for the hold7 command in the current bounded instruction.
- No unreviewed detector relaxation, evidence-control weakening, scoring change, or secret risk was found.
- `--skip-dotenv` is present and future commands include it.

Option B is not selected because no unmapped behavior-changing diff or default-behavior uncertainty remains from this review.

Option C is not selected because the current diff is suitable as the intended post-v3.4 evidence-constrained runner state after user review; rollback/scope planning is not required by this review.

Option D is not selected because no detector relaxation, evidence-control weakening, scoring change, secret risk, or unexplained large diff was found.

## 10. Recommended Next Step

recommend_user_authorization_to_execute_bounded_baseline_only

This means the next gate may be explicit user authorization for the bounded baseline comparison only. It does not authorize execution inside this review.

## 11. Explicit Non-claims

This review does not claim:

- baseline superiority proven;
- hold7 passed;
- v3.4 stable;
- semantic-boundary solved;
- answer stability proven;
- manual scoring allowed;
- full hold/frozen30 allowed;
- real automatic feeding control has been validated.

It also does not claim that an LLM can safely output feeding amount, water-exchange ratio, equipment start/stop, dose, fixed threshold, fixed timing, or automatic-control instructions.

## 12. Readiness Decision

readiness_decision: ready_for_user_authorization_to_execute_bounded_baseline_only
