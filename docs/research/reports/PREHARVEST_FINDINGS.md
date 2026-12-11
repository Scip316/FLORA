# Pre-harvest product, reaction and hazard EDA

Repository review: 2 December 2026. Analysis date: 1 December 2026. Supporting research window: planting through harvest, inclusive. The current T1 target follows products, substances, interactions, growing food and human health (scope aligned 6 December 2026). This is the first source-linked catalogue/chemistry/hazard batch under that boundary. It is not a trained risk model or an application recommendation.

## Requested outcomes and delivered evidence

| Requested outcome | Delivered | Remaining limitation |
|---|---|---|
| Find farming-product databases online | Reviewed official EPA PPIS and Washington fertiliser search capabilities; reused the acquired EPA and Taiwan catalogues; added a [10-source review index](<../../../research notes/catalogues/preharvest_source_review.csv>). | Source reviews overlap the original catalogue; they are not ten new independent datasets. Washington bulk data were not newly acquired. |
| Analyse compounds in products | Screened growth-period crop-site candidates; analysed declared pesticide actives, fertiliser components and three reviewed manufacturer formulations. | Nutrient guarantees do not disclose a molecular recipe; coformulants and quantity bases can remain unknown. |
| Acquire chemical-reaction data | Acquired USGS PHREEQC data and NOAA CAMEO references. Extracted 252 aqueous/phase equations with source lines and thermodynamic metadata. | This is not a complete organic-pesticide reaction or pairwise toxicity database. CAMEO group predictions are not measured reactions. |
| Identify harmful chemicals/effects | Retained nine product/route-specific hazard records and linked 551 endpoint-reference rows through exact validated CAS and substance UUIDs. | A reference value alone does not classify a chemical or crop as harmful. Broad chemical-specific risk coverage remains incomplete. |
| Record conditions/equations for combinations | Added six source-specific interaction/condition records, three source-equation links and a clearly labelled ammonium/pH sensitivity calculation. | Several label restrictions supply no reaction equation. Most potential combinations have not been assessed; missing evidence is unknown. |
| Perform EDA | Sample then full runs, complete CSVs, review workbook, inline chart, provenance manifests and validation outputs. Ten focused regression tests passed. | No causal inference, new synergy fit, food-dose calculation or universal risk score. |

## Acquisition and reproducibility

The [14-asset plan](<../../../research notes/acquisition/preharvest_source_plan.csv>) reconciles exactly with its [separate acquisition manifest](<../../../research notes/acquisition/preharvest_source_manifest.csv>): all 14 snapshots acquired and hash/byte verified. Source types include manufacturer pages/labels, CAMEO sheets/index, NIOSH sheets and the PHREEQC database. The original scientific and orange supplemental manifests remain separate.

A representative PHREEQC/CAMEO/sulfur-label acquisition passed before the full batch. Four manufacturer requests initially returned HTTP 403; a standard browser user agent succeeded and is recorded in the plan/manifest. Matching snapshots are reused without overwriting; mismatches, invalid source markers, invalid signatures and paths outside the raw directory fail explicitly. Downloaded code was not executed.

From the repository root:

~~~powershell
python -B downloads/download.py preharvest --dry-run
python -B downloads/download.py preharvest --sample
python -B downloads/download.py preharvest
python -B EDA/scripts/notebook_support.py preharvest_products --rebuild --sample
python -B EDA/scripts/notebook_support.py preharvest_products --rebuild
python -B -m unittest discover -s test_cases -p test_preharvest_products.py -v
~~~

Use the [pinned notebook dependencies and run guide](../../../EDA/README.md). Acquisition snapshots retain their original versions.

## Catalogue and identity findings

| Measure | Full-run count |
|---|---:|
| Existing EPA catalogue products across all use sectors | 19,629 |
| Screened growth-period crop-use candidate products | 3,303 |
| Declared active-ingredient rows for those candidates | 3,958 |
| Distinct pesticide ingredient PC codes | 464 |
| PC codes with a unique validated CAS mapping | 318 |
| Unique CAS identifiers among those mappings | 312 |
| PC codes with ambiguous validated CAS mappings | 47 |
| PC codes absent from the acquired crosswalk | 99 |
| PC codes with selected linked health reference values | 137 |
| Candidate products with no ingredient export rows | 8 |
| Ingredient rows with unresolved percentage values | 4 |
| Distinct co-declared PC-code pairs | 291 |
| Taiwan fertiliser registrations | 8,988 |
| Fertiliser component declarations / distinct labels | 33,818 / 45 |
| Fertiliser component declarations with missing values | 97 |

The site audit retains all 23,406 original candidate-site rows: 15,511 explicit growth-stage candidates, 518 explicit post-harvest rows excluded from active selection, 2,788 unresolved-stage rows and 4,589 rows outside the exact food-crop mapping. These are site rows, not mutually exclusive product populations. A product may have both growth-period and later uses.

The screen uses explicit bases for banana, apple, orange, strawberry, cucumber, tomato, lettuce and grape within the existing selected-crop source export; it does not imply coverage of every crop. Exact matching prevents ornamental/nonbearing and substring-only hits. Some listed crops may have no available candidate rows. Individual labels, current registration, crop and market still require review before use. Dormant/foliar/soil/seed labels are candidates, not verified application histories.

Eight products without ingredient rows remain in the quality table as **unknown**, with blank total concentrations. Missing percentages are not zero. The 291 pairs mean two PC codes are declared in the same registered formulation; they do not establish farmer tank mixing, a reaction, synergy or harm. Pair counts use distinct registrations and preserve chemical identity gaps.

Fertiliser total nitrogen overlaps its nitrate/ammoniacal fractions. Nitrogen-as-N, nitrate mass, oxide equivalents and elemental calcium are not interchangeable. No undisclosed salt composition is inferred from nutrient labels.

## Reviewed growth-period products

The separate [product records](../../../data/catalogues/preharvest_products.csv) and [ingredient declarations](../../../data/catalogues/preharvest_ingredients.csv) cover:

- **YaraLiva Calcinit 15.5-0-0:** the acquired bag label declares total N 15.5%, including ammoniacal-N 1.0% and nitrate-N 14.5%, plus Ca 19.0%; derived from ammonium calcium nitrate double salt. These nutrient fractions must not be added as independent molecular ingredients.
- **Bonide sulfur, EPA 4-62:** reviewed 2021 label declares sulfur 90% and an undisclosed 10% remainder. The label contains noncommercial/research-use restrictions; retaining it for documentary analysis is not authorisation to apply it commercially or experimentally.
- **Bonide liquid copper, EPA 67702-2-4:** manufacturer-linked historical label declares copper octanoate 10%, CAS 20543-04-8, and undisclosed other ingredients 90%. Metallic copper equivalent 1.8% is not another ingredient or a substitute molecular identity.

Unspecified percentage bases are not automatically used for product-mass arithmetic. Current legal use, regional availability and label freshness are not certified.

## Conditions and equations

See the [six condition records](<../../../research notes/notes/preharvest_interactions.csv>) for exact scope, endpoints, assets and source locations.

1. **Ammonium and alkaline conditions:** the PHREEQC equilibrium is `NH4+ = NH3 + H+`. Increasing pH changes the ammonium/ammonia balance. The illustrative ideal-dilute calculation uses the database analytical expression at 298.15 K, which takes precedence over the printed log-K constant under [USGS conventions](https://water.usgs.gov/water-resources/software/PHREEQC/documentation/phreeqc3-html/phreeqc3-50.htm). Effective pKa is approximately 9.2442 for this snapshot. It predicts a speciation fraction, not airborne concentration, retained crop residue or a harmful pH threshold.
2. **Calcium and sulfate stocks:** the manufacturer excludes sulfate-containing concentrated stock mixtures. Gypsum is a relevant candidate phase with database dissolution equation `CaSO4:2H2O = Ca+2 + SO4-2 + 2 H2O`. Saturation depends on ionic activities, temperature and water chemistry; supersaturation does not guarantee precipitation or human harm.
3. **Calcium and phosphate stocks:** the manufacturer likewise excludes phosphate-containing stocks. The retained hydroxyapatite dissolution equation is `Ca5(PO4)3OH + 4 H+ = H2O + 3 HPO4-2 + 5 Ca+2`. It is one candidate phase, not proof that every mixed fertiliser forms that product.
4. **Reviewed sulfur and oil sprays:** the label restricts sulfur use within two weeks of an oil spray, with a three-week citrus-specific restriction, and warns about high temperature without stating a numeric temperature. Two records retain the general/citrus distinction. These are label precautions, not experimentally determined human-toxicity thresholds.
5. **Reviewed copper product and lime on grapes:** the grape directions prohibit that mixture and identify varietal sensitivity. The label restriction does not specify the lime's exact form, a reaction equation or human toxicity. Those fields remain unresolved.

The PHREEQC extraction contains 187 SOLUTION_SPECIES equations and 65 PHASES equations. Other database blocks are outside this extraction. Declared log K, enthalpy/analytical strings and source line numbers remain in CSV. Activity coefficients, kinetic rates and mixture exposure are not supplied by equation lookup alone.

## Health evidence and uncertainty

The [nine reviewed hazard records](<../../../research notes/notes/preharvest_hazards.csv>) distinguish occupational airborne references, product handling warnings, a physical dust-ignition hazard and an unassigned label warning. NIOSH ammonia/calcium-hydroxide/copper references retain route, original unit and TWA/ST context. They are not food-concentration limits. The copper source qualifies applicability to other compounds and excludes copper fume.

The Calcinit label's cancer/reproductive warning is retained as a **product label warning with causative constituent/dose unresolved**. It is not used to classify nitrogen or calcium as carcinogenic or to predict harm from a crop.

OpenFoodTox links preserve reference/substance/document UUIDs, endpoint, value, qualifier, unit, assessment body and population. Flattened repeats are counted rather than presented as independent studies. ADI, ARfD, AOEL and AAOEL remain separate; original unit inconsistencies remain visible and are not averaged or silently converted. No linked value is a risk verdict, and no value is not evidence of safety.

PANORAMIX's 823 existing assay/chemical/unit summary groups remain background method evidence. They are not joined to unrelated product/crop records to manufacture mixture outcomes. Existing source-specific reuse restrictions remain relevant; this batch does not authorise redistribution or model training.

## Outputs and validation

- [Review workbook](../../../EDA/workbooks/preharvest_products.xlsx): CSV index and limits; long tables are explicitly previewed to 2,000 rows per sheet, with complete row counts and CSV paths.
- [Complete CSV tables and validation](../../../data/derived/T1/preharvest): 19 analysis tables plus input manifest, summary and validation JSON.
- [Figure (inline notebook chart)](../../../EDA/notebooks/preharvest/01_products_reactions.ipynb): ingredient-declaration frequency and an explicitly illustrative speciation sensitivity; neither panel ranks health risk.
- [Implementation](../../../EDA/notebooks/preharvest/01_products_reactions.ipynb) and [focused regression checks](../../../test_cases/test_preharvest_products.py).

Sample and full validations passed: source bytes/hashes and before/after fingerprints, expected asset IDs, product/ingredient grain, curated foreign keys and exact source-equation matches. Every one of the 3,303 screened products appears in composition-quality output, including the eight missing composition exports. The input manifest fingerprints scripts as well as source/curated files.

Ten offline tests cover stage/crop exclusions, ambiguous CAS identities, preserved equation lines/sections, analytical-expression precedence, finite/bounded speciation, missing-composition products, co-formulation counting and immutable/source-validated acquisition. Existing tests were not changed.

## Further evidence needed for product/crop integration

Prioritise a crop and defined growth-period endpoint, then acquire product/application histories and growing conditions linked to measured composition/residues at harvest. Resolve high-priority ingredient identities and coformulants; review the most relevant co-declared pairs against formulation-specific studies and conditions. Suitable measured outcome labels and held-out study validation are still needed before a general risk model. Post-harvest handling and washing remain excluded.
