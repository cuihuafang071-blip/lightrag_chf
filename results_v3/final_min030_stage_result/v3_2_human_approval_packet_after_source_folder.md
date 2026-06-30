# v3.2 Human Approval Packet After Source Folder Review

This packet is for human approval only. It is not an implementation plan and does not authorize modifications to triples, paths, TSVs, topic tags, scoring, sealed sets, baselines, hold sets, or experiment runners.

## Run Boundary Confirmation

- No API, runner, dry-run, rerun/rescore, hold, frozen30, baseline, or larger-sample command was run.
- No formal knowledge-base source, TSV, triple, path, topic tag, code file, or scoring artifact was modified.
- Original source files were not moved, deleted, renamed, or edited.
- No `.env`, API key, token, secret, or base URL was read or emitted.

## Human Approval Candidates

### Can enter human approval as verified_candidate

| source_id | file_name | approval_scope | claims_supported | approval_boundary |
|---|---|---|---|---|
| SRC_PH_001 | `FAO 技术报告《Water quality and fish health》.pdf` | Formal water-quality and fish-health source | CLAIM_PH_001, CLAIM_PH_002, CLAIM_WX_001 | Approve for pH/health/stress and water-quality variation only; not feeding-resume protocol. |
| SRC_WQ_001 | `EU Platform on Animal Welfare 的养殖鱼类水质与操作指南.pdf` | Formal fish welfare and water-quality guideline | CLAIM_PH_001, CLAIM_PH_002, CLAIM_PH_004 adjacent, CLAIM_WX_001, CLAIM_WX_002, CLAIM_WX_003 adjacent, CLAIM_WX_004 adjacent, CLAIM_NH3_001, CLAIM_NH3_002 | Approve for stable pH, sudden-change minimization, water exchange/treatment as management and monitoring behavior/condition. Do not approve direct recovery rules. |
| SRC_NH3_001 | `UF:IFAS Extension 的氨氮资料.pdf` | Formal ammonia management source | CLAIM_NH3_001, CLAIM_NH3_002 | Approve for ammonia-pH-temperature, reduced feeding as testing trigger, and temporary feed reduction when ammonia is present. |
| SRC_STRESS_001 | `Southern Regional Agricultural Center : Texas Aquaculture Extension.pdf` | Formal stress extension source | CLAIM_PH_002, CLAIM_WX_001; adjacent for CLAIM_PH_003 | Approve after bibliographic check for poor water quality and undesirable pH/ammonia/nitrite as stress conditions. |
| SRC_RAS_001 | `FAO:Eurofish 2022 版循环水养殖指南.pdf` | Formal RAS management source | CLAIM_WX_001, CLAIM_WX_002, CLAIM_NH3_001 adjacent, CLAIM_NH3_002 adjacent, CLAIM_PH_004 adjacent, CLAIM_WX_004 adjacent | Approve for RAS stable conditions and daily fish/water observation routines. Do not use as pond-specific exchange evidence. |
| SRC_MM_002 | `基于水质-声音-视觉融合的循环水养殖鱼类摄食强度识别_胡学龙.pdf` | Background perception source | CLAIM_MM_001; adjacent context for CLAIM_PH_003 | Approve as background only for multimodal feeding recognition. |
| SRC_POND_001 | `面向池塘养殖的鱼类摄食行为监测算法_杨慧威.pdf` | Background pond feeding-monitoring source | CLAIM_MM_002 | Approve as background only after metadata/date check. |
| SRC_FEED_001 | `基于鱼体运动特征和图像纹理特征的鱼类摄食行为识别与量化_黄志涛.pdf` | Background feeding-quantification source | CLAIM_MM_002 | Approve as background only. |

Verified_candidate count: 8.

### Retain as needs_review

| source_id | file_name | reason | allowed interim use |
|---|---|---|---|
| SRC_MM_001_ACTUAL | `基于视觉与水质特征融合的鱼类摄食行为识别模型_张铮.pdf` | Seed file says `张锋.pdf`, actual PDF says `张铮.pdf`. | Background only after human confirms filename/author mismatch. |
| SRC_PENDING_001_ACTUAL | `池塘养殖鱼类常见应激反应与应对方法_韦玉勤.pdf` | Seed expects `.caj`; actual folder has PDF. Source authority/conversion status needs review. | Do not approve for implementation. It may inform additional source collection. |
| SRC_RAS_OLD | `i4626e.pdf` | Older FAO/Eurofish RAS guide; 2022 guide is preferred. | Archive backup only. |

Needs_review count: 3.

### Still source_gap

| gap_id | gap_description | affected_claims | required next source |
|---|---|---|---|
| GAP_PH_FEED_RECOVERY_DIRECT | No direct formal source defines how feeding should resume after pH fluctuation. | CLAIM_PH_004 | Formal aquaculture health/welfare or extension source that explicitly links pH-event recovery, behavior observation and feeding restart. |
| GAP_WX_FEED_RECOVERY_DIRECT | No direct formal source says water exchange/treatment cannot be the immediate or only basis for feeding recovery. | CLAIM_WX_004; direct layer of CLAIM_WX_003 | Formal water-quality management or fish-health source describing post-water-exchange observation/recovery and feeding decision boundary. |
| GAP_CAJ_EXPECTED | Seed expected `池塘养殖鱼类常见应激反应与应对方法_韦玉勤.caj`; no CAJ was found. | Potential adjacent support for CLAIM_PH_003, CLAIM_WX_003 | Convert/provide CAJ text or confirm current PDF as approved replacement. |
| GAP_SEED_FILENAME | Seed names `基于视觉与水质特征融合的鱼类摄食行为识别模型_张锋.pdf`; actual file says `张铮.pdf`. | CLAIM_MM_001, CLAIM_MM_002 background | Human correction of seed metadata. |

### Reject / Not Evidence

| source_id | file_name | reason |
|---|---|---|
| SYS_DS_STORE | `.DS_Store` | Binary macOS metadata. |
| CONTROL_README | `README_source_folder.md` | Control instruction file, not evidence. |
| CONTROL_TEMPLATE | `source_note_template.md` | Template, not evidence. |
| CONTROL_CLAIMS | `claim_targets_v3_2.xlsx` | Claim target table, not evidence. |
| CONTROL_SEED | `source_inventory_manual_seed.xlsx` | Seed inventory, not evidence. |

## Claims With Direct Support

| claim_id | direct_support_sources |
|---|---|
| CLAIM_PH_001 | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 |
| CLAIM_PH_002 | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 |
| CLAIM_WX_001 | SRC_WQ_001; SRC_PH_001; SRC_RAS_001; SRC_STRESS_001 |
| CLAIM_WX_002 | SRC_WQ_001; SRC_RAS_001 |
| CLAIM_NH3_001 | SRC_NH3_001; SRC_WQ_001 |
| CLAIM_NH3_002 | SRC_NH3_001; SRC_WQ_001 |
| CLAIM_MM_001 | SRC_MM_002; SRC_MM_001_ACTUAL after metadata review |
| CLAIM_MM_002 | SRC_POND_001; SRC_FEED_001; SRC_MM_001_ACTUAL after metadata review |

## Claims With Adjacent Only / Direct Gap

| claim_id | current_support | approval_risk |
|---|---|---|
| CLAIM_PH_003 | adjacent | Formal pH/stress sources plus feeding-perception background do not give a direct formal pH-to-feeding-stability rule. |
| CLAIM_PH_004 | adjacent, direct source_gap | No direct post-pH-fluctuation feeding-resume source. |
| CLAIM_WX_003 | adjacent, direct boundary gap | Source supports water exchange/treatment as management, but "not equal recovery" is an inferred boundary. |
| CLAIM_WX_004 | adjacent, direct source_gap | No direct post-water-exchange feeding-resume source. |

## Candidate Implementation Boundary

May be prepared for later human-approved candidate implementation:
- pH abnormality and pH instability as fish-health/stress/welfare risks.
- Water-quality parameters are interrelated; sudden changes should be minimized.
- Water flow/exchange/treatment are management tools for appropriate water quality.
- Ammonia-specific pH/temperature/toxicity and feed-load/testing boundary.
- Background-only multimodal feeding perception claims.

Must not be implemented from this packet:
- No direct v3.2 implementation.
- No automatic feed recovery after pH fluctuation.
- No automatic feed recovery after water exchange or water treatment.
- No rule that water exchange/treatment equals system recovery.
- No source upgrade from needs_review to verified_candidate without human approval.
- No use of the pending CAJ seed item as verified evidence.
- No changes to triples, paths, TSVs, topic tags, formal knowledge sources, sealed scoring, baseline scoring or hold scoring.

## Approval Questions For Human Reviewer

1. Approve `SRC_PH_001`, `SRC_WQ_001`, `SRC_NH3_001`, `SRC_STRESS_001`, and `SRC_RAS_001` for formal water-quality/stress/ammonia/RAS candidate grounding?
2. Approve `SRC_MM_002`, `SRC_POND_001`, and `SRC_FEED_001` as background-only perception grounding?
3. Correct seed metadata for `SRC_MM_001` from `张锋` to `张铮`, or reject the actual PDF?
4. Confirm whether the `韦玉勤.pdf` file is an approved replacement for the expected `.caj`; otherwise request CAJ conversion/text verification.
5. Decide whether additional direct sources are required for post-pH-fluctuation and post-water-exchange feeding recovery before any implementation.
