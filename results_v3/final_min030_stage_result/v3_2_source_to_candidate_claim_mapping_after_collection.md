# v3.2 Source To Candidate Claim Mapping After Collection

## Boundary

This mapping is one-to-one between candidate claims and local source findings. It does not create formal IDs, does not update `source_registry`, and does not modify triples or paths.

Status values:

- `verified_candidate`: formal direct source support found locally.
- `needs_review`: draft can remain as boundary/method item but not verified.
- `source_gap`: no adequate formal direct source found locally.
- `reject`: candidate should not proceed in current form.

## QV3_017 Candidate Mapping

| candidate | candidate claim | mapped source file | source identity | supported claim | direct / adjacent | source quality | status |
|---|---|---|---|---|---|---|---|
| CAND_QV3_017_T1 | pH low / pH adjustment context may affect fish physiology and feeding stability. | `aquaculture_knowledge.txt`; `aquaculture_knowledge_v2.txt`; `v3_knowledge_migration_and_verification_table.tsv` | Internal item 6; K006; KV3_011 | Same internal claim, no external source identity. | direct internal only | internal draft / pending migration | source_gap |
| CAND_QV3_017_T2 | pH-low recovery should prefer observation-first / gradual recovery over one-time feeding increase. | `aquaculture_knowledge_v2.txt`; `aquaculture_knowledge_v2_review.md`; `knowledge_source_verification_table.tsv` | K006; K006 review; K006 verification row | K006 states gradual recovery, but verification row is pending. | direct internal only | internal draft; formal source missing | source_gap |
| CAND_QV3_017_T3 | pH-high ammonia evidence is adjacent background, not direct support for low-pH recovery. | `aquaculture_triples_v3.tsv`; `aquaculture_reasoning_paths_v3.md`; hold attribution files | Current v3 pH-high/ammonia evidence and failure attribution | Shows current pH evidence direction is pH-high/ammonia, not pH-low. | direct method evidence, not biological source | method/gate support | needs_review |
| CAND_QV3_017_P1 | pH-low -> feeding stability uncertainty -> observation-first recovery -> no one-time increase. | K006/KV3_011 local materials | Internal K006/KV3_011 | Direct internal support, no formal source. | direct internal only | pending | source_gap |
| CAND_QV3_017_P2 | Direct pH-low evidence absent -> pH-high evidence labeled adjacent/non-supporting. | current v3 triples/paths and hold attribution | v3 evidence direction + failed hold attribution | Supports gate behavior, not biological claim. | direct method support | method boundary | needs_review |

## QV3_029 Candidate Mapping

| candidate | candidate claim | mapped source file | source identity | supported claim | direct / adjacent | source quality | status |
|---|---|---|---|---|---|---|---|
| CAND_QV3_029_T1 | Water exchange is partial relief, not proof of full system stability. | `aquaculture_knowledge.txt`; `aquaculture_knowledge_v2.txt`; `v3_knowledge_migration_and_verification_table.tsv` | Internal item 14; K014; KV3_006 | Internal claim that water exchange may dilute ammonia/pollutants and has fluctuation boundary. | direct internal only | internal draft / pending migration | source_gap |
| CAND_QV3_029_T2 | Environmental fluctuation/stress after water exchange is a boundary reason against immediate unique feeding recovery. | K014/KV3_006/K028 materials | Internal K014/KV3_006 plus K028 | Water-exchange fluctuation is internal; feeding recovery extension remains unverified. | adjacent to feeding recovery | internal draft | source_gap |
| CAND_QV3_029_T3 | After water exchange, fish status and water stability should be considered before recovery-feeding claims. | `aquaculture_knowledge_v2.txt`; `aquaculture_knowledge_v2_review.md`; `knowledge_source_verification_table.tsv` | K028 | Direct internal claim; review table says literature verification needed. | direct internal only | internal/manual extension | source_gap |
| CAND_QV3_029_P1 | Water exchange partial relief -> possible fluctuation/incomplete stability -> observation boundary -> no immediate unique feeding recovery. | K014/KV3_006/K028 materials | Internal K014/KV3_006/K028 | Path is internally coherent but lacks formal direct source. | direct internal plus adjacent extension | pending | source_gap |
| CAND_QV3_029_P2 | Direct water-exchange evidence missing -> ammonia/filtering evidence labeled adjacent -> limited direct support. | hold attribution; current v3 triples/paths | Current failure attribution and v3 evidence gap | Supports gate behavior, not water-quality fact. | direct method support | method boundary | needs_review |

## Other Affected Boundary Candidates

| candidate | candidate claim | mapped source file | source identity | supported claim | direct / adjacent | source quality | status |
|---|---|---|---|---|---|---|---|
| CAND_QV3_018_T1/P1 | Strong ammonia / abnormal behavior should be separated from mild-ammonia evidence; explanation-only boundary. | `v3_knowledge_migration_and_verification_table.tsv`; `v3_knowledge_source_verification_worklist.md` | KV3_013/KV3_018 | Pending/partial strong-ammonia management boundary. | adjacent/partial | pending source | source_gap |
| CAND_QV3_020_T1/P1 | Nitrite conclusions remain candidate-only unless verified. | `aquaculture_triples_v3.tsv`; `aquaculture_reasoning_paths_v3.md` | TV3_019-TV3_025; PV3_003 | Current metadata explicitly marks nitrite evidence needs_review/partial. | direct metadata | method/status support | needs_review |
| CAND_QV3_028_T1/P1 | pH-high/ammonia verified single edges must be separated from partial composite feeding boundary. | `aquaculture_triples_v3.tsv`; `aquaculture_reasoning_paths_v3.md` | TV3_042-TV3_050; PV3_006 | Current metadata separates verified single edges from needs_review/partial composite path. | direct metadata | method/status support | needs_review |

## Mapping Summary

| status | candidates |
|---|---|
| verified_candidate | none |
| needs_review | CAND_QV3_017_T3/P2; CAND_QV3_029_P2; CAND_QV3_020_T1/P1; CAND_QV3_028_T1/P1 |
| source_gap | CAND_QV3_017_T1/T2/P1; CAND_QV3_029_T1/T2/T3/P1; CAND_QV3_018_T1/P1 |
| reject | none |

