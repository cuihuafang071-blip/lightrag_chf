# Stage2F-E0 formal ID materialization profile v1

`stage2f_e0_id_profile_v1` freezes UTF-8 strict, NFC, LF, no BOM, whitespace collapse, identity casefold, and length-prefixed canonical serialization: `<field_name>|<present_flag>|<utf8_byte_length>|<normalized_value>\n`. SHA-256 full fingerprints use lowercase hex; prospective visible tokens are the first 24 hexadecimal characters, uppercase.

SOURCE common field order: profile version, entity type SOURCE, source identity basis, source identity basis version; DOI adds canonical DOI, and bibliographic basis adds author count, authors in original order, normalized title, year, venue. CLAIM order: profile version, entity type CLAIM, source full fingerprint, pre-admission candidate fingerprint. EVIDENCE_SUPPORT order: profile version, entity type, source and claim full fingerprints, support role, locator fingerprint, locator type, source artifact SHA-256.

Future `SRC/CLM/EVR` templates are not instantiated in E0. Full-hash or within-entity visible-token collision is fail-closed; no suffix, extension, salt, row-order fallback, or manual exception is allowed.
