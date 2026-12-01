# Banana research and product composition records

> Earlier crop-collection proposal. The immediate phase is chemical-to-health evidence; crop/application integration, Product Substitution and T2 are later work. See [current work](../../TODO.md).

Current assessment boundary, 1 December 2026: planting through harvest, inclusive. Prioritise banana growing conditions, product/application histories, interactions and measured crop outcomes at harvest for prevention during cultivation. Post-harvest factors are excluded and washing is not a baseline. Broader historical references remain background; this plan does not establish that a complete growth-period risk dataset exists.

Apply the [current T1 research/source policy](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy) to this sample crop: manufacturer-label composition plus provisional rates/dilution/timing inferred from traceable examples/videos. Investigate banana uptake, edible-part residues, cross-product mixtures and human dose-response; retain unanswered questions. Extend findings to other fruit/vegetable types only with their crop/part/context distinctions.

This is a worked T1 research example using banana. The active research goal covers fruits and vegetables broadly; collection of other crops is organised in [crop properties and coverage](../../research/topics/t09_crop_specific_properties.md). Product Substitution and T2 remain deferred project capabilities. This plan and the blank workbook define collection structure, not completed research or validated findings.

The [initial source review](../../research/notes/T1_SOURCE_REVIEW.md) records candidate repositories, databases and supporting papers, including their evidence limits and access conditions. The [ongoing research log](../logs/RESEARCH_LOG.md) records subsequent findings and open questions, and the [database catalogue](<../../../research notes/catalogues/database_catalog.csv>) tracks candidate data stores. Detailed extraction and dataset validation remain pending.

The [project-wide research hub](../../research/README.md) now organises nine topics, including human digestion/metabolism and cell/health research. Keep useful studies independently of any current claim or database linkage. The banana observation template is one collection format; preserve other datasets in their own source structures until consolidation. This collection plan predates the completed acquired-batch EDA; its quantitative findings are in the dated report archive.

## 1 Research banana growth and the end product

Gather broad, traceable evidence on banana species and cultivars, growth stages, region, cultivation method, temperature, light, rainfall, irrigation, soil or substrate, pH, nutrient needs, fertilisers, pest management and other reported growth factors. Record the conditions under which each finding applies.

Connect those conditions and inputs to documented end-product outcomes where evidence permits: growth duration, yield, fruit size and weight, maturity, composition, nutrition, residues, quality and natural radioactivity. Preserve the distinction between whole-fruit quantities and quantities per unit mass. Record study design and limitations; an association is not automatically a causal effect.

Keep original source files or links in `research notes/` and register them in the workbook. Seek breadth without claiming exhaustive coverage. Identify evidence gaps and prioritise the evidence needed for an initial supported assessment.

## 2 Research products, mixtures and application history

Identify fertilisers, pesticides and other inputs used during banana cultivation, their purpose, exact formulation and market, declared ingredients, usage conditions and supporting sources. Investigate mixtures within each fertiliser, pesticide or other product as well as combinations between products. A product formulation and a farm-prepared mixture are separate records.

Record mixture recipes, component quantities, dilution or final mixture quantity, mixing order, application method, crop stage, timing and application site where reported. Link applications to the same crop context so sequential use and possible residue contact can be investigated.

Assess products individually and in combination, including the PA/PB scenario in the [T1 specification](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy). Record supported reaction products or combined toxicity, conditions, affected endpoints and uncertainty. Missing compatibility evidence remains unknown. Retain these checks when comparing substitutes or passing findings to T2.

## 3 Store the research in Excel first

Use [the starter workbook](../../../data/templates/banana_research_template.xlsx). It is a research collection template, not yet the executable T1 input contract. The same records can later be mapped into database tables without committing to a database engine now.

### Product composition

The intended structure is a product ID linked to its chemical quantities. In Excel, use one row per product-substance observation, rather than adding a new column for every chemical. This allows additional chemicals, formulations and source records without changing the columns.

For the supplied example `productA: nitrate_g = 0, sodium_g = 2`, the corresponding composition entries would be:

| product_id | substance_name | amount | amount_unit | reference_quantity | reference_unit |
|---|---|---|---|---|---|
| productA | nitrate | 0 | g | Not specified | Not specified |
| productA | sodium | 2 | g | Not specified | Not specified |

These are illustrative user-supplied values, not verified product data; they are not inserted into the research workbook. Their quantity basis is unresolved: 2 g in a whole package, per litre and per 100 g have different meanings. Record the source's actual reference quantity and unit before using a value in a calculation. Store numeric amounts as numbers, not strings.

- Preserve the reported chemical form and unit. Do not silently equate an element, ion or compound, or convert between mass and volume without the required information.
- Use `value_status` to distinguish `reported`, `measured`, `estimated`, `unknown` and `not_detected`; these describe how a value is recorded, not independent verification of its source.
- Blank means unknown or unavailable. Zero requires an explicit source-supported zero; an omitted label ingredient or a non-detect must not be converted to zero. Record detection limits and other qualifiers in notes.
- Each formulation/market has a distinct `product_id`. Link every collected observation to a source; preserve conflicting observations as separate records.

### Workbook sheets

| Sheet | One row represents |
|---|---|
| Instructions | Guidance for using the blank template |
| Sources | One paper, label, dataset or other evidence source |
| BananaResearch | One reported growth factor or end-product outcome in a stated context |
| Products | One identified product formulation and market |
| Composition | One substance quantity reported for a product on a stated reference basis |
| Mixtures | One product component of a mixture recipe; repeat the mixture ID across its components |
| Applications | One application event to a crop context, using either a product or a mixture |
| Interactions | One sourced finding about a product combination and its applicable conditions |

Identifiers connect the sheets: `source_id` refers to Sources, `product_id` to Products, and `mixture_id` groups Mixtures rows. For a recipe, repeat consistent final quantity and conditions across component rows. Give an application exactly one of `product_id` or `mixture_id`. Reuse `crop_context_id` for events belonging to the same reported crop, trial or batch; describe that context in notes. In Interactions, `product_ids` is a comma-separated list of the involved product IDs, allowing more than two participants.

For any quantitative observation, preserve its unit and context. Composition uses `reference_quantity` and `reference_unit` for the quantity of original product to which the ingredient amount applies. Applications uses them for the reported dose basis, such as area or solution volume. Mixture component quantities are amounts added; they are not automatically the final chemical concentrations after mixing or reaction. The workbook provides collection fields and simple dropdowns; cross-sheet consistency and scientific applicability still require review.

### Columns

- **Sources:** `source_id`, `title`, `url_or_file`, `publisher`, `publication_date`, `retrieved_date`, `licence`, `coverage`, `methodology`, `limitations`.
- **BananaResearch:** `record_id`, `cultivar`, `region`, `growth_stage`, `cultivation_method`, `category`, `factor_or_outcome`, `value`, `unit`, `value_status`, `conditions`, `source_id`, `notes`.
- **Products:** `product_id`, `product_name`, `manufacturer`, `formulation`, `market`, `purpose`, `source_id`, `notes`.
- **Composition:** `composition_id`, `product_id`, `substance_name`, `substance_identifier`, `reported_chemical_form`, `amount`, `amount_unit`, `reference_quantity`, `reference_unit`, `value_status`, `source_id`, `notes`.
- **Mixtures:** `mixture_id`, `mixture_name`, `product_id`, `product_amount`, `product_unit`, `final_mixture_quantity`, `final_mixture_unit`, `mixing_order`, `conditions`, `source_id`, `notes`.
- **Applications:** `application_id`, `crop_context_id`, `cultivar`, `region`, `growth_stage`, `product_id`, `mixture_id`, `application_date`, `amount`, `amount_unit`, `reference_quantity`, `reference_unit`, `method`, `application_site`, `contact_or_residue_evidence`, `source_id`, `notes`.
- **Interactions:** `interaction_id`, `product_ids`, `substances_involved`, `contact_context`, `conditions`, `reaction_products_or_combined_effect`, `affected_endpoint`, `finding`, `evidence_status`, `source_id`, `limitations`.

## 4 Completion evidence

Research is populated only when records have sources, stated applicability, units and explicit gaps. A populated workbook is not itself a validated assessment method. Confirm supported questions, validated calculations and representative cases before implementing T1 conclusions. T2 and the web app remain later milestones.
