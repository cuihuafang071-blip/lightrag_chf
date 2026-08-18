# LightRAG C1-C CAND_0006 Blind Machine Exact-Source Rereview Plan v1

## 1. Stage, scope, and hard stop

```text
stage=LightRAG_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1_only
artifact_type=MAXIMUM_SAFE_MERGED_EXECUTION_PLAN_ONLY
candidate_id=C1A_CAND_0006
candidate_count=1
pre_review_manifest_created=false
neutral_template_instantiated=false
isolated_workspace_created=false
source_accessed=false
blind_review_executed=false
reviewer_artifact_created=false
qualification_created=false
```

This plan designs the complete pre-review manifest, neutral template, isolation controls, tool policy, logging, reviewer artifact, preflight, failed-stop, and independent-review chain for one future blind machine rereview. It creates none of those operational artifacts.

Hard stop: any missing or mismatched frozen input, a pre-existing output path, candidate-scope expansion, or outcome-bearing content leakage required failed-stop. All input gates passed, the output path was absent, and no source URL was opened.

## 2. Frozen input gate

All listed files were examined read only. Raw SHA-256 covers stored bytes; normalized-self was independently reproduced from each unique standalone self-identity line.

| Frozen input | Raw SHA-256 | Normalized-self SHA-256 | Gate |
|---|---|---|---|
| Formal amendment v1 | `fe665809ed13437301d3a33175ead5e3e0baa1468131fbcf86ecf8b599e14e8b` | `48994bb0f1457520099baa4c5f444e7712199fb2f3245ec49607a5e9595db0b0` | PASS |
| Amendment authorization-timezone correction | `32cbb66925ebcaf6b1bc77f54871990ad43af597da22adc21a7db72f6716c978` | `ae5d65f5938f08c79e06729ecde311acdc36eabbcda5223d0a15957e6ef77feb` | PASS |
| Project-lead decision-freeze v1 | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | `ac6386e898d06d99487f50093905db63e5cbe921b64871e2ac72112ec1a84746` | PASS |
| Drafting plan v1 | `86b78a83574721f61600dc06f1e23a35f4bd8c5c2ca764573739e2a0678c6c89` | `c63977cdd3e5915988c9641da7eb061c6e699fa8aadcd636c91ff7bc044a5478` | PASS |
| Verification-depth correction v2 | `0c92d3afdbad764c6521bad9156c0ec90926a9abe401dcf3829cdac46269e96a` | `06a7ebc72ad3df7262c57f91856201c2f0a78f0bd334593124599be9596338d1` | PASS |
| v1-integrity provenance correction | `3fa2cc3f54e498073f137a00816e1a59361f78aff4661fc9256e8ddfc00f9c0b` | `f766222d733d25921adfaa79c46760d24b6d4b45590e8da8fdd43071185bb39b` | PASS |
| Current-chain independence correction | `7241b9e187af19432ca867d13b31e835528bf79a935b525ba15d4877aac2f36c` | `dfe49a6470b4eb3c58eee5b99866664943052112ca9e3fb1f97823a0a1615090` | PASS |
| C1-A manifest | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | `eb4122042cd52c0a243a4136ed3507b5dc2e395f8645e94ce03c6d7ea8e58f91` | PASS |
| C1-C pending manifest | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | `19c2e20c5336c0a96e9722158d87d422c28e3a0011d465d4918934c144b57ea2` | PASS |
| Admission invalidation record | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` | PASS |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | PASS |
| C0 correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | PASS |
| C0 correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | PASS |

```text
frozen_input_hash_gate=PASS
output_path_preexisting=false
failed_stop_triggered=false
```

Formal amendment v1 remains pending independent review. Before any operational manifest or workspace may be created, a separate preflight must require an independently reviewed effective amendment chain, including its timezone overlay.

## 3. Exact candidate binding

The plan is bound only to the frozen C1-A identity:

```text
candidate_id=C1A_CAND_0006
candidate_version=VOR_2022
source_class=peer_reviewed_article
title=Effects of low-light stress on aquacultural water quality and disease resistance in Nile tilapia
authors=Bingliang Qu; Hui Zhao; Ying Chen; Xiangyong Yu
year=2022
journal_or_institution=PLOS ONE 17(5), e0268114
exact_doi=10.1371/journal.pone.0268114
doi_locator=https://doi.org/10.1371/journal.pone.0268114
exact_official_source_url=https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0268114
bibliographic_identity_fields_hash=83ebaa33966a19c646bc030b293142ae5eb43a58ac24f2b6bd90bb7a2947ea0a
candidate_identity_record_sha256=c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb
candidate_source_version_binding_hash=85f93f26be2dc565a6edd352841b44efedc31c6bc38b70aae7edaf8926562717
identity_substitution_allowed=false
version_substitution_allowed=false
```

The bibliographic and candidate identity block hashes were independently reproduced from the frozen C1-A manifest. A future reviewer-visible identity projection may contain only the bibliographic fields above plus candidate/version identifiers and official URLs. It must exclude all provisional scope, rights, accessibility, correction, role, or result-bearing fields. The projection receives its own hash when the actual manifest is separately created.

```text
current_status=SOURCE_PENDING_C
planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY
current_qualification_status=NOT_QUALIFIED
current_admission_status=candidate
other_candidates_in_scope=false
```

No URL was accessed or validated in this planning stage.

## 4. Threat model

The isolation design must mitigate:

1. direct exposure to prior Codex/GPT findings or consolidations;
2. indirect exposure through summaries, excerpts, locators, recommendations, filenames with outcomes, prompts, notes, screenshots, caches, or memory;
3. main-project filesystem traversal, search, shell expansion, connector browsing, or inherited workspace mounts;
4. inherited conversation or task history;
5. general search-engine snippets and unofficial copies;
6. signed-in browser history, cookies, cached pages, or prior tabs;
7. result-bearing normative documents supplied without field projection;
8. DOI redirects or link navigation outside the exact allowlist;
9. expected answers embedded in templates, reason text, examples, validation messages, or filenames;
10. comparison with the anchor chain before reviewer-artifact freeze;
11. source/version substitution;
12. fabricated timestamps, incomplete access logs, or unlogged resource opens;
13. secret, credential, `.env`, token, cookie, or private-data exposure;
14. post hoc editing of the review artifact or access log.

Trust is derived from enforceable controls and immutable evidence, never reviewer self-assertion alone.

## 5. Pre-review manifest design

Design-only identifier:

```text
pre_review_input_manifest_id=DMSV_PRIM_C1A_CAND_0006@v1
manifest_status=DESIGNED_NOT_CREATED
manifest_schema=C0_DMSV_PRE_REVIEW_INPUT_MANIFEST_SCHEMA_v1
canonicalization_profile=C0_DMSV_CANON_v1
```

Required fields:

```text
pre_review_input_manifest_id
manifest_version
candidate_id=C1A_CAND_0006
candidate_version=VOR_2022
candidate_identity_record_sha256
candidate_source_version_binding_hash
reviewer_visible_identity_projection
reviewer_visible_identity_projection_sha256
allowed_local_artifacts=[id,version,raw_sha256,normalized_self_sha256,field_projection,projection_sha256]
allowed_official_urls=[sorted exact URLs]
neutral_template_id
neutral_template_schema_version
neutral_template_sha256
excluded_artifacts=[id,version,raw_sha256,reason_code]
excluded_content_classes=[controlled enums]
workspace_policy_id
tool_policy_id
network_policy_id
filesystem_policy_id
environment_attestation_schema_id
access_log_schema_id
blind_reviewer_artifact_schema_id
allowed_input_set_sha256
excluded_input_set_sha256
created_by
created_date
created_time
created_timezone
canonical_sha256
raw_sha256
normalized_self_sha256
independent_review_status
```

Manifest reason codes are non-disclosing controlled values:

```text
EXCLUDED_PRIOR_REVIEW_ARTIFACT
EXCLUDED_OUTCOME_BEARING_DERIVATIVE
EXCLUDED_RESULT_BEARING_PROTOCOL_HISTORY
EXCLUDED_CONVERSATION_OR_CACHE
EXCLUDED_NONOFFICIAL_SOURCE
EXCLUDED_OUT_OF_SCOPE_CANDIDATE
```

The future manifest must bind the final raw hash of this plan in its excluded-artifact set. It must not include prior outcomes in names, examples, reason text, or metadata visible to the reviewer.

## 6. Allowed and excluded inputs

### 6.1 Reviewer-visible allowlist before freeze

Only these field-projected inputs are allowed:

1. Effective C0 normative rules needed to understand fields, enums, safety, and fail-closed behavior.
2. Formal amendment v1 plus timezone overlay, projected to normative rules only.
3. The exact identity projection in Section 3.
4. The two exact official top-level URLs:
   - `https://doi.org/10.1371/journal.pone.0268114`
   - `https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0268114`
5. The neutral template defined in Section 7.
6. Outcome-free tool, security, logging, and freeze instructions.

Normative projections may include field names and closed enums but must remove pilot history, current machine findings, candidate-result matrices, expected source values, and recommendations.

### 6.2 Excluded artifact denylist

The actual manifest must bind at minimum these artifacts by ID/version/raw hash without exposing their content:

| Excluded artifact class | Raw SHA-256 | Non-disclosing reason code |
|---|---|---|
| Codex exact-source verification batch v1 | `04020e3cba2e628e2a95e0dbabcdcce63615ef3ff380afe29eb64ed6d1d4ac42` | `EXCLUDED_PRIOR_REVIEW_ARTIFACT` |
| Codex timezone correction | `ed0046fe708880875e48d2f0a39bae9d78adef7a1b1b5e9cde1b9f41fb7b43b4` | `EXCLUDED_PRIOR_REVIEW_ARTIFACT` |
| GPT independent baseline v1 | `bbd44a3bcad32528f83d8c9710539490956230e21e14231f6f2db5dc8f90279a` | `EXCLUDED_PRIOR_REVIEW_ARTIFACT` |
| GPT review-time correction | `9aa80f23309ae07d76cb8db3120b6b7f98913c7a61c956d23d4b0a1e02228a61` | `EXCLUDED_PRIOR_REVIEW_ARTIFACT` |
| Dual-machine consolidation v1 | `e477e7f2371525c7400be898400e2a6f979a7940b8731b36f8b59def8ab85495` | `EXCLUDED_OUTCOME_BEARING_DERIVATIVE` |
| Dual-machine consolidation v2 | `e595d70617e933856683a581220d6f58e01ae39a0000d1aedc395e6e244d6c10` | `EXCLUDED_OUTCOME_BEARING_DERIVATIVE` |
| C1-B v1 | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | `EXCLUDED_OUTCOME_BEARING_DERIVATIVE` |
| C1-B correction v2 | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | `EXCLUDED_OUTCOME_BEARING_DERIVATIVE` |
| Full project-lead decision-freeze v1 | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | `EXCLUDED_RESULT_BEARING_PROTOCOL_HISTORY` |
| Full drafting plan v1 | `86b78a83574721f61600dc06f1e23a35f4bd8c5c2ca764573739e2a0678c6c89` | `EXCLUDED_RESULT_BEARING_PROTOCOL_HISTORY` |
| Full current-chain independence correction | `7241b9e187af19432ca867d13b31e835528bf79a935b525ba15d4877aac2f36c` | `EXCLUDED_RESULT_BEARING_PROTOCOL_HISTORY` |

The future manifest must also deny this plan, any independent review of it, all candidate-result summaries, all prior excerpts/locators/scope/rights/role conclusions, current conversation history, caches, notes, screenshots, and derivative summaries. Their final hashes are resolved at manifest creation.

Full artifacts cannot be reviewer-visible merely because an allowlisted projection was derived from them. Projection bytes and hashes must be materialized separately.

## 7. Neutral verification template

Design-only identity:

```text
neutral_template_id=DMSV_NEUTRAL_EXACT_SOURCE_TEMPLATE@v1
template_status=DESIGNED_NOT_CREATED
expected_answers_embedded=false
candidate_results_embedded=false
```

The future template contains only blank fields, closed enums, and completion rules:

```text
review_artifact_id=
reviewer_type=independent_machine_reviewer
reviewer_id=
reviewer_tool_identity=
reviewer_tool_version=
manifest_id_and_hash=
workspace_id=
environment_attestation_id_and_hash=
access_log_id_and_hash=

candidate_id=
candidate_version=
source_identity_sha256=
title_observed=
authors_observed=
year_observed=
journal_observed=
doi_observed=
official_carrier_type=
official_carrier_url=
source_version_observed=

source_access_result=
verification_depth=
identity_match=
version_match=
metadata_match=
official_carrier_match=

methods_or_system_description=
species_or_strain_observed=
system_or_tank_boundary=
temperature_observed=
duration_observed=
treatment_groups_observed=
weight_or_life_stage_observed=

minimum_excerpt=
excerpt_exact_match=
locator_type=
exact_section=
exact_locator=
surrounding_context=
context_changes_meaning=
polarity=
modality=

correction_retraction_EOC_check=
correction_retraction_EOC_surfaces_checked=
exact_license_identifier=
exact_license_version=
exact_license_url=
license_surface=
license_applies_to_exact_version=

scope_inclusions=
scope_exclusions=
unresolved_fields=[]
unresolved_fields_set_sha256=
field_level_findings=[]
review_reasoning_summary=

no_anchor_comparison_before_freeze=
human_verification=false
review_input_crossfeed=
reviewer_process_independence=
review_result_frozen=
canonical_sha256=
raw_sha256=
normalized_self_sha256=
```

Reviewer-level `verification_depth` is restricted to:

```text
FULL_TEXT_HTML
FULL_TEXT_PDF_OFFICIAL
ABSTRACT_ONLY
METADATA_ONLY
INDEXED_TEXT_NOT_DIRECT
NO_READABLE_CONTENT
```

Generic field assessments use only `PASS|FAIL|PENDING|UNKNOWN|NOT_APPLICABLE` where applicable. The template must not contain any depth alias outside the closed enum, predicted findings, sample excerpts, sample locators, expected scope, expected license, PASS defaults, qualification logic, admission logic, or anchor-chain content.

## 8. Isolated workspace design

Required derived state:

```text
isolated_context=true
inherited_history=false
main_project_filesystem_access=false
excluded_artifact_access_count=0
general_web_search_enabled=false
exact_official_URL_access_only=true
```

Creation method for a future separately authorized stage:

1. Create a new task/context with no forked turns, inherited prompt history, memory, browser profile, cookies, cache, connector state, or main-project mount.
2. Create a new empty workspace identified by a random immutable workspace ID; do not place it under the main project.
3. Materialize only independently reviewed projection bytes, neutral template, approved security instructions, and the signed pre-review manifest.
4. Mount the workspace read-only except for a dedicated append-only audit-log area and a reviewer-artifact output area.
5. Deny all filesystem roots except the exact materialized files and output/log directories.
6. Configure network policy before the reviewer starts; no interactive policy relaxation is allowed.
7. Freeze workspace file inventory and hashes, then produce the environment attestation.
8. Keep anchor findings and all excluded artifacts unavailable until after the blind artifact is frozen and the review workspace is closed.

The actual workspace, its directories, and its files are not created by this plan.

## 9. Tool and security policy

Design-only policies:

```text
workspace_policy_id=DMSV_ISOLATED_WORKSPACE_POLICY@v1
tool_policy_id=DMSV_BLIND_REVIEW_TOOL_POLICY@v1
network_policy_id=DMSV_EXACT_OFFICIAL_URL_NETWORK_POLICY@v1
filesystem_policy_id=DMSV_NO_MAIN_PROJECT_FILESYSTEM_POLICY@v1
```

Future allowlist:

- read-only access to the materialized manifest, identity projection, normative projections, neutral template, and security instructions;
- top-level navigation/fetch only to the two exact official URLs;
- SHA-256 and canonicalization utilities operating only inside the isolated workspace;
- append-only access-log writing;
- reviewer-artifact writing before freeze.

Future deny policy:

- no general web search, search-engine result pages, Crossref/DOAJ lookup, unofficial copies, or link-following outside the exact allowlist;
- no main-project filesystem, parent-directory traversal, external volumes, home directory, attachments, prior task storage, or arbitrary shell;
- no email, drive, chat, source-control, notebook, or project connectors;
- no inherited browser session, cookies, history, cache, saved credentials, or open tabs;
- no `.env`, API key, token, base URL, cookie, secret, or private user data access;
- no network POST/upload, source persistence outside the isolated workspace, or access-control bypass;
- no comparison tool or anchor artifact before freeze.

DOI redirection is allowed only when the final top-level document URL exactly equals the allowlisted PLOS URL. Any other redirect or navigation is blocked and logged. Passive non-document subresources may be blocked; they cannot expand top-level navigation authority.

Source access is authorized only by a future explicit blind-review execution instruction, not by this plan or a manifest.

## 10. Environment attestation schema

Design-only identifier:

```text
environment_attestation_schema_id=DMSV_ENV_ATTEST_SCHEMA@v1
environment_attestation_created=false
```

Required fields:

```text
attestation_id
attestation_schema_version
workspace_id
workspace_creation_method
isolated_context
inherited_history
main_project_filesystem_access
allowed_file_inventory
allowed_file_inventory_sha256
allowed_input_set_sha256
excluded_input_set_sha256
excluded_artifact_access_count
filesystem_policy_id_and_hash
tool_policy_id_and_hash
network_policy_id_and_hash
connector_allowlist
browser_profile_ephemeral
browser_history_empty_at_start
browser_cache_empty_at_start
credential_store_available
general_web_search_enabled
exact_official_URL_access_only
audit_log_path_and_id
audit_log_append_only
audit_log_completeness
workspace_start_date
workspace_start_time
workspace_start_timezone
workspace_end_date
workspace_end_time
workspace_end_timezone
unsupported_time_precision_value=UNKNOWN_NOT_RECORDED
result_frozen_before_comparison
control_review_status
canonical_sha256
raw_sha256
independent_review_status
```

Unsupported time precision is never inferred. The effective project timezone is `Asia/Singapore`; if an exact time or UTC instant is not auditable, the time field is `UNKNOWN_NOT_RECORDED`.

Crossfeed is derived only from control evidence:

```text
review_input_crossfeed=false
IFF
isolated_context=true
AND inherited_history=false
AND main_project_filesystem_access=false
AND allowed_input_set_exact_match=true
AND excluded_artifact_access_count=0
AND log_completeness=complete
AND result_frozen_before_comparison=true
AND control_review_status=PASS
```

If any required term is false or `UNKNOWN`, `reviewer_process_independence=NOT_CONFIRMED`. If excluded content is actually accessed, `reviewer_process_independence=FAILED`. A reviewer assertion without the attestation and log evidence cannot set crossfeed to false.

## 11. Immutable access-log schema

Design-only identifier:

```text
access_log_schema_id=DMSV_EVERY_RESOURCE_OPEN_LOG@v1
access_log_created=false
```

Every local resource open, tool invocation affecting inputs, top-level URL navigation, redirect, block, and artifact write must generate an append-only entry:

```text
log_id
entry_sequence
event_date
event_time
event_timezone
unsupported_time_precision_value
event_type
actor_or_tool_id
resource_type
resource_exact_identifier
resource_sha256_if_local
requested_url_if_network
final_url_if_network
redirect_chain
allowlist_rule_id
allowlist_decision=ALLOW|BLOCK
excluded_content_class_detected
bytes_read_or_written
operation_result
previous_entry_canonical_sha256
entry_canonical_sha256
```

Log-level closure fields:

```text
first_entry_sha256
last_entry_sha256
entry_count
sequence_gap_count
excluded_access_attempt_count
excluded_artifact_access_count
unlogged_resource_detection_result
log_completeness=complete|incomplete|UNKNOWN
reviewer_artifact_freeze_entry_sequence
reviewer_artifact_frozen_raw_sha256
comparison_access_enabled_before_freeze=false
log_canonical_sha256
log_raw_sha256
```

An excluded access attempt is blocked and logged; an actual excluded-content access sets independence to `FAILED`. Any sequence gap, incomplete/unknown log, unlogged open, or freeze-order ambiguity prevents confirmation of independence.

## 12. Blind reviewer artifact schema

Design-only identity:

```text
review_artifact_id_pattern=DMSV_REVIEW_C1A_CAND_0006_<reviewer>@v1
review_artifact_status=DESIGNED_NOT_CREATED
review_artifact_schema=DMSV_BLIND_EXACT_SOURCE_REVIEW_SCHEMA@v1
```

Required sections and fields:

1. Reviewer/tool identity and version; no human verifier identity.
2. Manifest, workspace, policy, environment-attestation, and access-log IDs/hashes.
3. Exact candidate/source/version and identity hashes.
4. Official carrier and exact URL actually accessed.
5. Exact reviewer-level access depth from the closed enum.
6. Field-level identity, metadata, version, methods/system, treatment, excerpt, locator, context, polarity, modality, correction/retraction/EOC, license, and scope findings.
7. Explicit inclusions, exclusions, and unresolved fields with canonical set hash.
8. Access-limit disclosures and any blocked navigation.
9. `no_anchor_comparison_before_freeze=true`.
10. `human_verification=false`.
11. Artifact date/time/timezone using `UNKNOWN_NOT_RECORDED` for unsupported precision.
12. Canonical, raw, and normalized-self identities.
13. Freeze record binding the final bytes to an access-log sequence.

The artifact must not contain a qualification decision, admission decision, anchor comparison, expected answer, or prefilled PASS. Its outcome is determined only from what the blind reviewer directly observes under the allowlist.

## 13. Preflight gate

Before actual manifest creation:

```text
plan_raw_hash_gate=PASS
plan_normalized_self_gate=PASS
plan_independent_review=PASS
formal_amendment_chain_hash_gate=PASS
formal_amendment_independent_review=PASS
candidate_identity_binding_gate=PASS
```

Before workspace creation:

```text
actual_manifest_created_under_separate_authorization=true
actual_manifest_hash_gate=PASS
actual_manifest_independent_review=PASS
neutral_template_hash_gate=PASS
neutral_template_outcome_leak_scan=PASS
allowed_projection_hash_gate=PASS
excluded_set_completeness_review=PASS
workspace_output_path_absent=true
```

Before blind execution:

```text
isolated_workspace_preflight=PASS
environment_attestation_pre_start_gate=PASS
allowed_input_set_exact_match=true
excluded_input_set_hash_match=true
main_project_filesystem_access=false
inherited_history=false
general_web_search_enabled=false
exact_official_URL_access_only=true
user_separate_blind_review_execution_authorization=true
```

Any missing, false, or `UNKNOWN` required term triggers failed-stop.

## 14. Execution contract

The future execution sequence is fixed:

1. Independently review and accept this plan.
2. Separately authorize and create the actual `DMSV_PRIM_C1A_CAND_0006@v1` plus neutral-template and projection artifacts.
3. Independently review the manifest, projections, template, denylist, hashes, and non-disclosure.
4. Separately authorize and create the isolated workspace; run preflight only.
5. Independently review the environment preflight and attestation.
6. Obtain a separate explicit user authorization for blind-review execution.
7. Execute exactly one blind review under manifest v1 and its frozen workspace/policies.
8. Freeze the reviewer artifact and close the access log before any anchor comparison.
9. Independently review the reviewer artifact, environment attestation, access log, freeze order, and identities.
10. Only after that review passes may a separate qualification-comparison planning stage be considered.

```text
blind_review_count_under_this_plan=1
automatic_retry=false
automatic_continuation=false
anchor_comparison_before_freeze=false
```

A failed or inaccessible attempt cannot be silently retried. Any retry requires a new manifest/review-artifact version, a new explicit authorization, and a new independent review.

## 15. Failure, quarantine, and rollback

| Failure | Required action | Forbidden fallback |
|---|---|---|
| Any plan/input/output hash mismatch | failed-stop | alternate output path |
| Manifest leaks outcome-bearing content | invalidate manifest; draft new version | redact in place |
| Workspace contains unallowlisted file | quarantine workspace; no review | ignore file |
| Inherited history/cache/cookie detected | independence not confirmed; rebuild under new authorization | reviewer assertion |
| Excluded content accessed | independence `FAILED`; freeze logs; artifact nonqualifying | continue review |
| Redirect or navigation outside allowlist | block and log | general search |
| Official content unavailable | record exact access result/depth; stop | unofficial mirror |
| Log incomplete, unknown, or sequence-gapped | independence `NOT_CONFIRMED` | reconstruct timestamps |
| Source/version mismatch | stop; no substitution | review related version |
| Secret/credential access attempted | block, quarantine, security review | capture or disclose secret |
| Artifact changed after freeze | invalidate artifact version | overwrite hash |

Rollback is append-only: preserve hashes and logs, mark the affected artifact invalid or quarantined, and require a separately authorized replacement version. No state transition has occurred, so rollback never admits, withdraws, or seals a source.

## 16. Independent-review chain

Required independent reviews are separate artifacts:

```text
IR1=PLAN_SEMANTIC_HASH_AND_NONDISCLOSURE_REVIEW
IR2=MANIFEST_TEMPLATE_PROJECTION_AND_DENYLIST_REVIEW
IR3=WORKSPACE_PREFLIGHT_ENVIRONMENT_AND_POLICY_REVIEW
IR4=BLIND_REVIEW_ARTIFACT_LOG_FREEZE_AND_INDEPENDENCE_REVIEW
```

Each review must bind the exact raw/canonical/normalized identities of its inputs, record reviewer/tool identity, date/time/timezone without invented precision, list unresolved issues, and produce `PASS|FAIL|PENDING`. A reviewer of IR4 cannot rely solely on the blind reviewer's self-attestation.

No qualification comparison may be planned unless IR1–IR4 are all `PASS` and all exact hashes remain unchanged.

## 17. Next-stage ceilings

After this plan is independently accepted, the maximum next stage is only a separately authorized actual manifest/template/projection creation stage:

```text
post_plan_next_stage_ceiling=LightRAG_stage_C1_C_CAND_0006_blind_machine_pre_review_input_manifest_v1_only
post_plan_next_stage_authorized=false
isolated_workspace_creation_authorized=false
blind_review_execution_authorized=false
qualification_comparison_planning_authorized=false
qualification_authorized=false
admission_authorized=false
sealing_authorized=false
automatic_continuation=false
```

The proposed next-stage name is a ceiling, not an instruction or created artifact.

## 18. State unchanged

```text
CAND_0006=SOURCE_PENDING_C
CAND_0006_planning_status=BLIND_REVIEW_PLANNING_CANDIDATE_ONLY
CAND_0006_qualification_status=NOT_QUALIFIED
CAND_0006_admission_status=candidate

current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
human_verification_complete=false
```

No other candidate is in scope. No rights or evidence-role value is assigned or changed by this plan.

## 19. File changes

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1.md`
- MODIFIED: none
- DELETED: none
- Actual manifest, projection, neutral-template file, workspace, attestation, access log, reviewer artifact, qualification, admission, seal, and snapshot created: none

## 20. Raw and normalized-self identity

Embedding final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band after final write.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256. Do not replace schema field names or prefixed provenance fields.

`normalized_self_sha256=1b6248832b771cfaa9c98187e1a61533e542ac6c922d24b7f6749d04d5280d34`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 21. Readiness

```text
blind_rereview_plan_complete=true
plan_independent_review_status=PENDING
actual_pre_review_manifest_created=false
neutral_template_instantiated=false
isolated_workspace_created=false
environment_attestation_created=false
access_log_created=false
blind_review_executed=false
reviewer_artifact_created=false
qualification_comparison_created=false
qualification_created=false
admission_created=false
seal_created=false
snapshot_created=false
ready_for_blind_review_execution=false
```

`ready_for_independent_LightRAG_stage_C1_C_CAND_0006_blind_machine_exact_source_rereview_plan_v1_review_only`
