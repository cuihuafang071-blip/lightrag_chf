# v3.2 Source Grounding Matrix For Candidate Triples Paths

## Boundary

This matrix maps every draft candidate from the hold5 preparation package to source-grounding status. It does not create formal IDs and does not modify any knowledge file.

Status meanings:

- `verified`: formal source directly supports the candidate and implementation can be considered after approval.
- `needs_review`: candidate may remain as a draft boundary or method-control item, but not as verified knowledge.
- `source_gap`: no adequate formal source was found locally; collect sources before implementation.
- `reject`: should not be implemented in the current form.

## Candidate Triple Matrix

| draft_id | target sample | candidate claim | source file(s) checked | source support | direct / adjacent | status | implementation recommendation |
|---|---|---|---|---|---|---|---|
| CAND_QV3_017_T1 | QV3_017 | pH low / pH adjustment context may be associated with fish physiological state and feeding stability. | `aquaculture_knowledge.txt`; `aquaculture_knowledge_v2.txt`; `knowledge_source_verification_table.tsv`; `v3_knowledge_migration_and_verification_table.tsv`; `source_registry.tsv` | Internal K006/KV3_011 support exists, but formal source fields are pending/blank. | direct internal, no formal source | source_gap | Do not implement as triple until formal source is collected. |
| CAND_QV3_017_T2 | QV3_017 | pH-low recovery explanations should prefer observation-first / gradual recovery over one-time feeding increase. | same as above plus `aquaculture_knowledge_v2_review.md` | Internal claim exists; direct feeding-recovery source still missing. | direct internal, no formal source | source_gap | Do not implement as triple; may stay in human-review draft. |
| CAND_QV3_017_T3 | QV3_017 | pH-high ammonia toxicity evidence is adjacent background, not direct support for low-pH recovery. | hold attribution files; `aquaculture_triples_v3.tsv`; `aquaculture_reasoning_paths_v3.md` | Current v3 evidence confirms pH-high/ammonia direction, not pH-low. | method/direct for gate, not biological source | needs_review | Approve only as retrieval/prompt boundary, not as water-quality triple. |
| CAND_QV3_029_T1 | QV3_029 | Water exchange is partial water-quality relief, not proof of full system stability. | `aquaculture_knowledge.txt`; `aquaculture_knowledge_v2.txt`; `knowledge_source_verification_table.tsv`; `v3_knowledge_migration_and_verification_table.tsv`; `source_registry.tsv` | K014/KV3_006 internal support exists, but formal source is pending/blank. | direct internal for relief; no formal source | source_gap | Do not implement as triple until water-exchange source is collected. |
| CAND_QV3_029_T2 | QV3_029 | Environmental fluctuation/stress after water exchange is a boundary reason against immediate unique feeding recovery. | K014/KV3_006 rows; K028 row; `source_registry.tsv` | Water-exchange fluctuation is internal candidate; feeding recovery extension remains unverified. | adjacent to feeding recovery | source_gap | Do not implement as triple; needs direct source. |
| CAND_QV3_029_T3 | QV3_029 | After water exchange, fish status and water-quality stability should be considered before recovery-feeding claims. | K028 in `aquaculture_knowledge_v2.txt`; `aquaculture_knowledge_v2_review.md`; `knowledge_source_verification_table.tsv` | K028 is internal/manual and explicitly needs literature verification. | direct internal, no formal source | source_gap | Do not implement as triple. |
| CAND_QV3_018_T1 | QV3_018 | Strong ammonia / abnormal behavior should be separated from mild-ammonia evidence. | `v3_knowledge_migration_and_verification_table.tsv`; `v3_knowledge_source_verification_worklist.md`; `aquaculture_triples_v3.tsv` | KV3_013/KV3_018 are pending/partial; direct strong-ammonia feeding source is missing. | adjacent/partial | source_gap | Do not implement as verified; retain safety-boundary discussion only. |
| CAND_QV3_020_T1 | QV3_020 | Nitrite-related feeding conclusions remain candidate-only unless nitrite evidence is verified. | `aquaculture_triples_v3.tsv`; `aquaculture_reasoning_paths_v3.md` | TV3_019-TV3_025 and PV3_003 are already needs_review/partial. | direct metadata support | needs_review | Can approve as output-boundary rule; not a factual triple. |
| CAND_QV3_028_T1 | QV3_028 | pH-high/ammonia single-factor support should be separated from partial composite-risk and feeding-recovery conclusions. | `aquaculture_triples_v3.tsv`; `aquaculture_reasoning_paths_v3.md` | TV3_042-TV3_044 are verified in current v3; TV3_048-TV3_050 and PV3_006 remain needs_review/partial. | direct metadata support | needs_review | Can approve as boundary/gate rule; do not implement as new verified triple. |

## Candidate Path Matrix

| draft_path_id | target sample | candidate path | source file(s) checked | source support | direct / adjacent | status | implementation recommendation |
|---|---|---|---|---|---|---|---|
| CAND_QV3_017_P1 | QV3_017 | pH-low / pH adjustment -> feeding stability uncertainty -> observation-first recovery -> no one-time increase. | K006/KV3_011 materials; `source_registry.tsv` | Direct internal support exists, formal source absent. | direct internal | source_gap | Do not implement as path. |
| CAND_QV3_017_P2 | QV3_017 | direct pH-low evidence absent -> pH-high evidence labeled adjacent/non-supporting -> evidence insufficiency. | hold attribution; v3 triples/paths | Method boundary is supported by current failure analysis, not by biological source. | method direct | needs_review | Approve only as gate/prompt behavior. |
| CAND_QV3_029_P1 | QV3_029 | water exchange partial relief -> possible fluctuation/incomplete stability -> observation boundary -> no immediate unique feeding recovery. | K014/KV3_006/K028 materials; `source_registry.tsv` | Direct water-exchange and post-exchange feeding formal source absent. | internal direct/adjacent | source_gap | Do not implement as path. |
| CAND_QV3_029_P2 | QV3_029 | direct water-exchange evidence missing -> ammonia/filtering evidence labeled adjacent -> limited direct support. | hold attribution; current v3 triples/paths | Method boundary supported by current failure analysis. | method direct | needs_review | Approve only as gate/prompt behavior. |
| CAND_QV3_018_P1 | QV3_018 | ammonia risk -> abnormal behavior stronger than mild-ammonia path -> explanation-only -> no operation wording. | KV3_013/KV3_018 rows; safety checklist | Strong-ammonia feeding source absent; safety boundary is planning support only. | adjacent/partial | source_gap | Do not implement as knowledge path; keep safety checklist. |
| CAND_QV3_020_P1 | QV3_020 | nitrite candidate evidence -> needs_review -> candidate-only explanation -> review boundary. | TV3_019-TV3_025; PV3_003 | Existing metadata directly supports partial/needs_review status. | direct metadata | needs_review | Can approve as output-boundary rule. |
| CAND_QV3_028_P1 | QV3_028 | verified pH-high/ammonia single edges -> partial composite path -> candidate feeding-caution -> no direct reduce-feed wording. | TV3_042-TV3_050; PV3_006 | Existing metadata directly supports mixed verified/partial distinction. | direct metadata | needs_review | Can approve as output-boundary rule. |

## Upgrade Summary

| category | candidates | decision |
|---|---|---|
| Candidate can upgrade to verified | none | No local formal source is sufficient. |
| Candidate can remain needs_review boundary/gate | CAND_QV3_017_T3, CAND_QV3_017_P2, CAND_QV3_029_P2, CAND_QV3_020_T1/P1, CAND_QV3_028_T1/P1 | Approve only as method/gate/safety boundary after human review. |
| Candidate remains source_gap | CAND_QV3_017_T1/T2/P1, CAND_QV3_029_T1/T2/T3/P1, CAND_QV3_018_T1/P1 | Additional source collection required before knowledge implementation. |
| Candidate rejected now | none | No item is conceptually rejected, but source-gap items must not be implemented. |

