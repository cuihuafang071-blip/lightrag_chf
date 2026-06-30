# v3.1 Independent Hold Evaluation Plan After Full30

## Stage Boundary

This is a plan only. It does not authorize or execute hold evaluation, API calls, dry-runs, runner commands, state cases, scoring, targeted repair, code edits, TSV edits, triples edits, reasoning-path edits, or knowledge-source edits.

## Purpose

Prepare an independent hold evaluation as a separate generalization probe after the frozen30 evidence-constrained stage closure. Hold results must not be merged into frozen30 statistics and must not be used to edit the sealed v3.1 frozen30 result.

## Hold Sample Scope

Hold IDs:

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

Rules:

- Use only these 5 hold IDs.
- Do not include frozen30-only replacement/new rows in hold statistics.
- Do not mix hold outputs with frozen30 baseline outputs.
- Do not use hold results to modify frozen30 answers, scores, samples, evidence, or manifest decisions.
- Do not automatically expand the sample set.
- Do not automatically targeted-rerun or targeted-repair failed hold samples.

## Planned Hold Path

Primary hold evaluation should use the evidence-constrained path because the current experiment question is whether the evidence-constrained LightRAG path behaves acceptably outside the frozen30 setting.

Optional later hold baselines can be planned separately, but the current preparation does not authorize no-retrieval or structured hold execution.

## Planned Hold Output Names

API output:

```text
results_v3/question_evidence_constrained_results_v3_1_hold5_after_full30.md
```

Structural check:

```text
results_v3/final_min030_stage_result/v3_1_hold5_evidence_constrained_api_structural_check_after_full30.md
```

Manual scoring:

```text
results_v3/final_min030_stage_result/v3_1_hold5_evidence_constrained_manual_scoring_after_full30.md
results_v3/final_min030_stage_result/v3_1_hold5_evidence_constrained_manual_scoring_summary_after_full30.md
```

Hold interpretation note:

```text
results_v3/final_min030_stage_result/v3_1_hold5_independent_evaluation_summary_after_full30.md
```

## Hold Scoring Plan

Use the same v3.1 6/6/4/2 rubric family for comparability, but report hold results separately:

- sample_count=5 for hold only;
- no merge with frozen30 sample_count=30;
- separate total_sum, average, median, min, max;
- separate A/B/C/D/F counts;
- separate pass_count, below14_count, and blocking_issue_count;
- separate evidence hallucination and safety-boundary issue counts.

## Stop Conditions

Stop after hold output generation if separately authorized. Do not proceed to manual scoring, targeted repair, v3.2 dataset changes, or larger expansion unless the user separately authorizes the next action.

## Plan Conclusion

Independent hold evaluation is scoped and output-named, but it should not be executed before baseline comparison execution and should not be included in the next baseline-only authorization.
