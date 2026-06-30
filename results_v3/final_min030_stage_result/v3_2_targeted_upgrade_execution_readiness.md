# v3.2 Targeted Upgrade Execution Readiness

## Boundary

Readiness decision after v3.2 targeted upgrade preparation draft.

- No API, runner, dry-run, rerun/rescore, frozen30, baseline, hold, larger sample, or v3.2 execution was run.
- No code, TSV, triples, paths, topic tags, knowledge source, sealed result, baseline result, or hold scoring file was modified.
- No formal v3.2 implementation file was written.
- No secrets were read or reported.
- This is not a hold-pass statement, method-stability statement, production-readiness statement, or final paper conclusion.

## Preparation Status

| Item | Status |
|---|---|
| QV3_017 source review | candidate-only source clue found; formal verified source gap remains |
| QV3_029 source review | candidate-only source clue found; direct post-water-exchange feeding source gap remains |
| candidate triples/path draft | prepared as draft-only, all needs_review |
| topic/gate draft | prepared as draft-only |
| safety wording checklist | prepared as draft-only |
| formal triples/paths modified | no |
| v3.2 execution readiness | not yet |

## Readiness Decision

Can proceed to additional source review, not implementation.

## Reason

The preparation draft is clear enough to guide v3.2 design, but formal execution should not be authorized yet because the two P0 knowledge gaps remain insufficiently grounded:

- QV3_017 pH-low feeding recovery relies on K006/KV3_011 internal candidate material that is still pending and lacks formal source registry support.
- QV3_029 water-exchange recovery relies on K014/KV3_006 for water-quality relief, while K028-style post-exchange feeding recovery remains source_gap.
- QV3_018, QV3_020, and QV3_028 also require boundary controls, but those can be prepared without treating candidate evidence as verified.

## Execution Preconditions

Before implementation authorization, complete:

1. formal source review for pH-low feeding recovery;
2. formal source review for water-exchange recovery / post-exchange feeding caution;
3. human approval of candidate triples/path wording;
4. human approval of topic/gate behavior;
5. human approval of safety wording checklist and operation-verb scope.

## Next Step

Proceed to additional source review and human approval of the candidate draft. Do not implement v3.2, modify knowledge files, run hold samples, or rescore automatically.

