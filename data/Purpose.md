Data files

`raw/DBxxx/` stores original downloaded databases, with file hashes and provenance in the [acquisition manifest](<../research notes/acquisition/acquisition_manifest.csv>). These files are ignored by Git. `templates/` retains the blank observation/input workbook. Use the [download script](../downloads/README.md) to acquire data and the [EDA scripts](../EDA/README.md) to analyse it.

Templates and derived inputs follow the [current T1 research/source policy](../docs/specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy): store manufacturer-label composition separately from provisional usage values inferred from online examples/videos. Retain URLs, relevant passages/timestamps, units, assumptions and optional actual-use overrides; health/mixture research needs dose, timing and endpoint context.
