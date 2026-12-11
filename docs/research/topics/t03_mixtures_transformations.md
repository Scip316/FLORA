# T03: Mixtures, contact, compatibility and transformation products

Core supporting research for chemical-to-health analysis. Separate chemical reactions, physical incompatibility, plant injury and combined biological effects. Retain participants, dose/ratio, matrix, conditions, time and measured endpoint; downstream food-processing examples remain background.

[Research hub](../README.md) | [Current T1 contract](../../specifications/T1_FOOD_ASSESSMENT.md)

**Source collection reviewed:** 30 November 2026. **Repository scope/status reconciled:** 2 December 2026. Discovery access notes describe that review, not a current service check. Acquisition manifests and the [maintained findings](../reports/README.md) establish subsequent local availability and completed analysis.

Collect research on ingredients within fertilisers/pesticides, product-to-product combinations, food-chemical contact and mixtures inside biological systems. Include combinations of more than two participants.

## Streams investigated

The [whole-fruit lifecycle review](../notes/FRUIT_LIFECYCLE_RESEARCH.md) adds sanitizer by-products, maturity/cooking precursors, preservation, coatings and packaging pathways. Keep chemical reactions distinct from combined biological effects and record reductions or unchanged outcomes too.

- Physical compatibility, precipitation and nutrient availability
- Chemical reactions, degradation and transformation products
- Biological combined effects, addition, synergy and antagonism
- Tank mixing, sequential application, residue contact and higher-order mixtures

## Research notes

The [focused chemical-food-health notes](../chemical_health/chemical_food_health.md) retain earlier pathway findings, human-risk research and data limitations. The [study-note CSV](<../../../research notes/notes/chemical_food_notes.csv>) separates source observations, health relevance and gaps.

The [UMass compatibility reference](https://www.umass.edu/agriculture-food-environment/book/export/html/9854) discusses incompatibility in concentrated nutrient solutions. This is a separate stream from human toxicity. [PHREEQC](https://www.usgs.gov/software/phreeqc-version-3) supplies aqueous-chemistry data/models; 252 equations were subsequently exported in the pre-harvest EDA. They do not establish farming-mixture toxicity.

PANORAMIX, the EPA mixture repository and the three-pyrethroid study remain direct mixture research candidates. Preserve ingredient identities, ratios, dose, environment, time and measured endpoint. A physical incompatibility, a new chemical product and a combined cellular response should retain their distinct meanings. Source papers and theory remain useful without an immediate FLORA claim or selected model.

### Additional collection: 30 November 2026

The [2024 AI-CPTM supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11281031/) describes compiled experimental binary mixtures, virtual mixtures, model outputs and zebrafish validation. These require separate evidence labels. [CheMixHub](https://github.com/chemcognition-lab/chemixhub) is an adjacent source for mixture composition and physical-property research, rather than measured human toxicity. No newly found source establishes the original hypothetical PA/PB/PC reaction on bananas.

## Database and dataset candidates

Source descriptions and file inventories are discovery evidence. See the catalogue for access limitations and whether any actual data has been inspected.

| ID | Source | Format / access route |
|---|---|---|
| DB001 | [PANORAMIX hazard values database](https://zenodo.org/records/20178342) | Acquired ZIP/workbook; response and mixture tables profiled in the original-batch EDA |
| DB003 | [NOAA CAMEO Chemicals](https://cameochemicals.noaa.gov/) | Web datasheets and reactivity interface |
| DB004 | [EPA ToxCast mixtures](https://github.com/USEPA/CompTox-ToxCast-mixtures) | Acquired mixture-input XLSX/CSV and upstream README; outcome labels are not in this local subset |
| DB016 | [EuroMix toolbox data repository](https://research.wur.nl/en/publications/the-euromix-toolbox-of-models-and-data-to-support-chemical-mixtur/) | Toolbox/repository described in report; PDF handbook |
| DB017 | [EPA CheT](https://cim.epa.gov/chet/) | Search interface; export format not established |
| DB020 | [PANORAMIX concentration-response archive](https://doi.org/10.5281/zenodo.20402074) | Zenodo archive and publisher XLSX supplements reported by paper |
| DB055 | [AI-CPTM compiled binary-mixture and zebrafish supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11281031/) | ZIP supplement; internal formats not inspected |
| DB056 | [CheMixHub chemical mixture property benchmarks](https://github.com/chemcognition-lab/chemixhub) | Repository datasets; CSV example; some tasks require external acquisition |
| DB063 | [enviPath curated environmental biotransformation packages](https://wiki.envipath.com/doku.php?id=packages) | Web packages; bulk/API export not established in this pass |
| DB065 | [CHEFS European food safety monitoring integration](https://github.com/WFSRDataScience/CHEFS) | Python/SQL import pipeline; upstream archives; PostgreSQL |
| DB076 | [FDA acrylamide analytical survey results](https://www.fda.gov/food/process-contaminants-food/survey-data-acrylamide-food) | HTML tables; export format pending |
| DB086 | [FCCmigex evidence map and NORMAN S112 identifier list](https://foodpackagingforum.org/resources/databases/fccmigex) | Dashboard; S112 CSV/XLSX/TXT |
| DB090 | [UK HSE pesticide residues sample and summary tables](https://www.data.gov.uk/dataset/5d5028ef-9918-4ab7-8755-81f3ad06f308/pesticide-residues-in-food) | ODS |
| DB093 | [Lamotrigine cucumber metabolism study and supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | Article and PDF supplement |
| DB097 | [FDA regulatory pesticide monitoring analytical data](https://www.fda.gov/food/pesticides/pesticide-residue-monitoring-report-and-data-fy-2024) | ZIP containing TXT files and PDF manual |
| DB098 | [CFIA fresh-fruit/vegetable pesticide targeted survey](https://open.canada.ca/data/en/dataset/33cebf9e-c10c-437e-bea4-8080ec1a89c5) | CSV and PDF |
| DB099 | [California DPR annual pesticide residue data](https://www.cdpr.ca.gov/report/2023-california-pesticide-residue-monitoring-program-report/) | XLSX and PDF |

## Independent research collection

These papers, reports, references and discovery indexes are retained for their relevance; they do not need to support a current claim or link to a dataset. Review depth and limitations are in literature.csv.

| ID | Research source | Type / version |
|---|---|---|
| RS002 | [Evaluating combined effects of pesticide and crop nutrition on weevil damage in East African Highland Bananas](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0282493) | journal_article_2023 |
| RS004 | [Embryotoxicity of pyrethroid insecticides and their mixtures in a human iPSC-based model](https://link.springer.com/article/10.1007/s00204-026-04448-2) | journal_article_2026 |
| RS005 | [In Vitro Bioassay Evidence for Chemical Mixture Propagation from the Environment to Humans](https://doi.org/10.1021/acs.est.6c00908) | journal_article_2026 |
| RS006 | [Multi-omics phenotyping of the gut-liver axis reveals metabolic perturbations from a low-dose pesticide mixture in rats](https://www.nature.com/articles/s42003-021-01990-w) | journal_article_2021 |
| RS007 | [Benzene production from benzoic acid with ascorbic acid and a transition-metal catalyst](https://pubs.acs.org/doi/abs/10.1021/jf00029a001) | journal_article_1993 |
| RS008 | [Guidance on harmonised methodologies for combined exposure to multiple chemicals](https://efsa.onlinelibrary.wiley.com/doi/full/10.2903/j.efsa.2019.5634) | EFSA_2019 |
| RS009 | [EuroMix handbook for mixture risk assessment - Deliverable 8.3](https://zenodo.org/records/3560720) | project_deliverable_2019 |
| RS010 | [PANORAMIX periodic project report](https://cordis.europa.eu/project/id/101036631/reporting) | periodic_report |
| RS011 | [EDC-MixRisk project report](https://cordis.europa.eu/project/id/634880/reporting) | completed_project_report |
| RS012 | [From cohorts to molecules: Adverse impacts of endocrine disrupting mixtures](https://pubmed.ncbi.nlm.nih.gov/35175820/) | journal_article_2022 |
| RS017 | [Major Pesticides Are More Toxic to Human Cells Than Their Declared Active Principles](https://pmc.ncbi.nlm.nih.gov/articles/pmid/24719846/) | journal_article_2014 |
| RS020 | [Risk assessment of N-nitrosamines in food](https://doi.org/10.2903/j.efsa.2023.7884) | EFSA_2023 |
| RS021 | [Greenhouse Best Management Practices - fertilizer compatibility](https://www.umass.edu/agriculture-food-environment/book/export/html/9854) | university_guidance |
| RS022 | [PHREEQC Version 3](https://www.usgs.gov/software/phreeqc-version-3) | USGS_reference |
| RS024 | [Europe PMC programmatic literature access](https://dev.europepmc.org/RestfulWebService) | API_documentation |
| RS035 | [A Machine-Learning-Driven Pathophysiology-Based New Approach Method for the Dose-Dependent Assessment of Hazardous Chemical Mixtures and Experimental Validations](https://pmc.ncbi.nlm.nih.gov/articles/PMC11281031/) | journal_article_2024 |
| RS036 | [CheMixHub: Datasets and Benchmarks for Chemical Mixture Property Prediction](https://proceedings.neurips.cc/paper_files/paper/2025/file/2f803abdcad9de35b45d5a656dade45c-Paper-Datasets_and_Benchmarks_Track.pdf) | NeurIPS_2025 |
| RS041 | [Eawag-Soil in enviPath: a new resource for exploring regulatory pesticide soil biodegradation pathways and half-life data](https://doi.org/10.1039/C6EM00697C) | journal_article_2017 |
| RS042 | [Food safety trends across Europe: insights from the 392-million-entry CompreHensive European Food Safety (CHEFS) database](https://doi.org/10.1016/j.foodcont.2025.111816) | journal_article_2026 |
| RS045 | [Ethylene compatibility of produce - UC Davis expert discussion](https://postharvest.ucdavis.edu/ask-produce-docs/can-you-help-me-more-detailed-information-about-ethylene-compatibility-produce) | university_web_reference |
| RS047 | [Apple Scab - UC IPM crop management guideline](https://ipm.ucanr.edu/agriculture/apple/apple-scab/) | UC_IPM_table_updated_2015 |
| RS048 | [Copper-based Bactericides and Fungicides - Pacific Northwest handbook](https://pnwhandbooks.org/node/25411/print) | March_2023_revision |
| RS049 | [Chlorate risk assessment - joint EFSA/BfR document](https://www.efsa.europa.eu/sites/default/files/assets/4135ax1.pdf) | June_2015 |
| RS053 | [Scientific Opinion on acrylamide in food](https://doi.org/10.2903/j.efsa.2015.4104) | EFSA_2015 |
| RS054 | [Grapefruit Juice and Some Drugs Don't Mix](https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix) | FDA_web_article |
| RS061 | [Supplementation of the Diet by Exogenous Myrosinase via Mustard Seeds to Increase the Bioavailability of Sulforaphane in Healthy Human Subjects after the Consumption of Cooked Broccoli](https://pubmed.ncbi.nlm.nih.gov/29806738/) | journal_article_2018 |
| RS062 | [Exogenous myrosinase from mustard seed increases bioavailability of sulforaphane from a glucoraphanin-rich broccoli seed extract in a randomized clinical study](https://www.nature.com/articles/s41598-026-39389-4) | journal_article_2026 |
| RS063 | [Bioavailability of soluble oxalate from spinach eaten with and without milk products](https://pubmed.ncbi.nlm.nih.gov/12810415/) | journal_article_2003 |
| RS071 | [The 2024 European Union report on pesticide residues in food](https://doi.org/10.2903/j.efsa.2026.10054) | EFSA_2026 |
| RS072 | [Specific effects on the thyroid relevant for performing a dietary cumulative risk assessment of pesticide residues: 2024 update](https://doi.org/10.2903/j.efsa.2024.8672) | EFSA_2024 |
| RS073 | [Cumulative dietary risk characterisation of pesticides that have chronic effects on the thyroid](https://doi.org/10.2903/j.efsa.2020.6088) | EFSA_2020 |
| RS074 | [Cumulative dietary risk characterisation of pesticides that have acute effects on the nervous system](https://doi.org/10.2903/j.efsa.2020.6087) | EFSA_2020 |
| RS079 | [Pharmacokinetics of the Recalcitrant Drug Lamotrigine: Identification and Distribution of Metabolites in Cucumber Plants](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | journal_article |
| RS085 | [Systematic evidence on migrating and extractable food contact chemicals: most chemicals detected in food contact materials are not listed for use](https://doi.org/10.1080/10408398.2022.2067828) | online_2022_print_2023 |
| RS091 | [Effectiveness of Commercial and Homemade Washing Agents in Removing Pesticide Residues on and in Apples](https://doi.org/10.1021/acs.jafc.7b03118) | journal_article_2017 |
| RS092 | [Understanding the impact of a non-ionic surfactant alkylphenol ethoxylate on SERS analysis of pesticides on apple surfaces](https://www.sciencedirect.com/science/article/abs/pii/S138614252300639X) | journal_article_2023 |
| RS098 | [Simultaneous detection of mycotoxins and pesticides in human urine samples: a 24-h diet intervention comparing conventional and organic diets in Spain](https://pubmed.ncbi.nlm.nih.gov/38599273/) | journal_article_2024 |

## Source coverage and open questions

- Read source methods or documentation and inspect a representative data/codebook sample where accessible.
- Retain original identifiers, quantities, conditions, versions and unknowns before harmonising anything.
- Keep related versions and shared upstream datasets linked to avoid counting them as independent observations.
- Store useful research even when data is unavailable or it answers a different project question.
- Reuse completed source-specific EDA. Current work follows the Product A/B ingredient, interaction and crop/human-health workflow; see the [work plan](../../TODO.md). Retain conditions, dose and evidence status before interpreting effects.

## Bounded AChE case

The [malathion/malaoxon case](../reports/MALATHION_MALAOXON_FINDINGS.md) now retains six source-qualified mechanism, hydrolysis, impurity, mixture and assessment records. Direct reactions, biological mixture effects and human exposure remain distinct. The abstract-level bovine malaoxon/isomalathion mixture finding is not a measured human synergy matrix; no universal multiplier or mixture classifier is fitted.
