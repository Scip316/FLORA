# FLORA Vitality — Food Assessment and Product Substitution

This specification covers **Tab 1 of Project FLORA**, the initial project priority. In the product-and-plant workflow, a user selects a fruit or vegetable and the farming products used. FLORA resolves product composition and usage assumptions, performs supported calculations and interaction checks, and explains effects on the crop/harvested food and potential human-health implications. Actual usage details are optional overrides. Public produce-only exploration remains available.

This specification describes planned behaviour. The [first batch](../research/reports/EDA_BATCH_2026-11-30.md) and [follow-up EDA](../research/reports/EDA_FOLLOWUP_2026-11-30.md) are complete, including pesticide and fertiliser catalogue extracts, residue monitoring and persistence data. Manufacturer-label matching, inferred usage-baseline population, quantity bases, assessment consolidation and model/calculation evaluation remain pending. Current progress and next actions are maintained in [workflow and TODO](../TODO.md#21-current-workflow-state). See the [overall project plan](../PROJECT_FLORA.md) and the later [Plant Planning workstream](T2_PLANT_PLANNING.md).

## 1 Purpose and intended experience

The central research question is: **What do fresh fruits contain after growing, harvesting, commercial handling, storage and ordinary washing, how do substances and residues interact along that route, and what could exposure through eating the raw edible portion mean for human health?**

The active fruit pathway ends immediately before eating: species/cultivar and edible part; soil and irrigation; fertilisers, pesticides and other growth inputs; harvest and ripening; commercial washing, sanitation and coatings; packaging, transport, storage and spoilage; ordinary household washing and peeling where applicable. Compare the fruit as sold with the raw edible portion after ordinary washing where compatible measurements exist. Washing is an operation to investigate, not an assumption that all residues disappear. Cooking, frying, juicing, jams and other manufactured fruit products are retained as background rather than the active assessment pathway. Digestion and human-health research remain relevant for interpreting exposure to what is present in the raw fruit; they do not extend the fruit-treatment history beyond this boundary. Broader fruit/vegetable collection and the selected concentration target remain applicable. Record useful, unchanged and adverse outcomes. The [whole-fruit lifecycle review](../research/notes/FRUIT_LIFECYCLE_RESEARCH.md) maps sources and gaps.

Uncertain chemical-food-health relationships are a core FLORA investigation. Explore dose-response, duration, repeated exposure, mechanisms and combined effects through research, EDA, scientific calculations and evaluated models. Record observed findings, published interpretations, inferred scenarios, model estimates, hypotheses and unknowns separately. Where the available data cannot establish the degree of harm, identify the missing measurement or experiment and keep the question in the research backlog.

Continue EDA across all acquired datasets alongside the fresh-fruit assessment. Background cooking/processed-food, growth, composition, mixture and health-reference analyses remain useful in their own contexts. Run concentration associations and K-means/EM on compatible cohorts now; missing clinical or application data does not stop analyses that the available observations support. Keep source programmes, commodity/portion bases and targets separate. See the [continued EDA](../research/reports/RAW_FRUIT_EDA_2026-11-30.md).

Compare the current product or practice with alternatives for a particular crop and purpose. Explain why each option is used and compare farming effectiveness, nutritional effects, costs and short- and long-term human-health evidence where data permit. The public food-assessment experience remains part of this tab: what can the available evidence tell someone about their produce, and what remains unknown?

Here, “harm” primarily means harm to human health. Cancer and harmful changes to human cells are research endpoints to investigate, not assumed consequences of chemical use. Plant damage or altered fruit properties alone do not establish harm to people. Research may cover direct application, irrigation water, environmental exposure, mixtures and transformation products, subject to available evidence.

The tab should explain concerns involving fertilisers, pesticides, chemical interactions, environmental contamination, bioengineering and other relevant factors in plain language. It should distinguish a substance's potential to cause harm from evidence of exposure in the specific food being assessed.

A user starts with a fruit or vegetable type, adds details they know and receives a sourced explanation. Someone who only knows the produce type should still be able to explore general information, with the limited specificity clearly stated. More detailed records or measurements can support a more specific assessment.

The research goal covers fruits and vegetables broadly, with banana as one sample case. Collect crop-specific growth/end-product research, product formulations, mixtures, application histories, processing and human-response context. The [banana research plan](../research/plans/BANANA_RESEARCH.md) and its starter workbook remain a worked example; [crop properties and coverage](../research/topics/t09_crop_specific_properties.md) tracks active expansion. Do not transfer chemical profiles or compatibility findings between crops without checking species, cultivar, edible part, preparation and conditions.

### 1.1 Agreed end-to-end workflow

1. Gather research and source datasets covering chemical effects on crops/food and human exposure/risk.
2. Build a catalogue of farming products, including fertilisers, pesticides and other inputs, using manufacturer product labels for composition. Retailer and existing registry records can assist discovery and identity matching.
3. Link product ingredients and quantities to crop-specific effects, residues, transformations, interactions and health references. Preserve formulation, units, conditions and provenance.
4. Let the user select the plant and products. Resolve usage scenarios from manufacturer directions where available and traceable online examples/videos for provisional rates, dilution, timing and frequency, with optional actual-use overrides.
5. Run applicable conversions, evidence retrieval, calculations and interaction checks. Reuse scientific models or evaluate trained models for defined endpoints where the outcome data support them.
6. Return findings and supported estimates with their assumptions, sources, uncertainty and missing evidence. Use applicable findings for alternative-product comparisons and the later T2 exchange.

The code performs the calculations; the farmer is not required to derive ingredient loads or exposure values. Gathering sources, populating product records, validating methods and implementing the application are separate stages.

### 1.2 Current research direction and source policy

For the current research phase, manufacturer product labels are the composition source. Match the manufacturer, product and formulation; retain the label URL or image, version/date when available, declared chemical forms and quantity basis. Existing registration databases remain useful reference data. Obtaining a registered label is optional cross-checking and is not a prerequisite for starting the catalogue or EDA.

Rates, dilution, application method, timing and frequency may be inferred from online examples, demonstrations and videos as provisional baselines. Save the source URL, publisher/creator, date where available, video timestamp or relevant passage, crop/product context, original values and units, and the inference used. One example can seed an initial scenario. Keep a chosen value or range traceable; it is not a measured farm record or a representative average merely because it appears online. Record source disagreements and unresolved units explicitly. Farmer-side calculations remain unnecessary; actual-use information is an optional override.

The human-health uncertainty is the subject of the research: connect declared inputs and use scenarios to plant uptake, edible-part residues, persistence, processing, ingestion, metabolism and potential health effects. Investigate mixtures within each product, A+B+C combinations across products, sequential applications whose residues overlap, and combinations across foods or meals. Study whether combined effects increase, decrease or remain unchanged, through chemical transformations or biological action; a new reaction product is not required for every interaction.

The example of two individually acceptable dishes becoming harmful together motivates an interaction question. It is not evidence that any particular food pair is poisonous. For each candidate combination, retain the identities, quantities, contact location, timing, dose, duration, population or test system, endpoint and uncertainty. Estimate the extent of harm when the method and data permit, and label unresolved relationships as research questions rather than established toxicity or safety.

## 2 Planned inputs

| Input group | Examples | Intended use |
|---|---|---|
| Produce identity | Fruit or vegetable type; species and cultivar when known | Match relevant plant properties and evidence |
| Origin | Country, region or farm | Select geographically relevant information without assuming origin determines safety |
| Agricultural products | Fertiliser and pesticide names, formulations or known ingredients | Match product records and documented effects |
| Application history | Optional actual amount, concentration, frequency, method and dates | Override the automatic usage scenario and improve applicability when known |
| Product contact history | Products used together or sequentially, mixing order, application sites, time between applications and known residue overlap | Identify possible product-to-product contact in mixtures, on produce or in the growing environment |
| Growing conditions | Soil, water, cultivation method and environmental conditions | Identify relevant context and possible exposure pathways |
| Genetics and bioengineering | Known cultivar, trait or modification and supporting information | Retrieve evidence about the specific trait or product |
| Produce and handling details | Size, weight, maturity, harvest date, storage and transport | Support applicable composition and handling assessments |
| Post-harvest and washing history | Known commercial washing/sanitation, coatings, packaging contact, ripening, storage, household washing and edible portion; peeling where applicable | Identify changes between harvested fruit, fruit as sold and the raw edible portion before eating |
| Measurements | Laboratory results, sample date, units and test method | Support sample-specific findings where appropriate |

Only produce type is the starting input. Other fields should allow an explicit unknown value. The app must distinguish user-reported information from independently verified records and measurements.

### 2.1 Product-and-crop assessment with automatic usage scenarios

For the farming-product workflow, the normal starting interaction is selecting a plant and the products used. FLORA should perform conversions and populate supported usage assumptions internally. Farmers should not need to calculate ingredient quantities, dilution or exposure themselves. Actual application details remain optional overrides; the public produce-only exploration described above remains available.

Resolve defaults in this order:

1. Use the identified manufacturer product label for composition and any applicable usage directions it supplies, retaining formulation, version, quantity basis and stated context. A registered label is an optional reference for this phase.
2. Use traceable online examples or videos to infer provisional rates, dilution, method, timing and frequency where a baseline is needed. Record the original example and the inference, including a video timestamp when relevant. Preserve any conflict with manufacturer directions. An example-based scenario is distinct from an observed farming average.
3. When evidence supports a range, assess bounded scenarios. If a representative point is selected, record the selection policy and bounds; an arbitrary midpoint is not an observed average. Preserve dependencies between conditions rather than combining incompatible extremes.
4. Leave unresolved fields unknown and return the documented findings that remain applicable. Do not invent missing composition or a crop-specific use to make a calculation run.

Show a concise statement such as "Manufacturer-label composition; usage inferred from an online example", with assumptions and source/timestamp available to inspect and edit. Report ranges or sensitivity where justified. These outputs describe the stated scenario; they are not measurements of what happened on the user's farm or of the harvested food. Provenance should distinguish manufacturer declarations, example/video-based baselines, observed averages, explicit assumptions, user reports, model predictions and laboratory measurements.

Pesticide labels can specify application sites/rates and other use conditions; see [EPA label guidance](https://www.epa.gov/pesticide-labels/label-review-training-module-3-special-issues-page-11). These directions provide a default-use source rather than proof of actual application.

## 3 Assessment scope

### 3.1 Chemical use and interactions

- Research fertiliser and pesticide ingredients, application conditions, persistence and documented effects on produce.
- Investigate excessive usage using available amounts, timing, conditions and evidence; do not infer excess solely from a product name.
- Record direct chemical reactions separately from nutrient interactions, uptake effects, environmental processes and possible dietary exposure.
- Investigate questions such as nitrate–chloride interactions with their relevant conditions and supporting sources, rather than presuming a harmful reaction.
- Explain whether a finding concerns crop health, produce composition, consumer exposure or a combination of these.

#### 3.1.1 Product-to-product contact and combined effects

Assess the products used on the same crop as a combination as well as individually. Track each product's formulation and known ingredients, how and when it was applied, and whether products or their residues could meet in a spray tank, on the banana or other produce, or through water, substrate or soil. Separate applications do not rule out contact if residues persist; record whether contact is reported, measured or only possible.

For example, Product A (PA) and Product B (PB) might each have no identified issue when used separately under specified conditions, yet their contact could produce a toxic substance or another harmful combined effect. This is an illustrative assessment scenario, not a finding about named products. Check evidence for the combination rather than inferring compatibility from the individual assessments.

- Record the products and implicated ingredients, concentrations or doses, timing, contact location and relevant conditions such as pH, temperature and persistence where known.
- Investigate documented reaction products and combined toxicity, including effects that do not require a new chemical reaction. Distinguish these from physical incompatibility or reduced farming effectiveness.
- Explain the mechanism where established, the affected endpoint (plant, applicator or consumer), exposure pathway, evidence and uncertainty. A contact hazard alone does not establish exposure or harm from eating the produce.
- Report a documented concern under its applicable conditions, evidence supporting compatibility within its tested scope, or insufficient evidence. Missing interaction data must remain unknown.
- Evaluate replacement products against the other products and residues in the scenario; an individually preferable substitute may still have an incompatible combination.
- Extend the research to residues and natural food constituents coming together during preparation, within a meal or after ingestion. Investigate the pathway and extent of combined health effects without assuming that every co-occurring food or chemical pair is harmful.

### 3.2 Bioengineering and plant properties

- Cover genetics, selective breeding and bioengineering where relevant evidence exists.
- Assess the identified cultivar, trait or product rather than treating bioengineering status as a safety verdict.
- Include nutritional and mineral composition, maturity and physical quality where supported.
- Preserve the original research interest in natural radioactivity in bananas, including variation by cultivar, origin and sample characteristics. Distinguish total activity from activity per unit mass.

### 3.3 Environmental and handling factors

- Investigate documented contaminants, heavy metals, pathogens and other biological hazards where the data support assessment.
- Consider soil, irrigation water, growing method, harvest timing, storage and transport when relevant information is available.
- Keep regional monitoring findings separate from results for a particular item or batch.

### 3.4 Human-body research and independent literature collection

Research how food constituents, farming inputs, mixtures, residues and transformation products behave after ingestion: digestion/bioaccessibility, absorption, distribution, metabolism (including bioactivation and detoxification), excretion, internal exposure and gut microbiota. Collect related work on cellular stress, mutation and other genetic damage, gene expression, epigenetics, endocrine activity, organ effects, development and other health outcomes. Preserve dose, duration, organism/cell system, endpoint and uncertainty; these endpoint types are not interchangeable.

Maintain useful research across the whole project as an independent collection, rather than requiring each source to support an existing claim or link to a dataset/project report. This includes papers, theory, theses, project findings and methods alongside data resources. See the [topic-based research hub](../research/README.md). Acquisition and descriptive EDA are now authorised and the first batch is complete; causal health effects remain unestablished, and eventual assessment findings still require applicable sources.

## 4 Data and knowledge base

Use the shared FLORA Core concepts rather than building an independent, incompatible catalogue for this tab.

| Record type | Planned contents |
|---|---|
| Plant | Common and scientific names, cultivar, properties and applicable evidence |
| Agricultural product | Name, manufacturer, formulation, market, ingredients, declared concentrations and source documents |
| Substance | Identifier, names, units and evidence-backed properties |
| Interaction | Linked product formulations and substances, contact context, mechanism, reaction products or combined effects, conditions, affected crops and endpoints, observed impact, evidence and uncertainty |
| Application | Product, amount, timing, method, application site, mixing or sequential-use history, known residue overlap, growing context and provenance |
| Usage profile | Product/formulation and crop/context links; manufacturer label or online example/video URL, publisher/date/timestamp where available; original and inferred rate/dilution/timing/frequency, units, ranges and selection policy; distinct from measured applications |
| Measurement | Sample identity, analyte, result, unit, date, method and reporting limits where available |
| Assessment reference | Applicable jurisdiction, crop, substance, criteria, effective date and source |
| Evidence | Source URL, publisher, dates, licence, methodology, coverage and limitations |

Keep product formulations distinct when their composition or market differs. Undisclosed ingredients and unavailable concentrations remain unknown. Do not infer a complete chemical composition from a product's name or a partial label.

### 4.1 Catalogue acquisition and source verification

Retail/shopping catalogues may seed product discovery: names, brands, package sizes, prices, identifiers and links. Match each listing to the manufacturer's product/formulation and use its product label for declared composition. Usage baselines may come from traceable online examples/videos under section 1.2. Registered-label resources are optional cross-checks; retain source conflicts rather than silently merging them.

Existing research candidates include CDFA/Washington fertiliser records (DB041-DB042) and EPA PPLS/APPRIL/PPIS (DB043-DB044). The [CDFA database](https://apps1.cdfa.ca.gov/fertilizerproducts/) includes reviewed labels and available product-metal information; [EPA's product-search guide](https://www.epa.gov/ingredients-used-pesticide-products/how-search-information-about-pesticide-ingredients-and-labels) describes pesticide identity and label resources. Coverage and market applicability still require inspection.

Retain reported nutrient/chemical forms and their quantity bases. A guaranteed nutrient analysis or disclosed active-ingredient list is not necessarily a complete molecular formulation. Store original declarations separately from normalised values and link reusable usage profiles to product, crop and context. Each profile needs a source, version, parameter values/ranges and provenance status; the executable schema remains to be selected.

## 5 Planned assessment workflow

### 5.1 Terminal-first delivery

Implement this task as Python code in `T1_Pipeline/`, using an Excel input template under `data/`. Start with a terminal entry point that validates the spreadsheet, runs the supported assessment and comparison steps, and writes results. Define the Excel columns and command when the first supported assessment scope is confirmed.

Reuse suitable functions from `code_template/`; keep T1-specific scientific logic in `T1_Pipeline/`. Place representative inputs and expected results in `test_cases/`. The `app/` folder is reserved for future implementation until both T1 and T2 pipelines work; it currently contains only its purpose README.

### 5.2 Assessment steps

1. Validate the selected crop/products, identities and units; load applicable usage profiles and record supplied, assumed and unresolved inputs. Actual usage details are optional overrides.
2. Match the produce and named products to supported database records.
3. Retrieve evidence applicable to the crop, location, ingredients and reported conditions.
4. Check possible contact between the submitted products or their residues against supported interaction evidence, including relevant combinations involving more than two products where evidence exists. Repeat this check for proposed substitutes and retain unknown ingredients or contact conditions as limitations.
5. Determine whether the result can be general information, a contextual assessment, a validated estimate or a measurement-based comparison.
6. Investigate the chemical-food-health questions through EDA, mechanistic research and suitable calculations or models. Keep exploratory estimates and hypotheses separate from validated estimates; evaluate scenario ranges and sensitivity. Required inputs may be measured, supplied or explicitly inferred, with their provenance attached.
7. Return findings with their sources, applicability, uncertainty and unresolved questions.

Product use alone must not be converted into an invented residue concentration. Regulatory comparisons require an applicable reference and suitable result; dietary exposure calculations additionally require the inputs specified by the chosen method.

An applicable validated residue/exposure model may use the declared usage scenario to produce an estimate, with its input assumptions, applicability and uncertainty attached. A manufacturer rate by itself supplies no universal transfer factor from product applied to residue in edible food.

## 6 Expected output

- A comparison of current and alternative farming choices for the same crop and purpose, stating documented human-health concerns, effectiveness, nutrition, costs, time horizon and unresolved trade-offs where evidence is available.
- Findings for T2 that retain the relevant crop, product, conditions, exposure assumptions, evidence and uncertainty. Missing evidence must not make an alternative appear safer.
- A readable summary of the submitted information and its provenance.
- Automatically resolved usage assumptions, their sources and optional overrides, with concise scenario labels and supported ranges/sensitivity.
- Relevant plant and product properties.
- Potential concerns, their mechanisms and the conditions under which they apply.
- Product-combination findings identifying the products and ingredients involved, possible contact or residue overlap, documented reaction products or combined effects, affected endpoints, applicable conditions and evidence gaps. Pass applicable compatibility restrictions to T2 with the supporting evidence.
- Clearly separated measured findings, modelled estimates, research-based interpretations and unknowns.
- The health endpoint and estimated magnitude, dose-response, duration or frequency of concern where supported; explicit hypotheses and validation needs where the extent remains uncertain.
- Applicable comparisons where the supporting data are sufficient.
- Sources, limitations and the additional records or testing needed to resolve important uncertainties.

Do not present an unsupported numerical “unsafe score” or a definitive safe/unsafe label. Missing information is not evidence of safety or harm. The application supports understanding and assessment; it does not replace laboratory testing of a particular item or batch.

## 7 Implementation constraints

The Python application and storage tools in the overall plan remain candidates until research establishes their suitability. Machine learning is optional and requires a defined task and adequate data.

Candidate modelling tasks include residue decline, crop uptake, processing factors and defined experimental interaction endpoints. Reuse suitable existing models before training a replacement. Product catalogue entries and paper text alone do not provide labelled outcome data for these tasks.

Evaluate a candidate against a simple baseline on genuinely held-out studies, batches or other relevant groups, checking for shared-data leakage. Document the endpoint, dose/time units, applicability to crops/chemicals/formulations, prediction error and uncertainty. Unsupported extrapolation must remain identifiable. Chemical-toxicity models should also follow relevant [OECD validation principles](https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/assessment-of-chemicals/oecd-principles-for-the-validation-for-regulatory-purposes-of-quantitative-structure-activity-relationship-models.pdf); this does not establish that a particular model is suitable for FLORA.

Rule-based checks, evidence retrieval, scientific models and trained models can be composed where appropriate. Research, source-file validation and the first descriptive EDA batch have begun supplying inputs; assessment-specific dataset selection, applicability checks and method evaluation remain prerequisites. This specification does not authorise an unsupported universal risk predictor or start model training.

## 8 Initial release criteria

- Supported produce and assessment questions are explicitly documented.
- Every substantive finding is traceable to a source or a documented calculation.
- Unknown products, ambiguous identities and insufficient inputs produce clear limitations.
- Units, sample context, geographic applicability and evidence dates are checked.
- General evidence cannot be mistaken for a measurement of the user's food.
- Selecting a supported crop and product can resolve a reviewable usage scenario without requiring the farmer to perform calculations; overrides and missing defaults have explicit handling.
- A representative product-selection run demonstrates composition lookup, quantity-basis conversion, automatic defaults and optional overrides, combination checks and source-linked output. Unsupported inputs remain explicit rather than receiving a fabricated result.
- Representative cases distinguish individual-product findings from a documented harmful PA/PB combination, sequential applications with residue overlap, condition-dependent compatibility and unknown interactions. A substitute must be checked against the remaining products as well as individually.
- The interface remains usable by people without agricultural or chemistry expertise.
