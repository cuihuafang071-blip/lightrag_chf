# AquaReason Stage 5 Entry: Species and Culture-System Provenance Resolution v1

## 1. Purpose

This read-only pretask resolves the Stage 2 `OPEN_SPECIES_SYSTEM_CONDITION` for the frozen FWI Continuous Water Quality Monitoring dataset. It determines the narrowest species and culture-system scope supported by dataset-specific official provenance. It does not build a Knowledge Evidence corpus, implement retrieval, or begin B1/B3/B4/T5.

## 2. Dataset identity

- Local frozen repository: `/Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage2_fwi/Data-Campaign-Data`.
- Frozen commit: `4cfa138e725db541e7ae14b89170909bef7dafb1`.
- Dataset: Continuous Water Quality Monitoring Data, FWI data campaign, November 2025–January 2026.
- Local contents: continuous-monitor pond files, QC/event tables, ProDSS comparisons, three workbooks, and the repository README.
- Dataset-local pond namespace: 17 `ara2_...` pond IDs.

The local README identifies these as fish-farm pond records in Eluru and explicitly says their pond IDs are the same as the public Aquatic Animal Alliance Research Assistant (ARA) dataset, enabling a pond-ID join.

## 3. Sources inspected

### Local frozen sources

- `Data-Campaign-Data/README.md` and all local CSV support files.
- `Data Campaign Data.xlsx`, `Analysis ProDSS vs Continuous Monitors.xlsx`, and `Comparison ProDSS vs Continuous Monitors.xlsx`, inspected read-only across their worksheets.
- `results_v3/aquareason/aquareason_stage2_fwi_dataset_admission_and_freeze_audit_v1.md`.

The local campaign material supports the dataset identity, fish-farm/pond context, campaign period, and exact ARA pond-ID linkage. It does not itself contain a dedicated species metadata field or justify a finer culture-system subtype.

### Official primary sources

- FWI dataset page, [Continuous Water Quality Monitoring Data](https://www.fishwelfareinitiative.org/post/cm-data): identifies the fish-farm data campaign and states that the public ARA dataset uses the same pond IDs.
- Official [Data-Campaign-Data repository](https://github.com/fish-welfare-initiative/Data-Campaign-Data): exact local repository identity, continuous pond-monitoring data, pond aquaculture context, and same-ID linkage to ARA.
- FWI [ARA data release](https://www.fishwelfareinitiative.org/post/data-release-2026): describes the ARA datasets as pond-aquaculture data, includes stocking/harvest species information, and states that pond IDs are consistent across datasets.
- Official [FWI Farm Data India repository](https://github.com/fish-welfare-initiative/fwi-farm-data-india): publisher repository for the linked ARA data.
- Official ARA [data dictionary](https://raw.githubusercontent.com/fish-welfare-initiative/fwi-farm-data-india/main/docs/data_dictionary.md): defines the `Species`, `Lifecycle`, enrolled-pond, stocking/harvest, and cross-dataset pond-ID fields.
- Official ARA [`stocking_harvest.csv`](https://raw.githubusercontent.com/fish-welfare-initiative/fwi-farm-data-india/main/data/stocking_harvest.csv) and [`water_quality.csv`](https://raw.githubusercontent.com/fish-welfare-initiative/fwi-farm-data-india/main/data/water_quality.csv): dataset-specific pond records used for the exact-ID verification.
- Official ARA [changelog](https://raw.githubusercontent.com/fish-welfare-initiative/fwi-farm-data-india/main/CHANGELOG.md): records the v3 `ara2_` ID namespace migration.

For reproducibility, the official ARA repository was inspected at commit `971491084b5093f12cf2a32b0c7718c00323f4b0`. Relevant file hashes were: `stocking_harvest.csv` `980c0cc9340457898c5a0f6ebf94e8bb2766b9e1a50c99bb662f83459df4b7c6`, `water_quality.csv` `660a6c31048e16336f65cdb350346ea87cde73542444817582fcfcdc3a914f69`, `enrolled_ponds.csv` `c0572587d9c1b5b2348a1d3c1c5939499f312f58ecc0d6181378c84b20a07c8f`, data dictionary `e39c545da350306135624bfd9a9d8cd28fb58968a61f0e9bf86be14b457ce9fb`, and changelog `3d952ec9db44cf89fbce531c80116539ae24b8fb90012f611325aa2268e1c315`.

## 4. Dataset-to-project provenance chain

| Step | Source and locator | Supported fact | Status |
|---|---|---|---|
| Frozen snapshot | Local `Data-Campaign-Data` at commit `4cfa138...` | Exact Stage 2 dataset snapshot and 17 `ara2_...` pond files | Confirmed |
| Exact campaign | Local README; official continuous-monitoring page/repository | FWI continuous water-quality campaign at fish-farm ponds in Eluru, Nov 2025–Jan 2026 | Confirmed |
| Cross-dataset key | Local README; official dataset page/repository | Campaign pond IDs are the same IDs used by the public ARA dataset | Confirmed |
| Official project dataset | FWI ARA release and official Farm Data India repository | ARA publishes pond-level enrolled, stocking/harvest, and water-quality data with consistent pond IDs | Confirmed |
| Species linkage | ARA data dictionary plus exact-ID `stocking_harvest.csv`/`water_quality.csv` records | Every one of the 17 campaign pond IDs carries the same Rohu/Catla species pair in the linked official records | Confirmed |
| Culture-system linkage | Dataset README/repository and ARA release/data dictionary | The records concern production ponds and pond aquaculture | Confirmed at broad granularity |

This chain is dataset-specific. It does not infer species from geography, project naming, or water-quality ranges.

## 5. Species evidence

The official ARA `Species` field includes common and scientific names. Exact joins for all 17 local campaign pond IDs yield:

- Rohu (`Labeo rohita`).
- Catla (`Catla catla`).

The linked official stocking/harvest and water-quality records repeatedly encode the pair as `Rohu (Labeo rohita), Catla (Catla catla)` or the reverse order. All 17 campaign pond IDs were found in both the relevant ARA project data and the enrolled-pond table.

| Campaign pond ID | Official species record | Recorded lifecycle values in official stocking/harvest history |
|---|---|---|
| `ara2_0677080b` | Rohu + Catla | Breed-out; Grow-out |
| `ara2_0f143c64` | Rohu + Catla | Breed-out |
| `ara2_148f1633` | Rohu + Catla | Breed-out; Grow-out |
| `ara2_176528d3` | Rohu + Catla | Grow-out |
| `ara2_29660d32` | Rohu + Catla | Grow-out |
| `ara2_3b2f3973` | Rohu + Catla | Breed-out |
| `ara2_3eab831e` | Rohu + Catla | Breed-out |
| `ara2_3ed4df8e` | Rohu + Catla | Grow-out |
| `ara2_45e1cde5` | Rohu + Catla | Grow-out |
| `ara2_4f79fc8d` | Rohu + Catla | Breed-out |
| `ara2_573a2826` | Rohu + Catla | Breed-out |
| `ara2_6ca69422` | Rohu + Catla | Breed-out; Grow-out |
| `ara2_858b914c` | Rohu + Catla | Rearing |
| `ara2_b3d128ac` | Rohu + Catla | Grow-out |
| `ara2_c9cdacda` | Rohu + Catla | Breed-out |
| `ara2_ca187575` | Rohu + Catla | Breed-out |
| `ara2_d52ddb31` | Rohu + Catla | Grow-out |

Decision: `SPECIES_STATUS=CONFIRMED`. The applicable species value is the polyculture pair `Rohu (Labeo rohita) + Catla (Catla catla)`, not a geography-based generalization to all farms or ponds.

## 6. Culture-system evidence

The local README calls the observed units ponds at fish farms. The official campaign repository describes its quality-control context as pond aquaculture. The official ARA release and data dictionary likewise describe pond-aquaculture datasets, enrolled ponds, production lifecycles, and stocking/harvest events linked by those exact pond IDs.

Decision: `CULTURE_SYSTEM_STATUS=CONFIRMED` at the supported granularity `pond aquaculture`.

No inspected official source for this exact campaign establishes a narrower engineering or management subtype. The confirmed value therefore does not include earthen pond, intensive, semi-intensive, RAS, flow-through, or biofloc.

## 7. Auxiliary context

- Farm/site context: fish-farm ponds in Eluru, India.
- Production context: stocking/harvest histories and production lifecycle labels are present for the exact linked ponds.
- Explicit lifecycle labels found across the 17 ponds: Breed-out, Grow-out, and Rearing.

Lifecycle labels are auxiliary production-stage metadata; they are not reclassified as culture-system types. No additional claim about freshwater/brackish/marine status or salinity regime is required for this gate.

## 8. Unsupported inference exclusions

The following are deliberately not asserted because the exact primary evidence does not establish them:

- Pond construction material, including “earthen pond.”
- Intensive or semi-intensive management.
- RAS, flow-through, or biofloc operation.
- A salinity regime or freshwater/brackish/marine class.
- Any species inferred from geography, water chemistry, or project name.
- Applicability beyond the exact linked campaign ponds without a separate provenance check.

## 9. Residual uncertainty

The species and broad culture-system gate is resolved, but finer facility design, hydrology, stocking intensity, and environmental-regime metadata remain unspecified. The ARA repository snapshot is newer than the frozen campaign snapshot and its changelog records an ID namespace migration; the risk is controlled here by the frozen campaign README and current official campaign repository both explicitly linking their `ara2_...` IDs to ARA, followed by exact matches for all 17 pond IDs. Future Knowledge Evidence should retain this bounded applicability and should not silently broaden it.

## 10. Stage 5 entry decision

Both required fields have official, dataset-specific provenance at an appropriately conservative granularity:

```text
SPECIES_STATUS = CONFIRMED
SPECIES_VALUE = Rohu (Labeo rohita) + Catla (Catla catla)
CULTURE_SYSTEM_STATUS = CONFIRMED
CULTURE_SYSTEM_VALUE = pond aquaculture
SPECIES_SYSTEM_ENTRY_CONDITION = PASS
STAGE5_KNOWLEDGE_EVIDENCE_ENTRY = AUTHORIZED
STAGE5_IMPLEMENTATION_STARTED = NO
```

Authorization means only that a subsequent, separately scoped Stage 5 task may design minimal Knowledge Evidence and B1/B3 around this bounded applicability. No Stage 5 implementation, RAG, retrieval, B1, B3, B4, or T5 work is performed here.
