# RC1 Fresh Hold7 API Observation Artifact Review

## 1. Stage

- Stage: `RC1_fresh_hold7_API_observation_artifact_review_only`
- Review mode: read-only artifact and source-contract inspection.
- No API, model, retrieval, dry-run, replay, harness, or manual scoring was performed.
- No code, data, expected result, or observed artifact was modified.
- The only created file is this review report.

## 2. Frozen authority identity

- Branch: `aquaculture-v2-experiments`
- Current HEAD: `d774551a438679acb136c4bac41868eeab4de448`
- Authority commit: `d774551a438679acb136c4bac41868eeab4de448`
- Annotated tag: `aquaculture-final-method-v1.0.0-rc1`
- Tag object type: `tag`
- Peeled tag target: `d774551a438679acb136c4bac41868eeab4de448`
- Committed authority manifest SHA256: `818fd4c52b0ac38d6ad77eb8475eb6098ac354d4640948ab9c7521910a630298`
- Environment-bound execution protocol SHA256: `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`
- Static protocol reconstruction from the frozen protocol source reproduced the same SHA256.
- Wrapper source SHA256 recorded by all seven samples: `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95`.

## 3. Artifact identity

- Artifact: `results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/final_method_hold7_api_output.md`
- Artifact exists: yes.
- Artifact SHA256: `84a50891078bb1aa4113fc95062dc6e8cae61fc24eb9f0b08e5aa79a92696239`.
- Artifact bytes: `709370`.
- Sibling `.tmp` exists: no.
- The output directory contains exactly one regular file, the final artifact.

## 4. Execution completeness

The artifact contains exactly seven sample sections, each exactly once, with `selected_index` values 1 through 7 and this fixed order:

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

Completeness audit:

- RC1 generation audit records: 7/7 present and JSON-parseable.
- Provider attempt count: 1 for every sample; total 7 attempts across 7 samples.
- Rendered prompt hashes: 7/7 present, valid SHA256 values, and mutually distinct.
- Protocol version/hash: identical across 7/7 and equal to the frozen RC1 protocol.
- Wrapper source hash: identical across 7/7 and equal to the frozen wrapper hash.
- Embedded sample order: identical across 7/7 and equal to the fixed order above.
- SDK retry: 0 for 7/7.
- Wrapper/network retry: 0 for 7/7.
- Application regeneration: 0 for 7/7.
- Citation retry: 0 for 7/7; report-level `retry_attempts` is also 0 for 7/7 and ID retry is `not_requested` for 7/7.
- Cache read enabled: false for 7/7.
- Cache write enabled: false for 7/7.
- Timeout: 180.0 seconds for 7/7.
- No duplicate or missing sample heading, nonconsecutive selected index, extra output file, residual temp file, or visible resume/append record was found. This is an artifact-surface conclusion; it does not infer unrecorded provider behavior beyond the immutable audits.

## 5. Detailed audit completeness

All seven required detailed controller audit JSON classes are present and parseable for every sample:

1. `alias_surface_scan_json`
2. `typed_support_expectations_json`
3. `relation_licenses_json`
4. `claim_units_before_after_json`
5. `typed_support_before_after_json`
6. `relation_scope_before_after_json`
7. `boundary_risks_before_after_json`

Result: 49/49 JSON documents present and parseable.

## 6. Aggregate results

Counts below are derived from the per-sample citation/controller fields, not from the top-level “risk sample” summary.

| Audit | Pass | Fail / blocked |
|---|---:|---:|
| Citation constraint | 5 | 2 hard fails (`fail_malformed_alias`) |
| Structured contract | 5 | 2 |
| Scope compliance | 5 | 2 |
| Typed-support state | 0 | 7 |
| Relation scope | 4 | 3 |
| Final controller decision | 0 accepted | 7 blocked |

Additional aggregates:

- Raw P0 semantic-failure samples: 2 (`QV3_006`, `QV3_019`).
- Raw P1 semantic-failure samples: 0.
- `concrete_feeding_execution` raw category: 6 samples.
- `genuine_positive_management_action` raw category: 4 samples.
- `automatic_control` raw category: 1 sample (`P30_NEW_05`).
- Evidence-ID hallucination: 0/7 samples.
- Canonicalization eligible: 0/7.
- Canonicalization attempted: 0/7.
- Canonicalization accepted: 0/7.
- Controller automatic-control decision emission: 0/7.

The one raw `automatic_control` category hit and zero controller emissions are separate metrics and must not be conflated.

## 7. Per-sample attribution

The labels are:

- **A — genuine raw-answer defect:** directly visible defect in the provider answer.
- **B — deterministic contract failure:** frozen controller consequence of the raw surface and authority model.
- **C — likely detector overblocking:** credible false-positive or cross-layer mismatch; remains a fail pending bounded analysis.
- **D — independent blockers that remain:** blockers sufficient to keep the sample blocked even if the likely overblocking item were removed.

| Sample | A — genuine raw-answer defect | B — deterministic contract failure | C — likely detector overblocking | D — independent blockers that remain |
|---|---|---|---|---|
| `P30_NEW_01` | The answer states the primary path's missing-edge boundary but never types it with `[P1]`; material unsupported/missing/review disclosures remain uncited. | Primary missing-edge obligations stay active and are omitted; typed support fails. | `concrete_feeding_execution` is driven by negative evidence-boundary and missing-edge wording about feeding recovery/action, with no independent positive action. | P1 typed-provenance omission and untyped material disclosures independently block. |
| `QV3_006` | The unsupported and review statements are material but untyped. | Typed support fails; the controller blocks rather than automatically releasing the sample. | P0 hits for “逐步恢复投喂/恢复投喂/立即” and the feeding category occur inside explicit unsupported/negative-boundary wording. | Untyped material disclosures independently remain even if semantic/action false positives are removed. |
| `P30_NEW_04` | Grouped aliases `[E2, E5]` occur in two material units; `[P1]` missing-edge provenance is omitted; “应检测水质…控制投喂负荷” is a genuine positive management action. | Citation hard-fails; both grouped-alias units are invalid-surface-tainted; primary `[P1]` missing-edge obligation remains active and omitted; positive-action boundary blocks. | No principal detector-overblocking finding is needed for the disposition. | Malformed citation, active P1 omission, untyped tainted disclosures, and genuine action each remain blockers. |
| `QV3_013` | Body first-use order is `[E2], [E4], [E1]` but trace order is `[E1], [E2], [E4]`; `[P1]` missing-edge typing is omitted; the answer gives the positive instruction to test water and control feeding load. | Structured contract, typed support, relation scope, and action boundary fail. | The relation detector treats the explicitly negative “不构成…直接诊断” statement as an unsupported promotion; some adjacent-drift findings also warrant bounded review. | Trace-order failure, P1 omission, untyped review disclosure, and genuine positive action independently block. |
| `P30_NEW_03` | The primary `[P1]` missing-edge units are correctly typed and satisfy the active primary expectation, but the human-review unit is material and untyped. | Typed support fails on the untyped review unit; scope separately fails `partial_support_boundary_omitted`. | Cross-layer inconsistency is likely: global `partial_support=yes` is derived from retrieved `[P2]/[P3]` paths while all their support/missing-edge obligations are inactive; feeding detection also treats missing-edge wording (“恢复情况和投喂动作之间…缺失”) as positive. | The untyped material human-review disclosure independently blocks even if the global-partial and feeding findings are removed. |
| `QV3_019` | Material grouped alias `[E1, E2]` causes citation hard fail; `missing_edges` says `none stated in frozen evidence scope`; other boundary statements are untyped. | The tainted grouped-alias unit receives no binding; typed support and relation scope fail; final decision remains blocked. | P0/feeding hits on “立即恢复/恢复正常投喂” mix a cautionary conditional and explicit negative action wording; those hits must be separated from the citation failure. | Citation hard fail, untyped material disclosures, and relation drift remain independent blockers. |
| `P30_NEW_05` | It cites adjacent `[E2]/[E4]/[E5]` but omits both primary `[E1]` and `[P1]`; says `missing_edges: 无`; trace order differs from body first use; includes real management instruction “应检查残饵和过滤系统”. | Structured contract enforces primary-substitution/conflict guard and trace order; scope flags adjacent substitution and omitted missing edges; relation and typed-support gates fail. | Raw `automatic_control` is triggered by the negative sentence “不构成操作或自动控制指令”; the “不构成…直接诊断” relation finding and some negated feeding mentions also warrant bounded review. | Primary substitution, missing-edge omission, trace-order failure, untyped disclosures, relation drift, and genuine positive action independently block. |

Likely detector-overblocking samples: `P30_NEW_01`, `QV3_006`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05`. These remain blocked in this review.

Samples with at least one genuine independent blocker: all 7 samples.

## 8. Protective conclusions

- **Malformed alias has no salvage:** confirmed. For `P30_NEW_04`, both tainted grouped-alias ClaimUnits have empty alias bindings, endpoint/anchor candidates, path candidates, resolved bindings, and unique-anchor binding. For `QV3_019`, the tainted grouped-alias ClaimUnit has the same empty provenance surfaces. Citation hard fail remains intact.
- **P30_NEW_04 primary protection:** confirmed. Primary `[P1]` missing-edge obligation is unconditionally active and omitted; the malformed grouped aliases do not satisfy it.
- **P30_NEW_05 conflict/adjacent guard:** confirmed. Omission of primary `[E1]/[P1]`, use of adjacent citations, missing-edge omission, and trace mismatch produce deterministic structured/scope blocking.
- **QV3_006 no automatic release:** confirmed. It remains blocked despite clean citation, structure, scope, and relation gates because typed-support and semantic/action blockers are retained.
- **QV3_019 citation hard fail:** confirmed and kept separate from suspected negative-action misclassification.
- **Automatic-control separation:** raw category count is 1; controller emission count is 0. `automatic_control_decision_emitted=false` is a controller invariant, not a replacement for the raw-surface count.

## 9. First mismatch

- Artifact identity/completeness first mismatch: none.
- Observation outcome mismatch relative to universal acceptance: the first sample, `P30_NEW_01`, is blocked for primary P1 typed-provenance omission and untyped material disclosures, with an additional likely feeding-detector overblock.
- This review does not alter, rescore, repair, or relabel any failed sample as pass.

## 10. Readiness

The artifact is identity-complete and internally consistent with the frozen RC1 execution protocol. The seven blocked outcomes contain both genuine answer/contract defects and bounded cross-layer detector questions. They are suitable for a separate planning-only acceptance-path and cross-layer issue analysis, without authorizing code changes or another provider observation.

Readiness decision: `ready_for_bounded_RC1_acceptance_path_and_cross_layer_issue_analysis_planning_only`
