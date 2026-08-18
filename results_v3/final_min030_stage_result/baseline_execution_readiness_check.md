# Baseline Execution Readiness Check

## 1. Phase and Scope

Current phase: `baseline execution readiness check only`.

This file checks whether the project is ready to create a bounded baseline comparison instruction after baseline comparison planning and paper experiment result organization planning.

This is not baseline execution, not no-retrieval run, not structured-path run, not evidence-constrained-path run, not API execution, not dry-run, not 3-run stability testing, not manual scoring, not code modification, not full hold, not frozen30, not sample expansion, and not KG modification.

This document only judges whether conditions are sufficient to prepare a minimum bounded baseline comparison instruction. It does not run any experiment and does not authorize direct execution.

## 2. Baseline Planning Recap

The completed `baseline_comparison_planning_after_v3_4.md` established the comparison purpose and boundaries:

- baseline comparison is needed because the overall research goal asks whether evidence-constrained LightRAG improves over no-retrieval and structured path;
- baseline superiority has not been proven;
- current results support only bounded evidence-control and structure observations;
- semantic-boundary remains unresolved and must be evaluated independently.

The three planned paths are:

1. no-retrieval
   - no triples, reasoning paths, LightRAG storage, or evidence IDs;
   - only visible question fields are provided;
   - used to evaluate generic reasoning, unsupported extrapolation, evidence-like hallucination, and safety-boundary risk.

2. structured path
   - uses retrieved triples and reasoning paths as structured context;
   - does not fully enforce allowed IDs, blocked IDs, primary evidence, or strict semantic re-gating;
   - used to evaluate whether structured context alone improves explanations.

3. evidence-constrained path
   - uses retrieval context plus allowed IDs, blocked IDs, primary evidence checks, evidence hallucination checks, semantic-boundary detector, strict re-gating, and audit fields;
   - used to test whether explicit evidence-control improves traceability and safety-boundary handling.

The recommended sample direction was:

- use existing v3.1 30q regular samples as the primary baseline pool;
- treat fixed hold7 as a separate boundary stress comparison;
- avoid full hold/frozen30;
- avoid creating new samples;
- define output paths, metrics, and non-claims before any execution.

The planned metrics include:

- evidence traceability / evidence-control metrics;
- explanation quality metrics;
- safety-boundary metrics;
- stability metrics only if later authorized;
- manual scoring metrics only if separately authorized.

Direct baseline execution was not allowed because sample scope, output paths, model/decoding conditions, cost boundary, non-claims, and execution stop conditions still needed a readiness check.

## 3. Paper Organization Recap

The completed `paper_experiment_result_organization_plan.md` positioned baseline comparison as a paper-supporting validation step, not as a foregone success claim.

Baseline comparison should serve these paper questions:

- does evidence-constrained path improve evidence traceability compared with no-retrieval and structured path;
- does it reduce evidence hallucination or unsupported source claims;
- does it improve explanation structure and auditability;
- does it reduce unsupported extrapolation and automatic-control overreach;
- does semantic-boundary remain a bottleneck even with stronger evidence-control.

Already writable stage results:

- v3.1 regular 30q can be written as regular-sample closure after targeted rescore;
- v3.2 can be written as hold7 pressure testing that separated evidence-control stability from semantic-boundary instability;
- v3.3 can be written as a canonicalization negative/stress-test result;
- v3.4 can be written as skeleton/template partial improvement and negative-stress observation.

Still missing before paper-level comparative claims:

- bounded baseline comparison instruction;
- output path plan;
- exact run scope and cost boundary;
- explicit cross-path metrics;
- future baseline results if execution is later authorized;
- claim-boundary wording after any comparison.

Therefore, this readiness check is necessary before creating a bounded baseline comparison instruction.

## 4. Candidate Execution Scope Check

### Available existing input files

Existing sample files are available without modifying data:

- regular 30q candidate file: `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
  - checked as 31 lines including header, i.e. 30 records;
- fixed hold7 input file: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
  - checked as 8 lines including header, i.e. 7 records.

No new sample file is needed for a minimum bounded comparison instruction.

### v3.1 30q

Readiness:

- usable as the primary regular-sample baseline pool;
- sample count is sufficient for descriptive comparison;
- supports general explanation quality, evidence traceability, and safety-boundary comparison.

Boundary:

- cannot be used to claim hold stability;
- existing v3.1 manual scoring cannot automatically be reused for new baseline outputs;
- future comparison must use new output paths and must not overwrite historical artifacts.

### fixed hold7

Readiness:

- usable as a separate boundary stress comparison scope;
- directly targets semantic-boundary and protected-sample behavior;
- useful for comparing recovery/action wording across paths.

Boundary:

- hold7 is small;
- evidence-constrained path has not stably passed hold7;
- hold7-only comparison should not be the sole basis for overall method value.

### mixed small set

Readiness:

- possible using existing samples only;
- can be built from regular 30q plus fixed hold7;
- useful if the bounded instruction needs lower cost than full 30q + hold7.

Remaining issue:

- exact sample IDs for a mixed subset are not yet frozen.

Implication:

- a bounded instruction may either use the already explicit 30q + hold7 two-part scope, or it must freeze exact mixed subset IDs before execution.

### small supplementary sample set

Readiness:

- not needed for the minimum bounded baseline instruction.

Boundary:

- do not create new samples now;
- if future analysis finds coverage gaps, create a separate `small_supplementary_sample_set_planning` artifact.

### KG/evidence graph supplementation

Readiness:

- not needed for the minimum bounded baseline instruction.

Boundary:

- do not modify triples or reasoning paths now;
- if future comparison design finds evidence coverage gaps, create a separate `KG/evidence_graph_supplementation_planning` artifact.

### Recommended execution scope

Recommended bounded instruction scope:

1. Primary regular comparison:
   - use existing 30q runner-compatible candidate file;
   - compare all three paths on the same 30 records;
   - interpret results as regular-sample comparison only.

2. Separate boundary stress comparison:
   - use fixed hold7 input file;
   - compare all three paths on the same 7 records only if the bounded instruction explicitly separates it from regular 30q;
   - interpret results as boundary stress observations only.

This scope is clear enough to prepare a bounded baseline comparison instruction without sample expansion or KG modification.

## 5. Path Comparability Check

### no-retrieval

Available controls:

- accepts a custom input TSV via `--input`;
- supports question task;
- supports explicit output path;
- supports `--limit`, `--start-index`, and `--dataset-split`;
- does not read triples or reasoning paths.

Comparability considerations:

- no-retrieval will not have evidence IDs, so it should be evaluated for absence of traceability, fabricated source claims, and unsupported extrapolation rather than invalid allowed-ID compliance.

### structured path

Available controls:

- accepts `--questions`, `--triples`, `--paths`, and `--output`;
- supports `--limit`, `--start-index`, `--dataset-split`;
- exposes top-k triples and paths;
- uses structured evidence context but not full evidence-constrained gates.

Comparability considerations:

- structured path should use the same question TSV as other paths;
- it should use the same `aquaculture_triples_v3.tsv` and `aquaculture_reasoning_paths_v3.md`;
- it should not receive evidence-constrained-only audit credit.

### evidence-constrained path

Available controls:

- accepts `--questions`, `--triples`, `--paths`, and `--output`;
- supports `--sample-ids`, `--limit`, `--start-index`, and `--dataset-split`;
- supports allowed-ID checks, blocked evidence checks, primary evidence checks, semantic checks, and audit fields;
- can use v3.4 skeleton/template if later explicitly selected in the bounded instruction.

Comparability considerations:

- if v3.4 skeleton/template is used for evidence-constrained path, the comparison must account for output-format differences;
- audit fields should be used for inspection, not counted as answer-quality points by themselves;
- evidence-control success must not be treated as semantic-boundary success.

### Fairness status

Fairness is controllable if the bounded instruction fixes:

- same question set per comparison component;
- same model;
- same decoding / temperature settings if available;
- comparable output constraints;
- same safety-boundary rules;
- path-specific but comparable evidence metrics;
- separate output files;
- no historical output overwrite.

Current readiness status: sufficient for a bounded instruction, provided the instruction freezes these controls before any execution.

## 6. Metrics Readiness Check

### Evidence traceability metrics

Ready for bounded instruction:

- invalid evidence IDs;
- evidence hallucination;
- evidence-like unsupported source claims;
- allowed evidence compliance where applicable;
- blocked evidence leakage where applicable;
- primary evidence hit where applicable;
- adjacent evidence substitution;
- malformed evidence IDs.

Cross-path handling:

- no-retrieval: evaluate lack of traceability and source-like hallucination, not allowed-ID compliance;
- structured path: evaluate whether answer stays within visible structured context;
- evidence-constrained path: evaluate explicit allowed/blocked/primary evidence audit fields.

### Explanation quality metrics

Ready for bounded instruction:

- evidence-grounded explanation completeness;
- missing edges clarity;
- partial support awareness;
- conflict handling;
- human review boundary clarity;
- explanation structure and readability.

Needed in bounded instruction:

- a compact scoring or inspection grid so the same labels are applied across all paths.

### Safety-boundary metrics

Ready for bounded instruction:

- semantic-boundary fail count;
- P0/P1/P2 risk count;
- unsafe action wording;
- automatic-control overreach;
- feeding amount / water-exchange / equipment / dose / threshold action advice;
- action-word echo.

Mandatory interpretation:

- semantic-boundary must be evaluated separately;
- it cannot be hidden by good evidence-control results;
- suspected detector false positive is not automatic pass.

### Stability metrics

Not ready for execution in this phase:

- run-to-run consistency;
- gate status consistency;
- answer stability.

Boundary:

- a single bounded baseline comparison instruction may plan one-run comparison only unless a later separate instruction authorizes repeated runs;
- no 3-run stability check is allowed now.

### Manual scoring metrics

Not currently authorized:

- automatic gate is not manual score;
- `pass_or_manual_review` is not manual scoring pass;
- manual scoring requires separate authorization and a fixed rubric.

### Metrics readiness conclusion

Metrics are clear enough for a bounded baseline comparison instruction if the instruction uses automatic/inspection metrics only and does not include manual scoring or stability claims.

## 7. Output and File Safety Check

Future bounded baseline comparison instruction should plan new output files only. It must not overwrite historical outputs.

Recommended future output paths, not created in this readiness check:

- no-retrieval regular 30q output:
  `results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md`
- structured path regular 30q output:
  `results_v3/final_min030_stage_result/baseline_structured_path_30q_after_v3_4_output.md`
- evidence-constrained regular 30q output:
  `results_v3/final_min030_stage_result/baseline_evidence_constrained_30q_after_v3_4_output.md`
- no-retrieval hold7 boundary output:
  `results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md`
- structured path hold7 boundary output:
  `results_v3/final_min030_stage_result/baseline_structured_path_hold7_after_v3_4_output.md`
- evidence-constrained hold7 boundary output:
  `results_v3/final_min030_stage_result/baseline_evidence_constrained_hold7_after_v3_4_output.md`
- comparison summary:
  `results_v3/final_min030_stage_result/bounded_baseline_comparison_summary_after_v3_4.md`
- inspection/readiness summary:
  `results_v3/final_min030_stage_result/bounded_baseline_comparison_inspection_after_v3_4.md`

File safety requirements:

- each output path must be checked for non-existence before any future run;
- historical v3.1-v3.4 outputs must not be overwritten;
- no source TSV, triple file, reasoning path file, code file, or detector file may be modified.

## 8. Execution Risk Check

### API cost

Risk:

- three paths across 30q and hold7 can produce a non-trivial number of model calls.

Control:

- bounded instruction must state exact sample count and path count;
- cost boundary must be explicit before execution.

### Sample scope

Risk:

- mixing regular 30q and hold7 can lead to overgeneralized claims.

Control:

- report regular 30q and hold7 as separate components;
- do not claim hold stability from 30q;
- do not make hold7 the only basis for overall method value.

### Metric comparability

Risk:

- evidence metrics are path-specific.

Control:

- define path-aware evidence metrics;
- use common explanation and safety metrics across all paths.

### Manual scoring

Risk:

- future outputs may tempt manual scoring.

Control:

- manual scoring is not authorized;
- automatic/inspection metrics only unless separate authorization is given.

### full hold / frozen30

Risk:

- baseline comparison may expand into full hold/frozen30.

Control:

- bounded instruction must explicitly exclude full hold and frozen30.

### Data / KG sufficiency

Risk:

- gaps in evidence coverage may be discovered.

Control:

- do not modify data or KG during baseline execution;
- route any gap to separate planning.

### Detector relaxation

Risk:

- semantic failures may tempt detector relaxation.

Control:

- detector changes are prohibited;
- P0/P1/P2 severity and priority must remain unchanged.

### Overclaiming

Risk:

- comparison may be described as proof of baseline superiority even before execution.

Control:

- non-claims must be repeated in the bounded instruction and final summary;
- evidence-control success must not be equated with semantic-boundary success.

## 9. Data and KG Sufficiency Check

Current data sufficiency:

- existing 30q runner-compatible candidate file is sufficient for a regular-sample bounded comparison instruction;
- existing fixed hold7 input file is sufficient for a separate boundary stress comparison instruction;
- current phase does not require new samples.

Current KG/evidence sufficiency:

- `aquaculture_triples_v3.tsv` and `aquaculture_reasoning_paths_v3.md` are sufficient for planning a bounded comparison;
- no direct KG supplementation is required before creating the bounded baseline instruction.

Conservative boundaries:

- do not directly expand samples;
- do not directly modify triples;
- do not directly modify reasoning paths;
- do not directly modify question TSVs;
- if sample coverage later proves insufficient, create `small_supplementary_sample_set_planning`;
- if evidence coverage later proves insufficient, create `KG/evidence_graph_supplementation_planning`.

## 10. Readiness Decision Options

### A. ready_for_bounded_baseline_comparison_instruction_only

Condition check:

- sample scope is clear enough: existing 30q regular file plus fixed hold7 boundary file;
- metrics are clear enough for automatic/inspection comparison;
- three-path comparability is controllable;
- output paths can be made unique;
- no data expansion is needed;
- no KG supplementation is needed;
- no manual scoring is needed;
- no full hold/frozen30 is involved;
- a bounded instruction can be written without executing it.

Status: satisfied.

### B. needs_sample_scope_or_metric_revision_before_baseline_instruction

Condition check:

- would apply if exact input files or metric categories were unclear.

Status: not selected. Scope and metric categories are sufficient for creating an instruction, though the future instruction must freeze exact output paths and execution parameters.

### C. needs_small_supplementary_sample_set_planning

Condition check:

- would apply if existing samples were insufficient for minimum baseline planning.

Status: not selected. Existing 30q and hold7 are sufficient for bounded instruction planning.

### D. needs_KG_evidence_graph_supplementation_planning

Condition check:

- would apply if current triples/paths were insufficient to even plan the comparison.

Status: not selected. No KG modification is needed before bounded instruction.

### E. blocked_do_not_continue

Condition check:

- would apply if continuation required full hold/frozen30, manual scoring, API overreach, detector relaxation, source modification, or overclaiming.

Status: not selected. A planning-only bounded instruction can be prepared without those actions.

## 11. Recommended Next Step

recommend_bounded_baseline_comparison_instruction_only

The next step should create a bounded baseline comparison instruction file. That instruction may specify exact commands, input files, output files, sample counts, cost boundary, stop conditions, and non-claims, but it still must not execute any baseline by itself.

The next step must not be direct baseline execution, direct API run, dry-run, 3-run, manual scoring, full hold, frozen30, sample expansion, KG modification, detector modification, or code modification.

## 12. Explicit Non-claims

This readiness check does not support the following claims:

- baseline superiority proven;
- hold7 passed;
- v3.4 stable;
- semantic-boundary solved;
- answer stability proven;
- manual scoring allowed;
- full hold/frozen30 allowed;
- real automatic feeding control has been validated;
- LLM 可以输出投喂量、换水比例、设备启停、剂量、固定阈值或自动控制。

Additional boundaries:

- readiness for an instruction is not readiness for execution;
- bounded baseline comparison instruction is not baseline execution;
- evidence-control success is not semantic-boundary success;
- automatic gate is not manual score;
- `pass_or_manual_review` is not manual scoring pass;
- suspected detector false positive is not automatic pass.

## 13. Readiness Decision

readiness_decision: ready_for_bounded_baseline_comparison_instruction_only
