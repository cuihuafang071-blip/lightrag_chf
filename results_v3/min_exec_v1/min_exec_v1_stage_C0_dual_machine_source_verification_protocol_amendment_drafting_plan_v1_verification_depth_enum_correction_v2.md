# LightRAG Stage C0 Dual-Machine Source-Verification Protocol Amendment Drafting Plan v1 — Verification-Depth Enum Correction Replacement v2

## 1. Stage, scope, and hard stop

```text
stage=LightRAG_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_replacement_v2_only
artifact_type=COMPLETE_CORRECTION_REPLACEMENT_V2
replaced_history=min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction.md
corrected_artifact=min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1.md
formal_C0_amendment_created=false
blind_review_plan_created=false
source_reaccessed=false
```

This artifact is the complete replacement v2 for the verification-depth enum correction. It records correction v1 as invalid history, re-runs the frozen-input gate with the correct hashes, and fully restates the accepted schema correction. It does not modify correction v1 or drafting plan v1 and has no amendment, review, qualification, admission, withdrawal, sealing, or snapshot effect.

Hard stop: if any required input identity had failed, or if this unique output path had existed before creation, this artifact could not be created. Neither hard-stop condition occurred.

## 2. Correction v1 invalid-history finding

The historical correction v1 was reviewed read-only at:

`results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction.md`

The controlling invalid-history finding is:

```text
actual_raw_sha256=bb8cbd03e080386c1a0b74e744a6075586f9ef201c8ab20d74a712f754d83feb
declared_normalized_self_sha256=bbb07ad3838691ce5ca6102eb4c214ff25b11193c80d9aaedbbff9a60b4dc645
independently_recomputed_normalized_self_sha256=619e33590d9f9b62a1c156e7ef1a5e5651068ac1e838d8e2c1affd8585d30591

correction_v1_raw_integrity=PASS
correction_v1_normalized_self_integrity=FAIL
correction_v1_frozen_input_hash_gate=FAIL
correction_v1_semantic_authority=INVALID_NOT_EFFECTIVE
```

Raw integrity does not cure normalized-self failure or an incorrect frozen-input gate. Correction v1 is historical invalid evidence only. It must not be used as an effective correction, a formal-amendment input, a qualification input, or an admission basis. This replacement does not alter or delete its bytes.

## 3. Corrected frozen-input and hash gate

The replacement v2 output path was absent at entry and immediately before its first write. The required frozen files were present, read only, and independently rehashed using their stated normalized-self rule.

| Frozen input | Recomputed raw SHA-256 | Recomputed normalized-self SHA-256 | Gate |
|---|---|---|---|
| Drafting plan v1 | `86b78a83574721f61600dc06f1e23a35f4bd8c5c2ca764573739e2a0678c6c89` | `c63977cdd3e5915988c9641da7eb061c6e699fa8aadcd636c91ff7bc044a5478` | PASS |
| Project-lead decision-freeze v1 | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | `ac6386e898d06d99487f50093905db63e5cbe921b64871e2ac72112ec1a84746` | PASS |
| Bounded amendment plan v1 | `fb396e003d56d8273074b8f9d45655145f0e05a49f5de2f6565401fdbed12bfe` | `16fb56a6b2e7a7af56e1c086d9c3c2736a77e13a1fae8b6d30b3ff4182eb6cf0` | PASS |
| Current-chain independence correction | `7241b9e187af19432ca867d13b31e835528bf79a935b525ba15d4877aac2f36c` | `dfe49a6470b4eb3c58eee5b99866664943052112ca9e3fb1f97823a0a1615090` | PASS |
| Dual-machine consolidation v2 | `e595d70617e933856683a581220d6f58e01ae39a0000d1aedc395e6e244d6c10` | `447c1d6b6e24113dee1fb2c0d054f9e696515ac1552a0ec58b9a4d9186d00922` | PASS |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | PASS |
| C0 correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | PASS |
| C0 correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | PASS |
| Admission invalidation record | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | PASS |

```text
corrected_frozen_input_hash_gate=PASS
replacement_v2_output_path_preexisting=false
failed_stop_triggered=false
```

The incorrect C0 and admission-invalidation hashes recorded in correction v1 are not reused by this replacement.

## 4. Original schema defect

Drafting plan v1 declares a closed reviewer-level `verification_depth` enum but later uses pair-level or alias-like values in that reviewer-level field:

```text
declared_verification_depth_enum=FULL_TEXT_HTML|FULL_TEXT_PDF_OFFICIAL|ABSTRACT_ONLY|METADATA_ONLY|INDEXED_TEXT_NOT_DIRECT|NO_READABLE_CONTENT
invalid_plan_usage_1=verification_depth=FULL_TEXT_DIRECT_BOTH
invalid_plan_usage_2=verification_depth=FULL_TEXT_DIRECT
```

`FULL_TEXT_DIRECT_BOTH` and `FULL_TEXT_DIRECT` are not members of the reviewer-level closed enum. They cannot enter a formal amendment as `verification_depth` values. The defect is a level-of-abstraction/schema defect; it does not revise any source finding or candidate status.

## 5. Reviewer-level closed enum

The reviewer-level field remains closed and unchanged:

```text
verification_depth=
FULL_TEXT_HTML
|FULL_TEXT_PDF_OFFICIAL
|ABSTRACT_ONLY
|METADATA_ONLY
|INDEXED_TEXT_NOT_DIRECT
|NO_READABLE_CONTENT
```

Each review artifact must preserve the exact closed-enum value observed by that reviewer. For a two-review chain, the reviewer-specific fields are:

```text
anchor_verification_depth=<one exact closed-enum value>
blind_verification_depth=<one exact closed-enum value>
```

No additional reviewer-level depth semantics are introduced.

## 6. Pair-level derived enum

The pair-level result uses a separate derived field:

```text
qualification_depth_class=
FULL_TEXT_DIRECT_BOTH
|NONQUALIFYING
```

`qualification_depth_class` summarizes only whether both exact reviewer-level depth values meet the direct-full-text depth prerequisite. It is not a reviewer access-depth field and is not interchangeable with `verification_depth`.

## 7. Deterministic derivation

The complete derivation rule is:

```text
IF anchor_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
AND blind_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
THEN qualification_depth_class=FULL_TEXT_DIRECT_BOTH
ELSE qualification_depth_class=NONQUALIFYING
```

The result is deterministic:

- HTML and official PDF remain their exact reviewer-level values.
- A mixed HTML/official-PDF pair may derive `FULL_TEXT_DIRECT_BOTH` without rewriting either reviewer value.
- If either depth is `ABSTRACT_ONLY`, `METADATA_ONLY`, `INDEXED_TEXT_NOT_DIRECT`, or `NO_READABLE_CONTENT`, the derived class is `NONQUALIFYING`.
- No averaging, alias mapping, inference, or upgrade is permitted.

The following remain forbidden:

```text
verification_depth=FULL_TEXT_DIRECT_BOTH
verification_depth=FULL_TEXT_DIRECT
```

The derived depth class is only one gate. It does not by itself prove process independence, field agreement, rights, evidence role, qualification, admission, or sealing readiness.

## 8. Event and snapshot field correction

Any future event or snapshot schema governed by a later authorized formal amendment must store the three fields separately:

```text
anchor_verification_depth=<one exact closed-enum value>
blind_verification_depth=<one exact closed-enum value>
qualification_depth_class=<FULL_TEXT_DIRECT_BOTH|NONQUALIFYING>
```

For a qualifying full-text depth prerequisite, the stored values must satisfy:

```text
anchor_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
blind_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
qualification_depth_class=FULL_TEXT_DIRECT_BOTH
```

If either reviewer-level value is not direct full text:

```text
qualification_depth_class=NONQUALIFYING
```

An event or snapshot must never store `verification_depth=FULL_TEXT_DIRECT` or `verification_depth=FULL_TEXT_DIRECT_BOTH`. This section is a schema correction only; no event or snapshot is created here.

## 9. Unchanged pilot decisions

```text
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
first_pilot_abstract_bound_admission_enabled=false
ABSTRACT_ONLY=SOURCE_PENDING_C
CAND_0006_future_planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY
future_full_text_evidence_role_ceiling=background_only
first_pilot_final_core_eligible_allowed=false
human_path_status=UNCHANGED
```

The current Codex/GPT chains remain ineligible for qualification. `CAND_0006` remains a planning candidate only and is not qualified, verified, admitted, or sealable. Rights and evidence-role recommendations remain unchanged.

## 10. Authoritative state unchanged

```text
CAND_0001=SOURCE_PENDING_C
CAND_0003=SOURCE_PENDING_C
CAND_0004=SOURCE_PENDING_C
CAND_0006=SOURCE_PENDING_C
CAND_0009=SOURCE_PENDING_C

current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
human_verification_complete=false
```

This replacement changes no candidate result, access depth, rights recommendation, evidence-role recommendation, human-path requirement, admission status, or final eligibility.

## 11. Prohibited actions

This stage neither performs nor authorizes:

- creation or implementation of a formal C0 amendment;
- creation of a blind-review plan, blind-review chain, or reviewer artifact;
- access to sources, webpages, PDFs, indexes, or full text;
- qualification, admission, withdrawal, seal, or snapshot creation;
- worksheet completion or changes to registry, triples, paths, questions, KB, code, or historical files;
- API, model, runner, validator, experiment, or manual-scoring execution;
- reuse of correction v1's incorrect frozen-input hashes;
- treatment of correction v1 as effective;
- addition of any other verification-depth semantics.

## 12. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_v2.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none

## 13. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band after the final write.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256. Do not replace the separately labeled historical value `declared_normalized_self_sha256`.

`normalized_self_sha256=06a7ebc72ad3df7262c57f91856201c2f0a78f0bd334593124599be9596338d1`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 14. Readiness

```text
replacement_v2_complete=true
correction_v1_semantic_authority=INVALID_NOT_EFFECTIVE
formal_C0_amendment_created=false
blind_review_plan_created=false
ready_for_qualification=false
ready_for_admission=false
ready_for_sealing=false
```

`ready_for_independent_LightRAG_stage_C0_dual_machine_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_v2_review_only`
