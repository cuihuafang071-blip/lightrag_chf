# LightRAG Stage C1-C dual-machine exact-source verification consolidation v1

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C1_C_dual_machine_exact_source_verification_consolidation_v1_only` |
| artifact type | read-only consolidation of two machine-review result streams |
| input stream 1 | Codex-assisted exact-source verification batch v1, interpreted with its timezone correction overlay |
| input stream 2 | user-supplied GPT independent-machine review baseline frozen for this stage |
| exact candidates | `C1A_CAND_0001`, `C1A_CAND_0003`, `C1A_CAND_0004`, `C1A_CAND_0006`, `C1A_CAND_0009` |
| source re-access | none |
| verification re-execution | none |
| human verification | not performed |
| state-transition authority | none |
| hard stop | Stop after this consolidation and its identities. No human worksheet completion, admission, withdrawal, sealing, snapshot, registry/KB integration, scoring, experiment, protocol amendment implementation, or downstream execution. |

This artifact consolidates already frozen machine findings. It is not a third source review. Machine agreement is not human verification; machine `PASS` is not admission, `final_core_eligible`, final eligibility, or U12 closure.

## 2. Frozen input and hash gate

The unique output path was absent at entry and immediately before first write. Every required input existed. Raw and normalized-self identities were recomputed read-only; all matched their frozen values.

| Frozen input | Exact path | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|---|
| Codex verification batch v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1.md` | `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | `8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46` | MATCH |
| timezone correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_timezone_correction.md` | `ed0046fe708880875e48d2f0a39bae9d78adef7a1b1b5e9cde1b9f41fb7b43b4` | `343dd99d44a90498fdf0bd5ff43e4728c51c8b19e4be3d55815b391d44b70bbe` | MATCH |
| human worksheet v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1.md` | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | `295ce5ae06364755912120173f4256a1dc44fefa5c7648fb2b969df132b379a5` | MATCH |
| worksheet field-count correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1_field_count_correction.md` | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | `fe64979e99a90e17adce8035f1a30ecc62119a5fb9333ee0a9111d63f0c50dd8` | MATCH |
| admission invalidation/gap record | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1_independent_review_invalidation_and_gap_record.md` | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | MATCH |
| C0 protocol v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
| C0 protocol correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| C0 protocol correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
| C1 plan v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_v1.md` | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | `fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d` | MATCH |
| C1 plan correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_correction_v2.md` | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | `a16c891debbca6d1240acd87d50eb133f8ded87d88c38730ce4f7b93432aece9` | MATCH |

No gate failed. The historical human admission transition v1 remains file-integrity-valid but semantically ineffective:

```text
integrity=HASH_VALID
semantic_authority=INVALID_NOT_EFFECTIVE
```

Its attempted admitted state, verifier, verification time, rights, and evidence-role fields are not inputs to this consolidation.

## 3. Codex reviewer record

This record identifies a machine artifact, not a human verifier.

```text
reviewer_type=codex_assisted_machine_reviewer
reviewer_id=CODEX_ASSISTED_EXACT_SOURCE_VERIFICATION_BATCH_V1
review_date=2026-07-22
review_access_session_local=2026-07-22T13:03:39+08:00/2026-07-22T13:11:37+08:00
review_access_session_utc=2026-07-22T05:03:39Z/2026-07-22T05:11:37Z
review_timezone=Asia/Singapore
timezone_provenance=verification_batch_v1_timezone_correction_overlay
```

The `+08:00` and UTC intervals are unchanged. Only the effective IANA provenance label is `Asia/Singapore`. This consolidation did not re-access any source.

## 4. GPT reviewer record

The following independent-machine record and conclusions are frozen from the user-supplied baseline for this stage. `review_time` is deliberately not inferred.

```text
reviewer_type=independent_machine_reviewer
reviewer_id=GPT5_6_INDEPENDENT_MACHINE_REVIEW
review_date=2026-07-22
review_time=UNKNOWN_NOT_RECORDED
review_timezone=Asia/Singapore

C1A_CAND_0001=PENDING_DIRECT_RESULTS_CONTEXT_NOT_CLOSED
C1A_CAND_0003=PASS_ABSTRACT_ONLY
C1A_CAND_0004=PENDING_DIRECT_CORRIGENDUM_CONTEXT_NOT_CLOSED
C1A_CAND_0006=PASS_FULL_TEXT_HTML
C1A_CAND_0009=PASS_ABSTRACT_ONLY
```

No source-access time, human identity, or human verification is created from this baseline.

## 5. Five per-source comparisons

### `C1A_CAND_0001`

| Comparison field | Consolidation record |
|---|---|
| Codex assessment | `PENDING`; identity/license and direct abstract were consistent, but Results §3.3/Figure 3 were not directly verified |
| GPT assessment | `PENDING_DIRECT_RESULTS_CONTEXT_NOT_CLOSED` |
| access-depth comparison | Codex: `ABSTRACT_ONLY_DIRECT` plus exact-official-page indexed text, with full-text context not directly verified; GPT: direct Results context not closed. Neither stream establishes full-text verification. |
| excerpt/locator comparison | Both leave “never fully recovered their appetite” and the Results §3.3/Figure 3 locator pending at direct-carrier level. |
| scope comparison | Both preserve digestibility tanks as the experimental system and exclude earthen pond as background only. |
| rights recommendation comparison | Codex and the stage-frozen machine recommendation: `permitted_for_internal_research`, subject to CC BY attribution/license-link and minimum-excerpt boundaries. |
| evidence-role recommendation comparison | Codex and consolidated machine recommendation: `PENDING_HUMAN_DECISION`. |
| unresolved conflict | No cross-machine status conflict; direct Results/Figure context remains unresolved. |
| consolidated machine result | `MACHINE_PENDING` |

### `C1A_CAND_0003`

| Comparison field | Consolidation record |
|---|---|
| Codex assessment | claim-level `PASS` at `ABSTRACT_ONLY` depth |
| GPT assessment | `PASS_ABSTRACT_ONLY` |
| access-depth comparison | Agreement on abstract-only depth; no full-text upgrade. |
| excerpt/locator comparison | Both accept the temperature/feed-intake/final-weight/feed-efficiency excerpt in the VOR abstract results paragraph only. |
| scope comparison | Both restrict the claim to `Carassius gibelio var. CAS Ⅴ`; system/circulation remains `UNKNOWN`. |
| rights recommendation comparison | Codex and stage-frozen machine recommendation: `permitted_for_internal_research`, subject to CC BY-NC-ND, internal noncommercial use, attribution, minimal unaltered quotation, and no distributed derivative. |
| evidence-role recommendation comparison | Codex and consolidated machine recommendation: `PENDING_HUMAN_DECISION`. |
| unresolved conflict | None between machine streams; full-text fields remain unverified/UNKNOWN. |
| consolidated machine result | `MACHINE_PASS_ABSTRACT_ONLY` |

### `C1A_CAND_0004`

| Comparison field | Consolidation record |
|---|---|
| Codex assessment | `PENDING`; VOR abstract direct, but corrigendum item 51 only indexed and not directly verified |
| GPT assessment | `PENDING_DIRECT_CORRIGENDUM_CONTEXT_NOT_CLOSED` |
| access-depth comparison | Both leave direct corrigendum context unclosed; VOR abstract access does not close the chain. |
| excerpt/locator comparison | VOR abstract excerpt is consistent; corrigendum competing-interest excerpt/item-51 locator remains pending at direct-carrier level. |
| scope comparison | Both preserve `PARTIAL`; neither supports residual feed, turbidity, filtration mechanism, or treatment of the corrigendum as an independent source. |
| rights recommendation comparison | Codex and stage-frozen machine recommendation: `permitted_for_internal_research`, subject to CC BY-NC-ND for VOR and corrigendum, internal noncommercial/minimal-unaltered-excerpt boundaries, and same-source-chain treatment. |
| evidence-role recommendation comparison | Codex and consolidated machine recommendation: `partial_conflict_stress_only`; recommendation only, never final-core. |
| unresolved conflict | No cross-machine status conflict; the direct corrigendum body remains unresolved. |
| consolidated machine result | `MACHINE_PENDING` |

### `C1A_CAND_0006`

| Comparison field | Consolidation record |
|---|---|
| Codex assessment | `PASS` at `FULL_TEXT_HTML` depth |
| GPT assessment | `PASS_FULL_TEXT_HTML` |
| access-depth comparison | Agreement on `FULL_TEXT_HTML`. |
| excerpt/locator comparison | Both accept “The experiment was sustained for 15 days” at Methods §2.2 paragraph 1 with full-text context. |
| scope comparison | Both preserve `mixed_compound`, seawater experimental tanks rather than pond/RAS, and no feeding-behavior or pathogen-challenge support. Immune-gene expression is limited to biomarker/transient activation. |
| rights recommendation comparison | Codex and stage-frozen machine recommendation: `permitted_for_internal_research`, subject to CC BY attribution and source/license preservation. |
| evidence-role recommendation comparison | Codex and consolidated machine recommendation: `PENDING_HUMAN_DECISION`. |
| unresolved conflict | None between machine streams; human role assignment and U12 closure remain unresolved. |
| consolidated machine result | `MACHINE_PASS_FULL_TEXT` |

### `C1A_CAND_0009`

| Comparison field | Consolidation record |
|---|---|
| Codex assessment | claim-level `PASS` at `ABSTRACT_ONLY` depth |
| GPT assessment | `PASS_ABSTRACT_ONLY` |
| access-depth comparison | Agreement on abstract-only depth; no full-text upgrade. |
| excerpt/locator comparison | Both accept the `<0.21% day−1` observation only in the VOR abstract results context; typography flattening does not authorize a broader inference. |
| scope comparison | Both restrict the claim to northern subspecies, three body-weight groups, 35 °C, 180-L recirculating tanks, and 28 days. The value is not a threshold or action. |
| rights recommendation comparison | Codex and stage-frozen machine recommendation: `permitted_for_internal_research`, subject to CC BY-NC-ND, internal noncommercial use, attribution, minimal unaltered quotation, and no distributed derivative. |
| evidence-role recommendation comparison | Codex and consolidated machine recommendation: `PENDING_HUMAN_DECISION`. |
| unresolved conflict | None between machine streams; full-text evidence and human role assignment remain unresolved. |
| consolidated machine result | `MACHINE_PASS_ABSTRACT_ONLY` |

## 6. Access-depth matrix

| Candidate | Codex frozen access depth | GPT frozen access depth/result | Consolidated access depth |
|---|---|---|---|
| `C1A_CAND_0001` | `ABSTRACT_ONLY_DIRECT`; full-text indexed official-page text not directly verified | direct Results context not closed | `PENDING_DIRECT_RESULTS_CONTEXT_NOT_CLOSED`; not full text |
| `C1A_CAND_0003` | `ABSTRACT_ONLY` | `PASS_ABSTRACT_ONLY` | `PASS_ABSTRACT_ONLY` |
| `C1A_CAND_0004` | `ABSTRACT_ONLY_VOR_PLUS_INDEXED_CORRIGENDUM_TEXT_NOT_DIRECTLY_VERIFIED` | direct corrigendum context not closed | `PENDING_DIRECT_CORRIGENDUM_CONTEXT_NOT_CLOSED`; not full text |
| `C1A_CAND_0006` | `FULL_TEXT_HTML` | `PASS_FULL_TEXT_HTML` | `PASS_FULL_TEXT_HTML` |
| `C1A_CAND_0009` | `ABSTRACT_ONLY` | `PASS_ABSTRACT_ONLY` | `PASS_ABSTRACT_ONLY` |

Fail-closed rules applied:

```text
PASS + PENDING = PENDING
ABSTRACT_ONLY does not upgrade to FULL_TEXT
machine agreement does not equal human verification
machine PASS does not equal admission or final_core
```

## 7. Agreement/disagreement matrix

| Candidate | Status agreement | Depth agreement | Boundary agreement | Material disagreement | Remaining gap |
|---|---|---|---|---|---|
| `C1A_CAND_0001` | yes: PENDING | yes: critical direct full-text context unclosed | yes: digestibility tanks; pond background excluded | none | Results §3.3/Figure 3 direct context |
| `C1A_CAND_0003` | yes: abstract-only PASS | yes | yes: CAS Ⅴ only; system UNKNOWN | none | human verification and full-text-only fields |
| `C1A_CAND_0004` | yes: PENDING | yes: direct corrigendum context unclosed | yes: `PARTIAL`; prohibited mechanism claims excluded | none | direct item-51/corrigendum context |
| `C1A_CAND_0006` | yes: full-text PASS | yes | yes: `mixed_compound`; biomarker-only boundary | none | human evidence-role decision and U12 |
| `C1A_CAND_0009` | yes: abstract-only PASS | yes | yes: bounded experiment; no threshold/action | none | human verification and full-text-only fields |

The absence of a material machine disagreement does not discharge the C0 human-verification contract.

## 8. Consolidated machine status

| Candidate | Consolidated machine result | Admission effect |
|---|---|---|
| `C1A_CAND_0001` | `MACHINE_PENDING` | none |
| `C1A_CAND_0003` | `MACHINE_PASS_ABSTRACT_ONLY` | none |
| `C1A_CAND_0004` | `MACHINE_PENDING` | none |
| `C1A_CAND_0006` | `MACHINE_PASS_FULL_TEXT` | none |
| `C1A_CAND_0009` | `MACHINE_PASS_ABSTRACT_ONLY` | none |

```text
MACHINE_PASS_FULL_TEXT=1
MACHINE_PASS_ABSTRACT_ONLY=2
MACHINE_PENDING=2
MACHINE_FAIL=0
```

These are consolidation statuses only. The original Codex `PASS=3`, `PENDING=2`, `FAIL=0` findings are unchanged, as are all GPT baseline results.

## 9. Rights recommendations

| Candidate | Consolidated machine recommendation | Minimum boundary retained |
|---|---|---|
| `C1A_CAND_0001` | `permitted_for_internal_research` | CC BY attribution/license link; minimum necessary excerpt; access remains pending |
| `C1A_CAND_0003` | `permitted_for_internal_research` | CC BY-NC-ND; internal noncommercial use; minimal unaltered attributed quotation; no distributed derivative |
| `C1A_CAND_0004` | `permitted_for_internal_research` | CC BY-NC-ND for both chain items; direct corrigendum gap and same-source status retained |
| `C1A_CAND_0006` | `permitted_for_internal_research` | CC BY attribution and source/license preservation |
| `C1A_CAND_0009` | `permitted_for_internal_research` | CC BY-NC-ND; internal noncommercial use; minimal unaltered attributed quotation; no distributed derivative |

Every value is a non-legal machine recommendation, not an effective `rights_and_use_status` assignment. No human worksheet field is populated.

## 10. Evidence-role recommendations

| Candidate | Consolidated machine recommendation | Boundary |
|---|---|---|
| `C1A_CAND_0001` | `PENDING_HUMAN_DECISION` | direct critical context unresolved; no automatic final-core inference |
| `C1A_CAND_0003` | `PENDING_HUMAN_DECISION` | abstract-only bounded claim; role and U12 require human decision |
| `C1A_CAND_0004` | `partial_conflict_stress_only` | recommendation only; preserves `PARTIAL`; never complete/final-core support |
| `C1A_CAND_0006` | `PENDING_HUMAN_DECISION` | `mixed_compound`; biomarker/transient activation only; no pathogen challenge or feeding behavior |
| `C1A_CAND_0009` | `PENDING_HUMAN_DECISION` | abstract-only bounded observation; no threshold/action role |

No row is assigned `final_core_eligible`. `SUPPORTED` does not automatically imply a final-core role, and one source does not close U12.

## 11. Unresolved gaps

1. `C1A_CAND_0001`: direct Results §3.3/Figure 3 excerpt, locator, and surrounding context remain unclosed.
2. `C1A_CAND_0004`: direct corrigendum item-51/body context remains unclosed; the corrigendum remains part of the same source chain and not independent evidence.
3. `C1A_CAND_0003` and `C1A_CAND_0009`: both machine PASS results remain `ABSTRACT_ONLY`; no full-text field may be inferred.
4. `C1A_CAND_0006`: full-text machine agreement does not convert biomarker/transient gene-expression findings into pathogen-challenge or disease-resistance benefit, and supplies no feeding-behavior support.
5. Human worksheet completion remains `0/90`; all 90 fields remain `USER_TO_COMPLETE`.
6. Human verification, human rights assignment, human evidence-role decision, U12 closure, admission, and final eligibility remain unresolved.

## 12. Authoritative state unchanged

```text
current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

This consolidation changes no authoritative state and creates no effective verifier, verification time, rights value, evidence role, admission event, or eligibility decision.

## 13. Admission readiness decision

```text
human_verification_complete=false
ready_for_admission_under_current_C0_contract=false
```

Dual-machine agreement is useful review evidence but does not satisfy the frozen requirement for human original-source verification. The five candidates remain pending under the current C0 contract.

## 14. Prohibited downstream actions

This artifact does not authorize or create human worksheet completion, a human verifier identity/time, source verification, admission, withdrawal, source/excerpt seal, snapshot, registry row, triple, path, question, KB entry, code change, protocol-amendment implementation, manual score, or experiment.

No external source, webpage, PDF, body, index, attachment, supplement, or cache was accessed during this consolidation. No API, model, retrieval, generation, runner, validator, manual scoring, hold7, frozen30, baseline, or experiment was run. No `.env`, API key, base URL, token, or secret was read.

## 15. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_dual_machine_exact_source_verification_consolidation_v1.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none
- Existing verification, worksheet, correction, invalidation, protocol, plan, admission, registry, triples, paths, questions, KB, code, and historical files changed: none

## 16. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=eac4266edb47d22b2384acf969081b9558aeefc2c7f0a133c5844625da78c6fa`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 17. Readiness

`ready_for_independent_LightRAG_stage_C1_C_dual_machine_exact_source_verification_consolidation_v1_review_only`
