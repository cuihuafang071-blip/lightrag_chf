# LightRAG Stage C1-C Codex-assisted exact-source verification batch v1 timezone correction

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_timezone_correction_only` |
| artifact type | correction overlay for access-session IANA timezone provenance label only |
| corrected artifact | `min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1` |
| source re-access | none |
| verification re-execution | none |
| historical-file mutation | prohibited; verification batch v1 remains immutable |
| hard stop | No source/PDF/body/index access; no PASS/PENDING/FAIL change; no human worksheet completion; no verification, admission, seal, snapshot, registry, KB, API, model, runner, validator, or experiment. |

This file is an overlay correction only. It does not modify, replace, or re-execute verification batch v1 and does not claim that any source was revisited.

## 2. Frozen input and hash gate

The unique correction output path was absent before first write. All required frozen inputs existed and matched.

| Frozen input | Exact path | Required and observed identity | Gate |
|---|---|---|---|
| verification batch v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1.md` | raw SHA-256 `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | MATCH |
| verification batch v1 normalized self | same file; Section 18 rule | `8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46` | MATCH |
| worksheet field-count correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1_field_count_correction.md` | raw SHA-256 `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | MATCH |
| admission invalidation record | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1_independent_review_invalidation_and_gap_record.md` | raw SHA-256 `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | MATCH |

Additional read-only confirmation: worksheet field-count correction normalized self `fe64979e99a90e17adce8035f1a30ecc62119a5fb9333ee0a9111d63f0c50dd8`; admission invalidation record normalized self `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9`.

No gate failed.

## 3. Effective correction

```text
incorrect_v1_access_timezone=Asia/Shanghai
corrected_effective_access_timezone=Asia/Singapore
```

Effective interpretation:

- The original local access-session interval remains exactly `2026-07-22T13:03:39+08:00` through `2026-07-22T13:11:37+08:00`.
- The original UTC interval remains exactly `2026-07-22T05:03:39Z` through `2026-07-22T05:11:37Z`.
- UTC offset `+08:00`, calendar date, clock times, duration, ordering, URLs, access depths, and access results are unchanged.
- Only the IANA timezone provenance label is corrected from `Asia/Shanghai` to `Asia/Singapore`.
- This correction does not state or imply that Codex, the user, or any other actor re-accessed a source.

Where verification batch v1 Section 3 associates the recorded access session with `Asia/Shanghai`, this overlay supplies the effective IANA label `Asia/Singapore`. All other bytes and meanings of verification batch v1 remain unchanged.

## 4. Unchanged verification findings

```text
PASS=3
PENDING=2
FAIL=0
```

The exact per-candidate results remain:

| Candidate | Unchanged access depth and assessment |
|---|---|
| `C1A_CAND_0001` | `PENDING`; direct critical Results/Fig. 3 carrier remained unavailable in v1 |
| `C1A_CAND_0003` | `ABSTRACT_ONLY`; Codex claim-level `PASS` only, not full-text verification |
| `C1A_CAND_0004` | `PENDING`; direct corrigendum item-51 body remained unavailable in v1 |
| `C1A_CAND_0006` | `FULL_TEXT_HTML`; Codex claim-level `PASS` |
| `C1A_CAND_0009` | `ABSTRACT_ONLY`; Codex claim-level `PASS` only, not full-text verification |

No metadata, version, license, excerpt, locator, context, scope, correction/retraction/EOC, difference, reasoning, rights recommendation, or evidence-role recommendation is changed. In particular, `C1A_CAND_0004` remains `PARTIAL`/non-final-core bounded, and `C1A_CAND_0006` remains `mixed_compound` with the biomarker/pathogen-challenge boundary.

## 5. Human fields and authoritative state unchanged

All 90 human completion fields remain unchanged and `USER_TO_COMPLETE`. This correction does not name a human verifier, create a human verification time, or claim that the user viewed any source.

The effective authoritative state remains:

```text
current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

The historical human admission transition v1 remains `HASH_VALID` but `INVALID_NOT_EFFECTIVE`. None of its attempted admitted, verifier, verification-time, rights, or evidence-role fields becomes effective through this correction.

## 6. Prohibited-inference and no-execution declaration

This correction creates no source verification, human decision, admission, withdrawal, source/excerpt seal, snapshot, registry row, triple, path, question, KB entry, final eligibility, U12 closure, threshold, action recommendation, or automatic-control instruction.

No source webpage, PDF, source body, official-page index, attachment, supplement, or cache was accessed. No API, model, retrieval, generation, runner, validator, manual scoring, hold7, frozen30, baseline, or experiment was run. No `.env`, API key, base URL, token, or secret was read.

## 7. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_timezone_correction.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none

Verification batch v1, worksheet v1 and its correction, admission invalidation record, all frozen manifests, registry, triples, paths, questions, KB, code, and historical artifacts remain unchanged.

## 8. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=343dd99d44a90498fdf0bd5ff43e4728c51c8b19e4be3d55815b391d44b70bbe`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 9. Readiness

`ready_for_independent_LightRAG_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_timezone_correction_review_only`
