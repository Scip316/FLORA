# T1 source review: mixtures, food interactions and banana research

Historical source review supporting the current chemical-to-human-health phase and later product/crop integration. The [current T1 research/source policy](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy) uses manufacturer labels and traceable online/video usage baselines. The source-review observations below remain historical; registered-label acquisition is an optional reference route, not a current entry requirement.

Reviewed: 30 November 2026. Scope: the five user-supplied GitHub links, selected related repositories, authoritative databases and supporting papers. This is an initial source and applicability review, not an exhaustive systematic review, code audit or validated FLORA assessment. Repositories were reviewed through their published descriptions and documentation; code was not executed and full datasets were not imported.

Repository status reconciled: 2 December 2026. This document preserves the initial reviews and additional source findings below. The [maintained findings](../reports/README.md) and [filterable database catalogue](<../../../research notes/catalogues/database_catalog.csv>) record subsequent acquisition and analysis; the initial access descriptions do not override those results.

## Findings against the four requested needs

| Need | Strong initial matches | What remains unresolved |
|---|---|---|
| Product A with B and C | NOAA CAMEO reactivity screening; EPA ToxCast mixture experiments/models; MixtureTox pesticide-mixture study; MCRA exposure/risk models | Exact commercial formulations, doses, conditions and whole-mixture evidence for a particular banana application |
| Substances interacting with food or growing conditions | Banana field trials on pesticide/nutrient combinations, organic amendments/Mg and N/K fertigation; USDA residue monitoring | Transferability across cultivars, sites, growth stages and application histories; direct chemical reactions versus crop responses |
| Existing correlations or relationships | CTD curated/inferred biological relationships; banana trial tables/regressions; sample-level residue records; Cornell microbial datasets | A relationship or co-occurrence is not automatically a causal interaction or a human-health risk |
| Research supporting claims | Specific primary studies and EFSA mixture methodology listed below | Each claim still needs matching participants, conditions, endpoint and evidence strength |

No universal, ready-made database answering arbitrary PA + PB + PC interactions on bananas was identified in this review. The proposed FLORA approach is to link complementary sources and preserve the type and limits of each finding. This is an assessment of the reviewed sources, not proof that no such database exists anywhere.

## 1 Review of the five supplied links

| Supplied source | Observed scope | FLORA decision |
|---|---|---|
| [Computational-toxicology topic](https://github.com/topics/computational-toxicology) | Discovery page containing toxicity tools, API wrappers, biological modelling and dataset mirrors | Use to discover tools. A topic tag or wrapper does not validate its models or provide product-combination evidence. Prefer primary EPA sources for EPA datasets. |
| [Hazardous-substances topic](https://github.com/topics/hazardous-substances) | The returned listing included [HazardSafe-KG](https://github.com/kanhaiya-gupta/HazardSafe-KG), a hazardous-document knowledge-graph/RAG project | Potential document organisation reference; not an established food-mixture interaction database. |
| [Food-safety topic](https://github.com/topics/food-safety) | Broad coverage, including traceability, labelling, microbiology and chemical-contact tools | Select by actual endpoint. SFPPy is relevant to packaging migration; food-safety labelling alone does not imply fertiliser or pesticide-mixture coverage. |
| [Cornell Food Safety ML organisation](https://github.com/Cornell-Food-Safety-ML-Repository) | Its notice says this GitHub organisation is no longer maintained and points to [Food AI Nexus](https://huggingface.co/food-ai-nexus) | Follow the maintained destination. Its catalogue includes agricultural water, soil/pathogen transfer, microbial surveillance and other food-safety data. Useful for environmental/microbial associations, not a general chemical-reaction table. |
| [AI Institute Food Safety Datasets](https://github.com/AI-Institute-Food-Systems/Food_Safety_Datasets) | Meta-repository linking projects on soil Listeria, poultry pathogens and agricultural-water contamination | Useful catalogue and metadata examples. The meta-repository advertises Apache-2.0; inspect each linked dataset's own terms and scope before reuse. |

These were discovery-page and selected-resource reviews, not reviews of every repository carrying the topic tags. Topic listings change over time; repository counts and star counts are not selection criteria.

## 2 Substance combinations: strongest tool and dataset candidates

### NOAA CAMEO Chemicals: contact/reactivity screening

[Official database](https://cameochemicals.noaa.gov/) and [reactive-group documentation](https://cameochemicals.noaa.gov/browse/react).

CAMEO provides hazardous-material information and predictions of hazards when a collection of chemicals is mixed. Reactive-group assignments underpin its screening. This makes it relevant to the question of possible contact hazards between known ingredients.

Use in FLORA: a candidate screening reference for contact between ingredients, retaining whether a finding is a prediction and its applicable conditions. Its emergency-response focus does not establish dietary risk, actual reaction extent, crop-specific residues or compatibility of undisclosed commercial formulations. A collection of chemicals must not be interpreted as experimentally validated higher-order mixture chemistry. No bulk export/API integration was verified here.

### EPA CompTox-ToxCast-mixtures: observed mixture responses and reusable analysis

[Repository](https://github.com/USEPA/CompTox-ToxCast-mixtures) and [2025 paper](https://www.sciencedirect.com/science/article/abs/pii/S2468111325000362), DOI: 10.1016/j.comtox.2025.100376.

The repository supplies input/output data and R analysis for comparing observed mixture concentration-response data with concentration-addition, independent-action and most-potent-component models. The paper examines binary mixtures using in-vitro bioactivity data.

Use in FLORA: a strong candidate reference for distinguishing measured mixture effects from modelled expectations and preserving uncertainty. It is not banana field data, a reaction-product predictor or evidence that every three-product combination is covered. Inspect endpoints, concentrations, input schemas and reuse terms before adoption; no execution or full data validation was performed.

### MixtureTox: pesticide-mixture experimental case study

[Repository](https://github.com/mesnage/MixtureTox) and [peer-reviewed 2021 paper](https://www.nature.com/articles/s42003-021-01990-w), DOI: 10.1038/s42003-021-01990-w.

Code and data accompany a rat study of six pesticides: azoxystrobin, boscalid, chlorpyrifos, glyphosate, imidacloprid and thiabendazole. The repository links analysis and external omics accessions.

Use in FLORA: a whole-mixture study and reproducibility reference. Read the final paper rather than relying only on the older preprint citation in the README. Effects of the tested mixture cannot identify which pair caused an effect, establish synergy without an appropriate comparison, prove a new reaction product, or establish human risk from a banana.

### MCRA Core: multi-chemical exposure and risk modelling

[Repository](https://github.com/rivm-syso/mcra-core), [official platform](https://mcra.rivm.nl/mcra/), and [core/CLI documentation](https://mcra.rivm.nl/documentation/10.0.1/introduction/mcra-web-and-core/index.html).

MCRA provides open-source models and a CLI for exposure, hazard and risk assessment. The core is GPL-3.0 and is based on .NET rather than a native Python library; the hosted platform requires an account.

Use in FLORA: assess its data contracts and supported methods before building equivalent cumulative-exposure calculations. It requires appropriate consumption, concentration and hazard inputs; it is not a catalogue of all possible chemical reactions. Integration suitability remains untested.

### mixtox: concentration-response and mixture reference models

[Repository](https://github.com/ichxw/mixtox).

R package implementing dose-response fitting and concentration-addition/independent-action reference models; README declares GPL-2. Useful methodological reference where suitable response data exist. It cannot establish a reaction or toxicity from product names alone. Verify package availability and maintenance before adoption; no installation was attempted.

## 3 Existing databases and associations

| Resource | Available evidence and access | Appropriate use and limitation |
|---|---|---|
| [EFSA OpenFoodTox](https://www.efsa.europa.eu/en/data-report/chemical-hazards-database-openfoodtox) and [versioned 3.0 download](https://zenodo.org/records/19388272) | Structured substance hazard records, reference points/values and links to assessments; Excel and IUCLID exports | Strong initial hazard reference. Individual-substance records do not constitute a complete combination-interaction table. Follow the original assessment if it conflicts with a summary. |
| [EPA CTX APIs](https://comptox.epa.gov/ctx-api/docs/) and [official Python wrapper](https://github.com/USEPA/ctx-python) | Chemical identity, hazard, bioactivity and exposure access; the wrapper documents an API-key requirement | Candidate route for identifier matching and retrieving source-specific data. Not automatic evidence for PA/PB compatibility or a complete product label. |
| [Comparative Toxicogenomics Database](https://ctdbase.org/) and [database update paper](https://doi.org/10.1093/nar/gkag1041) | Curated chemical-gene/phenotype/disease relationships and inferred associations; current documentation describes exposure-concentration curation | Useful existing relationships and mechanistic leads. Preserve curated versus inferred status, organism and concentration. Gene-mediated associations are not chemical-mixing reactions or proof of disease causation. The update is titled 2027 but was available online at this review date. |
| [USDA Pesticide Data Program](https://www.ams.usda.gov/datasets/pdp) and [search/export guide](https://www.ams.usda.gov/sites/default/files/media/PDPSearchAppUserGuide.pdf) | Measured food-residue records; search and Excel/CSV export by commodity, pesticide, year and other fields | Candidate for sample-level co-occurrence and residue distributions. Verify banana/year coverage and sample-preparation details before extraction. Co-detection alone does not prove interaction; monitoring does not reconstruct farm application history. |
| [Hertfordshire PPDB and related databases](https://sitem.herts.ac.uk/aeru/asdb/) and [product-formulation relationship](https://aeru.herts.ac.uk/aeru/pfc/ppdb-pfc.htm) | Active-substance properties, fate, toxicity, metabolites and a developing product-formulation catalogue | Useful to connect ingredients, formulations and persistence evidence. Coverage of a product's entire composition must be checked; do not infer undisclosed ingredients. |
| [Food AI Nexus](https://huggingface.co/food-ai-nexus) | Catalogue of food-safety datasets, including agricultural-water contamination and soil-to-cucumber microbial transfer | Candidate environmental/pathogen association data for broader T1 scope. These examples are not banana chemical-mixture datasets. Individual dataset-file inspection remains pending. |

Reuse conditions observed: the OpenFoodTox 3.0 Zenodo record lists CC BY-ND 4.0; review the permitted use before redistributing a transformed export. PPDB/PFC describe free web access but licensed bulk/offline/software use. CTD's update states that commercial downloading requires a licence. Code licences and linked data licences must be checked separately. No restricted bulk data was copied during this review.

## 4 Banana-specific papers and claims they can support

### A. Pesticide and crop-nutrition combinations

Bukomeko et al. (2023), [Evaluating combined effects of pesticide and crop nutrition (with N, P, K and Si) on weevil damage in East African Highland Bananas](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0282493). DOI: 10.1371/journal.pone.0282493.

Two Ugandan field experiments evaluate insecticide/nutrient treatments and weevil damage. This supports recording combined farming inputs, nutrient availability, location and pest outcomes. It does not establish a toxic mixing reaction or consumer harm. The paper provides a [Wageningen data-location link](https://models.pps.wur.nl/effect-nitrogen-potassium-and-silicon-weevil-damage-east-african-highland-banana); that destination timed out during this review, so raw-data access remains unverified. The article is CC BY.

### B. Soil amendments, magnesium and end-product quality

Zhang et al. (2020), [Organic fertilizer application and Mg fertilizer promote banana yield and quality in an Udic Ferralsol](https://pmc.ncbi.nlm.nih.gov/articles/PMC7080258/). DOI: 10.1371/journal.pone.0230593.

A field study in Guangxi, China links amendment treatments, nutrient status, yield and quality. The paper provides tables, regressions and supplementary material, and states that relevant data are within the article and supporting files. This is a strong initial extraction candidate for growth conditions, input composition and end-product observations. Preserve treatment/site details; the findings are not universal recommendations or evidence of human toxicity.

### C. Nitrogen/potassium fertigation and banana outcomes

Kumar et al. (2020), [Effect of nitrogen and potassium fertigation on growth, yield, quality and nutrient use efficiency of banana under subtropics](https://journal.iahs.org.in/index.php/ijh/article/view/2286). DOI: 10.5958/0974-0112.2020.00034.1.

The study addresses fertiliser dose/scheduling and banana outcomes under a specified subtropical context. Its journal page lists a PDF and CC BY-SA 4.0 terms. Use for dose, schedule, cultivar and outcome extraction after checking the full tables and units. It is not evidence that N/K contact creates a toxic substance.

## 5 Additional papers supporting interaction assessment

### A documented food-ingredient reaction example

Gardner and Lawrence (1993), [Benzene production from decarboxylation of benzoic acid in the presence of ascorbic acid and a transition-metal catalyst](https://pubs.acs.org/doi/abs/10.1021/jf00029a001). DOI: 10.1021/jf00029a001. Publisher metadata was verified; full text was not accessible here.

The [FDA's primary account](https://www.fda.gov/food/environmental-contaminants-food/questions-and-answers-occurrence-benzene-soft-drinks-and-other-beverages) explains that low levels of benzene can form in some beverages containing benzoate salts and vitamin C, with heat and light affecting formation. This is a concrete reason to model ingredients, food matrix and conditions together. It does not establish that the same reaction occurs on bananas or that the presence of both ingredients proves a harmful exposure. FDA's survey also distinguishes measured levels from a general hazard statement.

### Biological mixture effects versus individual chemicals

Mesnage et al. (2021), [Multi-omics phenotyping of the gut-liver axis reveals metabolic perturbations from a low-dose pesticide mixture in rats](https://www.nature.com/articles/s42003-021-01990-w). DOI: 10.1038/s42003-021-01990-w.

The tested six-pesticide exposure produced molecular/metabolic findings that routine measures did not capture in the same way. Supports retaining the assay, dose, species and endpoint, and investigating mixtures rather than assuming individual results answer every combination question. It does not prove synergy, cancer, human disease or a banana-specific exposure scenario.

### Reference models benchmarked against mixture experiments

Broughton et al. (2025), [Development of mathematical new approach methods to assess chemical mixtures](https://www.sciencedirect.com/science/article/abs/pii/S2468111325000362). DOI: 10.1016/j.comtox.2025.100376.

Publisher abstract/highlights and the linked EPA repository support considering reference models and model uncertainty for mixture bioactivity. Full article and data reproduction were not completed here. A binary-mixture benchmark is not validation for arbitrary ternary food formulations.

### Assessment framework

EFSA Scientific Committee (2019), [Guidance on harmonised methodologies for human health, animal health and ecological risk assessment of combined exposure to multiple chemicals](https://efsa.onlinelibrary.wiley.com/doi/full/10.2903/j.efsa.2019.5634). DOI: 10.2903/j.efsa.2019.5634.

Methodological guidance, rather than a new banana experiment. Supports explicit problem formulation, whole-mixture/component approaches, exposure, hazard, risk and uncertainty. Combining individually tested chemicals does not by itself demonstrate synergy; observed and modelled effects need an appropriate comparison.

## 6 Other repositories worth retaining, with lower initial priority

- [SFPPy](https://github.com/ovitrac/SFPPy): Python food-packaging migration models; MIT code licence. Relevant to packaging-to-food chemical transfer if that scope is selected, not a banana fertiliser-interaction database.
- [Wageningen chemical food-safety hazard extraction](https://github.com/WFSRDataScience/LLMForChemicalFoodSafetyHazardExtraction): code/data for literature extraction; [authors' paper/preprint](https://arxiv.org/abs/2405.15787). Candidate research-assistance reference with human source checking. Extracted statements are not newly validated toxicological evidence.
- [CheMixHub](https://github.com/chemcognition-lab/chemixhub): chemical-mixture property datasets and benchmarks, including solubility, transport and other physical/perceptual properties. Useful data representation reference; those endpoints do not establish food-mixture toxicity. Inspect each upstream dataset's terms and task before use.

## Current evidence integration

The original scientific batch and current notebook analyses are acquired and executable. PANORAMIX DB001 has 80,738 response rows across eight assay sheets, 823 endpoint/chemical/unit groups, 29 defined mixtures and 696 component rows. The EPA DB004 acquisition contains mixture inputs, not experimental outcome labels. NRCB DB012 is an acquired calculator with six cultivar sheets and 90 formula cells, not an observed application or health-outcome dataset. See the [maintained acquired-data findings](../reports/ACQUIRED_DATA_FINDINGS.md).

Retain chemical identity, route, dose, duration, matrix, measured endpoint, source locator and uncertainty. The first [quantitative malathion/malaoxon AChE case](../reports/MALATHION_MALAOXON_FINDINGS.md) is complete; the [work plan](../../TODO.md) owns priorities. Biological mixture responses, direct reactions, crop responses, co-occurrence and model predictions remain separate evidence types.

## Additional source findings and research patterns

These source reviews retain their recorded access depth and study dates; they are not new live access checks.

### a study actually tests a three-pesticide combination

**Source:** Ma et al. (2026), [Embryotoxicity of pyrethroid insecticides and their mixtures in a human induced pluripotent stem cell-based model in vitro](https://link.springer.com/article/10.1007/s00204-026-04448-2), DOI 10.1007/s00204-026-04448-2.

The study tests alpha-cypermethrin, deltamethrin and etofenprox individually and as three-component mixtures at two compositions. The reported mixture response follows concentration addition in the studied assay. This supplies a concrete A+B+C example, not a universal compatibility rule or proof that the chemicals form a new toxin on bananas.

**Limits/access:** In-vitro developmental endpoint, not measured banana exposure. Transcriptomic analysis is exploratory with one biological replicate per treatment. A supplementary XLSX is linked; the data statement says datasets are available on reasonable request. No author was contacted.

### real-life mixture effects and risk conclusions must be retained together

**Source:** Escher et al. (2026), [In Vitro Bioassay Evidence for Chemical Mixture Propagation from the Environment to Humans](https://doi.org/10.1021/acs.est.6c00908), with [project-hosted article PDF](https://panoramix-h2020.eu/wp-content/uploads/2026/06/2026-Escher-et-al.-ChemMix-in-press.pdf).

The paper compares extracts from representative but unpaired environmental, food and human matrices. Designed mixtures of quantified chemicals explain only part of measured bioactivity. Its preliminary assessment indicates no immediate health risk at the average contamination levels studied, while identifying remaining mixture questions. Preserve this qualification alongside bioactivity findings.

**Limits/access:** Not a paired tracking study of one farm-to-consumer chain; not banana-specific. The paper links concentration-response data at [Zenodo](https://doi.org/10.5281/zenodo.20402074) and raw assay/mixture XLSX supplements (DB020). Archive access remains unverified; avoid duplicate-counting experiments shared with DB001.

### EuroMix - probabilistic mixture exposure and assessment

[Completed-project reporting](https://cordis.europa.eu/project/id/633172/reporting), grant 633172, project 2015-2019.

[Deliverable 6.4](https://research.wur.nl/en/publications/the-euromix-toolbox-of-models-and-data-to-support-chemical-mixtur/) describes a toolbox plus project data repository (DB016). [Handbook 8.3](https://zenodo.org/records/3560720), DOI 10.5281/zenodo.3560720, explains component-based assessment, dose addition, relative potency, probabilistic dietary exposure and uncertainty, with illustrative material.

Research use: learn how to select relevant chemicals, specify data needs and compare exposure scenarios before choosing a calculation method. Present-day repository exports still require checking. The [CORDIS results page](https://cordis.europa.eu/project/id/633172/results) is an index of additional deliverables; descriptions of planned work are not independently verified outcomes.

### EDC-MixRisk - connect observed associations to experimental mixtures

[Completed-project reporting](https://cordis.europa.eu/project/id/634880/reporting), grant 634880, project 2015-2019.

The report describes using cohort exposure/outcome associations to select mixture components and ratios, then testing reconstructed mixtures in experimental systems. Useful as a research-design example for keeping statistical association and experimental support linked but distinct.

Supporting publication: Caporale et al. (2022), [From cohorts to molecules: Adverse impacts of endocrine disrupting mixtures](https://pubmed.ncbi.nlm.nih.gov/35175820/), DOI 10.1126/science.abe8244. Indexed abstract reviewed; publisher full text was blocked. These human/environmental mixtures do not establish a banana-specific exposure or chemical reaction.
