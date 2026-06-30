# v3.2 Minimal Gate Implementation Authorization Readiness

## Readiness Decision

1. Can proceed to explicit minimal gate code implementation authorization, not rerun.

## Why This Is Ready for Authorization

- The issue source is clear: evidence selection and wording gates are insufficient.
- The required evidence already exists in formal v3.2 triples and paths.
- invalid evidence ID count was 0 in the targeted rerun.
- No new source collection, triples, paths, topic tags, question edits, or prompt files are required.
- The proposed implementation is local to `run_evidence_constrained_path_tests_v3.py`.

## Authorized Scope to Request Next

Only request authorization for:

- v3.2 gate context detection.
- rerank promote/demote adjustments before min-score filtering.
- topic-specific prompt constraints.
- Chinese forbidden semantic risk detection.
- existing output risk-tag integration.

Do not include:

- API/runner/dry-run/rerun/rescore.
- full hold, frozen30, baseline comparison, no-retrieval, structured-path, or larger sample.
- formal knowledge edits.
- source, topic-tag, question TSV, sealed/baseline/hold/scoring edits.

## Implementation Risk

- Main risk is overfitting. Use topic-pattern triggers, not only sample IDs.
- Main false-positive risk is Chinese negation. Treat negated boundary language as P2 warning, not automatic fail.
- Rerun validation must be separately authorized after implementation.

## Next Step

Ask for explicit authorization to implement the minimal gate code changes in `run_evidence_constrained_path_tests_v3.py` only.
