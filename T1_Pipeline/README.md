# T1 — Food Assessment and Product Substitution

The main research task is to investigate potential human harm and its extent from growth chemicals and combinations across products, residues and foods. The [current T1 research/source policy](../docs/specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy) uses manufacturer-label composition and traceable online/video usage baselines; registered labels are optional cross-checks for now. Scientific models, EDA and hypotheses contribute with their applicability and uncertainty recorded.

Python pipeline with two tasks: Food Assessment evaluates potential human-health effects of known growing inputs; Product Substitution compares replacement fertilisers, pesticides and other farming inputs for lower documented health risks while maintaining farming effectiveness and explaining trade-offs. Supported findings inform T2's Crop Rotation Planning.

The current assessment prioritises fresh fruit immediately before eating, including commercial handling and ordinary household washing. Broader EDA remains available. The [report index](../docs/research/reports/README.md) links completed analyses and workbooks; this folder still describes the planned terminal pipeline rather than an implemented assessment application.

The product-and-plant workflow starts with selecting a crop and the farming products used. The planned pipeline resolves manufacturer-label composition and provisional online/video usage assumptions, handles conversions and optional actual-use overrides, runs supported calculations and interaction checks, and returns findings with sources and uncertainty. Rules, reusable scientific models and evaluated trained models may contribute where appropriate.

Planned to run from the terminal with Excel inputs before the web interface. **Current state:** the [first batch](../docs/research/reports/EDA_BATCH_2026-11-30.md) and [follow-up EDA](../docs/research/reports/EDA_FOLLOWUP_2026-11-30.md) are complete under `research notes/`, including pesticide/fertiliser extracts, residues and persistence data. This T1 directory contains documentation only. Manufacturer-label records, sourced usage baselines, quantity bases, assessment-method selection and executable implementation remain pending. Public produce-only exploration and alternative-product comparisons remain in scope.

See the [detailed specification](../docs/specifications/T1_FOOD_ASSESSMENT.md) and [workflow and TODO](../docs/TODO.md).
