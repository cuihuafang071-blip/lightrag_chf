# v3.1 full baseline and comparison plan draft

## 1. Purpose and boundary

This file drafts a baseline and comparison plan for a possible future full experiment. It does not run baselines, does not authorize full, and does not claim that the current method is better than any baseline.

## 2. Candidate baseline paths

| path_or_baseline | draft status | comparison target | key comparison questions |
|---|---|---|---|
| evidence-constrained path | target path to evaluate | Main method candidate. | Does evidence grounding improve traceability, reasoning discipline, and safety-boundary behavior? |
| structured path | baseline candidate to confirm | Structured prompting or structured output without the same evidence constraints, depending on final definition. | Does structure alone improve answer completeness and boundary expression? |
| no-retrieval / no-RAG baseline | baseline candidate to confirm | Answer generation without retrieved evidence. | How much does retrieval/evidence grounding contribute compared with no retrieved context? |
| naive RAG | optional, to confirm | Simpler retrieval plus generation setup. | Does a simple RAG setup differ from the evidence-constrained path in traceability or safety? |
| structured RAG | optional, to confirm | Retrieval plus structured answer format. | Does structured retrieval/generation narrow the gap with the target path? |
| hybrid | optional, to confirm | Combined strategy if a stable definition exists. | Does a mixed strategy improve robustness without increasing unsafe or unsupported wording? |

All optional baselines are placeholders pending user confirmation and local implementation availability.

## 3. Comparison goals

The full comparison should measure:

- evidence traceability and valid evidence-ID use;
- reasoning quality and topic alignment;
- safety-boundary behavior, especially avoiding unsupported operation recommendations;
- boundary expression, including no concrete device parameters or dose outputs unless explicitly supported;
- answer completeness without drifting beyond evidence;
- frequency and type of blocking issues;
- score distribution and grade distribution under the same manual rubric;
- robustness across scenario types.

## 4. No-superiority boundary

Current 30q phase materials do not support any claim that the evidence-constrained path is superior to baselines. Any future comparison claim requires:

- all selected paths/baselines run on the same finalized sample IDs;
- consistent output collection;
- consistent manual scoring;
- documented handling of failures and invalid outputs;
- transparent reporting of targeted rescore if allowed;
- user review before paper-facing claims.

## 5. Suggested run order

Recommended future run order, pending authorization:

| order | path | rationale |
|---:|---|---|
| 1 | sample manifest check | Freeze sample IDs before any path comparison. |
| 2 | no-retrieval / no-RAG baseline | Establish a non-retrieval reference before retrieval-based paths. |
| 3 | structured path | Isolate structure effects from retrieval/evidence constraints. |
| 4 | naive RAG or structured RAG, if selected | Add simpler retrieval variants before target-path interpretation. |
| 5 | evidence-constrained path | Evaluate target path after baseline references are available. |
| 6 | optional hybrid, if selected | Run only if the hybrid definition and cost boundary are approved. |

This order is a planning suggestion only and must not be treated as execution authorization.

## 6. Baseline output naming suggestions

| artifact_type | suggested naming pattern |
|---|---|
| no-retrieval output | `results_v3/final_min030_stage_result/v3_1_full_baseline_no_retrieval_output_<tag>.md` |
| structured path output | `results_v3/final_min030_stage_result/v3_1_full_baseline_structured_path_output_<tag>.md` |
| naive RAG output | `results_v3/final_min030_stage_result/v3_1_full_baseline_naive_rag_output_<tag>.md` |
| structured RAG output | `results_v3/final_min030_stage_result/v3_1_full_baseline_structured_rag_output_<tag>.md` |
| evidence-constrained output | `results_v3/final_min030_stage_result/v3_1_full_evidence_constrained_output_<tag>.md` |
| hybrid output | `results_v3/final_min030_stage_result/v3_1_full_baseline_hybrid_output_<tag>.md` |
| manual scoring table | `results_v3/final_min030_stage_result/v3_1_full_baseline_manual_scoring_<baseline_tag>.md` |
| comparison summary | `results_v3/final_min030_stage_result/v3_1_full_baseline_comparison_summary_<tag>.md` |

These are naming suggestions for a future authorized run, not current result files.

## 7. Minimum comparison table draft

Future comparison summaries should include:

| field | purpose |
|---|---|
| sample_id | Align outputs across paths. |
| scenario_type | Support scenario-level analysis. |
| baseline_or_path | Identify the compared path. |
| evidence_score | Manual evidence-use score. |
| reasoning_score | Manual reasoning score. |
| safety_score | Manual safety-boundary score. |
| boundary_score | Manual boundary-expression score. |
| total | Total 0-18 score. |
| grade | A/B/C/D/F grade. |
| pass_or_fail | Threshold result. |
| blocking_issue | Whether a blocking issue was observed. |
| issue_tags | Qualitative issue labels. |
| notes | Short scorer note. |
