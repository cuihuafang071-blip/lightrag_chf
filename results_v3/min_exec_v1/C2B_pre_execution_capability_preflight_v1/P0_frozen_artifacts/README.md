# C2-B P0 Frozen Synthetic Capability Artifacts

This directory contains only artificial, pure-local fixtures and inert implementation artifacts for a future, separately authorized C2-B capability preflight.

No file in this directory is a result of P1–P4 execution. No fixture contains candidate, DOI, publication, or source-derived content.

## Frozen boundaries

- Exactly 57 case IDs are defined in `expected_results.tsv`.
- The only permitted network endpoint is an explicitly supplied loopback address.
- Every executable component requires an explicit synthetic root.
- Importing a module performs no network, filesystem mutation, fixture execution, subprocess execution, or test execution.
- No module reads the inherited environment.
- No default entry point executes P1, P2, P3, or P4.
- Candidate IDs, DOI-like strings, external URLs, and non-loopback hosts are rejected.
- The atomic writer exposes only the macOS `renameatx_np(..., RENAME_EXCL)` publication path.
- The HTML wrapper has one parser family (`html5lib`); the PDF wrapper has one extractor family (`pdftotext`).
- There is no browser DOM, OCR, alternate tool, copy, rename, replace, retry, or manual-repair fallback.

```text
P0_TEST_ARTIFACT_FREEZE=IMPLEMENTED_AND_FROZEN_NOT_EXECUTED
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
```
