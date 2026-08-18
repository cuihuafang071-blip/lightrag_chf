# Stage2F-D atomic decomposition materialization and successor re-audit summary v1

## Status

- `AUDIT_STATUS = COMPLETED`
- `STAGE2F_D_STATUS = COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW`
- `NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_D_MATERIALIZATION_AND_REAUDIT_REVIEW_ONLY`
- No formal ID, formal admission, KB/path, model, API, LightRAG, or experiment action was performed.

## Fixed results

| Metric | Value |
|---|---:|
| PARENTS_SUPERSEDED | 13 |
| CHILDREN_MATERIALIZED | 77 |
| CARRIED_FORWARD_CANDIDATES | 27 |
| ACTIVE_SUCCESSOR_CANDIDATES | 104 |
| READY_FOR_ADMISSION | 104 |
| BLOCKED_CANDIDATES | 0 |
| INFERENTIAL_NULL_CANDIDATES | 56 |
| DATASET_FAMILY_IDS | 8 |
| INDEPENDENCE_CLUSTERS | 8 |
| COUNT_ELIGIBLE_CLUSTERS | 7 |
| LOCATOR_ASSOCIATIONS | 208 |
| ACTUAL_ATOMIC_DECOMPOSITION | YES |
| FORMAL_IDS_ASSIGNED | NO |
| FORMAL_ADMISSION_PERFORMED | NO |

## Re-audit determination

All 27 carried-forward candidates passed a complete static recheck against their frozen Stage2F-B v2 source, locator, schema, provenance, semantic, conclusion-envelope, and independence fields with no drift. All 77 authorized children passed source identity, source-scoped atomicity, one-relation/one-claim, variable identity, polarity/result class, support semantics, inferential-NULL legality, result and method/boundary locator, experimental-unit, causal/confounding boundary, dataset-family independence, provenance, and conclusion-envelope gates. Therefore the audit is `COMPLETED`, not `COMPLETED_WITH_BLOCKERS`.

The 13 frozen parents are retained only in the parent supersession ledger with `SUPERSEDED_BY_AUTHORIZED_ATOMIC_DECOMPOSITION`; none is in the 104-row active successor pool. A blocked sibling never reactivates its parent. The seven S2E-B2-14 children retain `UNRESOLVED_DO_NOT_COUNT`, so child-row count is not independent-evidence count.

## Input integrity

All listed Stage2F-A/B/C authoritative inputs were hashed before materialization and rehashed after output generation; the hash sets were identical. The exact raw SHA-256 records follow.

| Authoritative input | SHA-256 |
|---|---|
| `results_v3/stage2f_atomicity_decomposition_assessment/stage2f_atomicity_decomposition_assessment_bounded_correction_summary_v1.md` | `f601b0eecce9633e889eab15d30b27c99639afc9daeab0530387e8d9aedf1325` |
| `results_v3/stage2f_atomicity_decomposition_assessment/stage2f_atomicity_decomposition_assessment_ledger_v2.tsv` | `ecf37984e92fbd845c3b7a13d63d5f7ddfaa2595cb2bb6afd5f57c4c283556d1` |
| `results_v3/stage2f_atomicity_decomposition_assessment/stage2f_atomicity_decomposition_blocker_register_v2.tsv` | `b6759928abfc94979457a838831a8a29fd38874a89f28a2d312d426ab099289b` |
| `results_v3/stage2f_atomicity_decomposition_assessment/stage2f_gpt_independent_decomposition_assessment_final_reconciliation_v1.md` | `5773a140c5976065cc0d1eedbdd8b5663091871027194543ecb80dd0719f251f` |
| `results_v3/stage2f_atomicity_decomposition_assessment/stage2f_parent_child_provenance_map_v2.tsv` | `efc8c4356dfca8170117a5cbf69dbc10097248de3b452eec08576319d991ab4f` |
| `results_v3/stage2f_atomicity_decomposition_assessment/stage2f_proposed_atomic_child_candidates_v2.tsv` | `a5257df778adadfc8e54328ac0e610b33d24a17383d0660e271552150d2c3ba0` |
| `results_v3/stage2f_formal_admission_design/stage2f_architecture_v2_1_cross_document_consistency_matrix.md` | `34db41ae60784e67500be521cf89f08a6af693ecda72307556dd33aef205aefe` |
| `results_v3/stage2f_formal_admission_design/stage2f_canonical_source_claim_evidence_schema_v2_1.md` | `0114d0798ce983a6671e09bb4a4c30db7e4ec3e66513b62d841ce32114ffd689` |
| `results_v3/stage2f_formal_admission_design/stage2f_formal_evidence_admission_protocol_v2_1.md` | `754aa070554063389ae4425f88d4af1bc6aa5516f6bfa13d42888caa2c8342bc` |
| `results_v3/stage2f_formal_admission_design/stage2f_formal_identity_and_provenance_contract_v2_1.md` | `6d4688f64a07f1175ba2c3e2a055a597a250df8749d90c2dfddda7e066a89374` |
| `results_v3/stage2f_formal_admission_design/stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md` | `ba3756e1a6d80f791673066b5e8559c43b850f3b3cf6478697ea67499bb11ae5` |
| `results_v3/stage2f_formal_admission_design/stage2f_pre_admission_readiness_audit_spec_v2_1.md` | `e824ce58f00cf43a80863397098e5b12d358cb682007256c8fb66eb5ec7a150e` |
| `results_v3/stage2f_pre_admission_audit/stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md` | `878e073ee89e42e68d9d814ede0bca8a24d733090f021d7b6c2bad4c3b07cea5` |
| `results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_blocker_register_v2.tsv` | `604b8db78e123ced3b40796cdc64ad6449feb33e20fa4bb1b942a04565f309cd` |
| `results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_locator_candidates_v2.tsv` | `778d32dcea5adc03459a987370b2da570493e1c05ee787b93d86c90dc1697679` |
| `results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_readiness_ledger_v2.tsv` | `50ef82c9296ab34f09e65a4e911c394ec2a5defe450856c387071035f2644b94` |
| `results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_reverse_map_v2.tsv` | `fcb2c59eb76ea05daebcda373101478fcc878063dced47148a2a948a8e3f8af1` |
| `results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_source_identity_candidates_v2.tsv` | `9eb32e52311611227dc2e64175db1c3e754f67b7c19da9f4319ff248ab43318e` |

## Output files

- `stage2f_d_parent_supersession_ledger_v1.tsv`
- `stage2f_d_parent_child_materialization_map_v1.tsv`
- `stage2f_d_successor_pre_admission_candidate_ledger_v1.tsv`
- `stage2f_d_successor_pre_admission_readiness_ledger_v1.tsv`
- `stage2f_d_successor_locator_association_map_v1.tsv`
- `stage2f_d_successor_reverse_map_v1.tsv`
- `stage2f_d_successor_pre_admission_blocker_register_v1.tsv`
- `stage2f_d_materialization_and_successor_reaudit_summary_v1.md`

The blocker register intentionally contains its header only because no individual successor candidate is blocked.
