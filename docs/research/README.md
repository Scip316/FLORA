# FLORA research hub

Current research/source policy: manufacturer labels for product composition; traceable online examples/videos for provisional rates, dilution and timing. Investigate the human-health grey area across growth inputs, product mixtures, residues, food preparation and combined ingestion, including how much harm may occur under which conditions. See [current T1 research/source policy](../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy) for provenance and interpretation.

**Current phase:** Research / findings. **Updated:** 30 November 2026.

**Latest research review:** [The whole fruit journey](notes/FRUIT_LIFECYCLE_RESEARCH.md): ten supplied sources, 14 additional references beyond pesticides, a 13-stage coverage map and one new aggregate-data candidate. Current inventories: 104 database/reference candidates, 128 literature/reference records, 58 file routes and 29 access checks. The new supplement candidate is not an acquired file; earlier dated collection totals below are snapshots.

**Acquired-data result:** [Complete acquired-data EDA](reports/EDA_COMPLETE_2026-11-30.md): all 52 acquired files / 27 sources reviewed, 340 tables, 107 derived CSVs and a [33-sheet workbook](../../EDA/workbooks/complete_eda_summary.xlsx). The final section lists follow-up decisions and targeted data needs.

**Hypothesis pass:** [140 questions by topic](<../../research notes/hypotheses/HYPOTHESES.md>) and the [residue/by-product EDA report](reports/HYPOTHESIS_EDA_2026-11-30.md). The chosen target is measured food residue concentration; human-health links remain a separate exposure/endpoint investigation.

**Continued EDA:** [Four-programme concentration and K-means/EM report](reports/RAW_FRUIT_EDA_2026-11-30.md), [23-sheet workbook](../../EDA/workbooks/raw_fruit_eda.xlsx): 20,943 exact-positive records, 254 association tests, 37 profiles / 74 selected method fits. All eligible background-food cohorts are analysed alongside the raw-fruit priority; twelve fresh-fruit associations pass the exploratory BY screen. Earlier source-specific EDA and the 140-hypothesis results remain available.

**Latest EDA follow-up:** [Reporting states, origin and by-products](reports/MONITORING_FOLLOWUP_2026-11-30.md), [17-sheet workbook](../../EDA/workbooks/monitoring_followup.xlsx). All 13,730 monitoring sample units receive a reporting state; 37 origin contrasts yield three exploratory BY signals. Exact chemical matches expand to 181 labels; five fresh-fruit parent/metabolite co-measurement rows are identified. All 74 earlier cluster fits receive origin descriptions without refitting. Earlier numerical outputs remain preserved.

## Agreed research scope

Research is a project-wide collection in its own right. Keep useful papers, theses, theory, project work, reports, methods and datasets across related topics. A source does not have to support a claim, link to a project report or come with a downloadable dataset to be retained. Record provenance and review depth; consolidation will follow collection.

The current priority is fresh fruit immediately before consumption: natural composition, soil/water, growth inputs and their mixtures, harvest/ripening, commercial washing/treatments/coatings, packaging, transport/storage and ordinary household washing. Compare fruit as sold and its raw edible portion after washing, with peel/flesh and peeling context where applicable. Cooking, frying, juicing and manufactured fruit products remain background. The broader fruit/vegetable catalogue is retained. Digestion, internal exposure, cell effects and human health remain relevant interpretation streams for substances in raw fruit. The [coverage map](<../../research notes/notes/fruit_lifecycle_coverage.csv>) distinguishes active stages, background and downstream interpretation; it does not claim that every batch receives every treatment.

The latest request authorises acquisition and EDA, superseding the earlier KIV decision. The [first batch report](reports/EDA_BATCH_2026-11-30.md) covers 48 acquired files from 24 sources, 212 readable tables and focused descriptive analyses. Preserve study design and source context; a collection entry or statistical association is not a conclusion about a food's harmfulness.

## Acquired files and EDA

Use the [report index](reports/README.md) for reading order and current versus historical passes. Global JSON is in `EDA/metadata/`; per-pass tables and validation stay together. The [folder guide](<../../research notes/README.md>) and [cleanup audit](<../../research notes/acquisition/workspace_cleanup_2026-11-30.csv>) describe the current locations.

Start with the [complete EDA](reports/EDA_COMPLETE_2026-11-30.md), [follow-up snapshot](reports/EDA_FOLLOWUP_2026-11-30.md), [first batch snapshot](reports/EDA_BATCH_2026-11-30.md), [Excel results/product catalogue](../../EDA/workbooks/eda_summary.xlsx), [manifest](<../../research notes/acquisition/acquisition_manifest.csv>) and [reproduction guide](<../../research notes/README.md>). Cumulative acquisition is 52 files / 27 source IDs, with 340 profiled tables, including ten reconciled Access tables. Acquisition failures remain explicit. The discovery-pass summaries below are historical snapshots; their statements about no acquired raw data describe those earlier passes.

## Current collection priority

Focus new searches on **chemicals reaching or changing food and the risks exposure may bring to people**. Collect agricultural ingredients/coformulants, environmental contaminants, food-contact migration and processing products; then retain edible-part measurements, metabolism/exposure and relevant health endpoints. Broad composition/growth resources remain useful context.

Start with the [focused chemical-food-health notes](notes/chemical_food_health.md) and [22 source-linked study notes](<../../research notes/notes/chemical_food_notes.csv>). These distinguish what was measured, what was modelled, health relevance and missing links. Independent research remains a collection in its own right rather than a supporting-claim requirement.

## Navigate by topic

| Topic | Streams |
|---|---|
| [T01: Crop growth, varieties and end-product outcomes](topics/t01_banana_growth.md) | Species, cultivar, genotype and planting material; Climate, irrigation, soil/substrate and growth stages; Fertilisation, nutrient availability, cover crops and soil microbiome; Plant growth, flowering, yield, fruit development, disease and harvest quality |
| [T02: Fertilisers, pesticides and product formulations](topics/t02_products_formulations.md) | Commercial identity, formulation, market, label version and registration ID; Nutrient salts, active ingredients, coformulants, carriers and declared composition; Guaranteed nutrient quantities, concentration/weight basis and dilution; Metals and other constituents; manufacturer declarations versus test results |
| [T03: Mixtures, contact, compatibility and transformation products](topics/t03_mixtures_transformations.md) | Physical compatibility, precipitation and nutrient availability; Chemical reactions, degradation and transformation products; Biological combined effects, addition, synergy and antagonism; Tank mixing, sequential application, residue contact and higher-order mixtures |
| [T04: Crop uptake, food residues, handling and processing](topics/t04_residues_food_processing.md) | Plant uptake, transport, persistence and environmental degradation; Peel/pulp or edible-part measurements and laboratory methods; Washing, peeling, cooking, storage and processing factors; Monitoring data, sample provenance and food-contact or microbial contamination |
| [T05: Human ingestion, digestion, metabolism and internal exposure](topics/t05_human_exposure_metabolism.md) | Food intake, digestive conditions and bioaccessibility; Absorption, plasma binding, transport and tissue distribution; Metabolic bioactivation/detoxification, parent chemicals and metabolites; Gut microbiota, repeated exposure, clearance and human biomonitoring |
| [T06: Cells, DNA, endocrine activity and health outcomes](topics/t06_cells_genetics_health.md) | Mutation, chromosome damage, micronucleus and comet assays; Cytotoxicity, oxidative stress, apoptosis and proliferation; Gene expression, epigenetics, signalling and endocrine pathways; Organ toxicity, development, reproduction, neurotoxicity and human outcomes |
| [T07: Food composition, nutrition and natural radioactivity](topics/t07_composition_nutrition_radioactivity.md) | Nutrients, minerals, metabolites and bioactive food constituents; Cultivar, maturity, edible portion, processing and mass basis; Potassium content, potassium-40 measurements and measurement methods; Food composition variation, nutrition and physiological context |
| [T08: Environment, cultivation systems and later crop planning](topics/t08_environment_cultivation_planning.md) | Soil/water chemistry, climate, geography and environmental contamination; Soil cultivation, hydroponics, sanitation and nutrient-solution management; Crop sequencing, disease, nutrient stocks and resource reuse; Yield, costs, agricultural statistics and sustainability indicators |
| [T09: Crop-specific properties and coverage](topics/t09_crop_specific_properties.md) | Cross-crop properties; natural constituents and plant parts; product/crop, storage, processing, food-food and food-medicine interactions; regional produce; research coverage and gaps |

## Inventories

- [Database/data catalogue](<../../research notes/catalogues/database_catalog.csv>): **104 entries**, including the original 20. Original metadata and IDs are retained; `topic_ids` is added for filtering. Several entries are study datasets or provisional access leads rather than standalone databases.
- [Independent literature collection](<../../research notes/catalogues/literature.csv>): **128 records** covering papers, theory, theses, reports, technical references and discovery indexes. Related preprint/final versions remain linked and are not independent replications.
- [Chemical-food study notes](<../../research notes/notes/chemical_food_notes.csv>): **22 qualitative records**; original source observations, applicability and evidence gaps, not a harmonised numeric dataset.
- [Crop coverage map](<../../research notes/catalogues/crop_coverage.csv>): **86 produce entries**, with review depth, candidate sources and remaining gaps. Reference-index coverage and expansion targets are distinct from inspected chemical profiles.
- [Excel research catalogue](<../../research notes/catalogues/research_catalog.xlsx>): the same inventories plus crop coverage, qualitative study notes, topic and access notes, for browsing in Excel. This is source metadata, not a populated scientific-results database.
- [Named file/download inventory](<../../research notes/acquisition/downloads.csv>): **58 file groups/routes**; exact file names and known routes, including CSV, XLSX, TAB and raw omics candidates. Blank direct URLs mean the file endpoint has not been verified.
- [Access checks](<../../research notes/acquisition/access_checks.csv>): specific attempted file retrievals and their outcomes.
- [Earlier source review](notes/T1_SOURCE_REVIEW.md) and [dated research log](logs/RESEARCH_LOG.md): preserved investigation history.
- [Banana collection schema](plans/BANANA_RESEARCH.md) and [blank observation workbook](../../data/templates/banana_research_template.xlsx): future scientific record collection.

## Historical discovery snapshots

The sections below preserve earlier discovery passes and their then-current access/review status. For current counts and acquired/analysed data, use the inventories and reports above.

## Closely matched data found in this pass

- **DB021:** banana multi-cycle growth/management/soil-nitrogen files from CIRAD; published original spreadsheets and archival tables.
- **DB022:** irrigation/plant/sensor CSV described by a Colombian banana experiment.
- **DB023:** raw-data XLSX listed by a banana fertiliser/soil-microbiome study.
- **DB026-DB028:** mutation/genetox collections and curated endpoint workbooks.
- **DB029-DB036:** toxicology values, animal/cell experiments, expression and toxicokinetic parameter resources.
- **DB040-DB044:** processing factors and fertiliser/pesticide product information.

These are reviewed source/file descriptions, not claims that the downloaded values have all been validated. The topic pages and catalogue record the actual review level.

## Further collection added on 30 November 2026

Added **15 data/database candidates (DB051-DB065)**, **14 independent research records (RS029-RS042)** and **12 named file routes**. Earlier IDs and metadata are preserved. Some additions reuse upstream collections, so these counts are catalogue records, not independent experiments.

- Banana pulp/peel feature spreadsheets, leaf-development metabolomics, and cultivar/ripening research.
- Experimental mixture compilations with simulated/modelled records labelled separately; mixture physical-property benchmarks.
- Mutation/carcinogenicity calls, liver-injury labels, human metabolites and exposure/microbial biomarker CSVs.
- Food contaminant monitoring, soil metals and environmental transformation pathways.
- **CHEFS:** a related GitHub/PostgreSQL project integrating EFSA monitoring. It overlaps existing EFSA candidates; no local build or bulk import was attempted.

File endpoints were checked where exposed. Several returned spreadsheet/archive MIME types that the web reader cannot decode; one supplement returned a CAPTCHA. These checks establish routes and limitations, not inspected scientific values. **No raw dataset has been acquired in this extension.** Direct download URLs, unresolved endpoints, reuse conditions and next checks remain in the inventories.

The original banana product-contact question remains open. This pass adds research routes without deriving PA/PB/PC compatibility, correlations or health conclusions.

## Active fruit and vegetable expansion

The collection now spans **nine topic streams**. Added **20 data/reference candidates (DB066-DB085)**, **28 independent research records (RS043-RS070)**, **11 file routes** and the **86-entry crop map**. Some entries are databases, others study data or reference/table collections; counts do not imply independent experiments or fully reviewed crops.

The [new crop-specific topic](topics/t09_crop_specific_properties.md) records actual research leads and mechanisms: agricultural formulations/crop injury, storage atmospheres, processing products, natural constituents, nutrient bioavailability, medicines, allergy and susceptible populations. It also explains why these cannot share a single unexplained incompatibility flag.

Sources include WHO/FAO/Codex, FDA/EFSA/FSANZ/Singapore Food Agency, universities, medical centres, clinical societies and published studies. Medical-centre blogs and practical guidance are retained with their source type and appraisal limits. Broad source collection is independent of whether a source has data or supports a current claim.

New data routes include regional/national composition workbooks, a flavonoid relational database, phytochemical/metabolite resources, tomato quality/irrigation spreadsheets and a lettuce nutrient-chemistry workbook. No new raw scientific file was acquired. The UK nitrate-surveillance page is a provisional lead after a live HTTP 410 response; all access outcomes are recorded rather than hidden.

## Chemical effects on food and human-risk extension

Added **15 data resources (DB086-DB100)**, **31 independent research records (RS071-RS101)** and **15 named file routes**. New streams include residues/penetration/washing, formulation-related analytical effects, recycled-water uptake and plant metabolites, PFAS/metal occurrence, food-contact migration, cumulative pesticide assessments and human exposure/health research.

Sources with low estimated risks, non-detections, negative assays or differing scientific assessments are retained alongside concerning results. Source type and review depth remain explicit. Some studies measure plant effects or model dietary exposure; these are not presented as observed human disease.

The inventories now include **24 access checks**. New binary-reader errors, access restrictions and cache misses are recorded. No new raw scientific dataset was acquired, and no correlations, EDA, compatibility rules or FLORA risk calculations were performed.

## Folder responsibilities

```text
docs/research/              Topic notes, collection plans, logs and reports
research notes/
  catalogues/               Source/literature/crop inventories and Excel view
  acquisition/              Routes, checks, manifest, plans and relocation audits
  notes/                    Structured qualitative notes
downloads/                  API/HTTPS download script and instructions
EDA/
  scripts/                  EDA and export commands; pinned analysis requirements
  tables/                   Derived CSVs grouped by topic and purpose
  figures/                  Exportable plots
  workbooks/                Excel results and product catalogue
  *.json                    Machine-readable metrics and environment snapshots
data/
  raw/DBxxx/                Original downloaded databases
  templates/                Blank observation/input workbook
req.txt                     Full current Python environment from pip freeze
```

The current layout separates notes, acquisition code, analyses and database files. The earlier 76-file organisation remains historical; the subsequent workspace relocation moved databases to `data/raw/` without changing their content. See the [current move audit](<../../research notes/acquisition/workspace_relocations_2026-11-30.csv>). See the [organisation guide](<../../research notes/README.md>), [relocation audit](<../../research notes/acquisition/file_relocations_2026-11-30.csv>) and [EDA readiness assessment](reports/DATA_READINESS.md). Partial downloads must not be represented as acquired datasets.

## Collection method

Search each topic through several streams: specialist databases, data repositories, primary studies, technical references and related project work. Use older foundational sources alongside recent results. Save useful independent material before trying to connect it into a single story. Record whether information comes from direct files, a paper, a repository description, an indexed abstract or an inaccessible lead.

Inspect a small representative file/codebook before large downloads or bulk extraction. Preserve original units, identifiers, dose, duration, species/cell type, cultivar, site and sample preparation. Unknown values stay unknown; non-detects and omitted ingredients are not automatic zeros. Keep declared product composition distinct from measured residues, internal exposure and health outcomes.

The comprehensive first EDA pass for all acquired files is complete, including the Access database. See the latest report for follow-up decisions, targeted acquisition and remaining applicability/overlap gaps. No causal health effect, universal safety score, predictor or application implementation has been established by this batch.
