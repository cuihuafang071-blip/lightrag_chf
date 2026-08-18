# C1A_CAND_0006 Blind Machine Workspace Inventory v1

## 1. Inventory identity

```text
workspace_inventory_id=DMSV_WS_INV_C1A_CAND_0006_PRESTART@v1
workspace_id=DMSV_WS_C1A_CAND_0006_PRESTART_v1
workspace_path=/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1
workspace_realpath=/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1
workspace_inode=40430094
workspace_mode=0700
workspace_uid=501
workspace_gid=20
inventory_verification_time=2026-07-23T20:45:02+08:00
inventory_timezone=Asia/Shanghai
reviewer_payload_file_count=5
workspace_entry_count=5
workspace_symlink_count=0
```

## 2. Reviewer-visible payload inventory

| filename | size_bytes | raw_sha256 | inode | realpath | mode | uid | gid | nlink | byte_identity |
|---|---:|---|---:|---|---:|---:|---:|---:|---|
| `min_exec_v1_stage_C1_C_CAND_0006_neutral_exact_source_verification_template_v2.md` | 6346 | `6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901` | 40430098 | `/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1/min_exec_v1_stage_C1_C_CAND_0006_neutral_exact_source_verification_template_v2.md` | `0444` | 501 | 20 | 1 | PASS |
| `min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_C0_normative_projection_v1.md` | 6727 | `fe51d5e9e3df609cdeeefbd3b83966ab453a4b116fabd6a846948437e5d85d50` | 40430096 | `/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1/min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_C0_normative_projection_v1.md` | `0444` | 501 | 20 | 1 | PASS |
| `min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_amendment_normative_projection_v1.md` | 7745 | `ca1775bf97b910d9857e179174b32c6c172845d9356a3de660d4d23002ebf5f8` | 40430097 | `/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1/min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_amendment_normative_projection_v1.md` | `0444` | 501 | 20 | 1 | PASS |
| `min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_candidate_identity_projection_v1.md` | 3458 | `afe279d27d2f4064ad05ce92dbbabee2bfa1b6269638fa6aac3bd16c11353c8e` | 40430095 | `/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1/min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_candidate_identity_projection_v1.md` | `0444` | 501 | 20 | 1 | PASS |
| `min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_pre_review_permit_manifest_projection_v1.md` | 6679 | `0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6` | 40430099 | `/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1/min_exec_v1_stage_C1_C_CAND_0006_reviewer_visible_pre_review_permit_manifest_projection_v1.md` | `0444` | 501 | 20 | 1 | PASS |

Each `byte_identity=PASS` result was established with `cmp -s` against its named control-plane source file after materialization and permission locking. No hard link or symbolic link is present.

## 3. Canonical inventory hash

For each row, the canonical line is:

```text
filename<TAB>size_bytes<TAB>raw_sha256<TAB>inode<TAB>realpath<TAB>mode_without_leading_zero<LF>
```

The five lines are sorted bytewise by filename and hashed as raw UTF-8 bytes.

```text
canonical_inventory_sha256=c9b2a445d339ad672e498861fbf6bd46b85fb811ff7451bdbf3f58583cf371fd
control_manifest_present_in_workspace=false
excluded_artifact_present_count=0
inventory_status=PASS
```

The excluded-artifact result follows from an exact allowlist comparison over all five and only five workspace entries; it did not require opening any excluded artifact.
