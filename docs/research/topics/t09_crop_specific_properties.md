# T09: Fruit and vegetable properties, interactions and coverage

Use crop, cultivar, edible part and food properties to investigate uptake, transformations and cross-product/food interactions. Manufacturer labels identify product composition; traceable examples/videos may seed provisional crop-use baselines. Study the conditions and extent of human harm rather than transferring a compatibility or toxicity claim to every fruit/vegetable. See [current T1 research/source policy](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy).

[Research hub](../README.md) | [Crop coverage map](<../../../research notes/catalogues/crop_coverage.csv>) | [Database catalogue](<../../../research notes/catalogues/database_catalog.csv>) | [Independent research](<../../../research notes/catalogues/literature.csv>)

**Reviewed:** 30 November 2026. **Phase:** research and findings. Acquired-batch EDA is complete; validated crop profiles and assessment consolidation remain pending.

FLORA aims to cover most fruits and vegetables. Banana is one worked example. Research collection now actively includes other produce; it does not wait for a completed banana assessment. This page connects the existing eight topics with crop-specific questions and a coverage inventory.

The [whole-fruit lifecycle review](../notes/FRUIT_LIFECYCLE_RESEARCH.md) adds stage-specific banana, apple, strawberry, pear, orange and leafy-vegetable examples. Crop membership in the map is not a complete treatment history or validated safety assessment.

## What the crop map means

The CSV contains **86 produce entries**: individual crops, some cultivar/commodity groups and explicitly labelled broader categories. It is a research navigation map, not 86 validated chemical profiles. Mushrooms appear as a culinary produce category and remain biologically distinct from plants. Bushberries and culinary herbs require species-level expansion.

- **76 entries** have a listing in the UC Davis fruit/vegetable reference indexes. Listing confirms a discovery route; most individual fact sheets have not been read.
- Other entries have targeted agency/study leads or are explicit expansion targets. **Five entries currently have no targeted review**: beetroot, kale, Swiss chard, yam and rhubarb.
- `data_candidate_ids` and `research_candidate_ids` identify resources to inspect. They do not certify that each source contains quantified observations for that crop.
- `review_depth`, `plant_part_focus` and `next_gap` prevent a generic database lead being confused with a checked experiment.

Examples already investigated beyond an index include apple management/patulin, tomato irrigation and fertilisation, lettuce nutrient chemistry, spinach nitrate/oxalate, broccoli enzymatic processing, grapefruit medicine interactions, starfruit susceptibility, and regional cassava/bamboo/taro guidance. Read the source-level review limits before using these examples.

## Streams investigated

- Crop, cultivar, growing site, developmental stage and edible-part identity.
- Nutrient and phytochemical composition, including variation and analytical method.
- Agricultural inputs, product formulation, sequences, residues and crop injury.
- Storage atmospheres, temperature, humidity, maturity and handling.
- Cutting, washing, cooking, fermentation and other transformations.
- Digestion, metabolic enzymes, transporters, microbial pathways and exposure biomarkers.
- Allergens, susceptible populations, medicines and other modifiers of response.
- Regional crops, local guidance and differences between food forms.

## Research notes

The [focused chemical-food-health notes](../notes/chemical_food_health.md) collect the latest pathway findings, human-risk research and data limitations. The [study-note CSV](<../../../research notes/notes/chemical_food_notes.csv>) separates source observations, health relevance and gaps.

### Different questions need different interaction records

"Cannot mix" is a research question requiring named participants and conditions. An outcome can concern precipitation, crop injury, food quality, absorption, an allergic response or a toxic effect. These should not share one unexplained compatible/incompatible label. Interactions can increase, reduce or leave an endpoint unchanged.

| Stream | Example and source | What to retain |
|---|---|---|
| Product application and crop response | The historical [UC IPM apple guideline](https://ipm.ucanr.edu/agriculture/apple/apple-scab/) includes captan/oil and sulfur/oil sequence cautions (RS047). | Product/formulation, crop, weather, timing and label version. This is crop-management evidence; current market labels still need checking. |
| Solution chemistry | The [Pacific Northwest copper handbook](https://pnwhandbooks.org/node/25411/print) describes acidification increasing available copper ions and possible phytotoxicity (RS048). | Copper form, pH, concentration and crop sensitivity. Dietary effects require separate exposure evidence. |
| Storage atmosphere | [UC Davis's ethylene discussion](https://postharvest.ucdavis.edu/ask-produce-docs/can-you-help-me-more-detailed-information-about-ethylene-compatibility-produce) and the [UNECE handling code](https://unece.org/sites/default/files/2023-04/ECE_TRADE_470_E_web.pdf) provide cross-commodity leads (RS045-RS046). | Gas concentration, exposure time, temperature, crop/cultivar and quality endpoint. A quality response does not establish human toxicity. |
| Sanitation and transformation products | The [EFSA/BfR chlorate document](https://www.efsa.europa.eu/sites/default/files/assets/4135ax1.pdf) identifies processing-water and equipment-treatment pathways (RS049). | Sanitiser chemistry, water quality, processing conditions, residues and microbiological outcomes. |
| Heating and food constituents | [FDA acrylamide material](https://www.fda.gov/food/process-contaminants-food/acrylamide) connects high-temperature cooking with reactions involving sugars and asparagine (DB076; RS053). | Crop/product, storage, temperature/time, precursor levels and measured product. Animal hazard findings and human dietary outcomes remain distinct. |
| Food enzymes and bioavailability | A [human broccoli/mustard crossover study](https://pubmed.ncbi.nlm.nih.gov/29806738/) measured a urinary sulforaphane metabolite (RS061); RS062 is a different extract-based study. | Whole food versus extract, active enzyme, preparation, dose, timing and biomarker. Neither experiment alone establishes disease prevention. |
| Food matrix and minerals | The [spinach/milk study](https://pubmed.ncbi.nlm.nih.gov/12810415/) investigates soluble oxalate bioavailability (RS063). | Soluble/insoluble forms, calcium, meal matrix and excretion/absorption endpoint. Do not generalise to every vegetable or meal. |
| Food and medicines | [FDA's grapefruit article](https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix) distinguishes enzyme and transporter effects; [Medsafe](https://www.medsafe.govt.nz/profs/PUArticles/September2024/Medicines-and-food-interacting-combinations.html) adds other food/medicine combinations (RS054-RS056). | Exact medicine, preparation, intake pattern and mechanism. No blanket citrus or leafy-vegetable prohibition follows. |
| Susceptibility and clearance | [National Kidney Foundation starfruit guidance](https://www.kidney.org/kidney-topics/why-you-should-avoid-eating-starfruit) identifies a kidney-disease context (RS057). | Individual condition, constituent identity and clearance; do not infer a universal dose threshold. |
| Protein cross-reactivity | [ACAAI](https://acaai.org/allergies/allergic-conditions/food/pollen-food-allergy-syndrome/) and a [clinical consensus report](https://doi.org/10.1016/j.jaip.2024.09.037) describe pollen-food allergy research (RS058-RS059). | Sensitisation, food protein, raw/cooked form and actual response. Cross-reactivity is different from two foods chemically reacting. |

### Natural composition, plant parts and preparation

[WHO's natural-toxin overview](https://www.who.int/news-room/fact-sheets/detail/natural-toxins-in-food) and [FDA's overview](https://www.fda.gov/food/chemical-contaminants-pesticides/natural-toxins-food) provide discovery routes (RS043-RS044). Keep exact species and constituents rather than applying a family-wide chemical profile. The [EFSA glycoalkaloid opinion](https://doi.org/10.2903/j.efsa.2020.6222) and [cyanogenic-glycoside opinion](https://doi.org/10.2903/j.efsa.2019.5662) are more focused research collections (RS050-RS051).

Examples requiring different tissue/preparation records include potato storage organs versus sprouts; apricot flesh versus kernels; cassava root; and bamboo shoots. [Singapore Food Agency's salad article](https://www.sfa.gov.sg/food-safety-tips/food-risk-concerns/risk-at-a-glance/salad-safety) adds regional leads, including taro crystal-form oxalates (RS069). A soluble-oxalate absorption study cannot substitute for a study of needle-like crystals and local irritation.

The [BfR zucchini statement](https://www.bfr.bund.de/cm/343/vorsicht-beim-verzehr-von-bitteren-zucchini.pdf) is retained for cucurbitacin research (RS064). Edible/ornamental identity, bitterness and cultivation history need checking. Proximity or co-storage alone does not establish a toxic reaction between two fruits.

The [FSANZ apple-product survey](https://www.foodstandards.gov.au/publications/patulin) adds mould-derived contamination (DB085; RS065). Retain its conclusion of low estimated exposure for the surveyed products alongside occurrence information. Crop damage or the presence of a chemical name alone is insufficient for a health conclusion.

### Growth and farming inputs across crops

The [tomato Dryad record](https://datadryad.org/dataset/doi:10.5061/dryad.wm37pvn33) describes four spreadsheets covering quality, irrigation, photosynthesis and organ weights (DB078). Its README gives treatment/measurement context. The [lettuce dosing experiment](https://zenodo.org/records/17794636) lists a small workbook containing nutrient chemistry and crop measurements (DB079). Both remain file-inspection candidates; neither establishes consumer-health effects.

[FAO water-needs tables](https://www.fao.org/4/s2022e/s2022e07.htm) add indicative multi-crop agronomic parameters (DB077; RS066). [WHO's growing-safer-produce manual](https://www.who.int/publications/i/item/9789241504003) and [FDA sprout guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-industry-standards-growing-harvesting-packing-and-holding-sprouts-human-consumption) add hygiene, water and growing-environment research (RS067; RS070). Chemical and microbial endpoints should stay separate.

### How to use broad databases

Existing candidates FoodData Central (DB013), FooDB (DB014), USDA PDP (DB008), EFSA monitoring (DB009), CHEFS (DB065), and the general toxicity/exposure collections already extend beyond bananas. Verify crop/food codes and observations before treating them as crop coverage.

New complementary sources include national composition tables (DB067, DB069, DB070), phytate/flavonoid resources (DB066, DB068), phytochemical/metabolite resources (DB071-DB072), WHO monitoring/evaluations (DB073, DB082-DB083), and Codex commodity standards (DB084). GDR/SGN (DB080-DB081) supply phenotype/genetic discovery routes. Their measurements and inferential roles differ; none supplies a universal produce-by-product toxicity matrix.

### Keeping articles and blogs useful

Research collection includes agency reports, medical-centre articles, expert blogs, extension notes and papers independently of dataset availability. Mayo Clinic (RS055), National Kidney Foundation (RS057), clinical societies (RS058-RS059) and Cleveland Clinic's blog (RS060) are retained with their source types and review depth.

An institutional name does not replace appraisal. The Cleveland Clinic article contains a broad crop grouping that needs independent taxonomic verification. Retain its commentary as a lead and verify botanical identities separately. Preserve publication/version, authorship where available, original citations, commercial interests and uncertain or conflicting statements when reviewing any article.

## Database and dataset candidates

Source descriptions and file inventories are discovery evidence. See the catalogue for access limitations and whether actual data has been inspected.

| ID | Source | Format / access route |
|---|---|---|
| DB066 | [FAO/INFOODS PhyFoodComp phytate database](https://www.fao.org/infoods/infoods/tables-and-databases/faoinfoods-databases/en/) | XLSX and PDF guide |
| DB067 | [FAO/INFOODS West African food composition table](https://www.fao.org/infoods/infoods/tables-and-databases/faoinfoods-databases/en/) | XLSX and PDF guide |
| DB068 | [USDA flavonoid content selected foods release 3.3](https://catalog.data.gov/dataset/usda-database-for-the-flavonoid-content-of-selected-foods-release-3-3-march-2018) | ACCDB and PDF |
| DB069 | [ANSES Ciqual 2025](https://ciqual.anses.fr/cms/en/2025-anses-ciqual-table) | XLSX/XML reported; official user guide PDF |
| DB070 | [UK CoFID 2021](https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid) | XLSX and PDF guide |
| DB071 | [PhytoHub dietary phytochemicals and metabolites](https://phytohub.eu/about) | Web compound table; bulk export unverified |
| DB072 | [Phenol-Explorer](https://academic.oup.com/database/article/doi/10.1093/database/bap024/401207) | Web database described; current bulk endpoint unverified |
| DB073 | [WHO GEMS/Food contaminants database](https://www.who.int/teams/nutrition-and-food-safety/databases/global-environment-monitoring-system-food-contamination/) | Web search/submission; export scope not established |
| DB074 | [UC Davis Produce Facts sheets](https://postharvest.ucdavis.edu/produce-facts-sheets) | HTML/PDF reference sheets |
| DB075 | [UK FSA leafy-vegetable nitrate surveillance](https://www.food.gov.uk/research/chemical-hazards-in-food-and-feed/nitrate-monitoring-in-spinach-and-lettuce-surveillance-programme) | Report/data route pending |
| DB076 | [FDA acrylamide analytical survey results](https://www.fda.gov/food/process-contaminants-food/survey-data-acrylamide-food) | HTML tables; export format pending |
| DB077 | [FAO crop water needs reference tables](https://www.fao.org/4/s2022e/s2022e07.htm) | HTML tables/manual |
| DB078 | [Tomato irrigation and reduced-N/organic-fertiliser trial](https://datadryad.org/dataset/doi:10.5061/dryad.wm37pvn33) | Four XLSX files and README |
| DB079 | [Lettuce hydroponic nutrient-ratio dosing experiment](https://zenodo.org/records/17794636) | XLSX with five sheets |
| DB080 | [Genome Database for Rosaceae (GDR)](https://www.rosaceae.org/data/download) | Search/download tables, sequences and BIMS routes |
| DB081 | [Sol Genomics Network phenotype resources](https://www.solgenomics.net/help/phenotype_search_help) | Web search; export format pending |
| DB082 | [WHO JECFA evaluations database](https://apps.who.int/food-additives-contaminants-jecfa-database/Home/) | Searchable web records and referenced evaluations |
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
| DB096 | [BfR MEAL prepared-food occurrence workbooks](https://www.bfr.bund.de/forschung/forschungsfelder/forschung-zu-expositionsschaetzung/meal-studie/) | XLSX and final report PDF |
| DB097 | [FDA regulatory pesticide monitoring analytical data](https://www.fda.gov/food/pesticides/pesticide-residue-monitoring-report-and-data-fy-2024) | ZIP containing TXT files and PDF manual |
| DB098 | [CFIA fresh-fruit/vegetable pesticide targeted survey](https://open.canada.ca/data/en/dataset/33cebf9e-c10c-437e-bea4-8080ec1a89c5) | CSV and PDF |
| DB099 | [California DPR annual pesticide residue data](https://www.cdpr.ca.gov/report/2023-california-pesticide-residue-monitoring-program-report/) | XLSX and PDF |
| DB100 | [Industrial-park crop PFAS occurrence and exposure supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054258/) | Article tables and ZIP supplement |

## Independent research collection

Research is retained independently of a current claim or a downloadable dataset. Article review depth and limitations are recorded in literature.csv.

| ID | Research source | Type / version |
|---|---|---|
| RS043 | [Natural toxins in food - WHO](https://www.who.int/news-room/fact-sheets/detail/natural-toxins-in-food) | WHO_web_fact_sheet |
| RS044 | [Natural Toxins in Food - FDA](https://www.fda.gov/food/chemical-contaminants-pesticides/natural-toxins-food) | FDA_web_reference |
| RS045 | [Ethylene compatibility of produce - UC Davis expert discussion](https://postharvest.ucdavis.edu/ask-produce-docs/can-you-help-me-more-detailed-information-about-ethylene-compatibility-produce) | university_web_reference |
| RS046 | [UNECE Code of Good Practice: reducing food loss and ensuring optimum handling of fresh fruit and vegetables along the value chain](https://unece.org/sites/default/files/2023-04/ECE_TRADE_470_E_web.pdf) | UNECE_code_of_practice |
| RS047 | [Apple Scab - UC IPM crop management guideline](https://ipm.ucanr.edu/agriculture/apple/apple-scab/) | UC_IPM_table_updated_2015 |
| RS048 | [Copper-based Bactericides and Fungicides - Pacific Northwest handbook](https://pnwhandbooks.org/node/25411/print) | March_2023_revision |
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
| RS066 | [Irrigation water management: crop water needs - FAO](https://www.fao.org/4/s2022e/s2022e07.htm) | historical_FAO_manual |
| RS067 | [Five keys to growing safer fruits and vegetables: promoting health by decreasing microbial contamination](https://www.who.int/publications/i/item/9789241504003) | WHO_2012 |
| RS068 | [Phenol-Explorer 3.0: a major update to incorporate effects of food processing on polyphenol content](https://doi.org/10.1093/database/bat070) | journal_article_2013 |
| RS069 | [Salad Safety Risks of Raw Vegetables - Singapore Food Agency](https://www.sfa.gov.sg/food-safety-tips/food-risk-concerns/risk-at-a-glance/salad-safety) | SFA_web_article |
| RS070 | [Standards for the Growing, Harvesting, Packing, and Holding of Sprouts for Human Consumption - FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-industry-standards-growing-harvesting-packing-and-holding-sprouts-human-consumption) | FDA_September_2023 |
| RS071 | [The 2024 European Union report on pesticide residues in food](https://doi.org/10.2903/j.efsa.2026.10054) | EFSA_2026 |
| RS078 | [Investigation of organic contaminants in field-cultivated vegetables receiving recycled water and biosolids applications](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | journal_article_2025 |
| RS079 | [Pharmacokinetics of the Recalcitrant Drug Lamotrigine: Identification and Distribution of Metabolites in Cucumber Plants](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | journal_article |
| RS080 | [Uptake, Partitioning, and Accumulation of High and Low Rates of Carbamazepine in Hydroponically Grown Lettuce](https://pmc.ncbi.nlm.nih.gov/articles/PMC12297975/) | journal_article_2025 |
| RS081 | [Uptake of carbamazepine by cucumber plants: a case study related to irrigation with reclaimed wastewater](https://pubmed.ncbi.nlm.nih.gov/21071061/) | journal_article_2011 |
| RS082 | [Commercial compost amendments inhibit the bioavailability and plant uptake of PFAS in soil-porewater-lettuce systems](https://www.sciencedirect.com/science/article/pii/S0160412024002010) | journal_article_2024 |
| RS083 | [Crop Contamination and Human Exposure to PFAS around a Fluorochemical Industrial Park in China](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054258/) | journal_article_2024 |
| RS084 | [The effects of PFOA on physiological processes and oxidative damage in edible vegetables](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917592/) | journal_article_2026 |
| RS091 | [Effectiveness of Commercial and Homemade Washing Agents in Removing Pesticide Residues on and in Apples](https://doi.org/10.1021/acs.jafc.7b03118) | journal_article_2017 |
| RS092 | [Understanding the impact of a non-ionic surfactant alkylphenol ethoxylate on SERS analysis of pesticides on apple surfaces](https://www.sciencedirect.com/science/article/abs/pii/S138614252300639X) | journal_article_2023 |
| RS099 | [Reclaimed water irrigation in hydroponics: Dose-dependent uptake of PMT substances and implications for lettuce and human health](https://www.sciencedirect.com/science/article/pii/S0269749125015763) | journal_article_2025 |

## Collection next steps

- Inspect representative composition, tomato and lettuce files with their codebooks before bulk acquisition.
- Expand regional species and split grouped herb/berry records; resolve botanical names, cultivar and edible part.
- For each selected crop, search multiple streams: growth/input trials, actual product labels, residue/metabolite studies, processing, human/animal/cell work and practical sources.
- Look specifically for measured no-effect, conflicting and harmful/beneficial combined effects under stated conditions.
- Capture exposure and endpoint context before interpreting compatibility or health significance.
- Resolve restricted/dead sources through official archives or alternative primary routes; keep inaccessible leads visibly provisional.
- Consolidate overlapping sources and select datasets before our own EDA. No cross-crop safety score or compatibility engine is implemented.
