# LightRAG Stage C0 bounded dual-machine amendment plan v1 current-chain independence correction

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C0_dual_machine_source_verification_substitution_bounded_protocol_amendment_plan_v1_current_chain_independence_correction_only` |
| artifact type | correction overlay for current-chain process-independence interpretation and first-pilot abstract-only policy |
| corrected artifact | `min_exec_v1_stage_C0_dual_machine_source_verification_substitution_bounded_protocol_amendment_plan_v1` |
| source re-access | none |
| verification re-execution | none |
| protocol implementation | none |
| historical-file mutation | prohibited; amendment plan v1 remains immutable |
| hard stop | Stop after this correction and its identities. No new review chain, qualification, admission, withdrawal, seal, snapshot, protocol amendment, worksheet completion, registry/KB mutation, scoring, experiment, or downstream execution. |

This overlay corrects only the planning interpretation of the current Codex/GPT chains and freezes the first pilot's abstract-only treatment. It does not change the source-content findings in either chain or consolidation v2.

## 2. Frozen input and hash gate

The unique correction output path was absent at entry and immediately before first write. All required frozen inputs existed. Raw and normalized-self identities were recomputed read-only and matched.

| Frozen input | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|
| amendment plan v1 | `fb396e003d56d8273074b8f9d45655145f0e05a49f5de2f6565401fdbed12bfe` | `16fb56a6b2e7a7af56e1c086d9c3c2736a77e13a1fae8b6d30b3ff4182eb6cf0` | MATCH |
| Codex verification batch v1 | `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | `8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46` | MATCH |
| Codex timezone correction | `ed0046fe708880875e48d2f0a39bae9d78adef7a1b1b5e9cde1b9f41fb7b43b4` | `343dd99d44a90498fdf0bd5ff43e4728c51c8b19e4be3d55815b391d44b70bbe` | MATCH |
| GPT baseline v1 | `bbd44a3bcad32528f83d8c9710539490956230e21e14231f6f2db5dc8f90279a` | `cc0cf6d63a01dd5b67b24120b550af73548470b2219b9469626ce1833095183b` | MATCH |
| GPT review-time correction | `9aa80f23309ae07d76cb8db3120b6b7f98913c7a61c956d23d4b0a1e02228a61` | `01fd2aef169287eb3eb32d1f0f251b6e220cdc9bc670368c5dd488e05ffb71c4` | MATCH |
| dual-machine consolidation v2 | `e595d70617e933856683a581220d6f58e01ae39a0000d1aedc395e6e244d6c10` | `447c1d6b6e24113dee1fb2c0d054f9e696515ac1552a0ec58b9a4d9186d00922` | MATCH |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
| C0 protocol correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| C0 protocol correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
| admission invalidation/gap record | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | MATCH |

No gate failed.

## 3. Independent-review finding

The correction basis supplied for this stage distinguishes artifact integrity/content agreement from reviewer-process independence:

```text
current_codex_gpt_chain_hash_integrity=PASS
current_codex_gpt_content_agreement=PASS
current_reviewer_process_independence=NOT_CONFIRMED
independence_gap_reason=GPT_REVIEW_OCCURRED_AFTER_EXPOSURE_TO_CODEX_RESULTS
effective_review_input_crossfeed=TRUE_OR_NOT_EXCLUDABLE
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
```

The current chains remain useful as content cross-check evidence. They do not satisfy amendment plan v1's proposed `review_input_crossfeed=false` gate and cannot be described as blind, process-independent, double-blind, or independent in the qualification sense.

## 4. Current-chain independence correction

Effective interpretation of amendment plan v1 is corrected as follows:

1. Separate files, reviewer IDs, raw hashes, normalized-self hashes, sessions, and correction overlays establish artifact-level separateness and audit integrity; they do not establish independent review processes.
2. Agreement on source identity, access depth, excerpt, locator, scope, boundaries, rights recommendations, and evidence-role recommendations establishes content agreement only.
3. Because the GPT review occurred after exposure to Codex results, substantive result crossfeed is true or cannot be excluded. The current reviewer-process independence state is therefore `NOT_CONFIRMED`.
4. Consolidation v2 remains a valid hash-gated comparison of its inputs, but its agreement cannot be promoted into a `DUAL_MACHINE_VERIFICATION_QUALIFICATION_EVENT`.
5. No current candidate may be marked `DUAL_MACHINE_VERIFIED_FULL_TEXT` or `DUAL_MACHINE_VERIFIED_ABSTRACT_BOUND` from these chains.
6. The proposed alternative protocol path remains design-only and ineffective. A new blind review chain is required before any qualification assessment can be recreated.

Where amendment plan v1 could be read as treating the two current chains as satisfying reviewer-process independence, this overlay controls. Plan v1 bytes remain unchanged.

## 5. Unchanged content findings

Consolidation v2's source-content results and counts remain unchanged:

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

The existing boundaries remain:

- `CAND_0001`: Results §3.3/Figure 3 direct context is not closed.
- `CAND_0003`: abstract-only, exactly `Carassius gibelio var. CAS Ⅴ`, with system/circulation `UNKNOWN`.
- `CAND_0004`: `PARTIAL`; direct corrigendum item-51/body context is not closed; no residual-feed, turbidity, or filtration-mechanism support.
- `CAND_0006`: full-text content agreement remains `mixed_compound`; no feeding-behavior or pathogen-challenge support; immune-gene expression remains biomarker/transient activation only.
- `CAND_0009`: abstract-only and bounded to the frozen northern-subspecies experiment; `0.21% day−1` is not a threshold or action.

Rights recommendations remain `all_five=permitted_for_internal_research` with their existing CC BY/CC BY-NC-ND, attribution, internal noncommercial, minimum-unaltered-excerpt, and no-expanded-distribution boundaries. Evidence-role recommendations remain `CAND_0004=partial_conflict_stress_only` and `other_four=PENDING_HUMAN_DECISION`. None is an effective assignment.

## 6. Five-candidate corrected planning matrix

| Candidate | Unchanged content finding | Corrected planning mapping | Qualification/admission effect |
|---|---|---|---|
| `C1A_CAND_0001` | `MACHINE_PENDING` | `CAND_0001=SOURCE_PENDING_C` | none; direct Results context remains blocking |
| `C1A_CAND_0003` | `MACHINE_PASS_ABSTRACT_ONLY` | `CAND_0003=SOURCE_PENDING_C` | none; first-pilot abstract admission disabled |
| `C1A_CAND_0004` | `MACHINE_PENDING`, `PARTIAL` | `CAND_0004=SOURCE_PENDING_C` | none; direct corrigendum context remains blocking; never final-core on current record |
| `C1A_CAND_0006` | `MACHINE_PASS_FULL_TEXT` | `CAND_0006=FULL_TEXT_CONTENT_GATE_CANDIDATE_REQUIRES_NEW_BLIND_REVIEW_CHAIN` | not qualified; no admission; new blind review chain required |
| `C1A_CAND_0009` | `MACHINE_PASS_ABSTRACT_ONLY` | `CAND_0009=SOURCE_PENDING_C` | none; first-pilot abstract admission disabled |

`C1A_CAND_0006` is only a content-gate candidate for possible future reassessment. This overlay does not declare it qualified, verified under the proposed authority, admitted, or sealable.

## 7. Abstract-only pilot decision

The first pilot policy is frozen fail-closed:

```text
first_pilot_abstract_bound_admission_enabled=false
ABSTRACT_ONLY=SOURCE_PENDING_C
```

Consequences:

- `C1A_CAND_0003` and `C1A_CAND_0009` remain `SOURCE_PENDING_C`.
- The first pilot will not create `ABSTRACT_BOUND_SOURCE`, `DUAL_MACHINE_VERIFIED_ABSTRACT_BOUND`, abstract-bound admission events, abstract-bound source snapshots, seals, excerpt seals, or downstream lifecycle states.
- Abstract-only machine PASS remains useful content cross-check evidence but supplies no admission authority.
- Full-text-only fields remain `UNKNOWN`; no abstract evidence is upgraded to full text.
- Any future abstract-bound admission proposal requires a separate versioned protocol amendment, explicit user authorization, and independent review. It cannot be activated by interpreting plan v1 broadly.

## 8. Future blind-review requirement

A future reviewer chain may be considered process-independent only under a separately authorized stage that freezes and audits all of the following before source review begins:

1. The new reviewer must not read the Codex batch, GPT baseline, either correction overlay's substantive findings, consolidation v1/v2, this correction's candidate outcomes, or any conclusion summary before freezing its own result artifact.
2. Allowed pre-review inputs are limited to the frozen protocol/amendments, exact candidate identity and source-version bindings, official-source URLs, and a neutral verification-field template with no prior answers.
3. A pre-review input manifest must enumerate every allowed file/field and every excluded artifact ID/hash. The review environment should enforce or audibly attest to the exclusion.
4. The new reviewer must create a separate immutable artifact with exact reviewer ID, allowed-input manifest ID/hash, source bindings, access depth, field-level findings, unresolved fields, correction/retraction/EOC check, raw SHA, and normalized-self SHA.
5. The artifact must record:

```text
review_input_crossfeed=false
prior_machine_results_visible_before_freeze=false
forbidden_artifact_access=NOT_OBSERVED_UNDER_RECORDED_CONTROLS
```

6. These values require concrete execution controls and audit evidence; a bare self-assertion is insufficient. If crossfeed cannot be excluded, independence remains `NOT_CONFIRMED`.
7. The new chain and its correction overlays must pass independent read-only review before any new qualification consolidation is created.
8. A later consolidation must bind the original eligible chain and the genuinely blind new chain, reapply every full-text/field-level gate, and remain separate from qualification and admission events.

This stage does not commission, execute, or simulate that review.

## 9. Authoritative state unchanged

```text
human_verification_complete=false
ready_for_admission_under_current_C0_contract=false
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
first_pilot_abstract_bound_admission_enabled=false

current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

All 90 human worksheet fields remain unchanged and `USER_TO_COMPLETE`. The historical human admission transition remains `HASH_VALID` but `INVALID_NOT_EFFECTIVE`; this correction does not rehabilitate any of its attempted fields.

## 10. Prohibited actions

This overlay does not authorize or create a C0 amendment, blind review, source access, source verification, dual-machine qualification, human verification, human verifier/time, worksheet completion, admission, withdrawal, source/excerpt seal, snapshot, registry row, triple, path, question, KB entry, code change, score, experiment, or final eligibility.

No webpage, PDF, source body, official index, metadata endpoint, attachment, supplement, or cache was accessed. No API, model, retrieval, generation, runner, validator, manual scoring, or experiment was run. No `.env`, API key, base URL, token, or secret was read.

The current two chains must not be called process-independent. No abstract-only or pending source may be admitted.

## 11. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_substitution_bounded_protocol_amendment_plan_v1_current_chain_independence_correction.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none
- Amendment plan v1, C0 protocol/corrections, machine-review chains, consolidation v2, invalidation record, worksheet, registry, triples, paths, questions, KB, code, and historical artifacts changed: none

## 12. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=dfe49a6470b4eb3c58eee5b99866664943052112ca9e3fb1f97823a0a1615090`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 13. Readiness

`ready_for_independent_LightRAG_stage_C0_dual_machine_protocol_amendment_plan_v1_current_chain_independence_correction_review_only`
