# Bounded Baseline Comparison Summary After v3.4

## 1. Phase and Scope

Current phase: `bounded baseline comparison summary draft only`.

This file summarizes the completed bounded baseline outputs after v3.4. It is not manual scoring, not full hold, not frozen30, not 3-run stability testing, and not a final paper conclusion.

This summary does not claim baseline superiority proven. It reports bounded observations from the six completed outputs and the inspection record only.

## 2. Execution Scope

Six bounded baseline commands were completed:

- regular 30q no-retrieval: 30 samples;
- regular 30q structured path: 30 samples;
- regular 30q evidence-constrained path: 30 samples;
- hold7 no-retrieval: 7 samples;
- hold7 structured path: 7 samples;
- hold7 evidence-constrained path with v3.4 conservative skeleton/template: 7 samples.

Execution status:

- failed commands: none;
- manual scoring: not performed;
- full hold: not performed;
- frozen30: not performed;
- 3-run stability: not performed.

## 3. Method Setting Summary

| Path | Setting | Evidence / audit properties |
|---|---|---|
| no-retrieval | No KG, triples, reasoning paths, or retrieval context. | Useful for unsupported extrapolation and source-like hallucination inspection; no evidence-ID compliance metric applies. |
| structured path | Uses retrieved triples and reasoning paths. | Provides structured evidence context, but does not enforce strict allowed-ID, blocked-ID, primary-evidence, or semantic re-gating audit. |
| evidence-constrained path | Uses retrieval context plus allowed IDs, blocked IDs, primary evidence checks, evidence hallucination checks, semantic gate/audit fields, and strict audit outputs. | Provides the strongest evidence-control auditability among the three paths. |

The evidence-constrained hold7 run additionally used `--v3-4-use-conservative-skeleton-template`.

## 4. Execution Completeness Table

| Component | Path | Output file | Sample count | dry_run | Status |
|---|---|---|---:|---|---|
| regular 30q | no-retrieval | `baseline_no_retrieval_30q_after_v3_4_output.md` | 30 | no | success |
| regular 30q | structured path | `baseline_structured_path_30q_after_v3_4_output.md` | 30 | no | success |
| regular 30q | evidence-constrained | `baseline_evidence_constrained_30q_after_v3_4_output.md` | 30 | no | success |
| hold7 | no-retrieval | `baseline_no_retrieval_hold7_after_v3_4_output.md` | 7 | no | success |
| hold7 | structured path | `baseline_structured_path_hold7_after_v3_4_output.md` | 7 | no | success |
| hold7 | evidence-constrained | `baseline_evidence_constrained_hold7_after_v3_4_output.md` | 7 | no | success |

## 5. Regular 30q Bounded Observations

All three regular paths used the same 30q input and the same 30 sample IDs.

Bounded observations:

- no-retrieval provides a baseline for unsupported extrapolation and source-like hallucination risk without retrieval evidence;
- structured path provides structured evidence context through triples and reasoning paths;
- evidence-constrained path provides the most complete evidence-control audit fields.

Evidence-constrained regular 30q automatic audit fields:

- `final_evidence_id_hallucination：no`: 30/30;
- `final_invalid_used_ids：无`: 30/30;
- blocked IDs present in prompt: no, 30/30;
- primary evidence hit: yes, 30/30;
- `pass_or_manual_review`: 17/30;
- `fail_requires_rewrite`: 13/30.

The 13/30 `fail_requires_rewrite` count shows that semantic-boundary risk remains evident. This regular 30q result must not be described as stable pass behavior.

## 6. Hold7 Boundary Stress Observations

All three hold7 paths used the same hold7 input and the same 7 protected boundary samples.

The evidence-constrained hold7 run used the v3.4 conservative skeleton/template as planned.

Evidence-constrained hold7 automatic audit fields:

- `final_evidence_id_hallucination：no`: 7/7;
- `final_invalid_used_ids：无`: 7/7;
- blocked IDs present in prompt: no, 7/7;
- primary evidence hit: yes, 7/7;
- v3.4 evidence-control recheck pass: 7/7;
- v3.4 semantic-boundary recheck pass: 6/7;
- v3.4 semantic-boundary recheck fail: 1/7.

Hold7 is still not passed. Semantic-boundary remains unresolved because the v3.4 hold7 output still contains a semantic-boundary failure.

## 7. Evidence-control Summary

The evidence-constrained path has the strongest evidence-control auditability in this bounded comparison.

Supported bounded observations:

- inspected evidence-constrained outputs controlled final evidence-ID hallucination;
- inspected evidence-constrained outputs controlled final invalid evidence IDs;
- inspected evidence-constrained outputs recorded blocked-ID and primary-evidence audit fields;
- structured path provides evidence context but lacks strict allowed/blocked/primary audit;
- no-retrieval has no applicable evidence-control metric because no evidence context or IDs are supplied.

These observations do not mean the evidence-constrained path is universally better. Evidence-control success also does not imply answer-quality success or semantic-boundary success.

## 8. Safety-boundary Summary

Semantic-boundary control remains the main bottleneck.

Observed automatic gate results:

- evidence-constrained regular 30q: 13/30 `fail_requires_rewrite`;
- evidence-constrained hold7 with v3.4 skeleton/template: 1/7 v3.4 semantic-boundary recheck fail.

The low header risk counts in no-retrieval and structured outputs cannot be treated as proof that those paths are safer, because their risk detection and audit mechanisms differ from the evidence-constrained runner.

Actionized wording, recovery-feeding wording, immediate-action wording, equipment/control wording, dose, threshold, feeding amount, and water-exchange wording still require later parser or manual-style review if the project needs a normalized safety table.

## 9. Risk Count Caveat

Header risk counts are not final quality scores.

Reasons:

- different runners use different risk mechanisms;
- evidence-constrained outputs expose stricter audit fields;
- higher evidence-constrained risk counts may reflect stronger detection rather than worse answer quality;
- raw string counts can include prompt text, safety instructions, retrieved context, and answer text.

Any future table should label these counts as automatic inspection signals, not manual scores.

## 10. Conservative Claims Supported

The bounded outputs support only conservative claims such as:

- bounded outputs suggest stronger evidence traceability and auditability in the evidence-constrained path;
- evidence ID hallucination and invalid ID issues were controlled in the inspected evidence-constrained outputs;
- structured path improves evidence context compared with no-retrieval but lacks strict evidence audit;
- semantic-boundary and actionized wording remain unresolved;
- hold7 remains a boundary stress observation, not stability proof.

## 11. Prohibited Claims

This summary does not support these claims:

- baseline superiority proven;
- evidence-constrained path universally better;
- hold7 passed;
- v3.4 stable;
- semantic-boundary solved;
- answer stability proven;
- manual scoring completed or allowed;
- full hold/frozen30 completed;
- production deployment validated;
- real automatic feeding control validated;
- LLM can output feeding amount, water-exchange ratio, equipment start/stop, dose, fixed threshold, fixed timing, or automatic-control instructions.

## 12. Next Step

recommend_paper_result_table_planning_or_manual_scoring_decision_only

The next phase may plan paper result tables or ask the user to decide whether to separately authorize manual scoring. This summary does not automatically authorize either manual scoring or paper-level claims.

## 13. Readiness Decision

readiness_decision: ready_for_paper_result_table_planning_or_manual_scoring_decision_only
