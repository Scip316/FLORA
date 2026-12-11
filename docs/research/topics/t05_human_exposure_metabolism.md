# T05: Human ingestion, digestion, metabolism and internal exposure

Core supporting research for chemical-to-human-health analysis. Retain route, dose, duration, absorption, metabolism and test-system context. Source-specific ingestion/internal-exposure evidence informs interpretation; consumption behaviour is not an input to the later pre-harvest cultivation scenario.

[Research hub](../README.md) | [Current T1 contract](../../specifications/T1_FOOD_ASSESSMENT.md)

**Source collection reviewed:** 30 November 2026. **Repository scope/status reconciled:** 2 December 2026. Discovery access notes describe that review, not a current service check. Acquisition manifests and the [maintained findings](../reports/README.md) establish subsequent local availability and completed analysis.

Collect research on how agricultural chemicals, their mixtures, food constituents and transformation products behave after ingestion. Include digestion, absorption, distribution, metabolism, excretion and internal exposure.

## Streams investigated

- Food intake, digestive conditions and bioaccessibility
- Absorption, plasma binding, transport and tissue distribution
- Metabolic bioactivation/detoxification, parent chemicals and metabolites
- Gut microbiota, repeated exposure, clearance and human biomonitoring

## Research notes

The [focused chemical-food-health notes](../chemical_health/chemical_food_health.md) retain earlier pathway findings, human-risk research and data limitations. The [study-note CSV](<../../../research notes/notes/chemical_food_notes.csv>) separates source observations, health relevance and gaps.

[httk](https://github.com/USEPA/CompTox-ExpoCast-httk) and the [ICE files](https://ice.ntp.niehs.nih.gov/downloads/DataonICE/) provide parameter-data candidates. NHANES, GIFT and EFSA food-consumption sources address different parts of exposure research.

The [pesticide/gut-bacteria study](https://www.nature.com/articles/s41467-025-59747-6) adds a microbiome/metabolite stream. Its related [preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC11601348/) lists an Excel supplement and raw-data accessions; reconcile versions before treating records as distinct studies. Human-derived bacterial cultures and mouse follow-up are not human feeding trials.

The archived [NPIC chlorpyrifos reference](https://npic.orst.edu/factsheets/archive/chlorptech.html) illustrates why bioactivation and detoxification deserve separate collection. [ATSDR cadmium material](https://www.atsdr.cdc.gov/toxguides/toxguide-5.pdf) adds a metal-distribution/persistence stream. These references do not establish exposure from a particular banana.

### Additional collection: 30 November 2026

[Exposome-Explorer](https://exposome-explorer.iarc.fr/downloads) supplies CSV routes for exposure biomarkers, microbial metabolites and concentrations. Published associations retain their original evidence context. Existing FLORA concentration associations are exploratory; chemical-to-health endpoint analysis remains to build. [HMDB](https://hmdb.ca/about) offers metabolite/biological context, with evidence categories and reuse restrictions to inspect. The independent [INFOGEST protocol](https://www.nature.com/articles/s41596-018-0119-1) provides a digestion-method stream: bioaccessibility is distinct from absorption or a complete human ADME model.

## Database and dataset candidates

Source descriptions and file inventories are discovery evidence. See the catalogue for access limitations and whether any actual data has been inspected.

| ID | Source | Format / access route |
|---|---|---|
| DB001 | [PANORAMIX hazard values database](https://zenodo.org/records/20178342) | Acquired ZIP/workbook; response and mixture tables profiled in the original-batch EDA |
| DB005 | [EFSA OpenFoodTox](https://www.efsa.europa.eu/en/data-report/chemical-hazards-database-openfoodtox) | Excel and IUCLID archives |
| DB016 | [EuroMix toolbox data repository](https://research.wur.nl/en/publications/the-euromix-toolbox-of-models-and-data-to-support-chemical-mixtur/) | Toolbox/repository described in report; PDF handbook |
| DB028 | [NIEHS ICE endpoint workbooks](https://ice.ntp.niehs.nih.gov/downloads/DataonICE/) | XLSX; ADME_Parameters.xlsx, Cancer.xlsx, Endocrine.xlsx, DART.xlsx; other snapshots |
| DB029 | [EPA ToxValDB](https://pmc.ncbi.nlm.nih.gov/articles/PMC12931138/) | Excel source tables, MySQL package, dictionary |
| DB030 | [EPA ToxRefDB](https://www.epa.gov/comptox-tools/downloadable-computational-toxicology-data) | Database package and user guide linked from official catalogue |
| DB033 | [Open TG-GATEs](https://doi.org/10.1093/nar/gku955) | CEL, TSV metadata; archive/compound CSV exports |
| DB034 | [NIEHS DrugMatrix](https://cebs-ext.niehs.nih.gov/cebs/paper/15670) | Postgres archive; smaller pathology/assay files and label spreadsheets |
| DB035 | [GEO GSE292868 herbicide exposure in human hepatic cells](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE292868) | GEO metadata, processed/raw files and sequence links to be checked |
| DB036 | [EPA httk parameter data](https://github.com/USEPA/CompTox-ExpoCast-httk) | R package data tables; source repository |
| DB037 | [CDC NHANES environmental chemicals](https://www.cdc.gov/exposurereport/data_tables.html) | SAS XPT plus documentation/codebooks; biomonitoring summary tables |
| DB038 | [FAO/WHO GIFT](https://www.fao.org/gift-individual-food-consumption/data/en) | Survey-dependent downloadable data and details |
| DB039 | [EFSA Comprehensive Food Consumption Database](https://www.efsa.europa.eu/en/data-report/food-consumption) | Download/visualisation routes; underlying microdata access differs |
| DB046 | [Pesticide-gut bacteria metabolomics study data](https://www.nature.com/articles/s41467-025-59747-6) | Study supplement XLSX and MassIVE raw files reported |
| DB048 | [ChEMBL](https://www.ebi.ac.uk/training/online/courses/chembl-quick-tour/accessing-chembl-data/) | SQLite/PostgreSQL/MySQL; API; targeted downloads |
| DB054 | [FDA DILIrank 2.0](https://www.fda.gov/science-research/liver-toxicity-knowledge-base-ltkb/drug-induced-liver-injury-rank-dilirank-20-dataset) | XLSX and web table |
| DB057 | [FDA Total Diet Study analytical results](https://www.fda.gov/food/fda-total-diet-study-tds/fda-total-diet-study-tds-results) | ZIP tab-delimited files; TXT; XLSX; dashboard exports |
| DB058 | [FDA PFAS food analytical results](https://www.fda.gov/food/environmental-contaminants-food/analytical-results-testing-food-pfas-environmental-contamination) | XLSX and PDF by collection |
| DB059 | [Human Metabolome Database (HMDB)](https://www.hmdb.ca/downloads) | XML, SDF, spectral files and other exports |
| DB060 | [IARC Exposome-Explorer](https://exposome-explorer.iarc.fr/downloads) | CSV in ZIP files |
| DB062 | [Folpet banana whole-fruit/peel/pulp residue trial tables](https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2026.10168) | HTML/PDF appendices; background dossier route |
| DB066 | [FAO/INFOODS PhyFoodComp phytate database](https://www.fao.org/infoods/infoods/tables-and-databases/faoinfoods-databases/en/) | XLSX and PDF guide |
| DB071 | [PhytoHub dietary phytochemicals and metabolites](https://phytohub.eu/about) | Web compound table; bulk export unverified |
| DB072 | [Phenol-Explorer](https://academic.oup.com/database/article/doi/10.1093/database/bap024/401207) | Web database described; current bulk endpoint unverified |
| DB073 | [WHO GEMS/Food contaminants database](https://www.who.int/teams/nutrition-and-food-safety/databases/global-environment-monitoring-system-food-contamination/) | Web search/submission; export scope not established |
| DB075 | [UK FSA leafy-vegetable nitrate surveillance](https://www.food.gov.uk/research/chemical-hazards-in-food-and-feed/nitrate-monitoring-in-spinach-and-lettuce-surveillance-programme) | Report/data route pending |
| DB082 | [WHO JECFA evaluations database](https://apps.who.int/food-additives-contaminants-jecfa-database/Home/) | Searchable web records and referenced evaluations |
| DB083 | [WHO JMPR pesticide evaluation inventory](https://apps.who.int/pesticide-residues-jmpr-database/) | Searchable web inventory |
| DB085 | [FSANZ apple-product patulin survey](https://www.foodstandards.gov.au/publications/patulin) | PDF report with tables; raw spreadsheet not established |
| DB086 | [FCCmigex evidence map and NORMAN S112 identifier list](https://foodpackagingforum.org/resources/databases/fccmigex) | Dashboard; S112 CSV/XLSX/TXT |
| DB088 | [FCChumon food-contact chemicals monitored in humans](https://foodpackagingforum.org/resources/databases/fcchumon) | Dashboard/reference view |
| DB089 | [Health Canada CANLINE surveillance](https://open.canada.ca/data/en/dataset/01c12f93-d14c-4005-b671-e40030a3aa2c) | Searchable web portal; exports unverified |
| DB090 | [UK HSE pesticide residues sample and summary tables](https://www.data.gov.uk/dataset/5d5028ef-9918-4ab7-8755-81f3ad06f308/pesticide-residues-in-food) | ODS |
| DB091 | [ANSES total-diet legacy files and EAT3 report tables](https://www.anses.fr/fr/article/les-etudes-de-lalimentation-totale-eat) | XLSX/XLS and PDF |
| DB093 | [Lamotrigine cucumber metabolism study and supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | Article and PDF supplement |
| DB095 | [Minnesota biosolids PFAS field data](https://pmc.ncbi.nlm.nih.gov/articles/PMC13373352/) | Listed MPCA XLSX; article tables |
| DB096 | [BfR MEAL prepared-food occurrence workbooks](https://www.bfr.bund.de/forschung/forschungsfelder/forschung-zu-expositionsschaetzung/meal-studie/) | XLSX and final report PDF |
| DB097 | [FDA regulatory pesticide monitoring analytical data](https://www.fda.gov/food/pesticides/pesticide-residue-monitoring-report-and-data-fy-2024) | ZIP containing TXT files and PDF manual |
| DB098 | [CFIA fresh-fruit/vegetable pesticide targeted survey](https://open.canada.ca/data/en/dataset/33cebf9e-c10c-437e-bea4-8080ec1a89c5) | CSV and PDF |
| DB099 | [California DPR annual pesticide residue data](https://www.cdpr.ca.gov/report/2023-california-pesticide-residue-monitoring-program-report/) | XLSX and PDF |
| DB100 | [Industrial-park crop PFAS occurrence and exposure supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054258/) | Article tables and ZIP supplement |

## Independent research collection

These papers, reports, references and discovery indexes are retained for their relevance; they do not need to support a current claim or link to a dataset. Review depth and limitations are in literature.csv.

| ID | Research source | Type / version |
|---|---|---|
| RS005 | [In Vitro Bioassay Evidence for Chemical Mixture Propagation from the Environment to Humans](https://doi.org/10.1021/acs.est.6c00908) | journal_article_2026 |
| RS006 | [Multi-omics phenotyping of the gut-liver axis reveals metabolic perturbations from a low-dose pesticide mixture in rats](https://www.nature.com/articles/s42003-021-01990-w) | journal_article_2021 |
| RS008 | [Guidance on harmonised methodologies for combined exposure to multiple chemicals](https://efsa.onlinelibrary.wiley.com/doi/full/10.2903/j.efsa.2019.5634) | EFSA_2019 |
| RS009 | [EuroMix handbook for mixture risk assessment - Deliverable 8.3](https://zenodo.org/records/3560720) | project_deliverable_2019 |
| RS010 | [PANORAMIX periodic project report](https://cordis.europa.eu/project/id/101036631/reporting) | periodic_report |
| RS011 | [EDC-MixRisk project report](https://cordis.europa.eu/project/id/634880/reporting) | completed_project_report |
| RS012 | [From cohorts to molecules: Adverse impacts of endocrine disrupting mixtures](https://pubmed.ncbi.nlm.nih.gov/35175820/) | journal_article_2022 |
| RS015 | [Mapping pesticide-induced metabolic alterations in human gut bacteria](https://www.nature.com/articles/s41467-025-59747-6) | journal_article_2025 |
| RS016 | [Mapping Pesticide-Induced Metabolic Alterations in Human Gut Bacteria - preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC11601348/) | preprint_2024 |
| RS018 | [Chlorpyrifos Technical Fact Sheet - archived](https://npic.orst.edu/factsheets/archive/chlorptech.html) | archived_reference |
| RS019 | [Cadmium ToxGuide](https://www.atsdr.cdc.gov/toxguides/toxguide-5.pdf) | ATSDR_2026_guide |
| RS020 | [Risk assessment of N-nitrosamines in food](https://doi.org/10.2903/j.efsa.2023.7884) | EFSA_2023 |
| RS024 | [Europe PMC programmatic literature access](https://dev.europepmc.org/RestfulWebService) | API_documentation |
| RS034 | [Setting of import tolerance for folpet in bananas and modification of the existing maximum residue level in honey](https://doi.org/10.2903/j.efsa.2026.10168) | EFSA_2026 |
| RS038 | [DILIrank 2.0: An updated and expanded database for drug-induced liver injury risk based on FDA labeling and a literature review](https://www.sciencedirect.com/science/article/pii/S1359644625001989) | journal_article_2025 |
| RS039 | [Cadmium: prioritisation of measures to reduce exposure in the French population using an aggregate exposure approach](https://www.anses.fr/system/files/ERCA-2023-AUTO-0150-RA.pdf) | ANSES_February_2026 |
| RS040 | [INFOGEST static in vitro simulation of gastrointestinal food digestion](https://www.nature.com/articles/s41596-018-0119-1) | journal_protocol_2019 |
| RS043 | [Natural toxins in food - WHO](https://www.who.int/news-room/fact-sheets/detail/natural-toxins-in-food) | WHO_web_fact_sheet |
| RS044 | [Natural Toxins in Food - FDA](https://www.fda.gov/food/chemical-contaminants-pesticides/natural-toxins-food) | FDA_web_reference |
| RS049 | [Chlorate risk assessment - joint EFSA/BfR document](https://www.efsa.europa.eu/sites/default/files/assets/4135ax1.pdf) | June_2015 |
| RS050 | [Risk assessment of glycoalkaloids in feed and food, in particular in potatoes and potato-derived products](https://onlinelibrary.wiley.com/doi/10.2903/j.efsa.2020.6222/full) | EFSA_2020 |
| RS051 | [Evaluation of the health risks related to the presence of cyanogenic glycosides in foods other than raw apricot kernels](https://doi.org/10.2903/j.efsa.2019.5662) | EFSA_2019 |
| RS052 | [Nitrate in vegetables: assessment of risks and benefits - EFSA communication](https://www.efsa.europa.eu/en/news/efsa-balances-consumer-risks-nitrate-vegetables-benefits-balanced-diet-high) | EFSA_2008 |
| RS053 | [Scientific Opinion on acrylamide in food](https://doi.org/10.2903/j.efsa.2015.4104) | EFSA_2015 |
| RS054 | [Grapefruit Juice and Some Drugs Don't Mix](https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix) | FDA_web_article |
| RS055 | [Grapefruit: Beware of dangerous medication interactions - Mayo Clinic](https://www.mayoclinic.org/healthy-lifestyle/consumer-health/expert-answers/food-and-nutrition/faq-20057918) | Mayo_Clinic_web_article |
| RS056 | [Medicines and food: interacting combinations - Medsafe](https://www.medsafe.govt.nz/profs/PUArticles/September2024/Medicines-and-food-interacting-combinations.html) | September_2024 |
| RS057 | [Why You Should Avoid Eating Starfruit - National Kidney Foundation](https://www.kidney.org/kidney-topics/why-you-should-avoid-eating-starfruit) | NKF_web_article |
| RS058 | [Pollen Food Allergy Syndrome - ACAAI](https://acaai.org/allergies/allergic-conditions/food/pollen-food-allergy-syndrome/) | ACAAI_web_reference |
| RS059 | [An International Delphi Consensus on the Management of Pollen-Food Allergy Syndrome](https://doi.org/10.1016/j.jaip.2024.09.037) | journal_report_2024 |
| RS060 | [The Truth About Nightshades: Are They Bad for You? - Cleveland Clinic](https://health.clevelandclinic.org/whats-the-deal-with-nightshade-vegetables) | July_2025 |
| RS061 | [Supplementation of the Diet by Exogenous Myrosinase via Mustard Seeds to Increase the Bioavailability of Sulforaphane in Healthy Human Subjects after the Consumption of Cooked Broccoli](https://pubmed.ncbi.nlm.nih.gov/29806738/) | journal_article_2018 |
| RS062 | [Exogenous myrosinase from mustard seed increases bioavailability of sulforaphane from a glucoraphanin-rich broccoli seed extract in a randomized clinical study](https://www.nature.com/articles/s41598-026-39389-4) | journal_article_2026 |
| RS063 | [Bioavailability of soluble oxalate from spinach eaten with and without milk products](https://pubmed.ncbi.nlm.nih.gov/12810415/) | journal_article_2003 |
| RS064 | [Vorsicht beim Verzehr von bitteren Zucchini - BfR](https://www.bfr.bund.de/cm/343/vorsicht-beim-verzehr-von-bitteren-zucchini.pdf) | BfR_2015_German |
| RS065 | [Survey of patulin in apple juice and other apple products - FSANZ](https://www.foodstandards.gov.au/publications/patulin) | FSANZ_2023 |
| RS068 | [Phenol-Explorer 3.0: a major update to incorporate effects of food processing on polyphenol content](https://doi.org/10.1093/database/bat070) | journal_article_2013 |
| RS069 | [Salad Safety Risks of Raw Vegetables - Singapore Food Agency](https://www.sfa.gov.sg/food-safety-tips/food-risk-concerns/risk-at-a-glance/salad-safety) | SFA_web_article |
| RS071 | [The 2024 European Union report on pesticide residues in food](https://doi.org/10.2903/j.efsa.2026.10054) | EFSA_2026 |
| RS072 | [Specific effects on the thyroid relevant for performing a dietary cumulative risk assessment of pesticide residues: 2024 update](https://doi.org/10.2903/j.efsa.2024.8672) | EFSA_2024 |
| RS073 | [Cumulative dietary risk characterisation of pesticides that have chronic effects on the thyroid](https://doi.org/10.2903/j.efsa.2020.6088) | EFSA_2020 |
| RS074 | [Cumulative dietary risk characterisation of pesticides that have acute effects on the nervous system](https://doi.org/10.2903/j.efsa.2020.6087) | EFSA_2020 |
| RS075 | [Risk to human health related to the presence of perfluoroalkyl substances in food](https://doi.org/10.2903/j.efsa.2020.6223) | EFSA_2020 |
| RS076 | [Update of the risk assessment of inorganic arsenic in food](https://doi.org/10.2903/j.efsa.2024.8488) | EFSA_2024 |
| RS077 | [Cadmium in Food and Foodwares - FDA](https://www.fda.gov/food/environmental-contaminants-food/cadmium-food-and-foodwares) | FDA_web_reference_reviewed_2026 |
| RS079 | [Pharmacokinetics of the Recalcitrant Drug Lamotrigine: Identification and Distribution of Metabolites in Cucumber Plants](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | journal_article |
| RS083 | [Crop Contamination and Human Exposure to PFAS around a Fluorochemical Industrial Park in China](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054258/) | journal_article_2024 |
| RS085 | [Systematic evidence on migrating and extractable food contact chemicals: most chemicals detected in food contact materials are not listed for use](https://doi.org/10.1080/10408398.2022.2067828) | online_2022_print_2023 |
| RS087 | [Evidence for widespread human exposure to food contact chemicals](https://doi.org/10.1038/s41370-024-00718-2) | online_2024_issue_2025 |
| RS088 | [Re-evaluation of the risks to public health related to BPA in foodstuffs](https://doi.org/10.2903/j.efsa.2023.6857) | EFSA_2023 |
| RS089 | [French Total Diet Study 3 results volume 1: acrylamide, aluminium, silver, cadmium, mercury and lead](https://www.anses.fr/system/files/ERCA2019-SA-0010-RA-2.pdf) | ANSES_January_2026 |
| RS090 | [What's in your food? BfR MEAL Study final report](https://www.bfr.bund.de/assets/01_Ver%C3%B6ffentlichungen/Wissenschaftsberichte_englisch/whats-in-your-food-bfr-meal-study-final-report.pdf) | final_report_year_not_confirmed |
| RS093 | [Organic diet intervention significantly reduces urinary pesticide levels in U.S. children and adults](https://pubmed.ncbi.nlm.nih.gov/30765100/) | journal_article_2019 |
| RS094 | [Effect of Organic Diet Intervention on Pesticide Exposures in Young Children Living in Low-Income Urban and Agricultural Communities](https://pubmed.ncbi.nlm.nih.gov/25861095/) | journal_article_2015 |
| RS095 | [Effect of a 24-week randomized trial of an organic produce intervention on pyrethroid and organophosphate pesticide exposure among pregnant women](https://pubmed.ncbi.nlm.nih.gov/31324402/) | journal_article_2019 |
| RS096 | [Diet and food type affect urinary pesticide residue excretion profiles in healthy individuals: a randomized controlled dietary intervention trial](https://pubmed.ncbi.nlm.nih.gov/34718382/) | journal_article |
| RS097 | [Prenatal Exposure to Organophosphate Pesticides and IQ in 7-Year-Old Children](https://pmc.ncbi.nlm.nih.gov/articles/PMC3237357/) | journal_article_2011 |
| RS098 | [Simultaneous detection of mycotoxins and pesticides in human urine samples: a 24-h diet intervention comparing conventional and organic diets in Spain](https://pubmed.ncbi.nlm.nih.gov/38599273/) | journal_article_2024 |
| RS099 | [Reclaimed water irrigation in hydroponics: Dose-dependent uptake of PMT substances and implications for lettuce and human health](https://www.sciencedirect.com/science/article/pii/S0269749125015763) | journal_article_2025 |
| RS100 | [PFAS in land-applied biosolids: accumulation in soils, crop uptake, and potential dietary risk](https://pmc.ncbi.nlm.nih.gov/articles/PMC13373352/) | journal_article_2026 |
| RS101 | [Bisphenol A: BfR proposes health based guidance value; current exposure data needed for a full risk assessment](https://zenodo.org/records/8340281) | BfR_018_2023 |

## Source coverage and open questions

- Read source methods or documentation and inspect a representative data/codebook sample where accessible.
- Retain original identifiers, quantities, conditions, versions and unknowns before harmonising anything.
- Keep related versions and shared upstream datasets linked to avoid counting them as independent observations.
- Store useful research even when data is unavailable or it answers a different project question.
- Reuse completed source-specific EDA. Current work follows the Product A/B ingredient, interaction and crop/human-health workflow; see the [work plan](../../TODO.md). Retain conditions, dose and evidence status before interpreting effects.
