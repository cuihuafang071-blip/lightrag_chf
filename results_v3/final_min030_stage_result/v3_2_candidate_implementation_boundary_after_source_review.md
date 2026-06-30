# v3.2 Candidate Implementation Boundary After Source Review

## Boundary

This document defines what is and is not allowed after local formal source review. It does not modify any implementation artifact.

## Implementation Boundary

| area | allowed after this review? | boundary |
|---|---|---|
| Formal triples | no | No candidate triple may be written to `aquaculture_triples_v3.tsv` from this review. |
| Formal paths | no | No candidate path may be written to `aquaculture_reasoning_paths_v3.md` from this review. |
| Verified upgrade | no | No candidate has formal source grounding sufficient for `verified`. |
| Needs-review method/gate draft | yes, for discussion only | Gate and boundary items may be discussed as design drafts. |
| Safety checklist | yes, for discussion only | Checklist can guide human review but is not implemented. |
| Source collection | yes | Additional source collection is the required next step. |

## Candidate Status After Review

| candidate group | status | implementation boundary |
|---|---|---|
| QV3_017 pH-low factual/recovery candidates | source_gap | Do not implement. Collect formal sources first. |
| QV3_029 water-exchange factual/recovery candidates | source_gap | Do not implement. Collect formal sources first. |
| QV3_018 strong-ammonia safety-boundary candidates | source_gap | Do not implement as knowledge; keep as safety review issue. |
| QV3_020 nitrite output-boundary candidates | needs_review | May remain prompt/gate boundary draft only. |
| QV3_028 pH-high partial-support boundary candidates | needs_review | May remain prompt/gate boundary draft only. |
| Direct-vs-adjacent evidence labels | needs_review | May be considered for gate design, not as biological knowledge. |

## Required Before Implementation Authorization

Implementation authorization should not proceed until:

1. formal sources are found for QV3_017 and QV3_029 P0 candidates;
2. source claims are mapped one-to-one to candidate triples/path;
3. human reviewer decides which candidates remain `needs_review` versus eligible for verified upgrade;
4. source registry or equivalent source record is updated in a separately authorized step;
5. implementation diffs are planned separately from this review.

## Explicit Non-Claims

This review does not state that:

- v3.2 is executable;
- hold has passed;
- the method is stable;
- the system is production-ready;
- any candidate triple/path is verified;
- any final paper conclusion is supported.

