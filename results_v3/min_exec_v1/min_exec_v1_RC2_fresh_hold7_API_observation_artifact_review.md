# RC2 fresh hold7 API observation artifact review

## Stage

`RC2_fresh_hold7_API_observation_artifact_review_and_provenance_binding_only`

## Artifact integrity and identity

- Artifact: `results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md`
- SHA256: `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3`
- Bytes: `972522`
- Final artifact exists and is non-empty.
- Residual temporary files: none.
- HEAD and RC2 annotated-tag peeled target: `56b6f9d3868a1d7cc178ea920f69e8ac7f595478`.
- HEAD parent and RC1 tag target: `d774551a438679acb136c4bac41868eeab4de448`.
- RC2 tag type: `tag`.
- The seven committed authority-tree hashes and the frozen dependency hashes remain the values recorded in the RC2 final authority manifest.
- RC1 observation artifact remains `84a50891078bb1aa4113fc95062dc6e8cae61fc24eb9f0b08e5aa79a92696239`.

## Execution completeness

All seven samples occur exactly once, in the fixed order:

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

Every sample has a parsed generation audit with provider attempt count 1; SDK retry, wrapper/network retry, application regeneration, and citation retry are all 0; cache read/write are false. The top-level protocol records concurrency 1, model `Qwen/Qwen2.5-14B-Instruct`, and protocol hash `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`.

All seven samples carry `final_method_rc2_acceptance_contract_v1`. Every sample has all eight required JSON audit blocks and all 56 blocks parsed successfully: alias surface scan, typed-support expectations, relation licenses, claim units, typed support before/after, relation scope before/after, boundary risks before/after, and RC2 acceptance contract.

## Independently derived aggregate results

| Surface | Result |
| --- | --- |
| Citation pass | 7/7 |
| Structured contract pass | 6/7 |
| Effective-scope pass | 6/7 |
| Typed-support pass | 1/7 |
| Relation-scope pass | 4/7 |
| Action/boundary pass | 0/7 |
| Attachment eligible / attempted / applied | 0 / 0 / 0 |
| Selected provenance | raw 7/7 |
| Accepted / blocked | 0 / 7 |
| Evidence-ID hallucination | 0 |
| Raw automatic-control surface | 3 samples, 3 occurrences |
| Controller automatic-control emission | 0/7 |

These counts are derived from per-sample RC2 selected-answer provenance, attachment plans, stable blocker codes, and occurrence audits; they do not use the artifact's top-level risk headline as a controller aggregate.

## Per-sample observation and classification

| Sample | Observed blockers and classification |
| --- | --- |
| P30_NEW_01 | Citation, structure, scope, and relation pass. Typed omissions include two primary missing-edge obligations and three untyped material disclosures. The review phrase about determining concrete feeding-recovery conditions is classified as affirmative concrete-feeding surface. This is a likely local polarity/role-boundary review candidate, not an accepted-state conclusion; typed and missing-edge blockers remain independently. |
| QV3_006 | Citation, structure, scope, and relation pass; three material disclosures remain untyped. The unsupported sentence beginning with inability to infer the basis for gradual recovery is nevertheless marked affirmative for a recovery literal, indicating likely local-negation-scope overblocking. A separate review phrase about selecting a feeding-strategy adjustment is also hard; neither issue removes the independent typed blockers. |
| P30_NEW_04 | Primary missing-edge omission remains. The clause requiring water testing and control of feeding load is an affirmative management action with independent-positive-contribution audit, so it is a genuine provider-output action blocker and remains protected. |
| QV3_013 | Independent blockers remain: primary missing-edge omission, untyped review disclosure, unsupported promotion, adjacent drift, unlicensed composition, affirmative recovery/feeding language, and affirmative management action. This is not reducible to one polarity classification issue. |
| P30_NEW_03 | Citation, structure, scope, typed support, and relation all pass. Its only stable blockers are action/boundary entries caused by a missing-edge statement containing a recovery-feeding literal. Thus it has every non-action accepted-state precondition, but remains blocked under the current action result; this is an occurrence-local polarity review candidate, not a pass. |
| QV3_019 | The negative recovery/automatic phrases are locally negative or question-governed, but the separate instruction to check filter load and filter material is a genuine affirmative management action. Typed and relation blockers also remain, including adjacent drift and unsupported promotion. |
| P30_NEW_05 | Structure, scope, typed, relation, and action all fail. The primary-substitution guard remains active through `scope:adjacent_evidence_substituted_for_primary`; the trace is not accepted as a substitute for primary authority. Conflict/adjacent drift protections remain, alongside a genuine affirmative instruction to check residual feed. |

## RC1/RC2 descriptive comparison only

The RC1 artifact and RC1 tag remain immutable. The fresh RC2 raw answers differ from the stored RC1 raw answers, and provider determinism is explicitly not guaranteed. Therefore citation, typed-support, or blocker differences cannot be causally attributed to the RC2 acceptance contract from these two observations. Both observations have 0/7 accepted outcomes; there is no evidence here of a real acceptance-rate improvement.

## Operation audit

This review did not run API/model/retrieval, dry-run, harness, replay, or manual scoring. It did not modify source, artifact, Git identity, or frozen data.

## Readiness

`ready_for_RC2_fresh_hold7_API_observation_issue_classification_and_stage_closure_decision`

