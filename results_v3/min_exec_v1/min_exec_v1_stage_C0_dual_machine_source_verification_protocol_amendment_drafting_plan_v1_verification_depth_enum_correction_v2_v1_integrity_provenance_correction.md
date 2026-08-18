# LightRAG Stage C0 Dual-Machine Protocol Amendment Drafting Plan v1 — Verification-Depth Enum Correction v2, v1 Integrity Provenance Correction

## 1. Stage, scope, and hard stop

```text
stage=LightRAG_stage_C0_dual_machine_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_v2_v1_integrity_provenance_correction_only
artifact_type=PROVENANCE_CORRECTION_OVERLAY_ONLY
corrected_artifact=min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_v2.md
historical_artifact_examined=min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction.md
schema_correction_changed=false
formal_C0_amendment_created=false
blind_review_plan_created=false
source_accessed=false
```

This overlay corrects only replacement v2's description of historical correction v1 normalized-self integrity. It does not modify replacement v2, correction v1, drafting plan v1, or any other existing file. It does not restore correction v1 as effective and does not alter the accepted verification-depth schema correction.

Hard stop: any missing or mismatched frozen input, or a pre-existing unique output path, required failed-stop. All gates passed and the output path was absent before creation.

## 2. Frozen input and hash gate

All inputs were examined read only. Raw SHA-256 values were computed over the stored bytes. Normalized-self values were independently reproduced by replacing only the value on each artifact's unique standalone normalized-self identity line with 64 ASCII zeroes and hashing all remaining final UTF-8 bytes unchanged.

| Frozen input | Recomputed raw SHA-256 | Recomputed normalized-self SHA-256 | Gate |
|---|---|---|---|
| Replacement v2 | `0c92d3afdbad764c6521bad9156c0ec90926a9abe401dcf3829cdac46269e96a` | `06a7ebc72ad3df7262c57f91856201c2f0a78f0bd334593124599be9596338d1` | PASS |
| Historical correction v1 | `bb8cbd03e080386c1a0b74e744a6075586f9ef201c8ab20d74a712f754d83feb` | `bbb07ad3838691ce5ca6102eb4c214ff25b11193c80d9aaedbbff9a60b4dc645` | PASS |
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
frozen_input_hash_gate=PASS
output_path_preexisting=false
failed_stop_triggered=false
```

## 3. Independent-review correction basis

The independent integrity review distinguished two separate questions:

1. Does historical correction v1's stored byte identity reproduce?
2. Did historical correction v1 use the correct frozen-input hashes before declaring its input gate passed?

The first answer is yes: both raw and normalized-self integrity pass. The second answer is no: correction v1's frozen-input gate contains incorrect hash values and nevertheless reports a passing gate. Artifact self-integrity therefore does not confer semantic authority on correction v1.

```text
integrity_and_input_gate_are_distinct=true
self_identity_pass_implies_input_gate_pass=false
```

## 4. Incorrect v2 historical statement

Replacement v2 contains these invalid historical statements:

```text
independently_recomputed_normalized_self_sha256=619e33590d9f9b62a1c156e7ef1a5e5651068ac1e838d8e2c1affd8585d30591
correction_v1_normalized_self_integrity=FAIL
```

Those two statements are superseded by this provenance overlay and must not be used. This correction is limited to the historical integrity provenance; replacement v2's schema correction and corrected frozen-input gate are not reopened.

## 5. Corrected v1 raw and normalized integrity

The effective historical integrity record is:

```text
correction_v1_actual_raw_sha256=bb8cbd03e080386c1a0b74e744a6075586f9ef201c8ab20d74a712f754d83feb
correction_v1_declared_normalized_self_sha256=bbb07ad3838691ce5ca6102eb4c214ff25b11193c80d9aaedbbff9a60b4dc645
correction_v1_recomputed_normalized_self_sha256=bbb07ad3838691ce5ca6102eb4c214ff25b11193c80d9aaedbbff9a60b4dc645

correction_v1_raw_integrity=PASS
correction_v1_normalized_self_integrity=PASS
```

Correction v1 is byte-identifiable and its normalized-self identity reproduces. This finding does not restore its semantic authority.

## 6. Remaining v1 input-gate failure

The effective historical authority record remains:

```text
correction_v1_frozen_input_hash_gate=FAIL
correction_v1_semantic_authority=INVALID_NOT_EFFECTIVE
```

The sole valid reason correction v1 is ineffective is that it used incorrect frozen-input hashes and falsely marked that gate `PASS`. Its input gate did not pass. Raw and normalized-self integrity merely identify the unchanged invalid artifact; they do not validate its input claims.

Correction v1 must not be restored as effective, used as a formal-amendment input, or treated as evidence that its frozen inputs passed.

## 7. Replacement v2 validity interpretation

Replacement v2 itself remains hash-valid and its corrected input gate remains valid:

```text
replacement_v2_raw_integrity=PASS
replacement_v2_normalized_self_integrity=PASS
replacement_v2_corrected_frozen_input_hash_gate=PASS
replacement_v2_schema_correction_content=UNCHANGED
```

This overlay supersedes only replacement v2's two incorrect statements about correction v1 normalized-self integrity. It does not negate replacement v2's correct frozen-input recomputation or its verification-depth schema correction.

## 8. Unchanged schema correction

The reviewer-level closed enum remains:

```text
verification_depth=
FULL_TEXT_HTML
|FULL_TEXT_PDF_OFFICIAL
|ABSTRACT_ONLY
|METADATA_ONLY
|INDEXED_TEXT_NOT_DIRECT
|NO_READABLE_CONTENT
```

Reviewer-specific fields remain:

```text
anchor_verification_depth=<one exact closed-enum value>
blind_verification_depth=<one exact closed-enum value>
```

The pair-level derived enum remains:

```text
qualification_depth_class=
FULL_TEXT_DIRECT_BOTH
|NONQUALIFYING
```

The unchanged deterministic derivation is:

```text
IF anchor_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
AND blind_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
THEN qualification_depth_class=FULL_TEXT_DIRECT_BOTH
ELSE qualification_depth_class=NONQUALIFYING
```

The invalid reviewer-level expressions remain prohibited:

```text
verification_depth=FULL_TEXT_DIRECT_BOTH
verification_depth=FULL_TEXT_DIRECT
```

## 9. Unchanged pilot and state boundaries

```text
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
first_pilot_abstract_bound_admission_enabled=false
ABSTRACT_ONLY=SOURCE_PENDING_C
CAND_0006_future_planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY
future_full_text_evidence_role_ceiling=background_only
first_pilot_final_core_eligible_allowed=false
human_path_status=UNCHANGED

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

No candidate status, rights recommendation, evidence-role recommendation, pilot ceiling, or human-path requirement changes.

## 10. Prohibited actions

This stage neither performs nor authorizes:

- restoration of correction v1 as effective or a claim that its frozen-input gate passed;
- modification of the verification-depth schema or its derivation;
- creation or implementation of a formal C0 amendment;
- creation of a blind-review plan, chain, or reviewer artifact;
- source, webpage, PDF, index, or full-text access;
- qualification, admission, withdrawal, seal, or snapshot creation;
- worksheet completion or changes to registry, triples, paths, questions, KB, code, or historical files;
- API, model, runner, validator, experiment, or manual-scoring execution.

## 11. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_v2_v1_integrity_provenance_correction.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none

## 12. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band after the final write.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256. Do not replace separately labeled provenance fields such as `correction_v1_declared_normalized_self_sha256`.

`normalized_self_sha256=f766222d733d25921adfaa79c46760d24b6d4b45590e8da8fdd43071185bb39b`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 13. Readiness

```text
provenance_correction_complete=true
correction_v1_raw_integrity=PASS
correction_v1_normalized_self_integrity=PASS
correction_v1_frozen_input_hash_gate=FAIL
correction_v1_semantic_authority=INVALID_NOT_EFFECTIVE
replacement_v2_schema_correction_content=UNCHANGED
formal_C0_amendment_created=false
blind_review_plan_created=false
ready_for_qualification=false
ready_for_admission=false
ready_for_sealing=false
```

`ready_for_independent_LightRAG_stage_C0_dual_machine_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_v2_v1_integrity_provenance_correction_review_only`
