# v3.2 Experiment Definition Lock & Baseline Isolation Specification

Status: definition lock for the after-residual regression analysis to experiment stabilization phase.

This document is a specification lock only. It does not authorize any experiment run, API call, dry-run, stability-run, manual scoring, baseline comparison execution, TSV modification, triple/path modification, rerank change, or code change.

## 1. 三路径严格定义（baseline contract）

### no-retrieval definition

`no-retrieval` is the pure non-retrieval baseline.

Contract:
- It may use only whitelisted visible question fields.
- It must not read LightRAG storage.
- It must not read triples.
- It must not read reasoning paths.
- It must not receive retrieved evidence, evidence IDs, topic hints, KG metadata, verification status, source-level metadata, path metadata, or allowed-ID constraints.
- Any answer quality observation from this path is interpreted as model-only behavior under visible-field prompting, not retrieval behavior.

The no-retrieval baseline remains valid only if no KG-derived field or retrieval-derived diagnostic reaches prompt construction, generation, evaluation input preparation, or interpretation as a retrieval signal.

### structured-path definition（downgraded baseline）

`structured-path` is redefined as a downgraded lexical structured-context baseline, not a KG-verified baseline.

Locked downgraded definition:
- It may use triples and paths only as plain lexical text units for candidate context exposure.
- Its retrieval signal must be limited to TF-IDF / character n-gram similarity and lexical overlap.
- It must not use KG verification semantics.
- It must not use path support semantics as ranking authority.
- It must not use topic prior or topic rerank as the main retrieval signal.
- It must not be interpreted as evidence-constrained, verified-KG, path-aware, or proof-bearing retrieval.

Structured-path is therefore a weak lexical-context comparator. It answers: “What happens if the model receives loosely retrieved structured text?” It does not answer: “What happens if verified KG evidence or reasoning paths are used correctly?”

The current implementation evidence shows structured-path contains contamination risks: triple `verified`, `verification_note`, `support_type`, `topic`, reasoning path metadata, `fully_supported`, `missing_edges`, `explanation_goal`, `verification_note`, and topic rerank diagnostics are present in the structured pipeline. Under this lock, those elements are definitionally downgraded and must not be treated as baseline evidence advantages.

### evidence-constrained definition

`evidence-constrained` is the only evidence-aware path.

Contract:
- It may use retrieved `triple_id`, `path_id`, source IDs, and an explicit allowed evidence ID set.
- It may enforce allowed-ID citation boundaries.
- It may use topic hints only as an auxiliary retrieval support signal.
- It may use evidence boundary checks, invalid-ID checks, missing-edge checks, partial-support checks, and semantic-boundary diagnostics.
- It must not expand evidence into unsupported action recommendations.
- It must not turn partial support into complete support.
- It must not convert evidence constraints into production-control instructions.

The evidence-constrained path is the only path allowed to make claims about evidence ID control, citation validity, and semantic-boundary behavior.

## 2. structured-path isolation rule（核心）

The structured-path baseline is locked as an isolated lexical baseline.

Strict isolation rules:
- 禁止使用 triple `verified` 字段 as ranking signal, selection criterion, prompt authority, or interpretation basis.
- 禁止使用 `verification_note`, `source_level`, `support_type`, or any verification-related triple metadata as evidence strength.
- 禁止使用 reasoning_paths metadata as ranking authority or baseline advantage.
- 禁止使用 `fully_supported`, `missing_edges`, `explanation_goal`, `verification_note`, `supporting_triple_ids`, or path support semantics to upgrade answer authority.
- 禁止 topic rerank 作为主信号.
- Topic hints, if present in legacy code, must be treated as non-authoritative auxiliary diagnostics only and cannot define structured baseline quality.
- Structured retrieval must be interpreted as TF-IDF + lexical overlap only.

Allowed structured-path signal:
- lexical similarity between question text and candidate text;
- character n-gram TF-IDF similarity;
- lexical overlap with domain terms;
- no evidence verification semantics.

Baseline contamination rule:
- If a structured-path rerun uses triple verification fields, path metadata, topic-prior dominance, or support/missing-edge metadata as retrieval authority, that rerun is not a clean structured baseline.
- Such a rerun must be labeled `structured-path-contaminated` and cannot be used as a baseline comparison against no-retrieval or evidence-constrained.

This rule removes KG pollution from the structured baseline definition. It does not rewrite the existing runner in this document.

## 3. evidence-constrained boundary rule

The evidence-constrained path may use evidence controls that are forbidden to structured-path.

Allowed:
- `triple_id`
- `path_id`
- source IDs connected to retrieved triples/paths
- allowed evidence ID lists
- evidence ID hallucination checks
- partial-support and missing-edge reporting
- topic hints as auxiliary retrieval support only

Forbidden:
- action expansion beyond directly supported evidence;
- production-control instructions;
- concrete thresholds, doses, device-control parameters, fixed procedures, or automatic-control logic unless directly supported and explicitly within task scope;
- turning adjacent or indirect evidence into a direct conclusion;
- treating missing edges as complete proof;
- treating topic hint as proof.

Boundary interpretation:
- Evidence-constrained may say what evidence supports, what remains unsupported, and what needs human review.
- Evidence-constrained must not convert evidence boundaries into operational prescriptions.

## 4. evaluation invariance rule

Evaluation, taxonomy, and protocol logging are analysis layers only.

Locked invariance rules:
- `evaluation_engine_v1` must not affect retrieval, rerank, prompt construction, candidate selection, or model generation.
- Evaluation scores must be produced after runner outputs exist.
- Evaluation scores must not be fed back into retrieval.
- Evaluation scores must not decide top-k, topic hints, min rerank threshold, allowed IDs, gate context, skeleton selection, or retry behavior.
- Taxonomy is post-hoc semantic-boundary analysis only.
- Taxonomy must not participate in ranking.
- Protocol logging records conditions and outputs; it must not alter path behavior.

Conclusion:
- Retrieval conclusions must be drawn from runner behavior only.
- Evaluation/taxonomy/protocol outputs may support auditability and failure analysis, but cannot create, repair, or justify retrieval performance.

## 5. regression explanation hypothesis

The current residual regression is explained as a retrieval-definition and signal-prior instability, not as proof that the evidence-constrained idea failed.

Hypothesis 1: retrieval distribution shift
- Hold7 and sanity25 expose different semantic-boundary pressure profiles.
- Boundary-heavy samples alter the distribution of question terms, path topics, and evidence candidates.
- A configuration that appears stable on regular explanation samples may shift under protected boundary samples.

Hypothesis 2: filtering shrinkage
- Hard filtering, min-score filtering, or gate narrowing can shrink the candidate pool.
- Shrinkage can remove useful context while preserving adjacent or overly narrow evidence.
- This can increase sensitivity to individual triples/paths and make residual failures appear after a local fix.

Hypothesis 3: rerank prior dominance
- Topic rerank and gate priors can dominate lexical retrieval.
- When the prior is correct, it improves focus.
- When the prior is slightly misaligned, it can overselect adjacent evidence and underselect direct boundary evidence.
- This explains why residual failures can return after a targeted fix: the retrieval prior changes the evidence distribution even when generation constraints remain strict.

Residual regression should therefore be described as:
- retrieval distribution shift;
- filtering shrinkage;
- rerank prior dominance;
- not as a final baseline result;
- not as a reason to run new baselines;
- not as permission to change rerank logic during freeze.

## 6. freeze decision

The system now enters `definition freeze mode`.

Frozen definitions:
- no-retrieval = visible-fields-only model baseline.
- structured-path = downgraded lexical structured-context baseline with no KG verification authority.
- evidence-constrained = evidence-ID bounded path with explicit boundary control.
- evaluation/taxonomy/protocol = post-hoc validation and analysis only.

Freeze prohibitions:
- No rerun is authorized by this document.
- No API execution is authorized.
- No dry-run is authorized.
- No stability-run is authorized.
- No manual scoring is authorized.
- No new baseline comparison is authorized.
- No TSV, triples, or reasoning path modification is authorized.
- No rerank logic change is authorized.
- No retrieval logic change is authorized during definition freeze.

Allowed during definition freeze:
- evaluation-layer specification updates;
- taxonomy wording updates;
- protocol-log schema clarification;
- documentation that preserves the locked definitions.

Future rerun gate:
- Any future hold7 or sanity25 rerun must first certify that structured-path is isolated under this lock.
- Any future structured-path result that still uses KG verification fields, reasoning path metadata, or topic-rerank dominance must be marked contaminated and excluded from clean baseline comparison.

## Readiness Decision

Decision: `DEFINITION_LOCKED`

Readiness for v3.2 stabilization freeze phase: yes, for definition freeze and analysis stabilization only.

Execution readiness: no. The current definition lock explicitly forbids rerun, API execution, dry-run, stability-run, manual scoring, baseline comparison execution, TSV modification, triple/path modification, retrieval logic modification, and rerank logic modification.

Structured baseline readiness: conditionally locked but not execution-ready until its downgraded lexical-only isolation is certified. The baseline definition is frozen now; implementation-level rerun is blocked until KG/verification/path-metadata contamination is excluded or explicitly labeled contaminated.

