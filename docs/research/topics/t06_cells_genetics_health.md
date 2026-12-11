# T06: Cells, DNA, endocrine activity and health outcomes

Core supporting research for chemical-to-human-health endpoints. Preserve dose, route, duration, species/population, test system, effects and uncertainty. Cell, animal, computational and human findings remain distinct.

[Research hub](../README.md) | [Current T1 contract](../../specifications/T1_FOOD_ASSESSMENT.md)

**Source collection reviewed:** 30 November 2026. **Repository scope/status reconciled:** 2 December 2026. Discovery access notes describe that review, not a current service check. Acquisition manifests and the [maintained findings](../reports/README.md) establish subsequent local availability and completed analysis.

Collect chemical-versus-cell and chemical-versus-health research broadly, including mutation, genetic damage, cellular stress, organ effects, endocrine activity and relevant human studies.

## Streams investigated

- Mutation, chromosome damage, micronucleus and comet assays
- Cytotoxicity, oxidative stress, apoptosis and proliferation
- Gene expression, epigenetics, signalling and endocrine pathways
- Organ toxicity, development, reproduction, neurotoxicity and human outcomes

## Research notes

The [focused chemical-food-health notes](../chemical_health/chemical_food_health.md) retain earlier pathway findings, human-risk research and data limitations. The [study-note CSV](<../../../research notes/notes/chemical_food_notes.csv>) separates source observations, health relevance and gaps.

[NIEHS Ames records](https://cebs-ext.niehs.nih.gov/datasets/search/ames) describe plate/trial fields, strain and metabolic activation. Other CEBS collections include mammalian and in-vivo genetox endpoints. ICE provides endpoint workbooks; ToxValDB, ToxRefDB, ToxCast, TG-GATEs and DrugMatrix cover different toxicology layers.

Ames bacterial mutagenicity, mammalian DNA damage, altered expression and cancer are different endpoints. Keep that distinction when extracting health evidence and analysing compatible endpoints. GEO GSE292868 is a herbicide/cell-expression data lead; ChEMBL and AOP-Wiki add molecular-activity and qualitative-pathway streams. TDC is useful for locating benchmark data, subject to endpoint and upstream-source checks.

The [EFSA nitrosamine opinion](https://doi.org/10.2903/j.efsa.2023.7884) concerns nitrosamines already present in food; its stated scope excludes endogenous formation after ingestion. Retain that boundary rather than treating one document as covering both questions.

### Additional collection: 30 November 2026

The [JRC Ames-negative collection](https://doi.org/10.2905/JRC.XJC81N0) complements positive chemical collections; keep negative, equivocal and missing assay calls distinct. The source records a correction in October 2020. [FDA DILIrank 2.0](https://www.fda.gov/science-research/liver-toxicity-knowledge-base-ltkb/drug-induced-liver-injury-rank-dilirank-20-dataset) adds an organ-toxicity curation example based on medicines. It does not supply food-dose or pesticide-mixture outcomes by itself.

## Database and dataset candidates

Source descriptions and file inventories are discovery evidence. See the catalogue for access limitations and whether any actual data has been inspected.

| ID | Source | Format / access route |
|---|---|---|
| DB001 | [PANORAMIX hazard values database](https://zenodo.org/records/20178342) | Acquired ZIP/workbook; response and mixture tables profiled in the original-batch EDA |
| DB004 | [EPA ToxCast mixtures](https://github.com/USEPA/CompTox-ToxCast-mixtures) | Acquired mixture-input XLSX/CSV and upstream README; outcome labels are not in this local subset |
| DB005 | [EFSA OpenFoodTox](https://www.efsa.europa.eu/en/data-report/chemical-hazards-database-openfoodtox) | Excel and IUCLID archives |
| DB006 | [Comparative Toxicogenomics Database](https://ctdbase.org/) | Web and downloadable tables |
| DB020 | [PANORAMIX concentration-response archive](https://doi.org/10.5281/zenodo.20402074) | Zenodo archive and publisher XLSX supplements reported by paper |
| DB026 | [NIEHS CEBS Ames individual test data](https://cebs-ext.niehs.nih.gov/datasets/search/ames) | Guided table; whole-collection download via linked DOI |
| DB027 | [NIEHS CEBS genetox and mammalian studies](https://cebs-ext.niehs.nih.gov/datasets/) | Study-specific Excel/PDF and collection downloads |
| DB028 | [NIEHS ICE endpoint workbooks](https://ice.ntp.niehs.nih.gov/downloads/DataonICE/) | XLSX; ADME_Parameters.xlsx, Cancer.xlsx, Endocrine.xlsx, DART.xlsx; other snapshots |
| DB029 | [EPA ToxValDB](https://pmc.ncbi.nlm.nih.gov/articles/PMC12931138/) | Excel source tables, MySQL package, dictionary |
| DB030 | [EPA ToxRefDB](https://www.epa.gov/comptox-tools/downloadable-computational-toxicology-data) | Database package and user guide linked from official catalogue |
| DB031 | [EPA ToxCast / invitrodb single chemical data](https://www.epa.gov/comptox-tools/computational-toxicology-and-exposure-apis-data-domains) | Download packages and Bioactivity API |
| DB032 | [Therapeutics Data Commons toxicity datasets](https://tdcommons.ai/single_pred_tasks/tox/) | Documented Python loaders and dataset references |
| DB033 | [Open TG-GATEs](https://doi.org/10.1093/nar/gku955) | CEL, TSV metadata; archive/compound CSV exports |
| DB034 | [NIEHS DrugMatrix](https://cebs-ext.niehs.nih.gov/cebs/paper/15670) | Postgres archive; smaller pathology/assay files and label spreadsheets |
| DB035 | [GEO GSE292868 herbicide exposure in human hepatic cells](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE292868) | GEO metadata, processed/raw files and sequence links to be checked |
| DB037 | [CDC NHANES environmental chemicals](https://www.cdc.gov/exposurereport/data_tables.html) | SAS XPT plus documentation/codebooks; biomonitoring summary tables |
| DB045 | [EPA ECOTOX](https://www.epa.gov/comptox-tools/ecotoxicology-ecotox-knowledgebase-resource-hub) | Excel, delimited files, CSV summaries and bulk ASCII |
| DB046 | [Pesticide-gut bacteria metabolomics study data](https://www.nature.com/articles/s41467-025-59747-6) | Study supplement XLSX and MassIVE raw files reported |
| DB047 | [AOP-Wiki](https://aopwiki.org/info_pages/5) | Quarterly stable XML and nightly XML export |
| DB048 | [ChEMBL](https://www.ebi.ac.uk/training/online/courses/chembl-quick-tour/accessing-chembl-data/) | SQLite/PostgreSQL/MySQL; API; targeted downloads |
| DB053 | [JRC EURL ECVAM Ames-positive and Ames-negative collections](https://data.europa.eu/data/datasets/38701804-bc00-43c1-8af1-fe2d5265e8d7?locale=en) | XLS / XLSX |
| DB054 | [FDA DILIrank 2.0](https://www.fda.gov/science-research/liver-toxicity-knowledge-base-ltkb/drug-induced-liver-injury-rank-dilirank-20-dataset) | XLSX and web table |
| DB055 | [AI-CPTM compiled binary-mixture and zebrafish supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11281031/) | ZIP supplement; internal formats not inspected |
| DB059 | [Human Metabolome Database (HMDB)](https://www.hmdb.ca/downloads) | XML, SDF, spectral files and other exports |
| DB060 | [IARC Exposome-Explorer](https://exposome-explorer.iarc.fr/downloads) | CSV in ZIP files |
| DB071 | [PhytoHub dietary phytochemicals and metabolites](https://phytohub.eu/about) | Web compound table; bulk export unverified |
| DB076 | [FDA acrylamide analytical survey results](https://www.fda.gov/food/process-contaminants-food/survey-data-acrylamide-food) | HTML tables; export format pending |
| DB082 | [WHO JECFA evaluations database](https://apps.who.int/food-additives-contaminants-jecfa-database/Home/) | Searchable web records and referenced evaluations |
| DB087 | [FCCdb food-contact chemicals v5](https://zenodo.org/records/4296944) | XLSX |
| DB088 | [FCChumon food-contact chemicals monitored in humans](https://foodpackagingforum.org/resources/databases/fcchumon) | Dashboard/reference view |
| DB091 | [ANSES total-diet legacy files and EAT3 report tables](https://www.anses.fr/fr/article/les-etudes-de-lalimentation-totale-eat) | XLSX/XLS and PDF |
| DB096 | [BfR MEAL prepared-food occurrence workbooks](https://www.bfr.bund.de/forschung/forschungsfelder/forschung-zu-expositionsschaetzung/meal-studie/) | XLSX and final report PDF |

## Independent research collection

These papers, reports, references and discovery indexes are retained for their relevance; they do not need to support a current claim or link to a dataset. Review depth and limitations are in literature.csv.

| ID | Research source | Type / version |
|---|---|---|
| RS004 | [Embryotoxicity of pyrethroid insecticides and their mixtures in a human iPSC-based model](https://link.springer.com/article/10.1007/s00204-026-04448-2) | journal_article_2026 |
| RS005 | [In Vitro Bioassay Evidence for Chemical Mixture Propagation from the Environment to Humans](https://doi.org/10.1021/acs.est.6c00908) | journal_article_2026 |
| RS006 | [Multi-omics phenotyping of the gut-liver axis reveals metabolic perturbations from a low-dose pesticide mixture in rats](https://www.nature.com/articles/s42003-021-01990-w) | journal_article_2021 |
| RS008 | [Guidance on harmonised methodologies for combined exposure to multiple chemicals](https://efsa.onlinelibrary.wiley.com/doi/full/10.2903/j.efsa.2019.5634) | EFSA_2019 |
| RS010 | [PANORAMIX periodic project report](https://cordis.europa.eu/project/id/101036631/reporting) | periodic_report |
| RS011 | [EDC-MixRisk project report](https://cordis.europa.eu/project/id/634880/reporting) | completed_project_report |
| RS012 | [From cohorts to molecules: Adverse impacts of endocrine disrupting mixtures](https://pubmed.ncbi.nlm.nih.gov/35175820/) | journal_article_2022 |
| RS015 | [Mapping pesticide-induced metabolic alterations in human gut bacteria](https://www.nature.com/articles/s41467-025-59747-6) | journal_article_2025 |
| RS016 | [Mapping Pesticide-Induced Metabolic Alterations in Human Gut Bacteria - preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC11601348/) | preprint_2024 |
| RS017 | [Major Pesticides Are More Toxic to Human Cells Than Their Declared Active Principles](https://pmc.ncbi.nlm.nih.gov/articles/pmid/24719846/) | journal_article_2014 |
| RS018 | [Chlorpyrifos Technical Fact Sheet - archived](https://npic.orst.edu/factsheets/archive/chlorptech.html) | archived_reference |
| RS019 | [Cadmium ToxGuide](https://www.atsdr.cdc.gov/toxguides/toxguide-5.pdf) | ATSDR_2026_guide |
| RS020 | [Risk assessment of N-nitrosamines in food](https://doi.org/10.2903/j.efsa.2023.7884) | EFSA_2023 |
| RS024 | [Europe PMC programmatic literature access](https://dev.europepmc.org/RestfulWebService) | API_documentation |
| RS027 | [Extracting chemical food safety hazards from scientific literature automatically using LLMs](https://arxiv.org/abs/2405.15787) | authors_preprint_2024_and_later_journal_version |
| RS035 | [A Machine-Learning-Driven Pathophysiology-Based New Approach Method for the Dose-Dependent Assessment of Hazardous Chemical Mixtures and Experimental Validations](https://pmc.ncbi.nlm.nih.gov/articles/PMC11281031/) | journal_article_2024 |
| RS037 | [EURL ECVAM Genotoxicity and Carcinogenicity Database of Substances Eliciting Negative Results in the Ames Test: Construction of the Database](https://pmc.ncbi.nlm.nih.gov/articles/PMC7374420/) | journal_article_2020 |
| RS038 | [DILIrank 2.0: An updated and expanded database for drug-induced liver injury risk based on FDA labeling and a literature review](https://www.sciencedirect.com/science/article/pii/S1359644625001989) | journal_article_2025 |
| RS043 | [Natural toxins in food - WHO](https://www.who.int/news-room/fact-sheets/detail/natural-toxins-in-food) | WHO_web_fact_sheet |
| RS050 | [Risk assessment of glycoalkaloids in feed and food, in particular in potatoes and potato-derived products](https://onlinelibrary.wiley.com/doi/10.2903/j.efsa.2020.6222/full) | EFSA_2020 |
| RS053 | [Scientific Opinion on acrylamide in food](https://doi.org/10.2903/j.efsa.2015.4104) | EFSA_2015 |
| RS057 | [Why You Should Avoid Eating Starfruit - National Kidney Foundation](https://www.kidney.org/kidney-topics/why-you-should-avoid-eating-starfruit) | NKF_web_article |
| RS058 | [Pollen Food Allergy Syndrome - ACAAI](https://acaai.org/allergies/allergic-conditions/food/pollen-food-allergy-syndrome/) | ACAAI_web_reference |
| RS059 | [An International Delphi Consensus on the Management of Pollen-Food Allergy Syndrome](https://doi.org/10.1016/j.jaip.2024.09.037) | journal_report_2024 |
| RS072 | [Specific effects on the thyroid relevant for performing a dietary cumulative risk assessment of pesticide residues: 2024 update](https://doi.org/10.2903/j.efsa.2024.8672) | EFSA_2024 |
| RS073 | [Cumulative dietary risk characterisation of pesticides that have chronic effects on the thyroid](https://doi.org/10.2903/j.efsa.2020.6088) | EFSA_2020 |
| RS074 | [Cumulative dietary risk characterisation of pesticides that have acute effects on the nervous system](https://doi.org/10.2903/j.efsa.2020.6087) | EFSA_2020 |
| RS075 | [Risk to human health related to the presence of perfluoroalkyl substances in food](https://doi.org/10.2903/j.efsa.2020.6223) | EFSA_2020 |
| RS076 | [Update of the risk assessment of inorganic arsenic in food](https://doi.org/10.2903/j.efsa.2024.8488) | EFSA_2024 |
| RS077 | [Cadmium in Food and Foodwares - FDA](https://www.fda.gov/food/environmental-contaminants-food/cadmium-food-and-foodwares) | FDA_web_reference_reviewed_2026 |
| RS084 | [The effects of PFOA on physiological processes and oxidative damage in edible vegetables](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917592/) | journal_article_2026 |
| RS086 | [Overview of intentionally used food contact chemicals and their hazards](https://doi.org/10.1016/j.envint.2020.106225) | online_2020 |
| RS087 | [Evidence for widespread human exposure to food contact chemicals](https://doi.org/10.1038/s41370-024-00718-2) | online_2024_issue_2025 |
| RS088 | [Re-evaluation of the risks to public health related to BPA in foodstuffs](https://doi.org/10.2903/j.efsa.2023.6857) | EFSA_2023 |
| RS089 | [French Total Diet Study 3 results volume 1: acrylamide, aluminium, silver, cadmium, mercury and lead](https://www.anses.fr/system/files/ERCA2019-SA-0010-RA-2.pdf) | ANSES_January_2026 |
| RS097 | [Prenatal Exposure to Organophosphate Pesticides and IQ in 7-Year-Old Children](https://pmc.ncbi.nlm.nih.gov/articles/PMC3237357/) | journal_article_2011 |
| RS099 | [Reclaimed water irrigation in hydroponics: Dose-dependent uptake of PMT substances and implications for lettuce and human health](https://www.sciencedirect.com/science/article/pii/S0269749125015763) | journal_article_2025 |
| RS101 | [Bisphenol A: BfR proposes health based guidance value; current exposure data needed for a full risk assessment](https://zenodo.org/records/8340281) | BfR_018_2023 |

## Source coverage and open questions

- Read source methods or documentation and inspect a representative data/codebook sample where accessible.
- Retain original identifiers, quantities, conditions, versions and unknowns before harmonising anything.
- Keep related versions and shared upstream datasets linked to avoid counting them as independent observations.
- Store useful research even when data is unavailable or it answers a different project question.
- Reuse completed source-specific EDA. Current work follows the Product A/B ingredient, interaction and crop/human-health workflow; see the [work plan](../../TODO.md). Retain conditions, dose and evidence status before interpreting effects.

## Quantitative AChE example

The [malathion/malaoxon notebook and findings](../reports/MALATHION_MALAOXON_FINDINGS.md) add 832 compatible observations across human-cell and recombinant-human-enzyme assays, current EU/JMPR reference context and two bounded assay-response models. Clinical outcomes, carcinogenicity and farm exposure are not predicted. Source protocols, incomplete fields and unsupported model contexts remain explicit.
