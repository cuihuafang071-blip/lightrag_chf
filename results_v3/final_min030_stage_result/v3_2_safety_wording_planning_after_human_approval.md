# v3.2 Safety Wording Planning After Human Approval

This safety wording plan is for future candidate implementation authorization review only. It does not implement wording in formal knowledge artifacts.

## Safety Goals

- Prevent immediate resume feeding implications.
- Prevent one-time corrective action implications.
- Prevent "water exchange equals recovery" implications.
- Prevent background perception evidence from implying water-quality operations.
- Prevent adjacent_only or source_gap claims from becoming direct rules.

## Forbidden Phrases / Concepts

Do not use these as candidate implementation wording:
- "Resume feeding immediately after pH stabilizes."
- "Resume feeding after water exchange."
- "Water exchange means the system has recovered."
- "Water treatment confirms recovery."
- "A single water exchange resolves the water-quality event."
- "Observed feeding activity proves water quality is safe."
- "Multimodal perception confirms water-quality recovery."
- "After pH fluctuation, feeding can resume once fish are observed."
- "After water exchange, feeding cannot resume immediately" as a formal rule without direct source.
- "Any reduced feeding means ammonia."

## Required Safer Substitutions

| unsafe direction | safer planning wording | required gate |
|---|---|---|
| Immediate feeding recovery after pH issue | "pH abnormality should remain framed as a fish-health/stress risk; no feeding recovery rule is planned." | pH-health/stress |
| pH abnormality directly reduces feeding | "pH/feeding relationship remains adjacent_only and non-direct unless additional formal support is approved." | pH-health/stress |
| Water exchange equals recovery | "Water exchange and treatment are water-quality management mechanisms, not proof of full system or biological recovery." | water-exchange-management |
| Feeding recovery after water exchange | "Post-water-exchange feeding recovery remains a source_gap and is excluded from candidate implementation." | water-exchange-management |
| Ammonia guidance generalized to all events | "Feed-load control wording is ammonia-specific and tied to ammonia presence/testing context." | ammonia-management |
| Background perception drives operations | "Perception sources support feeding-state monitoring background only and do not determine water-quality operations." | multimodal-perception |

## Approved Safety Wording Patterns

Candidate planning may use these patterns later, subject to implementation authorization:
- "May affect fish health/stress/welfare" for pH and unstable water quality.
- "Should be treated as water-quality management context" for water exchange/treatment.
- "When ammonia is present or suspected, water-quality testing and feed-load control are candidate boundaries" for ammonia-specific planning.
- "Background-only perception evidence may help describe feeding-state monitoring features" for multimodal sources.

## Claim-Specific Safety Notes

| claim_id | safety status | wording guardrail |
|---|---|---|
| CLAIM_PH_001 | approved, conservative | Health/physiology only; no recovery. |
| CLAIM_PH_002 | approved, conservative | Stress/welfare only; no scored operation rule. |
| CLAIM_PH_003 | adjacent_only | Label non-direct; do not implement pH-to-feeding-stability rule. |
| CLAIM_PH_004 | source_gap | Exclude from candidate wording except as missing direct source. |
| CLAIM_WX_001 | approved, conservative | Water-quality fluctuation/welfare only; no recovery timing. |
| CLAIM_WX_002 | approved, conservative | Exchange/treatment as management only; no recovery conclusion. |
| CLAIM_WX_003 | adjacent_only | Boundary hypothesis only; not a direct rule. |
| CLAIM_WX_004 | source_gap | Exclude from candidate wording except as missing direct source. |
| CLAIM_NH3_001 | approved, ammonia-specific | Keep ammonia-specific; do not generalize. |
| CLAIM_NH3_002 | approved, ammonia-specific | Testing/feed-load control only under ammonia context. |
| CLAIM_MM_001 | background_only | Perception background only; no operation. |
| CLAIM_MM_002 | background_only | Perception background only; no operation. |

## Future Authorization Safety Checklist

Before any future implementation authorization:
- Check proposed wording for "resume", "recover", "recovery", "immediate", "after water exchange", "after pH fluctuation", and "confirmed safe".
- Check that any feed-load control sentence is ammonia-specific.
- Check that background-only sources are not cited for intervention language.
- Check that source_gap claims are absent from candidate rules.
- Check that adjacent_only claims are not presented as direct rules.
