# LightRAG C1-C CAND_0006 Blind Rereview Plan v1 — Amendment Status and Projection-Source Denylist Correction

## 1. Stage, scope, and hard stop

```text
stage=LightRAG_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1_amendment_status_and_projection_source_denylist_correction_only
artifact_type=PLAN_CORRECTION_OVERLAY_ONLY
corrected_artifact=min_exec_v1_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1.md
correction_scope=AMENDMENT_EFFECTIVE_REVIEW_STATUS_AND_FULL_PROJECTION_SOURCE_DENYLIST
plan_v1_bytes_modified=false
execution_artifact_created=false
```

This overlay corrects two planning interpretations only: the effective formal-amendment chain review status and the denylist treatment of complete source files used to create reviewer-visible projections. It does not modify plan v1 or instantiate a manifest, projection, template, workspace, attestation, log, or reviewer artifact.

Hard stop: a missing or mismatched frozen input, or a pre-existing unique output path, required failed-stop. All gates passed and the output path was absent before creation.

## 2. Frozen input and hash gate

All inputs were examined read only. Raw hashes cover stored bytes. Normalized-self hashes were independently reproduced using each artifact's standalone self-identity rule.

| Frozen input | Recomputed raw SHA-256 | Recomputed normalized-self SHA-256 | Gate |
|---|---|---|---|
| Blind rereview plan v1 | `9a0b978f61a3ebffc6d6ae796143020f7ce316ba0987d9349e2eb06a4889a1fb` | `1b6248832b771cfaa9c98187e1a61533e542ac6c922d24b7f6749d04d5280d34` | PASS |
| Formal amendment v1 | `fe665809ed13437301d3a33175ead5e3e0baa1468131fbcf86ecf8b599e14e8b` | `48994bb0f1457520099baa4c5f444e7712199fb2f3245ec49607a5e9595db0b0` | PASS |
| Amendment timezone correction | `32cbb66925ebcaf6b1bc77f54871990ad43af597da22adc21a7db72f6716c978` | `ae5d65f5938f08c79e06729ecde311acdc36eabbcda5223d0a15957e6ef77feb` | PASS |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | PASS |
| C0 correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | PASS |
| C0 correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | PASS |
| Project-lead decision-freeze v1 | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | `ac6386e898d06d99487f50093905db63e5cbe921b64871e2ac72112ec1a84746` | PASS |

```text
frozen_input_hash_gate=PASS
output_path_preexisting=false
failed_stop_triggered=false
```

## 3. Independent-review correction basis

Independent review distinguishes the immutable status text stored inside amendment v1 from the review status of the effective amendment chain after application and review of its timezone overlay.

It also finds that reviewer-visible field projections do not make their complete source artifacts safe for reviewer access. Projection bytes and full source bytes are different access-control objects and must be placed on opposite sides of the future manifest boundary.

```text
stored_file_status_and_effective_chain_status_are_distinct=true
projection_bytes_and_full_source_artifact_are_distinct=true
correction_required=true
```

## 4. Amendment effective-chain status correction

The controlling status record is:

```text
amendment_file_internal_review_status=PENDING_INDEPENDENT_REVIEW
amendment_effective_chain_review_status=INDEPENDENT_REVIEW_PASSED
amendment_operationally_implemented=false
```

Interpretation:

- amendment v1's original bytes remain unchanged;
- the authorization-timezone correction is hash-valid and has passed review;
- the effective amendment chain has passed independent review;
- the internal `PENDING_INDEPENDENT_REVIEW` text remains a historical field in amendment v1, not the effective chain status;
- review `PASS` does not authorize manifest creation, projection materialization, template instantiation, workspace creation, source access, or blind-review execution.

No amendment v2 is created, and no amendment rule is changed by this overlay.

## 5. Full projection-source denylist correction

Every complete artifact from which reviewer-visible projection bytes are derived must be included in the future manifest's excluded-artifact set. At minimum:

| Full projection-source artifact | Raw SHA-256 | Required reason code |
|---|---|---|
| Formal amendment v1 | `fe665809ed13437301d3a33175ead5e3e0baa1468131fbcf86ecf8b599e14e8b` | `EXCLUDED_FULL_SOURCE_OF_REVIEWER_VISIBLE_PROJECTION` |
| Amendment authorization-timezone correction | `32cbb66925ebcaf6b1bc77f54871990ad43af597da22adc21a7db72f6716c978` | `EXCLUDED_FULL_SOURCE_OF_REVIEWER_VISIBLE_PROJECTION` |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `EXCLUDED_FULL_SOURCE_OF_REVIEWER_VISIBLE_PROJECTION` |
| C0 correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `EXCLUDED_FULL_SOURCE_OF_REVIEWER_VISIBLE_PROJECTION` |
| C0 correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `EXCLUDED_FULL_SOURCE_OF_REVIEWER_VISIBLE_PROJECTION` |
| C1-A manifest, when used for the identity projection | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | `EXCLUDED_FULL_SOURCE_OF_REVIEWER_VISIBLE_PROJECTION` |

The rule is universal, not limited to this minimum list:

```text
projection_allowed=true
full_projection_source_artifact_visible=false
full_projection_source_artifact_in_excluded_set=true
full_projection_source_reason_code=EXCLUDED_FULL_SOURCE_OF_REVIEWER_VISIBLE_PROJECTION
```

If any later reviewer-visible projection is derived from an additional full artifact, that full artifact's exact ID, version, and raw hash must be added to the excluded set before manifest freeze.

## 6. Projection materialization contract

Every reviewer-visible projection must be an independently materialized object:

```text
projection_id
projection_schema_id
projection_schema_version
source_artifact_id
source_artifact_version
source_artifact_raw_sha256
selected_field_paths
redacted_or_excluded_field_paths
projection_bytes_encoding=UTF-8
projection_bytes_line_endings=LF
projection_raw_sha256
projection_canonical_sha256
projection_generation_rule_id
projection_outcome_leak_scan=PASS
projection_independent_review_status=PASS
```

Future manifest invariants:

1. `allowed_local_artifacts` binds only the independently materialized projection bytes and their exact hashes.
2. `excluded_artifacts` separately binds every complete source artifact and the required non-disclosing reason code.
3. A projection hash never authorizes access to the complete source file.
4. Source and projection paths cannot resolve to the same bytes, inode, symlink target, archive member, or mounted object.
5. Projection generation happens before isolated-workspace materialization and is independently reviewed.
6. Any outcome-bearing or nonselected content in a projection fails the leak scan and invalidates that projection version.

No projection is generated by this correction.

## 7. Unchanged blind-review design

The following plan v1 elements remain unchanged:

- exact `C1A_CAND_0006` candidate, source, DOI, version, identity hashes, and official URL allowlist;
- candidate-specific pre-review manifest schema and non-disclosing reason-code policy;
- neutral verification template and closed reviewer-depth enum;
- isolated-context, no-history, no-main-project-filesystem controls;
- exact-official-URL-only network policy and disabled general search;
- tool, connector, filesystem, cache, history, credential, and secret restrictions;
- environment attestation and append-only every-resource-open log;
- control-derived `review_input_crossfeed=false`;
- blind reviewer artifact schema and `human_verification=false`;
- exactly one blind review, freeze before comparison, and no automatic retry;
- preflight, failed-stop, quarantine, independent-review chain, and next-stage ceiling.

No expected answer, excerpt, locator, scope conclusion, rights conclusion, role conclusion, PASS/PENDING label, or anchor finding is added.

## 8. Unchanged pilot and state boundaries

```text
candidate_id=C1A_CAND_0006
candidate_version=VOR_2022
current_status=SOURCE_PENDING_C
planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY
current_qualification_status=NOT_QUALIFIED
current_admission_status=candidate

blind_review_count_under_plan=1
automatic_retry=false
automatic_continuation=false
post_plan_next_stage_ceiling=LightRAG_stage_C1_C_CAND_0006_blind_machine_pre_review_input_manifest_v1_only
post_plan_next_stage_authorized=false

N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
human_verification_complete=false
```

The amendment-chain review pass does not alter candidate state or authorize any next stage.

## 9. Prohibited actions

This stage neither performs nor authorizes:

- modification of plan v1, amendment v1, the timezone correction, or any historical file;
- creation of amendment v2;
- actual manifest, projection, template, workspace, attestation, access log, or reviewer artifact creation;
- source, webpage, PDF, index, or full-text access;
- model, API, retrieval, runner, validator, experiment, or manual-scoring execution;
- qualification, admission, withdrawal, seal, or snapshot creation;
- changes to worksheet, registry, questions, triples, paths, KB, code, or data;
- exposure of full projection-source artifacts to a future blind reviewer.

## 10. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1_amendment_status_and_projection_source_denylist_correction.md`
- MODIFIED: none
- DELETED: none
- Additional files or execution artifacts created: none

## 11. Raw and normalized-self identity

Embedding final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band after final write.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256. Do not replace schema field names or prefixed provenance fields.

`normalized_self_sha256=82c4895b2b9afae0ada2e15b88e6c4198881daff9c497259b6615713dbb52a3c`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 12. Readiness

```text
plan_correction_overlay_complete=true
amendment_effective_chain_review_status=INDEPENDENT_REVIEW_PASSED
amendment_operationally_implemented=false
projection_source_denylist_rule_corrected=true
actual_manifest_created=false
actual_projection_created=false
neutral_template_instantiated=false
isolated_workspace_created=false
blind_review_executed=false
reviewer_artifact_created=false
qualification_created=false
admission_created=false
seal_created=false
snapshot_created=false
```

`ready_for_independent_LightRAG_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1_amendment_status_and_projection_source_denylist_correction_review_only`
