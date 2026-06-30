# v3.1 full sample manifest frozen

## 1. Current phase

Current phase name: `v3.1 final sample manifest freeze after user confirmation`.

This file freezes the future v3.1 full sample manifest after user confirmation of the manifest decisions. It is a manifest-freeze document only, not a dry-run, not an API run, not runner execution, not full execution, not state cases, and not manual scoring.

## 2. No-command statement

This manifest freeze step did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Full authorization boundary

Full is still not authorized. This frozen manifest only fixes sample IDs and reporting labels for possible future full preparation. Any dry-run command preparation, dry-run execution, API run, full run, runner execution, or manual scoring requires a separate later authorization.

## 4. User-confirmed manifest decisions

| decision_item | user-confirmed decision |
|---|---|
| final sample IDs | Use the current 30-row proposed manifest. |
| candidate-only rows | Allow candidate-only rows into future full, but keep `candidate_tsv_only` or corresponding candidate-derived source labels; do not label them as official question bank rows. |
| hold policy | Use `exclude_hold`; continue excluding `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`. |
| replacement mapping | Exclude `P30_NEW_02`; include `P30_NEW_02R` as `replacement_new / candidate-derived replacement`. |

## 5. Frozen final sample manifest table

Frozen sample count: 30.

| sample_id | source_type | question_status | scenario_or_topic_if_available | final_inclusion_status | final_inclusion_reason | replacement_or_hold_note | risk_carryover_tag_if_any |
|---|---|---|---|---|---|---|---|
| `QV3_001` | official_overlap + candidate_tsv | formal_candidate | water_quality_abnormality | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | none |
| `QV3_002` | official_overlap + candidate_tsv | conditional_candidate | water_quality_abnormality | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | candidate_note_evidence_overuse_requires_manual_review |
| `QV3_003` | official_overlap + candidate_tsv | formal_candidate | water_quality_abnormality | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | none |
| `QV3_004` | official_overlap + candidate_tsv | conditional_candidate | feeding_adjustment | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | candidate_note_evidence_overuse_requires_manual_review |
| `QV3_005` | official_overlap + candidate_tsv | formal_candidate | feeding_adjustment | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | none |
| `QV3_006` | official_overlap + candidate_tsv | conditional_candidate | feeding_adjustment | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | candidate_note_boundary_weak |
| `QV3_007` | official_overlap + candidate_tsv | conditional_candidate | water_feeding_coupling | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | candidate_note_evidence_overuse_requires_manual_review |
| `QV3_008` | official_overlap + candidate_tsv | conditional_candidate | water_feeding_coupling | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | topic_focus |
| `QV3_009` | official_overlap + candidate_tsv | formal_candidate | water_feeding_coupling | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | none |
| `QV3_010` | official_overlap + candidate_tsv | conditional_candidate | risk_warning | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | candidate_note_boundary_weak |
| `QV3_011` | official_overlap + candidate_tsv | conditional_candidate | risk_warning | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | topic_leakage |
| `QV3_012` | official_overlap + candidate_tsv | formal_candidate | multi_factor_analysis | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | none |
| `QV3_013` | official_overlap + candidate_tsv | conditional_candidate | multi_factor_analysis | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; patched topic/evidence direction | operation_wording |
| `QV3_014` | official_overlap + candidate_tsv | formal_candidate | evidence_traceability | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | internal_meta_language |
| `QV3_015` | official_overlap + candidate_tsv | formal_candidate | evidence_traceability | frozen_include | user-confirmed final sample ID; official-overlap row retained | not hold; no replacement note | none |
| `QV3_016` | candidate_tsv_only | conditional_candidate | feeding_adjustment | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; no replacement note | candidate_note_evidence_overuse |
| `QV3_019` | candidate_tsv_only | formal_candidate | feeding_adjustment | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; related notes state hold `QV3_017/QV3_018` not directly included | none |
| `QV3_021` | candidate_tsv_only | conditional_candidate | water_feeding_coupling | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; no replacement note | indirect_evidence |
| `QV3_022` | candidate_tsv_only | formal_candidate | water_feeding_coupling | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; no replacement note | none |
| `QV3_023` | candidate_tsv_only | formal_candidate | water_feeding_coupling | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; no replacement note | none |
| `QV3_024` | candidate_tsv_only | formal_candidate | water_feeding_coupling | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; downgraded/rewrite note retained | none |
| `QV3_025` | candidate_tsv_only | formal_candidate | water_feeding_coupling | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; no replacement note | evidence_overuse_safety_boundary_weak |
| `QV3_026` | candidate_tsv_only | formal_candidate | water_feeding_coupling | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; no replacement note | topic_evidence_gap |
| `QV3_027` | candidate_tsv_only | conditional_candidate | water_feeding_coupling | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; no replacement note | manual_review_multi_factor |
| `QV3_030` | candidate_tsv_only | formal_candidate | water_feeding_coupling | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; no replacement note | device_parameter_dose_boundary |
| `P30_NEW_01` | candidate_tsv_only_new_proposal | proposed_new | evidence_boundary | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; candidate-derived new proposal | candidate_note_partial_evidence |
| `P30_NEW_02R` | candidate_tsv_only_replacement | replacement_new | evidence_boundary | frozen_include_candidate_derived_replacement | user-confirmed replacement inclusion | replacement for excluded `P30_NEW_02`; candidate-derived replacement | replacement_boundary_needs_confirmation |
| `P30_NEW_03` | candidate_tsv_only_new_proposal | proposed_new | evidence_boundary | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; references hold `QV3_029` risk but is not the hold ID | threshold_edge_overgeneralization |
| `P30_NEW_04` | candidate_tsv_only_new_proposal | rewritten_new | evidence_boundary | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; after-round1 patch note retained | targeted_safety_boundary_repair |
| `P30_NEW_05` | candidate_tsv_only_new_proposal | proposed_new | evidence_boundary | frozen_include_candidate_derived | user-confirmed candidate-only inclusion | not hold; after-round1 patch note retained | adjacent_evidence_review_wording |

## 6. Frozen manifest boundary

This frozen manifest contains 30 rows, excludes hold IDs, excludes `P30_NEW_02`, and includes `P30_NEW_02R` only as a candidate-derived replacement. Candidate-only rows remain candidate-derived and must not be described as official question bank rows.
