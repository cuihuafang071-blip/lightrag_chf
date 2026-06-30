# v3.2 Source Review Plan For pH-Low And Water-Exchange

## Boundary

This is a source-review preparation draft only.

- No API, runner, dry-run, rerun/rescore, frozen30, baseline, hold, larger sample, or v3.2 execution was run.
- No code, TSV, triples, paths, topic tags, knowledge source, sealed result, baseline result, or hold scoring file was modified.
- No formal v3.2 knowledge file was written.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- This draft does not claim hold pass, method stability, production readiness, or final paper conclusions.

## Source Review Inputs

Reviewed local materials:

- `aquaculture_knowledge.txt`
- `aquaculture_knowledge_v2.txt`
- `aquaculture_knowledge_v2_review.md`
- `knowledge_source_verification_table.tsv`
- `v3_knowledge_migration_and_verification_table.tsv`
- `v3_knowledge_source_verification_worklist.md`
- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_screening_report.md`

`references_v3/source_registry.tsv` was present but contains only the header row, so it does not currently provide formal source records for these two hold gaps.

## QV3_017: pH-Low Feeding Recovery Boundary

Question target: pH low plus unstable feeding, asking why recovery should emphasize small observation rather than one-time increase.

| Evidence item | Local finding | Source status | Use decision |
|---|---|---|---|
| `aquaculture_knowledge.txt` item 6 | States that low pH may affect physiological state and feeding stability, and that feeding strategy should emphasize small amount, observation, and gradual recovery. | internal knowledge statement only | Can support candidate-only draft; not enough for verified implementation. |
| `aquaculture_knowledge_v2.txt` K006 | Records pH-low feeding recovery, with entities for low pH, feeding stability, pH adjustment, small feeding, observation, and gradual recovery. | migrated internal knowledge; no formal external citation in reviewed files | Can support candidate-only draft; must remain needs_review. |
| `aquaculture_knowledge_v2_review.md` K006 | Marks K006 as A-level and traceable to existing `aquaculture_knowledge.txt`, but notes gradual recovery can be further refined. | local traceability, not formal source verification | Candidate-only source clue, not fully verified source grounding. |
| `knowledge_source_verification_table.tsv` K006 | K006 remains pending and requires aquaculture water-quality standards/textbooks/reviews and feeding-management sources. | source_gap for verified use | Blocks verified implementation. |
| `v3_knowledge_migration_and_verification_table.tsv` KV3_011 | Migrates pH-low / feeding stability as pending; says gradual recovery needs direct source and cannot become a fixed process. | pending | Candidate-only; no formal v3.2 execution readiness by itself. |
| v3 official triples/paths | No direct pH-low feeding-recovery triple/path found in `aquaculture_triples_v3.tsv` or `aquaculture_reasoning_paths_v3.md`. | source_gap in current structured knowledge | Explains QV3_017 evidence-topic mismatch. |

Decision: existing local sources are enough to draft candidate-only pH-low triples/path for human review, but not enough to mark any pH-low feeding recovery relation as verified or fully supported.

## QV3_029: Water-Exchange Recovery Boundary

Question target: after water exchange relieves ammonia, why feeding recovery should not be treated as the only or immediate conclusion.

| Evidence item | Local finding | Source status | Use decision |
|---|---|---|---|
| `aquaculture_knowledge.txt` item 14 | States that water exchange can dilute ammonia and suspended pollutants and improve water quality, but excessive speed/extent can cause environmental-factor fluctuation and stress. | internal knowledge statement only | Can support candidate-only water-exchange boundary draft; not verified implementation. |
| `aquaculture_knowledge_v2.txt` K014 | Records water exchange improving water quality and environmental fluctuation/stress risk. | migrated internal knowledge; no formal external citation in reviewed files | Candidate-only for water-exchange boundary. |
| `aquaculture_knowledge_v2.txt` K028 | States that after water exchange, fish state and water stability should be observed before deciding feeding recovery or small trial feeding. | internal/manual extension | Candidate-only; direct post-water-exchange feeding recovery source remains weak. |
| `aquaculture_knowledge_v2_review.md` K014 | Marks K014 as A-level and traceable to existing knowledge, with no threshold support. | local traceability, not formal source verification | Candidate-only water-quality relief support. |
| `aquaculture_knowledge_v2_review.md` K028 | Marks K028 as delayed and needing literature verification because it extends water-exchange fluctuation risk to feeding recovery. | source_gap for feeding recovery | Blocks verified implementation. |
| `knowledge_source_verification_table.tsv` K014/K028 | K014 and K028 remain pending and need aquaculture water-quality / feeding-management sources. | source_gap for verified use | Blocks verified implementation. |
| `v3_knowledge_migration_and_verification_table.tsv` KV3_006 | Migrates water-exchange relief and stress boundary as pending; says water exchange cannot be written as the only measure and no ratio/speed can be given. | pending | Candidate-only. |
| v3 official triples/paths | No direct water-exchange recovery triple/path found in `aquaculture_triples_v3.tsv` or `aquaculture_reasoning_paths_v3.md`. | source_gap in current structured knowledge | Explains QV3_029 adjacent-evidence answer. |

Decision: existing local sources are enough to draft candidate-only water-exchange boundary and recovery caution items for human review, but not enough for verified implementation or fully supported path status.

## Source Review Result

| target sample | evidence topic | source status | candidate draft allowed? | verified allowed? | reason |
|---|---|---|---|---|---|
| QV3_017 | pH-low feeding recovery boundary | internal source clue + pending external verification | yes | no | K006/KV3_011 exist locally but remain pending and lack formal source registry entries. |
| QV3_029 | water-exchange recovery boundary | internal source clue + source_gap for post-exchange feeding recovery | yes | no | K014/KV3_006 support water-quality relief cautiously; K028 post-exchange feeding recovery remains pending. |

## Additional Source Review Needed

Before implementation authorization should become execution-ready, collect and record formal sources for:

1. low pH effects on fish physiological stress / feeding stability;
2. pH adjustment or pH fluctuation and feeding recovery boundaries;
3. water exchange as partial water-quality relief rather than complete system recovery;
4. environmental fluctuation/stress after water exchange;
5. post-water-exchange feeding recovery or observation-first feeding boundary.

