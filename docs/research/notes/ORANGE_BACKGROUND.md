# Orange post-harvest evidence: background source review

Repository review: 2 December 2026. Source analysis/review: 30 November 2026. Retained as evidence and correlation tracking; current implementation is in the topic notebooks. Original study dates and scope remain explicit.

> Historical post-harvest label/study review. Retained for source provenance and retrieval reproduction; it supplies no pre-harvest defaults. See [current work](../../TODO.md).

> Scope update, 1 December 2026: These orange products/scenarios and post-harvest study records are retained background. Active T1 covers planting through harvest; these records must not be relabelled or used as pre-harvest defaults. Washing is not an assessment baseline. Reviewed growth-period scenarios remain to collect.

Reviewed: 30 November 2026. This adds a small traceable product catalogue and original-source study extraction for the fresh-fruit pathway. It does not establish the brand or application history behind existing monitoring samples, nor predict food residue or human harm from a product amount.

## Curated manufacturer records

The [products](../../../data/catalogues/manufacturer_products.csv), [ingredient statements](../../../data/catalogues/manufacturer_ingredients.csv) and [usage scenarios](../../../data/catalogues/usage_scenarios.csv) use manufacturer-authored labels hosted by EPA. The [manufacturer site](https://www.deccopostharvest.com/) supplies corporate provenance. These dated records are research inputs, not a certification of current registration, retail availability or permitted use in every state.

| Product ID | Reviewed formulation information | Applicable source context |
|---|---|---|
| `US_DECCOZIL_EC289` | Deccozil EC-289; imazalil 22.2%; emulsifiable concentrate; remainder 77.8% individually undisclosed | [Accepted July 2026 label](https://www3.epa.gov/pesticides/chem_search/ppls/002792-00051-20260728.pdf); citrus commercial dip, non-recovery spray and wax scenarios |
| `US_CITRUSSTOR` | CitrusStor; thiabendazole 22.8% explicitly by weight; remainder 77.2% individually undisclosed | [Accepted February 2026 label](https://www3.epa.gov/pesticides/chem_search/ppls/002792-00078-20260217.pdf); specialised commercial thermal fog, including sweet/sour orange |

Both PDFs contain two acceptance-letter pages followed by five label pages. Ingredient statements are on physical PDF page 3, not page 2. Source locators retain physical and printed label pages.

CitrusStor's explicit mass basis supports multiplying a **known product mass** by 0.228 to obtain the declared thiabendazole mass in that product amount. This is applied-product arithmetic, not retained fruit residue or ingestion. No volume-to-mass conversion is made without a verified applicable density.

The reviewed 2026 Deccozil label states a percentage and a separate 2 lb active/gallon declaration but does not explicitly print the percentage's mass basis. Its printed CAS, `60207-90-1`, also differs from the imazalil CAS used in a [2012 manufacturer SDS](https://assets.greenbook.net/M119696.pdf). Preserve the discrepancy; do not silently correct the CAS or import historical coformulants, density or weight basis into the current formulation. The current record therefore uses `percent_unspecified` and does not support a product-mass calculation yet.

The four scenarios retain exact rate units, dilution bases, method, timing and provenance. They are source-labelled research scenarios, not observed farm use or a representative average. Alternative methods for one product are separate rows rather than a recommendation to apply them all. The full labels contain restrictions beyond these extracted fields. In particular, thermal fog is a different commercial procedure from washing or dipping.

The current manufacturer-linked [Mertect 340-F](https://www.syngenta-us.com/current-label/mertect_340_f) and [Scholar SC](https://www.syngenta-us.com/current-label/scholar_sc) labels reviewed here did not contain citrus directions. Historical citrus material was not silently carried into a current orange scenario. This illustrates why brand/formulation/version and crop applicability need individual checking.

## Studies and extracted measurements

The [study inventory](<../../../research notes/notes/orange_treatment_studies.csv>) contains three original/official research leads. The [measurement extraction](<../../../research notes/notes/orange_paired_measurements.csv>) has **26 long-format result rows** with original values, qualifiers, matrix, conditions, comparison design and source location:

- **Kruve et al., 2007:** [publisher PDF](https://kirj.ee/wp-content/plugins/kirj/pub/chem-3-2007-134-141_20230303180631.pdf), physical pages 5–6, Tables 2–3. Eighteen rows preserve peel/pulp/whole-fruit distributions and wash-method comparisons. The experiment is very small; split-peel measurements are technical subdivisions, and the washing table is not an individual-fruit before/after dataset. Experimental soap/temperature treatments are retained as research observations, not household recommendations.
- **JMPR imazalil evaluation, 2018:** [official PDF](https://www.fao.org/fileadmin/user_upload/IPM_Pesticide/JMPR/Evaluations/2018/Imazalil__110_.pdf), physical page 90, printed page 662, Table 64. Eight rows preserve parent imazalil and metabolite `R014821` before/after commercial washing in two named trials. Whole-fruit results are not edible-pulp measurements. The evaluation summarises underlying Auston reports that were not independently inspected.
- **Cabras et al., 1999:** [publisher abstract](https://doi.org/10.1021/jf990106h), covering application conditions, retention and washing. The full paper was paywalled; no numerical table was extracted or universal reduction inferred.

Three printed `0.00` cells in the 2007 paper remain original strings with a blank exact numeric concentration. Pulp thiabendazole is explicitly described as below detection; the other two zeros have unresolved detection/rounding status. No missing numerical detection limit is invented.

The JMPR trial pairs differ: imazalil is 0.972 → 0.908 mg/kg in one, and 0.636 → 0.680 mg/kg in the other. These measurements support examining conditions and uncertainty rather than assigning a universal washing correction. The formulation in those trials is not assumed to be either curated US brand. No study factor is applied to unrelated monitoring samples.

## Source files and reproduction

Four supplemental PDFs are stored under `data/raw/manufacturer_labels/labels/` and `data/raw/manufacturer_labels/studies/`. The [separate manifest](../../../data/catalogues/manufacturer_source_manifest.csv) records exact URLs, local paths, byte counts, SHA-256 checksums, page counts and retrieval status. All four were downloaded over certificate-verified HTTPS and checked for PDF signatures/page readability. The two labels have seven pages, the 2007 paper eight and the JMPR evaluation 120.

These supplemental sources are distinct from the original 52-file acquired batch. Its acquisition manifest and original checksums are unchanged. Reproduce them with `python -B downloads/acquire_manufacturer_sources.py --sample`, then `python -B downloads/acquire_manufacturer_sources.py`; use `--dry-run` for a read-only preview. The [supplemental downloader](../../../downloads/acquire_manufacturer_sources.py) reuses shared HTTPS/validation logic and checks pinned versions before publishing, without merging into the original batch manifest.

These records support reproduction of the historical retrieval prototype. Current priorities are chemical-to-health endpoint review and, later, named growth-period product/application histories linked to crop outcomes at harvest. The washing trials remain source-specific background. See the [work plan](../../TODO.md).
