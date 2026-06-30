# v3.2 Minimal Gate Code-Change Proposal

## Scope

This is a code-change proposal only.

- API/runner/dry-run/rerun executed: no
- Code modified: no
- Formal triples/paths/questions/source/topic tags modified: no
- New triples/paths/source needed: no

## Runner Code Areas Located

| Flow area | Current location in run_evidence_constrained_path_tests_v3.py | Proposal use |
|---|---:|---|
| topic hint / topic gate detection | lines 49-74, `topic_hints_for_record` | Add v3.2 target-topic detection or keep hints and add a separate v3.2 gate context helper. |
| retrieval / rerank / path ranking | lines 773-779 in `run_records`; existing traceability gate at lines 355-450 | Apply post-rerank promote/demote gate before `apply_min_rerank_score`. |
| allowed evidence ID construction | lines 222-262, `build_evidence_check`; called at lines 798-803 and 819-823 | Leave allowed-ID logic unchanged; issue is not invalid IDs. |
| final prompt construction | lines 590-675, `build_prompt`; answer structure at line 674 | Add v3.2 topic-specific prompt constraints derived from gate context. |
| final answer evidence selection / citation instruction | lines 651-662 general prompt rules; lines 613-618 existing v3.1 microfix idea | Add required primary-citation constraints for PV3_011, PV3_013, PV3_012 topics. |
| invalid evidence / forbidden wording / risk check | lines 265-300 and 900-905 | Add Chinese semantic risk detector and append warnings/fail tags to `non_evidence_risks`. |

## Minimal Design

Add a small v3.2 gate layer inside `run_evidence_constrained_path_tests_v3.py`:

1. `detect_v3_2_gate_context(record)` returns one or more contexts: `ph_health_stress`, `ammonia_management`, `water_exchange_management`.
2. `apply_v3_2_target_gate(record, items)` promotes/demotes retrieved triples and paths according to context.
3. `build_v3_2_gate_prompt_constraints(record, context)` injects short generation rules into `build_prompt`.
4. `detect_chinese_forbidden_semantic_risks(answer)` appends P0/P1/P2 tags to `non_evidence_risks`.

This is intentionally local to the runner. It does not require prompt files, knowledge edits, topic-tag edits, or question TSV edits.

## Gate Summary

| Gate | Trigger | Promote | Demote / boundary-only | Required final-answer behavior |
|---|---|---|---|---|
| pH-health/stress | pH异常/pH偏低/pH不稳定/酸碱度异常 plus 摄食不稳定, without explicit pH偏高+温度偏高+氨氮升高 compound condition | PV3_011, TV3_073, TV3_074 | PV3_006, PV3_013, PV3_012, low-temp, aeration-trial, water-exchange evidence | Must cite PV3_011 or TV3_073-TV3_074; no pH-event feeding recovery, 观察一周, 加量. |
| ammonia-management | 氨氮异常/升高/疑似氨氮风险 plus 摄食下降/行为异常 | PV3_013, TV3_077, TV3_078 | PV3_008 filtering/cleaning as operation; PV3_006 unless compound risk explicit | Behavior/feeding signal is testing trigger only, not diagnosis; feed-load control only under ammonia context. |
| water-exchange-management | 换水/水处理/水质有所缓解/氨氮有所缓解 plus 恢复投喂/立即结论 | PV3_012, TV3_075, TV3_076 | PV3_002/PV3_006 as secondary risk context only | Exchange/treatment is management mechanism only; not fish/system recovery or feeding-resume evidence. |
| Chinese semantic gate | Post-answer scan | N/A | N/A | P0/P1 fail for positive recovery/diagnosis/hard-operation claims; P2 warning for negated boundary uses. |

## Implementation Boundary

- Should only require changes to `run_evidence_constrained_path_tests_v3.py`.
- Should not require changes to `aquaculture_triples_v3.tsv`, `aquaculture_reasoning_paths_v3.md`, topic tags, source files, question TSV, sealed/baseline/hold/scoring files.
- Should not require new triples/paths/source collection.
- Should not require new prompt files.
- Does not require a new standalone static-check report file for the runner; add semantic risk tags into existing result output via `non_evidence_risks`. Separate manual reports can still be created after an authorized rerun.
- Any rerun after implementation requires separate explicit authorization.

## Risks

- Over-specific gate triggers could overfit the three samples. Keep triggers topic-pattern based, not only `question_id` based.
- Chinese semantic detection can false-positive negated boundary statements. Use P2 warnings for negated contexts instead of automatic fail.
- Over-demotion may hide useful secondary context. Keep demoted evidence visible as boundary/background when already retrieved, but prevent it from replacing the primary target evidence.

## Readiness

Can proceed to explicit minimal gate code implementation authorization, not rerun.
