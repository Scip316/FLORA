# Products, substances, interactions, growing fruit and human health

Reviewed: 6 December 2026. This pass follows all five requested links together. Its cultivation boundary is planting through harvest; washing and other post-harvest factors are excluded as scenario inputs.

The canonical analysis is [05_product_fruit_health_chain.ipynb](../../../EDA/notebooks/preharvest/05_product_fruit_health_chain.ipynb), module `product_chain`. It joins the expanded retail collection and reviewed preharvest formulations without changing those source records. Earlier chemical-health, reaction and crop notebooks remain supporting analyses.

## Delivered inventory and evidence

| Requested link | Current output and coverage | What remains unknown |
|---|---|---|
| Products -> substances | 70 product records: 67 collected non-seed retail products and three reviewed formulations; crop-use suitability is not assumed; 122 declaration links across 44 products | Complete recipes, 26 non-seed compositions, ambiguous material/species identities and undisclosed coformulants |
| Substance/product -> direct human health | Eight named reference CAS identities; original OpenFoodTox extraction gives 105 document entities across five CAS and 32 reference-family records across six CAS; chitosan material assessment retained separately | An ingredient endpoint is not an exact commercial-product clinical result; exposure, form and applicability remain unresolved |
| Product + product -> interaction | All 2,415 distinct pairs, seven general partner/condition records; 15 pairs have conditional class/candidate context and eight have related chemical biological evidence | No tested exact commercial-product pair outcome is established; unstudied pairs remain unknown |
| Interaction -> fruit and human effects | Sixteen qualified case records link to nineteen product contexts, retaining crop precautions, metabolism, residue measurements and direct-health reference distinctions | No established exact product-pair reaction -> fruit -> human outcome |
| Affected fruit -> human health | Thirteen tissue/analyte/time records from two residue-study contexts: citrus and tomato, with source-specific assessment context | No matched retail-product application, selected-fruit treatment, user exposure or clinical consequence |

Declaration rows are not unique molecular ingredients: 10 rows have a named reference CAS, while 112 remain unresolved or aggregate/reporting terms. All product recipes remain incomplete. The 159 seed listings are retained in the retail inventory, but their treatment identities are unknown and excluded from this chemical pair table. Category inventory completeness is not coverage of every retailer or paid NTUC vendor product.

## Databases checked and how they contribute

The [structured database review](<../../../research notes/catalogues/product_chain_database_review.csv>) records 11 resources. Nine owner-page routes were acquired; two failed native acquisition. A saved portal page documents capability, not a download of its database.

| Resource | Contribution to this chain | Review/acquisition depth |
|---|---|---|
| [EPA PPIS/PPLS](https://www.epa.gov/ingredients-used-pesticide-products/how-search-information-about-pesticide-ingredients-and-labels) | Registered product/active/label discovery | Owner page plus reused existing PPIS/label evidence; US label scope retained |
| [EFSA OpenFoodTox](https://www.efsa.europa.eu/en/data-report/chemical-hazards-database-openfoodtox) | Substance endpoints and authority-specific reference families | Expanded extraction from the original acquired DB005 workbook; original entity/row context retained |
| [FAO/WHO JMPR](https://apps.who.int/pesticide-residues-jmpr-database/pesticide?name=MALATHION) | Toxicology, crop-residue evaluations and dietary assessments | Inventory page acquired; existing assessments reused; one 2004 fruit evaluation manually reviewed through primary PDF text |
| [Codex pesticide residues](https://codex.fao.org/codex-texts/codex-online-databases/pesticides-residues) | Commodity/residue-limit discovery | Capability review only; native acquisition failed |
| [EU Pesticides Database](https://food.ec.europa.eu/plants/pesticides/eu-pesticides-database_en) | Active substances and commodity MRL discovery | Owner page acquired; no new bulk record export |
| [EPA ECOTOX](https://www.epa.gov/comptox-tools/ecotoxicology-ecotox-knowledgebase-resource-hub) | Plant-effect study discovery | Owner documentation acquired; no new endpoint export |
| [NOAA CAMEO](https://cameochemicals.noaa.gov/help/reactivity/how_reactivity_is_predicted.htm) | Reactive-group context | Method page acquired; earlier group records reused; predictions are not commercial-mixture experiments |
| [OECD eChemPortal](https://www.oecd.org/en/data/tools/echemportal-global-portal-to-information-on-chemical-substances.html) | Cross-agency property/hazard discovery | Owner-page web review; native acquisition failed; no underlying record export |
| [SFA food-risk guidance](https://www.sfa.gov.sg/food-safety-tips/food-risk-concerns/risk-at-a-glance/use-of-pesticide-in-food) | Singapore-facing pesticide/food-health context | Owner guidance acquired; no post-harvest scenario factors imported |
| [SFA farm requirements](https://www.sfa.gov.sg/farming/pesticides/requirements-for-pesticide-usage-in-farms) | Edible-crop use context | Owner guidance acquired; retail category placement does not prove permitted crop use |
| [Hertfordshire PPDB](https://aeru.herts.ac.uk/aeru/ppdb/en/index.htm) | Property and environmental-fate discovery | Portal acquired; no new bulk property export |

PubChem identity snapshots additionally corroborate salicylic acid in Fruit Roids (CAS 69-72-7, CID 338) and the Emit product's literal named active, imidacloprid (CAS 138261-41-3, returned CID 86287518). The latter reference has unspecified stereochemistry; it is not silently substituted with a stereospecific test material. [Identity links](<../../../research notes/notes/product_chain_identity_links.csv>) preserve exact declaration, lookup and source context. The original four retail CAS links and reviewed sulfur/copper-octanoate forms supply the other reference identities.

## Direct health findings, with evidence systems retained

These findings reuse the reviewed [chemical-health evidence records](<../../../research notes/notes/reaction_health_evidence.csv>). The integrated table links them through declared substance identities; it does not treat all endpoints as direct human observations.

| Substance | Source-qualified health finding | Interpretation limit |
|---|---|---|
| Malathion and related activation products | [Human-enzyme study](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0335361&type=manuscript) concerns cholinesterase response, competing activation/hydrolysis and preparation impurities | Human enzyme in vitro is not a clinical exposure-response study; malaoxon is a transformation product, not an extra declared retail ingredient |
| Dimethoate/omethoate | [Health Canada review](https://www.canada.ca/en/health-canada/services/publications/healthy-living/guidelines-drinking-water-quality-dimethoate-omethoate.html) identifies cholinesterase-related neurotoxicity and offspring effects in animal evidence | Preserve species/route/dose. EFSA 2018 and JMPR 2022 genotoxicity assessments differ in date, material and evidence; neither is a disease prediction for a chosen Horti-Po product |
| Piperonyl butoxide | [WHO hazard assessment](https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf) identifies repeated-dose liver endpoints in animal evidence | Do not infer human disease incidence or import treated-net/washing exposure scenarios into farming inputs |
| Metaldehyde | [Published human-case review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9209800/) reports gastrointestinal and neurological manifestations after acute ingestion | This is direct human poisoning evidence from selected cases, not a population risk estimate, a residue threshold or evidence of illness after eating fruit grown near pellets |
| Chitosan material | EFSA 2025 assessment below includes human supplement evidence and specified basic-substance plant-protection context | Material evidence does not establish the purity, formulation, residues or health effects of Fruit Roids |

For the newly linked imidacloprid and salicylic-acid declarations, and reviewed sulfur/copper-octanoate references, the current addition is source-preserving endpoint/reference retrieval and explicit gaps. A CAS match alone does not establish a clinical claim, matched stereochemical material, permitted food-crop use or safe exposure. Reference-only coverage remains available even when the workbook has no matching endpoint document.

## General product-combination table

The complete generated table is [general_product_combinations.csv](../../../data/derived/T1/product_chain/general_product_combinations.csv). It retains exact product IDs/names, declarations, resolved CAS sets, shared ingredients, conditional rules, related biological evidence, individual fruit-evidence contexts, source scope and unknown direct pair outcomes. Pair ordering is symmetric and each distinct pair appears once.

| Product/partner context | Evidence retained | Fruit and human interpretation |
|---|---|---|
| Reviewed Bonide sulfur + Anti Scales or Neem Oil | Two candidate product pairs; confirm the declared oil is an applicable oil spray. Historical sulfur label has a 14-day general restriction and a 21-day citrus restriction | Crop-use precaution under that label, not measured human toxicity or assurance beyond an interval |
| Reviewed Calcinit + 13 products with phosphorus reporting terms | Candidate concentrated-stock context; manufacturer excludes phosphate stocks, but actual phosphate species in each partner needs confirmation | Do not claim a precipitate, toxic new chemical or fruit harm from an NPK guarantee |
| Product pairs whose declared actives match prior biological mixture records | Eight product pairs inherit related chemical evidence with source/test-system scope | Nonhuman or assay biology does not establish reaction products, tested retail-mixture effects or consumer outcomes |
| Other pairs | Partial declarations and explicit evidence gaps | Unknown; absence of evidence is not compatibility |

Seven general partner records also retain ammonium/pH, calcium/sulfate, copper/lime/grape and malathion stability contexts. They are not attached to an inventory pair without a suitable declared partner. Calcium reported as CaO is not assumed to be free quicklime; unspecified sulfur is not sulfate; a hydrocarbon solvent is not automatically an oil spray. Original equation directions, conditions and absence of universal thresholds are retained. See the earlier [product-chemistry source review](PRODUCT_CHEMISTRY_FINDINGS.md) and the new [reporting-role review](<../../../research notes/notes/product_chain_substance_roles.csv>).

## Fruit-to-human findings

The [2004 JMPR malathion evaluation](https://www.fao.org/fileadmin/user_upload/IPM_Pesticide/JMPR/Evaluations/2004/MALATHION.pdf), Table 2, includes a 2001 Greek Clementine trial (CN/11). The transcription keeps two sampling times, malathion/malaoxon and three tissue categories as 12 records from one trial. Pulp malathion was 0.02 mg/kg at both times; pulp malaoxon was below 0.01 mg/kg, not zero. Whole-fruit results were calculated from peel/pulp. The same evaluation contains a historical dietary assessment for specified uses; it does not establish a current retail-product or selected-fruit safety verdict. The trial used EW 440 g/L, a different formulation from retail Horti-On. Marketable harvest maturity is not established. Tissue analysis does not make peeling or washing an assessment baseline.

The FAO PDF's native acquisition failed HTTP 403; primary PDF text was accessible through the web tool. Its [source review](<../../../research notes/catalogues/product_chain_web_source_review.csv>), [trial context](<../../../research notes/notes/product_chain_fruit_contexts.csv>) and [observations](<../../../research notes/notes/product_chain_fruit_observations.csv>) explicitly identify manual web-text review, without claiming a locally acquired or hash-verified original.

Other [qualified cases](<../../../research notes/notes/product_chain_evidence.csv>) preserve these distinctions:

- Related calcium-nitrate orchard evidence concerns fruit retention, not a human-health benefit or an exact Calcinit outcome.
- A copper label's phytotoxicity precaution does not establish toxic edible fruit.
- Dimethoate olive metabolism and metaldehyde strawberry metabolism retain crop/analyte context; neither supplies a matched retail-product human-risk result.
- The banana malathion abstract supplies protocol context without a malathion-specific residue curve.
- [EFSA's 2025 chitosan assessment](https://pmc.ncbi.nlm.nih.gov/articles/PMC11966830/) reviews human material evidence and specified plant-protection uses. Its conclusions do not establish Fruit Roids safety or benefit: grade, salt, molecular characteristics, blend composition, application and edible-fruit exposure remain unknown.

To establish a harmful fruit-to-human link, compatible evidence must identify what is present in the relevant edible part, its amount and transformation products, and the applicable health endpoint/exposure context. Crop damage, a formula match, a residue detection or an MRL alone cannot close that chain. Human, animal and cell findings remain separately labelled; the OpenFoodTox HumanHealth sheet is not a collection of exclusively human clinical studies.

## Reproduction and validation

Use the pinned notebook environment and existing acquired sources. The [source helper](../../../downloads/sources/acquire_product_chain.py) has a separate 27-route plan/manifest: 21 acquired assets and six failed routes. Database pages, discovery metadata and primary assessments remain different source kinds. No failed acquisition is counted as acquired evidence.

~~~powershell
python -B downloads/download.py product-chain --dry-run
python -B EDA/scripts/notebook_support.py retail_collection --rebuild
python -B EDA/scripts/notebook_support.py reaction_health --rebuild
python -B EDA/scripts/notebook_support.py product_chain --rebuild --sample
python -B EDA/scripts/notebook_support.py product_chain --rebuild
python -B T1_Pipeline/products.py --chain health FP_90091003
python -B T1_Pipeline/products.py --chain compatibility PH_BONIDE_SULFUR_US FP_90045881 --crop orange
python -B T1_Pipeline/products.py --chain trace --product FP_175093 --fruit FP_13293397
~~~

The selector exposes source-qualified declarations, health, combinations and fruit traces; a retail orange identity does not prove it received the selected treatment. Sample exports use ten products and 45 pairs in a separate folder. Full reference records preserve family grain, units and source rows; document summaries preserve flattened-row counts and do not invent independent experiments or pair otherwise unpaired values.

Actual validation is recorded under `EDA/metadata/product_chain_review_2026-12-06.json` and beside the generated tables. Source fingerprints refuse stale exports. Charts render inline as SVG; no standalone chart duplicates are produced. Existing default and `--collection` selector modes are preserved. No risk score, safe-mixture verdict, farming recommendation or trained human-health model is claimed.


## Follow-up collection: 6 December 2026

Ten additional acquisition routes produced eight acquired source assets and two failed routes. The publisher HTML and official public PDF for the salicylic-acid study both returned HTTP403; primary web text was reviewed separately and is not counted as acquired bytes. The cumulative plan is 27 routes: 21 acquired and six failed. The [follow-up review inventory](<../../../research notes/catalogues/product_chain_followup_review.csv>) reconciles these routes, the web-only study and two unresolved searches. Original snapshots and earlier curated evidence rows are retained.

| Added evidence | Finding that can be used | Limit retained |
|---|---|---|
| [2009 imidacloprid human cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC2662424/) | Direct human ingestion evidence includes gastrointestinal/neurological symptoms, with serious respiratory or consciousness effects in some cases | Commercial-product ingestion is not dietary fruit exposure or a matched Emit foam formulation; blood concentration units are retained without deriving a dose-response table |
| [Later formulation-era cohort](https://pubmed.ncbi.nlm.nih.gov/32959700/) | Author abstract reports more serious outcomes in the later cohort; formulation and exposure amount matter | Abstract only. The earlier56-person comparator overlaps the2009 publication. Solvent composition and ingested quantity are competing explanations, not proof of chemical synergy |
| [2019 EFSA imidacloprid assessment](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009216/) | Crop/application-specific metabolism matters; parent-only enforcement and broader dietary residue definitions differ | Keep authority/date and metabolite basis; no current Singapore threshold or selected-fruit outcome is inferred |
| [2024 open-field tomato study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11011385/) | Reported initial imidacloprid residue0.75mg/kg; source-fitted half-life3.4days, k0.2013per day | One published aggregate residue point is added. No raw replicates/full time series reconstructed. Field protocol is in unacquired supplementS1; exact field formulation is unspecified. The printed p>=1.51 is flagged as impossible, not accepted as valid method-comparison evidence |
| [2021 salicylic-acid strawberry study](https://www.mdpi.com/2311-7524/7/10/400) | A Clery field study measured fruit quality/composition at picking after preharvest treatment | One year/cultivar; web-only source review. Its crop effects and introductory medicinal/safety statements do not establish a human benefit or Fruit Roids result |
| [2018 chitosan-oligosaccharide strawberry study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6121239/) | Defined oligomers applied during growth affected harvested-fruit quality endpoints | Oligomer grade is not a verified identity match for the blend's chitosan; antioxidant assays are not human outcomes; foliar solution and oral animal dose bases cannot be equated |
| [EPA2006 PBO mixture discussion](https://www3.epa.gov/pesticides/chem_search/reg_actions/reregistration/red_PC-067501_14-Jun-06.pdf) | Relevant biological-interaction context for Hi-Kil's declared pyrethrins/PBO combination | Physical PDFpage10 distinguishes insect enzyme inhibition, reviewed mammalian evidence and other-species uncertainty. No new reaction product, tested Hi-Kil effect or greater human toxicity is inferred |
| [Canada2023 PBO re-evaluation](https://www.canada.ca/en/health-canada/services/consumer-product-safety/reports-publications/pesticides-pest-management/decisions-updates/reevaluation-decision/2023/piperonyl-butoxide.html) | Health conclusions depend on prescribed use conditions and mitigation | Summary review, not an unconditional safety finding or Singapore edible-crop authorisation |
| [Emit Potion10 manufacturer page](https://www.emit.com.sg/emit-bedbug-potion-10-aerosol) | Same-named450mL product is described for indoor non-food areas | No independently matched barcode/label version or ingredient disclosure. Retail pest-category placement does not establish a growing-food use |

These additions are nine qualified case records, increasing the integrated case inventory from7to16 and product-context links from10to19. Residue observations increase from12to13 across two contexts. The original12citrus rows retain manual web-only provenance; the new tomato row is a manual transcription from an acquired, hash-verified article. Acquired original bytes and manually checked numeric transcription remain different validation claims. Product/declaration/CAS/pair counts and exact-product reaction/risk unknowns are unchanged.

Targeted Antslayer searches did not establish an exact primary ingredient source; adjacent brands and marketplace text are not borrowed to invent borax content. A new check of the metaldehyde/PBO abstract does not resolve the earlier test-material CAS discrepancy. Both remain open, without a universal absence claim. Postharvest coating/storage papers found during discovery were excluded from active crop evidence.

The missing links remain exact recipes, matched applications and fruit-part residues, compatible interaction experiments and applicable human exposure/endpoint evidence. A field-study half-life, improved fruit quality or a hospital poisoning series cannot by itself close the retail-product-to-fruit-to-human chain.


## Structured outcome extraction: 6 December 2026

The next pass reuses seven acquired source assets through an [eight-unit extraction plan](<../../../research notes/catalogues/product_chain_outcome_extraction_plan.csv>): six source tables and two reviewed narrative units. Raw files, earlier curated cases and the thirteen point-level fruit-residue records are retained. This is deeper extraction from existing evidence, not seven newly acquired studies or a new causal model.

| Output | Full extraction | Grain and interpretation |
|---|---|---|
| `crop_residue_rows.csv` | 83 crop/region summary rows | Imidacloprid and metaldehyde source rows; crop recommendations/extrapolations are not necessarily the crops actually tested |
| `crop_residue_series.csv` | 187 source series | Parent/enforcement (`Mo`) and broader dietary-assessment (`RA`) definitions stay separate; 33 series repeat an identical text signature, which does not establish trial identity |
| `crop_residue_tokens.csv` | 929 original list entries | 647 exact-value entries, 254 below-limit entries and 28 source-missing entries. Multiplicities remain attached to one token; no synthetic individual trials or zero-filled nondetects |
| `crop_metabolism_contexts.csv` | Nine source rows | Eight protocol contexts and one explicitly missing miscellaneous-crop row; preserve radiolabel, application and sampling text, including weeks versus days. These are not concentration results |
| `human_clinical_outcomes.csv` | 15 reviewed observations | Hospital cohort counts/percentages with their populations and overlapping earlier comparator; no patient-level dataset, incidence estimate or fruit exposure |
| `animal_toxicology.csv` | Two authority-assessed rat endpoints | Dimethoate and omethoate inhalation LC50 values retain original air units, duration and whole-body versus nose-only protocols; no direct human or food-threshold conversion |
| `harvest_composition.csv` | 14 harvested-fruit/context records | Chitosan-oligosaccharide and water-control strawberry table: sample mass, extract quantity and five cell-wall fractions per treatment. Source means, SD and significance marks retained |
| `field_model_parameters.csv` | 14 reported parameters | Tomato study's fitted coefficients, half-lives and historical MRL-based intervals; comparator dinotefuran is not added to the retail ingredient inventory |
| `outcome_source_cells.csv` | 750 physical source cells | Original text, row/column origins, spans and inline markup, tied to acquired-original hashes; expanded table positions do not duplicate physical cells |

The [EFSA imidacloprid assessment](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009216/), Appendix B.1.2.1, supplies the large crop summary. The [metaldehyde assessment](https://pmc.ncbi.nlm.nih.gov/articles/PMC9989850/) supplies additional crop-residue and primary-crop metabolism tables; the exact acquired source URL remains authoritative in the acquisition manifest. Source comments retain actual tested crops, extrapolation, region, GAP qualification, tentative proposals and assessment vintage. Summary harvest stage remains unresolved, and MRL proposals remain regulatory context rather than harm thresholds or current legal-use certification. Source list repetitions must not inflate independent experimental coverage or be pooled into a residue distribution across crops.

The [human review table](<../../../research notes/notes/product_chain_human_outcomes_review.csv>) uses short checked anchors in the 2009 primary article's Results/Abstract and the later author's abstract. Reviewed values and reported zeros stay distinct from missing data. Later reported percentages are not inverted into patient counts; the earlier comparator is not counted as a second independent cohort. The 2009 paper's LC Events table is an analytical-method table, excluded from clinical outcomes.

The strawberry table concerns crude cell-wall composition. Its 5 g fresh-weight entry is sample mass, not five biological replicates. Percentages are not converted into dietary fibre per serving, and chemical elicitor effects do not establish human-health benefits or a Fruit Roids formulation outcome. Primer tables and laboratory reagents are not turned into crop-treatment ingredients.

The selector's existing `--chain health PRODUCT_ID` and `--chain food-effects PRODUCT_ID` commands now include bounded structured previews and full record counts. Exact declared CAS links remain ingredient-reference links; omethoate reaches a dimethoate product only through the existing reviewed transformation record RH011. The chitosan-oligomer association retains its material-grade limitation. No new exact commercial-product effect, safe mixture or fruit-to-human risk prediction is inferred.

The sample contains representative import, censored, missing and extrapolated rows: twelve crop-summary rows and 188 list tokens. Sample identities and values are a subset of the full extraction. All eight extraction units reconcile; strict table dimensions/headers, required narrative anchors and original source hashes fail on drift. Unparsed expressions would be quarantined explicitly; the full reviewed lists contain none in this pass. Charts remain inline, with clinical counts, residue reporting states and cell-wall composition presented separately.

## Additional linked datasets, 6 December 2026

The separate [linked-dataset pass](LINKED_DATASET_FINDINGS.md) adds actual CPDat, ToxRefDB, selected ToxValDB, USDA PDP and Rhea/ChEBI files and a CSV/SQLite reference graph. It reuses this notebook's qualified outcomes and checks their destination IDs. External product formulations, food monitoring and biochemical reaction candidates remain distinct from exact commercial-product, preharvest crop and human outcomes. The original source-review table above describes this chain pass; the new manifest establishes later acquisition.
