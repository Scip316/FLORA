# T01: Crop growth, varieties and end-product outcomes

Supporting research for current crop/application-to-harvest evidence in the product/substance/interaction/food/health chain. Crop growth or quality findings do not establish consumer-health outcomes.

[Research hub](../README.md) | [Current T1 contract](../../specifications/T1_FOOD_ASSESSMENT.md)

**Source collection reviewed:** 30 November 2026. **Repository scope/status reconciled:** 2 December 2026. Discovery access notes describe that review, not a current service check. Acquisition manifests and the [maintained findings](../reports/README.md) establish subsequent local availability and completed analysis.

Collect fruit and vegetable research on cultivation conditions, growth and the harvested product. Banana remains a worked example; broader collection is active. Keep trial designs and datasets even when they do not address human toxicity.

## Streams investigated

- Species, cultivar, genotype and planting material
- Climate, irrigation, soil/substrate and growth stages
- Fertilisation, nutrient availability, cover crops and soil microbiome
- Plant growth, flowering, yield, fruit development, disease and harvest quality

## Research notes

The [CIRAD trial](https://doi.org/10.18167/DVN1/XWSCXO) is a close candidate: its public listing separates climate, management, three crop cycles, cover crops and soil nitrogen into seven tabular files. It reports cyclone-related missing observations. The [Colombian irrigation record](https://data.mendeley.com/datasets/wyhw7zyxmm/1) describes a repeated-plant CSV with sensor and weather variables. Selected CIRAD data were subsequently acquired and analysed in the original-batch EDA. Additional files and the Colombian record remain separate coverage questions.

The [banana NPK/soil-microbiome paper](https://doi.org/10.7717/peerj.21912) lists raw Excel data and sequencing accession PRJNA1152543. Existing Zhang, Bukomeko and Kumar studies remain relevant collection candidates. Retain their methods and datasets without requiring each to answer the same question.

### Additional collection: 30 November 2026

The [Musa leaf chemotype dataset](https://data.mendeley.com/datasets/r9dz44644w/1) adds development/genotype measurements, while the [fruit-quality package](https://data.mendeley.com/datasets/rntnvdyb8s/1) lists pulp/peel instrument data and two Excel outputs. These are different tissues and experiments. Retain sample, cultivar, year and analytical basis before considering comparison. The independent collection also now includes multi-omics ripening research and a six-cultivar NMR paper; their data availability is recorded separately.

### Broader crop references

The [crop properties and coverage topic](t09_crop_specific_properties.md) connects this stream to the broader fruit/vegetable collection. New close candidates include tomato irrigation/fertiliser quality files (DB078) and lettuce nutrient-solution chemistry (DB079), alongside multi-crop reference and phenotype resources. A crop growth/quality finding does not establish consumer-health effects.

## Database and dataset candidates

Source descriptions and file inventories are discovery evidence. See the catalogue for access limitations and whether any actual data has been inspected.

| ID | Source | Format / access route |
|---|---|---|
| DB010 | [MusaBase](https://www.musabase.org/) | Web; documented spreadsheet upload/download workflows |
| DB011 | [MGIS](https://www.crop-diversity.org/mgis/) | Web; documented curator TSV and BrAPI workflows |
| DB012 | [ICAR-NRCB banana NPK ready reckoner](https://nrcb.org.in/Pages/databases) | Acquired XLSX; six cultivar calculator sheets and 90 formula cells, not observed applications |
| DB018 | [Musa climate/disease trial synthesis](https://github.com/AgrDataSci/Data_Synthesis_Musa_Trials_BLSD) | GitHub data, scripts and outputs |
| DB021 | [CIRAD three-cycle banana nitrogen/growth trial](https://dataverse.cirad.fr/dataset.xhtml?persistentId=doi:10.18167/DVN1/XWSCXO) | Seven public tabular files; original XLSX and archival TAB |
| DB022 | [Colombia banana irrigation dataset](https://data.mendeley.com/datasets/wyhw7zyxmm/1) | banana_irrigation_dataset_v1.csv; README_dataset.txt |
| DB023 | [Banana NPK soil-microbiome trial raw supplement](https://doi.org/10.7717/peerj.21912) | Raw XLSX supplement; SRA PRJNA1152543 |
| DB024 | [NASA POWER agricultural weather](https://power.larc.nasa.gov/docs/services/api/temporal/daily/) | CSV, JSON, NetCDF, ICASA |
| DB025 | [ISRIC SoilGrids](https://isric.org/explore/soilgrids) | Raster/VRT; WebDAV/WCS alternatives |
| DB051 | [Musa fruit quality metabolite profiling](https://data.mendeley.com/datasets/rntnvdyb8s/1) | XLSX and instrument .d files |
| DB052 | [Musa juvenile/pre-flowering chemotype metabolomics](https://data.mendeley.com/datasets/r9dz44644w/1) | Repository package; XLSX described by companion data paper |
| DB067 | [FAO/INFOODS West African food composition table](https://www.fao.org/infoods/infoods/tables-and-databases/faoinfoods-databases/en/) | XLSX and PDF guide |
| DB074 | [UC Davis Produce Facts sheets](https://postharvest.ucdavis.edu/produce-facts-sheets) | HTML/PDF reference sheets |
| DB075 | [UK FSA leafy-vegetable nitrate surveillance](https://www.food.gov.uk/research/chemical-hazards-in-food-and-feed/nitrate-monitoring-in-spinach-and-lettuce-surveillance-programme) | Report/data route pending |
| DB077 | [FAO crop water needs reference tables](https://www.fao.org/4/s2022e/s2022e07.htm) | HTML tables/manual |
| DB078 | [Tomato irrigation and reduced-N/organic-fertiliser trial](https://datadryad.org/dataset/doi:10.5061/dryad.wm37pvn33) | Four XLSX files and README |
| DB079 | [Lettuce hydroponic nutrient-ratio dosing experiment](https://zenodo.org/records/17794636) | XLSX with five sheets |
| DB080 | [Genome Database for Rosaceae (GDR)](https://www.rosaceae.org/data/download) | Search/download tables, sequences and BIMS routes |
| DB081 | [Sol Genomics Network phenotype resources](https://www.solgenomics.net/help/phenotype_search_help) | Web search; export format pending |
| DB092 | [Recycled-water/biosolids field-vegetable contaminant study](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | Article tables; underlying file access unresolved |
| DB094 | [Hydroponic lettuce carbamazepine experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12297975/) | Article HTML/PDF tables; raw data on request |

## Independent research collection

These papers, reports, references and discovery indexes are retained for their relevance; they do not need to support a current claim or link to a dataset. Review depth and limitations are in literature.csv.

| ID | Research source | Type / version |
|---|---|---|
| RS001 | [Organic fertilizer application and Mg fertilizer promote banana yield and quality in an Udic Ferralsol](https://pmc.ncbi.nlm.nih.gov/articles/PMC7080258/) | journal_article_2020 |
| RS002 | [Evaluating combined effects of pesticide and crop nutrition on weevil damage in East African Highland Bananas](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0282493) | journal_article_2023 |
| RS003 | [Effect of nitrogen and potassium fertigation on growth yield quality and nutrient use efficiency of banana](https://journal.iahs.org.in/index.php/ijh/article/view/2286) | journal_article_2020 |
| RS013 | [Simulation of soil mineral nitrogen dynamics in banana cover-cropping systems on andosol with BANANA-N](https://doi.org/10.1016/j.eja.2025.127670) | journal_article_2025 |
| RS014 | [Effects of chemical fertilizer application on soil properties banana yields and soil microbiomes](https://doi.org/10.7717/peerj.21912) | journal_article_2026 |
| RS023 | [MusaLit literature collection](https://www.musalit.org/index.php) | archived_index |
| RS024 | [Europe PMC programmatic literature access](https://dev.europepmc.org/RestfulWebService) | API_documentation |
| RS028 | [Rank-based synthesis of Musa trials and climatic factors in black leaf streak disease](https://doi.org/10.1002/agj2.21436) | journal_article |
| RS029 | [Datasets from harmonised metabolic phenotyping of root, tuber and banana crop](https://pmc.ncbi.nlm.nih.gov/articles/PMC8943254/) | journal_article_2022 |
| RS030 | [Metabolite database for root, tuber, and banana crops to facilitate modern breeding in understudied crops](https://doi.org/10.1111/tpj.14649) | journal_article_2020 |
| RS031 | [Metabolite profiling characterises chemotypes of Musa diploids and triploids at juvenile and pre-flowering growth stages](https://doi.org/10.1038/s41598-019-41037-z) | journal_article_2019 |
| RS032 | [Combination of Transcriptomic, Proteomic, and Metabolomic Analysis Reveals the Ripening Mechanism of Banana Pulp](https://pmc.ncbi.nlm.nih.gov/articles/PMC6843284/) | journal_article_2019 |
| RS033 | [Ripening-stage variations in small metabolites across six banana cultivars: A metabolomic perspective](https://doi.org/10.1016/j.foodchem.2025.143658) | journal_article_2025 |
| RS046 | [UNECE Code of Good Practice: reducing food loss and ensuring optimum handling of fresh fruit and vegetables along the value chain](https://unece.org/sites/default/files/2023-04/ECE_TRADE_470_E_web.pdf) | UNECE_code_of_practice |
| RS047 | [Apple Scab - UC IPM crop management guideline](https://ipm.ucanr.edu/agriculture/apple/apple-scab/) | UC_IPM_table_updated_2015 |
| RS052 | [Nitrate in vegetables: assessment of risks and benefits - EFSA communication](https://www.efsa.europa.eu/en/news/efsa-balances-consumer-risks-nitrate-vegetables-benefits-balanced-diet-high) | EFSA_2008 |
| RS066 | [Irrigation water management: crop water needs - FAO](https://www.fao.org/4/s2022e/s2022e07.htm) | historical_FAO_manual |
| RS067 | [Five keys to growing safer fruits and vegetables: promoting health by decreasing microbial contamination](https://www.who.int/publications/i/item/9789241504003) | WHO_2012 |
| RS070 | [Standards for the Growing, Harvesting, Packing, and Holding of Sprouts for Human Consumption - FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-industry-standards-growing-harvesting-packing-and-holding-sprouts-human-consumption) | FDA_September_2023 |
| RS078 | [Investigation of organic contaminants in field-cultivated vegetables receiving recycled water and biosolids applications](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | journal_article_2025 |
| RS080 | [Uptake, Partitioning, and Accumulation of High and Low Rates of Carbamazepine in Hydroponically Grown Lettuce](https://pmc.ncbi.nlm.nih.gov/articles/PMC12297975/) | journal_article_2025 |
| RS084 | [The effects of PFOA on physiological processes and oxidative damage in edible vegetables](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917592/) | journal_article_2026 |

## Source coverage and open questions

- Read source methods or documentation and inspect a representative data/codebook sample where accessible.
- Retain original identifiers, quantities, conditions, versions and unknowns before harmonising anything.
- Keep related versions and shared upstream datasets linked to avoid counting them as independent observations.
- Store useful research even when data is unavailable or it answers a different project question.
- Reuse completed source-specific EDA. Current work follows the Product A/B ingredient, interaction and crop/human-health workflow; see the [work plan](../../TODO.md). Retain conditions, dose and evidence status before interpreting effects.
