# T08: Environment, cultivation systems and later crop planning

Supporting research for current growing-condition and crop evidence. Preserve soil/water entry, cultivation stage and carry-over context. T2 planning remains deferred; T1 links products, substances, interactions, growing food and human health.

[Research hub](../README.md) | [Current T1 contract](../../specifications/T1_FOOD_ASSESSMENT.md)

**Source collection reviewed:** 30 November 2026. **Repository scope/status reconciled:** 2 December 2026. Discovery access notes describe that review, not a current service check. Acquisition manifests and the [maintained findings](../reports/README.md) establish subsequent local availability and completed analysis.

Keep the wider project in view: soil and water, cultivation methods, hydroponic sequencing, resource reuse, agronomic feasibility and later T2 planning. No optimiser is selected during this phase.

## Streams investigated

- Soil/water chemistry, climate, geography and environmental contamination
- Soil cultivation, hydroponics, sanitation and nutrient-solution management
- Crop sequencing, disease, nutrient stocks and resource reuse
- Yield, costs, agricultural statistics and sustainability indicators

## Research notes

[NASA POWER](https://power.larc.nasa.gov/docs/services/api/temporal/daily/) documents agricultural CSV/JSON weather access. [SoilGrids](https://isric.org/explore/soilgrids) supplies predicted soil layers; the recorded 30 November source review noted a REST-service pause and alternative access routes; this is not a live service-status check. Preserve gridded/predicted status instead of labelling these farm measurements.

FAOSTAT supplies aggregated crop/input context, ECOTOX supplies species-specific environmental effect data, and existing Musa trial and NRCB references add crop-focused material. None should be silently substituted for a measured site profile. Costs, inventory reuse and method-specific planning remain later questions to investigate, not prerequisites for retaining useful research now.

### Additional collection: 30 November 2026

[enviPath package documentation](https://wiki.envipath.com/doku.php?id=packages) identifies soil-pesticide transformation pathways and condition-linked half-lives, plus related sludge/PFAS packages. The later recorded access attempt encountered sign-in/CAPTCHA; no enviPath dataset was acquired. [LUCAS heavy-metal data](https://esdac.jrc.ec.europa.eu/content/lucas-heavy-metals) adds regional soil chemistry with registration, withheld coordinates and classed pH/organic-carbon values. EMPODAT provides further environmental occurrence leads; its downloadable submission templates are not populated monitoring results.

## Database and dataset candidates

Source descriptions and file inventories are discovery evidence. See the catalogue for access limitations and whether any actual data has been inspected.

| ID | Source | Format / access route |
|---|---|---|
| DB012 | [ICAR-NRCB banana NPK ready reckoner](https://nrcb.org.in/Pages/databases) | Acquired XLSX; six cultivar calculator sheets and 90 formula cells, not observed applications |
| DB015 | [JRC ESDAC LUCAS pesticide residues](https://esdac.jrc.ec.europa.eu/content/pesticides-residues-european-agricultural-soils) | Download request; regional dataset/maps |
| DB018 | [Musa climate/disease trial synthesis](https://github.com/AgrDataSci/Data_Synthesis_Musa_Trials_BLSD) | GitHub data, scripts and outputs |
| DB021 | [CIRAD three-cycle banana nitrogen/growth trial](https://dataverse.cirad.fr/dataset.xhtml?persistentId=doi:10.18167/DVN1/XWSCXO) | Seven public tabular files; original XLSX and archival TAB |
| DB022 | [Colombia banana irrigation dataset](https://data.mendeley.com/datasets/wyhw7zyxmm/1) | banana_irrigation_dataset_v1.csv; README_dataset.txt |
| DB023 | [Banana NPK soil-microbiome trial raw supplement](https://doi.org/10.7717/peerj.21912) | Raw XLSX supplement; SRA PRJNA1152543 |
| DB024 | [NASA POWER agricultural weather](https://power.larc.nasa.gov/docs/services/api/temporal/daily/) | CSV, JSON, NetCDF, ICASA |
| DB025 | [ISRIC SoilGrids](https://isric.org/explore/soilgrids) | Raster/VRT; WebDAV/WCS alternatives |
| DB042 | [Washington fertiliser product and metals databases](https://agr.wa.gov/departments/pesticides-and-fertilizers/fertilizers/fertilizer-database) | Search/print/download records and labels; report tables |
| DB045 | [EPA ECOTOX](https://www.epa.gov/comptox-tools/ecotoxicology-ecotox-knowledgebase-resource-hub) | Excel, delimited files, CSV summaries and bulk ASCII |
| DB049 | [FAOSTAT crop and input statistics](https://faostat.fao.org/faostat/) | Web and bulk download routes |
| DB058 | [FDA PFAS food analytical results](https://www.fda.gov/food/environmental-contaminants-food/analytical-results-testing-food-pfas-environmental-contamination) | XLSX and PDF by collection |
| DB061 | [NORMAN EMPODAT chemical occurrence](https://www.norman-network.com/nds/empodat/) | Web search; Excel submission templates; export/API scope pending |
| DB063 | [enviPath curated environmental biotransformation packages](https://wiki.envipath.com/doku.php?id=packages) | Web packages; bulk/API export not established in this pass |
| DB064 | [JRC LUCAS heavy-metal measurements](https://esdac.jrc.ec.europa.eu/content/lucas-heavy-metals) | Data sheets and RTF metadata; exact workbook format pending |
| DB065 | [CHEFS European food safety monitoring integration](https://github.com/WFSRDataScience/CHEFS) | Python/SQL import pipeline; upstream archives; PostgreSQL |
| DB074 | [UC Davis Produce Facts sheets](https://postharvest.ucdavis.edu/produce-facts-sheets) | HTML/PDF reference sheets |
| DB077 | [FAO crop water needs reference tables](https://www.fao.org/4/s2022e/s2022e07.htm) | HTML tables/manual |
| DB078 | [Tomato irrigation and reduced-N/organic-fertiliser trial](https://datadryad.org/dataset/doi:10.5061/dryad.wm37pvn33) | Four XLSX files and README |
| DB079 | [Lettuce hydroponic nutrient-ratio dosing experiment](https://zenodo.org/records/17794636) | XLSX with five sheets |
| DB092 | [Recycled-water/biosolids field-vegetable contaminant study](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | Article tables; underlying file access unresolved |
| DB093 | [Lamotrigine cucumber metabolism study and supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | Article and PDF supplement |
| DB094 | [Hydroponic lettuce carbamazepine experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12297975/) | Article HTML/PDF tables; raw data on request |
| DB095 | [Minnesota biosolids PFAS field data](https://pmc.ncbi.nlm.nih.gov/articles/PMC13373352/) | Listed MPCA XLSX; article tables |
| DB100 | [Industrial-park crop PFAS occurrence and exposure supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054258/) | Article tables and ZIP supplement |

## Independent research collection

These papers, reports, references and discovery indexes are retained for their relevance; they do not need to support a current claim or link to a dataset. Review depth and limitations are in literature.csv.

| ID | Research source | Type / version |
|---|---|---|
| RS013 | [Simulation of soil mineral nitrogen dynamics in banana cover-cropping systems on andosol with BANANA-N](https://doi.org/10.1016/j.eja.2025.127670) | journal_article_2025 |
| RS014 | [Effects of chemical fertilizer application on soil properties banana yields and soil microbiomes](https://doi.org/10.7717/peerj.21912) | journal_article_2026 |
| RS021 | [Greenhouse Best Management Practices - fertilizer compatibility](https://www.umass.edu/agriculture-food-environment/book/export/html/9854) | university_guidance |
| RS022 | [PHREEQC Version 3](https://www.usgs.gov/software/phreeqc-version-3) | USGS_reference |
| RS023 | [MusaLit literature collection](https://www.musalit.org/index.php) | archived_index |
| RS024 | [Europe PMC programmatic literature access](https://dev.europepmc.org/RestfulWebService) | API_documentation |
| RS028 | [Rank-based synthesis of Musa trials and climatic factors in black leaf streak disease](https://doi.org/10.1002/agj2.21436) | journal_article |
| RS039 | [Cadmium: prioritisation of measures to reduce exposure in the French population using an aggregate exposure approach](https://www.anses.fr/system/files/ERCA-2023-AUTO-0150-RA.pdf) | ANSES_February_2026 |
| RS041 | [Eawag-Soil in enviPath: a new resource for exploring regulatory pesticide soil biodegradation pathways and half-life data](https://doi.org/10.1039/C6EM00697C) | journal_article_2017 |
| RS042 | [Food safety trends across Europe: insights from the 392-million-entry CompreHensive European Food Safety (CHEFS) database](https://doi.org/10.1016/j.foodcont.2025.111816) | journal_article_2026 |
| RS045 | [Ethylene compatibility of produce - UC Davis expert discussion](https://postharvest.ucdavis.edu/ask-produce-docs/can-you-help-me-more-detailed-information-about-ethylene-compatibility-produce) | university_web_reference |
| RS046 | [UNECE Code of Good Practice: reducing food loss and ensuring optimum handling of fresh fruit and vegetables along the value chain](https://unece.org/sites/default/files/2023-04/ECE_TRADE_470_E_web.pdf) | UNECE_code_of_practice |
| RS047 | [Apple Scab - UC IPM crop management guideline](https://ipm.ucanr.edu/agriculture/apple/apple-scab/) | UC_IPM_table_updated_2015 |
| RS048 | [Copper-based Bactericides and Fungicides - Pacific Northwest handbook](https://pnwhandbooks.org/node/25411/print) | March_2023_revision |
| RS066 | [Irrigation water management: crop water needs - FAO](https://www.fao.org/4/s2022e/s2022e07.htm) | historical_FAO_manual |
| RS067 | [Five keys to growing safer fruits and vegetables: promoting health by decreasing microbial contamination](https://www.who.int/publications/i/item/9789241504003) | WHO_2012 |
| RS070 | [Standards for the Growing, Harvesting, Packing, and Holding of Sprouts for Human Consumption - FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-industry-standards-growing-harvesting-packing-and-holding-sprouts-human-consumption) | FDA_September_2023 |
| RS078 | [Investigation of organic contaminants in field-cultivated vegetables receiving recycled water and biosolids applications](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | journal_article_2025 |
| RS079 | [Pharmacokinetics of the Recalcitrant Drug Lamotrigine: Identification and Distribution of Metabolites in Cucumber Plants](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) | journal_article |
| RS080 | [Uptake, Partitioning, and Accumulation of High and Low Rates of Carbamazepine in Hydroponically Grown Lettuce](https://pmc.ncbi.nlm.nih.gov/articles/PMC12297975/) | journal_article_2025 |
| RS081 | [Uptake of carbamazepine by cucumber plants: a case study related to irrigation with reclaimed wastewater](https://pubmed.ncbi.nlm.nih.gov/21071061/) | journal_article_2011 |
| RS082 | [Commercial compost amendments inhibit the bioavailability and plant uptake of PFAS in soil-porewater-lettuce systems](https://www.sciencedirect.com/science/article/pii/S0160412024002010) | journal_article_2024 |
| RS083 | [Crop Contamination and Human Exposure to PFAS around a Fluorochemical Industrial Park in China](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054258/) | journal_article_2024 |
| RS099 | [Reclaimed water irrigation in hydroponics: Dose-dependent uptake of PMT substances and implications for lettuce and human health](https://www.sciencedirect.com/science/article/pii/S0269749125015763) | journal_article_2025 |
| RS100 | [PFAS in land-applied biosolids: accumulation in soils, crop uptake, and potential dietary risk](https://pmc.ncbi.nlm.nih.gov/articles/PMC13373352/) | journal_article_2026 |

## Source coverage and open questions

- Read source methods or documentation and inspect a representative data/codebook sample where accessible.
- Retain original identifiers, quantities, conditions, versions and unknowns before harmonising anything.
- Keep related versions and shared upstream datasets linked to avoid counting them as independent observations.
- Store useful research even when data is unavailable or it answers a different project question.
- Reuse completed source-specific EDA. Current work follows the Product A/B ingredient, interaction and crop/human-health workflow; see the [work plan](../../TODO.md). Retain conditions, dose and evidence status before interpreting effects.
