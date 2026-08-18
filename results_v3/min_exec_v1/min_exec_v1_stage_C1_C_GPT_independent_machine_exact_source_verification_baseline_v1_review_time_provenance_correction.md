# LightRAG Stage C1-C GPT independent-machine baseline v1 review-time provenance correction

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_v1_review_time_provenance_correction_only` |
| artifact type | correction overlay for GPT independent-machine baseline v1 review-time provenance only |
| corrected artifact | `min_exec_v1_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_v1` |
| source re-access | none |
| verification re-execution | none |
| historical-file mutation | prohibited; baseline v1 remains immutable |
| hard stop | Stop after this correction and its identities. No source re-access, review rerun, result/recommendation change, human worksheet completion, admission, withdrawal, sealing, snapshot, consolidation v2, registry/KB mutation, scoring, experiment, or downstream execution. |

This correction changes only the effective provenance treatment of an unsupported second-level review timestamp. It does not modify or replace baseline v1 and does not create another machine review.

## 2. Frozen input and hash gate

The unique correction output path was absent at entry and immediately before first write. Every required frozen input existed. Raw and normalized-self identities were recomputed read-only and matched.

| Frozen input | Exact path | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|---|
| GPT independent-machine baseline v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_v1.md` | `bbd44a3bcad32528f83d8c9710539490956230e21e14231f6f2db5dc8f90279a` | `cc0cf6d63a01dd5b67b24120b550af73548470b2219b9469626ce1833095183b` | MATCH |
| Codex verification batch v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1.md` | `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | `8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46` | MATCH |
| timezone correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_timezone_correction.md` | `ed0046fe708880875e48d2f0a39bae9d78adef7a1b1b5e9cde1b9f41fb7b43b4` | `343dd99d44a90498fdf0bd5ff43e4728c51c8b19e4be3d55815b391d44b70bbe` | MATCH |
| dual-machine consolidation v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_dual_machine_exact_source_verification_consolidation_v1.md` | `e477e7f2371525c7400be898400e2a6f979a7940b8731b36f8b59def8ab85495` | `eac4266edb47d22b2384acf969081b9558aeefc2c7f0a133c5844625da78c6fa` | MATCH |
| human worksheet v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1.md` | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | `295ce5ae06364755912120173f4256a1dc44fefa5c7648fb2b969df132b379a5` | MATCH |
| worksheet field-count correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1_field_count_correction.md` | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | `fe64979e99a90e17adce8035f1a30ecc62119a5fb9333ee0a9111d63f0c50dd8` | MATCH |
| admission invalidation/gap record | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1_independent_review_invalidation_and_gap_record.md` | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | MATCH |

No gate failed.

## 3. Independent-review finding

The independent-machine review provenance remains:

```text
reviewer_type=independent_machine_reviewer
reviewer_id=GPT_5_6_THINKING_INDEPENDENT_MACHINE_REVIEW
review_date=2026-07-22
review_timezone=Asia/Singapore
provenance_source=user_supplied_current_GPT_review_result
source_reaccess_by_codex=false
human_verification=false
```

The reviewer identity and review date are unchanged. The source access and judgments remain attributed to the user-supplied GPT review, not to Codex. Codex did not re-execute the review or revisit any source in this correction stage.

## 4. Unsupported timestamp declaration

```text
unsupported_v1_value=review_session_at=2026-07-22T14:09:15+08:00
```

There is no independently auditable record supporting the GPT review's hour, minute, or second. The exact baseline-v1 timestamp is therefore not effective provenance. This correction does not infer a replacement hour, minute, second, UTC instant, duration, or access session.

The baseline v1 bytes remain unchanged. Where baseline v1 records the unsupported exact value, this overlay controls its effective interpretation.

## 5. Effective date/time/timezone correction

```text
corrected_effective_review_date=2026-07-22
corrected_effective_review_time=UNKNOWN_NOT_RECORDED
corrected_effective_review_timezone=Asia/Singapore
```

Only the effective time precision is corrected. Reviewer identity, calendar date, IANA timezone provenance, review results, access-depth labels, boundaries, and recommendations remain unchanged. No source was re-accessed and no review was rerun.

## 6. Unchanged five-source result matrix

| Candidate | Unchanged GPT result | Unchanged access boundary |
|---|---|---|
| `C1A_CAND_0001` | `PENDING_DIRECT_RESULTS_CONTEXT_NOT_CLOSED` | official abstract/identity/digestibility-system boundary consistent; Results §3.3/Figure 3 direct carrier not closed |
| `C1A_CAND_0003` | `PASS_ABSTRACT_ONLY` | abstract only; exactly `Carassius gibelio var. CAS Ⅴ`; system/circulation `UNKNOWN` |
| `C1A_CAND_0004` | `PENDING_DIRECT_CORRIGENDUM_CONTEXT_NOT_CLOSED` | VOR abstract and corrigendum identity closed; item 51 body not directly closed; `PARTIAL`; no residual-feed, turbidity, or filtration-mechanism support |
| `C1A_CAND_0006` | `PASS_FULL_TEXT_HTML` | `FULL_TEXT_HTML`; `mixed_compound`; experimental tanks, not pond/RAS; no feeding-behavior or pathogen-challenge support; immune-gene expression is biomarker/transient activation only |
| `C1A_CAND_0009` | `PASS_ABSTRACT_ONLY` | northern subspecies; 80/105/137 g; 35 °C; 180-L recirculating tanks; 28 days; `0.21% day−1` is not a threshold or action |

```text
N_GPT_PASS_FULL_TEXT=1
N_GPT_PASS_ABSTRACT_ONLY=2
N_GPT_PENDING=2
N_GPT_FAIL=0
```

No PASS/PENDING, access-depth, excerpt, locator, context, scope, or boundary judgment changes through this overlay.

## 7. Unchanged recommendations

Rights recommendations remain machine recommendations only:

```text
all_five=permitted_for_internal_research
```

| Candidate | Unchanged rights boundary | Unchanged evidence-role recommendation |
|---|---|---|
| `C1A_CAND_0001` | CC BY 4.0; attribution/license link; internal research; minimum necessary excerpt | `PENDING_HUMAN_DECISION` |
| `C1A_CAND_0003` | CC BY-NC-ND 4.0; attribution; internal noncommercial research; minimum unaltered excerpt; no distributed derivative | `PENDING_HUMAN_DECISION` |
| `C1A_CAND_0004` | CC BY-NC-ND 4.0 for VOR and corrigendum; same NC/ND/minimum-excerpt and same-source-chain boundaries | `partial_conflict_stress_only` |
| `C1A_CAND_0006` | CC BY 4.0; attribution and source/license preservation; minimum necessary excerpt | `PENDING_HUMAN_DECISION` |
| `C1A_CAND_0009` | CC BY-NC-ND 4.0; attribution; internal noncommercial research; minimum unaltered excerpt; no distributed derivative | `PENDING_HUMAN_DECISION` |

No rights or evidence-role value is assigned to the human worksheet. No candidate receives `final_core_eligible`.

## 8. Authoritative state unchanged

```text
human_verification=false
ready_for_admission_under_current_C0_contract=false

current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

All 90 human worksheet fields remain unchanged and `USER_TO_COMPLETE`. The historical human admission transition remains `HASH_VALID` but `INVALID_NOT_EFFECTIVE`.

## 9. Prohibited downstream actions

This correction does not authorize or create source re-access, source verification, human verification, human verifier/time, worksheet completion, admission, withdrawal, source/excerpt seal, snapshot, consolidation v2, registry row, triple, path, question, KB entry, code change, protocol amendment, score, or experiment.

No webpage, PDF, source body, index, metadata endpoint, attachment, supplement, or cache was accessed. No API, model, retrieval, generation, runner, validator, manual scoring, or experiment was run. No `.env`, API key, base URL, token, or secret was read.

## 10. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_GPT_independent_machine_exact_source_verification_baseline_v1_review_time_provenance_correction.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none
- Baseline v1, Codex verification batch, timezone correction, dual-machine consolidation v1, worksheet and correction, invalidation record, registry, triples, paths, questions, KB, code, and historical artifacts changed: none

## 11. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=01fd2aef169287eb3eb32d1f0f251b6e220cdc9bc670368c5dd488e05ffb71c4`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 12. Readiness

`ready_for_independent_LightRAG_stage_C1_C_GPT_machine_baseline_review_time_provenance_correction_review_only`
