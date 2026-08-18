# Stage2F-E0 documentation and lineage package correction note v1

## Purpose and boundary

This documentation-only correction incorporates the completed readonly evidence-identity lineage audit and the two independent GPT reviews into the Stage2F-E0 closure package. It does not alter any v2 identity input, canonical payload, fingerprint, visible token, claim, locator association, or Stage2F-D v2 artifact.

## Authoritative lineage finding

`LINEAGE_ROOT_CAUSE_CATEGORY = B_V1_IMPLEMENTATION_NONCONFORMANT`

`AUTHORITATIVE_ROOT_CAUSE_DESCRIPTION = HISTORIC_V1_LOCATOR_TYPE_MATERIALIZATION_DEFECT_WITH_V1_PROFILE_SEMANTIC_UNDERSPECIFICATION`

For all 208 EVIDENCE_SUPPORT identities, v1 serialized `locator_type` as the support-role value. The v1 profile froze the `locator_type` field position, but did not freeze its semantic derivation rule. Therefore this is a historic materialization defect under a semantically underspecified v1 profile; this note does not claim a violation of an explicitly frozen v1 locator-type derivation rule.

v2 classifies `locator_type` deterministically from the frozen Stage2F-D `table_or_figure` value. The 208 evidence fingerprint transitions are explained by: (1) v1-to-v2 profile_version change; (2) transitive source fingerprint change; (3) transitive claim fingerprint change; and (4) historic role-as-type to Stage2F-D table_or_figure-based locator-type classification.

The following remain unchanged: support_role, locator_fingerprint_sha256, source_artifact_sha256, canonical field order, UTF-8 byte-length serialization, LF behavior, claim semantics, locator associations, and the 18/104/208/330 population.

## Current boundary

Allowed work in this correction is documentation, lineage packaging, blocker history, closure summary, and manifest closure only. Prohibited work includes changing v2 profiles, vectors, canonical payloads, fingerprints, tokens, populations, claim semantics, locator associations, Stage2F-D v2, formal IDs, formal admission, KB/path/model/API/experiment activity, web retrieval, download, and OCR.

`STAGE2F_E0_CLOSED = NO`
