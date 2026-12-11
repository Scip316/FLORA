# T2: deferred crop-planning proposal

Repository status reviewed: 2 December 2026.

T2 is a later FLORA workstream. No planning executable, optimisation model or validated agronomic recommendations are implemented. The immediate priority is [T1 product/substance/interaction/food/human-health research](T1_FOOD_ASSESSMENT.md).

## Intended purpose

Plan the next three growing cycles using crop history, desired crops, farming conditions, available resources and applicable T1 evidence.

## Candidate inputs

Location, growing area, farming method, soil/substrate and water conditions, seasonal/climate context, the previous three crops, desired crops for the next three cycles, available product stock and costs. Method-specific constraints distinguish soil rotation from soilless crop sequencing.

## Intended behaviour

Check agronomic feasibility before ranking alternatives. Consider two proposed modes: cost-efficient reuse of compatible products across cycles, and crop-specific product choices. Preserve stock quantities and original units; purchases, inventory reuse and crop requirements must be explicit.

Applicable T1 evidence can inform comparisons only within its tested identity, route, dose, conditions and endpoint. Unknown interactions or sparse evidence cannot establish that a product is safer. Carry-over, effectiveness, cost and human-health findings remain distinct.

## Future outputs and validation

A supported three-cycle plan, required resources, reused stock, additional purchases, assumptions, trade-offs and unresolved constraints. Validate against agronomic references and representative scenarios before using the results for recommendations.

The future workflow is terminal/Excel first, with the schema and solver chosen when sufficient data and constraints exist. The agricultural assessment boundary ends at harvest; post-harvest factors are excluded and washing is not a baseline.

See the [project overview](../PROJECT_FLORA.md) and [work plan](../TODO.md).
