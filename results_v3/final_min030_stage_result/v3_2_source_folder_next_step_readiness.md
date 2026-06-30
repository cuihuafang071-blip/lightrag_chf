# v3.2 Source Folder Next Step Readiness

Readiness choice:

## 1. Can proceed to human approval for selected verified_candidate items, not implementation.

This is the selected readiness state because:
- The source folder contains enough readable formal sources to support selected pH, water-quality fluctuation, ammonia, stress, RAS stability and water-exchange-as-management claims.
- The source folder contains enough readable background sources to support multimodal feeding perception and pond feeding monitoring claims.
- Some direct implementation boundaries remain source gaps, especially post-pH-fluctuation and post-water-exchange feeding recovery.
- Human approval is required before any candidate implementation.

## Scan Summary

| metric | value |
|---|---:|
| Files scanned in `source` | 16 |
| Content-readable/reviewable files | 15 |
| PDFs scanned | 11 |
| PDFs with extractable text | 11 |
| XLSX control files readable | 2 |
| Markdown control files readable | 2 |
| Actual CAJ files found | 0 |
| Binary system artifacts ignored | 1 |

Unreadable / pending conversion:
- `.DS_Store`: binary system artifact, ignored.
- No actual `.caj` file found.
- Seed expected `池塘养殖鱼类常见应激反应与应对方法_韦玉勤.caj`, but only `池塘养殖鱼类常见应激反应与应对方法_韦玉勤.pdf` is present. Treat as needs_review, not pending_text_verification.

## Direct Support Status

Claims with direct support:
- CLAIM_PH_001
- CLAIM_PH_002
- CLAIM_WX_001
- CLAIM_WX_002
- CLAIM_NH3_001
- CLAIM_NH3_002
- CLAIM_MM_001
- CLAIM_MM_002

Claims with adjacent support but direct source gap:
- CLAIM_PH_003: adjacent only for pH abnormality affecting appetite/feeding stability.
- CLAIM_PH_004: adjacent only; direct source gap for post-pH-fluctuation feeding-resume boundary.
- CLAIM_WX_003: adjacent only for "management tool, not recovery" boundary.
- CLAIM_WX_004: adjacent only; direct source gap for post-water-exchange feeding-resume boundary.

## Source Status Counts

| candidate_status | count | included_items |
|---|---:|---|
| verified_candidate | 8 | SRC_PH_001; SRC_WQ_001; SRC_NH3_001; SRC_STRESS_001; SRC_RAS_001; SRC_MM_002; SRC_POND_001; SRC_FEED_001 |
| needs_review | 3 | SRC_MM_001_ACTUAL; SRC_PENDING_001_ACTUAL; SRC_RAS_OLD |
| source_gap | 2 | MISSING_SRC_PENDING_001_CAJ; seed filename mismatch for SRC_MM_001 expected file |
| reject | 5 | SYS_DS_STORE; CONTROL_README; CONTROL_TEMPLATE; CONTROL_CLAIMS; CONTROL_SEED |
| pending_text_verification | 0 | No actual CAJ file found |

## Next Step

Recommended next step:
1. Send `v3_2_human_approval_packet_after_source_folder.md` to human reviewer.
2. Approve only selected verified_candidate items and explicitly mark background-only sources as background.
3. Resolve `张锋` vs `张铮` seed mismatch.
4. Confirm whether `韦玉勤.pdf` replaces the expected `.caj` or request CAJ conversion/text verification.
5. Collect additional direct sources before any implementation for:
   - Post-pH-fluctuation feeding recovery.
   - Post-water-exchange or post-water-treatment feeding recovery.
   - A strict statement that exchange/treatment is a management action, not proof of full biological/system recovery.

Implementation boundary:
- Do not proceed to v3.2 implementation from this readiness state.
- Do not write formal triples, paths, TSVs or topic tags.
- Do not run experiments or scoring.
- Do not promote needs_review or source_gap items into verified_candidate without human approval.
