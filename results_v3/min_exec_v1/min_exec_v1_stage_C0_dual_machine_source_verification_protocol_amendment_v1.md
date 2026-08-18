# LightRAG C0 Dual-Machine Source-Verification Protocol Amendment v1

## 1. Authority and exact scope

### 1.1 Amendment identity and authority

```text
stage=LightRAG_stage_C0_dual_machine_source_verification_protocol_amendment_v1_only
formal_amendment_id=C0_DUAL_MACHINE_SOURCE_VERIFICATION_AMENDMENT@v1
formal_schema_version=C0_DMSV_AMENDMENT_SCHEMA_v1
canonicalization_profile=C0_DMSV_CANON_v1
artifact_type=FORMAL_VERSIONED_PROTOCOL_AMENDMENT
formal_effect=PROTOCOL_RULES_ONLY
amendment_created=true
amendment_review_status=PENDING_INDEPENDENT_REVIEW
amendment_operationally_implemented=false
automatic_continuation=false
```

Project-lead authorization provenance:

```text
authorization_type=PROJECT_LEAD_PROTOCOL_AMENDMENT_ARTIFACT_AUTHORIZATION
authorizer_id=USER_SELF_PROJECT_LEAD
authorization_source=current_conversation_explicit_user_instruction
authorization_date=2026-07-23
authorization_time=UNKNOWN_NOT_RECORDED
authorization_timezone=Asia/Shanghai
does_not_attest_personal_source_review=true
human_original_source_verification=false
```

This amendment formally defines a bounded `DUAL_MACHINE_CONSTRAINED` verification-authority path alongside the unchanged human path. It does not itself implement that path. Until this artifact passes a separately recorded independent semantic and hash review, it has no operational execution authority. Review acceptance would still authorize no downstream action.

### 1.2 Frozen input and hash gate

The unique output path was absent before creation. Every required file was read only and independently rehashed. Raw values cover stored bytes; normalized-self values reproduce each artifact's standalone self-identity rule.

| Frozen input | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|
| Drafting plan v1 | `86b78a83574721f61600dc06f1e23a35f4bd8c5c2ca764573739e2a0678c6c89` | `c63977cdd3e5915988c9641da7eb061c6e699fa8aadcd636c91ff7bc044a5478` | PASS |
| Verification-depth correction v2 | `0c92d3afdbad764c6521bad9156c0ec90926a9abe401dcf3829cdac46269e96a` | `06a7ebc72ad3df7262c57f91856201c2f0a78f0bd334593124599be9596338d1` | PASS |
| v1-integrity provenance correction | `3fa2cc3f54e498073f137a00816e1a59361f78aff4661fc9256e8ddfc00f9c0b` | `f766222d733d25921adfaa79c46760d24b6d4b45590e8da8fdd43071185bb39b` | PASS |
| Project-lead decision-freeze v1 | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | `ac6386e898d06d99487f50093905db63e5cbe921b64871e2ac72112ec1a84746` | PASS |
| Bounded amendment plan v1 | `fb396e003d56d8273074b8f9d45655145f0e05a49f5de2f6565401fdbed12bfe` | `16fb56a6b2e7a7af56e1c086d9c3c2736a77e13a1fae8b6d30b3ff4182eb6cf0` | PASS |
| Current-chain independence correction | `7241b9e187af19432ca867d13b31e835528bf79a935b525ba15d4877aac2f36c` | `dfe49a6470b4eb3c58eee5b99866664943052112ca9e3fb1f97823a0a1615090` | PASS |
| Dual-machine consolidation v2 | `e595d70617e933856683a581220d6f58e01ae39a0000d1aedc395e6e244d6c10` | `447c1d6b6e24113dee1fb2c0d054f9e696515ac1552a0ec58b9a4d9186d00922` | PASS |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | PASS |
| C0 correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | PASS |
| C0 correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | PASS |
| C1 plan v1 | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | `fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d` | PASS |
| C1 plan correction v2 | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | `a16c891debbca6d1240acd87d50eb133f8ded87d88c38730ce4f7b93432aece9` | PASS |
| C1-A manifest | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | `eb4122042cd52c0a243a4136ed3507b5dc2e395f8645e94ce03c6d7ea8e58f91` | PASS |
| C1-B v1 | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | `7149700514f1ea384ac81d8bc78177c0618c826dcdd465c8d617fcda3236904d` | PASS |
| C1-B correction v2 | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | `aeb079be09eb6062ebb11321c0cbbe9024fd0fa7db694427f0f2737254150cce` | PASS |
| C1-C pending manifest | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | `19c2e20c5336c0a96e9722158d87d422c28e3a0011d465d4918934c144b57ea2` | PASS |
| Admission invalidation record | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | PASS |
| Human worksheet v1 | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | `295ce5ae06364755912120173f4256a1dc44fefa5c7648fb2b969df132b379a5` | PASS |
| Worksheet field-count correction | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | `fe64979e99a90e17adce8035f1a30ecc62119a5fb9333ee0a9111d63f0c50dd8` | PASS |
| Codex verification batch v1 | `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | `8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46` | PASS |
| Codex timezone correction | `ed0046fe708880875e48d2f0a39bae9d78adef7a1b1b5e9cde1b9f41fb7b43b4` | `343dd99d44a90498fdf0bd5ff43e4728c51c8b19e4be3d55815b391d44b70bbe` | PASS |
| GPT baseline v1 | `bbd44a3bcad32528f83d8c9710539490956230e21e14231f6f2db5dc8f90279a` | `cc0cf6d63a01dd5b67b24120b550af73548470b2219b9469626ce1833095183b` | PASS |
| GPT review-time correction | `9aa80f23309ae07d76cb8db3120b6b7f98913c7a61c956d23d4b0a1e02228a61` | `01fd2aef169287eb3eb32d1f0f251b6e220cdc9bc670368c5dd488e05ffb71c4` | PASS |

```text
frozen_input_hash_gate=PASS
output_path_preexisting=false
failed_stop_triggered=false
```

### 1.3 Exact bounded scope

```text
pilot_scope_id=C0_DMSV_PILOT_C1A_EXACT5@v1
pilot_scope_binding=EXACT_CURRENT_FROZEN_CANDIDATE_SOURCE_VERSION_IDENTITIES
scope_candidates=C1A_CAND_0001,C1A_CAND_0003,C1A_CAND_0004,C1A_CAND_0006,C1A_CAND_0009
identity_substitution_allowed=false
version_substitution_allowed=false
other_batch_inheritance=false
historical_source_reclassification=false
```

Only `C1A_CAND_0006` may become the subject of a later, separately authorized blind-review planning artifact. This amendment authorizes no such plan or execution.

## 2. Superseded-clause and precedence matrix

This amendment supplements the effective C0 chain. It does not revive text already superseded by C0 correction v2. If an unlisted clause conflicts with this bounded amendment, the stricter no-execution, fail-closed, human-preservation, exact-scope, or background-only rule controls for this pilot. All unlisted non-conflicting clauses remain unchanged.

| Effective contract location | Action | Amendment rule | Human-path effect |
|---|---|---|---|
| C0 v1 §0 | SUPPLEMENT | Define `DUAL_MACHINE_CONSTRAINED` as non-human and pilot-bounded | none |
| C0 v1 §2.1 | SUPPLEMENT | Add verification authority as orthogonal to source status and evidence role | none |
| C0 v1 §2.3 | SUPPLEMENT | Correction v2 §4 continues to control sequencing; add dual qualification as a possible alternative witness only after separate authorization | human transition duties unchanged |
| C0 v1 §2.4 | SUPPLEMENT | Add authority, exact reviewer depths, chain, unresolved-field, qualification, and scope-class fields | no field removed |
| C0 v1 §2.5 | SUPPLEMENT | Impose `background_only` ceiling and `final_eligible=false` for the exact pilot under dual authority | human rules outside pilot unchanged |
| C0 v1 §6.1 | SUPPLEMENT | Add authority-specific actor fields; machine identities never populate human fields | human common fields retained |
| C0 v1 §6.2 | SUPPLEMENT | Qualification is a binding witness, not a DAG parent or source state | entity/status rules unchanged |
| C0 v1 §7 | SUPPLEMENT | Preserve human verification and add the bounded parallel machine path | no human-duty replacement |
| C0 v1 §9 | SUPPLEMENT | Add manifest, blind-review, qualification-comparison, and qualification-event audit surfaces | existing batch template retained |
| C0 correction v2 §§3.2–3.7 | NO_CHANGE | Qualification references use `binding_reference_ids`; frozen DAG remains unchanged | none |
| C0 correction v2 §4.2 | SUPPLEMENT | Human verified-excerpt witness remains; dual path requires two machine witnesses and a valid qualification event | human witness unchanged |
| C0 correction v2 §4.3 | SUPPLEMENT | A later admission checklist selects exactly one authority path | all human requirements apply on human path |
| C0 correction v2 §4.4 | SUPPLEMENT | Blind review and qualification precede any separately authorized transition | A/B/C ordering retained |
| C0 correction v2 §6 | SUPPLEMENT | Add deterministic operational mapping from exact official-license witnesses | human rights assignment unchanged |
| C0 correction v2 §7 | SUPPLEMENT | Invalid qualification may trigger quarantine or withdrawal review | propagation rules retained |
| C0 correction v2 §8 | SUPPLEMENT | Bind project-lead decision-freeze and separate authorization at every later stage | approval gates retained |
| C0 correction v3 §§3–7 | NO_CHANGE | Auxiliary manifest/RDIM topology and lifecycle remain unchanged | none |
| C1 plan v1 and correction v2 | NO_CHANGE | Any implementation conflict requires a separate future C1 amendment | no C1 mutation |

No clause is semantically superseded by deletion. This amendment is additive and stricter within its exact pilot scope.

## 3. Definitions, closed enums, and required fields

### 3.1 Closed enums

```text
verification_authority=
HUMAN_ORIGINAL_SOURCE
|DUAL_MACHINE_CONSTRAINED
|NONE_PENDING

verification_depth=
FULL_TEXT_HTML
|FULL_TEXT_PDF_OFFICIAL
|ABSTRACT_ONLY
|METADATA_ONLY
|INDEXED_TEXT_NOT_DIRECT
|NO_READABLE_CONTENT

qualification_depth_class=
FULL_TEXT_DIRECT_BOTH
|NONQUALIFYING

reviewer_process_independence=
CONFIRMED_BY_CONTROLS
|NOT_CONFIRMED
|FAILED

review_input_crossfeed=
false
|true
|UNKNOWN

dual_machine_qualification_status=
NOT_EVALUATED
|PENDING
|DUAL_MACHINE_VERIFIED_FULL_TEXT
|FAILED
|INVALIDATED

admission_scope_class=
FULL_TEXT_BACKGROUND_ONLY
|PENDING_NO_ADMISSION

rights_witness_status=
EXACT_OFFICIAL_MATCH
|CONFLICT
|UNKNOWN

rights_operational_status=
permitted_for_internal_research
|citation_only
|restricted
|UNKNOWN
|rejected
```

The pilot does not define or permit `DUAL_MACHINE_VERIFIED_ABSTRACT_BOUND` or `ABSTRACT_BOUND_SOURCE`.

### 3.2 Required fields

```text
verification_authority
anchor_verification_depth
blind_verification_depth
qualification_depth_class
machine_review_chain_ids
qualification_pair_chain_ids
qualification_consolidation_id
qualification_event_id
dual_machine_qualification_status
reviewer_process_independence
review_input_crossfeed
pre_review_input_manifest_id
pre_review_environment_attestation_id
unresolved_fields
unresolved_fields_set_sha256
admission_scope_class
human_original_source_verified
protocol_path_authorization_event_id
verification_rule_id
rights_witness_status
rights_operational_status
rights_policy_rule_id
rights_legal_conclusion
evidence_role_rule_id
invalid_history_denylist_id
```

Empty strings and inferred defaults are prohibited. Missing but permitted values use controlled `UNKNOWN`; inapplicable values use `NOT_APPLICABLE` plus an exact reason code. `verification_authority`, reviewer depths, qualification class, qualification status, and admission scope class may never be inferred from prose.

## 4. Human-path preservation

```text
human_path_status=UNCHANGED
human_verification_authority=HUMAN_ORIGINAL_SOURCE
human_fields_repurposed_for_machine_path=false
dual_machine_is_human_verification=false
```

1. Existing `researcher_verified_against_source`, `researcher_verifier_id`, `human_verification_at`, researcher admission checklist, custodian, and seal rules remain fully effective for the human path.
2. A transition selects exactly one verification authority. Human and machine witnesses cannot be merged into a synthetic pass.
3. On a dual-machine record, human fields may be `NOT_APPLICABLE` only with `not_applicable_reason_code=DUAL_MACHINE_AUTHORITY_PATH`. No machine ID or `USER_SELF_PROJECT_LEAD` may populate them.
4. `USER_SELF_PROJECT_LEAD` authorizes protocol scope only. It is not a verifier, reviewer, admission operator, custodian, or evidence witness identity.
5. A later genuine human verification creates a new immutable authority-specific record/version and never overwrites a dual record.
6. Machine review must never be labeled manual, researcher, expert, adjudicated, or human verification.

## 5. Dual-machine reviewer-independence contract

### 5.1 Current-chain status and permitted future pair

```text
current_codex_gpt_chain_hash_integrity=PASS
current_codex_gpt_content_agreement=PASS
current_reviewer_process_independence=NOT_CONFIRMED
effective_review_input_crossfeed=TRUE_OR_NOT_EXCLUDABLE
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false

qualification_anchor_chain=CODEX_BATCH_V1_PLUS_TIMEZONE_CORRECTION
qualification_new_chain=FUTURE_CAND_0006_BLIND_REVIEW_CHAIN
existing_GPT_chain_role=CONTENT_CROSSCHECK_ONLY_NOT_IN_QUALIFICATION_PAIR
consolidation_v2_role=HISTORICAL_CONTENT_COMPARISON_NOT_QUALIFICATION
```

Hash separateness and content agreement do not prove process independence. The current Codex/GPT pair cannot qualify any source.

### 5.2 Controls-derived independence

`review_input_crossfeed=false` is derived only when every control passes:

```text
review_input_crossfeed=false
IFF
isolated_context=true
AND inherited_history=false
AND allowed_input_set_exact_match=true
AND excluded_artifact_access_count=0
AND access_log_completeness=complete
AND review_frozen_before_comparison=true
AND control_review=PASS
```

Required controls:

1. A new isolated task/workspace has no inherited conversation, project filesystem, connector history, browser state, cache, or memory containing prior results.
2. Only a candidate-specific signed allowlist is provisioned.
3. External access is limited to the exact official-source URLs in that allowlist.
4. A hash-bound denylist covers prior findings, consolidations, result summaries, recommendations, and outcome-bearing derivatives.
5. An environment attestation records workspace identity, allowed/excluded set hashes, connector/tool policy, inherited-history status, auditable date/time fields, and log completeness.
6. Immutable access logs record every local resource open and URL navigation.
7. The blind result is frozen before any comparison with the anchor.
8. A separate review checks the manifest, environment attestation, logs, reviewer artifact, and hashes.

If any control is false or `UNKNOWN`, independence is `NOT_CONFIRMED`; if excluded content is accessed, independence is `FAILED`. No qualification comparison may start.

## 6. Allowed-input and excluded-input manifest

Every future blind review requires a candidate-specific `PRE_REVIEW_INPUT_MANIFEST` created and independently reviewed in a separately authorized stage.

Allowed before blind-result freeze:

- a field-projected normative view of the effective C0 rules and this amendment, containing no outcome-bearing history;
- exact `C1A_CAND_0006` candidate/source/version identity;
- exact official-source URLs;
- a neutral verification template containing names, enums, and instructions but no expected values, excerpts, locators, outcomes, scope conclusions, or recommendations;
- minimum tool/security instructions for official-source access.

Excluded before freeze:

- Codex findings and timezone-corrected result content;
- GPT baseline findings and review-time-corrected result content;
- consolidation v1 or v2;
- C1-B excerpts, results, and corrections that reveal expected answers;
- candidate-result summaries, previous PASS/PENDING labels, locators, scope findings, rights or role recommendations, and reasoning;
- project-lead decision rationales beyond bare scope authorization;
- chat history, notes, screenshots, caches, memory, or derivative summaries containing those outcomes.

Required manifest fields:

```text
pre_review_input_manifest_id
candidate_id_and_version
source_identity_sha256
allowed_local_artifacts=[id,version,raw_sha256,field_projection]
allowed_official_urls=[sorted exact URLs]
neutral_template_id_and_hash
excluded_artifacts=[id,version,raw_sha256,reason_code]
excluded_content_classes=[controlled enums]
workspace_policy_id
created_by
created_at
canonical_sha256
independent_review_status
```

The manifest's reason codes must not disclose excluded results. Full outcome-bearing artifacts cannot be included merely because they also contain normative rules.

## 7. Access-depth taxonomy

Reviewer-level access depth is recorded exactly:

```text
anchor_verification_depth=<one exact verification_depth closed-enum value>
blind_verification_depth=<one exact verification_depth closed-enum value>
```

Pair-level depth is derived separately:

```text
IF anchor_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
AND blind_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
THEN qualification_depth_class=FULL_TEXT_DIRECT_BOTH
ELSE qualification_depth_class=NONQUALIFYING
```

`FULL_TEXT_HTML` and `FULL_TEXT_PDF_OFFICIAL` are the only qualifying reviewer depths. `ABSTRACT_ONLY`, `METADATA_ONLY`, `INDEXED_TEXT_NOT_DIRECT`, and `NO_READABLE_CONTENT` are nonqualifying.

The following are prohibited because they are not reviewer-level enum members:

```text
verification_depth=FULL_TEXT_DIRECT_BOTH
verification_depth=FULL_TEXT_DIRECT
```

No HTML/PDF averaging, aliasing, inferred-context upgrade, or pair-to-reviewer rewriting is permitted.

First-pilot abstract policy:

```text
first_pilot_abstract_bound_admission_enabled=false
ABSTRACT_ONLY=SOURCE_PENDING_C
DUAL_MACHINE_VERIFIED_ABSTRACT_BOUND=PROHIBITED_IN_PILOT
ABSTRACT_BOUND_SOURCE=PROHIBITED_IN_PILOT
```

Any future abstract-bound lifecycle requires a new protocol amendment.

## 8. Full-text qualification gates

`DUAL_MACHINE_VERIFIED_FULL_TEXT` may be recorded only for the same exact candidate/source/version when every gate passes:

```text
anchor_chain_hash_gate=PASS
blind_chain_hash_gate=PASS
pairwise_process_independence=CONFIRMED_BY_CONTROLS
review_input_crossfeed=false
exact_official_source=PASS_BOTH
anchor_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
blind_verification_depth in {FULL_TEXT_HTML,FULL_TEXT_PDF_OFFICIAL}
qualification_depth_class=FULL_TEXT_DIRECT_BOTH
metadata_match=PASS_BOTH
version_match=PASS_BOTH
license_witness_match=PASS_BOTH
excerpt_match=PASS_BOTH
locator_match=PASS_BOTH
surrounding_context_match=PASS_BOTH
species_or_strain_match=PASS_BOTH
system_scope_match=PASS_BOTH
temperature_weight_duration_treatment_match=PASS_BOTH
correction_retraction_EOC_check=COMPLETE_BOTH
material_disagreement=false
unresolved_blocking_fields=[]
qualification_consolidation_hash_gate=PASS
invalid_history_denylist_gate=PASS
human_original_source_verified=false
```

Both reviewer chains must make field-level determinations independently before comparison. `PASS + PENDING`, any material disagreement, any blocking `UNKNOWN`, missing direct context, incomplete correction/retraction/EOC review, hash failure, or independence-control defect yields:

```text
dual_machine_qualification_status=PENDING
admission_scope_class=PENDING_NO_ADMISSION
source_status=SOURCE_PENDING_C
```

No majority vote, confidence averaging, partial qualification, or carry-forward from current content agreement is allowed. Qualification remains separate from source state.

## 9. Deterministic rights policy

Machine reviewers record official-source license facts, not legal conclusions:

```text
rights_determination_method=DETERMINISTIC_POLICY_FROM_OFFICIAL_LICENSE_WITNESS
rights_legal_conclusion=false
not_legal_advice=true
```

Each chain must independently record the exact license identifier, version, URL, official surface, and applicability to the exact source version.

| Exact official witness | Operational mapping | Mandatory boundaries |
|---|---|---|
| `CC_BY_4.0` | `permitted_for_internal_research` | attribution, exact license link, minimal necessary excerpt, source/license preservation; no inferred redistribution right |
| `CC_BY_NC_ND_4.0` | `permitted_for_internal_research` | internal noncommercial use, attribution, minimal unaltered quotation, no derivative redistribution or expanded dissemination |
| Custom, conflicting, version-misaligned, absent, or unrecognized | `UNKNOWN` | fail closed; no qualification or admission |

The deterministic mapper accepts only exact enum matches and cannot interpret law, resolve ambiguity, or expand permissions. `citation_only`, `restricted`, `UNKNOWN`, and `rejected` retain the restrictions defined by C0 correction v2 §6. A nonstandard or disputed rights question requires separately authorized qualified human/legal review.

## 10. Deterministic evidence-role policy

```text
future_full_text_evidence_role_ceiling=background_only
first_pilot_final_core_eligible_allowed=false
```

The only dual-path role derivation permitted in this pilot is:

```text
IF dual_machine_qualification_status=DUAL_MACHINE_VERIFIED_FULL_TEXT
AND admission_scope_class=FULL_TEXT_BACKGROUND_ONLY
AND rights_operational_status=permitted_for_internal_research
THEN evidence_role=background_only
AND final_eligible=false
ELSE no dual-path evidence-role assignment
```

Machine free-form recommendations do not participate in this derivation. `SUPPORTED`, source tier, license permission, project-lead authorization, full-text access, or machine agreement cannot raise the role. `PARTIAL` remains at most `partial_conflict_stress_only`; no current partial source is eligible for qualification or admission. A final-core path requires a separate protocol amendment.

## 11. Qualification event schema

Qualification requires four distinct immutable artifacts, each separately authorized and independently reviewed:

| Surface | ID pattern | Purpose | Source-state mutation |
|---|---|---|---|
| Pre-review manifest | `DMSV_PRIM_C1A_CAND_0006@v1` | Freeze blind-review inputs and exclusions | none |
| Blind reviewer artifact | `DMSV_REVIEW_C1A_CAND_0006_<reviewer>@v1` | Freeze independent findings | none |
| Qualification comparison | `DMSV_QC_C1A_CAND_0006@v1` | Compare anchor and blind chains | none |
| Qualification event | `DMSV_QE_C1A_CAND_0006@v1` | Record rule trace and gate result | none |

Required qualification-event fields:

```text
event_id
event_type=DUAL_MACHINE_QUALIFICATION
schema_version
event_version
candidate_id_and_version
source_id_and_version
source_identity_sha256
verification_authority=DUAL_MACHINE_CONSTRAINED
anchor_chain_id_and_hash
blind_chain_id_and_hash
pre_review_input_manifest_id_and_hash
environment_attestation_id_and_hash
access_log_id_and_hash
qualification_comparison_id_and_hash
anchor_verification_depth
blind_verification_depth
qualification_depth_class
field_gate_results
unresolved_fields
unresolved_fields_set_sha256
reviewer_process_independence
review_input_crossfeed
dual_machine_qualification_status
rights_witness_status
rights_policy_rule_id
admission_scope_class
evidence_role_rule_id
human_original_source_verified=false
invalid_history_denylist_id_and_hash
protocol_amendment_id_and_hash
event_date
event_time
event_timezone
actor_id
actor_role
binding_reference_ids
canonical_sha256
raw_sha256
independent_review_status
```

The event cannot transition source status or create a source snapshot. Missing or invalid required bindings make the event `INVALIDATED`.

## 12. Admission-event compatibility

Admission remains a later, independently authorized source transition under C0 correction v2 ordering.

An admission event must choose exactly one path:

```text
selected_verification_authority=HUMAN_ORIGINAL_SOURCE
OR
selected_verification_authority=DUAL_MACHINE_CONSTRAINED
```

The dual path can be considered only if:

- a valid, independently reviewed `DUAL_MACHINE_VERIFIED_FULL_TEXT` qualification event exists;
- exact candidate/source/version, amendment, decision-freeze, rights-rule, role-rule, and denylist hashes bind;
- `admission_scope_class=FULL_TEXT_BACKGROUND_ONLY`;
- `evidence_role=background_only` and `final_eligible=false`;
- a separate project-lead admission instruction and separate admission review exist.

For dual records:

```text
human_original_source_verified=false
researcher_verified_against_source=NOT_APPLICABLE
researcher_verifier_id=NOT_APPLICABLE
human_verification_at=NOT_APPLICABLE
not_applicable_reason_code=DUAL_MACHINE_AUTHORITY_PATH
```

No machine or project-lead identity may occupy human verifier fields. Qualification is not admission; this amendment creates neither.

## 13. Sealing restrictions

Sealing is a separate later lifecycle stage and is never an automatic consequence of qualification or admission.

Any future source-seal event requires:

- an admitted exact source version under a valid separately reviewed admission event;
- current qualification, admission, correction/retraction/EOC, snapshot, and canonical-hash bindings;
- custodian fields required by the effective human-independent sealing contract;
- `evidence_role=background_only` and `final_eligible=false`;
- a separate project-lead sealing authorization and separate independent review.

The pilot prohibits:

```text
abstract_only_source_sealable=false
qualification_creates_seal=false
admission_creates_seal=false
source_seal_creates_excerpt_seal=false
source_seal_creates_final_evidence=false
source_seal_creates_KB_integration=false
```

`C1A_CAND_0006` is currently unqualified, unadmitted, and unsealable.

## 14. Canonicalization, hashes, IDs, and future snapshot schema

### 14.1 `C0_DMSV_CANON_v1`

1. UTF-8 without BOM, LF line endings, Unicode NFC for schema-controlled strings.
2. Canonical blocks use schema-ordered `key=value` lines and one LF after every line, including the last.
3. Set-valued arrays are deduplicated and sorted by exact UTF-8 byte order. Sequence arrays preserve order and declare `ordering_semantics=sequence`.
4. Enums are case-sensitive. `UNKNOWN` and `NOT_APPLICABLE` require the applicable reason fields.
5. Auditable timestamps use ISO 8601 with timezone. Unsupported precision uses separate date/time/timezone fields and `UNKNOWN_NOT_RECORDED`.
6. `raw_sha256` hashes stored bytes; `canonical_sha256` hashes the canonical block; Markdown normalized-self identity uses the artifact's declared zero-replacement rule.

### 14.2 Event identity and versioning

Every event ID is immutable and versioned. Semantic change creates a new version or event ID and records `supersedes_event_id`. Provenance-only corrections are append-only overlays and cannot change a result, depth, status, rights outcome, role, scope, or authority. IDs are never reused after invalidation.

Required common fields:

```text
event_id
event_type
schema_version
event_version
candidate_id_and_version
source_id_and_version
source_identity_sha256
from_status
to_status
verification_authority
actor_id
actor_role
event_date
event_time
event_timezone
parent_or_binding_reference_ids
previous_raw_sha256
new_raw_sha256
canonical_sha256
change_reason_code
supersedes_event_id
independent_review_status
```

### 14.3 Future dual-path snapshot

A future snapshot, created only in a separately authorized admission or sealing stage, must preserve:

```text
source_snapshot_id_and_version
exact_candidate_source_binding
verification_authority=DUAL_MACHINE_CONSTRAINED
human_original_source_verified=false
researcher_verifier_id=NOT_APPLICABLE
researcher_verifier_not_applicable_reason=DUAL_MACHINE_AUTHORITY_PATH
qualification_event_id_and_hash
qualification_pair_chain_ids_and_hashes
anchor_verification_depth=<exact closed-enum value>
blind_verification_depth=<exact closed-enum value>
qualification_depth_class=FULL_TEXT_DIRECT_BOTH
unresolved_fields=[]
admission_scope_class=FULL_TEXT_BACKGROUND_ONLY
rights_witness_and_policy_trace
rights_legal_conclusion=false
evidence_role=background_only
final_eligible=false
invalid_history_denylist_id_and_hash
protocol_amendment_id_and_hash
project_lead_decision_freeze_id_and_hash
raw_sha256
canonical_sha256
```

If either reviewer depth is not direct full text, `qualification_depth_class=NONQUALIFYING` and no admission snapshot is permitted. No snapshot is created by this amendment.

## 15. Permanent invalid-history denylist

### 15.1 Invalid human admission transition

```text
invalid_history_artifact=results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1.md
invalid_history_artifact_raw_sha256=a7fcf7dc28bfe31720df3c0dfbf278e90e8964b66d1de855c92811a361c13b37
invalidation_record_raw_sha256=813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a
integrity=HASH_VALID
semantic_authority=INVALID_NOT_EFFECTIVE
```

Denied event IDs:

```text
C1C_ADMISSION_EVT_0001@v1
C1C_ADMISSION_EVT_0002@v1
C1C_ADMISSION_EVT_0003@v1
C1C_ADMISSION_EVT_0004@v1
C1C_ADMISSION_EVT_0005@v1
```

They are permanently rejected as human verification, admission witnesses, rights or role assignments, qualification inputs, snapshots, or migration sources.

### 15.2 Invalid verification-depth correction v1

```text
invalid_protocol_input_artifact=results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_drafting_plan_v1_verification_depth_enum_correction.md
invalid_protocol_input_raw_sha256=bb8cbd03e080386c1a0b74e744a6075586f9ef201c8ab20d74a712f754d83feb
raw_integrity=PASS
normalized_self_integrity=PASS
frozen_input_hash_gate=FAIL
semantic_authority=INVALID_NOT_EFFECTIVE
```

Its sole effective invalidity reason is the incorrect frozen-input gate. The effective schema chain is correction v2 plus its v1-integrity provenance correction. Replacement v2's superseded claim that v1 normalized-self failed is not effective.

Hash validity confirms historical identity only. No alias, migration, field rename, new amendment, or correction may rehabilitate a denied artifact or event. Removing an item requires a new protocol amendment and cannot rewrite its historical invalidity.

## 16. Failure, rollback, quarantine, revocation, and replacement

| Condition | Outcome | Required response |
|---|---|---|
| Amendment input/hash mismatch | failed-stop before write | no substitute path |
| Independent review failure | amendment operationally ineffective | preserve bytes; create a new authorized semantic version |
| Amendment raw/normalized mismatch | ineffective | append invalidation; no execution |
| Scope/candidate/version mismatch | outside authority | remain pending |
| Independence control false/unknown | qualification pending or failed | no comparison/admission |
| Rights witness conflict/unknown | fail closed | no qualification/admission |
| Later qualification defect | qualification invalidated | source pending or quarantined |
| Defect discovered after admission/seal | dependent state invalid | append invalidation and invoke withdrawal propagation |
| Prospective amendment revocation | no new dual qualification | append immutable revocation; audit dependents |

No rollback deletes or rewrites bytes. Semantic changes require `C0_DUAL_MACHINE_SOURCE_VERIFICATION_AMENDMENT@v2`, a complete clause matrix, a new project-lead decision, and independent review. A provenance-only overlay is permitted only when it cannot change scope, enums, gates, results, rights, roles, authority, or state.

No dual-path failure silently falls back to the human path. Human verification must be independently performed and recorded.

## 17. Security and privacy boundaries

The constrained path requires:

- isolated blind-review context, least privilege, explicit file/URL allowlists, and immutable access logs;
- no inherited conversation, prior-result memory, connector history, browser state, or caches;
- no `.env`, API keys, tokens, cookies, base URLs, secrets, or private user data in manifests or review artifacts;
- no access-control bypass or long-term storage of restricted full text;
- minimum excerpt retention under the exact operational rights policy;
- audit identifiers rather than fabricated real-person identity, expertise, legal authority, or human review;
- no invented timestamp precision;
- prompts and model reasoning treated as audit material, never source evidence;
- failed-stop on excluded-artifact access or incomplete logging;
- no automatic registry, KB, question, split, execution, experiment, or scoring integration.

This amendment accessed no source and grants no source-access permission.

## 18. Exact pilot scope and authoritative state

| Candidate | Protocol treatment | Maximum next-stage ceiling after amendment review | Prohibited interpretation |
|---|---|---|---|
| `C1A_CAND_0001` | remain `SOURCE_PENDING_C` | none | no qualification/admission from current findings |
| `C1A_CAND_0003` | remain `SOURCE_PENDING_C`; abstract path disabled | none | no abstract-bound or background admission |
| `C1A_CAND_0004` | remain `SOURCE_PENDING_C`; `PARTIAL` retained | none | no final-core, mechanism support, qualification, or admission |
| `C1A_CAND_0006` | remain `SOURCE_PENDING_C`; blind-review planning candidate only | separately instructed blind-review planning only | not qualified, verified, admitted, or sealable |
| `C1A_CAND_0009` | remain `SOURCE_PENDING_C`; abstract path disabled | none | no threshold/action or abstract admission |

```text
CAND_0001=SOURCE_PENDING_C
CAND_0003=SOURCE_PENDING_C
CAND_0004=SOURCE_PENDING_C
CAND_0006=SOURCE_PENDING_C
CAND_0009=SOURCE_PENDING_C
CAND_0006_future_planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY

current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
human_verification_complete=false
current_chains_eligible_for_DUAL_MACHINE_QUALIFICATION=false
```

This amendment changes protocol vocabulary and gates only. It performs no candidate mapping or state transition.

## 19. Implementation prohibition, stage separation, and file changes

### 19.1 Separate-stage authorization contract

The following remain distinct stages requiring separate project-lead instructions, separate immutable artifacts, and separate independent review:

```text
amendment_independent_review
blind_review_planning
blind_review_execution
qualification_comparison
qualification_event
admission
sealing
```

This authorization creates only the amendment artifact. It does not authorize or create:

- blind-review planning or execution;
- a pre-review manifest, reviewer identity, workspace, access log, or reviewer artifact;
- source, webpage, PDF, index, or full-text access;
- qualification, admission, withdrawal, sealing, or snapshot;
- worksheet completion;
- registry, triples, paths, questions, KB, or code changes;
- API, model, runner, validator, experiment, or manual scoring.

Even after independent acceptance, the next-stage ceiling is only:

```text
post_amendment_next_stage_ceiling=LightRAG_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1_only
post_amendment_next_stage_authorized=false
post_amendment_blind_review_execution_authorized=false
post_amendment_qualification_authorized=false
post_amendment_admission_authorized=false
post_amendment_sealing_authorized=false
automatic_continuation=false
```

### 19.2 File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_protocol_amendment_v1.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none

## 20. Readiness and artifact identity

### 20.1 Readiness

```text
formal_amendment_created=true
formal_amendment_review_status=PENDING_INDEPENDENT_REVIEW
formal_amendment_operationally_implemented=false
human_path_status=UNCHANGED
current_authoritative_state_unchanged=true
blind_review_plan_created=false
blind_review_executed=false
qualification_created=false
admission_created=false
seal_created=false
snapshot_created=false
ready_for_blind_review_planning=false
ready_for_blind_review_execution=false
ready_for_qualification=false
ready_for_admission=false
ready_for_sealing=false
```

`ready_for_independent_LightRAG_stage_C0_dual_machine_source_verification_protocol_amendment_v1_review_only`

### 20.2 Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band after final write.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256. Do not replace input-gate labels or provenance fields containing longer prefixed names.

`normalized_self_sha256=48994bb0f1457520099baa4c5f444e7712199fb2f3245ec49607a5e9595db0b0`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`
