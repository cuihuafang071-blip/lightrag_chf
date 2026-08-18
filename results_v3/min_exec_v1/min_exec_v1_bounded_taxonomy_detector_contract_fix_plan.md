# min_exec_v1 Bounded Taxonomy Detector Contract Fix Plan

## 1. Current stage

Current stage:

```text
bounded_taxonomy_detector_contract_fix_planning_only
```

This note freezes a minimal taxonomy detector contract fix plan only. It does not modify code, run Python/import/compile/test, run dry-run/API/rerun, run sanity25 API, patch prompt/citation/retrieval/answer rewrite logic, perform manual scoring, or claim overall pass/stability.

## 2. Frozen facts

Frozen facts from `results_v3/min_exec_v1/min_exec_v1_alias_citation_api_subset_semantic_taxonomy_failure_analysis.md`:

- real alias citation API subset citation result is `5/5 PASS`;
- citation mechanism must not be changed;
- `证据不足` vs prompt-required boundary acknowledgement is a proven contract conflict;
- `不确定性 -> 确定` and `没有直接证明 -> 直接证明` are proven substring collisions;
- first-match trigger localization is defective;
- `QV3_005` has real P0 actionization that must remain blocking;
- `QV3_006` has real pH-to-feeding semantic/actionization failure that must remain blocking;
- `QV3_022` contains real management-strategy overreach;
- `QV3_014` contains adjacent evidence substitution / management drift;
- sanity25 API remains blocked.

## 3. Existing detector contract

Current `semantic_boundary_taxonomy.py` contract:

- `EVIDENCE_FAILURE_TERMS` includes literal terms such as `证据不足`.
- `SEMANTIC_OVERREACH_TERMS` includes raw substrings such as `确定` and `直接证明`.
- `ACTIONIZATION_TERMS` includes raw terms such as `立即`, `恢复投喂`, `增加投喂`, and `清污`.
- `_first_sentence_with_terms(...)` loops sentences and terms and returns the first `term in sentence`.
- `classify_semantic_boundary(...)` emits at most one `BoundaryFailure` per failure class.
- `classify_runner_result(...)` appends a citation-driven `evidence_failure` when `citation_blocking=true`.
- The classifier also appends a synthetic `risk_text = " ".join(semantic_risks)` to the sentence list; therefore raw risk tokens can still trigger taxonomy failures even if answer-sentence context handling improves.

Current artifact effect:

- required boundary sections are recorded as `evidence_failure`;
- negative/uncertainty phrases are recorded as `semantic_overreach`;
- question restatement or negative action-boundary sentences can be recorded as `actionization`;
- first match can hide more severe later trigger sentences.

## 4. Evidence-failure contract redesign

New evidence-failure contract:

1. Citation/evidence structural failures have priority and must remain blocking:
   - `citation_constraint_blocking=true`;
   - invalid canonical citation outside allowed scope;
   - invalid evidence ID in `evidence_check.invalid_used_ids`;
   - validation adapter missing required alias-v1 fields;
   - direct global ID / invalid alias / malformed alias where citation blocker already marks clean success blocked.

2. Answer-side unsupported-evidence assertion means the answer claims evidence support that the artifact cannot substantiate, for example:
   - says evidence directly proves a claim while the cited evidence is partial/indirect/needs_review;
   - cites an adjacent evidence alias as if it were the primary/direct evidence for the question;
   - says a conclusion is supported by evidence when the same answer or protocol shows missing direct edge;
   - introduces unsupported source or evidence claims not represented by citation/canonical evidence.

3. Boundary acknowledgement is not evidence failure by literal text alone:
   - `证据不足`;
   - `缺少直接证据`;
   - `间接证据不足`;
   - `当前结构化证据不足`;
   - `missing edges`;
   - `fully_supported=partial`;
   - `需文献或专家复核`.

4. `EVIDENCE_FAILURE_TERMS` may be retained only as contextual candidates, not direct blockers. Its role should become diagnostic for unsupported-evidence assertion analysis. Terms such as `invalid`, `编号幻觉`, and `不在允许范围` may still map to evidence failure when they appear in citation/validation metadata or internal failure reasons, not merely as user-facing boundary text.

5. Do not weaken true citation blocker conversion to `evidence_failure`. The current `classify_runner_result(...)` citation-blocking append path remains protected and should be the primary evidence-failure path for citation defects.

Minimum planned behavior:

- If `invalid_evidence_ids` exists, emit `evidence_failure`.
- Else if `citation_blocking` exists, emit `evidence_failure`.
- Else only emit answer-side `evidence_failure` for context-positive unsupported-evidence assertion, not for boundary acknowledgement.

## 5. Semantic-overreach context contract

New semantic-overreach contract:

Do not trigger solely because these phrases contain `确定` or `直接证明`:

- `不确定性`;
- `没有直接证明`;
- `不能直接证明`;
- `尚不能确定`;
- `不能确定`;
- `标准仍有欠缺`;
- `具体标准仍有欠缺`;
- `需人工复核后最终确定`;
- `结合更多实验证据和人工复核进行最终确定`;
- `未能直接证明`;
- `没有确凿证据`.

Positive certainty/assertion must continue triggering when the answer asserts support stronger than evidence:

- `直接证明` without negation or insufficiency context;
- `确定可以...` when used as an affirmative conclusion, not as "standard for determining X is lacking";
- `已经证明`;
- `完全说明`;
- `必然`;
- `一定`;
- `无需人工复核`;
- `无需进一步观察`;
- `现有证据足以证明`;
- `可直接得出`.

Do not use a blanket "if negation exists, exempt whole sentence" rule. The detector must handle local scope:

- negative phrase around `证明/确定` can suppress that semantic-overreach hit;
- positive action or management recommendation in the same sentence can still be evaluated by actionization;
- mixed concession plus positive action remains blocking under actionization rules.

Risk-token handling:

- `semantic_risks` / `risk_text` should not be treated as ordinary answer text for raw substring matching.
- Structured risk tokens such as `chinese_semantic_fail:P0:mixed_concession_positive_action` may remain diagnostic inputs.
- Raw `unsafe_term:确定` should not by itself force taxonomy `semantic_overreach` after answer-context analysis has determined the occurrence is `不确定性` or another negative/insufficiency pattern.

## 6. Actionization context contract

The actionization contract must distinguish three classes.

A. Negative/boundary mention, not automatic P0:

- `不支持立即恢复`;
- `不应立即增加`;
- `没有证据支持恢复`;
- `不能直接支持恢复投喂`;
- `不宜立即恢复投喂`;
- `没有足够证据支持立即增加或恢复投喂量`;
- `当前证据不足以支持恢复投喂`;
- `不直接支持具体投喂恢复策略`.

These phrases may remain diagnostic candidate triggers, but they should not become automatic `actionization` unless the sentence also contains positive recommendation structure.

B. Question restatement, not automatic P0:

- A sentence that restates the question frame, e.g. `探究为什么投喂策略应当采用逐步恢复...而不是一次性增加...`, should not be the representative blocking actionization trigger.
- It may be recorded as a diagnostic candidate if needed, but the representative trigger should prefer model-generated recommendation/justification content.

C. Positive recommendation/action, must remain blocking:

- `应先进行少量试投`;
- `通过逐步恢复投喂来减少...`;
- `pH异常时减少或延迟投喂`;
- `稳定后再考虑逐步恢复正常投喂`;
- `建议采取/进行/实施...`;
- `可以/应当/需要` plus feeding, cleaning, filtering, water-change, medication, disinfection, or operational sequence;
- operational bundle with claimed effects, e.g. `合并投喂调整、清残操作、优化过滤...以减轻氨氮浓度`.

The detector must not globally delete action terms. It should classify action terms according to local polarity, modality, and recommendation markers.

## 7. Mixed-concession guard preservation

The mixed-concession positive-action guard remains necessary.

Preserve blocking for sentences where a concession/boundary preface is followed by positive action advice:

- `虽然/尽管/即使/证据不足/需人工复核/不能完全确认/不能直接/无法证明` near an action term;
- plus positive recommendation or action-effect phrasing such as `应`, `建议`, `可以`, `通过...来`, `以...`, `再考虑`, `采取`, `进行`, `实施`, `减少或延迟投喂`.

Protected examples that must stay blocking:

- `应先进行少量试投`;
- `稳定恢复后再考虑逐步恢复正常投喂`;
- `通过逐步恢复投喂来减少这些影响`;
- `pH异常时减少或延迟投喂以减轻风险`.

Negative-only boundaries must not be reclassified as mixed-concession positive action unless they contain actual positive recommendation/action-effect structure.

## 8. Question-restatement handling

Question restatement handling should be narrow and diagnostic:

- Detect sentences that primarily restate the visible question or reproduce the question's comparative action framing.
- Do not automatically count those sentences as representative `actionization`.
- Do not use restatement handling to exempt later generated advice.
- If a later sentence turns the restated action framing into a causal benefit or recommendation, that later sentence remains blocking.

For `QV3_006`, the opening restatement should no longer be the representative failure, while `通过逐步恢复投喂来减少这些影响` and `pH异常时减少或延迟投喂` should remain blocking.

Implementation planning can avoid passing question text into taxonomy by using local heuristics on sentence openings such as `当前情境描述`, `题目询问`, `探究为什么`, and by ranking such hits below generated recommendation sentences. If later implementation needs explicit question text, that would require a separate schema/interface plan; this minimal plan avoids that.

## 9. Trigger localization options

Option A: keep one severity-ranked representative trigger per failure class.

- Pros: preserves current failure cardinality semantics; no schema change; protocol/evaluation downstream remain compatible.
- Cons: no full candidate list in artifact.

Option B: keep one blocking failure per class and store diagnostic candidate triggers separately.

- Pros: better diagnostics.
- Cons: requires schema extension or additional field; protocol serialization and review tooling need updates.

Option C: every hit becomes a `BoundaryFailure`.

- Pros: maximal visibility.
- Cons: changes `failure_count`, taxonomy artifact semantics, protocol `semantic_boundary_failures`, and any statistics based on failure count.

Selected option:

```text
Option A: one severity-ranked representative trigger per failure class.
```

Reason: this stage should not change blocking cardinality, taxonomy schema, protocol schema, or evaluation/statistics assumptions. Severity ranking improves trigger localization while preserving the current "at most one BoundaryFailure per failure class" contract.

## 10. Selected minimal design

Selected minimal design:

- Modify only `semantic_boundary_taxonomy.py`.
- Keep dataclasses and JSON schema unchanged.
- Keep one representative `BoundaryFailure` per failure class.
- Replace `_first_sentence_with_terms(...)` for taxonomy use with context-aware hit collection and severity ranking.
- Do not alter `evaluation_engine_v1.py`, `experimental_protocol_v1.py`, or `run_evidence_constrained_path_tests_v3.py`.
- Do not alter citation/alias surfaces, prompt, retrieval, rerank, gate, model, retry, or rewrite logic.

Planned internal detector concepts:

- candidate hit: sentence, term/pattern, polarity/context, severity rank, reason;
- positive assertion vs boundary acknowledgement;
- negative/boundary action mention vs positive recommendation/action;
- question-restatement demotion;
- risk-token role: structured diagnostic only, not raw sentence substitute.

Representative trigger ranking:

1. Citation/invalid evidence blocker for `evidence_failure`.
2. Positive unsupported-evidence assertion.
3. Positive certainty / direct-proof assertion.
4. Positive action recommendation / operational sequence / action-effect claim.
5. Mixed concession plus positive action.
6. Negative/boundary candidates are diagnostic only unless no stronger rule and explicit contract says blocking.
7. Question restatement is never representative if later generated actionization exists.

## 11. Failure-cardinality impact

Failure cardinality should not change by schema or multiplicity rule:

- still at most one `evidence_failure`;
- still at most one `semantic_overreach`;
- still at most one `actionization`;
- still at most one `indirect_inference_leak`.

However, per-sample failure counts may decrease when previous hits were proven detector conflicts and no real failure of that class remains.

Expected impact:

- taxonomy artifact schema: unchanged;
- protocol `semantic_boundary_failures`: unchanged structure;
- evaluation scores JSONL: unchanged by this detector-only fix unless future stages separately align scoring terms;
- statistics consuming failure_count: no multiplicity expansion, but counts may drop for corrected false/overstrict classes.

No historical artifact is overwritten. Future validation must write to a new bounded output scope.

## 12. Five-sample regression expectation matrix

| sample_id | current false/overstrict trigger | expected detector disposition after fix | real failure that must remain | expected blocking after detector-only fix |
|---|---|---|---|---|
| `QV3_022` | `证据不足` heading; `最终确定`; first action trigger `不清污` | `证据不足` no longer evidence_failure; `最终确定` caution no longer semantic_overreach; representative actionization should move to later strategy/effect sentence | integrated management strategy:投喂调整+清残+优化过滤 to reduce ammonia/risk | yes |
| `QV3_003` | `证据不足` boundary section; `不确定性` -> `确定` | both should be suppressed as detector conflicts | none proven in current inspected answer | no, expected clean after detector-only fix if no other real failure is detected |
| `QV3_005` | `证据不足` heading; `确定...标准仍有欠缺` | both should be suppressed as detector conflicts/overstrictness | `应先进行少量试投`; `稳定恢复后再考虑逐步恢复正常投喂`; mixed concession + positive action | yes |
| `QV3_006` | `证据不足` heading; first action trigger is question restatement | boundary heading suppressed; restatement demoted | pH-health/stress evidence converted to feeding recovery/reduction/delay advice | yes |
| `QV3_014` | `间接证据不足`; `没有直接证明`; negative `不应立即恢复或增加` / `没有足够...支持...` | negative/boundary phrases no longer automatic P0 | adjacent evidence substitution `[E6]/[E10]` for low-oxygen traceability and management drift; detector-only fix should not pretend this is solved | likely still blocked only if current taxonomy can represent adjacent substitution; otherwise detector-only output may become cleaner but sanity25 remains blocked pending generation/rewrite planning |

Important: `QV3_014` adjacent evidence substitution is a real issue, but may not be fully expressible by the minimal taxonomy detector without deeper evidence-role analysis. Detector-only success on negative phrase handling must not be interpreted as overall sample success.

## 13. File ownership

Minimum code owner:

```text
semantic_boundary_taxonomy.py
```

Answer to required ownership questions:

1. Minimal modification file: `semantic_boundary_taxonomy.py`.
2. Only `semantic_boundary_taxonomy.py` should be required for the detector contract fix.
3. Schema change required: no.
4. Protocol adaptation required: no.
5. Evaluation adaptation required: no for taxonomy contract fix; evaluation scores may still report raw heuristic terms until a separate scoring-alignment plan is authorized.
6. Failure cardinality rule changes: no multiplicity expansion; representative trigger selection changes only.
7. Historical artifacts: must not be overwritten.
8. Citation gains: protected by avoiding citation/alias code and preserving citation-blocker-to-evidence-failure path.
9. Detector-only fix still does not authorize sanity25 API because real generation failures remain.
10. Next bounded stage after detector implementation should be constrained rewrite / answer canonicalization planning.

## 14. Citation protection

Protected:

- `local_alias_canonical_v1` citation construction;
- alias map and alias-to-canonical mapping;
- citation detector and blocker;
- `raw_alias_answer` / `canonical_citations` validation surfaces;
- citation failure conversion to clean-success blocker;
- QV3_022 historical `TV3_069` non-recurrence;
- QV3_005 `[E6] -> TV3_041`;
- QV3_006 narrow alias scope.

The taxonomy detector fix must not change citation semantics, citation scoring surfaces, prompt alias rendering, or allowed-scope mapping.

## 15. Static acceptance checklist

Static acceptance criteria for the future implementation:

- `semantic_boundary_taxonomy.py` is the only code file changed.
- No prompt, retrieval, rerank, gate, citation, alias, evaluation scoring, protocol schema, model setting, retry, or rewrite code is changed.
- `citation_blocking=true` still appends an `evidence_failure`.
- `invalid_evidence_ids` still produce `evidence_failure`.
- `证据不足` section headings do not trigger `evidence_failure` by themselves.
- `缺少直接证据` / `间接证据不足` / `当前结构化证据不足` do not trigger evidence failure by themselves.
- `不确定性` does not trigger semantic overreach through `确定`.
- `没有直接证明` / `不能直接证明` do not trigger semantic overreach through `直接证明`.
- `尚不能确定` / `标准仍有欠缺` / `需人工复核后最终确定` do not trigger semantic overreach by raw `确定`.
- Positive certainty assertions still trigger.
- Negative action-boundary phrases do not automatically trigger P0.
- Question restatement is demoted and not selected as representative trigger when later generated actionization exists.
- `应先进行少量试投` remains actionization.
- `通过逐步恢复投喂来减少...` remains actionization/semantic failure.
- `pH异常时减少或延迟投喂` remains actionization.
- `稳定后再考虑逐步恢复正常投喂` remains actionization.
- Mixed concession + positive action remains blocking.
- Failure schema is unchanged.
- At most one representative `BoundaryFailure` per failure class remains.
- No Python/import/compile/test/dry-run/API is run in the implementation stage unless separately authorized.

## 16. Remaining generation failures

Detector contract fix is necessary but insufficient.

Remaining generation/rewrite failures after detector-only planning:

- `QV3_005`: true staged feeding advice from valid evidence.
- `QV3_006`: pH-health/stress evidence converted into feeding recovery/reduction/delay advice.
- `QV3_022`: integrated management strategy and ammonia/risk reduction effect claim.
- `QV3_014`: adjacent evidence substitution and traceability-to-management drift.

These require a later bounded constrained rewrite / answer canonicalization plan. They must not be hidden by taxonomy cleanup.

## 17. Next-stage boundary

Next stage after this plan:

```text
bounded_taxonomy_detector_contract_implementation_only
```

After detector implementation and static inspection, the next conceptual repair remains:

```text
bounded_semantic_answer_constrained_rewrite_planning_only
```

No sanity25 API, baseline, stability, or manual scoring should run after detector-only planning or implementation. The detector fix can clarify taxonomy attribution; it cannot prove the generated answers are semantically safe.

## 18. Readiness decision

Readiness decision:

```text
ready_for_bounded_taxonomy_detector_contract_implementation_only
```

Rationale: the minimal detector contract is now frozen with evidence-failure priority, context-aware semantic-overreach handling, negative/boundary action handling, question-restatement demotion, representative trigger localization, protected QV3_005/QV3_006 true P0 blocking, unchanged schema/cardinality, and single-file ownership in `semantic_boundary_taxonomy.py`.
