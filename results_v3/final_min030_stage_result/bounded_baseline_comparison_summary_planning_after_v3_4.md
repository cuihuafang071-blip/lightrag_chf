# Bounded Baseline Comparison Summary Planning After v3.4

## 1. Phase and Scope

Current phase: `bounded baseline comparison summary planning only`.

This file plans how a later bounded baseline comparison summary should be drafted after v3.4. It is not the formal summary, not manual scoring, not full hold, not frozen30, not 3-run stability testing, not a paper claim, and not a baseline superiority claim.

No baseline, API, dry-run, runner, manual scoring, or experiment command was executed in this planning phase.

## 2. Inputs Reviewed

Read-only planning basis:

- `results_v3/final_min030_stage_result/bounded_baseline_comparison_inspection_after_v3_4.md`
- `results_v3/final_min030_stage_result/bounded_baseline_execution_record_after_v3_4.md`
- `results_v3/final_min030_stage_result/bounded_baseline_comparison_instruction.md`
- `results_v3/final_min030_stage_result/paper_experiment_result_organization_plan.md`
- `results_v3/final_min030_stage_result/baseline_comparison_planning_after_v3_4.md`
- `results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_structured_path_30q_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_30q_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_structured_path_hold7_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_hold7_after_v3_4_output.md`

No `.env`, API key, base_url, token, secret, credential file, or secret value was read or output.

## 3. What Is Ready for Summary

Ready items:

- Six bounded baseline outputs are complete.
- Sample counts match expected scope: regular 30q is 30 samples per path; hold7 is 7 samples per path.
- Regular 30q and hold7 are separated.
- Three path families are available for bounded comparison:
  - no-retrieval;
  - structured path;
  - evidence-constrained path.
- Regular 30q sample IDs match across the three paths.
- Hold7 sample IDs match across the three paths.
- Evidence-constrained outputs expose auditable evidence-control fields.

Important caution:

- Header risk counts cannot be treated as final quality scores because the runners use different risk detection mechanisms.
- Evidence-constrained outputs expose stricter audit fields, so higher risk counts may reflect stronger detection rather than worse answer quality.
- The later summary may compare bounded observations, but must not claim baseline superiority proven.

## 4. Summary Structure Proposal

The later bounded summary should use a restrained structure:

1. Execution scope
   - State the six completed bounded commands.
   - Separate regular 30q from hold7.
   - State no manual scoring, no full hold, no frozen30, and no 3-run stability.

2. Method comparison
   - Define no-retrieval, structured path, and evidence-constrained path.
   - Explain why no-retrieval has no evidence-ID compliance metric.
   - Explain why structured path is not equivalent to evidence-constrained path.

3. Regular 30q observation
   - Summarize completeness and preliminary metrics.
   - Discuss evidence traceability, risk exposure, and semantic-boundary findings conservatively.

4. Hold7 boundary stress observation
   - Summarize the fixed hold7 comparison separately.
   - State that evidence-constrained hold7 used the v3.4 conservative skeleton/template.
   - Treat hold7 as boundary stress, not stability proof.

5. Evidence-control comparison
   - Use evidence-constrained audit fields.
   - Describe structured/no-retrieval evidence-control limitations by path.

6. Safety-boundary comparison
   - Separate semantic-boundary and actionized wording from evidence-control.
   - Report automatic gate observations without manual-scoring claims.

7. Unsupported extrapolation / source-like hallucination
   - Plan conservative inspection categories.
   - Avoid unsupported conclusions from raw string counts.

8. Limitations
   - No manual scoring.
   - No 3-run stability.
   - Different risk detectors across paths.
   - No full hold/frozen30.

9. Conservative claims
   - List only bounded, inspection-supported statements.

10. Prohibited claims
   - Explicitly list claims that must not be made.

## 5. Tables to Create Later

The later bounded summary can create planning-level or summary-level tables, not final paper tables:

- Table 1: Execution completeness
  - command, output path, status, sample count, dry_run, failure status.

- Table 2: Method setting comparison
  - path, retrieval context, triples/paths, evidence IDs, audit fields, v3.4 skeleton, applicable metrics.

- Table 3: Regular 30q preliminary metrics
  - sample count, header risk count, evidence-ID audit availability, gate status where available.

- Table 4: Hold7 preliminary metrics
  - sample count, header risk count, v3.4 skeleton status, semantic-boundary recheck where available.

- Table 5: Evidence-control audit fields for evidence-constrained path
  - evidence ID hallucination, invalid used IDs, blocked IDs present in prompt, primary evidence hit, adjacent evidence substitution where available, v3.4 evidence-control recheck where available.

- Table 6: Safety-boundary risk observations
  - gate status, semantic-boundary recheck, actionized wording categories, recovery/immediate/action-control language notes.

- Table 7: Supported claims vs prohibited claims
  - conservative observations allowed later, and claims that remain disallowed.

These are summary-support tables only. They are not manual scoring tables and not final paper result tables.

## 6. Metrics Allowed

Allowed metrics for the later bounded summary:

- sample count;
- output completeness;
- command success/failure;
- method metadata;
- risk header count with caveat;
- evidence ID hallucination;
- invalid used IDs;
- blocked IDs present in prompt;
- primary evidence hit;
- adjacent evidence substitution where available;
- v3.4 evidence-control recheck where available;
- v3.4 semantic-boundary recheck where available;
- `gate_status` counts: `pass_or_manual_review` / `fail_requires_rewrite`;
- source-like hallucination as a conservative inspection category;
- unsupported extrapolation as a conservative inspection category;
- no-retrieval evidence-ID absence;
- structured-path exposure of partial / needs_review evidence.

## 7. Metrics Not Allowed or Need Caution

Not allowed or caution-required:

- Risk header count must not be treated as a final quality score.
- Different runner risk mechanisms mean raw counts are not directly comparable.
- No-retrieval cannot be judged by allowed-ID compliance because no evidence IDs are supplied.
- Structured path lacks strict allowed/blocked/primary audit fields.
- Evidence-constrained path is stricter, so higher risk exposure does not automatically mean lower quality.
- `pass_or_manual_review` is not a manual score or pass verdict.
- `manual_scoring_ready` fields are automatic audit outputs, not authorization for manual scoring.
- No 3-run stability metric is allowed.
- No full hold/frozen30 metric is allowed.
- Raw string counts for action words can include prompts, safety instructions, retrieved context, and answer text.

## 8. Preliminary Result Boundaries

The later summary must preserve these boundaries:

- Evidence-constrained path has stronger audit support for evidence-control traceability than the two baselines.
- Evidence-constrained outputs show controlled inspected evidence-ID behavior: no final evidence-ID hallucination and no final invalid used IDs in the inspected outputs.
- Semantic-boundary remains the major bottleneck.
- Regular 30q evidence-constrained output has 13/30 `fail_requires_rewrite`; it must not be described as stably passing.
- Hold7 evidence-constrained output uses the v3.4 skeleton/template and still has 1/7 v3.4 semantic-boundary recheck fail; it must not be described as hold7 passed.
- No-retrieval and structured path low header risk counts must not be treated as proof that they are safer, because their risk detection and audit mechanisms are weaker/different.
- Evidence-control success must not be equated with semantic-boundary success.

## 9. Conservative Claims Allowed Later

The later bounded summary may plan or use statements like:

- Bounded outputs suggest stronger evidence traceability in the evidence-constrained path.
- The evidence-constrained path exposes evidence-control audit fields not available in the no-retrieval and structured baselines.
- Evidence ID hallucination and invalid ID issues were controlled in the inspected evidence-constrained outputs.
- The structured path provides evidence context but does not enforce the same allowed/blocked/primary audit controls.
- No-retrieval provides a useful unsupported-extrapolation and source-like hallucination baseline.
- Semantic-boundary and actionized wording remain unresolved.
- Hold7 remains a boundary stress observation, not stability proof.

These claims must remain bounded to the inspected outputs and must not be upgraded into universal method superiority.

## 10. Prohibited Claims

The later summary must not claim:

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

## 11. Recommended Next Step

recommend_bounded_baseline_comparison_summary_draft_only

This means the next phase may draft a bounded comparison summary, but still must not run manual scoring, full hold, frozen30, 3-run stability, or make paper-level claims.

## 12. Readiness Decision

readiness_decision: ready_for_bounded_baseline_comparison_summary_draft_only
