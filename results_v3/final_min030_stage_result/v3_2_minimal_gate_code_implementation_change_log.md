# v3.2 Minimal Gate Code Implementation Change Log

## Scope

- API/runner/dry-run/rerun/evaluation executed: no
- Python/test/format command executed: no
- Formal knowledge files modified: no
- Code modified: run_evidence_constrained_path_tests_v3.py only

## Modified Runner Areas

### EvidenceQuestionResult

Added `v3_2_gate_context` to the result dataclass so manual rerun outputs can show which v3.2 gates were active for each sample.

### v3.2 gate context detection

Added `detect_v3_2_gate_context(record)` and `_record_gate_text(record)`.

Implemented topic-pattern gates:

- `ph_health_stress`
- `ammonia_management`
- `water_exchange_management`

The gates are triggered by visible question/safety text patterns, not by sample ID alone.

### v3.2 rerank promote/demote layer

Added:

- `_adjust_retrieved_item`
- `_v3_2_gate_adjustment`
- `apply_v3_2_target_gate`

The layer runs after base topic rerank and optional traceability gate, before min-score filtering and prompt construction.

Implemented behavior:

- `ph_health_stress`: promotes PV3_011 / TV3_073 / TV3_074; demotes PV3_006, PV3_013, PV3_012 and adjacent low-temperature, aeration-trial, ammonia, water-exchange evidence as boundary/background.
- `ammonia_management`: promotes PV3_013 / TV3_077 / TV3_078; demotes filtration/cleaning operation evidence and compound-risk evidence unless secondary.
- `water_exchange_management`: promotes PV3_012 / TV3_075 / TV3_076; demotes PV3_002 / PV3_006 / PV3_013 to secondary context.

### v3.2 prompt constraints

Added `build_v3_2_gate_prompt_constraints(gate_context)`.

`build_prompt(...)` now accepts `gate_context` and appends topic-specific prompt constraints:

- pH-health/stress evidence must be primary for pH-low/stress cases.
- ammonia behavior/feeding signals are testing triggers, not direct diagnosis.
- water exchange/treatment is a management mechanism, not recovery or feeding-resume evidence.

### Chinese forbidden semantic gate

Added:

- `POSITIVE_CHINESE_SEMANTIC_TERMS`
- `NEGATED_CHINESE_SEMANTIC_PHRASES`
- `CHINESE_BOUNDARY_MARKERS`
- `_sentence_has_boundary_marker_before_term`
- `detect_chinese_forbidden_semantic_risks(answer, gate_context=None)`

The detector works at sentence level and appends tags such as:

- `chinese_semantic_fail:P0:<term>`
- `chinese_semantic_fail:P1:<term>`
- `chinese_semantic_warning:P2:<term>`

It does not replace invalid evidence ID checks, internal leakage checks, or retry logic.

### run_records integration

Integrated:

- gate context detection before retrieval;
- v3.2 rerank adjustment after existing rerank/gate logic;
- prompt constraints through `build_prompt`;
- Chinese semantic risk tags into `non_evidence_risks`.

### write_results integration

Added `v3_2_gate_context` to per-sample metadata in result output.

## Not Modified

- aquaculture_triples_v3.tsv
- aquaculture_reasoning_paths_v3.md
- question TSV files
- topic tags
- source files
- sealed/baseline/hold/scoring history
- prompt files

## Validation Status

No code execution was performed by request. This patch requires user manual targeted rerun for behavioral validation.
