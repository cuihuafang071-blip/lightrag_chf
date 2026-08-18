# Stage2F-E0 formal ID materialization profile v2

Profile version: `stage2f_e0_id_profile_v2`. Formal-ID instantiation is prohibited in E0.

## Core constants

- encoding: UTF-8 strict
- Unicode normalization: NFC
- line ending: LF
- BOM: forbidden
- hash: SHA-256
- visible token: first 24 hexadecimal characters of full SHA-256, uppercase
- source_identity_basis_version: fixed literal `stage2f_e0_id_profile_v2`; derivation rule: it equals `profile_version` in v2 and is serialized in every SOURCE payload.

## Deterministic processing order

strict UTF-8 decode → NFC → field-specific normalization → whitespace collapse → trim → specified field casefold → UTF-8 byte length → length-prefixed serialization → SHA-256.

Whitespace collapse replaces every nonempty Unicode whitespace run with one ASCII space. Text processing is fail-closed on invalid UTF-8.

## Field rules

DOI: remove exactly one leading `https://doi.org/`, `http://doi.org/`, `https://dx.doi.org/`, `http://dx.doi.org/`, or `doi:` prefix case-insensitively after NFC/collapse/trim; collapse/trim again; Unicode-casefold; then require `^10\.\d{4,9}/\S+$`. Whitespace, a second DOI prefix, more than one DOI token, or a failed match is fail-closed.

Casefold fields: `canonical_doi`, `ordered_author_0001..N`, `exact_title_identity`, `venue_identity`, and the conformance-only `identity_text`. Case-preserved fields: `profile_version`, `entity_type`, `source_identity_basis`, `source_identity_basis_version`, `publication_year`, `ordered_authors_count`, all SHA-256 fields, `support_role`, and `locator_type`.

Authors: split `ordered_authors_display` only on ASCII semicolon U+003B; preserve order; NFC/collapse/trim/casefold each member; reject zero or empty members; serialize count then `ordered_author_0001..N` with four decimal digits. Title and venue are NFC/collapse/trim/casefold. Year is NFC/collapse/trim, case-preserved, and exactly four ASCII digits.

Missing input means a missing key, null, empty after normalization, or literal `NOT_REPORTED` after normalization. It serializes as present_flag `0` and an empty value; all other inputs serialize with present_flag `1`. `NOT_REPORTED` is never a present identity value.

`support_role` comes from the Stage2F-D locator-map `locator_role` and is exactly `DIRECT_RESULT` or `METHOD_BOUNDARY`. `locator_type` comes deterministically from the same row's `table_or_figure`: Table prefix → TABLE; Figure prefix → FIGURE; Supplementary Table/Figure prefix → SUPPLEMENTARY_ARTIFACT; Not reported/None/N/A → SECTION_ONLY; otherwise → SECTION_OR_NARRATIVE. Either role may use any allowed type; every claim has exactly one of each role.

## Serialization and fields

Each field is exactly `<field_name>|<present_flag>|<utf8_byte_length>|<normalized_value>\n`, with ASCII field name, 0/1 flag, UTF-8 byte length, LF after every field including the final field, UTF-8, no BOM and no CR.

SOURCE common order: profile_version, entity_type, source_identity_basis, source_identity_basis_version. DOI adds canonical_doi. BIBLIOGRAPHIC_FINGERPRINT adds ordered_authors_count, ordered_author_0001..N, exact_title_identity, publication_year, venue_identity.

CLAIM order: profile_version, entity_type, source_full_fingerprint_sha256, pre_admission_candidate_fingerprint_sha256.

EVIDENCE_SUPPORT order: profile_version, entity_type, source_full_fingerprint_sha256, claim_full_fingerprint_sha256, support_role, locator_fingerprint_sha256, locator_type, source_artifact_sha256.

Future templates (not instantiated here): `SRC-{SOURCE_24HEX}`, `CLM-{SOURCE_24HEX}-{CLAIM_24HEX}`, `EVR-{SOURCE_24HEX}-{CLAIM_24HEX}-{EVIDENCE_24HEX}`.

Any full-hash or visible-token collision is fail-closed. Random salts, suffixes, row-order fallbacks, token extensions, and manual exceptions are prohibited. The JSON file is the exact structured counterpart of this profile.
