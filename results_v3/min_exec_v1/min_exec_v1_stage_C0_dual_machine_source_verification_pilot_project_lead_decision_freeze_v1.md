# LightRAG Stage C0 bounded dual-machine source-verification pilot project-lead decision freeze v1

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C0_dual_machine_source_verification_pilot_project_lead_decision_freeze_v1_only` |
| artifact type | immutable project-lead decision-freeze record for protocol-path and first-pilot scope |
| decision effect | authorizes only later consideration of a separately instructed amendment-drafting plan stage |
| C0 amendment effect | none; no amendment is drafted or implemented here |
| source-state effect | none |
| human-verification effect | none |
| hard stop | Stop after this decision-freeze and its identities. No amendment drafting, blind-review planning or execution, qualification, admission, withdrawal, sealing, snapshot, worksheet completion, registry/KB mutation, scoring, experiment, or downstream execution. |

This artifact records the project lead's explicit decisions from the current conversation. It does not attest that the project lead opened, read, or verified any source.

## 2. Frozen input and hash gate

The unique decision-freeze output path was absent at entry and immediately before first write. Every required frozen input existed. Raw and normalized-self identities were recomputed read-only and matched.

| Frozen input | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|
| bounded protocol amendment plan v1 | `fb396e003d56d8273074b8f9d45655145f0e05a49f5de2f6565401fdbed12bfe` | `16fb56a6b2e7a7af56e1c086d9c3c2736a77e13a1fae8b6d30b3ff4182eb6cf0` | MATCH |
| current-chain independence correction | `7241b9e187af19432ca867d13b31e835528bf79a935b525ba15d4877aac2f36c` | `dfe49a6470b4eb3c58eee5b99866664943052112ca9e3fb1f97823a0a1615090` | MATCH |
| dual-machine consolidation v2 | `e595d70617e933856683a581220d6f58e01ae39a0000d1aedc395e6e244d6c10` | `447c1d6b6e24113dee1fb2c0d054f9e696515ac1552a0ec58b9a4d9186d00922` | MATCH |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
| C0 protocol correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| C0 protocol correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
| C1 plan v1 | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | `fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d` | MATCH |
| C1 plan correction v2 | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | `a16c891debbca6d1240acd87d50eb133f8ded87d88c38730ce4f7b93432aece9` | MATCH |
| C1-C pending manifest | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | `19c2e20c5336c0a96e9722158d87d422c28e3a0011d465d4918934c144b57ea2` | MATCH |
| admission invalidation/gap record | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | MATCH |
| human worksheet v1 | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | `295ce5ae06364755912120173f4256a1dc44fefa5c7648fb2b969df132b379a5` | MATCH |
| worksheet field-count correction | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | `fe64979e99a90e17adce8035f1a30ecc62119a5fb9333ee0a9111d63f0c50dd8` | MATCH |

No gate failed.

## 3. Project-lead decision provenance

```text
decision_authority_type=PROJECT_LEAD_PROTOCOL_PATH_AUTHORIZATION
project_lead_authorizer_id=USER_SELF_PROJECT_LEAD
decision_source=current_conversation_explicit_user_confirmation
decision_date=2026-07-22
decision_time=UNKNOWN_NOT_RECORDED
decision_timezone=Asia/Singapore
does_not_attest_personal_source_review=true
human_original_source_verification=false
```

No hour, minute, or second is inferred. `USER_SELF_PROJECT_LEAD` is recorded only as the protocol-path decision authority. It is not written into, and does not supply, `researcher_verifier_id`, `human_verification_at`, or `researcher_verified_against_source`.

## 4. Exact pilot candidate scope

The first pilot is limited to these five exact candidate IDs and their currently frozen source/version identities:

```text
C1A_CAND_0001
C1A_CAND_0003
C1A_CAND_0004
C1A_CAND_0006
C1A_CAND_0009
```

```text
pilot_scope_binding_mode=EXACT_CURRENT_FROZEN_SOURCE_VERSION_IDENTITIES_ONLY
candidate_substitution_allowed=false
version_substitution_allowed=false
scope_extension_to_other_candidates_or_batches=false
```

The scope is bound to the exact identities referenced by the hash-gated planning/correction/consolidation and pending-state chain. A changed candidate identity, source, version, or hash is outside this decision and requires a new decision artifact.

## 5. Frozen ten-decision set

The project lead freezes the following decisions:

1. 原则上允许后续起草 `DUAL_MACHINE_CONSTRAINED` 协议路径，但当前不实施、不 qualification、不 admission。

2. 首个 pilot 仅适用于以下五个 exact candidates 及其当前冻结 source/version identities：

```text
C1A_CAND_0001
C1A_CAND_0003
C1A_CAND_0004
C1A_CAND_0006
C1A_CAND_0009
```

3. 当前 Codex/GPT 链只有：

```text
hash_integrity=PASS
content_agreement=PASS
process_independence=NOT_CONFIRMED
```

当前链不得用于 dual-machine qualification。

4. 首个 pilot 禁止 abstract-bound admission：

```text
first_pilot_abstract_bound_admission_enabled=false
ABSTRACT_ONLY=SOURCE_PENDING_C
```

5. 当前仅：

```text
C1A_CAND_0006=ELIGIBLE_FOR_FUTURE_BLIND_REVIEW_PLANNING_ONLY
```

不得写成 qualified、verified、admitted 或 sealable。

6. 即使 future full-text dual-machine qualification 通过，首个 pilot 的 evidence-role 上限仍为：

```text
background_only
```

7. 首个 pilot 中五篇来源全部禁止：

```text
final_core_eligible
```

8. 新 blind reviewer 在冻结自身结果前，不得读取现有：

- Codex verification findings；
- GPT baseline findings；
- consolidation v1/v2；
- candidate-result summaries；
- 当前来源结论或 recommendations。

9. 以下阶段必须分别授权、分别创建 artifact、分别独立审查：

```text
C0 amendment drafting
blind review
qualification
admission
sealing
```

不得自动连续执行。

10. 本决策仅授权协议路径与 pilot scope，不代表用户本人逐篇打开、阅读或核验了任何来源。

No decision above performs the action it discusses.

## 6. Current-chain independence status

```text
current_codex_gpt_chain_hash_integrity=PASS
current_codex_gpt_content_agreement=PASS
current_reviewer_process_independence=NOT_CONFIRMED
independence_gap_reason=GPT_REVIEW_OCCURRED_AFTER_EXPOSURE_TO_CODEX_RESULTS
effective_review_input_crossfeed=TRUE_OR_NOT_EXCLUDABLE
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
```

Hash-separated artifacts do not establish process-independent review. The current chains remain admissible only as content cross-check evidence; consolidation v2 does not create qualification authority.

## 7. Abstract-only policy

```text
first_pilot_abstract_bound_admission_enabled=false
ABSTRACT_ONLY=SOURCE_PENDING_C
ABSTRACT_BOUND_SOURCE_lifecycle_enabled=false
DUAL_MACHINE_VERIFIED_ABSTRACT_BOUND_enabled=false
```

`C1A_CAND_0003` and `C1A_CAND_0009` remain pending. The first pilot creates no abstract-bound admission, snapshot, seal, excerpt seal, or downstream evidence lifecycle. Any future abstract-bound admission proposal requires a separate protocol amendment and explicit authorization.

## 8. CAND_0006 planning-only status

```text
C1A_CAND_0006=ELIGIBLE_FOR_FUTURE_BLIND_REVIEW_PLANNING_ONLY
CAND_0006_future_planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY
CAND_0006_current_admission_status=SOURCE_PENDING_C
CAND_0006_current_qualification_status=NOT_QUALIFIED
CAND_0006_current_sealability=false
```

This planning marker changes no source state. It only permits a future, separately instructed planning stage to consider how a blind machine re-review could be performed. It does not authorize that planning stage now, commission a reviewer, or imply likely qualification.

## 9. Evidence-role and final-core ceilings

The first-pilot ceilings are frozen:

```text
future_full_text_dual_machine_qualification_evidence_role_ceiling=background_only
first_pilot_final_core_eligible_allowed=false
```

The `background_only` ceiling applies even if a future, genuinely blind full-text dual-machine chain later satisfies a separately effective qualification protocol. It does not retroactively assign `background_only` now. All five sources are prohibited from obtaining `final_core_eligible` under this pilot decision.

Machine PASS, content agreement, source tier, official license, project-lead authorization, or future qualification cannot override these ceilings.

## 10. Separate-stage authorization contract

The following are mutually separate stages and mutation surfaces:

| Stage | Required separate instruction | Required separate artifact | Required independent review | Automatic continuation |
|---|---|---|---|---|
| C0 amendment drafting | yes | yes | yes | prohibited |
| blind review | yes | yes | yes | prohibited |
| qualification | yes | yes | yes | prohibited |
| admission | yes | yes | yes | prohibited |
| sealing | yes | yes | yes | prohibited |

Completion or review acceptance of any stage does not authorize the next. Blind-review planning is also separate from blind-review execution. Qualification is not admission; admission is not sealing; source sealing is not excerpt sealing or downstream KB eligibility.

## 11. Human-verification disclaimer

```text
does_not_attest_personal_source_review=true
human_original_source_verification=false
human_verification_complete=false
human_worksheet_fields_completed_by_this_artifact=0
```

The project lead authorizes a protocol-path scope only. The decision does not state that the user opened, read, compared, or verified any exact official source, excerpt, locator, context, license, correction, or scope field.

All 90 human worksheet fields remain unchanged and `USER_TO_COMPLETE`. `USER_SELF_PROJECT_LEAD` must not be reinterpreted as a researcher verifier or copied into any human verification field.

## 12. Current authoritative state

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
```

The historical human admission transition remains `HASH_VALID` but `INVALID_NOT_EFFECTIVE`. This decision-freeze does not rehabilitate or reuse its admitted state, human-verifier attribution, verification time, rights, or evidence-role fields.

## 13. Explicitly unauthorized actions

This decision-freeze does not authorize or create:

- C0 amendment drafting or implementation;
- source, webpage, PDF, body, index, or metadata access;
- blind-review planning, reviewer commissioning, or blind-review execution;
- qualification assessment or event;
- admission, withdrawal, seal, excerpt seal, or snapshot;
- human worksheet completion or any human verifier/time;
- registry, triple, path, question, KB, code, data, or historical-file mutation;
- API, model, retrieval, generation, runner, validator, manual scoring, or experiment execution.

No `.env`, API key, base URL, token, secret, or private browser state is read. No current chain may be called process-independent, and no abstract-only or pending source may be admitted.

## 14. Next-stage authorization ceiling

This decision-freeze authorizes only later consideration of the following next-stage class after a new explicit instruction:

```text
next_stage_ceiling=C0_dual_machine_protocol_amendment_drafting_plan_only
next_stage_currently_authorized_for_execution=false
amendment_drafting_implementation_authorized=false
blind_review_planning_authorized=false
```

The ceiling does not itself open or dispatch that stage. A future instruction must define its exact stage name, inputs, output path, mutation surface, stop point, and readiness.

## 15. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_pilot_project_lead_decision_freeze_v1.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none
- Amendment plan/correction, consolidation v2, C0/C1 contracts, pending manifest, invalidation record, worksheet/correction, registry, triples, paths, questions, KB, code, and historical artifacts changed: none

No source was accessed and no API, model, runner, validator, experiment, manual scoring, blind review, qualification, admission, or sealing operation was run.

## 16. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=ac6386e898d06d99487f50093905db63e5cbe921b64871e2ac72112ec1a84746`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 17. Readiness

```text
decision_freeze_complete=true
protocol_amendment_implemented=false
blind_review_created=false
qualification_created=false
admission_created=false
sealing_created=false
```

`ready_for_independent_LightRAG_stage_C0_dual_machine_source_verification_pilot_project_lead_decision_freeze_v1_review_only`
