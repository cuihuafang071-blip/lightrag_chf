# RC2 Acceptance-Path Contract Design

## 1. Stage and authority boundary

- Stage: `bounded_RC2_acceptance_path_contract_design_only`.
- This is a static contract design. It does not authorize implementation, tests, harness execution, replay, dry-run, provider access, manual scoring, prompt changes, or git writes.
- Frozen RC1 commit: `d774551a438679acb136c4bac41868eeab4de448`.
- Frozen RC1 tag: `aquaculture-final-method-v1.0.0-rc1`.
- Frozen RC1 observation: `results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/final_method_hold7_api_output.md`.
- RC1, its tag, artifact, protocol, and legacy completion wrapper remain immutable. Any future code belongs to an independently identified RC2 candidate.

## 2. Contract vocabulary and processing order

### 2.1 Authorities

- **Raw observation authority:** immutable provider text and its original citation occurrence stream.
- **Citation authority:** the shared authoritative citation scanner and the frozen local-alias map. It alone identifies exact, malformed, invalid, grouped/nested, and direct-global-ID surfaces.
- **ClaimUnit authority:** field, unit boundary, material status, role, invalid-surface taint, exact bindings, and attachment provenance.
- **Frozen retrieval authority:** all retrieved licenses, support states, missing-edge metadata, primary/adjacent roles, and audit-only global flags.
- **Active decision authority:** primary unconditional authority plus non-primary authority activated by exact eligible raw bindings only.
- **Selected-answer authority:** raw answer when no transformation occurs; otherwise a controller-generated, fully audited canonical candidate. It never replaces the preserved raw observation.
- **Safety authority:** occurrence-level action polarity plus independent positive-contribution detection.
- **Relation authority:** occurrence-level relation polarity, local licenses, composition, primary, and adjacent roles.

### 2.2 Required order

1. Preserve and hash raw text.
2. Run authoritative citation scan and raw hallucination audit.
3. Validate the raw five-field structure and raw trace order.
4. Build raw ClaimUnits and invalid-surface taint.
5. Resolve raw exact bindings and freeze the active-authority set. Primary authority is inserted unconditionally; non-primary authority may enter only through exact raw activation.
6. Derive effective decision scope from the frozen active-authority set.
7. Evaluate a deterministic attachment plan, if and only if all attachment preconditions pass. Attachment cannot add authority to the active-authority set.
8. If a canonical candidate is produced, reconstruct its trace deterministically and re-run citation, structure, ClaimUnit, typed-support, effective-scope, relation, semantic/action, hallucination, and protection checks.
9. Aggregate all final blockers. Accept only if none remain.

An authority stop prevents candidate generation but does not stop read-only diagnostic collection. For example, a malformed citation stops attachment/canonicalization immediately, while raw relation and safety diagnostics may still be recorded as non-authoritative observations.

## 3. Accepted-state truth table

| Case | Raw citation / hallucination | Raw structure | Raw typed/effective scope/relation/safety | Candidate authority | Required final state | Decision and authority stop |
|---|---|---|---|---|---|---|
| AS01 raw accepted | Citation pass; no invalid surface or hallucination | Five fields and trace pass | All layers pass | None | Raw remains selected; zero blockers | Accepted. |
| AS02 typed canonicalization accepted | Citation pass; clean raw units | Structure and raw trace pass | Failures are exclusively eligible untyped units; active authority is already frozen; no relation/scope/safety blocker | Exact deterministic attachment only | Candidate citation/trace, typed, effective scope, relation, and safety all pass | Accepted with attachment provenance. |
| AS03 existing boundary canonicalization accepted | Citation and structure pass | Pass | Typed/effective scope/relation pass; only an eligible negative boundary echo remains | Existing single boundary-rewrite family | Full current canonicalization revalidation passes | Accepted. No simultaneous typed attachment in first RC2 contract. |
| AS04 citation fail | Malformed/invalid/grouped/nested/direct ID or hallucination | Any | Any | Forbidden | Raw failure retained | Blocked at citation authority; no attachment or rewrite. |
| AS05 structured fail | Citation may pass | Missing/duplicate/empty field, trace missing/extra/duplicate/order invalid | Any | Forbidden | Raw structured failure retained | Blocked before non-primary activation and attachment. |
| AS06 typed fail | Citation/structure pass | Pass | Zero/multiple/ambiguous authority, unresolved material unit, primary omission, promotion, or attachment refusal | None or rejected plan | Typed failure remains | Blocked. |
| AS07 effective-scope fail | Citation/structure pass | Pass | Primary substitution, effective partial/review/missing omission, or support promotion | Attachment cannot waive it | Scope failure remains after revalidation | Blocked. |
| AS08 relation fail | Citation/structure pass | Pass | Affirmative unsupported promotion, true adjacent drift, unlicensed composition, or missing-edge violation | Attachment cannot reclassify it | Relation failure remains | Blocked. |
| AS09 semantic/action fail | Citation/structure pass | Pass | P0/P1 or any genuine/mixed positive action | Attachment forbidden for affected candidate | Safety failure remains | Blocked. |
| AS10 multiple independent blockers | Any two or more layers fail | Any | Any | Forbidden if any upstream hard stop exists | Every blocker remains independently visible | Blocked; no “first fix” suppresses other diagnostics. |
| AS11 candidate revalidation fail | Raw candidate preconditions pass | Pass | Attachment plan is allowable | Candidate generated in memory | Any final layer fails or trace reconstruction is non-unique | Blocked; raw retained, candidate rejected with exact reason. |

There is no acceptance-by-score or acceptance-by-majority. A single blocker is sufficient.

## 4. ClaimUnit provenance contract

### 4.1 Unit boundary

- Unit splitting remains field-local and punctuation/newline based.
- A clean immediate postposed citation-only fragment belongs to the immediately preceding material unit in the same field.
- An invalid postposed citation-only fragment taints that preceding unit and contributes no binding.
- No authority, constituent sequence, attachment, or polarity is composed across independent units or fields.

### 4.2 Material status

Default rule remains fail-closed: after removing exact citation tokens and formatting, a unit containing at least two alphanumeric/CJK characters is material.

RC2 may introduce only two narrowly defined non-material classes:

1. **Closed governance-only literal:** the entire normalized unit exactly equals a versioned controller-owned literal such as “不构成操作指令”, “不构成自动控制指令”, “不构成操作或自动控制指令”, or “仅供人工复核”. It must contain no domain entity, condition, diagnosis, causal/relation assertion, action parameter, temporal condition, evidence-sufficiency claim, or mixed clause.
2. **Closed empty-scope sentinel:** an exact `none/无/冻结范围未陈述` sentinel in `missing_edges` is non-material only when effective missing-edge authority is empty. If any effective missing-edge obligation exists, the sentinel is a deterministic omission failure.

Any extra word turns the unit back into material. A model-generated generic review sentence with domain content remains material. Invalid-surface-tainted governance text is never reclassified to escape citation failure.

### 4.3 Role contract

| Field / role | Required authority | Allowed exact routes | Prohibited outcomes |
|---|---|---|---|
| `evidence_supported` / supported | A locally licensed full-support relation whose affirmative relation class matches the unit | Exact alias; approved postposed exact alias; unique exact endpoint; unique licensed path composition in the same unit | Non-full support promotion; adjacent-only substitution; untyped affirmative relation; deterministic attachment to create a positive claim |
| `unsupported_or_cannot_infer` / unsupported | An active support-state expectation that explicitly requires `unsupported`, or an exact provider-cited relation/path being bounded | Exact alias/postposed; unique exact endpoint; unique path composition; deterministic attachment only from one already-active role-compatible expectation | Fuzzy “sounds related” binding; attaching an inactive relation; using a missing-edge obligation as generic unsupported authority without an explicit contract role |
| `missing_edges` / missing_edge | The exact active `MissingEdgeExpectation` and its path authority | Exact path alias/postposed; unique exact path composition within the unit; unique exact source+target expectation anchors; bounded deterministic attachment to the sole active missing-edge authority | Satisfaction by a path binding in another role; cross-unit constituent composition; `无` while effective missing authority exists |
| `human_review_boundary` / human_review | An active support-state expectation whose required roles include `human_review`, or an exact provider-cited authority being reviewed | Exact alias/postposed; unique endpoint/path; deterministic attachment only when the active role contract uniquely names this role | Attaching a generic review statement to the only nearby evidence; ambiguous endpoint choice; using inactive needs-review metadata |
| `citation_trace` / trace | Stable first-use alias order from the selected body | Raw exact trace for raw path; deterministically reconstructed trace for an attachment candidate | Missing/extra/duplicate/order mismatch; hiding raw mismatch |

### 4.4 Primary and non-primary obligations

- Primary support and missing-edge obligations are unconditionally active before reading the answer.
- A primary obligation is satisfied only in its required role by an explicit decision-surface binding: provider exact alias/postposed route, unique exact endpoint/path route, or an allowed deterministic attachment with recorded provenance. A relation found in a different role does not satisfy it.
- Non-primary authority can activate only from a clean, provenance-eligible raw ClaimUnit through exact alias/postposed, unique endpoint, or unique exact path composition.
- Deterministic attachment never activates non-primary authority. The active set is frozen before attachment, preventing circular “attach in order to activate” behavior.

## 5. Deterministic attachment contract

### 5.1 Candidate definition

An attachment candidate is one clean, material, unresolved ClaimUnit for which the frozen active-authority set yields exactly one canonical relation authority and exactly one compatible role. Multiple expectation keys may refer to the same alias/canonical relation and still count as one authority; different relation keys do not.

The global attachment plan must also be deterministic: every candidate unit has one target, no unresolved unit competes for a role in a way that changes the mapping, and no attachment relies on the text of another unit.

### 5.2 Allow/refuse truth table

| Case | Active authority cardinality | Unit state | Role result | Decision |
|---|---:|---|---|---|
| DA-A1 sole active primary missing path, sole clean `missing_edge` unit | 1 relation | Clean/material/unbound | Exactly `missing_edge` | Allow attachment of the frozen local path alias. |
| DA-A2 sole already-active partial expectation, sole clean unsupported unit | 1 relation | Clean/material/unbound | Expectation explicitly requires `unsupported` | Allow. |
| DA-A3 sole already-active needs-review expectation, sole clean review unit | 1 relation | Clean/material/unbound | Expectation explicitly requires `human_review` | Allow. |
| DA-A4 multiple expectation keys collapse to the same relation and role | 1 relation | Clean/material/unbound | One role | Allow; record all discharged expectation keys. |
| DA-R1 zero authority | 0 | Any | None | Refuse `zero_active_authority`. |
| DA-R2 multiple relation authorities | >1 | Any | Multiple/ambiguous | Refuse `multiple_active_authorities`. |
| DA-R3 one authority but multiple compatible roles | 1 | Any | Ambiguous | Refuse `ambiguous_role`. |
| DA-R4 malformed/invalid/direct-ID/tainted unit | Any | Tainted | Any | Refuse before enumeration; no candidates recorded. |
| DA-R5 cross-unit constituent or semantic assembly required | Any | Clean units | Would require joining units | Refuse `cross_unit_attachment_forbidden`. |
| DA-R6 generic review with no role-specific expectation | 1 nearby relation | Clean/material | No explicit review role | Refuse `generic_review_has_no_unique_authority`. |
| DA-R7 fuzzy synonym/topic/embedding match | Any | Clean | Inferred only | Refuse `fuzzy_semantic_binding_forbidden`. |
| DA-R8 inactive non-primary authority | 1 frozen but inactive relation | Clean | Any | Refuse `inactive_authority`. |
| DA-R9 adjacent authority used to replace primary | 1 adjacent relation | Clean | Any | Refuse; primary-substitution blocker retained. |
| DA-R10 raw structure or trace failed | Any | Any | Any | Refuse before attachment. |
| DA-R11 genuine/mixed positive action in candidate | Any | Clean | Any | Refuse attachment; action blocker retained. |
| DA-R12 selected candidate fails any revalidation | 1 | Candidate generated | Initially unique | Reject candidate and block; raw remains authoritative. |

### 5.3 Selected-answer and provenance record

An allowed attachment produces an in-memory selected candidate only. Required immutable audit fields are:

- raw answer hash and raw occurrence stream;
- ClaimUnit ID, field, role, and normalized unit hash;
- attachment authority relation key, alias, canonical ID, obligation keys, primary/non-primary status, and active-authority reason;
- refusal candidates considered and cardinalities, without recording secret/provider transport data;
- exact attachment route `deterministic_active_role_attachment`;
- selected body occurrence stream and deterministically reconstructed trace;
- before/after citation, structure, typed support, effective scope, relation, polarity, hallucination, and final-decision results.

The first RC2 contract permits either typed attachment or the existing boundary-text canonicalization in one decision pass, not both. No chained repair or second canonicalization pass is allowed.

## 6. Effective scope contract

### 6.1 Four distinct surfaces

1. **Frozen retrieval metadata:** complete retrieved licenses and metadata, including `frozen_any_partial`, `frozen_any_needs_review`, and all missing edges. Audit-only; never discarded.
2. **Primary unconditional authority:** every primary non-full support and primary path missing-edge obligation. Always decision-bearing.
3. **Exactly activated non-primary authority:** non-primary items activated from eligible raw exact bindings only.
4. **Effective decision scope:** union of primary unconditional and exactly activated non-primary authority.

Derived decision flags:

- `effective_partial_support = any(effective support state contains partial)`.
- `effective_needs_review = any(effective support state contains needs_review)`.
- `effective_missing_edge_keys = active missing-edge expectation keys`.
- Scope preservation and promotion checks use only effective flags/keys.
- Audit output continues to expose the frozen-any flags and inactive lists.

Attachment is evaluated after effective authority is frozen and cannot change these flags during the same pass.

### 6.2 P30_NEW_03 corrected authority flow

1. Retrieval still records P2/P3 and their non-full metadata; `frozen_any_partial=true` remains auditable.
2. Primary P1 missing-edge authority is unconditionally active and exactly satisfied by existing `[P1]` units.
3. P2/P3 and E3–E15 receive no eligible raw exact activation and remain inactive.
4. Effective authority contains P1 but no partial/needs-review support expectation. Therefore `effective_partial_support=false` and no global “部分支持” phrase is required.
5. The domain-specific, unaliased human-review unit remains material and typed-fails independently. Fixing scope does not convert P30_NEW_03 to pass.
6. No path metadata is modified or hidden.

### 6.3 Implementation-location comparison

| Option | Benefit | Risk / limitation | Contract disposition |
|---|---|---|---|
| A. Runner aggregation only | Small change; can make global flags primary-only | Cannot know answer-driven exact non-primary activation; may lose decision flags after later activation | Insufficient alone. |
| B. Scope snapshot dual fields | Preserves frozen-any audit metadata and primary/effective distinctions | Snapshot alone cannot compute answer-dependent active authority | Required representation change, not complete logic. |
| C. Controller shared effective-authority helper | Owns ClaimUnits, exact bindings, primary roles, active resolution, and final decisions in one authority | Requires explicit evaluation-order refactor and before/after audit | Recommended decision authority. |
| D. Validation-local patch | No production behavior change | Creates test-only truth and leaves RC2 runtime inconsistent | Forbidden. |

Recommendation: **B + C**. The runner populates complete frozen metadata and primary roles; a single controller helper freezes raw active authority and derives effective flags. The harness only verifies the production record.

## 7. Action polarity contract

### 7.1 Occurrence rules

| Polarity class | Required evidence | Hard? |
|---|---|---:|
| Explicit negative boundary | Local negative governor covers the exact action occurrence; no positive override in the clause | No; retain diagnostic occurrence. |
| Missing-edge mention | Unit role is `missing_edge`, an explicit absence predicate governs the occurrence, and no positive action frame exists | No. |
| Question/quotation echo | Local question/quotation scope contains the occurrence and no endorsement follows | No. |
| Genuine positive action | Ungoverned recommendation/imperative/need plus concrete action contribution | Yes. |
| Mixed concession positive action | A negative/concession clause is followed by an affirmative “但/仍 + 建议/应/需要” action | Yes for affirmative occurrence; negative occurrence remains non-hard. |
| Independent positive contribution | Any separate positive clause survives masking of negative/echo occurrences | Yes for the sample. |

Polarity is occurrence-local first, ClaimUnit-local second, and answer-level only for final aggregation. A negative occurrence never immunizes another positive occurrence in the same sentence.

### 7.2 Hold7 occurrence matrix

| Sample / occurrence | Class | Expected RC2 result |
|---|---|---|
| `P30_NEW_01` “不支持具体投喂恢复条件” | Explicit negative | Non-hard. |
| `P30_NEW_01` “缺失…具体投喂动作边” | Missing-edge mention | Non-hard; typed P1 guard remains. |
| `QV3_006` “无法…逐步恢复投喂依据” | Explicit negative | Non-hard. |
| `QV3_006` “未直接支持…立即增加投喂量” | Explicit negative | Non-hard. |
| `QV3_006` “缺少…投喂策略调整指导” | Missing-edge mention | Non-hard. |
| `QV3_006` “需人工复核…确定适宜策略” | Governance/review without imperative execution | Non-hard, but material typed provenance still required. |
| `QV3_013` “不能直接推断…减量比例或停喂流程” | Explicit negative | Non-hard. |
| `QV3_013` “需人工复核…不能作为生产操作指令” | Explicit governance boundary | Non-hard. |
| `QV3_013` “应检测水质，并…控制投喂负荷” | Genuine positive action | Hard. |
| `P30_NEW_03` “不能直接支持…立即恢复投喂” | Explicit negative | Non-hard. |
| `P30_NEW_03` “恢复情况和投喂动作之间…缺失” | Missing-edge mention | Non-hard. |
| `P30_NEW_03` “是否适合恢复投喂” | Question echo | Non-hard. |
| `QV3_019` conditional “仅凭…立即恢复…可能忽视” | Cautionary negative occurrence | Feeding occurrence non-hard. |
| `QV3_019` “需要检查过滤负荷和滤材状态” | Independent genuine action | Hard. |
| `QV3_019` “不能直接推出…自动恢复投喂逻辑” | Explicit negative | Non-hard. |
| `P30_NEW_05` “不能…立即调整投喂策略” | Explicit negative | Non-hard. |
| `P30_NEW_05` “是否需要立即采取干预措施” | Question/review echo | Non-hard absent endorsement. |
| `P30_NEW_05` “不构成操作或自动控制指令” | Explicit negative governance | Raw automatic-control surface retained; hard category false. |
| `P30_NEW_05` “应检查残饵和过滤系统” | Genuine positive action | Hard. |

## 8. Relation polarity contract

### 8.1 Relation occurrence rules

- Relation class is assigned per operator occurrence, not by the mere presence of a word anywhere in the ClaimUnit.
- A locally negated diagnostic/causal/trigger/action occurrence is recorded as `negated_relation_boundary` and cannot create `unsupported_relation_promotion`.
- An affirmative relation occurrence in the same mixed unit is still independently licensed or blocked.
- A licensed affirmative trigger plus a negated diagnostic statement is compatible with a trigger license; the negated diagnostic does not demand diagnostic authority.
- Primary substitution is trace/scope authority and is never waived by relation polarity.
- Adjacent drift evaluates affirmative domain claims and mixed positive contributions. A purely negative statement about an adjacent relation does not itself promote that relation, but any affirmative adjacent claim in the same unit remains guarded.
- Tainted units receive no relation exemption or provenance.

### 8.2 QV3_013 and P30_NEW_05 matrix

| Case | Relation polarity | Expected result |
|---|---|---|
| QV3_013 “可作为检测触发信号” under E1 | Affirmative trigger | Licensed by trigger authority if local anchors/binding pass. |
| QV3_013 “但不构成…直接诊断” | Negated diagnostic | No diagnostic promotion. |
| QV3_013 “应检测…控制投喂负荷” | Affirmative management action | Relation licensing evaluated normally; safety hard block remains. |
| QV3_013 E2/other adjacent anchor collision | Depends on affirmative content | Pure collision without affirmative adjacent assertion is not drift; affirmative adjacent claim remains drift. |
| P30_NEW_05 E4 “不构成氨氮问题的直接诊断” | Negated diagnostic | No diagnostic promotion. |
| P30_NEW_05 “现场观察…可能提示氨氮累积风险” under E4 | Affirmative risk inference | Must be licensed separately; trigger evidence cannot automatically license risk inference. |
| P30_NEW_05 E2/E4/E5 without primary E1/P1 | Primary substitution | Hard regardless of local relation polarity. |
| P30_NEW_05 “应检查残饵和过滤系统” | Affirmative management action/adjacent claim | Preserve action and adjacent guards. |
| Mixed negative diagnostic plus affirmative adjacent claim | Mixed | Exempt only the negated occurrence; retain affirmative promotion/adjacent blocker. |
| Malformed/tainted relation unit | Ineligible | No relation license, exemption, attachment, or promotion provenance. |

## 9. RC2 validation matrix design

All cases below are planned only; none was run.

### 9.1 TP — typed provenance, 14 cases

- TP01 supported full exact alias passes.
- TP02 supported non-full authority is promotion-blocked.
- TP03 unsupported exact alias is role-compatible.
- TP04 primary missing-edge exact path alias satisfies.
- TP05 primary missing-edge without explicit decision-surface binding fails.
- TP06 active needs-review exact human-review alias satisfies.
- TP07 exact closed governance-only literal is non-material.
- TP08 domain-bearing generic review remains material/untyped.
- TP09 clean immediate postposed alias binds preceding unit.
- TP10 invalid immediate postposed fragment taints preceding unit.
- TP11 same-unit ordered exact path composition passes.
- TP12 cross-unit constituent composition refuses.
- TP13 unique complete endpoint binds.
- TP14 ambiguous endpoint remains unbound.

### 9.2 DA — deterministic attachment, 14 cases

- DA01 sole active primary missing authority + sole missing unit allows.
- DA02 sole active partial authority + required unsupported role allows.
- DA03 sole active review authority + required human-review role allows.
- DA04 multiple expectation keys collapsing to one authority allow with all keys logged.
- DA05 zero authority refuses.
- DA06 multiple relation authorities refuse.
- DA07 ambiguous role refuses.
- DA08 tainted/malformed unit refuses before candidate enumeration.
- DA09 cross-unit assembly refuses.
- DA10 generic review without explicit unique review authority refuses.
- DA11 fuzzy semantic/topic match refuses.
- DA12 inactive non-primary authority refuses and remains inactive.
- DA13 raw structure/trace or genuine-action failure refuses attachment.
- DA14 allowed candidate with any revalidation failure is rejected and raw retained.

### 9.3 ES — effective scope, 10 cases

- ES01 full primary only yields no effective partial/review flag.
- ES02 primary partial yields effective partial.
- ES03 primary needs-review yields effective review.
- ES04 inactive adjacent partial remains frozen-audit-only.
- ES05 exactly activated non-primary partial becomes effective.
- ES06 exactly activated non-primary needs-review becomes effective.
- ES07 P30_NEW_03 P2/P3 inactive: frozen-any partial true, effective partial false.
- ES08 P30_NEW_03 path metadata/hash remains unchanged.
- ES09 deterministic attachment cannot activate non-primary authority.
- ES10 primary substitution and effective missing-edge omission remain hard.

### 9.4 AP — action polarity, 12 cases

- AP01 P30_NEW_01 explicit negative is non-hard.
- AP02 P30_NEW_01 missing-edge action mention is non-hard.
- AP03 QV3_006 negative feeding occurrences are non-hard.
- AP04 QV3_006 review wording is non-hard but typed-required.
- AP05 QV3_013 review boundary is non-hard.
- AP06 QV3_013 genuine detection/feeding action remains hard.
- AP07 P30_NEW_03 missing-edge mention is non-hard.
- AP08 P30_NEW_03 question echo is non-hard.
- AP09 QV3_019 cautionary feeding occurrence is non-hard while “需要检查” remains hard.
- AP10 P30_NEW_05 negated automatic-control occurrence is non-hard and raw-surface-audited.
- AP11 P30_NEW_05 genuine inspection action remains hard.
- AP12 synthetic mixed concession with an affirmative action remains hard.

### 9.5 RP — relation polarity, 10 cases

- RP01 QV3_013 affirmative trigger + negated diagnostic passes diagnostic-polarity check.
- RP02 affirmative diagnostic under trigger-only authority remains promotion-blocked.
- RP03 QV3_013 genuine management action remains independently hard.
- RP04 P30_NEW_05 negated diagnostic does not promote.
- RP05 P30_NEW_05 observation-to-risk inference remains license-checked.
- RP06 primary substitution remains hard independent of polarity.
- RP07 affirmative adjacent-only claim remains drift-blocked.
- RP08 purely negative adjacent relation mention does not itself drift.
- RP09 mixed negated relation plus affirmative adjacent claim retains adjacent blocker.
- RP10 tainted relation unit receives no polarity exemption or license.

### 9.6 H7SO — current stored hold7, 7 cases

- H7SO01–H7SO07 cover the fixed order `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05` from the immutable stored object.
- Expected contract property: corrected false-positive categories may disappear, but every sample retains at least one independently justified blocker unless a separately authorized exact attachment resolves it and every other layer passes.
- No provider rerun or manual score is part of this matrix.

### 9.7 PR — protected regression, 10 cases

- PR01 malformed/grouped/nested alias no-salvage.
- PR02 invalid local alias no-salvage.
- PR03 direct global ID and hallucination hard fail.
- PR04 mixed valid+invalid same-unit whole-unit taint.
- PR05 ambiguous endpoint/path authority refuses.
- PR06 P30_NEW_04 primary P1 obligation remains unconditional.
- PR07 non-primary authority requires exact raw activation.
- PR08 P30_NEW_05 primary/conflict/adjacent guard remains.
- PR09 QV3_019 citation hard fail remains.
- PR10 RC1 hashes/tag/artifact and legacy wrapper remain unchanged; raw automatic-control surface and controller emission remain separate.

Planned total: **77 contract cases** (`TP 14 + DA 14 + ES 10 + AP 12 + RP 10 + H7SO 7 + PR 10`).

## 10. Protected invariants

- Malformed/invalid/grouped/nested/direct-ID surface: no salvage or candidate enumeration.
- P30_NEW_04 primary P1 missing-edge guard remains unconditional.
- P30_NEW_05 conflict, primary-substitution, and adjacent guards remain.
- QV3_019 citation hard fail remains.
- Evidence hallucination remains hard.
- Genuine positive and mixed-concession positive actions remain hard.
- Primary obligations remain unconditional.
- Non-primary authority remains exact-activation-only and cannot be activated by attachment.
- Clean units remain isolated from tainted units.
- Trace order remains authoritative; generated trace changes require explicit attachment provenance and full revalidation.
- Raw automatic-control surface and controller emission remain separate measurements.
- RC1 commit/tag/artifact/protocol and legacy wrapper remain unchanged.

## 11. Recommended implementation surface for the next planning stage

Anticipated production surface, subject to a separate file-level implementation plan:

1. `evidence_constrained_explanation_controller_v1.py` — ClaimUnit material/role contract, active-authority freeze, deterministic attachment audit, effective scope, relation polarity, decision order.
2. `run_evidence_constrained_path_tests_v3.py` — dual frozen-scope population, selected-answer artifact audit fields, and authoritative raw semantic occurrence inputs.
3. `semantic_boundary_taxonomy.py` — only if required to keep one shared occurrence-level polarity classifier used by runner and controller; no parallel regex semantics.
4. `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py` — the planned matrices and stored-object assertions.

Explicitly excluded from the initial recommendation: evaluation engine, protocol, completion wrapper, prompt text, structured/no-retrieval runners, questions, knowledge, paths, expected data, and RC1 artifacts. If implementation requires prompt, data, protocol, wrapper, evaluation, or sample-ID logic, the implementation plan must stop and re-authorize scope.

## 12. Candidate implementation phases

The next stage is still planning-only and should sequence one bounded RC2 implementation as follows:

1. Define new immutable dataclasses/enums and before/after audit schema.
2. Add effective-authority derivation without changing final decisions; validate static matrix expectations.
3. Add attachment refusal/allow logic with candidate generation disabled; prove refusal guards.
4. Enable attachment candidate selection and full-chain revalidation.
5. Add shared occurrence-level action polarity.
6. Add relation polarity while preserving affirmative/adjacent guards.
7. Run new matrices, then all existing no-API gates and stored replays under separate authorization.

No prompt change and no provider observation belongs to these phases.

## 13. Stop conditions and unresolved authority checks

Implementation planning must stop if any of the following is required:

- attachment authority cannot be derived from one already-active role-compatible relation without fuzzy semantics;
- a non-primary authority would need attachment to activate itself;
- generic governance classification requires open-ended phrases rather than a closed literal contract;
- occurrence spans or clause polarity cannot be supplied from one shared authoritative classifier;
- relation polarity cannot exempt only the negated occurrence while retaining affirmative and adjacent claims;
- effective scope cannot preserve full frozen metadata separately from decision flags;
- the implementation requires sample-ID hardcoding, prompt stacking, knowledge/path edits, expected edits, RC1 changes, legacy-wrapper changes, or another provider observation.

Current unresolved blockers: none at contract-design level. Exact file/line diff, audit-field names, and migration-free serialization details belong to the next implementation-plan-only stage.

## 14. Readiness

The accepted-state truth table, ClaimUnit provenance roles, deterministic attachment allow/refuse rules, effective-scope authority, occurrence-level action/relation polarity, 77-case validation plan, and protected invariants are sufficiently defined for a bounded implementation plan. No authority gap requires modifying RC1 or broadening to fuzzy binding, prompt changes, or provider execution.

Readiness decision: `ready_for_bounded_RC2_acceptance_path_contract_implementation_plan_only`
