# LightRAG Stage C1-C dual-machine exact-source verification consolidation v2

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C1_C_dual_machine_exact_source_verification_consolidation_v2_only` |
| artifact type | hash-gated consolidation of two independent machine-review provenance chains |
| Codex chain | verification batch v1 plus timezone correction |
| GPT chain | independent-machine baseline v1 plus review-time provenance correction |
| exact candidates | `C1A_CAND_0001`, `C1A_CAND_0003`, `C1A_CAND_0004`, `C1A_CAND_0006`, `C1A_CAND_0009` |
| source re-access | none |
| verification re-execution | none |
| human verification | none |
| state-transition authority | none |
| hard stop | Stop after this v2 consolidation and its identities. No source access, review rerun, human worksheet completion, admission, withdrawal, sealing, snapshot, registry/KB mutation, protocol amendment, scoring, experiment, or downstream execution. |

This artifact compares already frozen machine-review chains. It is not a new source review. Machine agreement is not human verification, admission, U12 closure, final-core assignment, or final eligibility.

## 2. Four-input hash gate

The unique v2 output path was absent at entry and immediately before first write. The four authoritative machine-chain inputs existed, and their raw and normalized-self identities were independently recomputed read-only.

| Authoritative chain input | Exact path | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|---|
| Codex verification batch v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1.md` | `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | `8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46` | MATCH |
| Codex timezone correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_timezone_correction.md` | `ed0046fe708880875e48d2f0a39bae9d78adef7a1b1b5e9cde1b9f41fb7b43b4` | `343dd99d44a90498fdf0bd5ff43e4728c51c8b19e4be3d55815b391d44b70bbe` | MATCH |
| GPT independent-machine baseline v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_v1.md` | `bbd44a3bcad32528f83d8c9710539490956230e21e14231f6f2db5dc8f90279a` | `cc0cf6d63a01dd5b67b24120b550af73548470b2219b9469626ce1833095183b` | MATCH |
| GPT review-time provenance correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_v1_review_time_provenance_correction.md` | `9aa80f23309ae07d76cb8db3120b6b7f98913c7a61c956d23d4b0a1e02228a61` | `01fd2aef169287eb3eb32d1f0f251b6e220cdc9bc670368c5dd488e05ffb71c4` | MATCH |

Supporting frozen inputs were also hash-gated read-only:

| Supporting input | Raw SHA-256 | Normalized-self SHA-256 | Gate/use |
|---|---|---|---|
| human worksheet v1 | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | `295ce5ae06364755912120173f4256a1dc44fefa5c7648fb2b969df132b379a5` | MATCH / human fields remain untouched |
| worksheet field-count correction | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | `fe64979e99a90e17adce8035f1a30ecc62119a5fb9333ee0a9111d63f0c50dd8` | MATCH |
| admission invalidation/gap record | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | MATCH |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
| C0 protocol correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| C0 protocol correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
| C1 plan v1 | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | `fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d` | MATCH |
| C1 plan correction v2 | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | `a16c891debbca6d1240acd87d50eb133f8ded87d88c38730ce4f7b93432aece9` | MATCH |
| dual-machine consolidation v1 | `e477e7f2371525c7400be898400e2a6f979a7940b8731b36f8b59def8ab85495` | `eac4266edb47d22b2384acf969081b9558aeefc2c7f0a133c5844625da78c6fa` | MATCH / invalid history only; not an authoritative dual-machine input |

No gate failed.

## 3. Codex provenance chain

Effective Codex provenance is the batch-v1 record interpreted with its hash-matched timezone overlay:

```text
reviewer_id=CODEX_ASSISTED_EXACT_SOURCE_VERIFICATION_BATCH_V1
review_timezone=Asia/Singapore
provenance_chain=CODEX_BATCH_V1_PLUS_TIMEZONE_CORRECTION
source_reaccess_in_consolidation_v2=false
```

The overlay corrects only the IANA timezone provenance label. The frozen Codex access depths, results, reasoning, rights recommendations, and evidence-role recommendations remain unchanged. This consolidation did not re-access any source.

## 4. GPT provenance chain

Effective GPT provenance is the independent-machine baseline interpreted with its hash-matched review-time correction:

```text
reviewer_id=GPT_5_6_THINKING_INDEPENDENT_MACHINE_REVIEW
review_date=2026-07-22
review_time=UNKNOWN_NOT_RECORDED
review_timezone=Asia/Singapore
provenance_chain=GPT_BASELINE_V1_PLUS_REVIEW_TIME_PROVENANCE_CORRECTION
source_reaccess_in_consolidation_v2=false
```

The baseline's unsupported `review_session_at=2026-07-22T14:09:15+08:00` is not effective provenance and is not restored here. No hour, minute, second, UTC instant, duration, or access session is inferred. GPT result labels, access depths, boundaries, and recommendations remain unchanged.

## 5. Consolidation v1 invalid-history declaration

```text
consolidation_v1_file_integrity=HASH_VALID
consolidation_v1_history_status=INVALID_HISTORY_NOT_AUTHORITATIVE
consolidation_v1_effective_input_role=NONE
```

Consolidation v1 predates the independent, hash-addressed GPT baseline chain and its review-time correction. It is retained only as an immutable historical artifact. It is not treated as either machine-review stream, is not used to establish v2 results, and has no state-transition authority. V2 derives only from the four authoritative chain inputs in Section 2.

## 6. Five per-source comparisons

### `C1A_CAND_0001`

| Comparison field | V2 record |
|---|---|
| Codex result | `PENDING`; `ABSTRACT_ONLY_DIRECT` plus exact-official-page indexed text, with Results §3.3/Figure 3 not directly verified |
| GPT result | `PENDING_DIRECT_RESULTS_CONTEXT_NOT_CLOSED`; abstract/identity/digestibility-system boundary only |
| excerpt/locator comparison | Both leave “never fully recovered their appetite” and the Results §3.3/Figure 3 locator pending at direct-carrier level. |
| scope comparison | Both preserve digestibility tanks as the experimental system and exclude earthen pond as background only. |
| material disagreement | none |
| unresolved gap | direct Results §3.3/Figure 3 excerpt, locator, and surrounding context |
| consolidated result | `MACHINE_PENDING` |

### `C1A_CAND_0003`

| Comparison field | V2 record |
|---|---|
| Codex result | claim-level `PASS` at `ABSTRACT_ONLY` depth |
| GPT result | `PASS_ABSTRACT_ONLY` |
| excerpt/locator comparison | Both accept the temperature/feed-intake/final-weight/feed-efficiency statement only in the VOR abstract results context. |
| scope comparison | Both restrict the claim to `Carassius gibelio var. CAS Ⅴ`; system/circulation remains `UNKNOWN`. |
| material disagreement | none |
| unresolved gap | human verification and every full-text-only field |
| consolidated result | `MACHINE_PASS_ABSTRACT_ONLY` |

### `C1A_CAND_0004`

| Comparison field | V2 record |
|---|---|
| Codex result | `PENDING`; VOR abstract direct, corrigendum item 51 indexed but not directly verified |
| GPT result | `PENDING_DIRECT_CORRIGENDUM_CONTEXT_NOT_CLOSED`; VOR abstract and corrigendum identity closed, item 51 body not directly closed |
| excerpt/locator comparison | Both accept VOR abstract closure and leave the corrigendum item-51/body locator pending at direct-carrier level. |
| scope comparison | Both preserve `PARTIAL`, treat the corrigendum as the same source chain, and exclude residual-feed, turbidity, and filtration-mechanism support. |
| material disagreement | none |
| unresolved gap | direct corrigendum item-51/body context |
| consolidated result | `MACHINE_PENDING` |

### `C1A_CAND_0006`

| Comparison field | V2 record |
|---|---|
| Codex result | `PASS` at `FULL_TEXT_HTML` depth |
| GPT result | `PASS_FULL_TEXT_HTML` |
| excerpt/locator comparison | Both accept “The experiment was sustained for 15 days” at Methods §2.2 paragraph 1 with full-text HTML context. |
| scope comparison | Both preserve `mixed_compound`, experimental tanks rather than pond/RAS, no feeding-behavior or pathogen-challenge support, and biomarker/transient-activation limits for immune-gene expression. |
| material disagreement | none |
| unresolved gap | human evidence-role assignment and U12 closure |
| consolidated result | `MACHINE_PASS_FULL_TEXT` |

### `C1A_CAND_0009`

| Comparison field | V2 record |
|---|---|
| Codex result | claim-level `PASS` at `ABSTRACT_ONLY` depth |
| GPT result | `PASS_ABSTRACT_ONLY` |
| excerpt/locator comparison | Both accept the `<0.21% day−1` observation only at abstract depth. |
| scope comparison | Both restrict the claim to northern subspecies, 80/105/137 g, 35 °C, 180-L recirculating tanks, and 28 days; the value is not a threshold, trigger, or action. |
| material disagreement | none |
| unresolved gap | human verification and every full-text-only field |
| consolidated result | `MACHINE_PASS_ABSTRACT_ONLY` |

## 7. Access-depth matrix

| Candidate | Codex chain | GPT chain | V2 consolidated depth/status |
|---|---|---|---|
| `C1A_CAND_0001` | `ABSTRACT_ONLY_DIRECT`; critical Results context not directly verified | direct Results context not closed | `MACHINE_PENDING`; no full-text closure |
| `C1A_CAND_0003` | `ABSTRACT_ONLY` PASS | `PASS_ABSTRACT_ONLY` | `MACHINE_PASS_ABSTRACT_ONLY` |
| `C1A_CAND_0004` | VOR abstract direct; indexed corrigendum text not directly verified | direct corrigendum context not closed | `MACHINE_PENDING`; no full corrigendum closure |
| `C1A_CAND_0006` | `FULL_TEXT_HTML` PASS | `PASS_FULL_TEXT_HTML` | `MACHINE_PASS_FULL_TEXT` |
| `C1A_CAND_0009` | `ABSTRACT_ONLY` PASS | `PASS_ABSTRACT_ONLY` | `MACHINE_PASS_ABSTRACT_ONLY` |

`ABSTRACT_ONLY` is never upgraded to `FULL_TEXT`. A pending direct carrier remains pending even when both machines agree on the visible metadata or abstract.

## 8. Agreement/disagreement matrix

| Candidate | Status agreement | Depth agreement | Boundary agreement | Material disagreement | Fail-closed consequence |
|---|---|---|---|---|---|
| `C1A_CAND_0001` | yes: pending | yes | yes: digestibility tanks; pond background excluded | none | remains pending |
| `C1A_CAND_0003` | yes: abstract-only PASS | yes | yes: CAS Ⅴ only; system/circulation UNKNOWN | none | abstract-only PASS only |
| `C1A_CAND_0004` | yes: pending | yes | yes: `PARTIAL`; prohibited mechanism claims excluded | none | remains pending |
| `C1A_CAND_0006` | yes: full-text PASS | yes | yes: `mixed_compound`; biomarker-only and no-challenge boundary | none | full-text machine PASS only |
| `C1A_CAND_0009` | yes: abstract-only PASS | yes | yes: bounded experiment; no threshold/action | none | abstract-only PASS only |

```text
PASS_PLUS_PENDING=PENDING
ABSTRACT_ONLY_CANNOT_UPGRADE_TO_FULL_TEXT
MACHINE_AGREEMENT_IS_NOT_HUMAN_VERIFICATION
MACHINE_PASS_IS_NOT_ADMISSION_OR_FINAL_CORE
```

## 9. Consolidated machine results

```text
CAND_0001=MACHINE_PENDING
CAND_0003=MACHINE_PASS_ABSTRACT_ONLY
CAND_0004=MACHINE_PENDING
CAND_0006=MACHINE_PASS_FULL_TEXT
CAND_0009=MACHINE_PASS_ABSTRACT_ONLY

MACHINE_PASS_FULL_TEXT=1
MACHINE_PASS_ABSTRACT_ONLY=2
MACHINE_PENDING=2
MACHINE_FAIL=0
```

These are machine-consolidation labels only. Neither input chain's original result or access-depth judgment is modified.

## 10. Rights recommendations

```text
all_five=permitted_for_internal_research
```

| Candidate | Consolidated machine recommendation boundary |
|---|---|
| `C1A_CAND_0001` | CC BY 4.0; attribution and license link; internal research; minimum necessary excerpt; pending access retained |
| `C1A_CAND_0003` | CC BY-NC-ND 4.0; attribution; internal noncommercial research; minimum unaltered excerpt; no distributed derivative |
| `C1A_CAND_0004` | CC BY-NC-ND 4.0 for VOR and corrigendum; internal noncommercial/minimum-unaltered-excerpt boundaries; same-source chain and pending context retained |
| `C1A_CAND_0006` | CC BY 4.0; attribution and source/license preservation; minimum necessary excerpt |
| `C1A_CAND_0009` | CC BY-NC-ND 4.0; attribution; internal noncommercial research; minimum unaltered excerpt; no distributed derivative |

These are non-legal machine recommendations, not effective human worksheet rights assignments.

## 11. Evidence-role recommendations

```text
CAND_0004=partial_conflict_stress_only
other_four=PENDING_HUMAN_DECISION
```

| Candidate | Consolidated machine recommendation | Assignment effect |
|---|---|---|
| `C1A_CAND_0001` | `PENDING_HUMAN_DECISION` | none |
| `C1A_CAND_0003` | `PENDING_HUMAN_DECISION` | none |
| `C1A_CAND_0004` | `partial_conflict_stress_only` | none; recommendation preserves `PARTIAL` and excludes final-core support |
| `C1A_CAND_0006` | `PENDING_HUMAN_DECISION` | none |
| `C1A_CAND_0009` | `PENDING_HUMAN_DECISION` | none |

No candidate is assigned or recommended `final_core_eligible`. One source and two agreeing machines do not close U12.

## 12. Unresolved gaps

1. `C1A_CAND_0001`: direct Results §3.3/Figure 3 context remains unclosed.
2. `C1A_CAND_0004`: direct corrigendum item-51/body context remains unclosed; the corrigendum is not independent evidence.
3. `C1A_CAND_0003` and `C1A_CAND_0009`: both PASS results remain abstract-only; all full-text-only fields remain unresolved/UNKNOWN.
4. `C1A_CAND_0006`: full-text machine agreement supplies no feeding-behavior or pathogen-challenge support and does not convert biomarker expression into demonstrated resistance benefit.
5. GPT hour/minute/second remain `UNKNOWN_NOT_RECORDED`; the withdrawn baseline second-level timestamp has no effective provenance role.
6. Human verification, human rights assignment, human evidence-role decision, U12 closure, admission, sealing, and final eligibility remain unresolved.

## 13. Human-verification and admission readiness

```text
human_verification_complete=false
ready_for_admission_under_current_C0_contract=false
human_worksheet_fields_completed_by_this_artifact=0
```

All 90 human worksheet fields remain unchanged and `USER_TO_COMPLETE`. Dual-machine agreement cannot be interpreted as human original-source verification, admission readiness under the frozen C0 contract, U12 closure, or final eligibility.

## 14. Authoritative state unchanged

```text
current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

The historical human admission transition remains `HASH_VALID` but `INVALID_NOT_EFFECTIVE`. No attempted admitted state, verifier identity/time, rights value, or evidence role from that transition becomes effective.

## 15. Prohibited downstream actions

This v2 artifact does not authorize or create source access, source verification, human verification, human verifier/time, worksheet completion, admission, withdrawal, source/excerpt seal, snapshot, registry row, triple, path, question, KB entry, code change, C0 protocol amendment, score, experiment, or final eligibility.

No webpage, PDF, source body, official index, metadata endpoint, attachment, supplement, or cache was accessed. No API, model, retrieval, generation, runner, validator, manual scoring, or experiment was run. No `.env`, API key, base URL, token, or secret was read.

## 16. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_dual_machine_exact_source_verification_consolidation_v2.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none
- Four authoritative chain inputs, supporting worksheet/contracts, invalidation record, consolidation v1, registry, triples, paths, questions, KB, code, and historical artifacts changed: none

## 17. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=447c1d6b6e24113dee1fb2c0d054f9e696515ac1552a0ec58b9a4d9186d00922`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 18. Readiness

`ready_for_independent_LightRAG_stage_C1_C_dual_machine_exact_source_verification_consolidation_v2_review_only`
