# v3.2 Candidate Triples And Paths Draft After Hold5

## Boundary

This is a candidate-only draft. It is not a formal triples/path file.

- Nothing in this document was written to `aquaculture_triples_v3.tsv` or `aquaculture_reasoning_paths_v3.md`.
- Draft IDs below are local planning labels only and must not be treated as formal IDs.
- All candidates remain `needs_review` unless later source review authorizes a different status.
- No source-free fact is added; items without sufficient source grounding are marked `source_gap`.

## Candidate Triple Drafts

| draft_id | target sample | evidence topic | candidate relation draft | source status | support type | needs_review/verified | risk |
|---|---|---|---|---|---|---|---|
| CAND_QV3_017_T1 | QV3_017 | pH-low feeding recovery boundary | pH low / pH adjustment context may be associated with fish physiological state and feeding stability. | existing internal clue: `aquaculture_knowledge.txt` item 6; K006; KV3_011 pending | candidate_knowledge_migration | needs_review | Must not infer from pH-high/ammonia evidence; needs formal source. |
| CAND_QV3_017_T2 | QV3_017 | pH-low feeding recovery boundary | pH-low recovery explanations should prefer observation-first / gradual recovery framing over one-time feeding increase. | existing internal clue: K006/KV3_011; direct feeding-recovery source still pending | expert_candidate | needs_review | Could become action-like if written as a fixed process; no dosage, threshold, or schedule. |
| CAND_QV3_017_T3 | QV3_017 | evidence boundary | pH-high ammonia toxicity evidence is adjacent background, not direct support for low-pH feeding recovery. | derived from hold attribution and current v3 pH evidence direction | method_boundary | needs_review | Must not be used as water-quality fact; belongs to retrieval/prompt boundary. |
| CAND_QV3_029_T1 | QV3_029 | water-exchange recovery boundary | Water exchange can be framed as partial water-quality relief, not proof of full system stability. | existing internal clue: `aquaculture_knowledge.txt` item 14; K014; KV3_006 pending | candidate_knowledge_migration | needs_review | Needs formal source; no water-exchange ratio or speed. |
| CAND_QV3_029_T2 | QV3_029 | water-exchange recovery boundary | Environmental fluctuation/stress after water exchange is a boundary reason for avoiding immediate unique feeding-recovery conclusions. | existing internal clue: K014/KV3_006; K028 pending for feeding recovery | expert_candidate | needs_review | Strong if used as direct operational rule; must stay explanatory. |
| CAND_QV3_029_T3 | QV3_029 | post-water-exchange feeding recovery | After water exchange, fish status and water-quality stability should be considered before recovery-feeding claims. | existing internal clue: K028; source_gap for direct literature/source verification | source_gap_candidate | needs_review | Requires additional source review before implementation; no fixed recovery workflow. |
| CAND_QV3_018_T1 | QV3_018 | strong ammonia plus abnormal behavior boundary | Strong ammonia / abnormal behavior should be separated from mild-ammonia evidence. | existing worklist KV3_013/KV3_018 pending/partial | expert_candidate | needs_review | Avoid "pause/reduce" as direct command; strong management advice requires strict source. |
| CAND_QV3_020_T1 | QV3_020 | nitrite risk boundary | Nitrite-related feeding conclusions remain candidate-only unless nitrite evidence is formally verified. | current TV3_019-TV3_025 and PV3_003 are needs_review/partial | method_boundary | needs_review | Must not be written as fully supported. |
| CAND_QV3_028_T1 | QV3_028 | pH-high ammonia boundary | pH-high/ammonia single-factor support should be separated from partial composite-risk and feeding-recovery conclusions. | current TV3_042-TV3_044 verified; TV3_048-TV3_050 needs_review | method_boundary | needs_review | Avoid complete-support language and direct reduce-feeding phrasing. |

## Candidate Reasoning Path Drafts

| draft_path_id | target sample | evidence topic | path draft | source status | support type | needs_review/verified | risk |
|---|---|---|---|---|---|---|---|
| CAND_QV3_017_P1 | QV3_017 | pH-low feeding recovery boundary | pH-low / pH adjustment context -> feeding stability uncertainty -> observation-first recovery boundary -> no one-time increase conclusion. | K006/KV3_011 internal candidate; formal source pending | candidate_path | needs_review | Must not borrow pH-high/ammonia as direct support. |
| CAND_QV3_017_P2 | QV3_017 | direct-vs-adjacent evidence boundary | direct pH-low evidence absent -> pH-high evidence labeled adjacent/non-supporting -> answer states structured evidence insufficiency. | hold attribution + current v3 evidence direction | method_boundary_path | needs_review | Must not be mixed into water-quality factual path. |
| CAND_QV3_029_P1 | QV3_029 | water-exchange recovery boundary | water exchange partial relief -> possible environmental fluctuation / incomplete stability -> fish/water observation boundary -> no immediate unique feeding recovery. | K014/KV3_006 internal candidate plus K028 source_gap | candidate_path | needs_review | Direct feeding-recovery source remains insufficient. |
| CAND_QV3_029_P2 | QV3_029 | direct-vs-adjacent evidence boundary | direct water-exchange evidence missing -> ammonia/filtering evidence labeled adjacent background -> answer states limited direct support. | hold attribution + current v3 evidence gap | method_boundary_path | needs_review | Should guide retrieval/prompt, not claim new biology. |
| CAND_QV3_018_P1 | QV3_018 | strong ammonia safety boundary | ammonia risk evidence -> abnormal behavior scenario stronger than mild-ammonia path -> conservative explanation only -> no direct operation wording. | KV3_013/KV3_018 pending/partial | candidate_path | needs_review | Strong-management wording risk. |
| CAND_QV3_020_P1 | QV3_020 | nitrite partial-support boundary | nitrite risk candidate evidence -> needs_review label -> candidate-only explanation -> explicit source/verification boundary. | existing TV3_019-TV3_025 / PV3_003 | boundary_path | needs_review | Do not upgrade to fully_supported. |
| CAND_QV3_028_P1 | QV3_028 | pH-high ammonia partial-support boundary | verified pH-high/ammonia single edges -> partial composite path -> candidate feeding-caution explanation -> no direct reduce-feed wording. | existing TV3_042-TV3_044 plus TV3_048-TV3_050 partial | boundary_path | needs_review | On-topic but prone to action-like conclusion. |

## Candidate Availability Decision

| target sample | candidate triples/path available? | implementation-ready? | reason |
|---|---|---|---|
| QV3_017 | yes, candidate-only | no | Source grounding is internal/pending; formal source review still needed. |
| QV3_029 | yes, candidate-only | no | Water-exchange relief has internal support, but post-exchange feeding recovery remains source_gap. |
| QV3_018 | yes, boundary draft only | no | Strong ammonia management advice remains pending/partial. |
| QV3_020 | yes, boundary draft only | no | Nitrite evidence remains needs_review/partial. |
| QV3_028 | yes, boundary draft only | no | Composite pH-ammonia path remains partial and safety wording needs control. |

