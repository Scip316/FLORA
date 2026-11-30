# Follow-up EDA: fertiliser composition, residue persistence and UK monitoring

Current direction after this follow-up: manufacturer-label composition and traceable online/video usage baselines feed research into potential human harm and its extent, including chemicals from different products meeting during growth, in food or after ingestion. Follow the [current T1 research/source policy](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy); registered labels are optional, while the reported data gaps remain questions for investigation and validation.

**Date:** 30 November 2026. This extends the [first batch](EDA_BATCH_2026-11-30.md); its findings and source limitations remain applicable.

Four additional source files were acquired: Taiwan's fertiliser JSON export, a pesticide-dissipation workbook and its publisher metadata, and the previously inaccessible UK annual residue workbook. Cumulative acquisition is now **52 files from 27 source IDs, 107.50 MB**. There are **46 tabular files and 330 profiled sheets/tables**, five reference/metadata files and one unread Access database. Alternative formats, metadata and tables are not independent studies.

The [Excel results](../../../EDA/workbooks/eda_summary.xlsx) now include fertiliser products/composition, dissipation records and UK sample/residue tables. Original files remain under `data/raw/DBxxx/`; the [manifest](<../../../research notes/acquisition/acquisition_manifest.csv>) records hashes, URLs and historical failures. The discovery catalogue has 103 data/reference candidates, 104 independent research notes/reference records and 58 named file routes.

## 1. Fertiliser catalogue: 8,988 registrations with composition declarations

The [Taiwan Ministry of Agriculture export](https://data.moa.gov.tw/open_detail.aspx?id=035) returned **8,988 unique registration IDs**, 614 company-name labels, 86 item-category labels and **33,818 composition entries** across 45 component labels. A separate boundary request for one record after offset 8,988 returned no rows. This checks the received export boundary, rather than proving coverage of every product on the market. The [government catalogue](https://data.gov.tw/en/datasets/7304) lists daily updates and Taiwan's Open Government Data License 1.0.

| Coverage / quality finding | Result |
|---|---:|
| Products declaring a numeric total-N value | 6,259 |
| Products declaring a numeric nitrate-N value | 1,014 |
| Composition entries with a missing declared value | 97 |
| Unparsed nonempty values | 0 |
| Repeated product/component keys | 0 |
| Unparseable validity dates | 0 |
| Validity dates before 30 November 2026 | 43 |

The export is declared product information, not a laboratory measurement of the fertiliser or resulting food. Earlier expiry dates are retained as a freshness/review flag; the export alone does not settle current registration status. The successful Taiwan acquisition supplements the catalogue; Washington's separate export attempt remains unresolved.

Two distinctions are important for the proposed `{id, nitrate_g, sodium_g}` input:

- **Nitrate-N and nitrate mass have different meanings.** Preserve the source's nitrogen basis. Total nitrogen can contain the separately listed nitrogen forms, so adding those values to total N would double count.
- **Oxide-equivalent and soluble/total declarations differ.** Keep P₂O₅/K₂O and soluble fractions distinct. An omitted sodium or other constituent is unknown, rather than zero. The umbrella composition field says `%`; the mass/volume basis and directions still need exact labels before automatic gram conversions.

The derived product table has seven explicitly named nutrient-percentage columns, original composition text, registration identity and dates. The long table preserves every component label and its original value, including microbial declarations whose units cannot be inferred from the umbrella field.

Outputs: [product records](../../../EDA/tables/products/taiwan_fertilizer_products.csv), [all composition entries](../../../EDA/tables/products/taiwan_fertilizer_composition_long.csv), [coverage/unknowns](../../../EDA/tables/products/taiwan_fertilizer_component_coverage.csv). This provides a concrete catalogue structure; it does not provide crop-specific application rates, compatibility rules or measured residues.

## 2. Persistence: a global average would conceal major variation

The supplementary data for [Fantke and Juraske's dissipation study](https://doi.org/10.1021/es303525x) contain **4,513 half-life records**, 346 substance labels, 183 plant labels and 811 source references. The acquired workbook identifies itself as version 1.1, built 3 January 2013. Its MD5 matches the checksum in the acquired [publisher metadata](https://api.figshare.com/v2/articles/2423794). That record lists **CC BY-NC 4.0**; downstream use needs to respect those terms.

| Half-life statistic across this historical collation | Days |
|---|---:|
| Minimum | 0.02 |
| Median | 3.83 |
| 2.5th percentile | 0.608 |
| 97.5th percentile | 28.14 |
| Maximum | 918.4 |

The central-percentile range describes these heterogeneous records; it is not a prediction interval for a farmer's application. There are 4,011 reported and 502 calculated half-lives. Plant labels include food crops, trees, weeds and ornamentals. Compartments distinguish crop surfaces and interiors. Only 48 records have a cold-storage flag and 21 a greenhouse flag; blank flags mean the condition is unrecorded, not absent.

The maximum record concerns pyriproxyfen in pepper fruit with cold storage marked. It must not become a default persistence estimate for freshly harvested field produce. Half-lives also do not supply an initial edible-part concentration, metabolite trajectory or combined toxicity. A declining parent substance does not establish a proportional decline in overall health risk.

Checksum-valid CAS matching connects this collation to **169 ingredient PC codes** in the active-product identity bridge. This is a useful route from chemical identity to crop/matrix persistence evidence. It does not prove that a particular registered formulation was used in a study or is allowed on that crop. Twenty-three records have a missing or invalid CAS value and remain outside that match.

Outputs: [full derived records](../../../EDA/tables/persistence/pesticide_dissipation_records.csv), [plant/matrix coverage](../../../EDA/tables/persistence/dissipation_plant_matrix_coverage.csv), [ingredient identity links](../../../EDA/tables/identity/dissipation_active_ingredient_identity_links.csv).

![Pesticide half-life distribution](../../../EDA/figures/pesticide_dissipation.png)

Also retained as independent research: [the 2014 estimation-method paper](https://doi.org/10.1021/es500434p) and [the 2017 PPDB data descriptor](https://doi.org/10.3390/data2030028). The latter's supplementary file returned HTTP 403, so its advertised coverage is not counted as acquired observations. Potential overlap with the earlier collation needs review before pooling.

## 3. UK residues: recovered and reconciled against source summaries

The [UK monitoring catalogue](https://www.data.gov.uk/dataset/5d5028ef-9918-4ab7-8755-81f3ad06f308/pesticide-residues-in-food) links a 2025 annual ODS workbook. The exact published URL with literal `+` characters downloaded successfully; the earlier `%2B` route remains a historical failed attempt. The workbook has **115 sheets**: one introductory sheet, 57 sample-detail tables (BNA) and 57 analytical-summary tables (SUM).

| Finding | Result |
|---|---:|
| Distinct region/sample IDs | 3,550 |
| Great Britain / Northern Ireland | 2,628 / 922 |
| Sample-level result entries, including non-detection statements | 6,685 |
| Named residue-definition result entries | 5,059 |
| Samples with multiple named residue definitions | 1,292 / 36.4% |
| Maximum named definitions in one sample | 22 |
| BNA sample totals matching SUM totals | 57 of 57 |
| Unparsed or unassigned result entries after review | 0 |

These tables include food categories beyond fresh produce. Monitoring designs, tested substances, reporting limits and matrices differ from California and FDA; percentages are not pooled or used to rank countries. A named residue definition can represent a sum of related substances, rather than one individual chemical.

Three parsing details were necessary to retain observations accurately:

1. **452 samples carry `Organic` inside the sample-ID cell.** The original label and the parsed annotation are both retained. Organic status was not used to infer a causal effect on residues or health.
2. One strawberry sample is labelled **`5730/2026`**, with a sampling date of **2 September 2025** in the annual file. Its original identifier remains intact, with a year-anomaly flag. Retaining it reconciles the strawberry table and all 57 source sample totals; the identifier was not silently corrected.
3. Fifty-two named entries say **`No MRL`**. The residue value and that text are retained; no zero tolerance or health classification is inferred. Non-detection statements remain reporting-limit statements, not zero concentrations.

The dependency-free ODS reader preserves continuation rows and source row positions, without expanding thousands of styled empty columns. The SUM tables remain available for analytical-scope review; an absent analyte is not assumed tested. Co-occurrence supports investigation of exposure combinations, rather than a claim that those combinations reacted or caused harm.

Outputs: [samples and flags](../../../EDA/tables/residues/uk_2025_sample_summary.csv), [source-linked result entries](../../../EDA/tables/residues/uk_2025_residue_records.csv), [food coverage](../../../EDA/tables/residues/uk_2025_food_coverage.csv), [all 57 count checks](../../../EDA/tables/quality/uk_2025_sample_count_reconciliation.csv).

## 4. What this adds to T1

The available pieces now include actual fertiliser registration/composition records, pesticide formulations, food-residue observations, crop/matrix persistence, processing factors and chemical-specific health/ADME reference records. They can support source retrieval and bounded scenario development.

A central research task is **connecting manufacturer-labelled formulations and provisional example/video-based use scenarios to edible-part residues and potential human effects under comparable conditions**. Manufacturer directions and traceable online examples/videos can supply usage assumptions; persistence data can inform time dependence as applicable initial-residue information is investigated. Food preparation, consumption/body-weight scenarios, metabolite/residue definitions and appropriate health guidance are then needed for exposure assessment.

No new risk model was trained. No average half-life, application rate, missing ingredient or residue concentration was invented. The source-report differences identified in California, the Access-reader gap, incomplete coformulant/label coverage and remaining failed routes are still open.

To reproduce this extension:

```powershell
python downloads/acquire.py --plan "research notes/acquisition/followup_plan.csv"
python EDA/scripts/eda.py --analyses fertilizer_catalogue pesticide_dissipation uk_residues
```

The shared EDA command reuses checksum-matched earlier profiles and preserves existing metrics when selected analyses are run. The first report is a historical batch snapshot; the shared Excel and metrics files now reflect cumulative acquisition and the additional analyses.
