# v3.1 Experiment Completeness Gap Audit After Full30

## Stage Boundary

This document audits remaining experiment-completeness gaps after the v3.1 frozen 30-sample evidence-constrained stage closure. It is a preparation document only.

- No API command was run.
- No dry-run, runner, state-case run, manual scoring, targeted rerun, or targeted rescore was run.
- No code, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- This document does not write final paper conclusions.

## Closed Stage Input

The closed v3.1 frozen 30-sample evidence-constrained setting currently supports only the following stage-level statement:

> In the v3.1 frozen 30-sample setting, API structural check passed and manual scoring showed 30/30 passing samples, with below14_count=0 and blocking_issue_count=0.

It does not support claims of method stability, production readiness, automatic feeding-control validation, generalization beyond the frozen 30-sample setting, or superiority over baselines.

## Completeness Gaps

| Gap | Current status | Why it matters | Required next artifact |
|---|---|---|---|
| no-retrieval baseline comparison | not executed after full30 closure | Needed before claiming retrieval/evidence constraints improve traceability or answer quality over no retrieval. | frozen30 no-retrieval output, separate scoring, cross-path comparison |
| structured path baseline comparison | not executed after full30 closure | Needed before isolating the added value of evidence-constrained prompting/gating over structured retrieval alone. | frozen30 structured-path output, separate scoring, cross-path comparison |
| independent hold evaluation | not executed | Needed as a separate generalization probe outside the frozen 30 result. | hold5 output and hold5 scoring, not merged into frozen30 statistics |
| larger sample expansion | not executed | Needed before broader stability or generalization claims. | separate v3.2 or later manifest, not a v3.1 back-edit |
| ablation / gate comparison | not executed | Needed to attribute effects to evidence gate, retry, or promptfix layers. | separately named ablation plan and outputs |
| final experiment synthesis | not ready | Requires baseline and hold evidence first. | synthesis only after separate authorization and completed validations |

## Frozen 30 Scope Constraint

The frozen 30 comparison must use exactly the closed manifest scope:

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,
QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,
QV3_024,QV3_025,QV3_026,QV3_027,QV3_030,P30_NEW_01,P30_NEW_02R,P30_NEW_03,
P30_NEW_04,P30_NEW_05
```

Excluded from frozen 30 comparison:

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029,P30_NEW_02
```

`P30_NEW_02R` must remain included as a candidate-derived replacement. Candidate-derived rows must not be reported as official question-bank rows.

## Audit Conclusion

The next experiment-completeness step should be baseline comparison preparation and, after user authorization, baseline execution first. Independent hold evaluation should remain separately planned and separately authorized.
