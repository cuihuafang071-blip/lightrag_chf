# LightRAG Stage C0 Dual-Machine Source-Verification Protocol Amendment Drafting Plan v1 — Verification-Depth Enum Correction

## 1. Stage, scope, and hard stop

```text
stage=LightRAG_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_only
artifact_type=CORRECTION_OVERLAY_ONLY
corrected_artifact=min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1.md
formal_C0_amendment_created=false
blind_review_plan_created=false
source_reaccessed=false
```

This immutable overlay corrects only the drafting plan's mixing of reviewer-level `verification_depth` values with a pair-level qualification-depth classification. The drafting plan v1 remains unchanged. This stage stops after creating this correction and does not implement an amendment, plan or run blind review, qualify a source, admit a source, or create a seal or snapshot.

## 2. Frozen input and hash gate

The unique output path was absent before creation. All required inputs were read only and passed their frozen identity gates.

| Frozen input | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|
| Protocol amendment drafting plan v1 | `86b78a83574721f61600dc06f1e23a35f4bd8c5c2ca764573739e2a0678c6c89` | `c63977cdd3e5915988c9641da7eb061c6e699fa8aadcd636c91ff7bc044a5478` | PASS |
| Project-lead decision-freeze v1 | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | `ac6386e898d06d99487f50093905db63e5cbe921b64871e2ac72112ec1a84746` | PASS |
| Bounded amendment plan v1 | `fb396e003d56d8273074b8f9d45655145f0e05a49f5de2f6565401fdbed12bfe` | `16fb56a6b2e7a7af56e1c086d9c3c2736a77e13a1fae8b6d30b3ff4182eb6cf0` | PASS |
| Current-chain independence correction | `7241b9e187af19432ca867d13b31e835528bf79a935b525ba15d4877aac2f36c` | `dfe49a6470b4eb3c58eee5b99866664943052112ca9e3fb1f97823a0a1615090` | PASS |
| Dual-machine consolidation v2 | `e595d70617e933856683a581220d6f58e01ae39a0000d1aedc395e6e244d6c10` | `447c1d6b6e24113dee1fb2c0d054f9e696515ac1552a0ec58b9a4d9186d00922` | PASS |
| C0 protocol v1 | `f54449d3d437ef8e3a3a48a9121b84e12af842456f51a12cba163238a1c9b803` | `cc1286295af391a836f58e571817533cb3171a56364df91cffb20a21fd6dfed7` | PASS |
| C0 protocol correction v2 | `40c60d661ef13963edc23ff8fe1a75ff62c922c46a4db5f04b8fb7339e37246b` | `8042159d86c855338b65735dff349f119b3a3fca22a87c92d5bfbaa85da76852` | PASS |
| C0 protocol correction v3 | `fca3c716d12c0a3504fe20b541465aab4ecec74cac01b9af48f51ebc0f09718f` | `b96e05822fb3a925475537407cc02be8991f63f8005aa7a8649ca33d7d7c7896` | PASS |
| Admission invalidation/gap record | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdfc4a5487af308e4b7435e12a7d594aedfc1046691fc8d2d7b451e84143ad8` | PASS |

```text
frozen_input_hash_gate=PASS
output_path_preexisting=false
failed_stop_triggered=false
```

## 3. Independent-review finding

Read-only comparison of the frozen drafting plan found that its declared reviewer-level enum is closed, but two later plan expressions use values outside that enum. This is a schema-level defect in the plan, not a change to any source-review finding, access depth, candidate status, rights recommendation, evidence-role recommendation, or human-verification requirement.

```text
verification_depth_schema_finding=REVIEWER_AND_PAIR_LEVEL_SEMANTICS_MIXED
correction_required=true
source_result_reassessment_performed=false
```

## 4. Invalid enum usage

The drafting plan declares:

```text
declared_verification_depth_enum=FULL_TEXT_HTML|FULL_TEXT_PDF_OFFICIAL|ABSTRACT_ONLY|METADATA_ONLY|INDEXED_TEXT_NOT_DIRECT|NO_READABLE_CONTENT
```

It also contains these invalid usages:

```text
invalid_plan_usage_1=verification_depth=FULL_TEXT_DIRECT_BOTH
invalid_plan_usage_2=verification_depth=FULL_TEXT_DIRECT
```

`FULL_TEXT_DIRECT_BOTH` and `FULL_TEXT_DIRECT` are not members of the frozen closed `verification_depth` enum. Neither value may enter the formal amendment as a reviewer-level `verification_depth` value. Any formal amendment drafting must apply this overlay and must not reproduce either invalid expression.

## 5. Corrected reviewer-depth schema

The reviewer-level field and its closed enum remain unchanged:

```text
verification_depth=
FULL_TEXT_HTML
|FULL_TEXT_PDF_OFFICIAL
|ABSTRACT_ONLY
|METADATA_ONLY
|INDEXED_TEXT_NOT_DIRECT
|NO_READABLE_CONTENT
```

Each review artifact must record the exact observed access-depth member for that reviewer. HTML and official PDF are distinct valid direct-full-text witnesses; neither is rewritten to an alias, averaged with the other review, or inferred from a pair-level result.

For a two-review chain, the reviewer fields are separately named:

```text
anchor_verification_depth=<one exact verification_depth closed-enum value>
blind_verification_depth=<one exact verification_depth closed-enum value>
```

## 6. Qualification-depth derived schema

A separate pair-level derived field is introduced for future formal-amendment drafting:

```text
qualification_depth_class=
FULL_TEXT_DIRECT_BOTH
|NONQUALIFYING
```

Its deterministic derivation is:

```text
direct_full_text_depth_set={FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}

IF anchor_verification_depth in direct_full_text_depth_set
AND blind_verification_depth in direct_full_text_depth_set
THEN qualification_depth_class=FULL_TEXT_DIRECT_BOTH
ELSE qualification_depth_class=NONQUALIFYING
```

Accordingly, the future full-text gate must be expressed as:

```text
anchor_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
blind_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
qualification_depth_class=FULL_TEXT_DIRECT_BOTH
```

It must not be expressed as:

```text
verification_depth=FULL_TEXT_DIRECT_BOTH
```

The derived class only represents satisfaction or non-satisfaction of the pair-level depth prerequisite. It does not by itself establish reviewer independence, field agreement, qualification, admission, evidence role, final eligibility, or sealing readiness.

## 7. Future snapshot correction

A future qualification snapshot must not write:

```text
verification_depth=FULL_TEXT_DIRECT
```

It must preserve each review's exact closed-enum depth and separately record the derived pair-level class:

```text
anchor_verification_depth=<exact closed-enum value>
blind_verification_depth=<exact closed-enum value>
qualification_depth_class=FULL_TEXT_DIRECT_BOTH
```

If either reviewer depth is not `FULL_TEXT_HTML` or `FULL_TEXT_PDF_OFFICIAL`, the snapshot must record:

```text
qualification_depth_class=NONQUALIFYING
```

No HTML/PDF averaging, aliasing, inference, normalization to an undeclared depth, or upgrade from indirect/abstract/metadata access is allowed. Snapshot creation is not performed or authorized by this correction.

## 8. Unchanged pilot decisions

```text
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
first_pilot_abstract_bound_admission_enabled=false
ABSTRACT_ONLY=SOURCE_PENDING_C
CAND_0006_future_planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY
future_full_text_evidence_role_ceiling=background_only
first_pilot_final_core_eligible_allowed=false
human_path_status=UNCHANGED
```

The current Codex/GPT chains remain ineligible for qualification because process independence is not confirmed. `CAND_0006` is not qualified, verified, admitted, or sealable. Rights and evidence-role recommendations are unchanged.

## 9. Authoritative state unchanged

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

This schema correction has no admission, verification, rights, evidence-role, registry, KB, or final-eligibility effect.

## 10. Prohibited actions

This stage did not and does not authorize: a formal C0 amendment; a blind-review plan, chain, or reviewer artifact; source, webpage, PDF, index, or body access; qualification; admission; withdrawal; seal; snapshot; human worksheet completion; changes to registry, triples, paths, questions, KB, code, or historical files; API, model, runner, validator, experiment, or manual-scoring execution; candidate-status, rights, or evidence-role changes; or any additional `verification_depth` semantics.

## 11. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none

## 12. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=bbb07ad3838691ce5ca6102eb4c214ff25b11193c80d9aaedbbff9a60b4dc645`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 13. Readiness

```text
correction_overlay_complete=true
formal_C0_amendment_created=false
blind_review_plan_created=false
ready_for_qualification=false
ready_for_admission=false
ready_for_sealing=false
```

`ready_for_independent_LightRAG_stage_C0_dual_machine_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction_review_only`
