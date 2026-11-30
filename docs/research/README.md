# FLORA research hub

**Current phase:** Research / findings. **Updated:** 30 November 2026.

## Agreed research scope

Research is a project-wide collection in its own right. Keep useful papers, theses, theory, project work, reports, methods and datasets across related topics. A source does not have to support a claim, link to a project report or come with a downloadable dataset to be retained. Record provenance and review depth; consolidation will follow collection.

The goal is broad coverage of fruits and vegetables; banana is one sample case. Collection now actively spans other produce, cultivation systems and farming inputs. Retain crop/cultivar identity, edible part, preparation, growing conditions and exposure context because properties and interactions differ. Cover natural composition and growth; mixtures inside fertilisers, pesticides and other products; mixtures between products; application history and residue contact; food handling and processing; and how substances or transformation products behave in the human body. Human-body research includes ingestion, digestion, absorption, distribution, metabolism, excretion, gut microbiota, cellular effects, mutation/genetic damage, endocrine activity and other health endpoints.

Correlations are KIV. We will choose datasets and conduct our own EDA later. Preserve study design and source context now so that later analysis is possible. A collection entry is not a conclusion about a food's harmfulness.

## Current collection priority

Focus new searches on **chemicals reaching or changing food and the risks exposure may bring to people**. Collect agricultural ingredients/coformulants, environmental contaminants, food-contact migration and processing products; then retain edible-part measurements, metabolism/exposure and relevant health endpoints. Broad composition/growth resources remain useful context.

Start with the [focused chemical-food-health notes](chemical_food_health.md) and [22 source-linked study notes](../../research/chemical_food_notes.csv). These distinguish what was measured, what was modelled, health relevance and missing links. Independent research remains a collection in its own right rather than a supporting-claim requirement.

## Navigate by topic

| Topic | Streams |
|---|---|
| [T01: Crop growth, varieties and end-product outcomes](t01_banana_growth.md) | Species, cultivar, genotype and planting material; Climate, irrigation, soil/substrate and growth stages; Fertilisation, nutrient availability, cover crops and soil microbiome; Plant growth, flowering, yield, fruit development, disease and harvest quality |
| [T02: Fertilisers, pesticides and product formulations](t02_products_formulations.md) | Commercial identity, formulation, market, label version and registration ID; Nutrient salts, active ingredients, coformulants, carriers and declared composition; Guaranteed nutrient quantities, concentration/weight basis and dilution; Metals and other constituents; manufacturer declarations versus test results |
| [T03: Mixtures, contact, compatibility and transformation products](t03_mixtures_transformations.md) | Physical compatibility, precipitation and nutrient availability; Chemical reactions, degradation and transformation products; Biological combined effects, addition, synergy and antagonism; Tank mixing, sequential application, residue contact and higher-order mixtures |
| [T04: Crop uptake, food residues, handling and processing](t04_residues_food_processing.md) | Plant uptake, transport, persistence and environmental degradation; Peel/pulp or edible-part measurements and laboratory methods; Washing, peeling, cooking, storage and processing factors; Monitoring data, sample provenance and food-contact or microbial contamination |
| [T05: Human ingestion, digestion, metabolism and internal exposure](t05_human_exposure_metabolism.md) | Food intake, digestive conditions and bioaccessibility; Absorption, plasma binding, transport and tissue distribution; Metabolic bioactivation/detoxification, parent chemicals and metabolites; Gut microbiota, repeated exposure, clearance and human biomonitoring |
| [T06: Cells, DNA, endocrine activity and health outcomes](t06_cells_genetics_health.md) | Mutation, chromosome damage, micronucleus and comet assays; Cytotoxicity, oxidative stress, apoptosis and proliferation; Gene expression, epigenetics, signalling and endocrine pathways; Organ toxicity, development, reproduction, neurotoxicity and human outcomes |
| [T07: Food composition, nutrition and natural radioactivity](t07_composition_nutrition_radioactivity.md) | Nutrients, minerals, metabolites and bioactive food constituents; Cultivar, maturity, edible portion, processing and mass basis; Potassium content, potassium-40 measurements and measurement methods; Food composition variation, nutrition and physiological context |
| [T08: Environment, cultivation systems and later crop planning](t08_environment_cultivation_planning.md) | Soil/water chemistry, climate, geography and environmental contamination; Soil cultivation, hydroponics, sanitation and nutrient-solution management; Crop sequencing, disease, nutrient stocks and resource reuse; Yield, costs, agricultural statistics and sustainability indicators |
| [T09: Crop-specific properties and coverage](t09_crop_specific_properties.md) | Cross-crop properties; natural constituents and plant parts; product/crop, storage, processing, food-food and food-medicine interactions; regional produce; research coverage and gaps |

## Inventories

- [Database/data catalogue](../../research/database_catalog.csv): **100 entries**, including the original 20. Original metadata and IDs are retained; `topic_ids` is added for filtering. Several entries are study datasets or provisional access leads rather than standalone databases.
- [Independent literature collection](../../research/literature.csv): **101 records** covering papers, theory, theses, reports, technical references and discovery indexes. Related preprint/final versions remain linked and are not independent replications.
- [Chemical-food study notes](../../research/chemical_food_notes.csv): **22 qualitative records**; original source observations, applicability and evidence gaps, not a harmonised numeric dataset.
- [Crop coverage map](../../research/crop_coverage.csv): **86 produce entries**, with review depth, candidate sources and remaining gaps. Reference-index coverage and expansion targets are distinct from inspected chemical profiles.
- [Excel research catalogue](../../research/research_catalog.xlsx): the same inventories plus crop coverage, qualitative study notes, topic and access notes, for browsing in Excel. This is source metadata, not a populated scientific-results database.
- [Named file/download inventory](../../research/downloads.csv): **54 file groups/routes**; exact file names and known routes, including CSV, XLSX, TAB and raw omics candidates. Blank direct URLs mean the file endpoint has not been verified.
- [Access checks](../../research/access_checks.csv): specific attempted file retrievals and their outcomes.
- [Earlier source review](../T1_SOURCE_REVIEW.md) and [dated research log](../RESEARCH_LOG.md): preserved investigation history.
- [Banana collection schema](../BANANA_RESEARCH.md) and [blank observation workbook](../../data/banana_research_template.xlsx): future scientific record collection.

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

The [new crop-specific topic](t09_crop_specific_properties.md) records actual research leads and mechanisms: agricultural formulations/crop injury, storage atmospheres, processing products, natural constituents, nutrient bioavailability, medicines, allergy and susceptible populations. It also explains why these cannot share a single unexplained incompatibility flag.

Sources include WHO/FAO/Codex, FDA/EFSA/FSANZ/Singapore Food Agency, universities, medical centres, clinical societies and published studies. Medical-centre blogs and practical guidance are retained with their source type and appraisal limits. Broad source collection is independent of whether a source has data or supports a current claim.

New data routes include regional/national composition workbooks, a flavonoid relational database, phytochemical/metabolite resources, tomato quality/irrigation spreadsheets and a lettuce nutrient-chemistry workbook. No new raw scientific file was acquired. The UK nitrate-surveillance page is a provisional lead after a live HTTP 410 response; all access outcomes are recorded rather than hidden.

## Chemical effects on food and human-risk extension

Added **15 data resources (DB086-DB100)**, **31 independent research records (RS071-RS101)** and **15 named file routes**. New streams include residues/penetration/washing, formulation-related analytical effects, recycled-water uptake and plant metabolites, PFAS/metal occurrence, food-contact migration, cumulative pesticide assessments and human exposure/health research.

Sources with low estimated risks, non-detections, negative assays or differing scientific assessments are retained alongside concerning results. Source type and review depth remain explicit. Some studies measure plant effects or model dietary exposure; these are not presented as observed human disease.

The inventories now include **24 access checks**. New binary-reader errors, access restrictions and cache misses are recorded. No new raw scientific dataset was acquired, and no correlations, EDA, compatibility rules or FLORA risk calculations were performed.

## Folder responsibilities

```text
docs/
  research/                 This hub and nine topic notes
  RESEARCH_LOG.md            Dated findings and investigation history
  T1_SOURCE_REVIEW.md        Earlier source review
research/
  database_catalog.csv      Data/database inventory
  literature.csv            Independent research collection
  crop_coverage.csv         Produce coverage, source candidates and gaps
  chemical_food_notes.csv   Qualitative study findings and evidence limits
  downloads.csv             Named file candidates and access routes
  access_checks.csv         Attempted retrieval outcomes
  research_catalog.xlsx     Excel view of the inventories
  Purpose.md                Existing folder purpose
  raw/                      Create only when original source files are actually acquired
  processed/                Create later for deliberate transformations and EDA
  eda/                      Create later for our analysis
data/
  banana_research_template.xlsx   Existing blank observation template
```

No existing files are relocated. Do not store partially downloaded files as acquired datasets. Keep original files separate from future processed data and record source URL, version, retrieval date and checksum when acquired.

## Collection method

Search each topic through several streams: specialist databases, data repositories, primary studies, technical references and related project work. Use older foundational sources alongside recent results. Save useful independent material before trying to connect it into a single story. Record whether information comes from direct files, a paper, a repository description, an indexed abstract or an inaccessible lead.

Inspect a small representative file/codebook before large downloads or bulk extraction. Preserve original units, identifiers, dose, duration, species/cell type, cultivar, site and sample preparation. Unknown values stay unknown; non-detects and omitted ingredients are not automatic zeros. Keep declared product composition distinct from measured residues, internal exposure and health outcomes.

Later consolidation will assess dataset fit, overlap and gaps, select inputs, then perform our own EDA. No correlation, causal analysis, safety score, predictor or application implementation was performed in this collection pass.
