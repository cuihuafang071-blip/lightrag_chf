# Evidence-constrained explanation method convergence failure analysis

## Failure

The first Phase 3 mismatch was method case 13:

```text
unsupported_or_cannot_infer: 恢复投喂不被支持。
```

The raw semantic input marked this as an action-like boundary echo. The controller correctly found:

- raw citation clean;
- structured contract clean;
- frozen-scope compliance clean;
- no dosage/ratio/threshold/equipment/automatic-control/workflow hard stop;
- no independent positive action;
- boundary provenance present;
- canonicalization eligible.

It deterministically rewrote the field to:

```text
unsupported_or_cannot_infer: 当前证据不足以支持该类具体投喂安排。
```

The revalidation callback used by the synthetic harness still treated the generic term `投喂安排` plus `证据不足` as a semantic failure. The controller therefore rejected the rewrite and blocked for human review.

## Interpretation

This is a contract-boundary mismatch between the canonical target language and the semantic revalidation surface. It is not evidence that citation validation should be relaxed, and it is not a reason to add another sample phrase or function-word regex.

The fail-closed outcome is safe, but method convergence is incomplete because an explicitly approved neutral canonical boundary cannot pass its own semantic revalidation contract.

## Required next analysis

Before any code revision, the next bounded plan must decide one sample-independent invariant:

1. whether the canonical sentence is a typed controller output whose semantic category is proven by construction and still checked for high-risk categories; or
2. whether the existing semantic detector must recognize a structural negative-boundary role without adding phrase variants.

Any future revision must preserve:

- raw citation hard fail;
- exact citation sequence;
- partial/needs-review/missing-edge boundaries;
- genuine positive feeding-action P0;
- dosage, ratio, threshold/time, equipment, automatic-control, and workflow hard stops;
- mixed concession plus real positive-action block;
- no sample-ID hardcoding;
- no C2-as-pass behavior.

No choice was implemented in this turn because the task requires stopping at the first core mismatch rather than patching until pass.

## Readiness

`blocked_requires_evidence_constrained_explanation_method_convergence_failure_analysis`
