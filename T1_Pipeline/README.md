# T1 — Food Assessment and Product Substitution

Python pipeline with two tasks: Food Assessment evaluates potential human-health effects of known growing inputs; Product Substitution compares replacement fertilisers, pesticides and other farming inputs for lower documented health risks while maintaining farming effectiveness and explaining trade-offs. Supported findings inform T2's Crop Rotation Planning.

The product-and-plant workflow starts with selecting a crop and the farming products used. The planned pipeline resolves catalogue composition and label/typical-use assumptions, handles conversions and optional actual-use overrides, runs supported calculations and interaction checks, and returns findings with sources and uncertainty. Rules, reusable scientific models and evaluated trained models may contribute where appropriate.

Planned to run from the terminal with Excel inputs before the web interface. **Current state:** research and data preparation; this directory contains documentation only. Product catalogue population, validated calculation/model selection and executable pipeline implementation remain pending. Public produce-only exploration and alternative-product comparisons remain in scope.

See the [detailed specification](../docs/T1_FOOD_ASSESSMENT.md) and [workflow and TODO](../docs/TODO.md).
