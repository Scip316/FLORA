# FLORA research and findings log

**Phase:** Research / findings (active).  
**Last reviewed:** 30 November 2026.

This is the ongoing record of source discovery, independent literature, project reports, theory, candidate datasets and open questions across FLORA. Start with the [topic-based research hub](research/README.md). Useful related research is retained without requiring it to support a claim or link to a dataset. Correlations are KIV for later dataset selection and EDA. Implementation milestones remain later work. Entries describe the evidence actually reviewed; finding a source is not validation of a FLORA recommendation.

## Research records

- [Initial GitHub, database and paper review](T1_SOURCE_REVIEW.md): preserves the five user-supplied links, earlier candidates, banana papers and their applicability limits.
- [Database catalogue](../research/database_catalog.csv): 50 entries that can be opened in Excel. Each has an ID, contents, evidence type, scope, access/format, reuse status, source links, review date and next check. Includes earlier databases and newly discovered resources.
- [Banana collection plan](BANANA_RESEARCH.md): growth conditions, products, mixtures, composition and end-product records.
- [Blank research workbook](../data/banana_research_template.xlsx): collection template; no scientific observations have been populated yet.
- [Research and delivery tasks](TODO.md): current phase and remaining work.

Keep earlier evidence and updates traceable. Add a dated entry for each substantive research pass, reference stable database IDs where relevant, and distinguish new findings from revised interpretations. Store original source files or structured inventories under `research/` and keep narrative logs under `docs/`.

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

- **DB002:** [EPA CPDat](https://www.epa.gov/chemical-research/chemical-and-products-database-cpdat) stores product ingredients and use information. Its [ChemExpo guide](https://comptox.epa.gov/chemexpo/static/user_guide/specific_data.html) documents CSV exports with available composition/weight fractions. Actual banana farming-product coverage is still to be checked.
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

Created the [research hub](research/README.md) with eight topic pages, expanded the [data catalogue](../research/database_catalog.csv) from 20 to 50 entries while preserving original metadata/IDs, and added [28 independent literature/reference records](../research/literature.csv). An [Excel view](../research/research_catalog.xlsx), [16 named-file groups/routes](../research/downloads.csv), and [access checks](../research/access_checks.csv) make the collection navigable.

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
