# v3.2 Targeted Rerun Readiness

## Readiness Decision

2. Can proceed to issue review / gate adjustment, not rerun.

## Rationale

- The API/runner completed the targeted evidence-constrained rerun for exactly QV3_017, QV3_018, and QV3_029.
- Output structure is complete and invalid evidence ID count is 0.
- New v3.2 evidence was hit overall, but not reliably used in the final answer for QV3_017.
- QV3_018 still has boundary-risk language around diagnosis and management actions.
- QV3_029 is mostly conservative but path-heavy and does not explicitly cite TV3_075-TV3_076.

## Boundary Statement

This result supports targeted issue review only. It does not support full hold rerun, frozen30 rescoring, baseline comparison, larger-sample claims, stability claims, generalization claims, or production-readiness claims.

## Next Step

Review retrieval/rerank and generation gates for the three target patterns:

- QV3_017: force pH-low stress evidence PV3_011 / TV3_073-TV3_074 above pH-high/ammonia and low-temperature recovery evidence.
- QV3_018: preserve PV3_013 / TV3_077-TV3_078 as testing-and-feed-load boundary, not direct diagnosis.
- QV3_029: preserve PV3_012 / TV3_075-TV3_076 as water-quality management boundary, not recovery evidence.
