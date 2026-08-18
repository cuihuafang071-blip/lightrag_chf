# Stage2F-E0 evidence identity lineage readonly audit summary v1

`LINEAGE_ROOT_CAUSE_DECISION = B_V1_IMPLEMENTATION_NONCONFORMANT`

All 208 v1 EVIDENCE_SUPPORT fingerprints reproduce exactly from the historic v1 conformance-vector behavior: `locator_type` was serialized as the support-role value. This is not a current-v2-derived historical input. The v1 profile declared the field but did not freeze its semantic derivation; the v2 profile instead classifies the frozen Stage2F-D `table_or_figure` values.

- Transition rows / exact upstream keys recovered: 208 / 208
- v1 evidence reproduced / not reproduced: 208 / 0
- v2 evidence reproduced: 208 / 208
- Locator type changed: 208
- Source artifact changed: 0 (same path and PDF SHA-256 for all 208)
- Serialization behavior changed: 0 (same field order, UTF-8 byte lengths, LF)
- Profile-only hypothesis: 0/208 matches when historical locator_type is preserved and only profile/source/claim values are replaced.
- Unresolved rows: 0
- Root-cause group counts: B_V1_IMPLEMENTATION_NONCONFORMANT=208

No existing file was modified. No formal ID was instantiated and no formal admission was performed.

`NEXT_READINESS = READY_FOR_STAGE2F_E0_DOCUMENTATION_AND_LINEAGE_PACKAGE_CORRECTION_PLANNING_ONLY`
