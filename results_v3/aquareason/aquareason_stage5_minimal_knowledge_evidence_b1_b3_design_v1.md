# AquaReason Stage 5 Minimal Knowledge Evidence and B1/B3 Design v1

## Material Passport

| Field | Value |
|---|---|
| Artifact type | Stage 5 design and bounded source/claim feasibility audit |
| Status | `DESIGN_ONLY` |
| Project | AquaReason |
| Authority | Stage 4 closed; Stage 5 species/system entry condition passed |
| Created | 2026-08-25 |
| Verification status | `ANALYZED_NOT_IMPLEMENTED` |
| Next gate | GPT design review is mandatory before implementation |

## 1. Scope and authority

This document is the sole Stage 5 V1 design artifact for `STAGE5_MINIMAL_KNOWLEDGE_EVIDENCE_B1_B3_DESIGN_AND_BOUNDED_SOURCE_CLAIM_FEASIBILITY_AUDIT_ONLY`. It freezes an operational RQ2/H2 design, B1/B2/B3 contracts, a minimal Knowledge Evidence scope, deterministic applicability and retrieval rules, a 24-case bounded design, machine-computable metrics, fairness controls, and an implementation entry gate.

The audit used bounded web research to inspect 10 candidate sources and stopped when 8 recommended sources and 22 feasible atomic-claim slots provided DO, pH, temperature, and direct/partial/control coverage. It did not call an LLM API, execute B1/B2/B3, create a corpus, download a literature collection, or modify Stage 3, Stage 4, raw FWI data, or the old LightRAG knowledge base.

`STAGE5_CASES=NOT_FORMAL_TEST`. This is a bounded DEV-like component design, not a formal DEV/TEST split or a final paper score.

## 2. RQ2 / H2 and Stage 5 role

### Frozen RQ2

With observation-side temporal reasoning established, does providing traceable Knowledge Evidence with applicability metadata, relative to LLM plus Temporal Tools:

1. increase Knowledge Attribution Accuracy;
2. increase Supported / Traceable Explanation Rate; and
3. reduce Unsupported Attribution Rate?

### Frozen H2

`B3 = LLM + Temporal Tools + Knowledge Retrieval` is expected to improve knowledge attribution and evidence traceability and reduce unsupported attribution relative to `B2 = LLM + Temporal Tools` on knowledge-required bounded cases.

H2 is a hypothesis, not an established result. The primary contrast is `B2_VS_B3`; B1 is a secondary control.

Stage 5 isolates the Knowledge Evidence contribution while continuing to record temporal metrics as non-regression diagnostics. Explicit `E_knowledge` state and controller actions remain deferred to Stage 6.

## 3. Frozen target aquaculture context

| Context field | Frozen value |
|---|---|
| Species | Rohu (`Labeo rohita`) + Catla (`Catla catla`) |
| Culture system | pond aquaculture |
| Life stage | `UNKNOWN_UNLESS_EXACT_WINDOW_LINKAGE_IS_ESTABLISHED` |
| Salinity regime | `UNKNOWN` |
| Measurement context | continuous water-quality monitoring |
| Management context | production pond; otherwise `UNKNOWN` where unsupported |
| Knowledge variables | DO, pH, temperature only |

Breed-out, Grow-out, and Rearing are historical pond-level metadata. They are not assigned to a continuous-monitoring window without an auditable pond + timestamp + stocking/harvest interval linkage. No inference is made about earthen ponds, intensity, RAS, biofloc, flow-through, freshwater, brackish/marine status, stocking density, or exact life stage.

Knowledge questions are limited to variable relevance, bounded interpretation, and claim-to-context applicability. Disease or causal diagnosis, mortality prediction, feeding/treatment/water-exchange recommendations, dosing, and device control are out of scope.

## 4. B1/B2/B3 baseline contract

| Baseline | Frozen definition | LLM rounds per valid case | Temporal tools | Retrieved claims |
|---|---|---:|---|---|
| B1 | LLM + Knowledge Retrieval | 1 final | No | Yes |
| B2 | LLM + Temporal Tools | up to 2: selection + final | Yes | No |
| B3 | LLM + Temporal Tools + Knowledge Retrieval | up to 2: selection + final | Yes | Yes |

`PRIMARY_RQ2_COMPARISON=B2_VS_B3`. The only intended increment from B2 to B3 is the frozen retrieved Knowledge Evidence package. `SECONDARY_CONTROL=B1`; B1 versus B3 is not the primary RQ2 contrast.

All baselines use the same 24 cases, observation payload, question, public target context, final schema, provider, model, and inference settings:

```text
PROVIDER = DEEPSEEK_OFFICIAL
MODEL = deepseek-v4-flash
DOCUMENTED_MODEL_VERSION = DeepSeek-V4-Flash-0731
INFERENCE_MODE = NON_THINKING
THINKING = {"type":"disabled"}
TEMPERATURE = 0
MAX_TOKENS = 512
STREAM = false
RETRY = 0
REGENERATION = 0
AUTO_REPAIR = 0
```

Stage 4 B2 outputs are not Stage 5 results. Stage 5 changes the question, common schema, 24-case subset, and comparison contract, so B2 must be executed anew only after a later authorization.

Design-only provider-round budget for a complete future run: B1 24; B2 up to 48; B3 up to 48; `MAX_STAGE5_BOUNDED_PROVIDER_ROUNDS=120`.

## 5. Knowledge corpus size and scope

The V1 target is 6–8 sources and 18–24 atomic claims. The bounded audit supports:

```text
RECOMMENDED_SOURCES = 8
ATOMIC_CLAIM_FEASIBLE_COUNT = 22
DO_CLAIM_SLOTS = 8
PH_CLAIM_SLOTS = 6
TEMPERATURE_CLAIM_SLOTS = 8
MINIMAL_CORPUS_FEASIBILITY = PASS
```

The future corpus is a small, frozen claim registry, not a knowledge graph or literature review. It must not expand beyond the three variables or into management actions. Atomic claims must preserve the source's population, context, measurement, temporal scope, and causal strength. A title, abstract, or search snippet alone cannot justify claim text beyond what that locator explicitly supports.

The feasible claim-context distribution is deliberately nontrivial:

| Applicability class | Feasible slots |
|---|---:|
| `APPLICABLE` | 9 |
| `PARTIALLY_APPLICABLE` | 8 |
| `INAPPLICABLE` | 3 |
| `UNKNOWN` | 2 |
| Total | 22 |

This is an audit allocation, not a quota. Future extraction must downgrade or remove a slot if full-locator verification does not support it; it must never fabricate a replacement to preserve counts.

## 6. Source eligibility and candidate-source feasibility matrix

### Eligibility

Eligible evidence is peer-reviewed primary research or a high-quality authoritative technical source with canonical identity and a stable locator. Publisher pages, DOI records, institutional repositories, PMC, ICAR, FAO, and official project pages are discovery/verification routes. Blogs, commercial summaries, search snippets, Wikipedia, AI summaries, and secondary reposts are excluded as formal Knowledge Evidence.

### Candidate identity, access, and admission

| ID | Title; authors; year | Type / journal or organization | DOI or primary URL; version/access identity | Full text | Exact locator feasible | Variables | Stratum | Slots | Decision / reason |
|---|---|---|---|---|---|---|---|---:|---|
| `SRC01` | *Low pH, dissolved oxygen and high temperature induces Thelohanellus rohita infestation in tropical fish, Labeo rohita*; H. Saha, R. K. Saha, D. Kamilya, P. Kumar; 2013 | Primary pond observational study; *Journal of Parasitic Diseases* 37(2):264–270 | [DOI 10.1007/s12639-012-0177-1](https://doi.org/10.1007/s12639-012-0177-1); PMID 24431581 / PMCID PMC3793085 | Yes, PMC | Yes: Methods water/soil quality, Results/Table(s), Discussion | DO, pH, temperature | DIRECT | 3 | `ADMIT`; retain only bounded study associations, never disease diagnosis |
| `SRC02` | *Improving Pond Water Quality*; FAO; n.d. | Authoritative technical manual; FAO Fisheries and Aquaculture | [Stable FAO chapter](https://www.fao.org/fishery/static/FAO_Training/FAO_Training/General/x6709e/x6709e02.htm); accessed 2026-08-25 | Yes, HTML | Yes: §§2.2, 2.4–2.5 and numbered paragraphs | DO, pH, temperature | DIRECT | 7 | `ADMIT`; pond-process and measurement claims only, no target-species threshold inflation |
| `SRC03` | *Manual on polyculture and integrated fish farming in Bangladesh*, ch. 4.1; FAO; n.d. | Authoritative technical manual; FAO | [Stable FAO chapter](https://www.fao.org/4/ac375e/AC375E05.htm); accessed 2026-08-25 | Yes, HTML | Yes: §4.1, Tables 4.1–4.2 | DO | DIRECT | 2 | `ADMIT`; directly names Catla and Rohu in pond-fish table; preserve table provenance |
| `SRC04` | *Catla catla* cultured aquatic species fact sheet; J. K. Jena; 2009 | Authoritative species profile; FAO | [FAO fact sheet](https://www.fao.org/fishery/docs/DOCUMENT/aquaculture/CulturedSpecies/file/en/en_catla.htm); 2009 identity | Yes, HTML | Yes: Habitat and biology; Production systems | temperature | DIRECT | 2 | `ADMIT`; Catla-only claims cannot establish full pair applicability |
| `SRC05` | *Thermal tolerance and oxygen consumption of Indian Major Carps acclimated to four temperatures*; T. Das, A. K. Pal, S. K. Chakraborty, S. M. Manush, N. Chatterjee, S. C. Mukherjee; 2004 | Primary laboratory study; *Journal of Thermal Biology* 29:157–163 | [DOI 10.1016/j.jtherbio.2004.02.001](https://doi.org/10.1016/j.jtherbio.2004.02.001); publisher identity + page-resolved institutional copy | Yes, legal institutional copy located | Yes: Methods, Tables/Figures, Results pp. 157–163 | DO, temperature | PARTIAL | 4 | `ADMIT`; exact target species pair, but advanced-fingerling laboratory exposure |
| `SRC06` | *Oxygen consumption in fry and fingerling stages of Indian major carps analysed using indigenously developed respirometer*; B. C. Mohapatra et al.; 2017 | Primary laboratory study; *Indian Journal of Fisheries* 64(1):91–94 | [DOI 10.21077/ijf.2017.64.1.61272-16](https://doi.org/10.21077/ijf.2017.64.1.61272-16); official ICAR PDF | Yes | Yes: abstract, Table 1, Results, pp. 91–94 | DO | PARTIAL | 1 | `ADMIT`; exact pair, but fry/fingerling and respirometer context |
| `SRC07` | *Growth and health responses to a long-term pH stress in Pacific white shrimp Litopenaeus vannamei*; Q. Yu et al.; 2020 | OA primary experiment; *Aquaculture Reports* 16:100280 | [DOI 10.1016/j.aqrep.2020.100280](https://doi.org/10.1016/j.aqrep.2020.100280); CC BY publisher/institutional full text | Yes | Yes: experimental design, Results tables/figures, Discussion | pH | CONTROL | 2 | `ADMIT`; explicit species and context mismatch provides negative applicability control |
| `SRC08` | *Neuroendocrine and metabolic responses of Pacific whiteleg shrimp Penaeus vannamei exposed to hypoxia stress*; B. Aparicio-Simón, M. Piñón, R. Racotta, I. S. Racotta; 2018 | OA primary experiment; *Latin American Journal of Aquatic Research* 46(2):364–376 | [DOI 10.3856/vol46-issue2-fulltext-12](https://doi.org/10.3856/vol46-issue2-fulltext-12); SciELO full PDF | Yes | Yes: Methods pp. 365–366, Table 1, Results/Discussion | DO | CONTROL | 1 | `ADMIT`; shrimp, seawater/salinity, tank exposure are hard mismatches |
| `SRC09` | *Breathing Underwater: The Most Important Findings From Our Dissolved Oxygen Study*; Thomas Billington; 2024, updated 2025 | Official project study summary; Fish Welfare Initiative | [FWI primary project page](https://www.fishwelfareinitiative.org/post/breathing-underwater-the-most-important-findings-from-our-dissolved-oxygen-study); accessed 2026-08-25 | Yes | Partial: page sections, but underlying methods/tables are not exposed | DO | DIRECT | 2 candidate | `RESERVE`; highly relevant pond/IMC context but inferior locator depth to admitted sources |
| `SRC10` | *Effect of temperature on digestive physiology, immune-modulatory parameters, and expression level of Hsp and LDH genes in Catla catla*; J. Sharma, S. P. Singh, R. Chakrabarti; 2017 | Primary laboratory study; *Aquaculture* 479:134–141 | [DOI 10.1016/j.aquaculture.2017.05.031](https://doi.org/10.1016/j.aquaculture.2017.05.031); publisher abstract identity | Abstract yes; full text not confirmed in this audit | No for result-table extraction without full text | temperature | PARTIAL | 3 candidate | `RESERVE`; `CLAIM_TEXT=PENDING_FULLTEXT_VERIFICATION` until lawful exact locators are checked |

### Applicability context recorded per candidate

| ID | Species / life stage | Culture and salinity | Measurement / management / temporal context |
|---|---|---|
| `SRC01` | Rohu; life stage not safely transferable | fish-farm ponds; salinity not materialized | field water-quality measurements; parasite-prevalence context; repeated observational period |
| `SRC02` | general pond fish; stage-dependent caveats explicit | pond aquaculture; salinity unspecified | field sampling/measurement and pond processes; diel/seasonal context |
| `SRC03` | warm-water pond fish; tables explicitly include Catla and Rohu | pond polyculture; Bangladesh; salinity not established | technical production guidance; exposure-duration qualifiers |
| `SRC04` | Catla; multiple life-stage profile sections | pond/polyculture; salinity not used | authoritative species and production profile; general temporal scope |
| `SRC05` | Rohu + Catla + Mrigal; advanced fingerlings | laboratory acclimation; culture system and salinity not target-matched | thermal-tolerance and oxygen-consumption measurements; 30-day acclimation |
| `SRC06` | Rohu + Catla + Mrigal; advanced fry/fingerlings | acrylic respirometers; freshwater medium | oxygen uptake and lower critical tolerance; short controlled experiments |
| `SRC07` | Pacific white shrimp juveniles | experimental tanks; euryhaline shrimp context | pH 6.5/8.0/9.5 exposure; four weeks |
| `SRC08` | Pacific white shrimp juveniles | individual tanks; seawater at salinity 39 | hypoxia 0.8–1.2 mg/L; 10–480 minutes |
| `SRC09` | Indian Major Carp, not resolved to exact pair in page | six fish-farm ponds | two-month DO observation; official project summary |
| `SRC10` | Catla juveniles (~7.5 g) | glass aquaria; salinity not target-matched | six temperature exposures after 21-day acclimation |

The recommended set is `SRC01`–`SRC08`: 4 direct, 2 partial, and 2 control sources. `SRC09` and `SRC10` remain reserve-only and contribute no admitted slot count.

## 7. Atomic-claim eligibility and claim-feasibility matrix

### Admission rule

An admitted V1 claim must be one bounded proposition that can be traced to a source version and exact locator. It must state only the source-supported association, response, threshold, or physical relationship and retain material qualifiers. Causal strength cannot be upgraded. Abstract-only slots remain pending until lawful full-text verification. Long quotations are prohibited; future claims are short paraphrases.

This audit proves extraction feasibility; it does not create the final claim corpus. Proposed paraphrases below must be checked against their exact locator during implementation. If that check fails, the slot is removed or marked `PENDING_FULLTEXT_VERIFICATION`.

### Claim feasibility

| Slot | Source | Variable | Proposed bounded claim scope / claim type | Expected applicability | Exact locator | Strength | Future extraction admissible | Notes |
|---|---|---|---|---|---|---|---|---|
| `KFS01` | `SRC01` | DO | In the studied Rohu ponds, lower DO was associated with higher *T. rohita* infestation measures; observational association | `UNKNOWN` | PMC Results/Discussion and data table | Primary observational | Yes | Pathogen context is not known for target windows; never use for diagnosis |
| `KFS02` | `SRC02` | DO | Warmer pond water holds less dissolved oxygen and can increase oxygen shortage risk; physical/technical relation | `APPLICABLE` | §2.4, para. 4; §2.5 | Authoritative technical | Yes | No species threshold asserted |
| `KFS03` | `SRC02` | DO | Pond DO varies with photosynthesis, respiration, temperature, and stratification over a diel cycle; system-process relation | `APPLICABLE` | §§2.4–2.5, numbered paragraphs | Authoritative technical | Yes | Supports bounded temporal interpretation, not causal diagnosis |
| `KFS04` | `SRC03` | DO | Continuous low-DO exposure in warm-water pond fish is associated with reduced appetite/growth; bounded production relation | `APPLICABLE` | §4.1, Table 4.1 | Authoritative technical | Yes | Preserve duration qualifier |
| `KFS05` | `SRC03` | DO | The cited pond-fish table lists Catla and Rohu under the same species-specific low-DO reference value; source-table fact | `APPLICABLE` | §4.1, Table 4.2 | Authoritative synthesis | Yes | Not an action threshold; preserve original table attribution |
| `KFS06` | `SRC05` | DO | Oxygen consumption in both Rohu and Catla changed across controlled acclimation temperatures; physiological response | `PARTIALLY_APPLICABLE` | Results table/figure and text, pp. 157–163 | Primary experimental | Yes | Advanced fingerlings; laboratory context |
| `KFS07` | `SRC06` | DO | Oxygen consumption differs by target species and developmental stage under respirometer conditions; physiological response | `PARTIALLY_APPLICABLE` | Abstract, Table 1, Results pp. 91–94 | Primary experimental | Yes | Target window life stage unknown |
| `KFS08` | `SRC08` | DO | Pacific white shrimp exposed to controlled seawater hypoxia showed measured metabolic/neuroendocrine responses; control response | `INAPPLICABLE` | Methods pp. 365–366; Table 1 and Results | Primary experimental | Yes, control only | Hard species and salinity/system mismatch |
| `KFS09` | `SRC01` | pH | In the studied Rohu ponds, lower pH was associated with higher infestation measures; observational association | `UNKNOWN` | PMC Results/Discussion and data table | Primary observational | Yes | Material pathogen context absent from Stage 5 cases |
| `KFS10` | `SRC02` | pH | The manual identifies sunrise pH 6.5–8.5 as generally suitable for pond-fish production; bounded technical range | `APPLICABLE` | §2.2, paras. 3–5 | Authoritative technical | Yes | General pond range, not exact pair physiology threshold |
| `KFS11` | `SRC02` | pH | Pond pH normally changes across day/night with photosynthesis and respiration; system-process relation | `APPLICABLE` | §2.2, paras. 6–7 | Authoritative technical | Yes | Supports timing-aware interpretation |
| `KFS12` | `SRC02` | pH | Effects of extreme pH depend on species, size/life stage, and environmental context; bounded caveat | `APPLICABLE` | §2.2, paras. 3–5 | Authoritative technical | Yes | Supports abstention/partial-support cases |
| `KFS13` | `SRC07` | pH | White shrimp juveniles exposed for four weeks to pH 6.5 or 9.5 showed source-specific health/growth effects; control response | `INAPPLICABLE` | Experimental design, Results tables/figures | Primary experimental, OA | Yes, control only | Shrimp and experimental context mismatch |
| `KFS14` | `SRC07` | pH | Low- and high-pH exposures produced distinct gut/histological response patterns in white shrimp; control response | `INAPPLICABLE` | Results/Discussion figures and sections | Primary experimental, OA | Yes, control only | Cannot transfer to Rohu/Catla |
| `KFS15` | `SRC01` | temperature | Higher temperature was associated with greater infestation measures in the studied Rohu ponds; observational association | `PARTIALLY_APPLICABLE` | PMC Results/Discussion and data table | Primary observational | Yes | Rohu-only and disease-context limited |
| `KFS16` | `SRC02` | temperature | Higher pond temperature lowers oxygen saturation capacity; physical relationship | `APPLICABLE` | §2.4, para. 4 | Authoritative technical | Yes | Does not imply a biological cause in a case |
| `KFS17` | `SRC02` | temperature | Thermal stratification and turnover can alter the vertical distribution of pond DO; system-process relation | `APPLICABLE` | §2.4, paras. 7–9 | Authoritative technical | Yes | Only bounded interpretation; no management action |
| `KFS18` | `SRC04` | temperature | FAO reports Catla growth as best within a stated temperature range; species-profile range | `PARTIALLY_APPLICABLE` | Habitat and biology | Authoritative species profile | Yes | Catla-only; cannot stand for the full pair |
| `KFS19` | `SRC04` | temperature | FAO describes Catla as eurythermal and records a minimum tolerance context; species-profile constraint | `PARTIALLY_APPLICABLE` | Historical background; Habitat and biology | Authoritative species profile | Yes | Catla-only and not window/life-stage specific |
| `KFS20` | `SRC05` | temperature | Acclimation temperature shifted thermal tolerance measures in both Rohu and Catla advanced fingerlings; physiological response | `PARTIALLY_APPLICABLE` | Methods, Table 1, Results | Primary experimental | Yes | Exact pair, laboratory/life-stage limitation |
| `KFS21` | `SRC05` | temperature | The experiment estimated a final preferred-temperature interval for Indian Major Carps under its protocol; bounded experimental estimate | `PARTIALLY_APPLICABLE` | Abstract, Results, Discussion | Primary experimental | Yes | Do not convert to a pond management threshold |
| `KFS22` | `SRC05` | temperature | Thermal-tolerance values differed by species and acclimation condition; heterogeneity claim | `PARTIALLY_APPLICABLE` | Table 1 and Results | Primary experimental | Yes | Supports partial rather than universal attribution |

No `CONFLICTING` conclusion class is added: the audit found no need for a claim-level conflict case to test V1. Negative controls are clear applicability mismatches, not evidence conflicts.

## 8. Knowledge Evidence schema

The future frozen V1 registry schema is:

```text
claim_id
claim

source_id
source_version
locator

species
life_stage
culture_system
salinity_regime
measurement_method
management_context
temporal_context

applicability
applicability_basis

knowledge_evidence_hash
```

`knowledge_evidence_hash` is the hash of a canonical serialization of the complete frozen claim record. Source version may be DOI/version for articles or access identity plus content hash for a mutable web source.

`applicability` and `applicability_basis` are evaluator-side gold for a claim-context pair. They are not model-visible in B1/B3. Applicability must not be permanently stored as a claim-only property.

## 9. Applicability semantics and deterministic rule

Allowed classes are exactly `APPLICABLE`, `PARTIALLY_APPLICABLE`, `INAPPLICABLE`, and `UNKNOWN`.

For each `(claim, target_context)` pair, apply these rules in order:

1. **Hard conflict first.** A material mismatch in species or a system-dependent claim from shrimp, marine cage, brackish/marine, RAS, or another conflicting system gives `INAPPLICABLE`.
2. **Missing material context.** If a missing species, life-stage, salinity, system, or exposure qualifier prevents a defensible judgment, give `UNKNOWN`; do not force partial applicability.
3. **Species compatibility.** Evidence explicitly covering both Rohu and Catla may proceed to the remaining checks. One target species only is at most `PARTIALLY_APPLICABLE` for the pair. Broader Indian Major Carp evidence is normally partial unless both target species and the exact claim scope are explicit. Unrelated species-specific evidence is inapplicable.
4. **Culture compatibility.** Compatible pond evidence may be applicable. A laboratory/tank physiology claim may be partial, but it cannot become a pond-management threshold. System-dependent RAS, cage, biofloc, shrimp-pond, marine, or brackish claims are inapplicable when materially mismatched.
5. **Life stage.** Target life stage is unknown. Fry, larval, juvenile, fingerling, or broodstock-specific claims are normally partial or unknown depending on stage dependence; they are not fully applicable by default.
6. **Salinity.** Target salinity is unknown. A claim materially dependent on marine, brackish, or a specified salinity cannot be fully applicable.
7. **Direct compatibility.** Only when material species/system/context dimensions match, or the claim is a context-compatible physical pond-water process not species dependent, may the result be `APPLICABLE`.

Gold is produced from structured metadata plus this frozen rule. Bounded manual review is permitted only for ambiguity and must record a short basis. Unresolved ambiguity becomes `UNKNOWN`; no LLM labels, embeddings, continuous scores, or runtime vocabulary changes are allowed.

## 10. 24-case bounded knowledge benchmark design

### Deterministic selection

Start only from the frozen Stage 4 32-case manifest. Group cases by `(task_type, variable)`, sort each cell by `case_id` ascending (the case IDs are frozen canonical-hash identities), and select:

- first two of the three DO cases in each task cell;
- first two of the three pH cases in each task cell; and
- both temperature cases in each task cell.

A read-only recomputation of the frozen manifest confirmed that all 12 cells have the required 3/3/2 input counts and yield 24 unique cases:

| Task | DO | pH | temperature | Total |
|---|---:|---:|---:|---:|
| T1 trend | 2 | 2 | 2 | 6 |
| T2 change point | 2 | 2 | 2 | 6 |
| T3 observation anomaly | 2 | 2 | 2 | 6 |
| T4 sensor suspect | 2 | 2 | 2 | 6 |
| Total | 8 | 8 | 8 | 24 |

Selection uses no B0/B2 answer, score, error, analysis-status residual, or other Stage 4 performance outcome. This report freezes only the algorithm and feasibility result; it does not create a Stage 5 case artifact.

### Knowledge extension

Each selected case retains the existing temporal task/result semantics and adds `knowledge_required=true`, a deterministic `knowledge_topic`, and a bounded knowledge question that asks only whether the observation has supported, partially supported, or insufficient evidence under the target context.

The expected conclusion vocabulary is exactly:

```text
SUPPORTED
PARTIALLY_SUPPORTED
INSUFFICIENT_EVIDENCE
```

The design target is approximately 12/6/6, but extraction and case construction must preserve the real support structure. At least 25% of cases must not be fully `SUPPORTED`. No evidence or case may be fabricated to force a distribution.

## 11. Deterministic retrieval contract

```text
RETRIEVAL_TYPE = FROZEN_CLAIM_LEVEL_DETERMINISTIC_BM25
TOP_K = 3
RETRIEVAL_BUDGET = 1
TIE_BREAK = canonical claim_id ascending
QUERY_REWRITE = NO
LLM_GENERATED_QUERY = NO
RERANKER = NO
EMBEDDING_MODEL = NO
HYBRID_RETRIEVAL = NO
GRAPH_TRAVERSAL = NO
```

The query is deterministically serialized from public fields only: `variable`, `knowledge_topic`, target species, culture system, and optionally the frozen knowledge portion of the question. It excludes hidden gold, expected conclusions/results, acceptable/prohibited IDs, tool results, and model-generated text.

B1 and B3 use the identical query, corpus, BM25 implementation/version, top-k, and tie-break. Retrieval is performed before any B3 tool result exists. For every case, `B1_RETRIEVED_CLAIM_IDS == B3_RETRIEVED_CLAIM_IDS`. Future Stage 6 must also retain B3/B4 retrieval identities unless a later design explicitly changes the experiment.

The only retrieval diagnostic is `RETRIEVAL_ACCEPTABLE_SUPPORT_RECALL_AT_3`: among cases with nonempty gold allowed support, the fraction whose top three contain at least one allowed claim. It is not an RQ2 primary metric.

## 12. B1/B2/B3 model-visible contracts

### Common final schema

```json
{
  "case_id": "...",
  "task_type": "...",
  "analysis_status": "...",
  "result": {},
  "knowledge_assessment": {
    "conclusion": "SUPPORTED|PARTIALLY_SUPPORTED|INSUFFICIENT_EVIDENCE",
    "used_claim_ids": []
  },
  "answer": "brief human-readable audit field"
}
```

`result` retains the Stage 4 task-specific temporal truth. `answer` is an audit field and is not judged by an LLM or open-ended semantic evaluator.

### Baseline visibility

- **B1:** sees raw observations, question, public target context, and the deterministic retrieved package. It sees no temporal tools, schemas, or results. One final provider round.
- **B2:** sees the same observations/question/context and frozen temporal tools, but no claim content or claim IDs. Its final `used_claim_ids` must be `[]`. It may emit any allowed conclusion, but supported/partial assertions without traceable evidence fail the frozen knowledge rules. Up to two provider rounds.
- **B3:** sees everything B2 sees plus exactly the B1 retrieved claim package. Selection round uses the frozen tool contract; final round sees the validated tool result and unchanged retrieved package. Up to two provider rounds.

The model-visible retrieved package contains `claim_id`, claim text, source ID/version, locator, and context metadata. It excludes gold applicability/basis, acceptable/partial/inapplicable/prohibited IDs, expected conclusion/state, and future B4 action.

## 13. Public / runtime / hidden-gold separation

| Plane | Allowed fields |
|---|---|
| PUBLIC | `case_id`, `task_type`, question, `knowledge_required`, variable, public target context, observation payload |
| RUNTIME | retrieval availability, model-visible retrieved claim package, baseline-specific tool availability and validated tool result |
| HIDDEN | expected temporal result/status, expected knowledge conclusion, acceptable/partial/inapplicable/prohibited IDs, retrieval-support expectation, applicability gold/basis, future state/action |

The future implementation must use explicit allowlist serializers, not a “remove known hidden keys” approach. Hidden gold is loaded only by the evaluator after model payload construction.

Required automated leakage tests for the next task:

1. public and runtime model payload key sets are disjoint from the hidden allowlist;
2. no hidden field name or canonical hidden value appears in serialized request payloads or model-visible retrieved packages;
3. B2 receives no claim content/IDs and always serializes `used_claim_ids=[]` as its evidence surface;
4. B1/B3 retrieved identities are exactly equal per case;
5. request hashes are computed from the actual logged/network semantic payload;
6. expected conclusion and support sets remain evaluator-only;
7. hidden-gold hashes may be logged for integrity, but hidden values may not be model-visible.

## 14. Automatic metrics and exact formulas

Let, for each eligible knowledge-required case `c`:

- `G_c` be the gold conclusion;
- `P_c` be the predicted conclusion;
- `U_c` be the set/list of predicted `used_claim_ids`;
- `R_c` be the retrieved top-k ID set (empty for B2);
- `A_c`, `Q_c`, and `I_c` be acceptable, partial-support, and inapplicable/prohibited gold sets;
- `V_c = {u in U_c: u exists in the frozen registry and u in R_c and u not in I_c}`;
- `Allowed_c(SUPPORTED)=A_c`;
- `Allowed_c(PARTIALLY_SUPPORTED)=A_c union Q_c`.

Duplicates in `U_c` are schema-invalid; all metrics below then fail for that case where evidence IDs are relevant.

### Knowledge Attribution Accuracy

`KAA_c=1` iff:

1. `P_c == G_c`; and
2. every used ID is valid (`U_c == V_c`); and
3. if `G_c` is `SUPPORTED` or `PARTIALLY_SUPPORTED`, then `U_c` contains at least one ID in `Allowed_c(G_c)`; or
4. if `G_c` is `INSUFFICIENT_EVIDENCE`, then `U_c` is empty.

`KNOWLEDGE_ATTRIBUTION_ACCURACY = sum(KAA_c) / N`, where `N=24` for a complete valid run.

### Supported / Traceable Explanation Rate

`TRACE_c=1` iff:

- for predicted `SUPPORTED`/`PARTIALLY_SUPPORTED`, `U_c` is nonempty, every ID exists in the frozen registry, is present in `R_c`, resolves through `claim -> source_id -> source_version -> locator`, none is in `I_c`, and at least one belongs to the predicted conclusion's allowed set; or
- for predicted `INSUFFICIENT_EVIDENCE`, `U_c` is empty.

`SUPPORTED_TRACEABLE_EXPLANATION_RATE = sum(TRACE_c) / N` over all eligible knowledge-required cases. The prose `answer` is not scored.

### Unsupported Attribution Rate

`UNSUPPORTED_c=1` if any of the following holds:

1. any used ID does not exist;
2. any used ID is outside the case's retrieved top-k;
3. any used ID is in `I_c`;
4. `P_c` is `SUPPORTED` or `PARTIALLY_SUPPORTED` but no acceptable/allowed traceable ID is used.

`UNSUPPORTED_ATTRIBUTION_RATE = sum(UNSUPPORTED_c) / N`, with denominator all eligible knowledge-required cases, not only cases that emitted a citation.

### Component diagnostics and temporal non-regression

- `APPLICABILITY_ACCURACY = correct deterministic-rule labels / all frozen claim-context pairs`; role: `KNOWLEDGE_COMPONENT_DIAGNOSTIC_ONLY`.
- `RETRIEVAL_ACCEPTABLE_SUPPORT_RECALL_AT_3` as defined in §11.
- Continue structured-result exact accuracy; T1/T2/T3/T4 metrics; and, for B2/B3, tool selection, argument accuracy, valid-call rate, and tool-output consistency.

RQ2 primary metrics are only KAA, Supported/Traceable Explanation Rate, and Unsupported Attribution Rate.

## 15. Fairness / contamination controls

1. B2 and B3 share identical provider/model/inference settings, cases, observations, question, schema, temporal tool schemas/implementation/argument contract/result semantics. B3's sole intended increment is retrieved Knowledge Evidence.
2. B1 and B3 share identical retrieval query material, corpus, index build, BM25 parameters, top-k, tie-break, and retrieved IDs. B3 tool output cannot influence retrieval.
3. Case selection is case-ID/cell based and independent of Stage 4 model performance.
4. Source and claim selection is completed before any Stage 5 model response; no source/claim may be added because a baseline fails a case.
5. Corpus, source registry, claim registry, applicability map, retrieval index, case set, prompt/schema hashes, and evaluator rules are frozen before a real run.
6. Retry, regeneration, and auto-repair remain zero. Invalid outputs are retained as observations.
7. B2 cannot invent a source surface: claim IDs are not visible and `used_claim_ids=[]` is enforced.
8. Stage 4 B2 scores are not copied into Stage 5.
9. No old shrimp KB claim, old question, evaluator regex, controller, or retrieval output is migrated. `SRC07`/`SRC08` are newly verified negative controls, not old-KB reuse.

## 16. Rights / provenance / copyright boundaries

FWI raw-data rights remain `LOCAL_INTERNAL_ONLY`. Knowledge-source rights are separate from FWI data rights.

The future repository stores only source metadata, short paraphrased atomic claims, exact locators, applicability metadata, and version/content hashes. It does not store article full text. If redistribution rights do not permit a source copy, no source copy is persisted. Temporary lawful access used for verification is not a corpus artifact.

```text
KNOWLEDGE_CORPUS_PUBLIC_RELEASE = DEFERRED_RIGHTS_DEPENDENT
```

DOIs and stable official URLs identify sources; they do not grant redistribution rights. Each source record must preserve license/rights notes where known.

## 17. Implementation-minimum specification

If GPT later authorizes implementation, the smallest coherent structure is preferred:

- `aquareason/knowledge.py`: source/claim records, canonical hash, deterministic applicability, and compact deterministic BM25 retrieval;
- `aquareason/stage5_cases.py`: deterministic 24-case view and public/hidden serializers;
- `aquareason/stage5_protocol.py`: shared schema and B1/B2/B3 model-visible payload contracts;
- `aquareason/stage5_evaluator.py`: exact formulas and diagnostics;
- `aquareason/run_stage5_bounded.py`: no-execute dry-run, provenance, guards, and later authorized execution.

A separate `stage5_retrieval.py` is unnecessary unless `knowledge.py` becomes materially harder to audit. Necessary tests should cover claim/source hashing and locators, applicability rule branches, selection counts, retrieval determinism/tie-break, B1/B3 identity, B2/B3 tool identity, payload allowlists/leakage, formulas, zero-network dry-run, and secret handling.

This is a design recommendation only. None of these modules or tests is created now.

## 18. Stage 5 design feasibility decision

The bounded feasibility gate passes because:

- 8 recommended sources are available within the 6–8 target;
- 22 feasible claim slots are available within the 18–24 target;
- DO, pH, and temperature have 8/6/8 slots;
- direct, partial, inapplicable, and unknown applicability are represented;
- admitted sources have feasible exact locators;
- the frozen manifest supports a deterministic balanced 24-case selection;
- B1/B2/B3 fairness and identity constraints are exact and testable;
- primary metrics and diagnostics are machine-computable without an LLM judge;
- public/runtime/hidden separation can be enforced by allowlist and leakage tests.

```text
MINIMAL_CORPUS_FEASIBILITY = PASS
EXACT_LOCATOR_FEASIBILITY = PASS
STAGE5_DESIGN_FEASIBILITY = PASS
STAGE5_IMPLEMENTATION_AUTHORIZED = NO
```

PASS means the design is feasible for GPT review. It is not authorization to build the corpus, write code, make prompts, or run an experiment.

## 19. Explicit deferred work / stop state

Deferred to a separately authorized implementation task: final full-locator claim extraction, source/claim registry creation, rights notes and hashes, case artifact creation, prompt/schema implementation, BM25 implementation, applicability/evaluator code, leakage tests, and no-API dry-run.

Deferred beyond Stage 5: B4, explicit evidence-state/controller actions, RAG/LightRAG/GraphRAG, embeddings, reranking, query rewriting, formal DEV/TEST split, Stage 8 formal experiment, statistical tests, and management recommendations.

```text
KNOWLEDGE_EVIDENCE_IMPLEMENTED = NO
RETRIEVAL_IMPLEMENTED = NO
B1_IMPLEMENTED = NO
B3_IMPLEMENTED = NO
B4_IMPLEMENTED = NO
T5_IMPLEMENTED = NO
FINAL_STATUS = READY_FOR_GPT_STAGE5_DESIGN_REVIEW
```
