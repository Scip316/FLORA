# Chemical formulas and formation research

Updated: 2 December 2026. Formula exports are now validated, and a first [chemical-health evidence coverage EDA](../reports/CHEMICAL_HEALTH_FINDINGS.md) is complete. No causal health correlation or risk model is claimed.

## Acquired identity sources

- DB005/OpenFoodTox REF_SUB contains 7,890 reference rows. Existing inspection found 5,923 populated molecular-formula fields, 5,870 SMILES fields and 42 InChIKey fields. These are field-coverage counts, not independent chemicals or toxic effects.
- The separate [PubChem acquisition manifest](<../../../research notes/acquisition/chemistry_formula_manifest.csv>) contains 30 acquired property/synonym assets for [15 target substances](<../../../research notes/acquisition/chemistry_formula_targets.csv>). Source bytes, URL, size and hash are retained under data/raw/chemistry/.
- The [formula exporter](../../../EDA/notebooks/chemical_health/01_chemical_identity.ipynb) reads original OpenFoodTox fields and acquired PubChem JSON, verifies hashes, retains exact-CAS formula options and unresolved matches, and writes identity/coverage tables under data/derived/Shared/chemistry/. Its output passed inventory, identity and input-hash checks.

Run the exporter only after the original workbook, chemistry snapshots and full pre-harvest ingredient-summary output are available:

```powershell
python -B EDA/scripts/notebook_support.py chemistry_formulas --rebuild
```

It produces oft_formula_reference.csv, pubchem_formula_candidates.csv, pesticide_formula_coverage.csv, input_manifest.csv, summary.json and validation.json. These are identity references, not reaction predictions or toxicity classes.

## Source and pathway research records

The [source review](<../../../research notes/catalogues/chemistry_source_review.csv>) contains 18 unique source IDs. The complete [formation-pathway table](<../../../research notes/notes/chemistry_formation_pathways.csv>) contains ten unique notes whose source IDs resolve to that review. Both retain their source identities, review depth and limitations. The [topic notebook](../../../EDA/notebooks/chemical_health/01_chemical_identity.ipynb) is the maintained formula implementation.

The records distinguish:

- Urea hydrolysis and nitrogen cycling/speciation: conditions and pathways, not a universal crop-residue conversion rate.
- Nitrate accumulation: growing-condition and crop/part dependence, distinct from downstream health mechanisms.
- Malathion to malaoxon: conditional transformation with competing degradation routes; no universal yield inferred.
- Cadmium contamination and arsenic speciation/uptake: entry, transport and species-specific chemistry; a rice water-management trade-off is not a Cd-plus-As mixing reaction.
- Potato glycoalkaloids and fungal aflatoxins: biological formation, with crop and environmental context.
- Nitrosamines: downstream health/food-chemistry background, not proof that a nitrate fertiliser creates a harmful harvest outcome.

Read each record's source, equation status, matrix, conditions, health relevance, assessment scope and limitations before reuse.

## Reaction-data limits

The existing pre-harvest EDA exports 252 PHREEQC aqueous/phase equations. These are not a general experimental database of commercial-product reactions or human-health outcomes.

The retained enviPath source review records a sign-in/CAPTCHA barrier; its pesticide-pathway dataset was not acquired. Open Reaction Database documentation was identified, but its dataset was not acquired and agricultural relevance remains unverified. Do not count either as an available local reaction dataset.

## Interpretation

Formula identity, reaction possibility, plant response, chemical hazard and actual human risk need separate evidence. Inorganic arsenic cannot be inferred from elemental As identity alone; drinking-water guidance is not a vegetable threshold; occupational inhalation findings are not automatic dietary findings.

The first source-linked chemical/endpoint coverage table and bounded EDA are complete: 97 document entities, 51 reference-family records and explicit context gaps. A separate [quantitative malathion/malaoxon AChE case](../reports/MALATHION_MALAOXON_FINDINGS.md) now provides paired assay concentrations/responses, current assessment context and two bounded assay models. Independent replication, exposure/internal-dose/clinical linkage and remaining impurity/context gaps still need work. See the [research contract](../../specifications/T1_FOOD_ASSESSMENT.md) and [work plan](../../TODO.md).
