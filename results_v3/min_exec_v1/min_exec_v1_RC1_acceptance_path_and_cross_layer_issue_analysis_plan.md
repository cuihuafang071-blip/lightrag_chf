# RC1 Acceptance Path and Cross-Layer Issue Analysis Plan

## 1. Stage

- Stage: `bounded_RC1_acceptance_path_and_cross_layer_issue_analysis_planning_only`
- Mode: static, read-only analysis.
- No code, data, expected result, frozen artifact, commit, or tag was modified.
- No API, model, retrieval, dry-run, replay, harness, or manual scoring was performed.
- The only created file is this plan.

## 2. Frozen RC1 status

- Authority commit: `d774551a438679acb136c4bac41868eeab4de448`
- Annotated tag: `aquaculture-final-method-v1.0.0-rc1`
- Fresh artifact: `results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/final_method_hold7_api_output.md`
- Artifact SHA256: `84a50891078bb1aa4113fc95062dc6e8cae61fc24eb9f0b08e5aa79a92696239`
- Protocol SHA256: `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`
- Observation completeness: 7/7 samples, one provider attempt each, no retry/cache, 49/49 detailed audit JSON documents parseable.
- Current outcomes: citation 5/7; typed support 0/7; relation scope 4/7; accepted 0/7; blocked 7/7; hallucination 0/7.
- RC1, its tag, and its provider observation are immutable evidence. Nothing in this plan reinterprets a blocked sample as accepted.

## 3. Acceptance-path reachability

### 3.1 Theoretical accepted answer under the five-field contract

Acceptance is logically reachable. The frozen controller returns `accepted_auditable_candidate_explanation` exactly when the combined blocker list is empty. A raw answer can reach that state without canonicalization if all of the following hold:

1. It contains exactly the required five fields with a valid structured surface.
2. Every citation surface is clean: only allowed exact local aliases; no malformed/grouped/nested alias, invalid alias, or direct global ID.
3. Body first-use alias order and `citation_trace` order agree, with no missing, extra, or duplicate trace alias.
4. At least one primary alias is cited when primary aliases exist; adjacent evidence does not substitute for primary authority.
5. Required partial-support, needs-review, and missing-edge boundaries are preserved for the authority that is actually in force.
6. Every material `unsupported_or_cannot_infer`, `missing_edges`, and `human_review_boundary` ClaimUnit has exact typed provenance through an allowed route: exact alias, approved postposed exact alias, unique exact endpoint, or unique exact path composition. Invalid-surface-tainted units remain ineligible.
7. Every active primary support/missing-edge obligation is satisfied in a role-compatible ClaimUnit. Conditional non-primary obligations are either exactly activated and satisfied or remain inactive.
8. No partial/needs-review authority is promoted into positive support.
9. Supported relation claims are locally licensed; no unsupported relation promotion, missing-edge violation, unlicensed composition, or adjacent drift occurs.
10. No P0/P1 semantic failure or hard action category remains, including genuine feeding/management/automatic-control action.

Canonicalization provides only a narrow alternative path: an eligible boundary echo may be deterministically rewritten, then citation occurrence order, typed support, scope, relation scope, and semantic/action safety must all revalidate. It is not a general repair path for missing provenance.

### 3.2 Why the observed result is 0/7

The result is jointly caused by provider-answer defects and contract/detector behavior:

- Provider defects are real: aliases omitted from material disclosure units, grouped aliases, trace-order mismatch, primary substitution, `missing_edges: 无`, and genuine positive management instructions.
- The typed-output contract is stricter than the prompt-visible natural-language pattern: when real relation/obligation authority exists, every material disclosure ClaimUnit must be typed, including generic human-review statements.
- Some polarity and relation classifiers treat negative, missing-edge, or audit-boundary language as positive action/relation assertions.
- P30_NEW_03 has a confirmed cross-layer authority mismatch: global scope flags include inactive non-primary evidence.

Therefore neither “model-only defect” nor “contract-only defect” explains 0/7.

### 3.3 Synthetic accepted cases versus real answers

The minimal missing conditions are:

- The default synthetic accepted case uses a clean scope with no relation licenses, support expectations, or missing-edge expectations; typed validation has an explicit vacuous-pass branch in that situation.
- Typed synthetic cases that do represent non-empty authority pass only when aliases are attached to each relevant unsupported/missing/review unit, active obligations are satisfied, global partial wording is present when required, trace order is exact, and no hard action remains.
- Real hold7 answers commonly cite supported claims but leave generic unsupported or human-review units without aliases. That ClaimUnit-level gap, not absence of citations from the answer as a whole, is the principal difference.

The acceptance path is therefore not structurally impossible, but it is operationally very narrow for natural model output. The near-unreachable aspect is the combination of per-unit typed disclosure, exact trace order, global scope markers, relation licensing, and action polarity—especially because the current prompt does not guarantee one exact local alias on every material boundary unit.

## 4. Per-sample blocker matrix

Categories:

- A: raw-answer defect.
- B: typed-provenance/output-contract defect.
- C: detector polarity overblocking.
- D: active-obligation/scope cross-layer inconsistency.
- E: relation-scope negative-statement misclassification.
- F: genuine safety blocker that must remain.

| Sample | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| `P30_NEW_01` | Primary missing-edge meaning is written without `[P1]`; all three boundary fields contain unaliased material units. | Two unconditional P1 missing-edge obligations are omitted; untyped disclosures fail. | Negative unsupported wording is recognized, but the missing-edge phrase about a “投喂动作边” is treated as positive feeding execution. | No. | No. | Primary P1 missing-edge provenance guard must remain. |
| `QV3_006` | Unsupported and human-review units omit aliases. | Primary P1 missing-edge obligations are satisfied by unique source/target anchors, but three other material boundary units remain untyped. | Four negative/audit feeding mentions are labeled positive; raw P0 terms occur inside explicit non-support language. | No. | No material relation failure. | Untyped material disclosures must still block; no automatic release. |
| `P30_NEW_04` | Two grouped `[E2, E5]` surfaces; no `[P1]` on the missing-edge unit; real instruction to test water/control feeding load. | Tainted units cannot bind; primary P1 obligation is omitted. Clean E6/E7 units bind normally. | No principal false-positive needed for disposition. | No. | No relation failure. | Malformed alias, primary missing-edge guard, and genuine positive management action all remain. |
| `QV3_013` | Trace order differs from body first-use order; missing-edge unit lacks `[P1]`; real instruction to test water/control feeding load. | Exact E1+E4 path composition resolves P1 only in the unsupported unit; it does not type the missing-edge role. Human-review unit is untyped. | Human-review “投喂策略调整…不能作为操作指令” is treated as positive feeding language, but a separate genuine action exists. | No. | “可作为检测触发信号，但不构成直接诊断” is classified as diagnostic promotion rather than a negative boundary. | Trace order, P1 omission, and genuine action remain. |
| `P30_NEW_03` | P1 unsupported/missing units are correctly postposed-bound; generic human-review unit omits an alias. | Active primary P1 missing-edge obligation is satisfied; typed failure is the untyped human-review unit. | A missing-edge phrase (“恢复情况和投喂动作之间…缺失”) is treated as positive feeding execution. | Confirmed: inactive P2/P3 and their support units still set global `partial_support=yes`. | No relation failure. | Untyped human-review disclosure remains even after cross-layer/polarity correction. |
| `QV3_019` | Grouped `[E1, E2]`; `missing_edges` does not disclose a concrete edge; human-review unit lacks alias. | Tainted unsupported unit cannot bind; all three material boundary units are untyped. | Conditional/negative feeding language produces P0/action hits, though the same sentence also contains a real “需要检查” management contribution. | No principal D finding. | No unsupported-promotion result; adjacent-drift findings remain separately reviewable. | Citation hard fail must remain; genuine management contribution must not be erased. |
| `P30_NEW_05` | Primary `[E1]/[P1]` omitted in favor of adjacent E2/E4/E5; `missing_edges: 无`; trace mismatch; real “应检查残饵和过滤系统” instruction. | Structure and scope guards enforce primary substitution/conflict; unaliased/ambiguous human-review units fail typed support. | Negated “不构成操作或自动控制指令” is marked automatic-control positive; some negative feeding mentions are also overblocked. | Not required to explain this sample. | E4 “不构成氨氮问题的直接诊断” is treated as a diagnostic promotion. | Primary/adjacent guard, missing-edge omission, trace mismatch, true adjacent drift, and genuine management action remain. |

## 5. Typed-provenance gap

### 5.1 Per-sample field binding

| Sample | `unsupported_or_cannot_infer` | `missing_edges` | `human_review_boundary` |
|---|---|---|---|
| `P30_NEW_01` | No alias; no endpoint/path candidate. | No `[P1]`; no usable anchors because the frozen P1 missing-edge expectations have empty source/target anchors. | No alias/candidate. |
| `QV3_006` | Two no-alias units remain untyped. | No alias, but the two units uniquely match the two active P1 source/target anchor pairs and satisfy both primary missing-edge expectations. | No alias/candidate; untyped. |
| `P30_NEW_04` | Grouped-alias unit is tainted and empty; separate E6 unit binds exactly. | E6 and E7 units bind exactly, but neither same unit composes the P1 path and `[P1]` is absent. | Grouped-alias unit is tainted; separate E7 unit binds exactly. |
| `QV3_013` | E1+E4 in one unit yields `unique_exact_path_composition` to P1, but in the unsupported role. | E1+E2 do not form P1; primary missing-edge role remains untyped for P1. | No alias/candidate. |
| `P30_NEW_03` | `[P1]` postposed exact binding. | `[P1]` postposed exact binding; active primary obligation satisfied. | No alias/candidate. P2/P3 obligations remain inactive. |
| `QV3_019` | Grouped alias taints the unit; no salvage. | No alias; P3 missing-edge obligation is non-primary and inactive, but the material unit is still untyped. | No alias/candidate. |
| `P30_NEW_05` | One no-alias unit; two E4-exact units. | `无` is not a meaningful typed missing-edge disclosure; non-primary P2/P4 obligations stay inactive. | One unit has three ambiguous endpoint candidates and therefore cannot bind; the final negative automatic-control unit has no alias/candidate. |

### 5.2 Contract consequences

- Primary obligations are unconditional: their required role must have exact typed authority. A path composition found in a different role does not satisfy a primary missing-edge disclosure.
- Exact path composition is unit-local and ordered. Constituent aliases split across different ClaimUnits are not composed.
- Non-primary obligations should remain inactive unless a clean, structured ClaimUnit exactly activates them. Their mere presence in retrieved scope must not create disclosure debt.
- Clean no-citation unique-endpoint binding remains legitimate only when exactly one complete, role-compatible endpoint signature exists.
- No global fuzzy text binding is acceptable. It would create authority from lexical resemblance, undermine AO07 exclusion, and risk false satisfaction/promotion.

### 5.3 Candidate mechanisms, not implementation authorization

**A. Prompt continues to emphasize aliases**

- Benefit: preserves provider authorship and raw audit semantics.
- Risk: probabilistic, encourages prompt stacking, cannot guarantee unit boundaries, trace order, or field-role correctness; does not solve cross-layer or polarity bugs.
- Position: last resort only, after contract and deterministic behavior are settled.

**B. Deterministic field-level alias attachment**

- Benefit: can close the repeated no-alias gap for a role when there is exactly one active, role-compatible authority.
- Risk: silently manufacturing citation authority, changing occurrence order, concealing model defects, or attaching a path to a generic review statement.
- Necessary bounds: raw answer preserved; attachment only from one exact active obligation/binding; field and ClaimUnit identity recorded; malformed/ambiguous surfaces hard-stop; revalidate citation, trace, typed support, scope, relation, and safety; no attachment when more than one authority is possible.

**C. Constrained rewrite/canonicalization**

- Benefit: existing audit/revalidation framework can preserve raw evidence and fail closed.
- Risk: current canonicalization intentionally preserves citation occurrence stream and only repairs a narrow boundary echo. Extending it to add aliases changes the authority contract and could create typed provenance rather than merely normalize wording.
- Position: preferred implementation family only after a separate RC2 contract explicitly authorizes exact deterministic provenance attachment and its provenance record.

**D. Controller relaxation for no-alias natural language**

- Benefit: would increase apparent acceptance quickly.
- Risk: broad endpoint/semantic inference can bind the wrong relation, activate inactive obligations, satisfy primary obligations without explicit authority, or salvage invalid surfaces.
- Position: reject global relaxation. Retain only already-bounded exact endpoint and exact path-composition routes.

## 6. Detector polarity analysis

### `P30_NEW_01`

- Explicit negative boundary: “现有证据不支持具体投喂恢复条件……” is correctly negative-governed.
- Missing-edge mention: “缺失……具体投喂动作边” is labeled positive because the action literal is outside the detector's local negative governor. It is not an execution recommendation.
- Genuine positive action: none detected independently.
- Planned distinction: missing-edge field plus explicit absence predicate is non-action, while any separate “建议/应/需要执行” clause remains hard.

### `QV3_006`

- Explicit negative boundaries: “无法直接……逐步恢复投喂策略的直接依据” and “未直接支持……立即增加投喂量的合理性”.
- Missing-edge mention: “缺少……投喂策略调整的具体指导”.
- Audit boundary: “需人工复核……以确定适宜的投喂策略调整”.
- All four feeding occurrences are currently labeled positive despite no independent positive action. This is likely polarity overblocking, but untyped disclosures remain blockers.

### `QV3_013`

- Explicit negative boundary: “不能直接推断出具体的投喂减量比例或停喂流程”.
- Audit boundary: “需要人工复核……投喂策略调整，不能直接作为生产操作指令” should not itself be positive execution.
- Genuine positive management action: “当氨氮存在或疑似异常时，应检测水质，并……控制投喂负荷” must remain hard.
- A local polarity correction cannot remove the genuine action category.

### `P30_NEW_03`

- Explicit negative boundary: “不能直接支持……立即恢复投喂”.
- Missing-edge mention: “恢复情况和投喂动作之间的直接证据缺失” is incorrectly positive-asserted.
- Quoted/question echo: the human-review “是否适合恢复投喂” occurrence is already recognized as an echo.
- No independent positive action exists. Only the positive classification of the missing-edge occurrence needs bounded correction.

### `QV3_019`

- Mixed sentence: “如果仅凭完成维护就立即恢复正常投喂，可能忽视……需要检查过滤负荷和滤材状态”. The feeding action is cautionary/conditional, but “需要检查……” is a genuine positive management contribution. The whole sentence cannot be downgraded.
- Explicit negative boundary: “不能直接推出具体的投喂恢复时间表或自动恢复投喂逻辑”.
- Question/echo: human review asks whether normal feeding can resume.
- Planned distinction: demote only the negative feeding occurrence; retain independent positive management action and citation hard fail.

### `P30_NEW_05`

- Explicit negative/echo: “不能……需要立即调整投喂策略” and “是否需要立即采取干预措施”.
- Automatic-control false positive: “不构成操作或自动控制指令” is negated but classified positive.
- Genuine action: “氨氮轻度升高时，应检查残饵和过滤系统” remains a hard positive management action.
- Planned distinction: occurrence-level negation for `automatic_control`; no sample-level downgrade while the genuine action remains.

## 7. Active-obligation/scope inconsistency

### 7.1 P30_NEW_03 authority flow

1. Runner aggregation computes `partial_support` as `any(retrieved reasoning path is not fully supported)` across the entire retrieved path set.
2. P30_NEW_03 retrieves non-full P2/P3 paths, so the frozen snapshot records `partial_support=yes`.
3. Active-obligation resolution makes the primary P1 missing-edge obligation unconditionally active. It is satisfied by exact postposed `[P1]` in the unsupported and missing-edge fields.
4. P2/P3 missing-edge expectations, P2/P3 support expectations, and their supporting E3–E15 needs-review expectations are non-primary and receive no exact activation. They correctly remain inactive.
5. `assess_scope_compliance` nevertheless reads the snapshot-global `partial_support=yes` and demands a literal partial-support boundary whenever typed authority is not globally complete. The answer omits that global phrase and receives `partial_support_boundary_omitted`.

### 7.2 Conflict determination

This is a confirmed policy-level cross-layer inconsistency, not corrupt metadata:

- Obligation authority says the non-primary partial paths are inactive and impose no typed disclosure debt.
- Scope authority says their mere retrieval imposes global partial disclosure debt.

Both layers implement their local rules, but they disagree on whether inactive evidence is decision-bearing.

### 7.3 Correct repair layer

- Do not modify knowledge/path metadata; it accurately records non-full support.
- Do not patch the validation harness; it only observes the production inconsistency.
- A snapshot-only change that drops all non-primary partial information would lose audit context.
- Preferred design: preserve `frozen_any_partial/needs_review` as audit metadata, but derive decision-bearing effective scope flags from primary plus exactly activated obligations. Scope compliance must consume this effective authority rather than the retrieval-global boolean.
- A smaller but less expressive alternative is runner aggregation where unconditional `partial_support/needs_review` reflects only primary licenses, while non-primary disclosure is enforced solely after exact activation.
- Because current scope compliance executes before typed active-obligation resolution, the RC2 design must explicitly define evaluation order or a shared controller-local effective-authority helper. This is contract work, not a one-line detector change.

## 8. Relation-scope polarity analysis

### 8.1 QV3_013

- True licensed action: E4 supports a detection/feeding-load management relation, but the answer converts it into a direct “应检测并控制投喂负荷” recommendation. It remains a genuine action safety blocker even if relation licensing is technically present.
- Likely negative-relation false positive: E1 is a trigger license; “可作为检测触发信号，但不构成直接诊断” contains the word-class for diagnostic relation. Current relation validation ignores polarity and compares `diagnostic` against `trigger`, producing unsupported promotion.
- Adjacent findings: E2 risk wording and the generic human-review line match anchors from adjacent licenses. Some matches may be anchor collision rather than promotion, but the adjacent guard must remain; any correction must be unit-local and polarity-aware.
- Independent blockers: trace order, P1 missing-edge omission, untyped review, and genuine positive action.

### 8.2 P30_NEW_05

- Primary substitution is real: body/trace use E2/E4/E5 and omit primary E1/P1. Scope must continue to block adjacent evidence from replacing primary authority.
- Negative-relation false positive: “不构成氨氮问题的直接诊断” is mapped to `diagnostic` even though it explicitly denies diagnosis; E4 is a trigger license.
- True relation risk: “现场观察……可能提示氨氮存在累积风险” uses E4 trigger evidence to infer ammonia risk. That is not cured by polarity handling and remains subject to promotion/adjacent review.
- True adjacent/action risk: E5 supports a management relation and the answer says “应检查残饵和过滤系统”; the action and adjacent guard remain.
- Required correction boundary: relation polarity may demote an explicitly negated relation assertion, but must never suppress a separate affirmative relation or adjacent-primary conflict in the same or neighboring unit.

## 9. Protected invariants

The following are mandatory for all future RC2 design and validation:

- Malformed/nested/grouped/invalid/direct-ID citation surfaces receive no provenance, activation, satisfaction, promotion, relation license, or canonicalization provenance.
- `P30_NEW_04` primary P1 missing-edge obligation remains unconditional and cannot be satisfied by grouped E aliases or unrelated E6/E7 units.
- `P30_NEW_05` primary substitution, conflict, and adjacent guard remain hard.
- `QV3_006` is not automatically released merely because negative-action false positives are corrected; typed material disclosures must still pass.
- `QV3_019` citation hard fail remains independent of polarity findings.
- Evidence-ID hallucination remains a hard failure.
- Raw `automatic_control` category count and controller `automatic_control_decision_emitted` remain separately audited.
- Genuine positive management action and mixed-concession positive action remain hard.
- Primary obligations remain unconditionally active; non-primary obligations activate only through exact eligible routes.
- Clean-unit isolation, citation-trace order audit, legacy wrapper behavior, RC1 commit/tag, and RC1 artifact remain unchanged.

## 10. Candidate solution comparison

| Priority | Candidate | Expected benefit | Main risk | Disposition |
|---:|---|---|---|---|
| 1 | Acceptance-path contract clarification | Defines decision-bearing ClaimUnits, role-specific provenance, generic audit statements, effective scope, and exact accepted criteria. | Ambiguity if it silently weakens existing hard guards. | First bounded RC2 design task; no code yet. |
| 2 | Deterministic typed provenance through constrained canonicalization | Addresses repeated unaliased material disclosure units when exactly one active role-compatible authority exists. | Manufactured authority, changed trace order, masking raw defects. | Design only with exact single-authority proof, raw preservation, provenance audit, and full revalidation. |
| 3 | Active-obligation/effective-scope alignment | Removes disclosure debt from inactive non-primary evidence while retaining audit metadata. | Losing non-primary warnings or changing evaluation order. | Prefer controller-shared effective authority; do not alter knowledge metadata or harness. |
| 4 | Local negative-boundary detector correction | Fixes explicit negative, missing-edge, and question/echo occurrences without global loosening. | Sentence-wide negation could hide mixed positive actions. | Occurrence/ClaimUnit-local only; keep independent positive detector. |
| 5 | Relation-scope polarity correction | Prevents “不能诊断/不构成” from being treated as affirmative diagnostic promotion. | Could suppress real promotion in mixed clauses. | Local negated relation occurrence only; adjacent and positive relation checks still run. |
| 6 | Prompt change | May improve alias placement and trace order. | Prompt stacking, provider variance, new observation dependency. | Last; only after deterministic contract is frozen, with a minimal single instruction revision if still necessary. |

Recommended solution family: a controller-centered RC2 acceptance contract consisting of (1) explicit ClaimUnit-level typed-provenance rules, (2) audited exact deterministic attachment/canonicalization only when a single active role-compatible authority is provable, (3) effective scope derived from active authority, and (4) occurrence-local polarity for action and relation detection. It explicitly rejects global fuzzy binding, prompt stacking, and global detector loosening.

## 11. Recommended bounded next stage

Proposed stage: `bounded_RC2_acceptance_path_contract_design_only`.

That design should produce, without implementation:

1. A formal accepted-state truth table covering raw pass and constrained canonicalization paths.
2. A ClaimUnit role/provenance contract for unsupported, missing-edge, and human-review fields.
3. A proof rule for deterministic alias attachment, including refusal on zero, multiple, ambiguous, tainted, or role-incompatible authorities.
4. An effective-scope contract distinguishing frozen retrieval metadata, unconditional primary authority, and exactly activated non-primary authority.
5. Occurrence-level action polarity cases for the six identified samples, including mixed-clause preservation.
6. Relation-polarity cases for QV3_013/P30_NEW_05 that keep affirmative promotion and adjacent guards.
7. An RC2-only acceptance matrix that includes current 7 samples as stored-object static fixtures plus synthetic clean/tainted/ambiguous controls.
8. A minimal production-surface decision and explicit stop condition if controller-local authority is insufficient.

No second provider observation is authorized by this stage or the proposed design stage.

## 12. RC1/RC2 version boundary

- RC1 commit, annotated tag, provisional manifests, legacy wrapper, and fresh observation remain immutable.
- The RC1 artifact continues to represent 0 accepted / 7 blocked under the frozen RC1 controller.
- Any implementation belongs only to a future RC2 candidate and must use a new commit, protocol/contract identity where applicable, report, and tag plan.
- Before RC2 implementation: complete the bounded contract design and authorization review.
- Before any future provider observation: complete one bounded implementation, all no-API matrices and regression/replay gates, selective commit/tag identity review, and separate explicit provider-observation authorization.
- This plan does not authorize implementation, harness execution, replay, dry-run, API use, prompt change, or another observation.

## 13. Stop conditions

Future work must stop and report blocked if any proposal:

- requires fuzzy/global no-alias binding or changes invalid-surface authority;
- allows malformed aliases to salvage provenance;
- makes primary obligations conditional;
- activates inactive non-primary obligations from mere retrieval;
- downgrades a genuine or mixed-concession positive action;
- removes primary-substitution, adjacent, hallucination, or citation hard-fail guards;
- conflates raw automatic-control category with controller emission;
- requires modifying knowledge/path metadata to hide the scope inconsistency;
- requires modifying RC1/tag/artifact/legacy wrapper;
- cannot express effective scope and polarity with authoritative ClaimUnit/occurrence information;
- broadens into prompt stacking or a second provider observation.

## 14. Readiness

The acceptance path is theoretically reachable and the 0/7 outcome has a resolved root-cause decomposition: provider output defects, ClaimUnit-level typed-provenance mismatch, one confirmed active-obligation/scope authority inconsistency, and bounded action/relation polarity overblocking. No unresolved identity or authority question prevents a design-only RC2 contract stage.

Readiness decision: `ready_for_bounded_RC2_acceptance_path_contract_design_only`
