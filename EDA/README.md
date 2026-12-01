# Exploratory data analysis

Immediate focus: [chemical identity and human-health evidence](../docs/research/chemical_health/README.md). Existing scripts implement distinct historical/supporting passes; none is a validated general health-risk predictor.

## Layout and dependencies

| Folder | Contents |
|---|---|
| scripts/ | Analysis/export code and requirements.txt |
| metadata/ | Global acquired-batch profiles, metrics and environment snapshots |
| tables/ | Complete CSV results, per-pass summaries/validation and input fingerprints |
| figures/ | Exportable figures |
| workbooks/ | Review workbooks, with preview limits where stated |

Generated folders are ignored by Git. Source scripts and [pinned dependencies](scripts/requirements.txt) remain versionable. [req.txt](../req.txt) is a full historical environment freeze, not a minimal installation manifest.

Run commands from the repository root in the existing compatible Python environment. Acquire source files via the [download guide](../downloads/README.md). Source bytes are checked against manifests; preserve original units, qualified/nondetected values and source-specific record grain.

## Formula identity export

[chemistry_formulas.py](scripts/chemistry_formulas.py) now has validated outputs: 7,890 reference rows, 15 CAS-corroborated PubChem candidates (12 matching formula strings) and 464 pesticide-code coverage records. It requires the original DB005 workbook, acquired chemistry JSON snapshots/manifests and the full pre-harvest EPA ingredient-summary table.

```powershell
python -B EDA/scripts/chemistry_formulas.py
```

Outputs under tables/chemistry/: original formula/structure fields, exact-CAS candidates, pesticide formula coverage, summary, validation and input fingerprints. Multiple formulas, lexical differences and unknown matches remain explicit. This is identity analysis. The separate chemical-health coverage pass below audits endpoint/context availability.

## Chemical-health evidence coverage

The [first bounded report](../docs/research/reports/CHEMICAL_HEALTH_EDA_2026-12-01.md) audits the existing 15 chemical targets. It retains 116 flattened study rows as 97 source document entities, 51 reference-family records, source citations, explicit unknowns and two targeted endpoint reviews. These are coverage results, not causal health correlations or risk labels.

~~~powershell
python -B EDA/scripts/chemical_health.py --sample
python -B EDA/scripts/chemical_health.py
~~~

Inputs are the original DB005 workbook, acquired-source manifest, chemistry target list and curated health_endpoint_reviews.csv. The builder checks source hash, unique identity entities, reviewed-study foreign keys and original-field preservation. The sample selects the first three existing targets and uses separate outputs.

Outputs: tables/chemical_health/, [review workbook](workbooks/chemical_health.xlsx) and [coverage figure](figures/chemical_health/full/evidence_coverage.png). Every original selected study/reference column and source row is retained in full CSVs. Workbook previews have a 2,000-row limit and explicitly count any preview-only cell shortening or escaping. Units, qualifiers, populations, missing values and reference families remain separate.

Field presence across one document does not establish a complete paired dose-response record. The next work is original-study review and compatible quantitative endpoint extraction.

## Pre-harvest product, reaction and hazard EDA

The [completed supporting report](../docs/research/reports/PREHARVEST_CATALOGUE_EDA_2026-12-01.md) covers 3,303 screened EPA growth candidates, 8,988 fertiliser registrations, three reviewed formulations, 252 aqueous/phase equations, six condition records and selected health-reference coverage.

```powershell
python -B EDA/scripts/preharvest_products.py --sample
python -B EDA/scripts/preharvest_products.py
```

Requires the acquired original and pre-harvest sources plus validated upstream product/reference exports used by the script. Full CSVs and validation live under tables/preharvest/; sample outputs are separate. The [workbook](workbooks/preharvest_products.xlsx) previews long tables to 2,000 rows and links complete CSVs. The figure is under figures/preharvest/full/.

Co-declaration, precipitation, plant injury and human toxicity remain distinct. Source hazards and illustrative speciation are not measured crop exposure.

## Historical acquired-data baseline

The [archived original-batch report](../docs/archive/reports/EDA_COMPLETE_2026-11-30.md) covers 52 files / 27 source IDs / 340 profiled tables. Reproduce in dependency order:

```powershell
python -B EDA/scripts/eda.py
python -B EDA/scripts/complete_eda.py
python -B EDA/scripts/finish_eda.py
```

The completion pass uses access-parser for DB068, with the existing narrow column-ID metadata correction; the upstream row decoder is unchanged. The earlier isolated installation can be selected using complete_eda.py --access-package-path. No system ODBC driver is required for that path.

Generic profiles identify candidate headers and structural coverage; explicit source adapters establish observation meaning. Preserve malformed-identity exceptions and unresolved quantity bases rather than replacing them with guessed values.

## Hypothesis-driven pass

The [140-question register](<../research notes/hypotheses/HYPOTHESES.md>) and [dated report](../docs/archive/reports/HYPOTHESIS_EDA_2026-11-30.md) describe the earlier concentration, processing, persistence, crop, assay and by-product analyses. Run after baseline exports exist:

```powershell
python -B EDA/scripts/hypothesis_eda.py --sample
python -B EDA/scripts/hypothesis_eda.py
```

Outputs: tables/hypotheses/, figures/hypotheses/, workbooks/hypothesis_eda.xlsx. These are exploratory analyses, not a preregistered health model.

## Continued EDA and concentration clustering

The [dated extension](../docs/archive/reports/RAW_FRUIT_EDA_2026-11-30.md) adds UK, FDA, California and Canada concentration analyses. After upstream exports:

```powershell
python -B EDA/scripts/raw_fruit_eda.py --sample
python -B EDA/scripts/raw_fruit_eda.py
python -B EDA/scripts/monitoring_followup.py --sample
python -B EDA/scripts/monitoring_followup.py
```

Outputs stay under tables/raw_fruit/ and tables/monitoring_followup/, with corresponding figures and workbooks. Sample runs use separate subfolders. The [monitoring report](../docs/archive/reports/MONITORING_FOLLOWUP_2026-11-30.md) documents reporting states, origin tests and expanded identities.

Source programmes, matrices, portions and detection states remain separate. Clusters, positive-only associations and origin contrasts do not establish causal effects or safety classes. These commands reproduce historical broad EDA; they do not filter all records to pre-harvest observations.

## Historical T1 consolidation

[consolidate_assessment.py](scripts/consolidate_assessment.py) builds linked views from validated full monitoring exports for the [retrieval executable](../T1_Pipeline/README.md):

```powershell
python -B EDA/scripts/consolidate_assessment.py --sample
python -B EDA/scripts/consolidate_assessment.py
```

Outputs: data/processed/t1/ and its separate sample/ folder. The [contract](../docs/research/notes/T1_DATA_CONTRACT.md) defines original-field preservation, IDs, validation flags and unresolved stage/preparation metadata. Consolidation does not refit the earlier analyses or infer product-to-crop transfer.
