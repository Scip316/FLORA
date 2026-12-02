# FLORA: current work

Updated: 2 December 2026.

## 1 Immediate priority

**Chemicals -> human health**, before integrating products and crop/food outcomes. Organise exact identities/formulas, endpoints, route, dose, duration, transformations, mixtures and uncertainty. The [T1 specification](specifications/T1_FOOD_ASSESSMENT.md) defines the research contract.

## 2 Delivery order

Chemical identity and health evidence -> bounded EDA -> supported algorithm/model -> later product/crop integration -> product comparisons/T2 -> web interface.

### 2.1 Current workflow state

| Outcome | Evidence/status |
|---|---|
| Original scientific batch | 52 acquired files / 27 source IDs; completed structural/source-specific EDA, including 340 profiled tables. [Acquired-data findings](research/reports/ACQUIRED_DATA_FINDINGS.md). |
| Broader hypothesis/monitoring EDA | Existing association, clustering and reporting-state analyses are maintained in the [findings index](research/reports/README.md). They do not classify human risk. |
| Pre-harvest supporting research | [Completed catalogue/reaction/hazard pass](research/reports/PREHARVEST_FINDINGS.md): 14 separate acquired snapshots, three reviewed formulations, 252 aqueous/phase equations, six condition records. |
| Formula references | 30 acquired property/synonym assets for 15 target substances. DB005 already contains formula/structure fields. Validated export: 7,890 reference rows, 15 CAS-corroborated PubChem candidates (12 formula matches), and 464 pesticide-code coverage records. |
| Chemical-health coverage EDA | [First bounded pass](research/reports/CHEMICAL_HEALTH_FINDINGS.md): 116 study rows -> 97 document entities across seven targets; 51 reference-family records across nine targets; context gaps and two targeted endpoint reviews. |
| Source and pathway reviews | [18 source reviews and 10 pathway records](research/chemical_health/CHEMISTRY_FORMULA_RESEARCH.md) retained; pathways include transformation, biosynthesis and contamination/uptake as distinct mechanisms. |
| Historical T1 executable | [CLI/Excel retrieval](../T1_Pipeline/README.md) exists with post-harvest orange scenarios and limited mass arithmetic. It does not implement the immediate health-evidence engine or later growth-period risk assessment. |
| General reactions/health prediction | No acquired general experimental farming-mixture reaction dataset, validated health-risk score or trained T1 risk model. |
| Product integration, substitution, T2, app | Deferred. |

Batch totals describe their separate manifests, not a deduplicated grand total of independent datasets. Formula identity and reference-value links do not establish human exposure or causality.

### 2.2 Next work in order

1. Review malathion/malaoxon for a specific health endpoint using original studies and current applicable assessments. The first targeted review corroborates one historical animal-study reference point; it is not a human safety threshold.
2. Expand the bounded evidence table with paired route, dose, duration, species/population, impurity and effect context. The first 15-target coverage EDA is complete; compatible quantitative outcome data remain to establish.
3. Resolve exact-form gaps for nitrite, ammonium and copper octanoate, and the local malaoxon study gap. Preserve missing evidence rather than borrowing unreviewed salt/species data.
4. Link condition-specific transformations and mixture evidence to reviewed endpoints. Reference points, guidance values, dimensionless margins and measured outcomes must remain distinct.
5. Choose an evidence-based rule or model only for a target the data can support; validate before reporting risk levels or exporting a model.
6. Later, connect products and planting-to-harvest crop observations to the chemical evidence. Resolve application, uptake, transformation and harvest-outcome gaps first.

## 3 Cultivation boundary for later integration

Planting through harvest, inclusive. Retain crop, farming method, location, soil/substrate, water, climate and actual or sourced product/application context. Exclude post-harvest factors and consumption behaviour as scenario inputs. Washing is not an assessment baseline. Stage-unknown monitoring remains stage-unknown; historical orange scenarios remain post-harvest.

## 4 Deferred work

Product substitution needs comparable effectiveness and health evidence. T2's three-cycle planning and the web interface follow supported T1 outputs. Existing templates are historical collection/retrieval formats, not completed risk-model inputs.

See [readiness and gaps](research/reports/DATA_READINESS.md), [research guide](research/chemical_health/README.md) and [maintained findings](research/reports/README.md).
