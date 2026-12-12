# Product, component, reaction and impact database

Source collection: 8 December 2026. Layout updated: 11 December 2026. Linked toxicology expanded: 12 December 2026. The deliverable is a self-contained SQLite database and 29 CSV exports. It extends the existing linked database, preserving the original 70 FLORA products, 122 declarations and all 2,415 product combinations. External registered products remain separate identities.

## Files and source inventory

- [SQLite database](../../../data/derived/T1/evidence/product_component_reactions.sqlite)
- [CSV directory](../../../data/derived/T1/product_reaction_database/) and [build summary](../../../data/derived/T1/product_reaction_database/summary.json)
- [Product components](../../../data/derived/T1/product_reaction_database/products/product_components.csv): names, quantities, units, declaration sources, reference CAS and unresolved identities.
- [Reaction catalogue](../../../data/derived/T1/product_reaction_database/reactions/reaction_catalog.csv) and [reaction impacts](../../../data/derived/T1/product_reaction_database/reactions/reaction_impacts.csv)
- [Impact records](../../../data/derived/T1/product_reaction_database/health/impact_records.csv): 1,496 clinical, animal, fruit, crop and toxicological records, with original values, units, qualifiers and full source context.
- [Product reaction associations](../../../data/derived/T1/product_reaction_database/reactions/product_reaction_candidates.csv): 307 reference associations, retaining identity basis and participant role.
- [Product coverage](../../../data/derived/T1/product_reaction_database/products/product_evidence_coverage.csv): every existing product, including unresolved composition and missing evidence.

The [24-asset plan](<../../../research notes/acquisition/evidence_extension_source_plan.csv>), [manifest](<../../../research notes/acquisition/evidence_extension_source_manifest.csv>) and [source review](<../../../research notes/catalogues/evidence_extension_review.csv>) record URLs, access methods, versions, licences and coverage. All 24 assets were acquired. Six Zenodo data files match owner MD5 checksums and byte counts; seven APVMA CSVs match their acquired owner-metadata sizes. All acquired originals have SHA-256 provenance. Generated data/raw snapshots remain ignored by Git; sources, plans, manifests, tests and documentation are versionable.

## Additional online datasets

| Source | Acquired/exported coverage | Interpretation |
|---|---|---|
| [APVMA PUBCRIS](https://www.apvma.gov.au/registrations-and-permits/search-registered-chemical-products-and-permits) | Metadata, full ZIP and seven individual CSVs; 19,105 products, 2,799 constituent names, 27,044 joined product/component rows and 897 unmatched rows | Agricultural/veterinary register, not a retailer inventory or complete formulation database. Original amounts/units retained. Nine constituent-name/CAS associations remain candidates because the register lacks constituent CAS. |
| [Eawag soil biotransformation half-lives v1.2.0](https://zenodo.org/records/18983830) | 867 compound-summary rows; 6,309 reported half-life rows with scenarios, model/validity flags, temperature, acidity, soil and other context | Soil fate observations and source summary statistics stay distinct. Three target-name matches require structure/form review. No harvest interval, fruit residue or human dose inferred. CC-BY-SA-4.0. |
| [In-silico transformation analysis for exposomics](https://zenodo.org/records/18530567) | Metadata and Tables 4/6/7/8: 181 insecticide references, 19,567 ADMET prediction rows, 409 BioTransformer rows and 19,392 template/product aggregation rows | Published model outputs. `Human=Yes` describes template context, not observed human metabolism or clinical outcomes. Exact source SMILES yield 19,401 reaction/ADMET associations, not independent experiments. CC-BY-4.0. |
| [PubChem PUG View](https://pubchem.ncbi.nlm.nih.gov/docs/pug-view) | Seven full pinned reference-CID snapshots; 185 indexed metabolism, degradation, reactivity, plant/food occurrence and toxicology annotations | Original references, citations, complete Information objects and section/index locations retained. Summaries require primary-source review. External-table pointers are never counted as reaction data. No sulfur form or alternate imidacloprid stereochemical record silently selected. |

APVMA's CSVs and ZIP are distinct snapshots: constituent and two dictionary files are byte-identical; product, product-component, host and use files differ. The build consistently uses the individual CSVs and retains the ZIP without merging or replacing their records. Comparisons are retained in `EDA/metadata/evidence_extension_apvma_snapshots_2026-12-08.json`.

APVMA reconciliation: 27,941 component rows = 27,044 joined + 897 unmatched current product/constituent keys. Unmatched rows and reasons are exported. A streaming pass over 2,546,065 use rows retains 17,899 rows for 413 agricultural products with target-name constituent candidates; 2,528,166 excluded rows are accounted for. All source rows remain in immutable originals. This supplies external crop/host context without claiming a FLORA SKU match.

## Reaction and impact coverage

| Evidence type | Entries |
|---|---:|
| Existing acquired Rhea master biochemical reactions | 19,005 |
| Newly acquired in-silico transformations, Tables 7/8 | 19,801 |
| Existing reviewed schematic transformations | 5 |
| Existing conditional reactivity/incompatibility contexts | 7 |
| Existing pathway, transport or background contexts | 10 |
| Total catalogue entries | 38,828 |

These are source records with preserved overlap, not unique elementary reactions or independent experiments. Schematics remain labelled, missing equations stay empty, and transport/biological context is not relabelled as chemical conversion. Rhea equations, participants, stoichiometry, EC associations, citations and directions remain in the copied original tables. Source pH-7.3 microspecies links retain their candidate status.

`reaction_catalog` exposes precursor/successor CID and SMILES when explicit in the new source. Every entry carries status, source/locator, conditions, limits and its original record. Rhea participants remain normalized in `rhea_participants` and `rhea_compounds`; the master ID is the suffix of `RHEA:<id>`.

This is all records in the acquired catalogues, not all possible commercial-product reactions. The exposomics deposit's uncurated PubChem reaction dump is 1,206,386,688 bytes; it and Tables 2/5 exceed the existing shared acquisition limit and were not acquired. Metadata and exclusions remain recorded. Smaller model tables do not replace that raw dump or experimental formulation tests.

`product_component_impacts` supplies 2,205 reference-CAS associations to existing endpoints. The inherited `product_outcome_links` table also retains source-specific product/material associations for records without resolved CAS; those do not become chemical-identity matches. Original values, units, qualifiers, routes, species, duration and crop/part fields are exposed without rescaling; complete source records remain in JSON. Metabolites such as malaoxon and omethoate remain separate in `impact_chemical_references`. Missing CAS is SQL NULL, with original blanks preserved in JSON. Metabolites are not inserted into product formulations. Missing/nonfinite/censored soil values do not become zero; original expressions and validity flags remain available.

`reaction_impacts` retains reviewed fruit/human context and unknown effects elsewhere. Ingredient endpoints are never automatically assigned as reaction consequences. Model ADMET is not measured human toxicity. Monitoring/downstream records retain their source/background roles. Planting through harvest remains the active scenario boundary. Crop injury, occurrence and composition alone do not establish human harm or benefit. Matched exposure-to-health chains and exact commercial-pair outcomes remain unestablished.

## Reproduction and use

The implementation is [06_product_reaction_database.ipynb](../../../EDA/notebooks/chemical_health/06_product_reaction_database.ipynb), module `product_reaction_database`.

```powershell
python -B downloads/download.py evidence-extension --dry-run
python -B downloads/download.py evidence-extension
python -B EDA/scripts/notebook_support.py reaction_health --rebuild
python -B EDA/scripts/notebook_support.py product_chain --rebuild
python -B EDA/scripts/notebook_support.py linked_databases --rebuild
python -B EDA/scripts/notebook_support.py product_reaction_database --rebuild
```

The extension verifies current full linked exports and input fingerprints, then copies that database to a separate destination. Source originals are size/SHA-256 checked. Failed builds preserve the previous publication. `--sample` uses separate destinations while retaining the full reference graph; it is not a representative chemistry sample.

If the notebook kernel is unavailable, use the same tagged definitions directly with the existing interpreter:

```powershell
@'
import sys
sys.path.insert(0, 'EDA/scripts')
from notebook_support import load_module
load_module('reaction_health').main([])
load_module('product_chain').main([])
load_module('linked_databases').main([])
load_module('product_reaction_database').main([])
'@ | python -B -
```

Example SQLite queries:

```sql
SELECT chemical_original,casrn,amount_original,unit_original,identity_status
FROM product_components WHERE product_id='FP_175093';

SELECT c.product_id,c.casrn,c.mapping_status,r.reaction_id,r.evidence_status,
       r.equation_original,r.conditions_original,r.fruit_effect,r.human_effect
FROM product_reaction_candidates c JOIN reaction_catalog r USING(reaction_id)
WHERE c.product_id='FP_175093';

SELECT evidence_scope,endpoint_original,value_original,unit_original,
       qualifier_original,route_original,species_original,source_url,association
FROM product_component_impacts WHERE product_id='FP_175093';
```

Current verification checks SQLite integrity/foreign keys, every exported CSV against its SQL table/view, input fingerprints and complete product/pair coverage. The current toxicology-expansion receipt is `EDA/metadata/toxicology_extension_validation_2026-12-12.json`; the earlier layout/preservation receipt remains `EDA/metadata/repository_organisation_validation_2026-12-11.json`. The [additional toxicology findings](TOXICOLOGY_EXTENSION_FINDINGS.md) explain the new records and the one scope-only correction. Previous build checks and kernel limitations are recorded in [LEGACY.md](../../LEGACY.md). Source measurements and study dates retain their original provenance.

## Remaining source gaps

The [Singapore agricultural pesticide search](https://www.sfa.gov.sg/tools-and-resources/pesticides-search) was discovered; the browser returned JavaScript verification and shell HTML had no populated result records. No registry completeness or Singapore authorisation inferred. The [enviPath October 2026 announcement](https://community.envipath.org/t/new-release-october-2026/153) introduces subscriptions; no paid access or complete package graph was acquired. The open soil snapshot above is separately licensed/versioned. Product-composition gaps, unverified forms, exact-mixture measurements and matched crop/exposure outcomes remain research tasks.

## Category layout

The 29 exports are grouped into `products/` (10), `chemistry/` (4), `reactions/` (5), `health/` (5), `soil/` (3) and `provenance/` (2). `summary.json` supplies the exact `export_paths` mapping. The SQLite path/table names are unchanged. The [download index](<../../../research notes/catalogues/dataset_downloads.csv>) and [Excel catalogue](<../../../research notes/catalogues/research_catalog.xlsx>) locate raw sources, websites and exact URLs; [local outputs](<../../../research notes/catalogues/dataset_outputs.csv>) locate generated data. Use `downloads\download_all.bat` for all dataset batches or add `--dry-run` to preview without downloading.
