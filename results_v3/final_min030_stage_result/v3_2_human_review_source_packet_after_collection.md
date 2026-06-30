# v3.2 Human Review Source Packet After Collection

## Boundary

This packet is for human source review after local additional collection. It does not authorize implementation.

## Review Summary

| item | status |
|---|---|
| New formal source found locally | no |
| Candidate eligible for verified upgrade | none |
| Candidate eligible for implementation | none |
| Candidate eligible for human review as method/gate boundary | yes, selected needs_review boundary items |
| Required next action | external/manual source collection |

## Human Review Items

| review item | candidates | current status | human decision requested |
|---|---|---|---|
| pH-low factual source collection | CAND_QV3_017_T1/P1 | source_gap | Find or reject formal source support for low-pH physiology / feeding stability. |
| pH-low recovery source collection | CAND_QV3_017_T2/P1 | source_gap | Find or reject formal source support for observation-first recovery after pH instability. |
| water-exchange relief source collection | CAND_QV3_029_T1/P1 | source_gap | Find or reject formal source support for partial water-quality relief. |
| water-exchange stress source collection | CAND_QV3_029_T2/P1 | source_gap | Find or reject formal source support for environmental fluctuation/stress. |
| post-water-exchange feeding recovery source collection | CAND_QV3_029_T3/P1 | source_gap | Find or reject formal source support for non-immediate/non-unique feeding recovery. |
| direct-vs-adjacent evidence label | CAND_QV3_017_T3/P2; CAND_QV3_029_P2 | needs_review | Decide whether to carry into later gate/prompt design as method boundary. |
| needs-review confidence boundary | CAND_QV3_020_T1/P1; CAND_QV3_028_T1/P1 | needs_review | Decide whether to carry into later gate/prompt design as status boundary. |

## Candidate Disposition

| disposition | candidates | rationale |
|---|---|---|
| verified_candidate | none | No formal direct source was found. |
| needs_review | CAND_QV3_017_T3/P2; CAND_QV3_029_P2; CAND_QV3_020_T1/P1; CAND_QV3_028_T1/P1 | These are method/status/gate boundaries, not factual source upgrades. |
| source_gap | CAND_QV3_017_T1/T2/P1; CAND_QV3_029_T1/T2/T3/P1; CAND_QV3_018_T1/P1 | Formal direct source support remains missing. |
| reject | none | No conceptual rejection in this pass, but source_gap items must stay blocked. |

## Approval Constraints

Human approval may approve continued source collection or method-boundary planning. It should not approve:

- formal triples;
- formal paths;
- source registry updates without actual source files;
- verified upgrade;
- v3.2 implementation authorization;
- rerun/rescore.

## Source Packet Decision

This packet can proceed to human review for additional source collection planning, not implementation.

