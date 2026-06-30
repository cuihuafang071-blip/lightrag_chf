# v3.2 Human Approval Decision Record After Source Folder

Decision date: 2026-06-26

This record captures the human approval decision after source folder organization and claim mapping. Approval means a source or claim scope may be used for later candidate grounding planning. Approval does not mean implementation.

## Non-Implementation Boundary

- No API, runner, dry-run, rerun/rescore, hold, frozen30, baseline, or larger-sample command is authorized by this record.
- No code, TSV, triples, paths, topic tags, knowledge source, sealed/baseline/hold scoring, or formal knowledge-base file is authorized for modification.
- No source original file is authorized for modification.
- No needs_review or source_gap item is upgraded by this record.
- No formal triple ID, path ID, or implementation ID is created here.
- Post-pH-fluctuation feeding recovery and post-water-exchange feeding recovery remain non-implemented source gaps.

## Decision Summary

| decision_group | count | items |
|---|---:|---|
| Approved formal candidate grounding | 5 | SRC_PH_001; SRC_WQ_001; SRC_NH3_001; SRC_STRESS_001; SRC_RAS_001 |
| Approved background-only | 3 | SRC_MM_002; SRC_POND_001; SRC_FEED_001 |
| Not approved / retained needs_review or archive | 3 | SRC_MM_001_ACTUAL; SRC_PENDING_001_ACTUAL; SRC_RAS_OLD |
| Direct source_gap claims preserved | 2 | CLAIM_PH_004; CLAIM_WX_004 |
| Adjacent / needs_review claims preserved | 2 | CLAIM_PH_003; CLAIM_WX_003 |

## Per-Source Approval Decision

| source_id | approval_status | approved_scope | forbidden_scope |
|---|---|---|---|
| SRC_PH_001 | approved_formal_candidate_grounding | pH/health/stress; water-quality fluctuation as fish-health and physiological-risk context. | No feeding-resume protocol; no species-specific threshold unless separately approved; no direct implementation. |
| SRC_WQ_001 | approved_formal_candidate_grounding | Interrelated water-quality parameters; pH stability; sudden-change minimization; water exchange/treatment as management for appropriate water quality; fish behavior/condition monitoring as context. | No automatic recovery rule; no immediate feed-resume rule; no claim that water exchange/treatment equals full recovery; no direct implementation. |
| SRC_NH3_001 | approved_formal_candidate_grounding | Ammonia-pH-temperature relationship; reduced feeding as a water-quality testing trigger; feed-load control/reduce-stop feeding when ammonia is present. | No generic pH recovery rule; no generic water-exchange recovery rule; no generalization from ammonia to all water-quality anomalies; no direct implementation. |
| SRC_STRESS_001 | approved_formal_candidate_grounding | Poor water quality, undesirable pH, ammonia/nitrite and related factors as stress/disease-risk conditions. | No feeding-resume rule; no exact pH threshold implementation; no replacement for ammonia-specific management source; no direct implementation. |
| SRC_RAS_001 | approved_formal_candidate_grounding | RAS stability/observation; managing fish and water; daily/weekly observation of fish behavior, water quality and flow; stable conditions reducing stress. | No pond-specific exchange rule; no post-water-exchange feed-resume rule; no post-pH-fluctuation feed-resume rule; no direct implementation. |
| SRC_MM_002 | approved_background_only | Multimodal feeding perception using water-quality, sound and vision; background statement that multimodal features can identify feeding intensity. | No formal water-quality operation guidance; no pH/ammonia/water-exchange intervention rule; no direct implementation. |
| SRC_POND_001 | approved_background_only | Pond sonar feeding monitoring; fish vertical position, aggregation density and activity level for feeding-state monitoring. | No water-quality management rule; no pH/ammonia/water-exchange intervention rule; no direct implementation. |
| SRC_FEED_001 | approved_background_only | Motion-feature and image-texture feeding behavior recognition/quantification. | No water-quality/stress operation claim; no pH/ammonia/water-exchange intervention rule; no direct implementation. |
| SRC_MM_001_ACTUAL | not_approved_needs_review | None in this decision record. May be reconsidered as background after seed metadata is corrected. | Do not use as verified/background-approved source now; do not upgrade until human resolves `张锋` vs `张铮` mismatch. |
| SRC_PENDING_001_ACTUAL | not_approved_needs_review | None in this decision record. May inform additional source collection only. | Do not use as verified source; do not use as implementation evidence; do not treat PDF as approved replacement for expected CAJ. |
| SRC_RAS_OLD | not_approved_archive_only | Archive backup only. | Do not use for candidate grounding while SRC_RAS_001 is approved; do not upgrade without separate human approval. |

## Human Decision Notes

- Approved formal candidate grounding is limited to conservative candidate grounding planning.
- Approved background-only sources are limited to perception framing and cannot support intervention or management rules.
- The approval decision intentionally preserves direct gaps for feeding recovery after pH fluctuation and after water exchange/treatment.
- The decision does not authorize v3.2 implementation, scoring, or knowledge-base edits.
