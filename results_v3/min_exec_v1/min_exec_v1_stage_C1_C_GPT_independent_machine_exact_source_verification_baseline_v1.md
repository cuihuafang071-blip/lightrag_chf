# LightRAG Stage C1-C GPT independent-machine exact-source verification baseline v1

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_record_v1_only` |
| artifact type | immutable provenance and result baseline for a user-supplied independent-machine review |
| reviewed candidates | `C1A_CAND_0001`, `C1A_CAND_0003`, `C1A_CAND_0004`, `C1A_CAND_0006`, `C1A_CAND_0009` |
| source review actor | GPT-5.6 Thinking, as identified in the user-supplied frozen result |
| Codex role in this stage | byte-level gate checking and artifact creation only |
| human verification | none |
| state-transition authority | none |
| hard stop | Stop after this baseline and its identities. Do not create consolidation v2; do not perform source re-access, new review, human worksheet completion, admission, withdrawal, sealing, snapshot, registry/KB integration, protocol amendment, scoring, experiment, or downstream execution. |

This artifact is not a Codex source verification, not a third review stream, and not human verification. It records the user's frozen GPT review result without changing its PASS/PENDING judgments or access depths.

## 2. Frozen input and hash gate

The unique output path was absent at entry and immediately before first write. Every allowed frozen input existed. Raw and normalized-self identities were recomputed read-only and matched their frozen values.

| Frozen input | Exact path | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|---|
| Codex verification batch v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1.md` | `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | `8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46` | MATCH |
| timezone correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_timezone_correction.md` | `ed0046fe708880875e48d2f0a39bae9d78adef7a1b1b5e9cde1b9f41fb7b43b4` | `343dd99d44a90498fdf0bd5ff43e4728c51c8b19e4be3d55815b391d44b70bbe` | MATCH |
| dual-machine consolidation v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_dual_machine_exact_source_verification_consolidation_v1.md` | `e477e7f2371525c7400be898400e2a6f979a7940b8731b36f8b59def8ab85495` | `eac4266edb47d22b2384acf969081b9558aeefc2c7f0a133c5844625da78c6fa` | MATCH |
| human worksheet v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1.md` | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | `295ce5ae06364755912120173f4256a1dc44fefa5c7648fb2b969df132b379a5` | MATCH |
| worksheet field-count correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1_field_count_correction.md` | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | `fe64979e99a90e17adce8035f1a30ecc62119a5fb9333ee0a9111d63f0c50dd8` | MATCH |
| admission invalidation/gap record | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1_independent_review_invalidation_and_gap_record.md` | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | MATCH |
| C0 protocol v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
| C0 protocol correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| C0 protocol correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
| C1 plan v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_v1.md` | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | `fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d` | MATCH |
| C1 plan correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_correction_v2.md` | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | `a16c891debbca6d1240acd87d50eb133f8ded87d88c38730ce4f7b93432aece9` | MATCH |

No gate failed. The historical human admission transition remains effective only as:

```text
integrity=HASH_VALID
semantic_authority=INVALID_NOT_EFFECTIVE
```

None of its attempted admitted, verifier, verification-time, rights, or evidence-role fields is used here.

## 3. Reviewer provenance

```text
reviewer_type=independent_machine_reviewer
reviewer_id=GPT_5_6_THINKING_INDEPENDENT_MACHINE_REVIEW
review_session_at=2026-07-22T14:09:15+08:00
review_timezone=Asia/Singapore
provenance_source=user_supplied_current_GPT_review_result
source_reaccess_by_codex=false
human_verification=false
```

The official-source access and review judgments recorded below were completed by GPT-5.6 Thinking according to the user-supplied provenance. Codex did not revisit a source, reproduce that review, or independently validate its source-level reasoning in this stage; Codex only checked the frozen local input identities and created this provenance artifact from the supplied result.

## 4. Access policy and limitations

- This stage performed no access to a source webpage, PDF, article body, official index, metadata endpoint, DOI resolver, repository, attachment, supplement, cache, or search result.
- The access depths below are frozen GPT result labels supplied by the user; they are not Codex observations from this stage.
- `ABSTRACT_ONLY` cannot be upgraded to `FULL_TEXT_HTML` by this record.
- Missing direct Results or corrigendum context remains `PENDING`; no access gap is guessed closed.
- Machine PASS is claim- and depth-bounded. It does not establish human verification, admission, final-core status, final eligibility, general scientific truth, or U12 closure.
- No login wall, access control, or interstitial was bypassed, because Codex performed no external access at all.

## 5. Five per-source results

### `C1A_CAND_0001`

```text
gpt_machine_result=PENDING_DIRECT_RESULTS_CONTEXT_NOT_CLOSED
gpt_access_depth=ABSTRACT_AND_IDENTITY_CONTEXT_ONLY; DIRECT_RESULTS_3.3_FIGURE_3_NOT_CLOSED
gpt_identity_finding=CONSISTENT
gpt_excerpt_locator_finding=PENDING_DIRECT_CARRIER
gpt_scope_finding=DIGESTIBILITY_SYSTEM_BOUNDARY_CONSISTENT; EARTHEN_POND_NOT_EXPERIMENTAL_SYSTEM
gpt_rights_recommendation=permitted_for_internal_research
gpt_evidence_role_recommendation=PENDING_HUMAN_DECISION
```

The frozen GPT finding accepts the official abstract, identity, and digestibility-system boundary while leaving Results §3.3/Figure 3 direct-carrier context unresolved. It does not claim full-text closure.

### `C1A_CAND_0003`

```text
gpt_machine_result=PASS_ABSTRACT_ONLY
gpt_access_depth=ABSTRACT_ONLY
gpt_excerpt_locator_finding=PASS_AT_ABSTRACT_DEPTH_ONLY
gpt_scope_finding=CARASSIUS_GIBELIO_VAR_CAS_V_ONLY; SYSTEM_CIRCULATION_UNKNOWN
gpt_rights_recommendation=permitted_for_internal_research
gpt_evidence_role_recommendation=PENDING_HUMAN_DECISION
```

The PASS is limited to the abstract claim and exactly `Carassius gibelio var. CAS Ⅴ`. System and circulation remain `UNKNOWN`; this record makes no full-text inference.

### `C1A_CAND_0004`

```text
gpt_machine_result=PENDING_DIRECT_CORRIGENDUM_CONTEXT_NOT_CLOSED
gpt_access_depth=VOR_ABSTRACT_CLOSED; CORRIGENDUM_IDENTITY_CLOSED; ITEM_51_BODY_NOT_DIRECTLY_CLOSED
gpt_excerpt_locator_finding=VOR_ABSTRACT_PASS; CORRIGENDUM_ITEM_51_PENDING_DIRECT_CARRIER
gpt_scope_finding=PARTIAL; NO_RESIDUAL_FEED_TURBIDITY_OR_FILTRATION_MECHANISM_SUPPORT
gpt_rights_recommendation=permitted_for_internal_research
gpt_evidence_role_recommendation=partial_conflict_stress_only
```

The VOR abstract and corrigendum identity are closed in the supplied GPT result, but item 51 body context is not directly closed. The corrigendum is not an independent source. `PARTIAL` is retained, and no residual-feed, turbidity, or filtration-mechanism claim is added.

### `C1A_CAND_0006`

```text
gpt_machine_result=PASS_FULL_TEXT_HTML
gpt_access_depth=FULL_TEXT_HTML
gpt_excerpt_locator_finding=PASS_AT_FULL_TEXT_HTML_DEPTH
gpt_scope_finding=MIXED_COMPOUND; EXPERIMENTAL_TANKS_NOT_POND_NOT_RAS; NO_FEEDING_BEHAVIOR_OR_PATHOGEN_CHALLENGE_SUPPORT
gpt_biomarker_boundary=IMMUNE_GENE_EXPRESSION_IS_BIOMARKER_TRANSIENT_ACTIVATION_ONLY
gpt_rights_recommendation=permitted_for_internal_research
gpt_evidence_role_recommendation=PENDING_HUMAN_DECISION
```

The frozen result preserves `mixed_compound`. Immune-gene expression is limited to biomarker/transient activation and is not converted into pathogen-challenge evidence or demonstrated resistance benefit.

### `C1A_CAND_0009`

```text
gpt_machine_result=PASS_ABSTRACT_ONLY
gpt_access_depth=ABSTRACT_ONLY
gpt_excerpt_locator_finding=PASS_AT_ABSTRACT_DEPTH_ONLY
gpt_scope_finding=NORTHERN_SUBSPECIES_ONLY; 80_105_137_G; 35_C; 180_L_RECIRCULATING_TANKS; 28_DAYS
gpt_threshold_boundary=0.21_PERCENT_DAY_MINUS_1_IS_NOT_A_THRESHOLD_OR_ACTION
gpt_rights_recommendation=permitted_for_internal_research
gpt_evidence_role_recommendation=PENDING_HUMAN_DECISION
```

The PASS is abstract-only and bounded to the northern subspecies, the three body-weight groups, 35 °C, 180-L recirculating tanks, and 28 days. `0.21% day−1` is not generalized into a threshold, trigger, or action.

## 6. Access-depth matrix

| Candidate | Frozen GPT result | Frozen GPT access depth | Upgrade prohibited |
|---|---|---|---|
| `C1A_CAND_0001` | `PENDING_DIRECT_RESULTS_CONTEXT_NOT_CLOSED` | abstract/identity and system boundary only; Results §3.3/Figure 3 direct context not closed | yes |
| `C1A_CAND_0003` | `PASS_ABSTRACT_ONLY` | `ABSTRACT_ONLY` | yes; not full text |
| `C1A_CAND_0004` | `PENDING_DIRECT_CORRIGENDUM_CONTEXT_NOT_CLOSED` | VOR abstract and corrigendum identity closed; item 51 body not directly closed | yes |
| `C1A_CAND_0006` | `PASS_FULL_TEXT_HTML` | `FULL_TEXT_HTML` | no depth change recorded |
| `C1A_CAND_0009` | `PASS_ABSTRACT_ONLY` | `ABSTRACT_ONLY` | yes; not full text |

```text
N_GPT_PASS_FULL_TEXT=1
N_GPT_PASS_ABSTRACT_ONLY=2
N_GPT_PENDING=2
N_GPT_FAIL=0
```

## 7. Scope and boundary findings

| Candidate | Preserved scope | Prohibited inference |
|---|---|---|
| `C1A_CAND_0001` | digestibility experimental system; official abstract/identity consistent | earthen pond as experimental system; direct Results/Figure closure |
| `C1A_CAND_0003` | exactly `Carassius gibelio var. CAS Ⅴ`; abstract claim only | other strains/species; inferred system or circulation |
| `C1A_CAND_0004` | VOR/corrigendum chain; `PARTIAL` BFT-versus-RAS evidence | residual feed, turbidity, filtration mechanism, independent-source treatment, complete/final-core support |
| `C1A_CAND_0006` | `mixed_compound`; experimental tanks; biomarker/transient activation | pond/RAS framing, feeding behavior, pathogen challenge, demonstrated disease-resistance benefit |
| `C1A_CAND_0009` | northern subspecies; 80/105/137 g; 35 °C; 180-L recirculating tanks; 28 days | universal threshold, operational trigger, action, or broader subspecies/system claim |

## 8. Rights recommendations

```text
all_five=permitted_for_internal_research
```

| Candidate | License boundary retained | Machine recommendation boundary |
|---|---|---|
| `C1A_CAND_0001` | CC BY 4.0 | attribution and license link; internal research; minimum necessary excerpt; no access-depth inference |
| `C1A_CAND_0003` | CC BY-NC-ND 4.0 | attribution; internal noncommercial research; minimum unaltered excerpt; no distributed derivative or expanded dissemination |
| `C1A_CAND_0004` | CC BY-NC-ND 4.0 for VOR and corrigendum | attribution; internal noncommercial research; minimum unaltered excerpt; no distributed derivative; same-source-chain and pending-context boundaries retained |
| `C1A_CAND_0006` | CC BY 4.0 | attribution and source/license preservation; internal research; minimum necessary excerpt |
| `C1A_CAND_0009` | CC BY-NC-ND 4.0 | attribution; internal noncommercial research; minimum unaltered excerpt; no distributed derivative or expanded dissemination |

These are non-legal independent-machine recommendations supplied by the user. They do not populate the human worksheet or become effective rights assignments.

## 9. Evidence-role recommendations

```text
CAND_0004=partial_conflict_stress_only
other_four=PENDING_HUMAN_DECISION
```

| Candidate | Machine recommendation | Effective assignment |
|---|---|---|
| `C1A_CAND_0001` | `PENDING_HUMAN_DECISION` | none |
| `C1A_CAND_0003` | `PENDING_HUMAN_DECISION` | none |
| `C1A_CAND_0004` | `partial_conflict_stress_only` | none; remains a recommendation preserving `PARTIAL` |
| `C1A_CAND_0006` | `PENDING_HUMAN_DECISION` | none |
| `C1A_CAND_0009` | `PENDING_HUMAN_DECISION` | none |

No candidate is assigned or recommended `final_core_eligible`. Machine support and machine agreement do not establish a final-core role or close U12.

## 10. Unresolved gaps

1. `C1A_CAND_0001`: Results §3.3/Figure 3 direct-carrier excerpt, locator, and surrounding context remain unclosed.
2. `C1A_CAND_0004`: corrigendum item 51 body remains directly unclosed; the corrigendum remains part of the same source chain.
3. `C1A_CAND_0003` and `C1A_CAND_0009`: PASS remains abstract-only; all full-text-only fields stay unresolved/UNKNOWN.
4. `C1A_CAND_0006`: full-text machine PASS does not supply feeding-behavior or pathogen-challenge evidence, and does not convert biomarker expression into demonstrated resistance benefit.
5. Human verification, rights assignment, evidence-role decision, U12 closure, admission, sealing, and final eligibility remain unresolved.

## 11. Human-verification and admission disclaimer

```text
human_verification=false
human_verification_complete=false
human_worksheet_fields_completed_by_this_artifact=0
ready_for_admission_under_current_C0_contract=false
```

All 90 human worksheet fields remain unchanged and `USER_TO_COMPLETE`. This artifact names no human verifier, invents no human verification time, and does not claim that the user personally accessed any source. An independent-machine PASS does not authorize admission.

## 12. Authoritative state unchanged

```text
current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

No authoritative state or effective rights/evidence-role field changes through this provenance record.

## 13. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_v1.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none
- Codex batch v1, timezone correction, dual-machine consolidation v1, worksheet and correction, invalidation record, C0/C1 contracts, registry, triples, paths, questions, KB, code, and historical artifacts changed: none

No source was re-accessed. No API, model, retrieval, generation, runner, validator, manual scoring, experiment, or protocol-amendment implementation was run. No `.env`, API key, base URL, token, or secret was read.

## 14. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=cc0cf6d63a01dd5b67b24120b550af73548470b2219b9469626ce1833095183b`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 15. Readiness

`ready_for_independent_LightRAG_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_v1_review_only`
