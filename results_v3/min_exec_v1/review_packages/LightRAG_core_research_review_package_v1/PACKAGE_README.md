# LightRAG core research review package v1

## Package purpose

This package is a byte-identical, explicitly whitelisted text snapshot for user upload and GPT independent review of the LightRAG aquaculture research project.

It is limited to 31 named source assets:

- 7 authority and planning files;
- 11 method-code files;
- 6 data and knowledge files;
- 7 upstream baseline-foundation and dependency files.

The exact relative paths, sizes, raw SHA-256 identities, asset classes, authority statuses, sensitive-scan statuses, and copy-identity results are recorded in `package_manifest.tsv`.

Reporting timezone: `Asia/Singapore`.

## Corrected whitelist boundary

The preceding package attempt stopped fail-closed because the whitelist incorrectly named:

`v3_2_experiment_definition_lock.md`

This package uses the sole authorized correction:

`results_v3/min_exec_v1/v3_2_experiment_definition_lock.md`

No root-level replacement file was created, copied, moved, renamed, or modified.

## P0 boundary

P0 remains:

`P0_INFRASTRUCTURE_SUBSTAGE_CLOSED_WITH_RESIDUAL_LIMITATIONS_NO_EXECUTION_AUTHORIZED`

P0 is closed but did not pass. P1–P4 were not run. Corrected v3 was not created and is not authorized.

This package does not reopen P0 and does not grant execution authority.

## Package structure

```text
LightRAG_core_research_review_package_v1/
├── PACKAGE_README.md
├── package_manifest.tsv
├── authority/planning files at their original relative paths
├── method-code files at their original relative paths
├── data/knowledge files at their original relative paths
├── lightrag/
│   ├── base.py
│   ├── lightrag.py
│   ├── operate.py
│   └── llm/openai.py
├── references_v3/source_registry.tsv
└── results_v3/min_exec_v1/
    └── whitelisted authority, planning, and definition-lock files
```

All 31 source copies preserve their original project-relative paths and are byte-identical to their source assets.

## File-category roles

### Authority and planning

These files establish the current project inventory, P0 closure, prior authoritative reconciliation, project-wide status, Stage B design boundary, publication-upgrade blueprint, and v3.2 experiment-definition lock.

Earlier reports may contain historical next-step recommendations. The later P0 closure and current stage instructions govern where they differ.

### Method code

These files expose the no-retrieval, structured-path, and evidence-constrained runners; the evidence controller; evaluation and semantic-taxonomy layers; protocol and minimal orchestration; stability and annotation helpers; and the static definition checker.

Their inclusion enables code review. It does not certify correctness or authorize execution.

### Data and knowledge

These files expose the current development triples, reasoning paths, calibration questions, synthetic state cases, empty source-registry baseline, and source-verification work table.

They are not an untouched formal independent test set or completed publication-grade provenance chain.

### Upstream baseline foundation

These files expose the upstream LightRAG class, retrieval operations, query/storage abstractions, OpenAI-compatible adapter, historical v2 naive-RAG runner, dependency list, and package metadata.

They provide baseline implementation context and are not current formal experiment results.

## Explicit exclusions

The package does not contain:

- `.env`, API keys, tokens, base URLs, cookies, credentials, proxies, or secrets;
- `.venv`, `.git`, `.idea`, caches, storage directories, response caches, or full-document stores;
- PDF, XLSX, pyc, `.DS_Store`, backup directories, or historical result directories;
- source binaries or recursively copied project directories;
- the previous external blocked report, because it is not one of the 31 package-copy whitelist entries.

Static scanning found no suspected real secret value, literal Bearer/Cookie credential, or private endpoint in the 31 whitelisted source files. Ordinary field names, environment-variable names, and example placeholders were not treated as secrets.

## Non-claims

This package does **not** mean:

- the code passed tests or release validation;
- the method is frozen;
- P0 passed;
- an experiment was executed or completed;
- historical results are current authoritative performance evidence;
- the data are a formal independent benchmark;
- the package is a deployment or automatic-control artifact.

It is only a frozen review package for user upload and GPT independent project review.
