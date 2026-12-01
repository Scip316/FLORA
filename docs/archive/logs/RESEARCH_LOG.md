# FLORA research and findings log

> Dated research history. Counts, access notes and proposed work describe their individual entries; later milestones supersede earlier implementation/status statements. See [current work](../../TODO.md).

## 1 December 2026: pre-harvest catalogue, reaction and hazard EDA

Completed the first six-outcome planting-to-harvest research batch; see the [findings report](../../research/reports/PREHARVEST_CATALOGUE_EDA_2026-12-01.md). Reviewed online product/reactivity/health sources and acquired 14/14 separate snapshots. Reused existing EPA/Taiwan datasets rather than duplicating earlier raw acquisition.

The full EDA screens 3,303 growth-period pesticide candidates from 19,629 all-sector EPA products, retains 3,958 active declarations / 464 PC codes and 291 co-declared pairs, and analyses 8,988 fertilisers / 33,818 component declarations. Exact-CAS matching retains 47 ambiguous codes and 99 absent crosswalk entries; 137 PC codes link to selected health-reference values. Eight products without ingredient exports, four unresolved pesticide percentages and 97 missing fertiliser values remain explicit.

Added three reviewed growth-period formulation records, nine label declarations, six condition-specific interaction records, nine route/product-specific hazard records and 252 source-line-linked aqueous/phase equations. NIOSH references, label restrictions, precipitation/speciation and consumer-risk questions remain distinct. Source-label use restrictions and unknown coformulants are retained. Original declared lexical amounts and units are preserved; nutrient fractions are not added to totals again.

Representative/full source validation and EDA passed; ten new offline regression cases cover data grain, missingness, scope and acquisition integrity. Complete CSVs, summary/validation/provenance, review workbook and figure are under new pre-harvest EDA paths. Existing source datasets, prior results and T1 executable behaviour are unchanged. No risk model was trained; product/application-to-harvest outcome links and applicability/model validation remain pending.

## 1 December 2026: planting-through-harvest scope and prevention priority

Active T1 conditions now run from planting through harvest, inclusive: plant type, farming method, location, soil/substrate, water, climate, products and application/interaction history. The purpose is to inform preventive cultivation choices. Post-harvest factors are excluded; washing varies by crop/product and method and must not define a baseline or generic reduction factor. This decision boundary does not establish that chemical concentrations are universally greatest before harvest.

Aligned the current specification, guides, workflow and lifecycle coverage classifications. All four curated orange scenarios are post-harvest and remain historical retrieval examples; reviewed growth-period scenarios, matched application-to-harvest outcomes, prototype stage applicability and endpoint validation remain pending. Existing scientific data, source identifiers, historical results and executable behaviour have not been relabelled or changed. Earlier entries describing a through-washing priority are historical, superseded by this entry and the current specification.

## 30 November 2026: parallel consolidation, manufacturer/study collection and first T1 prototype

The user authorised the next workstreams in parallel. Built validated linked T1 views, collected two reviewed citrus manufacturer products and their source-labelled method scenarios, and implemented a bounded terminal/Excel evidence-retrieval workflow. The [worked-case report](../reports/T1_ORANGE_PROTOTYPE_2026-11-30.md) links commands, inputs, output examples and remaining gaps. Orange is a worked case; broader EDA and crop coverage continue.

Consolidation retains 20,943 exact-positive measurements, 13,730 source units, 309 analyte labels / 181 unique reference matches, 254 original associations and 48 linked parent/metabolite rows. Stable IDs and all original source-column values are checked; origin and cluster evidence is carried forward without refitting. Generated tables and per-run assessments are under ignored `data/processed/`.

Curated records retain two products, four ingredient statements and four manufacturer-label scenarios. Deccozil's percentage basis and label/name/CAS equivalence remain unresolved; CitrusStor's explicit 22.8% w/w supports declared ingredient mass only for a known user-reported product mass. Undisclosed remainders are not identified coformulants. Three study records and 26 extracted measurements preserve matrix, treatment conditions, group/trial design and original qualifiers, including three printed zeros that are not treated as exact concentration zeros. Four additional PDFs have a separate manifest and reproducible supplemental downloader; the original 52-file manifest is preserved.

The prototype supports produce-only and crop/product selection, Excel input, label-method alternatives, optional mass overrides, monitoring findings, source-qualified study results and explicit gaps. The reviewed orange product case returns 216 observed records in four source/matrix/analyte groups, eight existing associations and a 17-sheet workbook. It flags the label CAS conflict, does not stack alternative methods, and does not apply study washing factors to monitoring values. Product-to-fruit concentration, clinical prediction, substitutions and T2 exchange remain pending.

Representative/full consolidation, CLI/Excel runs, targeted quantity/source/qualifier tests and supplemental immutable-download tests are completed. Earlier EDA results and raw source bytes are checked and preserved. Source fingerprints identify the exact consolidated/curated inputs used by each report. No inference from selected product to measured fruit concentration or human harm is invented.

## 30 November 2026: folder cleanup and documentation navigation

Retained the existing top-level structure and per-pass EDA folders. Moved five global metric/environment/completion JSON files into `EDA/metadata/`, the supplied Singapore PDF into `research notes/papers/`, and the extensionless test-folder purpose note to `test_cases/README.md`. Verified a representative PDF move before the batch; all seven moves were byte-checked and recorded in the [cleanup audit](<../../../research notes/acquisition/workspace_cleanup_2026-11-30.csv>). The test README was then clarified as documentation. Earlier relocation audits remain historical records of their original moves.

Updated shared EDA path consumers and ignore rules for the metadata folder. Added the [report reading-order index](../../research/reports/README.md), a supplied-paper index and current folder descriptions. Corrected current inventory counts to 104 database/reference candidates and 128 literature/reference records; historical discovery totals are explicitly separated from current status. Linked the completed concentration/clustering and monitoring follow-up passes from readiness and workflow documentation. The fresh-fruit-through-washing assessment priority and broader ongoing EDA remain unchanged.

Scientific source files, the supplied PDF's content, catalogues, existing tables, figures and workbooks are preserved. Generated Python caches are removed after verification. No new scientific analysis, model fit or finding is introduced by the cleanup.

## 30 November 2026: reporting states, origin and full-reference identity follow-up

Continued EDA with `EDA/scripts/monitoring_followup.py` after representative pilots. All 13,730 source sample units reconcile: 7,259 with exact positive concentrations, 337 trace-only, 4,301 with nondetection markers and no named result, 1,821 Canadian zero-screen/no-named cases, and twelve unresolved generic positives. The acquired FDA dictionary supports explicit handling of code 000, RES and trace states. Counts are reporting-scope observations, not concentration zeros or market prevalence.

Ran 37 origin-label concentration contrasts with at least ten positive observations per label, tie-corrected Kruskal H and 19,999 permutations. Three pass origin-family BY: fludioxonil in California cherries/plums and UK apples. They do not establish geographic causes or safety rankings. Origin-by-group descriptions cover all 74 existing K-means/EM fits without refitting them; categorical association is descriptive, with no post-fit p-values.

Extended exact alias matching to the full reference export: 181/309 measured labels uniquely resolve, with every earlier mapping preserved. California gains 46 matched labels, Canada 29 and FDA 62, linking 4,073 existing positive analyte records. Same-sample parent/metabolite rows increase from 46 to 48 and fresh-fruit rows from three to five; new cases are malathion/malaoxon in one blueberry and one blackberry sample. No cohort has twenty paired observations, so no unsupported pair correlation or cluster is forced. Reference endpoint coverage is not a clinical outcome.

Saved the [follow-up report](../reports/MONITORING_FOLLOWUP_2026-11-30.md), [17-sheet workbook](../../../EDA/workbooks/monitoring_followup.xlsx), sixteen review CSVs, reference audits, figure and validation/provenance files. Updated navigation and workflow. Previous concentration/cluster inputs and all 52 raw hashes are checked. The original 140-hypothesis and 254-test outputs remain preserved; raw-fruit washing, applied-product history and exposure/outcome links remain acquisition targets alongside ongoing EDA.

## 30 November 2026: continued EDA and all-cohort K-means/EM

The user explicitly requested that EDA continue across available data while K-means and expectation-maximisation/Gaussian mixtures investigate the selected concentration target. The analysis at that date focused on fresh fruit before eating; broader food, growth, composition, processing, mixture and health-reference EDA is retained and continues in its own context.

Created `EDA/scripts/raw_fruit_eda.py`, reusing established numeric, monitoring, rank-association and explicit metabolite-link logic. After representative pilots, the full run reconciled 32,283 monitoring adapter rows, 20,943 exact-positive analyte records and 13,730 source sample units across UK, FDA, California and Canada. Source programmes, food labels and FDA portion codes remain separate. Qualified/trace/nondetected results are not assigned zero. Fresh-fruit candidate labels provide 10,369 positive records / 3,453 positive sample units; preparation/washing remains unresolved.

Completed 254 exploratory association tests with 19,999 permutations and extension-wide BY/BH adjustment: fifteen BY signals, twelve in fresh-fruit candidates. Orange imazalil/thiabendazole has positive direction agreement in California (n=75, rho=0.422) and FDA (n=23, rho=0.779); populations/portions differ and are not pooled. Fifty-five descriptive sensitivity rows retain origin, influence and bootstrap checks.

Both requested clustering methods were run for every eligible profile: 37 profiles, 74 selected fits, 370 model candidates and 1,480 subsample refits. Fresh fruit contributes 44 fits; eighteen have no heuristic size/stability flag, which is not external validation. A single Gaussian remains an allowed result. The mango GMM has a three-sample component and low resampling agreement. No cluster is labelled safe/unsafe. Forty-six same-sample explicit parent/metabolite rows include three fresh-fruit rows; co-reporting does not establish formation or clinical harm.

Saved the [continued EDA report](../reports/RAW_FRUIT_EDA_2026-11-30.md), [23-sheet workbook](../../../EDA/workbooks/raw_fruit_eda.xlsx), 22 top-level review CSVs, reference audits and figures. Updated EDA instructions, target-register navigation, T1 and workflow state. All 52 raw hashes, all 340 prior table statuses/output paths, every selected model assignment and workbook/CSV counts reconcile. The original 140-hypothesis register/results remain unchanged. Paired washing, product/application-to-fruit and exposure/health links remain analysis inputs to acquire; DB104 is still an unacquired candidate.

## Scope clarification recorded on 30 November 2026

The user clarified that the active research subject is fresh fruit before cooking or eating, ordinarily washed and eaten raw. Follow composition, growth inputs and mixtures, harvest/ripening, commercial washing/treatments/coatings, packaging, transport, storage and household washing up to the raw edible portion immediately before eating. Prioritise paired as-sold/washed measurements, separating peel/flesh and noting peeling where applicable. Do not assume washing removes all residues.

Cooking, frying, juicing, jams and manufactured fruit products remain retained background references. The existing broader crop collection is preserved. Digestion and human-health research remain relevant to interpreting exposure to substances in raw fruit, rather than additional fruit-treatment stages. Updated T1, the lifecycle review, the existing 13-stage CSV, navigation and next-work priority; no reference deletion, dataset transformation or EDA rerun.

Current decisions are recorded in the latest entry and the [current T1 research/source policy](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy): manufacturer labels for composition; online examples/videos for provisional usage baselines; human-health and combination effects are the central research investigation. Earlier entries retain their historical status and may describe superseded source requirements.

**Phase:** Research / findings (active).  
**Last reviewed:** 30 November 2026.

This is the ongoing record of source discovery, independent literature, project reports, theory, candidate datasets and open questions across FLORA. Start with the [topic-based research hub](../../research/README.md). Useful related research is retained without requiring it to support a claim or link to a dataset. Correlations are KIV for later dataset selection and EDA. Implementation milestones remain later work. Entries describe the evidence actually reviewed; finding a source is not validation of a FLORA recommendation.

## Research records

- [Initial GitHub, database and paper review](../../research/notes/T1_SOURCE_REVIEW.md): preserves the five user-supplied links, earlier candidates, banana papers and their applicability limits.
- [Database catalogue](<../../../research notes/catalogues/database_catalog.csv>): 50 entries that can be opened in Excel. Each has an ID, contents, evidence type, scope, access/format, reuse status, source links, review date and next check. Includes earlier databases and newly discovered resources.
- [Banana collection plan](../plans/BANANA_RESEARCH.md): growth conditions, products, mixtures, composition and end-product records.
- [Blank research workbook](../../../data/templates/banana_research_template.xlsx): collection template; no scientific observations have been populated yet.
- [Research and delivery tasks](../../TODO.md): current phase and remaining work.

Keep earlier evidence and updates traceable. Add a dated entry for each substantive research pass, reference stable database IDs where relevant, and distinguish new findings from revised interpretations. Store original source files or structured inventories under `research notes/` and keep narrative logs under `docs/`.

## Evidence and review status

Evidence types: chemical reaction/product formation; biological mixture experiment; crop response experiment; observational association/co-occurrence; model prediction; curated/inferred relationship; reference recommendation; unknown.

Review levels: metadata/source description reviewed; methods/results reviewed; sample data inspected; full dataset validated; reproducibility checked. These are separate stages. Access errors and unknown licences remain explicit in the catalogue. No dataset is marked validated merely because a landing page is readable.

## 30 November 2026: expanded database and project review

### F001: an explicit experimental mixture database is available

**Source:** [PANORAMIX hazard-values database](https://zenodo.org/records/20178342), version v1, published 14 May 2026; catalogue DB001.

The record describes 14 linked tables containing mixture composition, assay metadata, individual-chemical and reconstructed-mixture concentration-response results. Matrices include environmental, milk and pooled human samples. This is a closer match to mixture-data storage than the earlier generic catalogues. Banana-specific coverage is not established.

**Status:** Metadata and file listing reviewed. Archive preview returned HTTP 429; a local sample retrieval failed certificate verification. Archive contents and reuse licence remain unverified. Do not count described tables as imported data.

### F002: a study actually tests a three-pesticide combination

**Source:** Ma et al. (2026), [Embryotoxicity of pyrethroid insecticides and their mixtures in a human induced pluripotent stem cell-based model in vitro](https://link.springer.com/article/10.1007/s00204-026-04448-2), DOI 10.1007/s00204-026-04448-2.

The study tests alpha-cypermethrin, deltamethrin and etofenprox individually and as three-component mixtures at two compositions. The reported mixture response follows concentration addition in the studied assay. This supplies a concrete A+B+C example, not a universal compatibility rule or proof that the chemicals form a new toxin on bananas.

**Limits/access:** In-vitro developmental endpoint, not measured banana exposure. Transcriptomic analysis is exploratory with one biological replicate per treatment. A supplementary XLSX is linked; the data statement says datasets are available on reasonable request. No author was contacted.

### F003: real-life mixture effects and risk conclusions must be retained together

**Source:** Escher et al. (2026), [In Vitro Bioassay Evidence for Chemical Mixture Propagation from the Environment to Humans](https://doi.org/10.1021/acs.est.6c00908), with [project-hosted article PDF](https://panoramix-h2020.eu/wp-content/uploads/2026/06/2026-Escher-et-al.-ChemMix-in-press.pdf).

The paper compares extracts from representative but unpaired environmental, food and human matrices. Designed mixtures of quantified chemicals explain only part of measured bioactivity. Its preliminary assessment indicates no immediate health risk at the average contamination levels studied, while identifying remaining mixture questions. Preserve this qualification alongside bioactivity findings.

**Limits/access:** Not a paired tracking study of one farm-to-consumer chain; not banana-specific. The paper links concentration-response data at [Zenodo](https://doi.org/10.5281/zenodo.20402074) and raw assay/mixture XLSX supplements (DB020). Archive access remains unverified; avoid duplicate-counting experiments shared with DB001.

### F004: product composition and food composition have existing database routes

- **DB002:** [EPA CPDat](https://www.epa.gov/chemical-research notes/chemical-and-products-database-cpdat) stores product ingredients and use information. Its [ChemExpo guide](https://comptox.epa.gov/chemexpo/static/user_guide/specific_data.html) documents CSV exports with available composition/weight fractions. Actual banana farming-product coverage is still to be checked.
- **DB013:** [USDA FoodData Central](https://fdc.nal.usda.gov/api-guide/) supports baseline nutrient records, an API and public-domain/CC0 data. It does not reconstruct the fertilisation history behind a banana record.
- **DB014:** [FooDB downloads](https://www.foodb.ca/downloads) list food-constituent exports in CSV, JSON, XML and MySQL formats. Indexed documentation lists CC BY-NC 4.0 and dated snapshots; direct access returned HTTP 403. Food and cultivar coverage requires inspection.

### F005: banana identity, environmental responses and nutrient references have distinct sources

- **DB010:** [MusaBase](https://www.musabase.org/) documents accessions, trials, locations, traits and treatment/phenotype workflows. Live access timed out; a public trial export is still needed.
- **DB011:** [MGIS](https://www.crop-diversity.org/mgis/) is useful for accession identity, taxonomy, origin and linked evaluations. Its [curation documentation](https://www.crop-diversity.org/mgis/content/passport-data-curation) distinguishes curator workflows from general browsing. Do not assume it holds all raw agronomic trial data or that curator downloads are publicly accessible.
- **DB018:** [Musa climate/disease synthesis code and data](https://github.com/AgrDataSci/Data_Synthesis_Musa_Trials_BLSD), accompanying [DOI 10.1002/agj2.21436](https://doi.org/10.1002/agj2.21436), is a candidate for studying genotype, climate and black-leaf-streak response. Repository description/tree reviewed; data columns, reuse terms and reproduction pending.
- **DB012:** [ICAR-NRCB database listing](https://nrcb.org.in/Pages/databases) offers a banana NPK XLSX and a [readable PDF](https://nrcb.org.in/oldwebsite/documents/Services/Databases/fertilizer%20equations.pdf) with cultivar-specific soil-test/target-yield tables. These are agronomic reference values, not toxicity measurements. Workbook contents and original calibration evidence remain unchecked.

### F006: residue occurrence datasets can inform realistic combinations

**DB009:** [EFSA chemical monitoring](https://www.efsa.europa.eu/en/data-report/chemical-monitoring), the [2023 residue report](https://doi.org/10.2903/j.efsa.2025.9398) and its [versioned annex dataset](https://zenodo.org/records/14765085) provide occurrence and supporting assessment data. The index also lists 2024 reports; the 2023 set here is a reviewed example, not a claim to be the newest. The annex record lists Excel/ZIP files and a newer version. Full occurrence files are large; select a small relevant subset before downloading extensively. No banana-specific extraction was performed.

**DB015:** [JRC ESDAC pesticide residues in agricultural soils](https://esdac.jrc.ec.europa.eu/content/pesticides-residues-european-agricultural-soils) provides regional summaries from LUCAS 2018. Registration is requested; released averages are at NUTS2 level. Regional concentrations cannot be assigned to a particular banana farm or paired with unrelated food samples as if directly measured there.

**DB017:** [EPA CheT](https://cim.epa.gov/chet/) is a provisional transformation-database lead. Indexed official text describes reaction/pathway records, but the direct page exposed no readable content. Actual records, export access and food applicability remain unverified.

## Project reports and useful research approaches

### P001: PANORAMIX - whole mixtures across environment, food and humans

[European Commission reporting](https://cordis.europa.eu/project/id/101036631/reporting), grant 101036631, project 2021-2026. The reviewed periodic report covers May 2023-October 2024; it is not a final report of all 2026 results.

The project combines chemical profiling with effect-based bioassays and uses reconstructed mixtures to investigate drivers. This is a useful research pattern for separating what known ingredients explain from unexplained activity. It is not a complete list of banana mixture hazards.

The [project page](https://panoramix-h2020.eu/projects/) links Chemical Mixture Calculator 2.0. The destination presented a [login page](https://ssl.biomax.de/panoramix/cgi/login_bioxm_portal.cgi). Its calculation behaviour was not evaluated and no account was created.

### P002: EuroMix - probabilistic mixture exposure and assessment

[Completed-project reporting](https://cordis.europa.eu/project/id/633172/reporting), grant 633172, project 2015-2019.

[Deliverable 6.4](https://research.wur.nl/en/publications/the-euromix-toolbox-of-models-and-data-to-support-chemical-mixtur/) describes a toolbox plus project data repository (DB016). [Handbook 8.3](https://zenodo.org/records/3560720), DOI 10.5281/zenodo.3560720, explains component-based assessment, dose addition, relative potency, probabilistic dietary exposure and uncertainty, with illustrative material.

Research use: learn how to select relevant chemicals, specify data needs and compare exposure scenarios before choosing a calculation method. Present-day repository exports still require checking. The [CORDIS results page](https://cordis.europa.eu/project/id/633172/results) is an index of additional deliverables; descriptions of planned work are not independently verified outcomes.

### P003: EDC-MixRisk - connect observed associations to experimental mixtures

[Completed-project reporting](https://cordis.europa.eu/project/id/634880/reporting), grant 634880, project 2015-2019.

The report describes using cohort exposure/outcome associations to select mixture components and ratios, then testing reconstructed mixtures in experimental systems. Useful as a research-design example for keeping statistical association and experimental support linked but distinct.

Supporting publication: Caporale et al. (2022), [From cohorts to molecules: Adverse impacts of endocrine disrupting mixtures](https://pubmed.ncbi.nlm.nih.gov/35175820/), DOI 10.1126/science.abe8244. Indexed abstract reviewed; publisher full text was blocked. These human/environmental mixtures do not establish a banana-specific exposure or chemical reaction.

## Theory and potential FLORA use cases

These are research questions and candidate approaches, not selected implementation rules.

| Concept | Research question for FLORA | Evidence needed |
|---|---|---|
| Direct reaction versus combined biological effect | Do products form a new substance on contact, or affect the same biological endpoint without a demonstrated reaction? | Conditions and reaction-product measurements, or relevant mixture assays; keep the mechanisms separate |
| Dose/concentration addition | Is the observed mixture response consistent with an additive reference expectation? | Compatible dose-response endpoints, composition, concentration basis and uncertainty; see EuroMix and F002 |
| Synergy or antagonism | Does a measured combination depart from a specified reference model? | Observed whole-mixture response and a justified comparator; an effect alone does not establish synergy |
| Whole-mixture versus component assessment | How much measured activity can known constituents explain? | Comparable whole-extract and reconstructed-mixture data with extraction/assay limits; see F003 and P001 |
| Soil/cultivar/input context | Do banana outcomes differ by nutrient treatment, location, cultivar or climate? | Source-linked trial design, growth conditions and outcomes; association is not automatically causation or human harm |
| Realistic co-occurrence | Which substances occur together in the same food sample? | Matched sample identifiers and laboratory qualifiers; separate detection from reaction and actual dietary exposure |

Use case A: compare single-product findings with a documented three-substance assay such as F002; preserve ratios and biological endpoint instead of reducing it to a universal toxic/not-toxic flag.

Use case B: connect a banana trial's cultivar and growing conditions to observed yield/quality, then identify actual formulations and relevant mixture evidence. Do not infer safety from improved yield.

Use case C: examine residue combinations in matching banana samples where coverage exists, then assess whether the measured concentrations and food-intake data support a defined exposure question. Product application alone cannot supply missing residue measurements.

## Open questions and next research checks

| ID | Question | Current evidence / next check |
|---|---|---|
| Q001 | Which banana region, cultivar and farming purpose should define the first worked case? | Banana chosen; narrower scenario still open. Compare source coverage first. |
| Q002 | Are there measured PA/PB/PC interactions under banana application or residue-contact conditions? | Ternary assay example found; direct banana contact evidence still missing. Search actual named ingredients/formulations once selected. |
| Q003 | Can PANORAMIX tables be reused and mapped to the research workbook? | Metadata reviewed; archive schema, licence and raw values pending. Reconcile DB001/DB020 before counting experiments. |
| Q004 | Which database has the exact commercial products, with composition quantities and basis? | CPDat and PPDB/PFC candidates; verify formulation, market, date and completeness. |
| Q005 | Which residue files contain same-sample banana measurements? | USDA/EFSA candidates; verify coverage, year/version, sample preparation and identifiers. |
| Q006 | What supports a claim about consumer health rather than crop or in-vitro effects? | Keep exposure, species, endpoint, model applicability and uncertainty attached to every claim. |
| Q007 | What are the original validation conditions of the NRCB nutrient tables? | Find calibration studies and inspect selected cells/units before using any dose. |
| Q008 | Are contrary findings, no-effect observations and limits retained? | Record alongside positive findings; F003 already includes its qualified risk conclusion. |

Completion for this pass: earlier findings remain linked, 20 database/dataset entries are catalogued, three project approaches are recorded and new studies have evidence limits. Raw scientific observations, archive validation and model reproduction remain pending. No application code, predictive risk score or automatic compatibility rule was introduced.


## 30 November 2026: project-wide research collection and topic organisation

Current scope clarified: research is an independent collection across the whole project, including mixtures inside fertilisers/pesticides as well as between products, food residues and transformations, human digestion/metabolism, cellular effects and health outcomes. A useful source does not need a supporting-claim role, linked report or downloadable dataset. Correlations and causal analysis remain KIV for later EDA. Earlier entries and their snapshot counts remain investigation history.

Created the [research hub](../../research/README.md) with eight topic pages, expanded the [data catalogue](<../../../research notes/catalogues/database_catalog.csv>) from 20 to 50 entries while preserving original metadata/IDs, and added [28 independent literature/reference records](<../../../research notes/catalogues/literature.csv>). An [Excel view](<../../../research notes/catalogues/research_catalog.xlsx>), [16 named-file groups/routes](<../../../research notes/acquisition/downloads.csv>), and [access checks](<../../../research notes/acquisition/access_checks.csv>) make the collection navigable.

New closely matched resources include CIRAD banana multi-cycle growth/nitrogen files, a Colombian irrigation CSV, a banana soil/fertiliser raw Excel supplement, public fertiliser analyses and pesticide labels, NIEHS mutation/genetox and endpoint files, toxicokinetic parameters, human biomonitoring, gut-microbe metabolomics, and cellular expression studies. Topic notes preserve source types, versions and review limits.

Raw file acquisition was attempted on small ICE and CIRAD samples with ordinary TLS/certificate validation; both transfers failed at the connection layer. No scientific data file was successfully downloaded, no archive was imported and no EDA or correlation analysis was performed. File listings, article methods/abstracts and indexed metadata were reviewed at the levels recorded. Next consolidation should inspect representative files, reconcile versions/overlap and choose data before transforming or analysing it.


## 30 November 2026: further collection requested

Extended the inventories from 50 to **65 data/database candidates**, 28 to **42 independent research records**, and 16 to **28 file groups/routes**. Added DB051-DB065 and RS029-RS042 without changing earlier record metadata. Updated all eight topic tables, research hub, current TODO status and the Excel metadata view.

New streams include banana pulp/peel and leaf metabolomics, ripening research, curated Ames calls, liver-injury labels, experimental/virtual mixture separation, physical mixture properties, prepared-food and PFAS monitoring, exposure biomarkers, human metabolites, soil metals and environmental transformation pathways. INFOGEST digestion methods and an ANSES cadmium report are retained independently of dataset selection. CHEFS is a related project/data-integration route; its EFSA inputs overlap existing candidates, and its full import was not run.

Recorded five additional web-reader checks: binary XLSX/ZIP formats were not decoded, and a supplement returned CAPTCHA. There are seven recorded checks in total, including the earlier local TLS failures. No new raw dataset was acquired, no source code was executed, and no correlations, EDA, compatibility rule or health-risk calculation was produced. Local inventory consistency and CSV/Excel equality were checked after regeneration. Next: inspect representative source files and codebooks, resolve selected endpoints/terms, and consolidate the candidate sets.


## 30 November 2026: active expansion to fruits and vegetables

User clarified that banana is a sample and the research goal covers most fruits and vegetables. Broader crop collection is now active. Updated the project/T1 scope and kept the banana workflow and blank template as worked examples. No assessment schema, application code or scientific observations were changed.

Added DB066-DB085 (**20 data/reference candidates**) and RS043-RS070 (**28 independent research records**): WHO/FAO/Codex, agencies, universities, medical-centre articles/blogs, clinical societies and publications. Totals are **85 data/reference candidates, 70 research records, 39 file routes and 13 access checks**. The new crop-specific topic connects growth, inputs, natural constituents, storage, processing, medicines, allergy and susceptibility without treating them as one incompatibility mechanism.

Created an **86-entry produce coverage map** and Excel sheet. **76 entries** have a crop-reference index listing; most individual sheets are not yet read. Other entries have targeted leads or are explicit targets. Five entries lack targeted review. Candidate-source membership does not establish a checked chemical profile or observed interaction. Scope includes regional produce and culinary mushroom records with their distinct biological identity.

Close new data routes include tomato quality/irrigation/plant measurements, lettuce solution chemistry and harvest traits, regional/national composition tables, phytate/flavonoid resources and food monitoring/evaluations. Several XLSX links were resolved but not decoded by the web reader; a Dryad workbook route returned 403, and the historical UK nitrate page returned 410. No new raw dataset was acquired. Source overlap and access/terms checks remain pending; correlations, EDA, compatibility rules and health-risk conclusions remain deferred.

Validation: CSV/Excel contents and crop/source references reconciled, topic links/tables checked, and the original scientific observation workbook preserved blank.


## 30 November 2026: chemical effects on food and human-risk focus

User reaffirmed the collection priority: effects of chemicals on food and the risks brought to people. Preserved the broader fruit/vegetable scope and nine-topic structure, adding a focused synthesis document and 22 qualitative source-linked study notes. Existing independent literature remains useful without a current claim or downloadable dataset.

Added DB086-DB100 (15 data resources), RS071-RS101 (31 independent research records), and 15 file routes. Current totals: **100 data/reference resources, 101 research records, 54 file routes, 24 access checks, 86 crop coverage entries and 22 study notes**. Original data/literature record fields were preserved; selected crop candidate references were extended without upgrading their review levels.

New research covers pesticide penetration/washing and coformulant measurement effects, recycled-water/biosolids pathways, plant contaminant metabolism, PFAS/metal occurrence, packaging/processing contact, cumulative dietary assessments, intervention biomarkers and observational human endpoints. Retained non-detections, low estimated risks and negative assays. Added both EFSA and BfR BPA assessment positions rather than silently selecting a reference value.

Data leads include UK ODS tables, FDA analytical/reference ZIP/TXT, California XLSX, CFIA CSV, BfR prepared-food metal workbooks, ANSES legacy files and food-contact inventories/maps. FCChumon lacks concentrations/detection frequencies; the S112 file is an identifier list. Request-only data, feed-crop context, tentative metabolites, tissue-unit/control ambiguities and site-specific exposure models remain clearly labelled.

Eleven additional web-reader access outcomes were recorded. No new raw scientific file was acquired, no source code was run and no original correlations, EDA, compatibility rules or health-risk estimates were produced. Validation checks reconcile the CSV/Excel views, IDs, source references and local topic links; the blank observation template remains unchanged.

## 30 November 2026: automatic assumptions and product catalogue workflow

User clarified that farmers should select products and plant type without having to calculate amounts. Manufacturer instructions, sourced typical use and explicit assumptions should supply reviewable defaults, with actual usage details optional. Shopping catalogues can seed product discovery; formulation identity, composition bases and crop-specific directions need a matching source. Updated the T1 specification and TODO to preserve this workflow alongside public produce-only exploration and actual application-history support.

Recorded a distinction between label directions, observed averages, bounded scenarios and measured outcomes. Usage defaults may feed applicable validated models; they do not become measured residues or a universal product-to-food transfer factor. Outputs should state their scenario and retain uncertainty. Existing catalogue sources DB041-DB044 remain candidates rather than acquired product inventories.

Added candidate model tasks and evaluation requirements: reuse existing methods, define an endpoint, inspect labelled outcome data, compare baselines, use held-out groups and document applicability/uncertainty. EPA label guidance, CDFA product records and OECD model-validation principles are linked in the specification. No catalogue download, schema migration, executable default, risk calculation or model training was performed. Existing observation templates and inventories were not edited.

## 30 November 2026: T1, TODO and workflow-state alignment

Updated the T1 introduction and end-to-end workflow around plant/product selection, an acquired farming-product catalogue, linked crop/chemical findings, automatic usage scenarios, supported calculations/interaction checks and sourced outputs. Added a planned usage-profile record distinct from actual applications, and a representative-run completion criterion. Preserved public produce-only exploration, Product Substitution, mixtures and sequential residue contact, broad crop scope, human-health endpoints and the T1-to-T2 handoff.

The workflow state now lives explicitly in TODO section 2.1, with next actions in section 2.2 and detailed remaining tasks in the existing milestones. Research discovery is active; raw scientific file validation, catalogue population, usage-profile records, consolidation/EDA, method/model evaluation and implementation remain pending. T1's pipeline README now describes the intended workflow and its documentation-only state. No separate competing workflow-state file was created.

Checked current inventory counts and repository contents before assigning statuses. This update changes documentation only; no source data, observation workbook, model, application code or research-inventory counts were changed.

## 30 November 2026: first acquired-data batch and EDA

The user explicitly requested web acquisition followed by EDA and a findings report, superseding the earlier EDA KIV decision. Applied the sample-first workflow to a lettuce workbook and EPA formulation archive, then collected the broader public-file batch. Python's system-trust HTTPS path succeeded without disabling certificate verification. FDA downloads required the exact published attachment query and standard urllib user agent.

Acquired **48 original files from 24 existing catalogue source IDs**, totalling 101,856,362 bytes. The manifest records 74 route outcomes, including eight failed attempts, 17 unresolved discovery placeholders and one unsupported FTP route. Some unresolved placeholders overlap acquired alternative routes. Readable tabular files: 43; sheets/archive tables structurally profiled: 212. Four other files are reference documents; the acquired ACCDB has no table-level EDA. Original discovery inventories and the blank starter observation workbook remain unchanged.

Added reproducible acquisition/EDA scripts, immutable raw files under source-ID folders, CSV quality/coverage summaries, quantitative analyses, three plots and an Excel results/product catalogue. Selected the newer processing-factor version 5. Preserved non-detect/trace qualifiers, sample/portion identity, plot/repeated-cycle context, CAS ambiguity and source units. Quarantined malformed EPA identity lines; left 171 active-formulation percentage fields unresolved instead of guessing their meaning.

Key results: 1,536 of 3,544 original California produce samples have multiple named residues; 663 of 2,132 reliable unqualified processing-factor records exceed 1. The EPA extract contains 19,629 active-date registrations across all use sectors; 19,409 have formulation records and 5,459 list multiple actives. Validated identity matching links some ingredient codes to OpenFoodTox/ADME data; it does not link commercial-product applications to measured food residues or establish human-health outcomes.

Source reconciliation remains necessary: California's original sample detection totals match the report, while risk-flag and commodity counts differ; banana cycle 2 has substantial missing harvest measurements and cycle 3 has no harvest sheet; some product composition totals exceed 100. Recorded acquisition failures, format limitations and reuse conditions. No risk model, causal inference, trained predictor or T1 application was implemented. Updated the T1/TODO workflow to reflect actual batch completion and remaining assessment consolidation.

See the [full report](../reports/EDA_BATCH_2026-11-30.md), [Excel outputs](../../../EDA/workbooks/eda_summary.xlsx), [acquisition manifest](<../../../research notes/acquisition/acquisition_manifest.csv>) and [reproduction guide](<../../../research notes/README.md>).

## 30 November 2026: fertiliser/persistence acquisition and recovered UK data

Continued the authorised acquisition/EDA work. Acquired four additional files from three previously unacquired source IDs: Taiwan MOA fertiliser registrations (DB101), the Fantke/Juraske half-life workbook and publisher metadata (DB102), and the exact published UK annual ODS route (DB090). Cumulative totals are **52 files / 27 source IDs, 107,496,422 bytes, 46 tabular files and 330 profiled sheets/tables**. The PPDB 2017 supplement (DB103) returned HTTP 403 and remains a data candidate, with its paper retained independently. Discovery inventories now contain 103 resources, 104 research notes/reference entries and 58 file routes.

The fertiliser export contains 8,988 unique registrations, 614 company-name labels and 33,818 component declarations; 97 declarations lack values. Preserved total/forms of N and P2O5/K2O definitions, unknown ingredients and unresolved mass/volume bases. A boundary API request returned no additional record beyond offset 8,988. Registered composition is not measured food residue or a crop-specific dosage instruction.

Verified the half-life workbook against the publisher's MD5. Its 4,513 records cover 346 substance and 183 plant labels, with a median of 3.83 days and substantial condition-dependent variation. Exact CAS matching connects 169 active-ingredient PC codes. Blank study-condition flags remain unknown; the 918.4-day maximum is marked as cold-stored pepper fruit. No global default or initial residue concentration was assumed.

Added a dependency-free ODS reader and decoded the source's continuation rows, organic annotations and MRL text. Recovered 3,550 UK samples; all 57 sample-detail totals match the corresponding summary counts. Preserved the source identifier `5730/2026` with its 2025 sampling date and an anomaly flag. There are 1,292 samples with multiple named residue definitions. All result text is assigned and parsed; source reporting limits and No MRL text remain distinct from concentration zeros or health classifications.

Extended the shared EDA, CSV/Excel outputs, source catalogue, independent literature, topic notes and T1/TODO state. Earlier scientific records and analyses remain intact. The California report discrepancies, Access-reader gap, incomplete crop/formulation label matching and remaining acquisition failures stay open. No model training or T1 application implementation was performed. See the [follow-up report](../reports/EDA_FOLLOWUP_2026-11-30.md).

## 30 November 2026: folder organisation and EDA readiness

Retained all eight original top-level project folders. Grouped 76 files into specification, research-topic/plan/note/log/report, catalogue, acquisition, script, template, EDA-workbook and EDA-table subfolders. The 52 original raw files retained their paths and content. Validated representative document links before the batch, checked byte identity at each move, and recorded a [relocation audit](<../../../research notes/acquisition/file_relocations_2026-11-30.csv>). Updated Markdown navigation, workbook references and script input/output routing.

The [readiness assessment](../../research/reports/DATA_READINESS.md) concludes that focused EDA/consolidation can proceed now. The next work is compatible identifier/unit mappings and crop/chemical-specific analysis, alongside targeted acquisition of labels, application-to-edible-residue trials and exposure context. General product-to-human-risk prediction still lacks those links, applicable mixture endpoints and a validation/reuse plan. Official EPA label, FAO/JMPR trial, USDA monitoring and EFSA exposure routes are documented. The organisation/readiness update adds no new scientific datasets or model training; a representative existing analysis is rerun to check the relocated pipeline.

## 30 November 2026: manufacturer labels, inferred usage and the central health investigation

The user clarified that manufacturer product labels are sufficient as the current composition source. Initial rates, dilution and timing may be inferred from traceable online examples/videos; registered labels are optional references for this phase. Store source URL, creator/date where available, relevant passage or video timestamp, original values/units and inference. Preserve unknown quantities, source disagreements and optional farmer overrides. These baselines are not measured applications or representative averages by default.

The central project question is how chemicals used throughout plant growth, mixtures across products, residues/transformation products and combinations across foods or ingestion may harm people, and to what extent. The uncertain links are the research challenge. Investigate dose-response, duration, conditions, mechanisms and magnitude using EDA, research and evaluated models; distinguish measurements, published findings, inferred scenarios, model estimates, hypotheses and unknowns. The dishes analogy motivates a combination-effects question without establishing a named poisonous food pair.

Updated all project-owned Markdown while preserving historical results, source records and the raw research files. Product Substitution, T2 planning, broad fruit/vegetable coverage and the farmer-friendly product/plant workflow remain applicable. No datasets, executable calculations or scientific findings changed in this documentation update.


## 30 November 2026: complete acquired-batch EDA

Completed role-appropriate descriptive/structural EDA for all 52 acquired files from 27 sources: 47 tabular files, 340 sheets/tables and five reference/report/metadata files. Verified all raw SHA-256 hashes. Added historical FDA TDS analysis (1,334,642 analytical rows), PFAS qualifier handling, biomarker summaries, food-contact inventory checks, food composition, crop/solution conditions, mixture responses, processing-study flags and OpenFoodTox entity repetition. Extracted ten Access tables with source-header row reconciliation, preserving the upstream row decoder and documenting a narrow primary-key-ID metadata correction. Transcribed the FSANZ patulin category table with hierarchy checks and a recorded table/narrative disagreement.

Exported 107 derived CSVs, file/table completion matrices, crop candidates, two additional figures and a 33-sheet complete EDA workbook. The [complete report](../reports/EDA_COMPLETE_2026-11-30.md) records findings, limitations, reproduction and one consolidated follow-up list. The remaining gap is a paired application-to-edible-residue/exposure/endpoint pathway; no universal mixture verdict or risk predictor was trained. Public manufacturer-label/example collection remains the agreed next input route, and the user does not need to download every catalogue entry.


## 30 November 2026: downloads, EDA and database folder separation

Renamed the root `research/` folder to `research notes/`, retaining source inventories, independent literature, qualitative notes and acquisition records. Moved 52 original database/source files to `data/raw/`, with all source SHA-256 values preserved. Moved analysis scripts, pinned requirements and generated results to `EDA/`, and reused the existing API/HTTPS acquisition implementation in `downloads/acquire.py`. Updated script roots, manifest paths, Markdown navigation and workbook links. The [new relocation audit](<../../../research notes/acquisition/workspace_relocations_2026-11-30.csv>) records 191 file moves, including generated caches; scientific measurements and findings remain unchanged.

Added a network-free `--dry-run` preview, download/EDA folder guides and root `req.txt` from the current Python environment's actual pip freeze (333 package lines). The smaller EDA dependency list still records the Access-reader packages from their isolated installation. Added `.gitignore` entries for databases, generated EDA outputs, Python caches/environments and local credentials, retaining scripts, inventories, manifests and documentation as version-controlled sources.


## 30 November 2026: 140-hypothesis concentration and by-product pass

The user selected measured residue concentration in food, including by-products and their relationship to human health, and confirmed EM/Gaussian mixture models. Created [140 grouped questions](<../../../research notes/hypotheses/HYPOTHESES.md>) with target/source/method/data requirements. After a representative pilot, all IDs received outcomes: 32 association analyses, 45 descriptive analyses, ten coverage audits, 25 insufficient comparisons and 28 paired-data requirements. Of 107 numerical contrasts, 88 received 4,999-permutation inference and global BY/BH adjustment. Three positive concentration-pair associations passed BY: mango azoxystrobin/fludioxonil and strawberry fluopyram/trifloxystrobin and cyprodinil/fludioxonil.

Both K-means and EM/GMM proposed three mango concentration-profile groups, but small groups and moderate resampling agreement make these exploratory partitions fragile. Explicit OpenFoodTox links connected 50 monitored identities to metabolite relations; 948 combined-definition records cannot be separated into measured components. Source reference/ADME coverage was audited without assigning clinical outcomes or calculating unsupported risk quotients. See the [report](../reports/HYPOTHESIS_EDA_2026-11-30.md) and [workbook](../../../EDA/workbooks/hypothesis_eda.xlsx). Raw source hashes and earlier scientific observations are preserved.

## 30 November 2026: supplied-source review and the whole fruit journey

The user clarified that pesticide exposure is only one part of FLORA: investigate everything a fruit or vegetable goes through. Reviewed all accessible material from the nine supplied web sources and the 24-page local Singapore PDF before searching related lifecycle research. The two long PMC pesticide reviews were read through the official NLM BioC full-text API. Studocu remained indexed-preview only; the Scribd review covers publicly rendered text. These access limits are retained rather than claiming complete inaccessible reports were read.

Added RS105–RS128: ten supplied sources plus 14 related research/guidance references. New cases cover banana maturity/frying chemistry, laboratory and commercial produce washing, apple storage/patulin and preservation, strawberry coatings, soil-to-strawberry metal transfer/bioaccessibility, cardboard-to-pear migration, orange-juice processing and food-as-eaten exposure. Keep primary experiments, reviews, educational reports, guidance and secondary communication distinct. Retain benefits, unchanged outcomes and adverse findings without requiring every source to support a claim.

Created the [whole-fruit lifecycle review](../../research/notes/FRUIT_LIFECYCLE_RESEARCH.md) and [13-stage coverage CSV](<../../../research notes/notes/fruit_lifecycle_coverage.csv>). Updated the T1 scope, research navigation and workflow state. Current inventories: 128 literature/reference records, 104 database/reference candidates, 58 file routes and 29 access checks. Updated the Excel catalogue and repaired two earlier folder-rename corruptions in external URL cells against their existing CSV values (DB002 and DB054); earlier scientific records were retained.

DB104 identifies the Singapore Total Diet Study's article/aggregate supplement tables. The supplement route was inaccessible; no new raw source file or individual microdata is claimed acquired. Its 2,014-person dietary survey is distinct from the 1,040-person awareness survey in the user's PDF. Published aggregate concentrations, reported behavior, laboratory effects and human disease outcomes remain different kinds of evidence.

The acquired batch remains 52 files / 27 source IDs. This is a research-review extension, not a rerun of the completed 140-hypothesis EDA or a new trained model. Quantitative coverage across sanitation, coatings, packaging, storage, processing and dietary exposure is the next acquisition/analysis gap; the selected residue target and farmer-friendly plant/product workflow remain applicable.
