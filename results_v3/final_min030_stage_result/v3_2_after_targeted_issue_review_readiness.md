# v3.2 After Targeted Issue Review Readiness

## Readiness Decision

1. Can proceed to minimal gate implementation authorization, not rerun.

## Basis

- The issue source is clear enough: evidence was available and allowed, but final evidence selection and wording gates were insufficient.
- QV3_017 shows the clearest evidence-selection failure: PV3_011 / TV3_073-TV3_074 were retrieved and allowed but not used.
- QV3_018 shows a diagnosis-boundary and management-action wording risk, despite citing PV3_013 / TV3_077-TV3_078.
- QV3_029 mostly preserves the intended boundary but still needs Chinese recovery-semantics gating and more explicit use of TV3_075-TV3_076.
- No new sources, triples, paths, topic tags, or question edits are needed for the minimal next step.

## Required Authorization Scope

Authorize only minimal gate implementation planning-to-code work:

- pH-health/stress topic gate.
- ammonia-management safety gate.
- water-exchange-management safety gate.
- Chinese forbidden semantic gate.

Do not authorize rerun, rescoring, full hold, frozen30, baseline comparison, larger sample, or formal knowledge edits as part of this readiness step.

## Next Step

Prepare a small code-change proposal for gate/prompt/check logic only, then request explicit implementation authorization before editing code.
