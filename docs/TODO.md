# FLORA: current work

Updated: 2 December 2026.

## 1 Immediate priority

Maintain **chemicals -> human health** evidence while developing the requested **product -> declared compounds, product-pair conditions and growing-crop effects** maps. Keep molecular identity, nutrient guarantees, source claims, label restrictions and measured results distinct. The [T1 specification](specifications/T1_FOOD_ASSESSMENT.md) defines the research contract.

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
| Quantitative malathion/malaoxon case | [Completed source-specific AChE EDA/prototype](research/reports/MALATHION_MALAOXON_FINDINGS.md): 12 acquired assets, 832 compatible observations, 36 follow-up potency rows, six qualified evidence records and two assay-response models. Internal held-out-SID checks only; no clinical risk prediction. |
| Source and pathway reviews | [18 source reviews and 10 pathway records](research/chemical_health/CHEMISTRY_FORMULA_RESEARCH.md) retained; pathways include transformation, biosynthesis and contamination/uptake as distinct mechanisms. |
| Historical T1 executable | [CLI/Excel retrieval](../T1_Pipeline/README.md) exists with post-harvest orange scenarios and limited mass arithmetic. It does not implement the immediate health-evidence engine or later growth-period risk assessment. |
| General reactions/health prediction | No acquired general experimental farming-mixture reaction dataset, validated health-risk score or trained T1 risk model. |
| Retail input/fruit catalogue pilot | [Seven selectable listings](research/reports/RETAIL_CATALOGUE_FINDINGS.md): four growing inputs, three fruits, twelve source snapshots, six partial declarations and a reviewed maldison/malathion identity link. Fruit comparisons cover declared attributes; crop/exposure outcomes remain unknown. |
| Full product-to-harvest integration, substitution, T2, app | Deferred; the separate catalogue/selection pilot above is implemented. |
| Product/compound/pair/crop mapping | [Completed bounded EDA](research/reports/PRODUCT_CHEMISTRY_FINDINGS.md): seven products, 15 declarations, 21 pairs, seven partner-class findings and eleven crop records. One full related-chemical field paper and one publisher abstract; no exact-product harvest predictions or safe-pair verdicts. |

Batch totals describe their separate manifests, not a deduplicated grand total of independent datasets. Formula identity and reference-value links do not establish human exposure or causality.

### 2.2 Next work in order

1. Replicate the completed malathion/malaoxon AChE case in an independent study or assay release. The current prototype has two source SIDs per chemical and internal validation; physical-lot/laboratory independence and clinical generalisation are unestablished.
2. Extend the case from compatible in-vitro responses to reviewed exposure/internal-dose and clinical-outcome records. Resolve pH, formulation/purity and source-protocol gaps. Current assay models do not predict disease or safe intake.
3. Resolve exact-form gaps for nitrite, ammonium and copper octanoate. The exact-CAS malaoxon study match is still absent in the old OpenFoodTox snapshot; separately acquired primary AChE data now provide a local quantitative malaoxon case.
4. Acquire a compatible single-agent/mixture response matrix and independent transformation data. The new case retains condition-specific pathway/impurity/mixture findings and current EU/JMPR reference differences; none establishes a universal conversion or toxicity multiplier.
5. Keep the two bounded assay-response models restricted to their exact chemical, deposited protocol and observed concentration range. Validate any later human-risk target separately before emitting risk levels; unsupported requests remain unknown.
6. Extend the completed product/compound/pair/crop maps: resolve Gro-Plus Gardens composition, the 130 G pack identity and nutrient forms; acquire exact-product mixing studies and matched planting-to-harvest outcomes. The banana abstract supplies a protocol only; full trial data are still needed. Keep related calcium-nitrate evidence separate from the Calcinit double-salt formulation.

## 3 Cultivation boundary for later integration

Planting through harvest, inclusive. Retain crop, farming method, location, soil/substrate, water, climate and actual or sourced product/application context. Exclude post-harvest factors and consumption behaviour as scenario inputs. Washing is not an assessment baseline. Stage-unknown monitoring remains stage-unknown; historical orange scenarios remain post-harvest.

## 4 Deferred work

Product substitution needs comparable effectiveness and health evidence. T2's three-cycle planning and the web interface follow supported T1 outputs. Existing templates are historical collection/retrieval formats, not completed risk-model inputs.

See [readiness and gaps](research/reports/DATA_READINESS.md), [research guide](research/chemical_health/README.md) and [maintained findings](research/reports/README.md).
