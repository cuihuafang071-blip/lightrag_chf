# v3.2 Formal Implementation Change Log

Implementation date: 2026-06-26

## Execution Boundary

- API, runner, dry-run, rerun/rescore, hold, frozen30, baseline and larger-sample commands were not run.
- No external model call was made.
- No code, question TSV, topic-tag artifact, source original, sealed/baseline/hold/scoring result file was modified.
- Only the two authorized formal files were edited:
  - `aquaculture_triples_v3.tsv`
  - `aquaculture_reasoning_paths_v3.md`

## Implemented Scope

Implemented formal candidates:
- CAND_DRAFT_V32_001
- CAND_DRAFT_V32_002
- CAND_DRAFT_V32_003
- CAND_DRAFT_V32_004
- CAND_DRAFT_V32_005
- CAND_DRAFT_V32_006

Not implemented:
- CAND_DRAFT_V32_007
- CAND_DRAFT_V32_008

## New Formal Triple Rows

New triple count: 6

Formal triple ID range:
- TV3_073 through TV3_078

| formal_triple_id | candidate_id | claim | topic_gate | source_ids |
|---|---|---|---|---|
| TV3_073 | CAND_DRAFT_V32_001 | CLAIM_PH_001 | pH-health/stress | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 |
| TV3_074 | CAND_DRAFT_V32_002 | CLAIM_PH_002 | pH-health/stress | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 |
| TV3_075 | CAND_DRAFT_V32_003 | CLAIM_WX_001 | water-exchange-management | SRC_WQ_001; SRC_PH_001; SRC_RAS_001; SRC_STRESS_001 |
| TV3_076 | CAND_DRAFT_V32_004 | CLAIM_WX_002 | water-exchange-management | SRC_WQ_001; SRC_RAS_001 |
| TV3_077 | CAND_DRAFT_V32_005 | CLAIM_NH3_001 | ammonia-management | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 |
| TV3_078 | CAND_DRAFT_V32_006 | CLAIM_NH3_002 | ammonia-management | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 |

## New Formal Path Sections

New path count: 3

Formal path ID range:
- PV3_011 through PV3_013

| formal_path_id | title | topic_gate | supporting_triple_ids |
|---|---|---|---|
| PV3_011 | pH 异常与鱼类健康应激边界 | pH-health/stress | TV3_073; TV3_074 |
| PV3_012 | 水质波动与换水处理管理边界 | water-exchange-management | TV3_075; TV3_076 |
| PV3_013 | 氨氮风险语境下的检测与投喂负荷边界 | ammonia-management | TV3_077; TV3_078 |

## Required Narrowing Applied

CAND_DRAFT_V32_005 was implemented with narrowed wording:
- Reduced feeding or abnormal behavior is a water-quality testing trigger under ammonia-risk context.
- It is not a direct ammonia diagnosis.

## Exclusions Preserved

Excluded claims not implemented:
- CLAIM_PH_003
- CLAIM_WX_003
- CLAIM_PH_004
- CLAIM_WX_004

Excluded sources not used:
- SRC_MM_001_ACTUAL
- SRC_PENDING_001_ACTUAL
- SRC_RAS_OLD
- Background-only sources SRC_MM_002, SRC_POND_001 and SRC_FEED_001

## Validation Boundary

This change log records implementation and static checks only. It does not claim evaluation success or broader method validation.
