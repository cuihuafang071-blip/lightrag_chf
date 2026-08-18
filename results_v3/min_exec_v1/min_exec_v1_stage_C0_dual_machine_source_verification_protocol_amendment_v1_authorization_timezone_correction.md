# LightRAG C0 Dual-Machine Source-Verification Protocol Amendment v1 — Authorization Timezone Correction

## 1. Stage, scope, and hard stop

```text
stage=LightRAG_stage_C0_dual_machine_source_verification_protocol_amendment_v1_authorization_timezone_correction_only
artifact_type=AUTHORIZATION_TIMEZONE_PROVENANCE_CORRECTION_OVERLAY
corrected_artifact=min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_v1.md
correction_scope=IANA_TIMEZONE_PROVENANCE_LABEL_ONLY
formal_amendment_bytes_modified=false
protocol_semantics_changed=false
```

This overlay corrects only the project-lead authorization timezone label in formal amendment v1. It does not rewrite amendment v1, create amendment v2, or alter protocol scope, enums, gates, candidate status, rights, evidence role, or downstream authorization boundaries.

Hard stop: any missing or mismatched frozen input, or a pre-existing unique output path, required failed-stop. All gates passed and the output path was absent before creation.

## 2. Frozen input and hash gate

All inputs were examined read only. Raw SHA-256 values cover the stored bytes. Normalized-self values were independently reproduced using each artifact's standalone self-identity rule.

| Frozen input | Recomputed raw SHA-256 | Recomputed normalized-self SHA-256 | Gate |
|---|---|---|---|
| Formal amendment v1 | `fe665809ed13437301d3a33175ead5e3e0baa1468131fbcf86ecf8b599e14e8b` | `48994bb0f1457520099baa4c5f444e7712199fb2f3245ec49607a5e9595db0b0` | PASS |
| Project-lead decision-freeze v1 | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | `ac6386e898d06d99487f50093905db63e5cbe921b64871e2ac72112ec1a84746` | PASS |
| Drafting plan v1 | `86b78a83574721f61600dc06f1e23a35f4bd8c5c2ca764573739e2a0678c6c89` | `c63977cdd3e5915988c9641da7eb061c6e699fa8aadcd636c91ff7bc044a5478` | PASS |
| Verification-depth correction v2 | `0c92d3afdbad764c6521bad9156c0ec90926a9abe401dcf3829cdac46269e96a` | `06a7ebc72ad3df7262c57f91856201c2f0a78f0bd334593124599be9596338d1` | PASS |
| v1-integrity provenance correction | `3fa2cc3f54e498073f137a00816e1a59361f78aff4661fc9256e8ddfc00f9c0b` | `f766222d733d25921adfaa79c46760d24b6d4b45590e8da8fdd43071185bb39b` | PASS |

```text
frozen_input_hash_gate=PASS
output_path_preexisting=false
failed_stop_triggered=false
```

## 3. Independent-review finding

Read-only review found that amendment v1 records the correct project-lead identity, authorization date, unknown time precision, authorization source, scope, and non-human-verification disclaimer, but its IANA timezone provenance label is inconsistent with the frozen project timezone.

```text
authorization_identity_match=PASS
authorization_date_match=PASS
authorization_time_precision_match=PASS
authorization_scope_match=PASS
authorization_timezone_label_match=FAIL
correction_required=TIMEZONE_LABEL_ONLY
```

No source access, protocol reassessment, or candidate reassessment was performed.

## 4. Incorrect timezone provenance

The following amendment v1 value is superseded only for authorization-timezone interpretation:

```text
incorrect_amendment_value=authorization_timezone=Asia/Shanghai
```

It must not be interpreted as the effective project authorization timezone. Amendment v1's stored bytes remain unchanged and retain their raw and normalized-self identities.

## 5. Corrected effective authorization provenance

The controlling effective authorization provenance is:

```text
corrected_effective_authorization_date=2026-07-23
corrected_effective_authorization_time=UNKNOWN_NOT_RECORDED
corrected_effective_authorization_timezone=Asia/Singapore
```

This overlay changes only the IANA timezone provenance label:

- it does not infer an hour, minute, second, offset-specific local time, or UTC instant;
- it does not alter project-lead identity, authorization date, authorization source, scope, or effect;
- it does not claim personal source review or human original-source verification;
- it controls amendment v1's effective authorization-timezone interpretation while preserving amendment v1's immutable bytes.

## 6. Unchanged protocol semantics

```text
formal_amendment_id=C0_DUAL_MACHINE_SOURCE_VERIFICATION_AMENDMENT@v1
formal_effect=PROTOCOL_RULES_ONLY
formal_amendment_review_status=PENDING_INDEPENDENT_REVIEW
formal_amendment_operationally_implemented=false

current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
first_pilot_abstract_bound_admission_enabled=false
ABSTRACT_ONLY=SOURCE_PENDING_C
CAND_0006_future_planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY
future_full_text_evidence_role_ceiling=background_only
first_pilot_final_core_eligible_allowed=false
human_path_status=UNCHANGED
```

All verification-authority, reviewer-depth, qualification-depth, independence, rights, evidence-role, canonicalization, denylist, failure, security, and stage-separation rules remain unchanged.

## 7. Authoritative state unchanged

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

The correction has no qualification, admission, sealing, snapshot, rights, evidence-role, or final-eligibility effect.

## 8. Prohibited downstream actions

This stage neither performs nor authorizes:

- modification or rewrite of formal amendment v1;
- creation of amendment v2;
- creation of a blind-review plan, manifest, workspace, access log, or reviewer artifact;
- source, webpage, PDF, index, or full-text access;
- qualification, admission, withdrawal, seal, or snapshot creation;
- worksheet completion or changes to registry, triples, paths, questions, KB, code, or historical files;
- API, model, runner, validator, experiment, or manual-scoring execution;
- any change to scope, enum, gate, rights, evidence role, or candidate status.

## 9. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_v1_authorization_timezone_correction.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none

## 10. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band after final write.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=ae5d65f5938f08c79e06729ecde311acdc36eabbcda5223d0a15957e6ef77feb`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 11. Readiness

```text
authorization_timezone_correction_complete=true
corrected_effective_authorization_timezone=Asia/Singapore
formal_amendment_bytes_modified=false
protocol_semantics_changed=false
blind_review_plan_created=false
qualification_created=false
admission_created=false
seal_created=false
snapshot_created=false
```

`ready_for_independent_LightRAG_stage_C0_dual_machine_source_verification_protocol_amendment_v1_authorization_timezone_correction_review_only`
