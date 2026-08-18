# LightRAG Stage C2-A evidence-gap-driven source-discovery batch definition v1

## 1. Stage / scope / hard stop

```text
stage=LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1_only
artifact_type=BOUNDED_SOURCE_DISCOVERY_BATCH_DEFINITION
C2_A=discovery_and_registration_definition
current_C1_batch=CLOSED_AS_BOUNDED_GOVERNANCE_BATCH
effective_next_mainline=OPTION_A_EVIDENCE_GAP_DRIVEN_NEW_SOURCE_BATCH
```

This file defines one prospective source-discovery and registration batch. It does not perform source discovery, search, browsing, download, candidate registration, source/excerpt verification, qualification, admission, sealing, registry freeze, or any downstream data work.

Evidence language:

- `CONFIRMED` means directly measured from the frozen local input bytes or file structure.
- `DESIGN RULE` means a prospective rule frozen for independent review by this definition.
- `HUMAN-ONLY` means a field or decision that Codex cannot populate or assert.
- A registration candidate is metadata only. It is not verified, admitted, sealed, final-core, KB-eligible, or scientifically validated.

Hard stop: stop after creation and read-only static verification of this definition. Actual source discovery requires separate authorization after independent review.

## 2. Frozen input gate

The unique output path was absent before first write. The following local files were read only and their raw SHA-256 identities were recomputed:

| Input | Raw SHA-256 | Gate |
|---|---|---|
| mainline reentry decision v1 | `ffc4bd815aa1cc3cc62ed4fb9d91bd02a1a7d0917d80dcdbaf61d865fd58c8ad` | MATCH |
| decision v1 timezone correction | `6169a01e4164d99d4b1cb07e45723f707f8f41584d6324351c07bd50502aaf8b` | MATCH |
| Stage B dataset/KB audit and extension design v1 | `58d019e6ec097bed7a640b25b056103aa20247e9b24c7206400e8ce3fe18183b` | MATCH |
| Stage B effective correction v2 | `869233a89c4655b5d7b3179de0db05b85d4527231f9716f93e606039e89a5c89` | MATCH |
| Stage B effective correction v3 | `9a61b8d226e6cc7bad5a2844c6236fdab4d1ff8ae6c366ecbd81802b6ee6c103` | MATCH |
| C1-A discovery and registration batch v1 | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | MATCH |
| C1-B excerpt verification v1 | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | MATCH |
| C1-B correction v2 | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | MATCH |
| C1-C pending manifest | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | MATCH |
| five-candidate dual-machine consolidation v2 | `e595d70617e933856683a581220d6f58e01ae39a0000d1aedc395e6e244d6c10` | MATCH |
| CAND_0006 Route D closure v1 | `ef5b09f8eec4bd1939da318bf2ace0316006b14917699671ec979b2e7b7c154e` | MATCH |
| `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | MATCH |
| `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | MATCH |
| `references_v3/source_registry.tsv` | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | MATCH |
| `aquaculture_questions_v3.tsv` | `b95ff221fd79eafbab892248c843ba85d6dec1e1ea48c4ee148c5f6b29b69302` | MATCH |
| historical frozen30 manifest | `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565` | MATCH |
| historical hold7 manifest | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | MATCH |
| historical `aquaculture_knowledge_v3_stats.md` | `cf805685c55a90ae4c5320258298d3dbc22d566bed0b4f580ec054fe60be0679` | MATCH; stale count content |

`aquaculture_knowledge_v3_stats.md` records an older 72-triple/10-path state. Current counts below are recomputed from the current triples and paths bytes; the stale stats artifact is not a count authority.

```text
frozen_input_gate=PASS
output_absent_at_entry=true
effective_decision_timezone=Asia/Singapore
network_accessed=false
source_accessed=false
model_or_API_called=false
```

## 3. Current source / KB baseline

| Asset | Confirmed current structure | Consequence for C2-A |
|---|---|---|
| source registry | 13 columns; 0 data rows | no formally resolvable admitted source exists |
| triples v3 | 78 rows; 53 `verified=yes`; 25 `needs_review`; 24 distinct source IDs | source discovery must address provenance and quality debt before KB promotion |
| needs-review source clusters | 25 rows map to 8 distinct source IDs | source-ID count is not candidate count and does not prove eight sources exist |
| reasoning paths v3 | 13 paths; 7 `fully_supported=yes`; 6 `partial` | six missing-edge groups require direct-source coverage or later retirement/development-only decisions |
| questions v3 | 15 calibration rows; 15/15 `required_triple_ids=TBD`; 15/15 `required_path_ids=TBD` | questions cannot define source demand by themselves |
| frozen30 | 30 historical rows | development/failure-taxonomy evidence only |
| hold7 | 7 historical rows; exact historical pressure subset | repeated-use diagnostic only; not independent model-selection/final evidence |
| current admitted/sealed set | 0 admitted; 0 sealed | no current candidate can be silently reused as admitted evidence |

The 25 `needs_review` triples are distributed as follows:

| Current topic label | Needs-review rows | Distinct current source-ID labels | Related discovery need |
|---|---:|---:|---|
| nitrite risk | 7 | 2 | nitrite–feeding behavior–feeding-safety direct evidence |
| low temperature and feeding decline | 4 | 1 | appetite decline, residual feed, and bounded recovery evidence |
| post-aeration small trial feeding | 3 | 1 | direct post-stress observation/recovery evidence |
| pH–temperature–ammonia interaction | 2 | 1 shared with multifactor group | bounded interaction evidence |
| multifactor compound stress | 7 | 3 including the shared interaction source label | conflict, missingness, and recovery-timing evidence |
| evidence traceability | 2 | 1 | provenance/directness and missing-edge honesty |
| **Total** | **25** | **8 distinct across all rows** | quality debt, not an automatic eight-candidate quota |

The six partial paths and their frozen missing-edge classes are:

| Path | Missing-edge class |
|---|---|
| `PV3_003` | verified direct nitrite–feeding-behavior–feeding-safety evidence |
| `PV3_004` | low-temperature feeding decline, residual feed, and gradual recovery versus immediate restoration |
| `PV3_005` | feeding/residual-feed decomposition to oxygen-demand pressure |
| `PV3_006` | pH/ammonia/temperature interaction strength and feeding-recovery timing |
| `PV3_009` | multifactor compound stress to specific feeding-recovery timing |
| `PV3_010` | human confirmation of methodology/scoring-boundary applicability |

No source-discovery candidate is created by listing these gaps.

## 4. Evidence-gap matrix

Topic labels are demand dimensions, not candidate slots. One source may cover multiple gaps; one critical gap may require multiple independent sources; one source cannot alone close a critical numerical, causal, conflict, or safety claim.

| Gap ID | Required gap | Current evidence signal | Discovery objective | Disallowed shortcut |
|---|---|---|---|---|
| `T05` | feeding behavior, appetite, post-stress recovery | no current Stage B mapped admitted coverage; needs-review groups and `PV3_003`–`PV3_006`, `PV3_009` expose direct-edge gaps | official full-text, directly locatable evidence connecting observations, stress context, appetite/residual feed, and bounded recovery in pond or RAS | abstract-only appetite statement; automatic feeding instruction; universal recovery threshold |
| `T07` | conflicting evidence, missing information, temporal boundaries | no current mapped admitted coverage; multifactor and path gaps remain unresolved | sources that explicitly preserve conflicting observations, missing measurement limits, time order, lag, and non-closure | treating absence of observation as negative evidence; collapsing conflict to one cause |
| `T08` | source directness and evidence traceability | 2 current triples, both `needs_review`; empty registry | official carriers with stable identity, exact locator, version chain, rights, and claim-to-carrier traceability | search snippets, secondary retellings, untraceable web text |
| `T09` | automatic-control, dosage, threshold, and equipment-start/stop boundaries | no current mapped admitted triples or paths | authoritative evidence for bounded safety context, uncertainty, human review, and the distinction between explanation and operational control | creating a dose, fixed threshold, control law, equipment trigger, or production instruction |
| `T10` | scope, uncertainty, and human review | only 2 current mapped triples; no admitted source | direct scope evidence for species, life stage, production system, geography/climate, duration, uncertainty, and human/onsite review | extrapolation across species/system/stage; filling UNKNOWN by inference |
| `QD25` | current 25 `needs_review` triples | 8 source-ID labels; zero registry rows | find eligible sources that can later verify, revise, development-limit, or retire these records | converting current labels to admitted sources or counting one label as one candidate |
| `MP06` | six partial-path missing-edge groups | six path-level gaps listed above | locate direct carriers for missing edges or preserve a later explicit development-only/retire decision | marking a path fully supported because its IDs close internally |
| `SYS` | pond and RAS | both are frozen experiment systems; admitted coverage is zero | ensure the eligible pool includes explicit pond scope and explicit RAS scope | treating generic tanks, cages, raceways, or laboratory systems as pond/RAS |

Gap priority:

```text
priority_1=T05,T07,T09
priority_2=T08,T10
priority_3=QD25,MP06 crosswalk closure
mandatory_system_scope=pond_and_RAS
topic_count_is_candidate_count=false
```

T05/T07/T09 receive the first priority because current Stage B mapping records zero direct triple coverage for their corresponding strata and they are central to feeding interpretation, missing/conflict honesty, and safety-boundary behavior. T08/T10 are mandatory provenance and scope controls even when they overlap other sources.

## 5. Source-type priority

Every source, regardless of type, must first satisfy the hard carrier attributes: directly obtainable official full text; stable formal identity/version; explicit rights/use status; exact claim locator feasibility; and checkable correction/retraction/EOC state.

| Rank | Eligible source type | Preferred use | Boundary |
|---|---|---|---|
| `S1` | `peer_reviewed_article`, primary research, official publisher or clearly identified official/institutional full-text version | T05, T07, mechanistic/observational QD25 and MP06 gaps in pond/RAS | primary does not imply truth, admission, independence, or U12 closure |
| `S2` | `FAO_government_or_official_authority` | T08–T10, scope, monitoring limitations, human review, system terminology | authority status does not permit invented operational thresholds |
| `S3` | `standard_or_guideline` from the issuing body | T08–T10, versioned terminology, safety and human-handoff boundaries | catalogue metadata alone is insufficient; exact applicable text and version must later be verified |
| `S4` | `university_extension` from the issuing university | bounded pond/RAS interpretation and practitioner-facing scope | cannot replace primary evidence for a scored mechanistic claim when direct primary evidence is required |
| `S5` | `textbook_or_monograph` with stable edition and rights/use clarity | background taxonomy or established context | not preferred for current direct missing-edge closure |

Lower priority or early rejection:

- abstract-only carriers;
- non-official reposts, mirrors, aggregators, or cached copies;
- secondary retellings;
- unclear version, DOI/standard identity, rights, correction status, or claim carrier;
- search-result snippets or index-only summaries;
- sources unrelated to the frozen gap matrix;
- sources whose use requires a bespoke browser, proxy, broker, sandbox, credential flow, or candidate-specific security stack.

No source-type rank overrides the hard eligibility and human-authority gates.

## 6. Batch-size rationale

```text
registration_slot_cap=14
eligible_candidate_cap=8
registration_slots_are_immutable=true
one_identity_per_slot=true
rejected_slot_backfill=false
eligible_cap_backfill=false
long_term_source_target_used_as_single_batch_cap=false
```

Rationale:

1. The prior C1-A batch used 10 slots, registered 9 identities, and produced 5 A-eligible identities: an observed eligible yield of 5/10 slots, not a guaranteed future rate.
2. The prior five eligible identities required 36 recorded verification minutes in C1-B, median 7 per identity, and 26 recorded C-stage assessment minutes, median 5. These are historical active-time estimates, not promises.
3. A 14-slot cap is large enough to test the five high-priority gap dimensions and both pond/RAS systems while permitting multi-gap sources and early rejections.
4. An 8-eligible cap bounds the next verification and human-decision surface. If prior medians happened to hold, the nominal indicator would be 14 discovery minutes plus `8 × (7 + 5) = 96` later-stage minutes, or 110 minutes before independent-review overhead. This arithmetic is a workload reference only and is not an execution budget or authorization.
5. The later CAND_0006 branch demonstrated that one candidate can cause disproportionate infrastructure work. This batch therefore rejects any candidate requiring bespoke security infrastructure instead of enlarging the batch.
6. The Stage B 60–100 admitted-source range is a long-horizon, pending-approval feasibility envelope. It is expressly not a single-batch target.

The batch may close with fewer than 14 registered identities and fewer than 8 eligible candidates. Quality, traceability, and gap relevance override filling the caps.

## 7. Candidate eligibility

A future C2-A execution may mark a metadata record `C2A_ELIGIBLE_FOR_C2B_REVIEW` only when every hard condition below is supported by directly observed official metadata. This is a registration eligibility state, not verification or admission.

| Gate | Required condition |
|---|---|
| gap binding | at least one primary `gap_id` from Section 4; optional secondary gap IDs; claim family stated |
| system binding | biological/management claims explicitly concern pond, RAS, or both; system-general T08/T09 authority may be retained only with a bounded background/boundary role |
| source type | one allowed Section 5 controlled type |
| official carrier | official full text appears directly obtainable without bypass or bespoke infrastructure |
| identity | stable title/issuing body, author/organization, year, DOI/standard/formal identifier, and version |
| rights/use | explicit, reviewable rights/use evidence; no inference from open visibility |
| locator feasibility | expected claim carrier can later be bound to section, table, figure, page, clause, or equivalent exact locator |
| integrity state | correction, retraction, expression-of-concern, supersession, and version status are checkable |
| scope | species, life stage, system, duration/time, geography/climate where applicable are explicit or safely bounded |
| duplicate relation | no duplicate identity; version/correction relation to any known record is explicit |
| cost boundary | no new browser/proxy/broker/credential/security infrastructure is required |

Prospective registration fields:

```text
slot_id
candidate_id
candidate_version
title
author_or_issuing_organization
year
source_type
formal_identifier
official_carrier_locator
official_full_text_availability
rights_use_metadata
version_status
correction_retraction_EOC_status
primary_gap_id
secondary_gap_ids
claim_family
species_scope
production_system_scope
life_stage_scope
temporal_scope
expected_exact_locator_type
duplicate_or_version_relation
early_gate_result
early_gate_reason
candidate_identity_raw_sha256
```

No field may contain a fabricated human identity, verification conclusion, admission decision, final-core decision, or source-content claim.

## 8. Early rejection gates

The following are terminal early-rejection conditions for a slot:

1. official full text is unavailable or only an abstract/index/search snippet is directly obtainable;
2. the available carrier is a non-official repost, mirror, cache, or unverified copy;
3. formal identity or exact version cannot be confirmed;
4. rights/use status is absent, ambiguous, or inferred only from visibility;
5. correction/retraction/EOC/supersession status cannot be checked;
6. an exact claim carrier is not locatable at section/table/figure/page/clause or equivalent level;
7. the source does not bind to at least one frozen gap;
8. biological/management scope cannot be tied to pond/RAS, unless the source has an explicitly bounded T08/T09 system-general role;
9. the source is a disallowed final-core type or a secondary retelling where a direct source is required;
10. identity is duplicate and adds no distinct version/correction relation or independent evidence;
11. access requires paywall bypass, credential discovery, environment secrets, a general browser/proxy/broker stack, or candidate-specific infrastructure;
12. processing the candidate would reopen CAND_0006 Route A or a functionally equivalent reviewer-infrastructure branch;
13. per-candidate governance effort is no longer proportionate to its mapped gap benefit;
14. 14 registration slots or 8 eligible candidates have already been reached.

Fail-closed slot outcomes:

```text
C2A_ELIGIBLE_FOR_C2B_REVIEW
C2A_REJECTED_EARLY
C2A_UNFILLED_NO_ELIGIBLE_DISCOVERY
C2A_NOT_OPENED_CAP_REACHED
```

These are prospective C2-A batch outcomes only. None is an admission-status enum. A rejected or unfilled slot is frozen without same-slot replacement; discovery may proceed only to the next unopened slot while both caps remain open.

## 9. Topic / system coverage

Every eligible candidate carries one primary gap and zero or more secondary gaps. Coverage is computed from the multi-label ledger, never from the number of topics.

Coverage requirements at future C2-A batch closure:

1. T05, T07, T08, T09, and T10 each have either at least one eligible candidate binding or an explicit `NO_ELIGIBLE_DISCOVERY_WITHIN_CAP` shortfall.
2. QD25 records which of the eight current needs-review source-ID clusters each candidate may later address; no automatic one-to-one mapping is allowed.
3. MP06 records which path missing-edge class each candidate may later address; a candidate does not make a path fully supported.
4. The eligible pool contains explicit pond coverage and explicit RAS coverage, or the missing system is recorded as a blocking coverage shortfall.
5. A source labelled `both` must contain direct, locatable scope for both systems; generic aquaculture language is not `both`.
6. Controlled tanks, cages, raceways, biofloc, or other systems are not relabelled as pond/RAS. A comparison involving RAS may count only for the explicitly supported RAS part.
7. No topic or system shortfall permits slot-cap expansion, weak-source inclusion, or same-slot backfill.

```text
pond_coverage_required=true
RAS_coverage_required=true
exact_pond_RAS_numeric_quota=NOT_FROZEN
critical_claim_single_source_closure_allowed=false
coverage_shortfall_must_be_reported=true
coverage_shortfall_expands_cap=false
```

## 10. Human authority

The following fields and decisions are `HUMAN-ONLY`:

| Human-only field | Earliest stage | Authorized role | Codex boundary |
|---|---|---|---|
| `researcher_verifier_id` and verification sign-off | C2-B | designated researcher verifier | cannot impersonate, infer identity, or mark verification complete |
| `evidence_role_decision` | C2-B/C2-C | project lead or designated researcher | cannot assign final evidence role or scientific sufficiency |
| `admission_authority_id` / `researcher_admitter_id` | C2-C | recorded admission authority | cannot admit, reject as a source-state transition, or sign an event |
| `source_custodian_id` | C2-C/C2-D | designated source custodian | cannot claim custody or create a human seal |
| `rights_enum_confirmation` | C2-C | designated researcher/rights authority | cannot convert metadata into the project’s final rights enum |
| `final_core_eligibility` | C2-C/C2-D | project lead or designated researcher | cannot mark final-core true or imply domain truth |

Until a named authorized human completes a field, its value remains:

```text
UNKNOWN_NOT_RECORDED
```

Codex may later, under separate authorization, transcribe metadata or prepare candidate drafts. It may not fill a human identity, approve its own draft, decide scientific truth, assign admission authority, confirm rights enums, or set final-core eligibility.

## 11. C2-A / C2-B / C2-C / C2-D boundaries

```text
C2_A=discovery_and_registration_definition
C2_B=exact_source_and_excerpt_verification
C2_C=human_authorized_admission
C2_D=sealing_and_registry_freeze
```

| Stage | Permitted role after separate authorization | Mandatory stop artifact | Explicitly not created by that stage |
|---|---|---|---|
| C2-A | define and, only under a later execution authorization, populate bounded metadata registration slots | frozen candidate/rejection/coverage manifest | source excerpts, verification PASS, qualification, admission, sealing, registry row |
| C2-B | inspect exact official source/version; bind source bytes, excerpt, claim, locator, scope, rights evidence, and correction state | independently reviewable exact-source/excerpt verification package | automatic qualification, admission, sealing, final-core status |
| C2-C | named human authority completes verification/evidence role/rights enum and makes an admission decision | signed/identified admission or pending/rejection transition record | automatic sealing, registry freeze, final-test use |
| C2-D | named custodian freezes admitted source bytes/identity, seal record, registry rows, and inventory | sealed source snapshot plus registry freeze and hashes | KB expansion, question generation, model execution |

Hard transition rules:

```text
qualification_implies_admission=false
verification_implies_admission=false
admission_implies_sealing=false
sealing_implies_final_core=false
stage_transition_is_automatic=false
independent_review_required_before_next_stage=true
```

This definition does not merge or execute any of the four stages.

## 12. Outputs and hashes

### 12.1 Sole current output

The only output of this stage is:

`results_v3/min_exec_v1/min_exec_v1_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1.md`

Its final raw SHA-256 is reported out of band after the final write because embedding a file’s own final raw identity in the same bytes is circular.

### 12.2 Prospective later artifacts

No artifact below is created now. A later authorized C2-A execution must freeze:

- exactly 14 or fewer ordered slot records;
- one candidate identity or terminal no-candidate result per opened slot;
- `candidate_identity_raw_sha256` for each eligible identity;
- bibliographic/formal-identity field hash;
- row raw hash for every slot outcome;
- canonical sorted manifest hash;
- gap/system coverage-ledger hash;
- counts for opened, eligible, rejected, unfilled, and cap-not-opened slots;
- exact created/modified-file inventory.

Later C2-B may create only after authorization:

- exact source-byte hash;
- exact excerpt-byte hash;
- locator/scope/rights/version/correction binding hashes;
- verification package raw hash.

Later C2-C may create only after human authorization:

- human decision-record raw hash;
- admission/pending/rejection transition identity;
- human-role and rights-enum bindings.

Later C2-D may create only after custodian authorization:

- sealed source-snapshot raw hash;
- seal-event hash;
- source-registry freeze raw hash;
- parent/child inventory hash.

No later hash or output path is fabricated in this definition.

## 13. Stop conditions

### 13.1 Candidate-level stop

Stop and freeze the slot as rejected or unfilled when:

- official full text cannot be obtained directly;
- version, DOI/formal identity, or rights/use cannot be confirmed;
- correction/retraction/EOC/supersession status is unclear;
- claim-carrier locator is insufficient;
- source scope is irrelevant or cannot be bounded;
- a non-official mirror, abstract-only text, or search snippet would be required;
- candidate cost exceeds its expected gap benefit;
- CAND_0006 Route A or equivalent infrastructure would need to reopen;
- a general browser/proxy/broker or secret-bearing access path would be needed.

### 13.2 Batch-level stop

Stop the batch without scope expansion when:

```text
opened_registration_slots=14
OR eligible_candidates=8
OR governance_cost_exceeds_gap_benefit=true
OR compliant_direct_source_route_unavailable=true
OR prohibited_infrastructure_dependency_detected=true
OR frozen_input_identity_mismatch=true
```

At batch stop:

- do not add slots;
- do not weaken source, rights, locator, version, system, or human-authority gates;
- do not replace rejected identities within their slots;
- do not treat a coverage shortfall as permission to continue;
- record unresolved gaps and hand the frozen manifest to independent review.

## 14. Stage C dependency

This batch addresses only the first dependency in the frozen mainline:

```text
C2_A bounded candidate registry
  -> C2_B exact-source/excerpt verification
  -> C2_C human-authorized admission
  -> C2_D sealing and source-registry freeze
  -> source-bound triple/path work
  -> isolated question-pool and split work
  -> Stage_C freeze
  -> Stage_D readiness review
```

The batch is useful only if it supplies traceable candidates for the formal three-path experiment’s common evidence foundation. It does not itself make the KB or question corpus ready.

Entry to source-bound KB work requires a nonzero, reviewed, admitted, sealed, and frozen registry with no orphan final-evidence IDs. Entry to question construction additionally requires a frozen source-bound KB. Historical hold7/frozen30 remain development/diagnostic only throughout.

```text
Stage_C_completion_status=NOT_COMPLETE
Stage_D_final_model_selection_ready=false
```

## 15. State unchanged

```text
current_C1_batch=CLOSED_AS_BOUNDED_GOVERNANCE_BATCH
effective_next_mainline=OPTION_A_EVIDENCE_GAP_DRIVEN_NEW_SOURCE_BATCH
N_admitted_effective=0
N_sealed=0
source_registry_data_rows=0
five_candidate_batch_pending=5
CAND_0006=SOURCE_PENDING_C
CAND_0006_dual_machine_pilot=CLOSED_FAIL_CLOSED
route_A_status=BLOCKED
route_A_code_status=NON_EXECUTABLE_NOT_AUTHORIZED
Route_A_modules_validated=false
Route_A_modules_production_ready=false
actual_new_candidate_count=0
actual_source_discovery_executed=false
```

This definition changes no candidate, source, registry, KB, question, split, or experiment state.

## 16. Prohibited actions

No internet search, source access, PDF/HTML download, browser operation, model/API call, candidate registration, source-registry write, verification, qualification, admission, sealing, snapshot, KB/question/triple/path/tag modification, access-log append, Route A reopening, broker/validator/adapter/helper creation, full hold, baseline, manual scoring, or experiment was performed.

No `.env`, key, token, credential, endpoint, `base_url`, cookie, browser state, or secret was read or disclosed.

```text
network_accessed=false
source_accessed=false
PDF_or_webpage_downloaded=false
model_or_API_called=false
new_candidate_registered=false
source_registry_modified=false
admission_created=false
sealing_created=false
KB_or_question_data_modified=false
experiment_executed=false
```

## 17. File changes

```text
created_file_count=1
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1.md
existing_file_modified_count=0
existing_file_deleted_count=0
extra_artifact_created_count=0
next_stage_started=false
```

## 18. Identity / readiness

```text
batch_definition_status=READY_FOR_INDEPENDENT_REVIEW
registration_slot_cap=14
eligible_candidate_cap=8
actual_discovery_authorized=false
actual_discovery_executed=false
readiness=ready_for_independent_LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1_review_only
```

`ready_for_independent_LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1_review_only`
