# FLORA — Workflow and TODO

**Last updated:** 30 November 2026

**Current stage:** Research / findings (active), across the whole project. Nine topic streams, 100 data/reference candidates, 101 independent research/reference records, 86 produce coverage entries, 54 file routes and 22 qualitative study notes are organised in the [research hub](research/README.md). Banana is a sample case within active fruit/vegetable expansion. Representative file inspection and consolidation remain pending. Correlations are KIV for later EDA; pipeline/web implementation are later milestones.

## 1 Purpose

T1 asks whether the same farming outcome can be achieved with lower documented risks to human health and acceptable trade-offs. T2 uses supported T1 findings alongside farm conditions and costs to select crops and products for three growing cycles.

Develop both as terminal-based Python pipelines with Excel inputs first. Build the two-tab web app after the pipelines work. Detailed requirements live in the [project plan](PROJECT_FLORA.md), [T1 specification](T1_FOOD_ASSESSMENT.md) and [T2 specification](T2_PLANT_PLANNING.md).

## 2 Delivery order

T1 scope and evidence → shared data and Excel inputs → T1 pipeline → T1-to-T2 findings → T2 pipeline → web app.

Within T1, the operational flow is: research/source datasets -> farming-product catalogue -> linked crop/chemical effects and usage profiles -> user selects plant/products -> automatic assumptions and supported calculations/interaction checks -> findings and applicable alternative comparisons. The farmer does not need to calculate quantities. Actual-use details are optional overrides. Rules, reusable scientific models and evaluated trained models can contribute where appropriate.

Research is iterative. Complete the evidence needed for the first supported comparison before implementing its conclusions; broader topics can continue later. Do not wait for answers to every cancer or chemical-interaction question before delivering a narrowly supported assessment.

### 2.1 Current workflow state

This is the current status record; the milestone checklists below track the remaining work.

| Workstream | State | Existing output / next requirement |
|---|---|---|
| T1 user workflow and assumptions | Defined in documentation | Plant/product selection, automatic label/typical-use scenarios, optional overrides and source-linked findings are specified. Executable behaviour is pending. |
| Research and source discovery | Active | Topic notes and inventories exist. Their counts describe source records and discovery coverage, not completed experiments or validated crop profiles. |
| Raw source files and scientific observations | Acquisition/validation pending | File routes and failed/unreadable access outcomes are recorded. No raw scientific dataset has been acquired; the observation workbook is blank. |
| Farming-product catalogue | Source routes identified; population pending | Shopping/manufacturer/registered-label candidates are documented. Representative product/formulation/composition records still need acquisition and review. |
| Crop/product usage profiles | Policy defined; records pending | Label directions, sourced typical use and explicit scenario assumptions will supply defaults. Actual application records remain separate. |
| Data linking, consolidation and EDA | Pending selected-file inspection | Resolve chemical/crop/product identities, units, conditions and sample provenance; then inspect coverage and perform our own EDA. |
| Calculations and model evaluation | Planned | Select a supported endpoint and outcome data, inspect existing methods, establish a baseline and evaluate applicability/error before implementation or training. |
| T1 terminal pipeline | Not implemented | T1 directory currently contains its README; build the Excel-driven assessment after the relevant data/method checks. |
| T1-to-T2 exchange and T2 pipeline | Later milestones | Preserve supported product comparisons, mixture conditions, assumptions and uncertainty for planning. |
| Web interface | Later milestone | Build after the terminal pipelines work; retain plant/product selection and optional edits to defaults. |

### 2.2 Next work in order

1. Continue focused research while inspecting representative source datasets and their reuse/access conditions.
2. Acquire a small representative product set from shopping/manufacturer/registered-label sources; resolve exact formulations, composition and quantity bases.
3. Populate crop-specific usage profiles and link one worked crop/product scenario to applicable effects, interaction and exposure/health research.
4. Consolidate and inspect the selected data, then conduct EDA and evaluate a calculation/model for a defined endpoint.
5. Implement and check the supported T1 terminal workflow, preserving source-backed findings and explicit gaps. Continue broader crop/product collection alongside it.

## 3 Completed setup

- [x] Agree on FLORA's purpose, two workstreams and T1-first priority.
- [x] Establish the repository folders and their purpose descriptions.
- [x] Document terminal-first delivery with Excel inputs and shared functions in `code_template/`.
- [x] Consolidate detailed specifications under `docs/` and provide a concise root README.
- [x] Align the T1 specification, pipeline README and workflow state with product/plant selection, automatic usage assumptions, catalogue acquisition and optional model evaluation.

## 4 Delivery milestones

### 4.1 Define and research the first T1 comparison — next priority

**Purpose:** Choose a question that available evidence can actually answer.

- [x] Review the supplied GitHub discovery links and selected mixture/food-safety resources; document the [initial source review](T1_SOURCE_REVIEW.md) with supporting banana papers and limitations.
- [x] Establish the [ongoing research log](RESEARCH_LOG.md) and a [20-entry database catalogue](../research/database_catalog.csv), including mixture-data sources, project reports, theory, use cases and open questions.
- [x] Document the broadened research scope, eight topic streams, independent literature collection, 50-entry data catalogue, named-file routes and Excel navigation view.
- [x] Extend the collection to 65 data/database candidates, 42 independent research records and 28 file routes; preserve overlap, access and review-depth notes.
- [x] Broaden active collection to fruits and vegetables: nine topics, 85 data/reference candidates, 70 independent research records, 39 file routes and an 86-entry coverage map with explicit review depths.
- [x] Extend chemical-food-health research to 100 data/reference resources, 101 independent research records, 54 file routes and 22 source-linked study notes; preserve exposure/endpoint distinctions and access limits.
- [ ] Continue collecting useful research across topics without requiring a supporting claim, linked project report or dataset.
- [ ] Prioritise chemical entry/change in edible food and human exposure/risk: ingredients/coformulants, residues/metabolites, environmental and food-contact contaminants, processing, mixtures and health endpoints.
- [ ] Investigate human digestion, absorption, metabolism, excretion, gut microbiota, cell/genetic effects and health data alongside farming/product/food research.
- [ ] Inspect representative available files and reconcile versions/overlapping sources before consolidating datasets; keep correlations and causal analysis for our later EDA.
- [ ] Continue source discovery and track updates, contradictory findings, access limitations and evidence gaps in the research log.
- [ ] Verify PANORAMIX archive contents/licence, banana trial exports and banana residue-data coverage on representative samples.
- [ ] Extract and check representative crop treatment/outcome and mixture records; banana, tomato and lettuce are available study-data candidates.
- [ ] Review existing food-assessment and alternative-comparison tools; record reuse opportunities and gaps.
- [x] Choose banana as the initial research crop and document the [research collection plan](BANANA_RESEARCH.md).
- [ ] Gather crop-specific growth, composition, input/mixture, residue, processing and human-response research across the fruit/vegetable coverage map; banana remains one sample.
- [ ] Select an initial worked crop/region, farming purpose, current practice and alternatives based on evidence availability; continue broader crop collection in parallel.
- [ ] Define the human-health endpoints, what counts as an equivalent farming outcome and which trade-offs to compare.
- [ ] Inventory data sources, licences, geographic coverage and validated assessment methods.
- [ ] Compare existing tools for evidence quality, required inputs and gaps; verify candidate resources before adopting them.
- [ ] Record relevant product ingredients, application conditions, water or environmental pathways, interactions and transformation products where supported.
- [ ] Research product combinations and contact conditions, including tank mixing and sequential applications with residue overlap; distinguish individual-product findings from reaction products or combined toxicity and record unknown interactions explicitly.
- [ ] Separate evidence of human harm from plant damage, produce changes and hypotheses requiring further research.
- [ ] Record why each current or alternative practice is used, including effectiveness, nutrition, cost and short- and long-term evidence gaps.

**Done when:** A documented comparison has traceable sources, defined applicability and an explicit statement of what can and cannot be concluded. If evidence is insufficient, narrow the question or document the gap before implementing a comparison.

### 4.2 Prepare shared data and the T1 Excel input

**Purpose:** Make research usable through consistent, reproducible records.

- [x] Clarify the product-and-crop workflow: automatic label/typical-use scenarios, optional actual-use overrides, retailer discovery linked to verified formulations, and endpoint-specific model evaluation.
- [ ] Inspect representative retailer/manufacturer/registered-label records and select catalogue acquisition routes, coverage and reuse terms.
- [ ] Define sourced crop/product usage profiles with original units, defaults/ranges, provenance and assumption policy; preserve unknowns and existing application-history records.
- [ ] Select a model task only after inspecting suitable outcome data; compare reusable scientific models and simple baselines before training.
- [x] Create a blank [banana research workbook](../data/banana_research_template.xlsx) covering sources, growth and outcomes, products, composition, mixtures, applications and interactions.
- [ ] Populate and review representative sourced records, including chemical quantity bases and unknowns; confirm the starter fields before adopting the executable T1 input schema.
- [ ] Finalise identifiers and fields for plants, products, ingredients, interactions and evidence using the starter research records.
- [ ] Include product formulation links, application timing and sites, possible contact, residue overlap, reaction products, affected endpoints and evidence in the T1 input and shared interaction records.
- [ ] Preserve original source data and create documented cleaning and validation steps.
- [ ] Conduct EDA where needed to assess coverage, missing values, units or conflicting observations.
- [ ] Compare species, cultivars, regions and sample sizes where relevant; retain bananas as the starting research interest for natural radioactivity without limiting the entire assessment to bananas.
- [ ] Define T1 Excel sheets, columns, units, required values and how unknown information is represented.
- [ ] Create a small input template under `data/` and representative cases under `test_cases/`.
- [ ] Define the T1 result format, including findings, alternative comparisons, evidence, assumptions and limitations.
- [ ] Record data and assessment-rule versions so results can be traced and reproduced.

**Done when:** A representative plant/product selection maps to reviewed product composition, a sourced usage scenario and applicable evidence records, with quantity bases and optional actual-use overrides defined. Spreadsheet structure and result format are documented; missing or invalid information has explicit handling and no invented values hide gaps.

### 4.3 Implement and check the T1 terminal pipeline

**Purpose:** Produce evidence-backed assessments and comparisons from Excel inputs.

- [ ] Define the supported terminal command and Python dependencies.
- [ ] Implement Excel reading, input checks and identity matching.
- [ ] Resolve the selected product/formulation and crop to composition and usage profiles; perform quantity conversions and apply documented defaults/ranges or optional overrides.
- [ ] Evaluate scenario assumptions and supported sensitivity/ranges; carry source/version and supplied/assumed/measured status into outputs.
- [ ] Implement only assessment and comparison logic supported by the selected evidence and methods.
- [ ] Share genuinely reusable functions through `code_template/`; keep T1-specific behaviour in `T1_Pipeline/`.
- [ ] Write results with source references, applicable conditions, uncertainty and clear missing-data explanations.
- [ ] Check representative comparisons, ambiguous products, missing fields and invalid units against expected outcomes.
- [ ] Check product/plant-only inputs, label versus typical-use scenarios, optional overrides, unresolved defaults, quantity bases and unsupported model inputs without requiring farmer-side calculations.
- [ ] Check individual PA/PB assessments against a documented harmful combination, sequential residue contact, condition-dependent compatibility, unknown interactions and substitute compatibility with the remaining products.
- [ ] Document a reproducible example run and its limitations.

**Done when:** T1 runs from the terminal on the documented Excel template and returns checked results. Missing evidence is not treated as evidence of lower risk; no unsupported safe/unsafe score or cancer-prevention claim is produced.

### 4.4 Define the T1-to-T2 exchange

**Purpose:** Let planning use T1 findings without losing their conditions or uncertainty.

- [ ] Define the fields T2 consumes: crop, farming purpose, compared choices, applicable conditions, findings, trade-offs, evidence, uncertainty and versions.
- [ ] Carry product-combination findings and applicable contact or sequencing restrictions into T2 without losing their conditions or treating unknown compatibility as safe.
- [ ] Define how T2 handles unsupported, outdated, conflicting or unknown findings.
- [ ] Check that a finding cannot be applied to a different crop, purpose or condition without supporting evidence.

**Done when:** A representative T1 finding can inform a T2 choice with its evidence and limits intact. The file or storage format remains to be selected.

### 4.5 Implement and check the T2 terminal pipeline

**Purpose:** Generate feasible three-cycle plans using farm inputs and applicable T1 findings.

- [ ] Confirm the first hydroponic system, crop set, region and optimisation objective.
- [ ] Review existing farm planning workflows, scheduling software and scientific models for reuse.
- [ ] Gather crop requirements, sequencing constraints, product compatibility, inventory and cost evidence.
- [ ] Conduct EDA where needed to check coverage, missingness, units and variability in planning data.
- [ ] Define the T2 Excel template and result format.
- [ ] Implement suitability checks, crop-history constraints and three-cycle sequence generation.
- [ ] Apply relevant T1 findings to product and crop choices while preserving agronomic constraints.
- [ ] Calculate inventory use, required purchases and supported costs without double-counting stock.
- [ ] Compare alternatives against a stated baseline and explain infeasible scenarios.
- [ ] Validate the simplest feasible planning model before expanding optimisation objectives.
- [ ] Check constraints, nutrient and inventory balances, missing data and expected example plans.
- [ ] Document a reproducible terminal run.

**Done when:** T2 returns checked, feasible plans or clear explanations of why no supported plan can be produced. Used nutrient solution is handled separately from unused stock, with reuse considered only where evidence permits.

### 4.6 Build the web app — later

**Purpose:** Make the working pipelines accessible through two tabs.

- [ ] Confirm that both terminal pipelines meet their completion criteria.
- [ ] Choose the interface and hosting tools based on the working pipelines.
- [ ] Build T1 and T2 forms that reuse the pipeline functions and validation.
- [ ] Display results, evidence, uncertainties and downloads in plain language.
- [ ] Check complete user workflows before release.
- [ ] Add appropriate automated checks, dependency configuration, deployment steps and recovery instructions as implementation and hosting are introduced.

**Done when:** Both tabs reproduce the checked pipeline behaviour and have a documented, repeatable release process.

## 5 Decisions still open

- First supported worked crop/region, farming purpose and comparison endpoints; banana remains a sample candidate within broad fruit/vegetable research.
- Evidence sources and validated assessment methods suitable for that scope.
- Initial catalogue market/coverage, acquisition route and reuse terms; matching retailer listings to exact formulations.
- Specific usage-profile values/ranges and scenario-selection policies; label/typical-use defaults and optional overrides are already agreed.
- Any trained model's first endpoint, labelled dataset, baseline and evaluation criteria; training has not started.
- Excel schemas, result formats and the T1-to-T2 exchange format.
- First T2 objective and supported hydroponic scenario.
- Application framework, database and hosting.

Resolve these at the relevant milestone using repository evidence and research. Keep broader soil-based planning, additional farming methods and expanded assessment topics in scope without treating them as prerequisites for the first release.

## 6 Documentation maintenance

Keep progress, next steps and development checklists in this document. Keep READMEs brief and focused on purpose and scope; maintain detailed requirements in the specifications. Update the relevant specification when requirements change, and mark a TODO complete only when its output exists and has been checked as appropriate. Candidate tools and research hypotheses remain provisional until validated.
