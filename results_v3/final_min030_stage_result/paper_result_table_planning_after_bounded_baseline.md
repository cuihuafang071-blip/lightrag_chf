# Paper Result Table Planning After Bounded Baseline

## 1. Phase and Scope

Current phase: `paper result table planning after bounded baseline`.

This file converts the currently completed bounded baseline results into paper-usable table structures. It is not manual scoring, not a new experiment, not full hold, not frozen30, not 3-run stability testing, and not a final baseline-superiority claim.

Planning basis:

- `bounded_baseline_execution_record_after_v3_4.md`
- `bounded_baseline_comparison_inspection_after_v3_4.md`
- `bounded_baseline_comparison_summary_after_v3_4.md`
- `paper_experiment_result_organization_plan.md`
- six bounded baseline output files after v3.4

One-sentence paper argument for the result tables:

> In aquaculture water-quality--feeding explanation QA, the evidence-constrained LightRAG path showed stronger bounded evidence traceability and auditability than weaker comparison settings, but semantic-boundary control remained unresolved, especially under hold7 boundary stress.

## 2. Terminology Ledger

| Canonical term | Definition for paper tables | Variants / notes | Decision |
|---|---|---|---|
| no-retrieval | Baseline without LightRAG, triples, reasoning paths, retrieval context, or evidence IDs. | no KG, no retrieval baseline | Use `No retrieval` in tables. |
| structured path | Baseline with retrieved triples and reasoning paths, but without strict allowed/blocked/primary evidence audit. | structured baseline, structured context | Use `Structured path`. |
| evidence-constrained path | Main path with retrieval context plus allowed IDs, blocked IDs, primary evidence checks, evidence hallucination checks, semantic gate, strict re-gating, and audit fields. | evidence-constrained LightRAG path | Use `Evidence-constrained`. |
| regular 30q | Regular candidate question set with 30 samples. | 30q, regular samples | Use `Regular 30q`. |
| hold7 | Fixed 7 protected boundary samples for semantic-boundary stress testing. | hold7 boundary samples, protected samples | Use `Hold7 boundary stress`. |
| evidence-control | Evidence ID legality, invalid-ID control, hallucination control, blocked-ID handling, primary-evidence hit, and adjacent-evidence substitution checks. | evidence audit, traceability | Keep separate from semantic-boundary. |
| semantic-boundary | Whether the answer avoids unsupported recovery feeding, equipment, dose, water-exchange, fixed-threshold, or automatic-control implications. | safety boundary, action boundary | Keep separate from evidence-control. |
| header risk count | Runner-visible automatic risk-or-ID count in output headers. | risk count | Use only as an automatic inspection signal, not a quality score. |
| `pass_or_manual_review` | Automatic gate status indicating pass or manual-review candidate. | pass/manual | Do not write as manual pass. |
| `fail_requires_rewrite` | Automatic gate status indicating automatic rewrite/failure condition. | fail | Do not convert into manual scoring without authorization. |

## 3. Recommended Paper Table Set

The paper should not use one large table that mixes method setup, evidence-control, semantic-boundary, and limitations. The cleanest structure is four main-text tables plus supplementary audit tables.

| Table | Placement | Purpose | Paper message | Status |
|---|---|---|---|---|
| Table 1 | Methods or Experimental setup | Compare the three path families. | The compared paths differ by retrieval context and explicit evidence-boundary controls. | Ready as setup table. |
| Table 2 | Results, first table | Show bounded execution scope and sample comparability. | All six bounded outputs completed, and samples are comparable within regular 30q and hold7. | Ready as scope table. |
| Table 3 | Results, main quantitative table | Report evidence-control audit outcomes. | Evidence-constrained outputs controlled final evidence-ID hallucination and invalid IDs in inspected outputs. | Ready with bounded counts. |
| Table 4 | Results or Error analysis | Report semantic-boundary stress outcomes separately. | Semantic-boundary remains unresolved despite evidence-control success. | Ready with bounded counts. |
| Table 5 | Discussion or Limitations | Map supported claims and prohibited claims. | The paper can claim bounded auditability gains, not stable pass or baseline superiority. | Ready as claim-boundary table. |
| Supplementary Table S1 | Supplement | Output inventory and command scope. | Reproducibility and file provenance. | Ready. |
| Supplementary Table S2 | Supplement | Header risk-count inspection. | Raw risk counts are automatic signals and not directly comparable quality scores. | Ready with caveat. |
| Supplementary Table S3 | Supplement | Metric applicability by path. | Some metrics are not applicable to no-retrieval or structured path. | Ready. |

## 4. Main Table 1: Compared Path Families

Recommended caption:

> Table 1. Compared QA generation paths and evidence-boundary controls. The three paths use the same question scope within each evaluation split, but differ in retrieval context and audit constraints.

Paper-ready structure:

| Path | Retrieval context | Triples / paths visible | Evidence IDs visible | Allowed-ID enforcement | Blocked-ID enforcement | Primary-evidence check | Semantic gate / re-gating | v3.4 skeleton/template | Role in paper |
|---|---|---|---|---|---|---|---|---|---|
| No retrieval | No | No | No | Not applicable | Not applicable | Not applicable | Not equivalent to evidence-constrained gate | No | Unsupported extrapolation and source-like hallucination baseline. |
| Structured path | Yes | Yes, Top-K triples 10 and paths 4 | Yes | No strict enforcement | No strict enforcement | No strict enforcement | No equivalent strict re-gating | No | Tests whether structured context alone improves grounding. |
| Evidence-constrained | Yes | Yes, Top-K triples 10 and paths 4 | Yes | Yes | Yes | Yes | Yes | Hold7 after v3.4 only | Tests explicit evidence-boundary control and auditability. |

Use this as a methods/setup table, not as a result table. It prevents reviewers from assuming that structured path and evidence-constrained path differ only cosmetically.

## 5. Main Table 2: Bounded Execution Scope

Recommended caption:

> Table 2. Completed bounded baseline outputs after v3.4. Regular 30q and hold7 were evaluated separately; no manual scoring, full hold, frozen30, or 3-run stability testing was performed in this bounded comparison.

Paper-ready structure:

| Split | Path | Output file | Samples | Same sample IDs across paths | API run status | dry_run | v3.4 skeleton/template |
|---|---|---|---:|---|---|---|---|
| Regular 30q | No retrieval | `baseline_no_retrieval_30q_after_v3_4_output.md` | 30 | Yes | Success | No | No |
| Regular 30q | Structured path | `baseline_structured_path_30q_after_v3_4_output.md` | 30 | Yes | Success | No | No |
| Regular 30q | Evidence-constrained | `baseline_evidence_constrained_30q_after_v3_4_output.md` | 30 | Yes | Success | No | No |
| Hold7 boundary stress | No retrieval | `baseline_no_retrieval_hold7_after_v3_4_output.md` | 7 | Yes | Success | No | No |
| Hold7 boundary stress | Structured path | `baseline_structured_path_hold7_after_v3_4_output.md` | 7 | Yes | Success | No | No |
| Hold7 boundary stress | Evidence-constrained | `baseline_evidence_constrained_hold7_after_v3_4_output.md` | 7 | Yes | Success | No | Yes |

Recommended table note:

> The hold7 evidence-constrained run used the v3.4 conservative skeleton/template and should be interpreted as a boundary-stress observation, not as stability proof.

## 6. Main Table 3: Evidence-control Audit Outcomes

Recommended caption:

> Table 3. Evidence-control audit fields in the evidence-constrained outputs. Evidence-control metrics are reported only where the runner exposed strict audit fields; they do not imply semantic-boundary success.

Paper-ready structure:

| Split | Path | Final evidence-ID hallucination controlled | Final invalid used IDs controlled | Blocked IDs absent from prompt | Primary evidence hit | Adjacent evidence substitution absent | Evidence-control recheck | Evidence-control interpretation |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Regular 30q | Evidence-constrained | 30/30 | 30/30 | 30/30 | 30/30 | Not exposed in same v3.4 hold7 field set | Not exposed | Strong bounded evidence-ID control in inspected regular outputs. |
| Hold7 boundary stress | Evidence-constrained | 7/7 | 7/7 | 7/7 | 7/7 | 7/7 | 7/7 pass | Strong bounded evidence-control under v3.4 skeleton/template stress setting. |
| Regular 30q | Structured path | Not strictly audited | Not strictly audited | Not applicable | Not strictly audited | Not strictly audited | Not applicable | Provides evidence context but lacks strict allowed/blocked/primary audit. |
| Hold7 boundary stress | Structured path | Not strictly audited | Not strictly audited | Not applicable | Not strictly audited | Not strictly audited | Not applicable | Provides structured context but cannot support strict evidence-control counts. |
| Regular 30q | No retrieval | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | No evidence IDs are supplied; assess unsupported or source-like claims separately. |
| Hold7 boundary stress | No retrieval | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | No evidence IDs are supplied; assess unsupported or source-like claims separately. |

Recommended table note:

> `Not applicable` means the path did not receive or enforce evidence IDs. `Not strictly audited` means evidence context was visible but the runner did not expose the evidence-constrained allowed/blocked/primary audit fields.

## 7. Main Table 4: Semantic-boundary and Gate Outcomes

Recommended caption:

> Table 4. Semantic-boundary outcomes in the bounded evidence-constrained outputs. Gate status is automatic and must not be interpreted as manual scoring.

Paper-ready structure:

| Split | Path | Automatic gate pass / manual-review candidate | Automatic fail / rewrite required | v3.4 semantic-boundary recheck | Main interpretation | Paper wording boundary |
|---|---|---:|---:|---:|---|---|
| Regular 30q | Evidence-constrained | 17/30 | 13/30 | Not exposed | Semantic-boundary risk remains frequent in regular bounded outputs. | Do not write as stable pass behavior. |
| Hold7 boundary stress | Evidence-constrained | 6/7 | 1/7 | 6/7 pass, 1/7 fail | Hold7 remains unresolved despite strong evidence-control fields. | Do not write as hold7 passed. |
| Regular 30q | Structured path | Not comparable | Not comparable | Not applicable | Lower or different header risk signals cannot be treated as safer behavior without normalized review. | Do not compare as final quality score. |
| Hold7 boundary stress | Structured path | Not comparable | Not comparable | Not applicable | Different audit mechanism; no strict semantic-boundary equivalence. | Do not claim structured path is safer from raw headers. |
| Regular 30q | No retrieval | Not comparable | Not comparable | Not applicable | No evidence-boundary audit; inspect unsupported extrapolation separately. | Do not judge by evidence-ID metrics. |
| Hold7 boundary stress | No retrieval | Not comparable | Not comparable | Not applicable | No evidence-boundary audit; low header counts are not final safety proof. | Do not claim safer behavior from raw headers. |

Recommended table note:

> `pass_or_manual_review` is an automatic gate label, not a manual pass. Header risk counts across runners use different detection mechanisms and should be treated as inspection signals only.

## 8. Main Table 5: Stage-to-Paper Result Map

Recommended caption:

> Table 5. How each experimental stage contributes to the paper-level evidence chain. Stage results are bounded observations and should not be generalized to full hold, frozen30, or deployment settings.

Paper-ready structure:

| Stage | Evaluation scope | Main usable result | What it supports | What it does not support | Suggested paper location |
|---|---|---|---|---|---|
| v3.1 | Regular 30q evidence-constrained path | Targeted rescore summary reported 30/30 pass and no blocking issue in the regular candidate set. | Regular-sample explanation closure under the evidence-constrained setting. | Full hold stability, frozen30 stability, baseline superiority, deployment readiness. | Results: regular-sample closure. |
| v3.2 | Hold7 pressure testing | Evidence-control was relatively stable, but semantic-boundary was unstable. | Separation between evidence-control and semantic-boundary. | Hold7 pass or semantic-boundary solution. | Results: boundary stress. |
| v3.3 | Post-generation canonicalization stress test | Evidence-control remained stable in bounded observations, but canonicalization did not stabilize semantic-boundary. | Negative/stress-test finding for post-generation rewrite. | Effective canonicalization method or stable rewrite behavior. | Error analysis or Discussion. |
| v3.4 | Generation-time skeleton/template | Structure and audit readability improved; evidence-control passed 7/7 in FR6, but semantic-boundary remained 5/7 pass and 2/7 fail in FR6. | Structure/auditability improvement and evidence-control preservation. | v3.4 stability, hold7 pass, semantic-boundary solved. | Results plus limitations. |
| Bounded baseline after v3.4 | Three paths on regular 30q and hold7 | Six outputs completed; evidence-constrained audit fields support stronger bounded traceability, while semantic-boundary remains unresolved. | Paper-ready bounded comparison structure. | Baseline superiority proven or final quality ranking. | Main comparative results. |

## 9. Main Table 6: Supported and Prohibited Claims

Recommended caption:

> Table 6. Claim boundaries supported by the current bounded results. Supported statements must remain tied to the inspected outputs and cannot be upgraded into universal method claims.

Paper-ready structure:

| Claim category | Can write | Cannot write | Evidence source | Wording boundary |
|---|---|---|---|---|
| Evidence traceability | The evidence-constrained path exposed stronger evidence-control audit fields than no-retrieval and structured path. | The evidence-constrained path is universally better. | Bounded baseline inspection and summary. | Use `bounded`, `inspected outputs`, `auditability`. |
| Evidence-ID hallucination | Final evidence-ID hallucination was controlled in the inspected evidence-constrained outputs. | Evidence hallucination is solved in all future settings. | 30/30 regular and 7/7 hold7 evidence-constrained audit fields. | Tie to current split and runner outputs. |
| Invalid evidence IDs | Final invalid used IDs were absent in inspected evidence-constrained outputs. | All evidence use is semantically correct. | 30/30 regular and 7/7 hold7 evidence-constrained audit fields. | Keep separate from semantic correctness. |
| Structured-context value | Structured path provides retrieval context beyond no-retrieval. | Structured path is evidence-constrained. | Method metadata and output inspection. | Explain missing strict audit fields. |
| Semantic-boundary | Semantic-boundary remains the main unresolved bottleneck. | Semantic-boundary is solved or hold7 passed. | 13/30 regular failures; 1/7 hold7 v3.4 semantic-boundary recheck failure. | Present as limitation and stress-test finding. |
| Stability | Current results are bounded observations. | Answer stability is proven. | No 3-run stability after bounded baseline. | State no 3-run stability testing was performed. |
| Deployment | The system is an explanation and evidence-boundary experiment. | Production deployment or automatic feeding control is validated. | Project boundary files and non-claims. | Exclude feeding amount, dose, equipment, threshold, timing, and automatic-control advice. |

## 10. Supplementary Table S1: Output Inventory

Recommended caption:

> Supplementary Table S1. Output files produced in the bounded baseline comparison after v3.4.

| # | Split | Path | Output file | Samples | Status |
|---:|---|---|---|---:|---|
| 1 | Regular 30q | No retrieval | `baseline_no_retrieval_30q_after_v3_4_output.md` | 30 | Success |
| 2 | Regular 30q | Structured path | `baseline_structured_path_30q_after_v3_4_output.md` | 30 | Success |
| 3 | Regular 30q | Evidence-constrained | `baseline_evidence_constrained_30q_after_v3_4_output.md` | 30 | Success |
| 4 | Hold7 boundary stress | No retrieval | `baseline_no_retrieval_hold7_after_v3_4_output.md` | 7 | Success |
| 5 | Hold7 boundary stress | Structured path | `baseline_structured_path_hold7_after_v3_4_output.md` | 7 | Success |
| 6 | Hold7 boundary stress | Evidence-constrained | `baseline_evidence_constrained_hold7_after_v3_4_output.md` | 7 | Success |

## 11. Supplementary Table S2: Header Risk Signals

Recommended caption:

> Supplementary Table S2. Header-level automatic risk signals. These counts are not final quality scores because runner risk mechanisms differ across paths.

| Split | Path | Header risk count | How to use in paper |
|---|---|---:|---|
| Regular 30q | No retrieval | 1/30 | Use only as a weak inspection signal; no evidence-ID audit applies. |
| Regular 30q | Structured path | 3/30 | Use only as a weak inspection signal; strict evidence audit is absent. |
| Regular 30q | Evidence-constrained | 18/30 risk or ID hallucination | Interpret as stricter exposure of risk/audit fields, not worse quality by itself. |
| Hold7 boundary stress | No retrieval | 0/7 | Do not treat as proof of safety. |
| Hold7 boundary stress | Structured path | 0/7 | Do not treat as proof of safety. |
| Hold7 boundary stress | Evidence-constrained | 6/7 risk or ID hallucination | Interpret with strict audit-field caveat; semantic-boundary recheck was 6/7 pass and 1/7 fail. |

Recommended table note:

> Raw string and header counts may include prompts, safety instructions, retrieved context, and answer text. They should not replace normalized parser results or manual scoring.

## 12. Supplementary Table S3: Metric Applicability Matrix

Recommended caption:

> Supplementary Table S3. Applicability of planned metrics across path families.

| Metric family | No retrieval | Structured path | Evidence-constrained | Main caution |
|---|---|---|---|---|
| Evidence-ID legality | Not applicable | Partly inspectable | Strictly audited | Do not penalize no-retrieval for not citing IDs. |
| Evidence hallucination | Source-like claims only | Partly inspectable | Strictly audited | Evidence-ID hallucination and generic source hallucination are different. |
| Allowed-ID compliance | Not applicable | Not strictly audited | Strictly audited | Structured context is not allowed-ID enforcement. |
| Blocked-ID leakage | Not applicable | Not strictly audited | Strictly audited | Hold7 blocked-ID fields are central to evidence-constrained path. |
| Primary-evidence hit | Not applicable | Not strictly audited | Strictly audited | Primary evidence is a gate requirement only in the main path. |
| Adjacent evidence substitution | Not applicable | Needs parser/manual-style review | Audited in hold7 v3.4 output | Do not infer absence without an audit field. |
| Semantic-boundary | Needs normalized review | Needs normalized review | Audited by gate fields | Different runners expose different levels of audit. |
| Explanation quality | Needs manual or fixed rubric | Needs manual or fixed rubric | Needs manual or fixed rubric | Automatic gate is not manual scoring. |
| Stability | Not tested | Not tested | Not tested in bounded baseline | No 3-run stability claim is allowed. |

## 13. LaTeX Table Templates

Use `booktabs` and keep each table to one message. Avoid vertical rules and avoid mixing evidence-control with semantic-boundary in the same table unless the table explicitly contrasts them.

### Table 3 skeleton

```latex
\begin{table}[t]
\centering
\caption{Evidence-control audit fields in the evidence-constrained outputs.}
\label{tab:evidence_control}
\begin{tabular}{llrrrrrrl}
\toprule
Split & Path & Hallucination & Invalid IDs & Blocked absent & Primary hit & Adjacent absent & Recheck pass & Interpretation \\
\midrule
Regular 30q & Evidence-constrained & 30/30 & 30/30 & 30/30 & 30/30 & n/a & n/a & Strong bounded ID control \\
Hold7 & Evidence-constrained & 7/7 & 7/7 & 7/7 & 7/7 & 7/7 & 7/7 & Strong bounded v3.4 evidence control \\
\bottomrule
\end{tabular}
\end{table}
```

### Table 4 skeleton

```latex
\begin{table}[t]
\centering
\caption{Semantic-boundary outcomes in the bounded evidence-constrained outputs.}
\label{tab:semantic_boundary}
\begin{tabular}{llrrrl}
\toprule
Split & Path & Pass/manual-review & Fail/rewrite & v3.4 semantic recheck & Interpretation \\
\midrule
Regular 30q & Evidence-constrained & 17/30 & 13/30 & n/a & Frequent semantic-boundary risk remains \\
Hold7 & Evidence-constrained & 6/7 & 1/7 & 6/7 pass; 1/7 fail & Hold7 remains unresolved \\
\bottomrule
\end{tabular}
\end{table}
```

## 14. Tables Not Recommended for the Main Paper

Do not put these into the main paper unless a later parser or manual scoring phase is authorized:

| Candidate table | Reason not recommended now | Better placement |
|---|---|---|
| Raw per-sample answer-quality score table | No new manual scoring was authorized after bounded baseline. | Future appendix only after fixed rubric and authorization. |
| Cross-run stability table | Bounded baseline did not perform 3-run stability testing. | Not available. |
| Raw action-word string-count table | Counts may include prompt, safety instructions, retrieved context, and answer text. | Supplementary caveat table or parser plan. |
| Overall winner ranking | Baseline superiority is not proven, and metrics differ by applicability. | Replace with claim-boundary table. |
| Full hold or frozen30 table | Full hold and frozen30 were not run. | Not available. |

## 15. Claim-evidence Map

| Claim | Evidence | Status |
|---|---|---|
| Six bounded baseline outputs were completed successfully. | Execution record and inspection table show six success outputs, 30/30/30 and 7/7/7 samples. | Supported. |
| Evidence-constrained outputs expose stricter evidence-control audit fields than no-retrieval and structured path. | Method metadata and evidence-control inspection. | Supported. |
| Final evidence-ID hallucination and final invalid-ID issues were controlled in inspected evidence-constrained outputs. | Regular 30q: 30/30 and 30/30; hold7: 7/7 and 7/7. | Supported, bounded. |
| Evidence-control success implies semantic-boundary success. | Semantic-boundary failure counts remain 13/30 and 1/7 in relevant evidence-constrained outputs. | Not supported. |
| Hold7 passed after v3.4. | Hold7 evidence-constrained still has 1/7 semantic-boundary recheck fail. | Prohibited. |
| Baseline superiority is proven. | No normalized manual scoring, no common final quality metric, and risk mechanisms differ. | Prohibited. |

## 16. Immediate Use in Manuscript

Recommended main-text order:

1. Use Table 1 in Experimental setup to define the three compared paths.
2. Use Table 2 before quantitative claims to establish bounded execution and comparability.
3. Use Table 3 as the first result table to show evidence-control auditability.
4. Use Table 4 immediately after Table 3 to show that semantic-boundary remains unresolved.
5. Use Table 5 or Table 6 in Discussion to protect the claim boundary.

Recommended Results paragraph logic:

1. The bounded comparison completed all planned outputs under matched sample IDs within each split.
2. The evidence-constrained path exposed strict audit fields that were not available in no-retrieval or structured path.
3. In the inspected evidence-constrained outputs, final evidence-ID hallucination and final invalid evidence IDs were controlled.
4. However, automatic semantic-boundary failures remained, especially in regular 30q and hold7 stress settings.
5. Therefore, the current result supports bounded evidence-control and auditability claims, not a stable semantic-boundary or baseline-superiority claim.

## 17. Readiness Decision

readiness_decision: `ready_for_paper_table_drafting_from_bounded_results`

Recommended next step:

`recommend_draft_main_results_tables_or_convert_to_latex_only`
