# T04: Crop uptake, food residues, handling and processing

Supporting research for later crop/food integration. Growth-period uptake, persistence and transformations may inform harvest outcomes. Post-harvest washing, storage, packaging and processing sections are background, excluded from farming scenario inputs; washing is not a baseline.

[Research hub](../README.md) | [Current T1 contract](../../specifications/T1_FOOD_ASSESSMENT.md)

**Source collection reviewed:** 30 November 2026. **Repository scope/status reconciled:** 2 December 2026. Discovery access notes describe that review, not a current service check. Acquisition manifests and the [maintained findings](../reports/README.md) establish subsequent local availability and completed analysis.

Investigate what happens between applying a substance and consuming the food, including uptake, surface residues, edible portions, storage, food processing and relevant contamination.

## Streams investigated

- Plant uptake, transport, persistence and environmental degradation
- Peel/pulp or edible-part measurements and laboratory methods
- Washing, peeling, cooking, storage and processing factors
- Monitoring data, sample provenance and food-contact or microbial contamination

## Research notes

The later [crop-growth pathway](../notes/FRUIT_LIFECYCLE_RESEARCH.md) runs from planting through harvest. Prioritise uptake, persistence, transformations and measured composition/residues linked to growth-period products/applications. Post-harvest washing, coatings, packaging, storage and processing are background; washing is not a baseline. Preserve source stage and review depth, including unknowns.

The [focused chemical-food-health notes](../chemical_health/chemical_food_health.md) retain earlier pathway findings, human-risk research and data limitations. The [study-note CSV](<../../../research notes/notes/chemical_food_notes.csv>) separates source observations, health relevance and gaps.

The original version-2 discovery lead was superseded for EDA by the [version-5 EU processing-factor dataset](https://zenodo.org/records/15363279). Its entries apply to particular pesticide/food/process combinations. Other USDA/EFSA collections remain separate leads; acquired monitoring sources and their analyses are indexed in the dated EDA reports.

Keep sample ID, edible portion, preparation, dates, analyte, units and reporting limits. Product applied to a crop, residue measured in food, and amount reaching the human body are different records. Food-safety and handling research can be retained independently of whether the same chemicals appear in a selected banana trial.

### Additional collection: 30 November 2026

The [2026 folpet assessment](https://doi.org/10.2903/j.efsa.2026.10168) includes banana whole-fruit, peel and pulp residue summaries and peeling factors. Preserve residue definitions and storage-stability qualifications. Its proposed limits are not an assertion about enacted law. [FDA TDS](https://www.fda.gov/food/fda-total-diet-study-tds/fda-total-diet-study-tds-results) adds prepared-food measurements; its separate PFAS releases include targeted sampling as well as surveillance. Do not pool their sampling designs automatically.

## Database and dataset candidates

Source descriptions and file inventories are discovery evidence. See the catalogue for access limitations and whether any actual data has been inspected.

| ID | Source | Format / access route |
|---|---|---|
| DB007 | [Hertfordshire PPDB / PFC](https://sitem.herts.ac.uk/aeru/asdb/) | Web; licensed Excel/Access exports |
| DB008 | [USDA Pesticide Data Program](https://www.ams.usda.gov/datasets/pdp) | Search; Excel/CSV; annual downloads |
| DB009 | [EFSA pesticide residue monitoring](https://www.efsa.europa.eu/en/data-report/chemical-monitoring) | Country datasets and report annexes on Zenodo; Excel and ZIP |
| DB019 | [Food AI Nexus](https://huggingface.co/food-ai-nexus) | Hugging Face datasets/models |
| DB040 | [EU pesticide processing-factor database](https://zenodo.org/records/6827098) | DB_Processing_factors_v2.xlsx |
| DB043 | [EPA PPLS / APPRIL](https://www.epa.gov/pesticide-labels/pesticide-product-label-system-ppls-application-program-interface-api) | PPLS JSON API; label PDFs; product searches |
| DB051 | [Musa fruit quality metabolite profiling](https://data.mendeley.com/datasets/rntnvdyb8s/1) | XLSX and instrument .d files |
| DB057 | [FDA Total Diet Study analytical results](https://www.fda.gov/food/fda-total-diet-study-tds/fda-total-diet-study-tds-results) | ZIP tab-delimited files; TXT; XLSX; dashboard exports |
| DB058 | [FDA PFAS food analytical results](https://www.fda.gov/food/environmental-contaminants-food/analytical-results-testing-food-pfas-environmental-contamination) | XLSX and PDF by collection |
| DB061 | [NORMAN EMPODAT chemical occurrence](https://www.norman-network.com/nds/empodat/) | Web search; Excel submission templates; export/API scope pending |
| DB062 | [Folpet banana whole-fruit/peel/pulp residue trial tables](https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2026.10168) | HTML/PDF appendices; background dossier route |
| DB063 | [enviPath curated environmental biotransformation packages](https://wiki.envipath.com/doku.php?id=packages) | Web packages; bulk/API export not established in this pass |
| DB064 | [JRC LUCAS heavy-metal measurements](https://esdac.jrc.ec.europa.eu/content/lucas-heavy-metals) | Data sheets and RTF metadata; exact workbook format pending |
| DB065 | [CHEFS European food safety monitoring integration](https://github.com/WFSRDataScience/CHEFS) | Python/SQL import pipeline; upstream archives; PostgreSQL |
| DB072 | [Phenol-Explorer](https://academic.oup.com/database/article/doi/10.1093/database/bap024/401207) | Web database described; current bulk endpoint unverified |
| DB073 | [WHO GEMS/Food contaminants database](https://www.who.int/teams/nutrition-and-food-safety/databases/global-environment-monitoring-system-food-contamination/) | Web search/submission; export scope not established |
| DB074 | [UC Davis Produce Facts sheets](https://postharvest.ucdavis.edu/produce-facts-sheets) | HTML/PDF reference sheets |
| DB075 | [UK FSA leafy-vegetable nitrate surveillance](https://www.food.gov.uk/research/chemical-hazards-in-food-and-feed/nitrate-monitoring-in-spinach-and-lettuce-surveillance-programme) | Report/data route pending |
| DB076 | [FDA acrylamide analytical survey results](https://www.fda.gov/food/process-contaminants-food/survey-data-acrylamide-food) | HTML tables; export format pending |
| DB083 | [WHO JMPR pesticide evaluation inventory](https://apps.who.int/pesticide-residues-jmpr-database/) | Searchable web inventory |
| DB084 | [Codex pesticide/commodity residue database](https://www.fao.org/fao-who-codexalimentarius/codex-texts/dbs/pestres/en/) | Web commodity/pesticide search |
| DB085 | [FSANZ apple-product patulin survey](https://www.foodstandards.gov.au/publications/patulin) | PDF report with tables; raw spreadsheet not established |
| DB086 | [FCCmigex evidence map and NORMAN S112 identifier list](https://foodpackagingforum.org/resources/databases/fccmigex) | Dashboard; S112 CSV/XLSX/TXT |
| DB087 | [FCCdb food-contact chemicals v5](https://zenodo.org/records/4296944) | XLSX |
| DB088 | [FCChumon food-contact chemicals monitored in humans](https://foodpackagingforum.org/resources/databases/fcchumon) | Dashboard/reference view |
| DB089 | [Health Canada CANLINE surveillance](https://open.canada.ca/data/en/dataset/01c12f93-d14c-4005-b671-e40030a3aa2c) | Searchable web portal; exports unverified |
| DB090 | [UK HSE pesticide residues sample and summary tables](https://www.data.gov.uk/dataset/5d5028ef-9918-4ab7-8755-81f3ad06f308/pesticide-residues-in-food) | ODS |
| DB091 | [ANSES total-diet legacy files and EAT3 report tables](https://www.anses.fr/fr/article/les-etudes-de-lalimentation-totale-eat) | XLSX/XLS and PDF |
| DB092 | [Recycled-water/biosolids field-vegetable contaminant study](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | Article tables; underlying file access unresolved |
| DB093 | [Lamotrigine cucumber metabolism study and supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | Article and PDF supplement |
| DB094 | [Hydroponic lettuce carbamazepine experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12297975/) | Article HTML/PDF tables; raw data on request |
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
| RS007 | [Benzene production from benzoic acid with ascorbic acid and a transition-metal catalyst](https://pubs.acs.org/doi/abs/10.1021/jf00029a001) | journal_article_1993 |
| RS018 | [Chlorpyrifos Technical Fact Sheet - archived](https://npic.orst.edu/factsheets/archive/chlorptech.html) | archived_reference |
| RS020 | [Risk assessment of N-nitrosamines in food](https://doi.org/10.2903/j.efsa.2023.7884) | EFSA_2023 |
| RS024 | [Europe PMC programmatic literature access](https://dev.europepmc.org/RestfulWebService) | API_documentation |
| RS027 | [Extracting chemical food safety hazards from scientific literature automatically using LLMs](https://arxiv.org/abs/2405.15787) | authors_preprint_2024_and_later_journal_version |
| RS032 | [Combination of Transcriptomic, Proteomic, and Metabolomic Analysis Reveals the Ripening Mechanism of Banana Pulp](https://pmc.ncbi.nlm.nih.gov/articles/PMC6843284/) | journal_article_2019 |
| RS034 | [Setting of import tolerance for folpet in bananas and modification of the existing maximum residue level in honey](https://doi.org/10.2903/j.efsa.2026.10168) | EFSA_2026 |
| RS039 | [Cadmium: prioritisation of measures to reduce exposure in the French population using an aggregate exposure approach](https://www.anses.fr/system/files/ERCA-2023-AUTO-0150-RA.pdf) | ANSES_February_2026 |
| RS040 | [INFOGEST static in vitro simulation of gastrointestinal food digestion](https://www.nature.com/articles/s41596-018-0119-1) | journal_protocol_2019 |
| RS041 | [Eawag-Soil in enviPath: a new resource for exploring regulatory pesticide soil biodegradation pathways and half-life data](https://doi.org/10.1039/C6EM00697C) | journal_article_2017 |
| RS042 | [Food safety trends across Europe: insights from the 392-million-entry CompreHensive European Food Safety (CHEFS) database](https://doi.org/10.1016/j.foodcont.2025.111816) | journal_article_2026 |
| RS043 | [Natural toxins in food - WHO](https://www.who.int/news-room/fact-sheets/detail/natural-toxins-in-food) | WHO_web_fact_sheet |
| RS044 | [Natural Toxins in Food - FDA](https://www.fda.gov/food/chemical-contaminants-pesticides/natural-toxins-food) | FDA_web_reference |
| RS045 | [Ethylene compatibility of produce - UC Davis expert discussion](https://postharvest.ucdavis.edu/ask-produce-docs/can-you-help-me-more-detailed-information-about-ethylene-compatibility-produce) | university_web_reference |
| RS046 | [UNECE Code of Good Practice: reducing food loss and ensuring optimum handling of fresh fruit and vegetables along the value chain](https://unece.org/sites/default/files/2023-04/ECE_TRADE_470_E_web.pdf) | UNECE_code_of_practice |
| RS049 | [Chlorate risk assessment - joint EFSA/BfR document](https://www.efsa.europa.eu/sites/default/files/assets/4135ax1.pdf) | June_2015 |
| RS050 | [Risk assessment of glycoalkaloids in feed and food, in particular in potatoes and potato-derived products](https://onlinelibrary.wiley.com/doi/10.2903/j.efsa.2020.6222/full) | EFSA_2020 |
| RS051 | [Evaluation of the health risks related to the presence of cyanogenic glycosides in foods other than raw apricot kernels](https://doi.org/10.2903/j.efsa.2019.5662) | EFSA_2019 |
| RS052 | [Nitrate in vegetables: assessment of risks and benefits - EFSA communication](https://www.efsa.europa.eu/en/news/efsa-balances-consumer-risks-nitrate-vegetables-benefits-balanced-diet-high) | EFSA_2008 |
| RS053 | [Scientific Opinion on acrylamide in food](https://doi.org/10.2903/j.efsa.2015.4104) | EFSA_2015 |
| RS061 | [Supplementation of the Diet by Exogenous Myrosinase via Mustard Seeds to Increase the Bioavailability of Sulforaphane in Healthy Human Subjects after the Consumption of Cooked Broccoli](https://pubmed.ncbi.nlm.nih.gov/29806738/) | journal_article_2018 |
| RS064 | [Vorsicht beim Verzehr von bitteren Zucchini - BfR](https://www.bfr.bund.de/cm/343/vorsicht-beim-verzehr-von-bitteren-zucchini.pdf) | BfR_2015_German |
| RS065 | [Survey of patulin in apple juice and other apple products - FSANZ](https://www.foodstandards.gov.au/publications/patulin) | FSANZ_2023 |
| RS067 | [Five keys to growing safer fruits and vegetables: promoting health by decreasing microbial contamination](https://www.who.int/publications/i/item/9789241504003) | WHO_2012 |
| RS068 | [Phenol-Explorer 3.0: a major update to incorporate effects of food processing on polyphenol content](https://doi.org/10.1093/database/bat070) | journal_article_2013 |
| RS069 | [Salad Safety Risks of Raw Vegetables - Singapore Food Agency](https://www.sfa.gov.sg/food-safety-tips/food-risk-concerns/risk-at-a-glance/salad-safety) | SFA_web_article |
| RS070 | [Standards for the Growing, Harvesting, Packing, and Holding of Sprouts for Human Consumption - FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-industry-standards-growing-harvesting-packing-and-holding-sprouts-human-consumption) | FDA_September_2023 |
| RS071 | [The 2024 European Union report on pesticide residues in food](https://doi.org/10.2903/j.efsa.2026.10054) | EFSA_2026 |
| RS075 | [Risk to human health related to the presence of perfluoroalkyl substances in food](https://doi.org/10.2903/j.efsa.2020.6223) | EFSA_2020 |
| RS076 | [Update of the risk assessment of inorganic arsenic in food](https://doi.org/10.2903/j.efsa.2024.8488) | EFSA_2024 |
| RS077 | [Cadmium in Food and Foodwares - FDA](https://www.fda.gov/food/environmental-contaminants-food/cadmium-food-and-foodwares) | FDA_web_reference_reviewed_2026 |
| RS078 | [Investigation of organic contaminants in field-cultivated vegetables receiving recycled water and biosolids applications](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | journal_article_2025 |
| RS079 | [Pharmacokinetics of the Recalcitrant Drug Lamotrigine: Identification and Distribution of Metabolites in Cucumber Plants](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | journal_article |
| RS080 | [Uptake, Partitioning, and Accumulation of High and Low Rates of Carbamazepine in Hydroponically Grown Lettuce](https://pmc.ncbi.nlm.nih.gov/articles/PMC12297975/) | journal_article_2025 |
| RS081 | [Uptake of carbamazepine by cucumber plants: a case study related to irrigation with reclaimed wastewater](https://pubmed.ncbi.nlm.nih.gov/21071061/) | journal_article_2011 |
| RS082 | [Commercial compost amendments inhibit the bioavailability and plant uptake of PFAS in soil-porewater-lettuce systems](https://www.sciencedirect.com/science/article/pii/S0160412024002010) | journal_article_2024 |
| RS083 | [Crop Contamination and Human Exposure to PFAS around a Fluorochemical Industrial Park in China](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054258/) | journal_article_2024 |
| RS084 | [The effects of PFOA on physiological processes and oxidative damage in edible vegetables](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917592/) | journal_article_2026 |
| RS085 | [Systematic evidence on migrating and extractable food contact chemicals: most chemicals detected in food contact materials are not listed for use](https://doi.org/10.1080/10408398.2022.2067828) | online_2022_print_2023 |
| RS086 | [Overview of intentionally used food contact chemicals and their hazards](https://doi.org/10.1016/j.envint.2020.106225) | online_2020 |
| RS087 | [Evidence for widespread human exposure to food contact chemicals](https://doi.org/10.1038/s41370-024-00718-2) | online_2024_issue_2025 |
| RS088 | [Re-evaluation of the risks to public health related to BPA in foodstuffs](https://doi.org/10.2903/j.efsa.2023.6857) | EFSA_2023 |
| RS089 | [French Total Diet Study 3 results volume 1: acrylamide, aluminium, silver, cadmium, mercury and lead](https://www.anses.fr/system/files/ERCA2019-SA-0010-RA-2.pdf) | ANSES_January_2026 |
| RS090 | [What's in your food? BfR MEAL Study final report](https://www.bfr.bund.de/assets/01_Ver%C3%B6ffentlichungen/Wissenschaftsberichte_englisch/whats-in-your-food-bfr-meal-study-final-report.pdf) | final_report_year_not_confirmed |
| RS091 | [Effectiveness of Commercial and Homemade Washing Agents in Removing Pesticide Residues on and in Apples](https://doi.org/10.1021/acs.jafc.7b03118) | journal_article_2017 |
| RS092 | [Understanding the impact of a non-ionic surfactant alkylphenol ethoxylate on SERS analysis of pesticides on apple surfaces](https://www.sciencedirect.com/science/article/abs/pii/S138614252300639X) | journal_article_2023 |
| RS093 | [Organic diet intervention significantly reduces urinary pesticide levels in U.S. children and adults](https://pubmed.ncbi.nlm.nih.gov/30765100/) | journal_article_2019 |
| RS094 | [Effect of Organic Diet Intervention on Pesticide Exposures in Young Children Living in Low-Income Urban and Agricultural Communities](https://pubmed.ncbi.nlm.nih.gov/25861095/) | journal_article_2015 |
| RS095 | [Effect of a 24-week randomized trial of an organic produce intervention on pyrethroid and organophosphate pesticide exposure among pregnant women](https://pubmed.ncbi.nlm.nih.gov/31324402/) | journal_article_2019 |
| RS096 | [Diet and food type affect urinary pesticide residue excretion profiles in healthy individuals: a randomized controlled dietary intervention trial](https://pubmed.ncbi.nlm.nih.gov/34718382/) | journal_article |
| RS098 | [Simultaneous detection of mycotoxins and pesticides in human urine samples: a 24-h diet intervention comparing conventional and organic diets in Spain](https://pubmed.ncbi.nlm.nih.gov/38599273/) | journal_article_2024 |
| RS099 | [Reclaimed water irrigation in hydroponics: Dose-dependent uptake of PMT substances and implications for lettuce and human health](https://www.sciencedirect.com/science/article/pii/S0269749125015763) | journal_article_2025 |
| RS100 | [PFAS in land-applied biosolids: accumulation in soils, crop uptake, and potential dietary risk](https://pmc.ncbi.nlm.nih.gov/articles/PMC13373352/) | journal_article_2026 |
| RS101 | [Bisphenol A: BfR proposes health based guidance value; current exposure data needed for a full risk assessment](https://zenodo.org/records/8340281) | BfR_018_2023 |

## Acquired persistence and monitoring data: follow-up

DB102 supplies 4,513 historical plant/matrix dissipation half-lives, with source references and incomplete condition flags. DB090's UK annual workbook was recovered: 3,550 samples across 57 food/region strata, with sample-detail totals reconciled against every analytical-summary table. See the [follow-up EDA](../reports/ACQUIRED_DATA_FINDINGS.md). Preserve residue definitions, reporting limits, crop/part and storage conditions; no global half-life or co-occurrence-to-toxicity rule follows. DB103/RS104, the PPDB 2017 data descriptor, remains useful independent research while its supplement is inaccessible.

## Source coverage and open questions

- Read source methods or documentation and inspect a representative data/codebook sample where accessible.
- Retain original identifiers, quantities, conditions, versions and unknowns before harmonising anything.
- Keep related versions and shared upstream datasets linked to avoid counting them as independent observations.
- Store useful research even when data is unavailable or it answers a different project question.
- Reuse completed residue/persistence EDA. Current endpoint work follows the [work plan](../../TODO.md); causal interpretation and quantitative exposure assessment need applicable conditions and study methods.
