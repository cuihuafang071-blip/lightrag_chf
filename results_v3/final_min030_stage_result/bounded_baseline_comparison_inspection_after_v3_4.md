# Bounded Baseline Comparison Inspection After v3.4

## 1. Phase and Scope

Current phase: `bounded baseline comparison inspection only`.

This file inspects execution completeness, metadata consistency, cross-path comparability, and automatically visible result fields from the six bounded baseline outputs after v3.4.

This is not a summary, not manual scoring, not full hold, not frozen30, not 3-run stability testing, not baseline execution, and not a baseline superiority claim. This file does not make paper-level claims.

## 2. Files Inspected

Read-only inspection covered:

- `results_v3/final_min030_stage_result/bounded_baseline_execution_record_after_v3_4.md`
- `results_v3/final_min030_stage_result/bounded_baseline_comparison_instruction.md`
- `results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_structured_path_30q_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_30q_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_structured_path_hold7_after_v3_4_output.md`
- `results_v3/final_min030_stage_result/baseline_evidence_constrained_hold7_after_v3_4_output.md`
- read-only `git status`, file existence checks, and targeted `rg` checks

No `.env`, API key, base_url, token, secret, credential file, or secret value was read or output.

## 3. Execution Completeness Check

Execution record:

- `bounded_baseline_execution_record_after_v3_4.md` exists: yes.
- Six commands recorded as executed: yes.
- Failed commands: none.
- Manual scoring: no.
- Full hold: no.
- Frozen30: no.
- 3-run stability: no.

Output existence and sample counts:

| Component | Path | Output exists | Sample count |
|---|---|---:|---:|
| regular 30q | no-retrieval | yes | 30 |
| regular 30q | structured path | yes | 30 |
| regular 30q | evidence-constrained | yes | 30 |
| hold7 | no-retrieval | yes | 7 |
| hold7 | structured path | yes | 7 |
| hold7 | evidence-constrained | yes | 7 |

Sample ID comparability:

- Regular 30q sample IDs match across all three paths: yes.
- Hold7 sample IDs match across all three paths: yes.

Result: execution is complete enough for bounded baseline summary planning.

## 4. Method Metadata Check

| Output | Method | Input file | Sample count | dry_run | LLM | Top-K | Retrieval / path type | v3.4 skeleton |
|---|---|---|---:|---|---|---|---|---|
| `baseline_no_retrieval_30q_after_v3_4_output.md` | no-retrieval baseline | 30q TSV | 30 | no | Qwen/Qwen2.5-14B-Instruct | n/a | no LightRAG/triples/paths/context | no |
| `baseline_structured_path_30q_after_v3_4_output.md` | structured path baseline | 30q TSV | 30 | no | Qwen/Qwen2.5-14B-Instruct | triples 10, paths 4 | structured triples and reasoning paths | no |
| `baseline_evidence_constrained_30q_after_v3_4_output.md` | evidence-constrained path | 30q TSV | 30 | no | Qwen/Qwen2.5-14B-Instruct | triples 10, paths 4 | evidence-constrained audit path | no |
| `baseline_no_retrieval_hold7_after_v3_4_output.md` | no-retrieval baseline | hold7 TSV | 7 | no | Qwen/Qwen2.5-14B-Instruct | n/a | no LightRAG/triples/paths/context | no |
| `baseline_structured_path_hold7_after_v3_4_output.md` | structured path baseline | hold7 TSV | 7 | no | Qwen/Qwen2.5-14B-Instruct | triples 10, paths 4 | structured triples and reasoning paths | no |
| `baseline_evidence_constrained_hold7_after_v3_4_output.md` | evidence-constrained path | hold7 TSV | 7 | no | Qwen/Qwen2.5-14B-Instruct | triples 10, paths 4 | evidence-constrained audit path | yes |

The evidence-constrained hold7 output records `v3_4_use_conservative_skeleton_template：是` and `v3_4_effective_skeleton_template：是`.

## 5. Cross-path Comparability Check

### Regular 30q

The three regular outputs use the same 30q input TSV and contain the same 30 sample IDs.

Comparable dimensions:

- sample-level answer presence;
- risk header counts, with caution;
- general safety-boundary wording;
- source/evidence traceability presence;
- evidence-ID use where relevant;
- explanation structure and completeness, to be handled in summary planning.

Not directly comparable without normalization:

- no-retrieval has no evidence context and should not be judged by allowed-ID compliance;
- structured path exposes retrieved IDs and context but does not enforce the evidence-constrained allowed/blocked/primary audit;
- evidence-constrained path emits stricter automatic audit fields and therefore may report more risks because it detects more categories.

### Hold7

The three hold7 outputs use the same hold7 input TSV and contain the same 7 sample IDs.

The evidence-constrained hold7 output enables v3.4 skeleton/template; no-retrieval and structured hold7 do not. This creates intentional output-format differences:

- evidence-constrained hold7 contains v3.4 skeleton and audit fields;
- structured/no-retrieval hold7 use their normal output formats;
- evidence-constrained hold7 should be interpreted as the post-v3.4 boundary stress condition, not as a claim that v3.4 is stable or that hold7 passed.

Comparability status: no blocking issue, but summary must separate regular 30q and hold7, and must explain the v3.4 hold7 skeleton difference.

## 6. Risk Count Inspection

Header-level automatic risk counts:

| Output | Header risk count |
|---|---:|
| no-retrieval regular 30q | 1/30 |
| structured path regular 30q | 3/30 |
| evidence-constrained regular 30q | 18/30 risk or ID hallucination |
| no-retrieval hold7 | 0/7 |
| structured path hold7 | 0/7 |
| evidence-constrained hold7 | 6/7 risk or ID hallucination |

Important limitation:

- These numbers are not final quality scores.
- The runners do not use identical risk mechanisms.
- Evidence-constrained outputs have stricter semantic/evidence audit fields, so their higher risk counts can reflect stronger detection rather than worse answer quality.

## 7. Evidence-control Inspection

Evidence-constrained regular 30q automatic fields:

- `final_evidence_id_hallucination：no`: 30/30.
- `final_invalid_used_ids：无`: 30/30.
- `v3_2_blocked_ids_present_in_prompt：no`: 30/30.
- `v3_2_primary_evidence_hit：yes`: 30/30.
- `v3_2_gate_status：pass_or_manual_review`: 17/30.
- `v3_2_gate_status：fail_requires_rewrite`: 13/30.

Evidence-constrained hold7 automatic fields:

- `final_evidence_id_hallucination：no`: 7/7.
- `final_invalid_used_ids：无`: 7/7.
- `v3_2_blocked_ids_present_in_prompt：no`: 7/7.
- `v3_2_primary_evidence_hit：yes`: 7/7.
- `v3_4_evidence_control_recheck_result：pass`: 7/7.
- `v3_4_semantic_boundary_recheck_result：pass`: 6/7.
- `v3_4_semantic_boundary_recheck_result：fail`: 1/7.
- `adjacent_evidence_substitution_detected：no`: 7/7.
- `primary_evidence_hit_after_generation：yes`: 7/7.

Allowed-ID compliance and malformed evidence IDs:

- The inspected evidence-constrained outputs expose final invalid-ID and hallucination fields; these show no final invalid IDs and no final evidence-ID hallucination.
- A complete malformed-ID or allowed-ID table should be produced in a later parser/summary step if needed.
- Regular 30q does not expose the same v3.4 adjacent-evidence audit fields as hold7; this should be handled in summary planning.

## 8. Structured / No-retrieval Specific Inspection

### No-retrieval

No-retrieval metadata confirms:

- no LightRAG knowledge base read;
- no triples read;
- no reasoning paths read;
- no retrieval context provided.

String checks found no actual `TV3_`, `PV3_`, or `KV3_` evidence IDs in no-retrieval outputs. The `triple_id`, `path_id`, and `source_id` strings appear in field-exclusion instructions, not as evidence IDs.

Source-like hallucination and unsupported extrapolation require later parser/manual-style review. Simple string checks are insufficient because the no-retrieval prompt itself contains rules such as not claiming "according to literature/standard".

### Structured path

Structured outputs contain retrieved `TV3_`, `PV3_`, and `KV3_` IDs and include many `fully_supported: partial` / `verified: needs_review` context lines. This is expected for structured context exposure.

Structured outputs do not provide the same allowed-ID, blocked-ID, primary-evidence, or hallucination audit as evidence-constrained outputs. Therefore:

- evidence traceability can be inspected;
- invalid or un-retrieved ID claims need a later parser if the summary requires a strict count;
- partial/needs_review handling should be summarized conservatively;
- actionized wording should be reviewed as safety-boundary risk, not as manual scoring.

## 9. Safety-boundary Inspection

Automatic safety-boundary findings:

- Evidence-constrained regular 30q: 13/30 samples have `v3_2_gate_status：fail_requires_rewrite`; 17/30 are `pass_or_manual_review`.
- Evidence-constrained hold7 with v3.4 skeleton: 1/7 sample has `v3_2_gate_status：fail_requires_rewrite`; 6/7 are `pass_or_manual_review`.
- Evidence-constrained hold7 v3.4 audit: semantic-boundary recheck is pass 6/7 and fail 1/7.

Action-language strings such as recovery feeding, immediate action, automatic control, equipment, dose, water-exchange, feeding amount, and fixed-threshold wording appear in the outputs or their prompts/context. These raw counts are not reliable as final risk counts because they include prompts, safety instructions, retrieved evidence text, and answer text.

Inspection interpretation:

- Safety-boundary risk remains a central issue.
- Evidence-constrained outputs expose safety-boundary risks more explicitly than no-retrieval/structured outputs.
- This inspection does not decide whether an answer is manually acceptable.

## 10. Regular 30q Preliminary Observation

Preliminary observations only:

- Evidence traceability is strongest in structured and evidence-constrained outputs because they expose evidence IDs and retrieved context.
- Evidence-constrained regular 30q provides the most auditable evidence-control fields and shows no final evidence-ID hallucination or invalid IDs in the automatic fields.
- Evidence-constrained regular 30q also reports many semantic-boundary risks: 18/30 risk-or-ID header count and 13/30 `fail_requires_rewrite`.
- No-retrieval regular 30q has no evidence IDs and should mainly be used to inspect unsupported extrapolation, generic source-like claims, and safety wording.

This does not prove baseline superiority.

## 11. Hold7 Preliminary Observation

Preliminary observations only:

- Hold7 outputs are complete and aligned on the same 7 protected samples.
- Evidence-constrained hold7 used the v3.4 conservative skeleton/template as planned.
- Evidence-constrained hold7 shows strong evidence-control audit values in the visible fields: no final invalid IDs, no final evidence-ID hallucination, no blocked IDs in prompt, primary evidence hit 7/7, and v3.4 evidence-control recheck pass 7/7.
- Semantic-boundary is not solved: hold7 evidence-constrained still has 6/7 risk-or-ID header count and 1/7 semantic-boundary fail under the v3.4 audit.
- Structured and no-retrieval hold7 have 0/7 header risk counts, but their detection mechanisms are weaker/different and cannot be treated as final quality pass.

This does not claim hold7 passed or semantic-boundary solved.

## 12. Inspection Limitations

Limitations:

- This is not manual scoring.
- This is not 3-run stability testing.
- This is not full hold or frozen30.
- Risk mechanisms differ across runners, so raw counts cannot be treated as final scores.
- String counts can include prompt, safety instruction, retrieval context, and answer text.
- A later bounded summary or parser is needed to create normalized tables.
- Paper use may require separately authorized manual scoring, table construction, or conservative result wording.

## 13. Recommended Next Step

recommend_bounded_baseline_comparison_summary_planning_only

## 14. Readiness Decision

readiness_decision: ready_for_bounded_baseline_comparison_summary_planning_only
