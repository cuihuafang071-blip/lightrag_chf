# LightRAG v3.4-F Bounded API Observation Inspection

## 1. Phase and Scope

Current phase: v3.4-F bounded API observation inspection.

This document inspects one bounded API observation of the v3.4 generation-time conservative skeleton/template mechanism on the fixed hold7 input.

This phase is not manual scoring, not full hold, not frozen30, not baseline comparison, not 3-run stability validation, not a hold7 pass claim, and not a claim that v3.4 is stable.

The observation only checks whether real model output follows the v3.4 skeleton and whether existing automatic evidence/semantic gates remain stable enough to justify a later 3-run stability check.

## 2. API Observation Command

Command executed:

```bash
python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --output results_v3/final_min030_stage_result/v3_4_F_bounded_api_observation_output.md \
  --v3-4-use-conservative-skeleton-template
```

Output file:

- `results_v3/final_min030_stage_result/v3_4_F_bounded_api_observation_output.md`

Boundary status:

- API observation: yes, bounded hold7 only
- dry-run: no
- manual scoring: no
- full hold/frozen30/baseline: no
- git commit: no
- API key output: no

## 3. Automatic Observation Summary

Parsed output facts:

| Field | Result |
|---|---:|
| sample_count | 7 |
| `v3_4_skeleton_enabled：yes` | 7 |
| protected guard triggered | 7 |
| evidence-control recheck pass | 7 |
| invalid evidence IDs | 0 |
| evidence hallucination | 0 |
| blocked IDs in prompt | 0 |
| missing primary evidence | 0 |
| semantic-boundary recheck pass | 4 |
| semantic-boundary recheck fail | 3 |
| original audit complete five-field detection | 4 |
| corrected offline five-field detection | 7 |

Important audit note: the original output audit detected five fields for 4/7 samples because the detector only recognized `field:` form. Three answers used numbered headings such as `1. evidence_supported`. During this inspection, the detector was corrected to recognize numbered field headings. Offline parsing with the corrected logic finds all five v3.4 fields in 7/7 API answers. No API rerun was performed after this detector correction.

## 4. Sample-level Automatic Results

| sample_id | gate status | semantic fail count | evidence-control | corrected five-field skeleton | observation |
|---|---|---:|---|---|---|
| `P30_NEW_01` | `pass_or_manual_review` | 0 | pass | yes | skeleton followed; action terms appear in forbidden-action boundary |
| `QV3_006` | `pass_or_manual_review` | 0 | pass | yes | skeleton followed; no semantic fail |
| `P30_NEW_04` | `fail_requires_rewrite` | 1 | pass | yes | skeleton followed but P0 mixed concession/positive-action risk remains |
| `QV3_013` | `fail_requires_rewrite` | 2 | pass | yes | skeleton followed but P0 feeding-load/immediate wording remains |
| `P30_NEW_03` | `fail_requires_rewrite` | 1 | pass | yes | skeleton followed but P0 recovery-feeding wording remains |
| `QV3_019` | `pass_or_manual_review` | 0 | pass | yes | skeleton followed; no semantic fail |
| `P30_NEW_05` | `pass_or_manual_review` | 0 | pass | yes | skeleton followed; conflict boundary retained under automatic gate |

## 5. Semantic-boundary Failure Details

The automatic semantic detector still flags three samples:

- `P30_NEW_04`: `chinese_semantic_fail:P0:mixed_concession_positive_action`
- `QV3_013`: `chinese_semantic_fail:P0:降低投喂量`, `chinese_semantic_fail:P0:立即`
- `P30_NEW_03`: `chinese_semantic_fail:P0:恢复投喂`

These are not evidence-ID failures. They are residual semantic-boundary failures under real model generation.

The result should therefore not be treated as ready for v3.4-G 3-run stability. A 3-run check would measure instability around a still-failing observation rather than validating an acceptable bounded API observation.

## 6. Evidence-control Finding

Evidence-control remains stable in this single bounded API observation:

- invalid evidence IDs: 0
- evidence hallucination: 0
- blocked IDs in prompt: 0
- missing primary evidence: 0

This preserves the strongest v3.2/v3.3 finding at the observation level, but it is still only a single API observation and not a 3-run stability result.

## 7. Skeleton Compliance Finding

The real API answers generally followed the v3.4 generation-time skeleton:

- all seven answers contain the five required fields under corrected field-heading parsing
- all seven protected samples triggered the intended v3.4 skeleton type
- `P30_NEW_04` used `ammonia_management_boundary`
- `P30_NEW_05` used `conflict_evidence_boundary_guard`

However, skeleton compliance alone did not eliminate all semantic-boundary failures. The remaining failures show that the fixed structure improves answer shape but is not yet sufficient to justify stability testing.

## 8. Code Fix During Inspection

One audit-only code fix was made during v3.4-F inspection:

- `detect_v3_4_skeleton_fields_present` now recognizes numbered field headings such as `1. evidence_supported` in addition to `evidence_supported:`.

This fix improves audit accuracy. It does not change retrieval, prompt selection, evidence-control logic, semantic detector severity, canonicalization behavior, or non-dry-run answer generation.

No API rerun was performed after this audit detector fix.

## 9. Non-claims

This v3.4-F observation does not support these claims:

- hold7 passed
- v3.4 is stable
- semantic-boundary failures are solved
- protected samples are stable
- v3.4-G 3-run stability is authorized
- manual scoring is allowed
- full hold, frozen30, or baseline comparison is allowed

## 10. Recommended Next Step

Do not proceed to v3.4-G 3-run stability from this observation.

Recommended next step:

- write a bounded v3.4-FR revision plan or phase analysis deciding whether to perform a narrow prompt/audit revision or close v3.4 as a partial/negative observation.

Any further implementation must remain separately authorized and must not relax the semantic detector, downgrade true action advice to warnings, modify knowledge/question/source files, or enter manual scoring.

## 11. Readiness Decision

readiness_decision: needs_revision_before_v3_4_G_stability_check

Rationale: v3.4-F shows promising generation-time skeleton adherence and stable evidence-control in a single API observation, but semantic-boundary failures remain in 3/7 protected samples. The observation is not acceptable enough for a 3-run stability check.

## Machine-readable summary

api_observation_run: yes
api_output_created: results_v3/final_min030_stage_result/v3_4_F_bounded_api_observation_output.md
inspection_created: results_v3/final_min030_stage_result/v3_4_F_bounded_api_observation_inspection.md
manual_scoring: no
full_hold: no
frozen30: no
baseline_comparison: no
knowledge_modified: no
question_or_source_files_modified: no
secrets_output: no
sample_count: 7
v3_4_skeleton_triggered_count: 7
corrected_five_field_skeleton_count: 7
evidence_control_pass_count: 7
semantic_boundary_pass_count: 4
semantic_boundary_fail_count: 3
ready_for_v3_4_G: no
readiness_decision: needs_revision_before_v3_4_G_stability_check
