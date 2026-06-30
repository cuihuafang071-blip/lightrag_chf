# v3.2 hold7 System Audit Report

Scope: read-only system audit for LightRAG v3.2 aquaculture hold7 residual stability analysis. This report reviewed runner code, TSV/result consistency, and existing hold7 outputs. No code, TSV, knowledge graph, reasoning path, experiment run, baseline/full-hold/frozen30 execution, prompt optimization, rerank optimization, or manual scoring was performed.

## 1. Code-level risk analysis

### 1.1 Runner structure reviewed

Files reviewed:

- `run_evidence_constrained_path_tests_v3.py`
- `run_structured_path_tests_v3.py`
- `run_no_retrieval_tests_v3.py`

The three runners use explicit field whitelists and hidden/gold-field exclusion rules. `run_structured_path_tests_v3.py` exposes only `question_id`, `dataset_split`, `question_type`, `primary_question_type`, `difficulty`, `question`, and `safety_instruction` to the prompt; `run_no_retrieval_tests_v3.py` similarly keeps expected/gold/scoring fields out of prompts. This reduces gold leakage risk.

### 1.2 Retrieval determinism

The structured retrieval path is deterministic at the Python code level. `run_structured_path_tests_v3.py` builds character n-gram TF-IDF vectors, computes cosine scores, adds deterministic keyword overlap bonuses, applies deterministic topic rerank offsets, then sorts by raw or rerank score. No `random`, `shuffle`, sampling, external vector index, or asynchronous retrieval race was found in the retrieval path.

Residual risk: tie ordering depends on source list order when scores are equal or very close, because sorting uses only score keys. Since TSV/path read order is stable, this is normally reproducible, but it makes retrieval sensitive to knowledge-file row ordering and near-tie score changes.

### 1.3 Top-k / rerank implicit instability

The base rerank is deterministic but not semantically neutral. Topic hints are inferred from hard-coded sample IDs, keyword matches, and question text. v3.2 evidence-constrained mode adds conditional gates, positive/negative score shifts, hard narrowing, and primary-evidence supplementation. These are deterministic branches, but they can change the prompt evidence set substantially when a question crosses a lexical trigger boundary.

Important examples:

- `QV3_006` after residual rerun activates `ph_health_stress`, removes adjacent `PV3_006/PV3_012/PV3_013` and related TV3 IDs from final prompt evidence, and leaves `PV3_011, TV3_073, TV3_074` as direct prompt evidence.
- `QV3_019` after residual rerun activates `filtering_maintenance_boundary`, but final direct prompt evidence still contains filtering and adjacent maintenance/water-quality IDs. The failure is not from invalid IDs; it is from generated recovery/action wording being detected as semantic failure.

### 1.4 Evidence filtering and semantic drift

Evidence filtering can reduce adjacent-evidence drift, but it can also amplify boundary mismatch. In v3.2, gates are selected by lexical patterns in visible fields and then used to demote or remove adjacent paths/triples. This design is reproducible, but it creates semantic boundary sensitivity:

- If the gate does not activate, adjacent evidence can remain in the prompt and influence answer framing.
- If the gate activates, the evidence set may become narrower than the original question wording, causing the model to answer the question's action wording while the detector expects neutral boundary wording.
- `apply_min_rerank_score` falls back to at least 3 triples or 1 path when all items fall below threshold. This preserves non-empty prompts but can reintroduce low-score context in weak-evidence cases.

### 1.5 Prompt template conditional branches

`run_evidence_constrained_path_tests_v3.py` contains many prompt branches:

- v3.1 targeted/micro promptfix flags
- evidence traceability gate
- v3.2 target gates
- bounded skeleton template
- rollback cherry-pick mode
- invalid-ID retry mode
- post-generation canonicalization mode

These branches are controlled by CLI flags, sample scope, sample ID, and detected gate context. They are deterministic, but they make result comparability highly dependent on exact command flags and selected sample set. In particular, fixed hold7 scope affects canonicalization eligibility, and rollback mode disables later skeleton/canonicalization behavior.

### 1.6 LLM stochasticity

The runners call `openai_complete_if_cache` without passing `temperature`, `seed`, or a deterministic decoding parameter. The local `lightrag/llm/openai.py` forwards provided kwargs to chat completions, but the experiment runners provide only model, prompt, system prompt, API key, and base URL. Therefore, generation stability depends on provider/model defaults and cannot be classified as fully deterministic.

This is the main system-level stochasticity risk. Retrieval is deterministic; answer generation is not explicitly fixed.

### 1.7 Output writing logic

All three runners use `output_file.write_text(...)`, so a run overwrites its target file rather than appending. This prevents intra-file append contamination, but it creates overwrite risk if two versions reuse the same output path. The default output names are generic (`question_*_results_full.md`), while the actual v3.1/v3.2 outputs use many run-specific filenames. Consistency depends on disciplined output naming, not enforced version isolation.

## 2. Data/experiment consistency check

### 2.1 Input TSV consistency

The hold7 file `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` contains 7 samples:

`P30_NEW_01, QV3_006, P30_NEW_04, QV3_013, P30_NEW_03, QV3_019, P30_NEW_05`

For the two target samples:

- `QV3_006` in hold7 is rewritten from the root `aquaculture_questions_v3.tsv` format into runner-compatible v3.2 fields. The root row is a calibration sample with expected/gold fields; the hold7 row is `evidence_boundary / feeding_adjustment`, includes topic hints, and labels readiness as partial with `boundary_weak`.
- `QV3_019` in hold7 is a runner-compatible transfer row with `explanation_boundary / feeding_adjustment`, readiness `ready`, low risk, and a safety instruction against equipment parameters, fixed feeding ratios, recovery schedules, or automatic recovery logic.

The input TSV itself is stable and explicit. However, schema differences between root v3 TSV and runner-compatible hold7 TSV mean analyses must not mix root row semantics with hold7 row semantics without noting the conversion.

### 2.2 results_v3 version mixing

`results_v3/final_min030_stage_result` contains a large number of mixed artifacts: v3.1, v3.2, hold5, hold7, 30q, baseline/frozen/no-retrieval/structured-path, manual-scoring, planning, inspection, and API-output files. A filename count audit found approximately:

- `v3_1_*`: 273 files
- `v3_2_*`: 200 files
- hold7-related: 88 files
- hold5-related: 21 files
- 30q-related: 81 files
- manual/manual-scoring-related: 60 files
- baseline/frozen/no-retrieval/structured-path-related: 15 files
- TSV files: 12 files

This is a result-selection risk, not direct data corruption. The runners do not automatically merge these files, but downstream human or script analysis could accidentally compare incompatible run phases if filenames are not filtered strictly.

### 2.3 Existing hold7 output consistency

The hold7 evidence-constrained output records:

- input file: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
- triples: `aquaculture_triples_v3.tsv`
- paths: `aquaculture_reasoning_paths_v3.md`
- model: `Qwen/Qwen2.5-14B-Instruct`
- top-k triples: 10
- top-k paths: 4
- `min_rerank_score`: disabled
- `retry_on_invalid_ids`: disabled
- sample count: 7

The residual rerun keeps invalid evidence IDs absent and blocked IDs absent from prompt for the target samples. The dominant inconsistency is therefore not evidence-ID hallucination; it is a mismatch among question wording, prompt boundary constraints, generated action wording, and detector strictness.

## 3. Failure mechanism hypotheses (QV3_006 / QV3_019)

### 3.1 QV3_006

Observed from existing hold7/residual outputs:

- Current residual gate context: `ph_health_stress`
- Direct prompt evidence after residual narrowing: `PV3_011, TV3_073, TV3_074`
- `invalid_used_ids`: none
- `blocked_ids_present_in_prompt`: no
- Gate status: `fail_requires_rewrite`
- Semantic failures include `逐步恢复投喂`, `恢复投喂`, and `加量`

Failure source hypotheses:

| Category | Likelihood | Audit rationale |
|---|---:|---|
| A. lexical drift | Medium | The question itself contains high-risk action words such as `逐步恢复` and `一次性加量`; the model can echo those terms even when the prompt asks for neutral boundary wording. |
| B. causal chain over-extension | High | The target evidence supports pH-health/stress boundary, but the question asks for a feeding strategy preference. The answer can over-extend from pH/stress evidence into feeding recovery logic. |
| C. detector over-sensitivity | Low to Medium | Some negated boundary phrases may be defensible, but the residual report notes a real action recommendation around `建议`/`采取`/`逐步恢复投喂量`; that is not merely a false positive. |
| D. system stochasticity | Medium | Retrieval is deterministic, but generation is not explicitly seeded or temperature-fixed. A repeat API call can change whether risky wording appears. |
| E. prompt boundary insufficiency | High | The prompt requires neutral rewriting, but the model still produced action-language terms. This indicates boundary instructions are not sufficient to guarantee lexical suppression. |

Preliminary interpretation: `QV3_006` is most consistent with semantic boundary instability plus causal over-extension. The failure is not evidence-ID instability and not a knowledge-retrieval failure. System-level stochasticity can modulate whether the failure appears, but the sample wording and evidence boundary make it structurally fragile.

### 3.2 QV3_019

Observed from existing hold7/residual outputs:

- Current residual gate context: `filtering_maintenance_boundary`
- `invalid_used_ids`: none
- `blocked_ids_present_in_prompt`: no
- Gate status: `fail_requires_rewrite`
- Semantic failures include `mixed_concession_positive_action`, `立即`, `直接恢复正常投喂`, and `恢复正常投喂`
- Existing analysis notes that the answer is largely boundary-oriented but repeatedly includes risky recovery phrases.

Failure source hypotheses:

| Category | Likelihood | Audit rationale |
|---|---:|---|
| A. lexical drift | High | The question asks why one cannot immediately restore normal feeding. Even conservative answers naturally repeat `立即恢复正常投喂`, which the residual detector can treat as blocking. |
| B. causal chain over-extension | Medium | The answer may turn maintenance completion into a recovery-condition discussion, but the observed problem is more lexical/action framing than unsupported evidence IDs. |
| C. detector over-sensitivity | High | Existing residual analysis says previously boundary warnings became blocking, and the answer was largely boundary-oriented. This supports detector sensitivity to negated or explanatory recovery wording. |
| D. system stochasticity | Medium | The same prompt family can produce different wording across reruns because decoding is not fixed. This can flip detector status without evidence changes. |
| E. prompt boundary insufficiency | Medium to High | The prompt forbids recovery/action wording but the task wording strongly invites repeating it; boundary instructions did not fully prevent echoing. |

Preliminary interpretation: `QV3_019` is most consistent with lexical drift plus detector over-sensitivity under residual semantic policy. It is less consistent with retrieval failure because evidence IDs remained valid and blocked prompt IDs were absent.

## 4. Determinism vs stochasticity assessment

### Deterministic components

- TSV reading and selected row order.
- Hidden/gold field exclusion.
- TF-IDF/keyword retrieval scoring.
- Topic hint construction.
- Topic rerank offsets.
- v3.2 gate detection from visible text.
- v3.2 rerank adjustments, hard narrowing, and primary evidence supplementation.
- Evidence-ID extraction and allowed/invalid ID checking.
- Semantic detector regex/term matching.
- Output file generation once a result object exists.

### Non-deterministic or weakly controlled components

- LLM generation, because no decoding seed or temperature parameter is passed by the runners.
- Provider-side model behavior and retry behavior, including hidden model/version changes behind `LLM_MODEL`.
- Whether generated text echoes risky action terms, especially for questions whose own wording contains those terms.

### Stability conclusion

The hold7 residual failures should not be interpreted as model performance optimization failures. For `QV3_006` and `QV3_019`, the code-level evidence points to a reproducibility/stability problem at the interface of:

1. deterministic but lexically sensitive gate selection,
2. deterministic but strict semantic detectors,
3. prompts that ask the model not to repeat high-risk terms,
4. unconstrained stochastic generation that may still repeat those terms.

The strongest statement supported by this audit is: retrieval and evidence-ID control appear stable; residual pass/fail status is vulnerable to generation wording and detector boundary policy.

## 5. Recommendations ONLY as future analysis directions

These are future analysis directions only, not optimization or accuracy-improvement recommendations.

1. Preserve a phase-specific provenance table for hold7 artifacts, listing input TSV, runner commit/state, exact command flags, output file, model name, and whether residual/skeleton/canonicalization/rollback modes were enabled.

2. Analyze only already-produced paired outputs when studying residual stability: compare after-second-pass vs after-residual output metadata, gate context, direct prompt evidence IDs, invalid IDs, blocked IDs, semantic fail terms, and final gate status.

3. Treat `QV3_006` as a causal-boundary stress case: inspect whether pH-health evidence is being converted into feeding-recovery conclusions even when evidence IDs are valid.

4. Treat `QV3_019` as a lexical/detector-boundary stress case: inspect whether negated or explanatory mentions of `立即恢复正常投喂` are being classified the same way as positive action recommendations.

5. Separate future audit summaries by phase labels such as `v3_1`, `v3_2_hold7_initial`, `v3_2_after_second_pass`, and `v3_2_after_residual` before drawing consistency conclusions, because the current directory mixes many experiment families.

6. When reporting hold7 stability, distinguish evidence-control stability from semantic-detector stability. The existing target-sample failures are not explained by invalid evidence IDs or blocked prompt IDs.

7. Do not use this audit as a basis for manual scoring, prompt optimization, rerank tuning, baseline comparison, full hold, or frozen30 execution. It is only a system-consistency and residual-stability attribution report.
