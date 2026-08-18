# C2-B P0 Corrected v2 Successor Synthetic Capability Artifacts

This immutable versioned successor contains only artificial, pure-local fixtures
and inert implementation artifacts for a future, separately authorized C2-B
capability preflight. It supersedes no historical bytes in place.

No file in this directory is a result of P1–P4 execution. No fixture contains candidate, DOI, publication, or source-derived content.

## Frozen boundaries

- Exactly 57 case IDs are defined in `expected_results.tsv`; P4 is a non-case closure.
- The case-to-gate map is frozen in code and must match the bound matrix.
- Case runners emit canonical observation evidence only. They cannot submit an
  assertion result.
- A closed central registry binds exactly 57 assertion IDs to deterministic
  predicates over observation evidence and frozen fixture parameters.
- P1, P2, and P3 produce hash-bound `PhaseResultBundle` objects. The first
  central assertion failure produces `NOT_RUN` results for every remaining
  case in that phase and prevents downstream phase execution.
- P4 accepts only verified phase bundles, reconstructs exactly 57 ordered
  `PASS`/`FAIL`/`NOT_RUN` results, preserves P1/P2 writer identities, and
  derives the eight-candidate ledger without caller-supplied readiness fields.
- Execution requires a detached independently reviewed authorization capability.
- Every execution entry rebinds both inventories to actual module/payload
  bytes, all 57 catalog cases, the matrix, catalog, tool lock, manifest,
  parent hashes, exact paths, file types, links, collisions, and frozen modes.
- The exact root is three directories and twenty regular files; no path is ignored.
- The only permitted network endpoint is an explicitly supplied loopback address.
- Every executable component requires an explicit synthetic root.
- Importing a module performs no network, filesystem mutation, fixture execution, subprocess execution, or test execution.
- No module reads the inherited environment.
- No default entry point executes P1, P2, P3, or P4.
- Authorization scope, phase/command, token ID/commitment, and expiry syntax
  are statically validated. Runtime single-use consumption is deliberately not
  claimed by this successor.
- Candidate IDs, DOI-like strings, external URLs, and non-loopback hosts are
  rejected from fixtures and P1-P3. Only the exact eight frozen IDs are allowed
  inside the P4 governance ledger.
- The atomic writer exposes only the macOS `renameatx_np(..., RENAME_EXCL)` publication path.
- The HTML wrapper has one parser family (`html5lib`); the PDF wrapper has one extractor family (`pdftotext`).
- There is no browser DOM, OCR, alternate tool, copy, rename, replace, retry, or manual-repair fallback.

```text
P0_TEST_ARTIFACT_FREEZE=IMPLEMENTED_AND_FROZEN_NOT_EXECUTED
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
html5lib_status=UNAVAILABLE_NOT_INSTALLED
pdftotext_status=UNAVAILABLE_NOT_INSTALLED
tool_capability_resolution_status=DEFERRED_TO_SEPARATE_STAGE
single_use_runtime_enforcement=NOT_IMPLEMENTED_NOT_AUTHORIZED
real_C2B_execution_authorized=false
```
