# LightRAG Stage C0 bounded dual-machine source-verification substitution protocol amendment plan v1

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C0_dual_machine_source_verification_substitution_bounded_protocol_amendment_plan_v1_only` |
| artifact type | bounded protocol-amendment design plan only |
| proposed authority | `verification_authority=DUAL_MACHINE_CONSTRAINED` as a path independent of, and parallel to, human original-source verification |
| current contract mutation | none |
| current candidate/state mutation | none |
| source re-access or review rerun | none |
| human verification | not performed and not claimed |
| hard stop | Stop after this plan and its identities. Do not implement an amendment, qualify a candidate, admit, withdraw, seal, snapshot, mutate registry/KB/code, access sources, or run any execution/scoring surface. |

This plan evaluates a narrowly bounded alternative verification authority. It does not replace the words or semantics of `human verification`, does not fill the human worksheet, and does not make the proposed path effective.

## 2. Frozen input and hash gate

The unique plan output path was absent at entry and immediately before first write. Every required frozen input existed. Raw and normalized-self identities were recomputed read-only and matched.

| Frozen input | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
| C0 protocol correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| C0 protocol correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
| C1 plan v1 | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | `fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d` | MATCH |
| C1 plan correction v2 | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | `a16c891debbca6d1240acd87d50eb133f8ded87d88c38730ce4f7b93432aece9` | MATCH |
| C1-A manifest | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | `eb4122042cd52c0a243a4136ed3507b5dc2e395f8645e94ce03c6d7ea8e58f91` | MATCH |
| C1-B v1 | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | `7149700514f1ea384ac81d8bc78177c0618c826dcdd465c8d617fcda3236904d` | MATCH |
| C1-B correction v2 | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | `aeb079be09eb6062ebb11321c0cbbe9024fd0fa7db694427f0f2737254150cce` | MATCH |
| C1-C pending manifest | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | `19c2e20c5336c0a96e9722158d87d422c28e3a0011d465d4918934c144b57ea2` | MATCH |
| human worksheet v1 | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | `295ce5ae06364755912120173f4256a1dc44fefa5c7648fb2b969df132b379a5` | MATCH |
| worksheet field-count correction | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | `fe64979e99a90e17adce8035f1a30ecc62119a5fb9333ee0a9111d63f0c50dd8` | MATCH |
| admission invalidation/gap record | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | MATCH |
| Codex verification batch v1 | `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | `8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46` | MATCH |
| Codex timezone correction | `ed0046fe708880875e48d2f0a39bae9d78adef7a1b1b5e9cde1b9f41fb7b43b4` | `343dd99d44a90498fdf0bd5ff43e4728c51c8b19e4be3d55815b391d44b70bbe` | MATCH |
| GPT independent-machine baseline v1 | `bbd44a3bcad32528f83d8c9710539490956230e21e14231f6f2db5dc8f90279a` | `cc0cf6d63a01dd5b67b24120b550af73548470b2219b9469626ce1833095183b` | MATCH |
| GPT review-time correction | `9aa80f23309ae07d76cb8db3120b6b7f98913c7a61c956d23d4b0a1e02228a61` | `01fd2aef169287eb3eb32d1f0f251b6e220cdc9bc670368c5dd488e05ffb71c4` | MATCH |
| dual-machine consolidation v2 | `e595d70617e933856683a581220d6f58e01ae39a0000d1aedc395e6e244d6c10` | `447c1d6b6e24113dee1fb2c0d054f9e696515ac1552a0ec58b9a4d9186d00922` | MATCH |

No gate failed. Consolidation v2's independently reviewed effective machine results are accepted as the planning baseline; this plan does not reproduce its source review.

## 3. Current-contract blocker

The current C0 contract does not recognize machine verification as admission authority:

- C0 v1 Section 2.3 assigns `candidate → admitted` to `researcher_admitter_id` and requires the researcher to have personally viewed the original source and checked identity, version, scope, rights, correction/retraction status, excerpt, and exact locator.
- C0 v1 Sections 2.5 and 7 require researcher original-source comparison before final-core use.
- C0 correction v2 Sections 4.2–4.3 require a `researcher_verified_against_source` excerpt witness, researcher identity/time, a researcher admission checklist, and researcher/custodian completeness before admission/sealing.
- C0 correction v2 Section 6 requires a researcher to assign rights from auditable evidence; an LLM may not decide or upgrade rights.
- C1 plan v1 Sections 5.3–5.4 and 7 inherit the same human-verification and deterministic admission gates.

Therefore the effective current status must remain:

```text
human_verification_complete=false
ready_for_admission_under_current_C0_contract=false
```

Dual-machine agreement cannot be inserted into the existing `researcher_verifier_id`, `human_verification_at`, `manual_verification_record`, or `researcher_verified_against_source` fields. A versioned, user-approved C0 amendment is required before any alternative path can exist.

## 4. Amendment rationale

The planning rationale is narrow: preserve the human path unchanged while allowing an auditable, explicitly non-human path for exact sources when two independently frozen machine chains agree under strict access-depth, identity, context, scope, rights-witness, and correction-status gates.

Proposed invariants:

1. `DUAL_MACHINE_CONSTRAINED` is a distinct verification authority, not a synonym, substitute label, or factual claim of human review.
2. It applies only to exact candidate IDs and exact source/version identities explicitly included in an amendment scope manifest.
3. It qualifies source verification only. It does not automatically determine legal rights, evidence role, U12 closure, sealing, excerpt final eligibility, final-core eligibility, or downstream use.
4. Full-text, abstract-only, and pending machine results receive different authority ceilings.
5. All unknown, disagreement, missing-hash, stale-status, or correction-chain defects fail closed.
6. The first bounded amendment should be a pilot limited to the five current candidates; no other batch, historical source, future source, or experiment inherits it.

## 5. Human and dual-machine parallel-path model

Proposed mutually exclusive verification-authority paths for each exact source version:

| Path | Authority field | Verification witness | Human-field treatment | Maximum initial admission scope proposed |
|---|---|---|---|---|
| existing human path | `HUMAN_ORIGINAL_SOURCE` | current researcher checklist and verified excerpt/locator witness | existing human fields completed by the person who performed the checks | unchanged under current C0 rules |
| proposed full-text machine path | `DUAL_MACHINE_CONSTRAINED` | two independent machine chains plus qualification/consolidation event | all human fields remain unfilled; machine-specific fields used | `FULL_TEXT_BOUNDED`; admission may only be considered after a separate authorized transition |
| proposed abstract-bound path | `DUAL_MACHINE_CONSTRAINED` | two abstract-only machine chains plus explicit abstract-bound policy authorization | all human fields remain unfilled | either remain pending, or `ABSTRACT_BOUND_SOURCE` with `background_only`, depending on a separate user decision |
| pending path | no completed verification authority | one/both paths incomplete or blocked | unchanged | `PENDING_NO_ADMISSION` |

Rules:

- A source version must select exactly one effective verification authority for a transition event. Dual witnesses must never populate human verifier fields.
- `human_original_source_verified=false` must be explicit on every dual-machine qualification/admission artifact.
- A project lead may authorize the protocol path and its exact scope, but that authorization is not a statement that the project lead personally viewed any source.
- Proposed project-lead fields are `protocol_path_authorizer_id`, `protocol_path_authorization_event_id`, `authorization_scope_manifest_id`, and `authorization_at`; they are separate from `researcher_verifier_id` and `human_verification_at`.
- Adoption of the path, candidate qualification, admission transition, and sealing remain four separate authorization/review surfaces. None triggers the next automatically.

## 6. Reviewer independence contract

Two machine chains may count as independent only if all gates below are frozen before consolidation:

1. Distinct reviewer identities: `CODEX_ASSISTED_EXACT_SOURCE_VERIFICATION_BATCH_V1` and `GPT_5_6_THINKING_INDEPENDENT_MACHINE_REVIEW`, or future reviewer IDs explicitly permitted by a versioned amendment.
2. Each reviewer produces a separate immutable base artifact with its own result, access depth, source/version binding, field-by-field findings, unresolved fields, raw SHA, and normalized-self SHA.
3. A reviewer must not consume the other reviewer's substantive result before freezing its own base artifact. Process independence must be recorded as `review_input_crossfeed=false`; inability to establish this is blocking.
4. Shared official sources, frozen C1-A/C1-B metadata, or common protocol rules do not defeat independence; copying or adapting the other review's judgments does.
5. Each correction is append-only, hash-gated, field-bounded, and separately reviewed. Its chain ID must include ordered base and correction IDs/hashes. A correction may not silently change PASS/PENDING, depth, scope, or recommendation.
6. Reviewer times may be exact only when independently auditable. Otherwise `UNKNOWN_NOT_RECORDED` is required. No timestamp precision may be invented.
7. The consolidation artifact is a comparison/qualification witness, not a third reviewer.
8. Reviewer replacement, changed model identity, merged session, missing artifact, hash mismatch, correction conflict, or uncertain crossfeed requires a new chain version and makes the old qualification ineligible.

Proposed frozen chain records:

```text
codex_chain_id=CODEX_BATCH_V1_PLUS_TIMEZONE_CORRECTION
codex_reviewer_id=CODEX_ASSISTED_EXACT_SOURCE_VERIFICATION_BATCH_V1
codex_review_timezone=Asia/Singapore

gpt_chain_id=GPT_BASELINE_V1_PLUS_REVIEW_TIME_PROVENANCE_CORRECTION
gpt_reviewer_id=GPT_5_6_THINKING_INDEPENDENT_MACHINE_REVIEW
gpt_review_date=2026-07-22
gpt_review_time=UNKNOWN_NOT_RECORDED
gpt_review_timezone=Asia/Singapore
```

## 7. Access-depth taxonomy

The amendment should freeze an ordered but non-interchangeable taxonomy:

| `verification_depth` | Minimum meaning | Admission authority ceiling | Final/core ceiling in first bounded amendment |
|---|---|---|---|
| `FULL_TEXT_HTML` | exact official VOR full HTML directly readable; cited excerpt/locator/context visible | may be evaluated for `DUAL_MACHINE_VERIFIED_FULL_TEXT` | no automatic final-core; proposed initial role ceiling `background_only` unless `PARTIAL`, which maps to stress only |
| `FULL_TEXT_PDF_OFFICIAL` | exact official VOR PDF directly readable and version-bound | same as full-text HTML if locator and text extraction are auditable | same conservative ceiling |
| `ABSTRACT_ONLY` | exact official abstract directly readable; no full-body claim | never full-text verified; either pending or restricted `ABSTRACT_BOUND_SOURCE` if explicitly approved | `background_only` only; `final_eligible=false`; no final required evidence |
| `METADATA_ONLY` | identity/version/license metadata without claim text/context | pending only | none |
| `INDEXED_TEXT_NOT_DIRECT` | official-page indexed text not directly visible on the carrier | pending for any gate requiring direct excerpt/locator/context | none |
| `NO_READABLE_CONTENT` | carrier unavailable or unreadable | pending | none |

Depth cannot be averaged across reviewers. The effective depth is the lower directly supported depth, and a critical direct-context gap makes the result pending regardless of other metadata agreement.

For `ABSTRACT_BOUND_SOURCE`, all full-text-only fields must remain explicitly `UNKNOWN`, including methods details not in the abstract, full Results context, figure/table dependencies, unexposed limitations, and body-only correction effects.

## 8. Dual-machine verification gates

### 8.1 Full-text qualification

`DUAL_MACHINE_VERIFIED_FULL_TEXT` may be considered only when all of the following are true for the same exact candidate and source/version identity:

```text
two_independent_machine_chains_hash_gated=true
exact_official_source=true
both_effective_depths_in=FULL_TEXT_HTML|FULL_TEXT_PDF_OFFICIAL
metadata_match=PASS_BOTH
version_match=PASS_BOTH
license_witness_match=PASS_BOTH
excerpt_match=PASS_BOTH
locator_match=PASS_BOTH
surrounding_context_match=PASS_BOTH
scope_match=PASS_BOTH
correction_retraction_EOC_check=COMPLETE_BOTH
material_disagreement=false
unresolved_blocking_fields=[]
consolidation_hash_gate=PASS
human_original_source_verified=false
```

The unqualified token `DUAL_MACHINE_VERIFIED` should be prohibited; depth must always be encoded. Qualification is an immutable event and does not itself change `admission_status`.

### 8.2 Abstract-only options

| Option | Result | Benefits | Risks/controls | Plan recommendation |
|---|---|---|---|---|
| A: continue pending | `SOURCE_PENDING_C` | no new admission semantics; safest | useful abstract-bound background cannot enter source inventory as admitted | mandatory default until the user explicitly approves another option |
| B: restricted admission | `admission_scope_class=ABSTRACT_BOUND_SOURCE`, `evidence_role=background_only`, `final_eligible=false` | permits auditable background citation within exactly visible abstract scope | requires new class, strict unknown fields, no excerpt final seal, no required-evidence use | recommended bounded option for consideration, but still `PENDING_USER_APPROVAL` |
| C: treat as full verification | prohibited | none | collapses depth boundary and creates unsupported context | reject |

If Option B is adopted, the status token must be `DUAL_MACHINE_VERIFIED_ABSTRACT_BOUND`, never `DUAL_MACHINE_VERIFIED_FULL_TEXT`. It cannot support `final_core_eligible`, exact operational thresholds, actions, dosing, automatic control, or full-text-derived claims.

### 8.3 Pending rule

```text
MACHINE_PENDING -> SOURCE_PENDING_C
```

No protocol amendment may bulk-convert pending sources. A later source-access closure requires two new/revised independent review chains, a new consolidation, and a new qualification assessment; it may not overwrite the old records.

### 8.4 Qualification versus transition

Even a valid qualification event only establishes eligibility for a later, separately authorized source-state transition batch. Admission requires an exact amendment ID/hash, exact qualification event, rights operational class, deterministic evidence role, complete snapshot/event schema, project-lead path authorization, and independent review. Sealing and excerpt sealing remain later independent surfaces.

## 9. Rights determination rules

The proposed path must separate an official license witness from a legal conclusion:

1. Machines may transcribe and compare `license_identifier`, `license_version`, `license_url_exact`, `license_source_surface`, `applies_to_exact_version`, and witness raw/hash fields from exact publisher/institutional records.
2. Both chains must agree on the exact witness. Conflicting, custom, absent, ambiguous, or version-misaligned licenses produce `rights_operational_status=UNKNOWN` and block qualification/admission.
3. A user-approved deterministic mapping table converts a recognized witness into a project operational class; the output must carry `rights_legal_conclusion=false` and `not_legal_advice=true`.
4. For this bounded pilot, CC BY 4.0 may map to `permitted_for_internal_research` with attribution/license-link and minimum-retention controls. CC BY-NC-ND 4.0 may map to the same internal-project class only with noncommercial, minimal unaltered quotation, attribution, no derivative redistribution, and no expanded dissemination.
5. Public accessibility, DOI presence, or machine agreement alone never proves permission.
6. `citation_only` remains conditional on a separately confirmed excerpt-retention basis. `restricted`, `UNKNOWN`, and `rejected` remain blocked under the current C0 rights matrix.
7. A project lead authorizes the mapping policy and operational risk acceptance, not a legal opinion. Non-standard licenses or legal uncertainty require a qualified human/legal rights decision outside the machine path.
8. Rights witness change triggers qualification invalidation and the existing withdrawal/quarantine propagation rules.

Proposed schema distinction:

```text
license_witness_status=EXACT_OFFICIAL_MATCH|CONFLICT|UNKNOWN
rights_operational_status=permitted_for_internal_research|citation_only|restricted|UNKNOWN|rejected
rights_determination_method=DETERMINISTIC_POLICY_FROM_OFFICIAL_LICENSE_WITNESS
rights_policy_rule_id=<versioned rule>
rights_legal_conclusion=false
```

## 10. Evidence-role determination rules

The amendment must not permit either reviewer or the consolidator to freely choose an evidence role. For the first bounded pilot, the recommended deterministic precedence is:

1. prohibited source type/rights/scope → `prohibited`;
2. any frozen `PARTIAL`, material conflict, or stress-only result → `partial_conflict_stress_only`;
3. valid `DUAL_MACHINE_VERIFIED_ABSTRACT_BOUND` → `background_only` only;
4. valid `DUAL_MACHINE_VERIFIED_FULL_TEXT` without a separately approved core-role rule → `background_only` by default;
5. any unresolved blocking field or pending qualification → no evidence-role assignment; retain the machine recommendation and `SOURCE_PENDING_C`;
6. `final_core_eligible` is unavailable under this first bounded dual-machine amendment.

Each derived role must record `evidence_role_rule_id`, rule version/hash, input support/polarity/modality, source type, depth, scope class, unresolved-field hash, and deterministic decision trace. `SUPPORTED`, machine PASS, a TIER_1 source type, rights permission, or project-lead admission intent cannot override the precedence.

This conservative ceiling isolates the amendment to source verification. A future proposal to allow dual-machine final-core evidence would require a separate protocol amendment, multi-source/U12 rules, independent review, and explicit user approval.

## 11. Exact five-candidate planning matrix

The matrix below is planning assessment only. It creates no qualification event, admission status, evidence-role assignment, snapshot, or seal.

| Candidate | Consolidation v2 result | Planning assessment | Proposed `admission_scope_class` | Role treatment if a future amendment adopts the recommended bounded rule | Current action |
|---|---|---|---|---|---|
| `C1A_CAND_0001` | `MACHINE_PENDING` | Results §3.3/Figure 3 direct context is not closed | `PENDING_NO_ADMISSION` | no assignment; recommendation remains `PENDING_HUMAN_DECISION` | remain `SOURCE_PENDING_C` |
| `C1A_CAND_0003` | `MACHINE_PASS_ABSTRACT_ONLY` | eligible only for evaluation under an explicitly approved abstract-bound option; exactly CAS Ⅴ; system/circulation `UNKNOWN` | proposed `ABSTRACT_BOUND_SOURCE` or default `PENDING_NO_ADMISSION` | `background_only` ceiling; never final-core | no transition in this stage |
| `C1A_CAND_0004` | `MACHINE_PENDING` | direct corrigendum item-51/body context is not closed; `PARTIAL` preserved | `PENDING_NO_ADMISSION` | machine recommendation remains `partial_conflict_stress_only`; no admission and never final-core on current record | remain `SOURCE_PENDING_C` |
| `C1A_CAND_0006` | `MACHINE_PASS_FULL_TEXT` | only current candidate eligible to be evaluated against the future full-text dual-machine gate; `mixed_compound`, no feeding-behavior/pathogen-challenge support | proposed `FULL_TEXT_BOUNDED` | recommended pilot default `background_only`; no automatic core role | no transition in this stage |
| `C1A_CAND_0009` | `MACHINE_PASS_ABSTRACT_ONLY` | eligible only for evaluation under an explicitly approved abstract-bound option; bounded to northern subspecies/three weights/35 °C/180-L RAS tanks/28 days | proposed `ABSTRACT_BOUND_SOURCE` or default `PENDING_NO_ADMISSION` | `background_only` ceiling; `0.21% day−1` never a threshold/action | no transition in this stage |

Current counts and authoritative state do not change. In particular, this plan does not declare `C1A_CAND_0006` qualified; it only identifies it as the sole candidate that could enter a future full-text gate evaluation.

## 12. Schema, event, and snapshot changes required

### 12.1 Required source/verification fields

The amendment should add, without overloading human fields:

```text
verification_authority=HUMAN_ORIGINAL_SOURCE|DUAL_MACHINE_CONSTRAINED|NONE_PENDING
verification_status=HUMAN_VERIFIED|DUAL_MACHINE_VERIFIED_FULL_TEXT|DUAL_MACHINE_VERIFIED_ABSTRACT_BOUND|PENDING
verification_depth=FULL_TEXT_HTML|FULL_TEXT_PDF_OFFICIAL|ABSTRACT_ONLY|METADATA_ONLY|INDEXED_TEXT_NOT_DIRECT|NO_READABLE_CONTENT
machine_review_chain_ids=[<two ordered exact chain records>]
machine_consolidation_id=<id@version:raw_sha256:normalized_self_sha256>
reviewer_independence_status=CONFIRMED|NOT_CONFIRMED|CONFLICT
unresolved_fields=[<sorted controlled enums>]
unresolved_fields_set_sha256=<hash>
admission_scope_class=FULL_TEXT_BOUNDED|ABSTRACT_BOUND_SOURCE|PENDING_NO_ADMISSION
human_original_source_verified=true|false
protocol_path_authorization_event_id=<exact event or NOT_APPLICABLE>
verification_rule_id=<versioned amendment rule>
```

Additional rights/role fields from Sections 9–10 are required. Existing `researcher_verifier_id` and `human_verification_at` remain exclusive to the human path; for a dual path they should be `NOT_APPLICABLE` with `not_applicable_reason_code=DUAL_MACHINE_AUTHORITY_PATH`, not filled with machine or project-lead identities.

### 12.2 New immutable events

At least four event types are needed and must remain separate:

1. `PROTOCOL_PATH_AUTHORIZATION_EVENT`: project lead approves an exact amendment version and exact candidate/batch scope; explicitly states `does_not_attest_personal_source_review=true`.
2. `DUAL_MACHINE_VERIFICATION_QUALIFICATION_EVENT`: binds exact candidate/source version, two chain IDs/hashes, consolidation ID/hash, depth, field-level gates, unresolved set, rule ID, and qualification result.
3. existing/new `SOURCE_ADMISSION_TRANSITION_EVENT`: may cite a valid qualification as witness and use `verification_authority=DUAL_MACHINE_CONSTRAINED`; still requires separate authorization and complete deterministic gates.
4. later `SOURCE_SEAL_EVENT`: remains separately authorized, separately reviewed, and impossible for abstract-bound sources in the proposed pilot.

The qualification event is a binding witness, not a DAG parent and not an admission event. Any later excerpt seal must bind the exact sealed source version and remain a separate stage.

### 12.3 Snapshot and manifest changes

Future source snapshots/current-state manifests would need the new authority/depth/scope fields, exact chain hashes, qualification event, protocol authorization, rights rule trace, role rule trace, invalid-history denylist bindings, and `final_eligible=false` ceiling for this pilot. Canonical hashes must cover every new field and sorted list. No existing snapshot or manifest may be edited in place.

## 13. Backward compatibility

1. Existing C0/C1 artifacts remain immutable. The amendment would supersede only exact clauses it names; every non-conflicting v1/v2/v3 rule remains effective.
2. Historical records lacking `verification_authority` are not migrated or inferred in place. Their semantics remain those of the protocol version under which they were created.
3. Human-path records continue to use `researcher_verified_against_source`; dual-path records use distinct statuses and fields.
4. The hash-valid historical human admission transition remains permanently:

```text
integrity=HASH_VALID
semantic_authority=INVALID_NOT_EFFECTIVE
eligible_as_machine_chain_input=false
eligible_as_human_verification=false
eligible_as_admission_event=false
```

5. Every new qualification/admission gate must bind the invalidation/gap record ID/hash and reject the legacy event IDs through an explicit `invalid_history_denylist`.
6. The first amendment scope should be exact: only the five listed candidate IDs, exact current versions/hashes, and exact dual-machine chains. Default for every other source/batch is the unchanged human contract.
7. No registry, triple, path, question, KB, split, execution artifact, prior batch, or future experiment is automatically recomputed or reclassified.

## 14. Failure and rollback rules

| Failure | Immediate outcome | Recovery rule |
|---|---|---|
| any input/chain/consolidation hash mismatch | failed-stop; no qualification | create a new versioned chain/correction/consolidation; never overwrite |
| reviewer independence not confirmed or crossfeed unknown | pending; no qualification | independent re-review under a new chain |
| material disagreement in any required field | pending; no majority vote or averaging | resolve through new source review or human path; preserve both results |
| full-text carrier unavailable to either reviewer | pending or abstract-bound only if both qualify and policy allows | no depth upgrade by indexed text |
| correction/retraction/EOC state unknown, stale under future freshness rule, or changed | pending/quarantine | new exact official check in separately authorized review chains |
| rights witness ambiguous/conflicting/non-standard | `rights_operational_status=UNKNOWN`; no admission | qualified human/legal rights review or new exact witness |
| unresolved blocking field nonempty | pending | close through new immutable review versions |
| erroneous qualification found before admission | append invalidation event; candidate remains pending | new qualification version after correction and independent review |
| erroneous qualification found after admission/seal | quarantine/withdrawal propagation; `final_eligible=false` | existing C0 withdrawal, DAG, and RDIM rules; no in-place repair |

Rollback means append-only invalidation/quarantine/withdrawal with preserved bytes and hashes. It never means deleting an event, silently switching authority, downgrading a depth label in place, or reusing an ID.

## 15. Security and privacy boundaries

- Official-source access remains limited to separately authorized reviewers; this planning stage performs none.
- No access-control bypass, credential use, secret reading, or restricted-content retention is permitted.
- Store only minimum excerpts and exact locator/hash material allowed by the operational rights class; do not persist restricted full text merely because a machine could read it.
- Reviewer identities are audit identifiers, not claims of human identity, legal qualification, domain expertise, or personal source review.
- Do not invent or increase timestamp precision. Use `UNKNOWN_NOT_RECORDED` when audit evidence is absent.
- Machine artifacts must not contain API keys, tokens, cookies, `.env` values, private browser state, or unnecessary personal data.
- Prompt text, generated reasoning, or model outputs are review artifacts, never source evidence.
- Qualification and path-authorization events should use least privilege and an explicit exact-candidate scope; wildcard batch inheritance is prohibited.

## 16. Implementation stages and stop points

This plan does not authorize any of the following future stages. If the user later chooses to proceed, the recommended sequence is:

| Future stage | Allowed surface | Required stop point |
|---|---|---|
| 0. independent review of this plan | read-only plan review | stop with accept/gap report; no amendment |
| 1. user decision-freeze | resolve Section 17 choices and authorize exact pilot scope | stop after immutable decision record and independent review |
| 2. C0 amendment drafting | create one versioned protocol amendment that names superseded clauses and schemas | stop after amendment artifact; no candidate qualification or state mutation |
| 3. amendment independent review | hash/semantic review of amendment only | failed-stop on any ambiguity; no implementation |
| 4. qualification design/pilot assessment | create qualification records for exact candidates from already frozen chains, if separately authorized | stop after qualification manifest; no admission |
| 5. qualification independent review | read-only field/hash/independence check | only reviewed qualifications may be considered later |
| 6. source transition plan and authorization | plan exact candidate admission events/snapshots under the approved authority | stop before any transition |
| 7. separately authorized transition batch | create immutable admission/pending events only within the allowed mutation surface | stop and independently review; no automatic seal |
| 8. separate seal/excerpt-seal stages | only after new plans, authorizations, and reviews | no automatic downstream claim/KB/experiment work |

At every stop, absence of new authorization means no continuation. This plan ends at Stage 0 readiness for independent plan review.

## 17. Unresolved decisions

The plan recommends conservative defaults but does not decide them. A future user decision-freeze must resolve:

1. whether to authorize `DUAL_MACHINE_CONSTRAINED` at all;
2. whether the pilot is limited to these five exact candidates and current chain hashes as recommended;
3. whether `ABSTRACT_BOUND_SOURCE` restricted admission is permitted or all abstract-only results remain pending; default: pending;
4. whether full-text dual-machine admission has a `background_only` ceiling in the first pilot as recommended;
5. the exact reviewer-independence declaration, crossfeed evidence, and replacement policy;
6. accepted full-text carrier classes and whether HTML/PDF locator equivalence needs separate rules;
7. correction/retraction/EOC freshness interval and who may perform a later required recheck;
8. the versioned official-license-witness mapping table and escalation owner for non-standard licenses;
9. controlled `unresolved_fields` vocabulary and which fields are blocking by source class/depth;
10. exact qualification, admission, and seal event schemas plus canonicalization/hash rules;
11. whether project-lead authorization is per protocol, batch, candidate, or transition; recommendation: exact batch plus candidate list, with a separate transition authorization;
12. whether any future dual-machine path may ever support final core; default for this amendment: no, requiring a separate future amendment.

Until these are approved and frozen, the proposed path has no effect and all five candidates retain current status.

## 18. Readiness decision

```text
plan_design_complete=true
protocol_amendment_implemented=false
dual_machine_authority_effective=false
human_verification_complete=false
ready_for_admission_under_current_C0_contract=false
qualification_execution_authorized=false
admission_execution_authorized=false
sealing_execution_authorized=false

current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

The plan is ready only for independent review of the amendment design. It is not ready for amendment implementation or admission.

`ready_for_independent_LightRAG_stage_C0_dual_machine_source_verification_substitution_bounded_protocol_amendment_plan_v1_review_only`

## 19. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C0_dual_machine_source_verification_substitution_bounded_protocol_amendment_plan_v1.md`
- MODIFIED: none
- DELETED: none
- Additional files created: none
- C0/C1 protocol and plans, manifests, worksheet, invalidation record, machine-review chains, consolidation v2, registry, triples, paths, questions, KB, code, and historical artifacts changed: none

No source, webpage, PDF, body, or index was accessed. No API, model, retrieval, generation, runner, validator, manual scoring, experiment, or protocol amendment implementation was run. No `.env`, API key, base URL, token, or secret was read.

## 20. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=16fb56a6b2e7a7af56e1c086d9c3c2736a77e13a1fae8b6d30b3ff4182eb6cf0`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`
