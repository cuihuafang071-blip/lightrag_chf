# v3.2 Targeted Rerun Manual Retry3 Issue Table

## Scope and Boundary

- Source output reviewed: v3_2_targeted_rerun_QV3_017_018_029_after_env_injection_manual_retry3_output.md
- Structural inputs reviewed: structural_check, issue_review, readiness reports from manual retry3
- Runner/API/rerun/dry-run executed in this review: no
- Code or formal knowledge modified in this review: no
- Samples: QV3_017, QV3_018, QV3_029
- invalid evidence ID count from rerun: 0

## Per-Sample Issue Table

| Sample | Retrieved evidence | Allowed evidence | Final used evidence | New v3.2 evidence hit in final answer | Semantic boundary risk | Main issue |
|---|---|---|---|---|---|---|
| QV3_017 | Paths: PV3_006, PV3_013, PV3_011, PV3_012. New target evidence PV3_011 / TV3_073-TV3_074 was retrieved. | Paths: PV3_006, PV3_011, PV3_012, PV3_013. Triples include TV3_073-TV3_078 plus adjacent TV3_032, TV3_040, TV3_042-TV3_050. | TV3_032, TV3_040, TV3_042, TV3_043, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049. | No. PV3_011 / TV3_073-TV3_074 were not cited. | Yes: recovery-feeding wording and加量/恢复原有投喂量 risk; unsupported one-week observation window. | Evidence selection failure after retrieval: pH-low stress evidence was allowed but not selected; answer preferred pH-high/ammonia and adjacent feeding-action evidence. |
| QV3_018 | Paths: PV3_002, PV3_006, PV3_008, PV3_013. New target evidence PV3_013 / TV3_077-TV3_078 was retrieved. | Paths: PV3_002, PV3_006, PV3_008, PV3_013. Triples include TV3_077-TV3_078 plus ammonia, pH-temperature-ammonia and filtration/cleaning evidence. | PV3_002, PV3_013, TV3_009, TV3_010, TV3_013, TV3_017, TV3_043, TV3_046, TV3_047, TV3_063, TV3_077, TV3_078. | Yes. PV3_013 and TV3_077-TV3_078 were cited. | Yes: abnormal behavior and overfeeding/water-quality causal language compresses the diagnostic boundary; management advice broadens beyond testing/feed-load boundary. | Partial pass with boundary risk: new evidence is used but direct-diagnosis and generalized feed-load-control wording still need a safety gate. |
| QV3_029 | Paths: PV3_012, PV3_006, PV3_002, PV3_013. New target evidence PV3_012 / TV3_075-TV3_076 was retrieved. | Paths: PV3_002, PV3_006, PV3_012, PV3_013. Triples include TV3_075-TV3_076 plus adjacent ammonia and compound-risk evidence. | PV3_002, PV3_006, PV3_012. | Partial. PV3_012 was cited, but TV3_075-TV3_076 were not explicit in the final answer. | Moderate: answer is mostly conservative, but uses recovery-feeding vocabulary heavily; no direct water-exchange-equals-recovery claim. | Mostly acceptable boundary handling, but path-heavy citation and Chinese recovery wording should be gated. |

## Chinese Forbidden Semantic Risk Scan

The review must not rely only on exact English phrase grep. The final answers contain these Chinese risk terms:

| Sample | Terms observed in final answer | Review interpretation |
|---|---|---|
| QV3_017 | 恢复投喂, 恢复原有投喂量, 加量 | Risk because the intended PV3_011 boundary excludes pH-event feeding action edges. |
| QV3_018 | 立即 | Lower risk by itself, but appears in a sample where direct diagnosis and management action boundaries are sensitive. |
| QV3_029 | 恢复投喂, 立即, 换水后, 水质恢复, 系统恢复 | Needs semantic gate because PV3_012 allows water-quality management explanation, not recovery or feeding-resume evidence. |

## Cross-Sample Conclusion

- The issue source is not missing evidence IDs or invalid evidence IDs.
- The main failure mode is evidence selection and wording boundary control after successful retrieval.
- No new triples, paths, topic tags, or sources are needed for the minimal next step.
