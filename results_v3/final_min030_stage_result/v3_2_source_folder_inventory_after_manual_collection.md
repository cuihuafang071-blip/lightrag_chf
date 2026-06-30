# v3.2 Source Folder Inventory After Manual Collection

Scope: `/Users/cuihuafang/projects/LightRAG/source`

Run boundary:
- No API, runner, dry-run, rerun/rescore, hold, frozen30, baseline, or larger-sample command was run.
- No code, TSV, triples, paths, topic tags, knowledge source, sealed/baseline/hold scoring, or formal knowledge base file was modified.
- Original PDF/XLSX/MD files were not moved, deleted, renamed, or edited.
- No `.env`, API key, token, secret, or base URL file was read or emitted.

## Field Check

`claim_targets_v3_2.xlsx` was readable. Required fields found:
`claim_id`, `target_sample`, `claim_text`, `priority`, `expected_support`.

`source_inventory_manual_seed.xlsx` was readable. Required fields found:
`source_id`, `file_name`, `category`, `priority`, `note`.

Seed-file mismatch notes:
- Seed row `SRC_MM_001` names `基于视觉与水质特征融合的鱼类摄食行为识别模型_张锋.pdf`, but the folder contains `基于视觉与水质特征融合的鱼类摄食行为识别模型_张铮.pdf`.
- Seed row `SRC_PENDING_001` names `池塘养殖鱼类常见应激反应与应对方法_韦玉勤.caj`, but the folder contains `池塘养殖鱼类常见应激反应与应对方法_韦玉勤.pdf`.
- No actual `.caj` file was found in the source folder. No rename was performed.

## Raw File Scan

| source_id | file_name | file_type | size_bytes | readable | category | main_use | risk_note |
|---|---:|---:|---:|---|---|---|---|
| SYS_DS_STORE | `.DS_Store` | binary system artifact | 6148 | no for source review | archive | Ignore | macOS metadata, not an evidence source. |
| SRC_WQ_001 | `EU Platform on Animal Welfare 的养殖鱼类水质与操作指南.pdf` | PDF | 2392542 | yes, text extractable | formal_water_quality | Water quality, pH stability, sudden changes, welfare, water exchange/treatment | Good candidate for formal water-quality and welfare boundary. |
| SRC_PH_001 | `FAO 技术报告《Water quality and fish health》.pdf` | PDF | 870732 | yes, text extractable | formal_water_quality | pH, water-quality variation, fish health, physiological stress | Older FAO technical paper, strong formal background; not an operational feeding-resume protocol. |
| SRC_RAS_001 | `FAO:Eurofish 2022 版循环水养殖指南.pdf` | PDF | 3538787 | yes, text extractable | formal_ras | RAS stability, fish and water management, daily routines, water quality and flow | RAS-specific; useful for boundary, not pond exchange proof. |
| CONTROL_README | `README_source_folder.md` | Markdown | 800 | yes | archive | Control instruction file | Not an evidence source. |
| SRC_STRESS_001 | `Southern Regional Agricultural Center : Texas Aquaculture Extension.pdf` | PDF | 653005 | yes, text extractable | formal_stress | Stress, poor water quality, undesirable pH, ammonia/nitrite, monitoring | Source is rendered from The Fish Site page carrying SRAC/Texas attribution; needs human bibliographic approval. |
| SRC_NH3_001 | `UF:IFAS Extension 的氨氮资料.pdf` | PDF | 1264061 | yes, text extractable | formal_water_quality | Ammonia, pH, temperature, reduced feeding, water testing, feed reduction | Strong direct ammonia management source. |
| CONTROL_CLAIMS | `claim_targets_v3_2.xlsx` | XLSX | 10305 | yes | archive | Claim target control table | Not an evidence source. |
| SRC_RAS_OLD | `i4626e.pdf` | PDF | 11572217 | yes, text extractable | archive | Older FAO/Eurofish RAS backup | Archive only because 2022 RAS guide is preferred. |
| CONTROL_SEED | `source_inventory_manual_seed.xlsx` | XLSX | 10802 | yes | archive | Manual seed inventory | Not an evidence source; contains filename mismatch notes above. |
| CONTROL_TEMPLATE | `source_note_template.md` | Markdown | 669 | yes | archive | Source note template | Not an evidence source. |
| SRC_MM_002 | `基于水质-声音-视觉融合的循环水养殖鱼类摄食强度识别_胡学龙.pdf` | PDF | 2073654 | yes, text extractable | feeding_perception | Water-quality, sound, vision fusion for feeding-intensity recognition | Background candidate only; do not use as water-quality operation proof. |
| SRC_MM_001_ACTUAL | `基于视觉与水质特征融合的鱼类摄食行为识别模型_张铮.pdf` | PDF | 2100010 | yes, text extractable | feeding_perception | Visual and water-quality feature fusion for feeding behavior recognition | Seed names `张锋`; actual file says `张铮`. Needs human review before approval. |
| SRC_FEED_001 | `基于鱼体运动特征和图像纹理特征的鱼类摄食行为识别与量化_黄志涛.pdf` | PDF | 2526823 | yes, text extractable | feeding_perception | Motion and image texture features for feeding recognition and quantification | Background candidate only. |
| SRC_PENDING_001_ACTUAL | `池塘养殖鱼类常见应激反应与应对方法_韦玉勤.pdf` | PDF | 939165 | yes, text extractable | pending_verification | Pond stress, water-quality change, pH/ammonia ranges, water exchange advice | Seed says `.caj`; actual PDF is readable but should remain needs_review, not approval-ready. |
| SRC_POND_001 | `面向池塘养殖的鱼类摄食行为监测算法_杨慧威.pdf` | PDF | 2014907 | yes, text extractable | feeding_perception | Pond sonar feeding monitoring, spatial position, aggregation, activity | Background candidate only; article date is 2026 and should be human-checked before formal use. |

## Category Inventory

### formal_water_quality

| source_id | candidate_status | main_use | risk_note |
|---|---|---|---|
| SRC_PH_001 | verified_candidate | Supports pH, water-quality variation, fish health and stress. | Does not directly define post-pH-fluctuation feeding-resume rules. |
| SRC_WQ_001 | verified_candidate | Supports interrelated water parameters, pH stability, sudden-change minimization, water exchange/treatment for welfare. | Good formal guideline, but not a direct implementation protocol for v3.2. |
| SRC_NH3_001 | verified_candidate | Supports ammonia-pH-temperature relationship, reduced feeding as a behavior trigger for water testing, and temporary feed reduction when ammonia is present. | Ammonia-specific; do not overextend to generic pH recovery. |

### formal_stress

| source_id | candidate_status | main_use | risk_note |
|---|---|---|---|
| SRC_STRESS_001 | verified_candidate | Supports stress as a disease/mortality factor and poor water quality including undesirable pH/ammonia/nitrite as stress conditions. | Bibliographic source should be checked because PDF is a web-rendered article carrying SRAC/Texas attribution. |

### formal_ras

| source_id | candidate_status | main_use | risk_note |
|---|---|---|---|
| SRC_RAS_001 | verified_candidate | Supports stable RAS conditions, water and fish management, daily behavior/water-quality observation, flow and water-quality routines. | RAS-specific; not direct pond water-exchange evidence. |

### feeding_perception

| source_id | candidate_status | main_use | risk_note |
|---|---|---|---|
| SRC_MM_001_ACTUAL | needs_review | Supports visual + water-quality feature fusion for feeding behavior recognition. | Seed filename mismatch `张锋` vs actual `张铮`; background only until human approval. |
| SRC_MM_002 | verified_candidate | Supports water-quality + sound + vision fusion for feeding-intensity recognition. | Background only; not an operation-management source. |
| SRC_POND_001 | verified_candidate | Supports pond sonar monitoring using vertical position, aggregation density and activity level. | Background only; publication metadata should be human-checked because it is 2026. |
| SRC_FEED_001 | verified_candidate | Supports motion feature + image texture feeding behavior recognition and quantification. | Background only; not water-quality operation guidance. |

### pending_verification

| source_id | candidate_status | main_use | risk_note |
|---|---|---|---|
| SRC_PENDING_001_ACTUAL | needs_review | May support pond stress, water-quality deterioration, appetite reduction, and water-exchange method. | Seed references CAJ, but folder contains PDF. Keep as needs_review; do not mark approval-ready. |
| MISSING_SRC_PENDING_001_CAJ | source_gap | Expected CAJ from seed row. | Actual CAJ absent; no CAJ text verification possible. |

### archive

| source_id | candidate_status | main_use | risk_note |
|---|---|---|---|
| SRC_RAS_OLD | needs_review | Older FAO/Eurofish RAS backup for stable conditions and daily routines. | Use only if 2022 RAS source is rejected or unavailable. |
| CONTROL_README | reject | Folder instruction/control. | Not an evidence source. |
| CONTROL_TEMPLATE | reject | Source note template. | Not an evidence source. |
| CONTROL_CLAIMS | reject | Claim target table. | Not an evidence source. |
| CONTROL_SEED | reject | Manual seed table. | Not an evidence source; has mismatch notes. |
| SYS_DS_STORE | reject | macOS metadata. | Ignore. |

## Rename / Metadata Proposals Only

No file was renamed. Proposed human-review actions:
- Confirm whether `SRC_MM_001` should be `张铮` rather than `张锋` in the seed inventory.
- Confirm whether `池塘养殖鱼类常见应激反应与应对方法_韦玉勤.pdf` is an approved PDF conversion/replacement for the seed `.caj` item.
- Consider replacing colon characters in future source filenames only if the project later adopts a filename-normalization policy. No such change was made here.
