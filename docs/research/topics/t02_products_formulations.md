# T02: Fertilisers, pesticides and product formulations

For now, manufacturer product labels supply composition. Online examples/videos may supply inferred rates, dilution and timing with URLs, relevant passages/timestamps and explicit assumption status. Existing registered-product data assist identity/reference work without making registered-label acquisition a prerequisite. Study how mixtures within and across products may affect people through food. See [current T1 research/source policy](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy).

[Research hub](../README.md) | [Database catalogue](<../../../research notes/catalogues/database_catalog.csv>) | [Independent literature](<../../../research notes/catalogues/literature.csv>)

**Reviewed:** 30 November 2026. **Phase:** research, source review and EDA; current assumptions follow the T1 source policy.

Capture mixtures inside a product as well as mixtures made by combining products. Fertilisers, pesticides, adjuvants, soil amendments and other farming inputs all belong here.

## Streams investigated

- Commercial identity, formulation, market, label version and registration ID
- Nutrient salts, active ingredients, coformulants, carriers and declared composition
- Guaranteed nutrient quantities, concentration/weight basis and dilution
- Metals and other constituents; manufacturer declarations versus test results

## Research notes

[CDFA](https://apps1.cdfa.ca.gov/fertilizerproducts/) and [Washington](https://agr.wa.gov/departments/pesticides-and-fertilizers/fertilizers/fertilizer-database) have fertiliser-product records. EPA [PPLS](https://www.epa.gov/pesticide-labels/pesticide-product-label-system-ppls-application-program-interface-api) documents active-ingredient percentages and label history. CPDat is another product-composition candidate.

Record nitrate, nitrate-nitrogen, elemental nutrients and oxide-equivalent label values exactly as reported. A guaranteed nutrient analysis is not a complete chemical recipe. Store unknown ingredients as unknown and distinguish declared maxima, nutrient guarantees and laboratory measurements. The formulation-versus-active-substance paper in the literature collection is retained as a study to appraise, not as a blanket conclusion about products.

### Additional collection: 30 November 2026

The [ANSES cadmium assessment](https://www.anses.fr/system/files/ERCA-2023-AUTO-0150-RA.pdf) is retained as independent research connecting fertiliser constituents with soil, food and aggregate exposure. Its February 2026 report and March agency summary were identified; full appraisal remains pending. Keep contaminants and declared nutrient content in separate fields. Soil measurements do not establish the composition of a named commercial fertiliser.

## Database and dataset candidates

Source descriptions and file inventories are discovery evidence. See the catalogue for access limitations and whether any actual data has been inspected.

| ID | Source | Format / access route |
|---|---|---|
| DB002 | [EPA CPDat / ChemExpo](https://www.epa.gov/chemical-research notes/chemical-and-products-database-cpdat) | Web; CSV downloads; bulk data; CTX access |
| DB007 | [Hertfordshire PPDB / PFC](https://sitem.herts.ac.uk/aeru/asdb/) | Web; licensed Excel/Access exports |
| DB041 | [California CDFA fertiliser product database](https://apps1.cdfa.ca.gov/fertilizerproducts/) | Searchable product records/labels; bulk export not established |
| DB042 | [Washington fertiliser product and metals databases](https://agr.wa.gov/departments/pesticides-and-fertilizers/fertilizers/fertilizer-database) | Search/print/download records and labels; report tables |
| DB043 | [EPA PPLS / APPRIL](https://www.epa.gov/pesticide-labels/pesticide-product-label-system-ppls-application-program-interface-api) | PPLS JSON API; label PDFs; product searches |
| DB044 | [EPA PPIS product information files](https://www.epa.gov/ingredients-used-pesticide-products/how-search-information-about-pesticide-ingredients-and-labels) | ASCII files suitable for database/spreadsheet use per EPA guide |
| DB056 | [CheMixHub chemical mixture property benchmarks](https://github.com/chemcognition-lab/chemixhub) | Repository datasets; CSV example; some tasks require external acquisition |
| DB062 | [Folpet banana whole-fruit/peel/pulp residue trial tables](https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2026.10168) | HTML/PDF appendices; background dossier route |
| DB064 | [JRC LUCAS heavy-metal measurements](https://esdac.jrc.ec.europa.eu/content/lucas-heavy-metals) | Data sheets and RTF metadata; exact workbook format pending |
| DB078 | [Tomato irrigation and reduced-N/organic-fertiliser trial](https://datadryad.org/dataset/doi:10.5061/dryad.wm37pvn33) | Four XLSX files and README |
| DB079 | [Lettuce hydroponic nutrient-ratio dosing experiment](https://zenodo.org/records/17794636) | XLSX with five sheets |
| DB082 | [WHO JECFA evaluations database](https://apps.who.int/food-additives-contaminants-jecfa-database/Home/) | Searchable web records and referenced evaluations |
| DB083 | [WHO JMPR pesticide evaluation inventory](https://apps.who.int/pesticide-residues-jmpr-database/) | Searchable web inventory |
| DB084 | [Codex pesticide/commodity residue database](https://www.fao.org/fao-who-codexalimentarius/codex-texts/dbs/pestres/en/) | Web commodity/pesticide search |
| DB086 | [FCCmigex evidence map and NORMAN S112 identifier list](https://foodpackagingforum.org/resources/databases/fccmigex) | Dashboard; S112 CSV/XLSX/TXT |
| DB087 | [FCCdb food-contact chemicals v5](https://zenodo.org/records/4296944) | XLSX |
| DB092 | [Recycled-water/biosolids field-vegetable contaminant study](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | Article tables; underlying file access unresolved |
| DB095 | [Minnesota biosolids PFAS field data](https://pmc.ncbi.nlm.nih.gov/articles/PMC13373352/) | Listed MPCA XLSX; article tables |

## Independent research collection

These papers, reports, references and discovery indexes are retained for their relevance; they do not need to support a current claim or link to a dataset. Review depth and limitations are in literature.csv.

| ID | Research source | Type / version |
|---|---|---|
| RS002 | [Evaluating combined effects of pesticide and crop nutrition on weevil damage in East African Highland Bananas](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0282493) | journal_article_2023 |
| RS017 | [Major Pesticides Are More Toxic to Human Cells Than Their Declared Active Principles](https://pmc.ncbi.nlm.nih.gov/articles/pmid/24719846/) | journal_article_2014 |
| RS019 | [Cadmium ToxGuide](https://www.atsdr.cdc.gov/toxguides/toxguide-5.pdf) | ATSDR_2026_guide |
| RS021 | [Greenhouse Best Management Practices - fertilizer compatibility](https://www.umass.edu/agriculture-food-environment/book/export/html/9854) | university_guidance |
| RS024 | [Europe PMC programmatic literature access](https://dev.europepmc.org/RestfulWebService) | API_documentation |
| RS034 | [Setting of import tolerance for folpet in bananas and modification of the existing maximum residue level in honey](https://doi.org/10.2903/j.efsa.2026.10168) | EFSA_2026 |
| RS036 | [CheMixHub: Datasets and Benchmarks for Chemical Mixture Property Prediction](https://proceedings.neurips.cc/paper_files/paper/2025/file/2f803abdcad9de35b45d5a656dade45c-Paper-Datasets_and_Benchmarks_Track.pdf) | NeurIPS_2025 |
| RS039 | [Cadmium: prioritisation of measures to reduce exposure in the French population using an aggregate exposure approach](https://www.anses.fr/system/files/ERCA-2023-AUTO-0150-RA.pdf) | ANSES_February_2026 |
| RS047 | [Apple Scab - UC IPM crop management guideline](https://ipm.ucanr.edu/agriculture/apple/apple-scab/) | UC_IPM_table_updated_2015 |
| RS048 | [Copper-based Bactericides and Fungicides - Pacific Northwest handbook](https://pnwhandbooks.org/node/25411/print) | March_2023_revision |
| RS049 | [Chlorate risk assessment - joint EFSA/BfR document](https://www.efsa.europa.eu/sites/default/files/assets/4135ax1.pdf) | June_2015 |
| RS070 | [Standards for the Growing, Harvesting, Packing, and Holding of Sprouts for Human Consumption - FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-industry-standards-growing-harvesting-packing-and-holding-sprouts-human-consumption) | FDA_September_2023 |
| RS078 | [Investigation of organic contaminants in field-cultivated vegetables receiving recycled water and biosolids applications](https://www.sciencedirect.com/science/article/pii/S0160412025002971) | journal_article_2025 |
| RS082 | [Commercial compost amendments inhibit the bioavailability and plant uptake of PFAS in soil-porewater-lettuce systems](https://www.sciencedirect.com/science/article/pii/S0160412024002010) | journal_article_2024 |
| RS085 | [Systematic evidence on migrating and extractable food contact chemicals: most chemicals detected in food contact materials are not listed for use](https://doi.org/10.1080/10408398.2022.2067828) | online_2022_print_2023 |
| RS086 | [Overview of intentionally used food contact chemicals and their hazards](https://doi.org/10.1016/j.envint.2020.106225) | online_2020 |
| RS092 | [Understanding the impact of a non-ionic surfactant alkylphenol ethoxylate on SERS analysis of pesticides on apple surfaces](https://www.sciencedirect.com/science/article/abs/pii/S138614252300639X) | journal_article_2023 |
| RS100 | [PFAS in land-applied biosolids: accumulation in soils, crop uptake, and potential dietary risk](https://pmc.ncbi.nlm.nih.gov/articles/PMC13373352/) | journal_article_2026 |

## Acquired composition data: follow-up

DB101, the Taiwan MOA export, now supplies 8,988 fertiliser registration records and 33,818 declared component entries. The [follow-up EDA](../reports/EDA_FOLLOWUP_2026-11-30.md) links the original JSON, product/composition CSVs and Excel view. Preserve nitrate-N versus nitrate mass, overlapping nitrogen forms, oxide equivalents, unknown values and source-specific quantity bases. These declarations do not provide crop application rates or measured food residues. The separate WSDA export remains unresolved.

## Collection next steps

- Read source methods or documentation and inspect a representative data/codebook sample where accessible.
- Retain original identifiers, quantities, conditions, versions and unknowns before harmonising anything.
- Keep related versions and shared upstream datasets linked to avoid counting them as independent observations.
- Store useful research even when data is unavailable or it answers a different project question.
- Use acquired-file EDA and explicit identity/quantity checks during consolidation; causal interpretation still requires applicable study designs and endpoints.
