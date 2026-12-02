# Chemicals, food changes and human health: focused research notes

Repository status reconciled: 2 December 2026. Source review date remains unchanged.

This is an earlier pathway/source review, retained to support current chemical-to-health research and later product/crop integration. Post-harvest food-contact, processing and preparation sections are background. See the [current T1 contract](../../specifications/T1_FOOD_ASSESSMENT.md).

[Research hub](../README.md) | [Source-linked study notes](<../../../research notes/notes/chemical_food_notes.csv>) | [Research catalogue](<../../../research notes/catalogues/research_catalog.xlsx>)

**Reviewed:** 30 November 2026. **Stage:** research/findings. The question at that review date was how chemicals reach or change food and what risks exposure may bring to people. Fruits and vegetables are the main crop scope; banana remains a sample case.

This pass adds **15 data resources (DB086-DB100)**, **31 independent research records (RS071-RS101)**, **15 file routes** and **22 qualitative study notes**. Earlier material remains available. These notes paraphrase source findings at the recorded review depth; they are not a harmonised observation dataset or our own risk assessment. No raw scientific file was acquired in that discovery pass; later acquisitions and EDA are recorded in separate manifests and dated reports.

## Follow the exposure pathway

| Stage | Questions and records to collect |
|---|---|
| Source | Which named product, active ingredient, coformulant, fertiliser constituent, contaminant or food-contact material? What formulation, version and quantity basis? |
| Entry into food | Application, irrigation, soil uptake, deposition, processing water, equipment or packaging migration? What was actually measured in the edible part? |
| Change within food | Surface retention, penetration, transport, metabolism, degradation, binding, heating or reaction products? Were parent compounds and metabolites both sought? |
| Consumption and internal exposure | Which food form and amount, how often, and which population? What survives digestion, is absorbed, metabolised or excreted? |
| Health outcome | Which endpoint, species/cell system, dose, duration and route? Are the human data intervention, observational or modelled? |
| Remaining uncertainty | Which stages are measured, inferred, modelled or absent? What did the study fail to detect, and what was outside its analytical scope? |

Keep linked stages available without pretending one study established the entire pathway. A product's ingredient percentage, a residue in mg/kg food and a urinary biomarker concentration are different quantities. Application amount cannot fill in a missing food-residue value. A plant-growth response cannot substitute for a human-health endpoint.

## Findings worth following

| Chemical/pathway | What the sources add | What remains unresolved |
|---|---|---|
| Pesticides on apples | The [2017 washing experiment](https://doi.org/10.1021/acs.jafc.7b03118) distinguishes surface removal from penetration into peel; the two pesticides behaved differently (RS091, FN001). | Controlled application and washing results do not supply a universal removal percentage or consumer-health conclusion. |
| Formulation and analysis | An [apple/surfactant experiment](https://www.sciencedirect.com/science/article/abs/pii/S138614252300639X) reports changes in pesticide SERS signals (RS092, FN002). | Establish whether a signal change reflects measurement conditions, actual residue amount or both before interpreting exposure. |
| Recycled water and biosolids | A [2025 field-vegetable study](https://www.sciencedirect.com/science/article/pii/S0160412025002971) adds input/crop observations, including short-chain PFAS not detected in the vegetable samples described by its abstract (DB092, RS078). | Full methods, limits and original files require access. Chemicals in an input are not automatically demonstrated in edible tissue. |
| Plant metabolism | A [lamotrigine study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11137871/) tracks parent/metabolite distributions and identification confidence in cucumber plants (DB093, RS079). | The examined roots/stems/leaves/sap do not establish cucumber-fruit concentrations; tentative metabolites remain semiquantitative. |
| Crop contamination without obvious injury | A [lettuce carbamazepine experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12297975/) includes uptake and growth measurements across doses (DB094, RS080). | High experimental doses, tissue units and reported non-zero control-group values need QA/QC review. Healthy appearance alone is not a residue test. |
| Soil context | A [lettuce/compost study](https://www.sciencedirect.com/science/article/pii/S0160412024002010) reports reduced PFAS uptake under its amendment conditions (RS082). | This is a conditional experiment, not a universal treatment or proof of reduced human disease. |
| Contaminated-site crops | A [Changshu crop/soil study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11054258/) measured PFAS and used dietary assumptions to estimate risk (DB100, RS083). | Local occurrence and author-modelled exposure do not establish market-wide prevalence or observed disease. Verify moisture conversions and reference values. |
| Plant toxicity | A [PFOA vegetable experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917592/) investigated physiology and oxidative damage in lettuce, radish and carrot (RS084). | Experimental plant-dose responses require a separate link to human food exposure. |
| Food-contact migration | [FCCmigex](https://foodpackagingforum.org/resources/databases/fccmigex) maps studies of chemicals migrating or extracted from food-contact materials (DB086, RS085). | Food, simulant and extraction measurements must remain distinct. The associated S112 download is an identifier list, not a full concentration table. |
| Food-contact chemicals in people | [FCChumon](https://foodpackagingforum.org/resources/databases/fcchumon) points to human detection studies (DB088, RS087). | Its dashboard has no concentrations or detection frequencies. Presence does not identify packaging as the exposure source or establish an adverse effect. |

## Human exposure and risk research

### Pesticides: occurrence, cumulative assessment and human studies

The [2024 EU monitoring report, published in 2026](https://doi.org/10.2903/j.efsa.2026.10054), supplies an updated exposure-assessment route (RS071; existing DB009). Retain its low estimated consumer-risk conclusion for the tested foods alongside the residue findings. Its monitoring scope, sample design and uncertainties still matter.

The [EFSA thyroid update](https://doi.org/10.2903/j.efsa.2024.8672) and cumulative assessments for [chronic thyroid effects](https://doi.org/10.2903/j.efsa.2020.6088) and [acute nervous-system effects](https://doi.org/10.2903/j.efsa.2020.6087) provide concrete mixture-assessment research (RS072-RS074). Grouping by an endpoint is different from demonstrating a new reaction product or synergy. Preserve the historical exposure inputs and the assessments' qualified conclusions; do not apply them indiscriminately to every mixture.

Dietary intervention studies add a different part of the pathway: [children/adults](https://pubmed.ncbi.nlm.nih.gov/30765100/), [young children](https://pubmed.ncbi.nlm.nih.gov/25861095/) and a [24-week produce trial in pregnancy](https://pubmed.ncbi.nlm.nih.gov/31324402/) measured pesticide biomarkers (RS093-RS095). Keep analytes with no significant change as well as reductions. These exposure studies do not demonstrate reduced cancer incidence or improved pregnancy outcomes.

The [CHAMACOS cohort paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3237357/) supplies a human neurodevelopment endpoint (RS097). Its observational agricultural-community design, nonspecific metabolites, potential confounding and multiple exposure routes remain attached. It does not isolate a causal effect from eating a particular fruit.

[Simultaneous pesticide/mycotoxin monitoring](https://pubmed.ncbi.nlm.nih.gov/38599273/) broadens the co-exposure stream (RS098). Detecting several chemicals together identifies a combination to investigate; it does not demonstrate a combined adverse effect.

### Persistent chemicals and metals

The [EFSA food-PFAS assessment](https://doi.org/10.2903/j.efsa.2020.6223) connects dietary exposure with immune-response evidence for its four-compound group (RS075). Preserve which PFAS were assessed; a group guidance value cannot automatically be assigned to every fluorinated substance.

The [inorganic-arsenic assessment](https://doi.org/10.2903/j.efsa.2024.8488) makes chemical speciation important (RS076). A total-arsenic result cannot automatically supply inorganic-arsenic exposure. [FDA cadmium material](https://www.fda.gov/food/environmental-contaminants-food/cadmium-food-and-foodwares) adds bone/kidney endpoint context (RS077). Actual food concentration, intake and exposure duration still need to be established.

The [ANSES EAT3 report](https://www.anses.fr/system/files/ERCA2019-SA-0010-RA-2.pdf) measures foods prepared as consumed and combines occurrence with consumption data (RS089). Its first volume covers acrylamide and selected metals. The report describes later release of the complete analytical dataset; a report being accessible is not the same as that raw dataset having been acquired.

### Packaging, processing contact and scientific disagreement

[FCCdb](https://zenodo.org/records/4296944) adds intentionally used chemical identities and selected hazard information (DB087, RS086). It complements migration studies but does not show what migrated from a particular package into a particular food.

Keep both the [EFSA BPA assessment](https://doi.org/10.2903/j.efsa.2023.6857) and [BfR's diverging assessment](https://zenodo.org/records/8340281) (RS088, RS101). They differ over critical-endpoint interpretation and derivation of a guidance value. Record the authority, date, endpoint, units and exposure-data needs; this collection does not choose one value as an automatic application rule. The BfR public record is readable while its hosted files are restricted.

## Newly identified data routes

| Resource | Useful content | Access/fit limit |
|---|---|---|
| DB089: [CANLINE](https://open.canada.ca/data/en/dataset/01c12f93-d14c-4005-b671-e40030a3aa2c) | Canadian chemical food-surveillance discovery. | Export and crop-level coverage still need inspection. |
| DB090: [UK HSE data](https://www.data.gov.uk/dataset/5d5028ef-9918-4ab7-8755-81f3ad06f308/pesticide-residues-in-food) | ODS sample-level detections, origin and testing-scope summaries. | Initial discovery route returned 403; the UK workbook was subsequently acquired and analysed. Sample and summary tables have different grains. |
| DB091: [ANSES total-diet files](https://www.anses.fr/fr/article/les-etudes-de-lalimentation-totale-eat) | Legacy BPA workbook and exposure annex; EAT3 report route. | Keep study generations and occurrence/exposure tables separate. |
| DB096: [BfR MEAL](https://www.bfr.bund.de/forschung/forschungsfelder/forschung-zu-expositionsschaetzung/meal-studie/) | Prepared-food occurrence workbooks, including arsenic and cadmium. | The files were subsequently acquired and profiled in EDA; pooling and chemical species still require applicability checks. |
| DB097: [FDA FY2024 regulatory monitoring](https://www.fda.gov/food/pesticides/pesticide-residue-monitoring-report-and-data-fy-2024) | Analytical TXT archive, chemical/product codes and method scope. | Read the manual; this is separate from USDA PDP and excludes TDS rows according to FDA. |
| DB098: [CFIA targeted produce survey](https://open.canada.ca/data/en/dataset/33cebf9e-c10c-437e-bea4-8080ec1a89c5) | CSV route for fresh-fruit/vegetable pesticide results. | 2009-2010 samples despite recent catalogue metadata; live landing page returned 403. |
| DB099: [California DPR](https://www.cdpr.ca.gov/report/2023-california-pesticide-residue-monitoring-program-report/) | Annual residue-data XLSX and programme report. | Source-specific monitoring EDA was subsequently completed; retain its sample/matrix definitions and programme limitations. |

DB095 is deliberately labelled as related feed-crop/animal-food pathway context, rather than direct fruit/vegetable evidence. Request-only study data and provisional access leads are also labelled in the catalogue; they are not counted as downloaded datasets.

## Collection considerations from this earlier review

- Prioritise named agricultural ingredients/coformulants, measured edible-part residues, metabolites and exposure-relevant health endpoints.
- Inspect a small sample of monitoring/codebook and prepared-food files before bulk acquisition; keep analytical coverage and non-detection qualifiers.
- Look for studies measuring mixtures under realistic crop/application/residue-contact conditions, including no-effect and contradictory results.
- Seek matched concentration, food-intake and health-endpoint context without silently joining incompatible units, populations or studies.
- Verify tentative compound identities, chemical species, tissue units, controls and source-file versions before extracting quantitative observations.
- Keep useful independent research even if it supplies only one stage of the pathway. Acquired-batch EDA and evidence consolidation were subsequently completed. The first [chemical-health coverage EDA](../reports/CHEMICAL_HEALTH_FINDINGS.md) is complete. A separate [quantitative malathion/malaoxon AChE case](../reports/MALATHION_MALAOXON_FINDINGS.md) now supplies a bounded assay-response prototype. Validated human-risk calculations remain pending.
