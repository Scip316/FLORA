# Reactions, human-health links and effects on growing food

Sources reviewed: 4 December 2026. Reference-value review and final validation: 6 December 2026. [Canonical EDA notebook](../../../EDA/notebooks/chemical_health/04_reactions_health_food.ipynb) | [Evidence records](<../../../research notes/notes/reaction_health_evidence.csv>) | [Health reference values](<../../../research notes/notes/reaction_health_reference_values.csv>) | [Source reviews](<../../../research notes/catalogues/reaction_health_source_review.csv>) | [Pair searches](<../../../research notes/catalogues/reaction_health_pair_searches.csv>) | [Acquisition manifest](<../../../research notes/acquisition/reaction_health_source_manifest.csv>)

## Scope and delivered inventory

This pass reviews the current collected ingredients, documented chemical transformations, biological interactions, human-health endpoints and food effects during planting through harvest. It reconciles all **113 product/declaration links**, containing **70 distinct original ingredient names**. Four names have independently corroborated exact CAS identities; the other 66 names include nutrient guarantees, materials, mixtures and unresolved chemical forms. Seventy lexical names are not seventy fully identified molecules. Undisclosed ingredients remain unknown.

The four resolved targets are malathion, dimethoate, piperonyl butoxide (PBO) and metaldehyde. All six distinct pairs have a bounded literature-search/review record and matrix row. The review does not establish every possible chemical reaction, a universal harmful-mixture list or a complete crop-to-human risk chain.

| Delivered | Count and meaning |
|---|---|
| Chemical-health profiles | Four partial source-linked profiles; applicability gaps retained |
| Pair inventory | Six pairs; chemical reaction and biological response tracked separately |
| Curated findings | 27 source-linked claim rows, not 27 independent studies |
| Numeric observations | Seven original observations, retained by endpoint, species, source and unit |
| Health reference records | Seven source-specific guidance/study-point records; original units, authority and time basis preserved |
| Binary biological findings | Five records across three pairs; human outcomes remain unestablished |
| Identity-limited named-pair finding | One additional metaldehyde/PBO candidate; excluded from exact-CAS evidence |
| Food/crop findings | Five records across four target chemicals, with related-chemical and study-context limits |
| New source acquisition | 21 acquired assets; nine failed routes retained |
| Source review references | 24 references, including two discovery responses and three reused source assets; not 24 independent studies |
| Inherited supporting records | Seven condition records, ten formation/entry pathways and six earlier malathion case records retain their original scope |

The original 252 aqueous/phase equations remain in the [pre-harvest notebook](../../../EDA/notebooks/preharvest/01_products_reactions.ipynb). They are not presented as a complete organic-pesticide reaction database.

## Individual health and transformation evidence

| Chemical | Health/chemical evidence retained | Food relevance and limits |
|---|---|---|
| Malathion | Existing human-enzyme research distinguishes oxidative activation to malaoxon, competing hydrolysis and impurity-related response attribution. The existing assay models remain bounded. | Parent loss does not by itself measure daughter products or edible-part exposure. No universal crop conversion or human toxicity multiplier. [Primary enzyme study](https://doi.org/10.1371/journal.pone.0335361), [existing case](MALATHION_MALAOXON_FINDINGS.md). |
| Dimethoate | Health Canada's assessment identifies nervous-system effects and treats omethoate as an important toxic metabolite. Chemical form, matrix and route matter. | Plant metabolism and tissue-specific residues need separate review; formulation concentration is not food concentration. The drinking-water guideline is not a food threshold. [Health Canada](https://www.canada.ca/en/health-canada/services/publications/healthy-living/guidelines-drinking-water-quality-dimethoate-omethoate.html). |
| PBO | WHO's hazard assessment identifies repeated-dose liver effects in animal evidence. EPA's historical fate assessment describes several environmental degradates. | A parent-equivalence assumption for degradates with missing data is not measured toxicological equivalence. Neither a mosquito-net exposure model nor its washing assumptions enters the cultivation scenario. [WHO hazard assessment](https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf), [EPA assessment](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1006GKK.TXT). |
| Metaldehyde | A clinical literature review aggregates 21 acute ingestion cases with gastrointestinal/neurological findings. | Product ingestion differs from dietary crop-residue exposure; selected cases do not supply population risk or a safe intake threshold. Plant-carbon incorporation is also distinct from a measured toxic residue. [Clinical review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9209800/), [crop assessment](https://doi.org/10.2903/j.efsa.2023.7885). |

The transformation records preserve six condition-dependent pathways/stability findings, plus a separate PBO/oxidising-material class precaution. Equations are explicitly schematic, not balanced preparative equations or fitted yields. The class precaution identifies neither an exact tested target pair nor an on-crop reaction product. [NOAA CAMEO](https://cameochemicals.noaa.gov/report?key=CH18196).

The separate health-reference table retains JMPR dimethoate and omethoate ADI/ARfD records, EFSA metaldehyde ADI/ARfD records and a PBO one-year dog NOAEL. Parent and metabolite values have separate identifiers; animal study points are distinct from consumer guidance. Source descriptors and printed units remain intact, including the daily-intake meaning of ADI. None is a food concentration or a clinical illness threshold, and no reference values are averaged into a score. The existing malathion reference context remains in its original case files.

EFSA's 2018 review could not resolve the genotoxicity concerns for dimethoate/omethoate under its evidence base. JMPR's 2022 report reviewed newer omethoate studies and reached a different in-vivo conclusion. Both contexts are retained. The JMPR report's physical PDF pages 169–181 were reviewed; underlying proprietary experiments were not independently reanalysed. [EFSA 2018](https://doi.org/10.2903/j.efsa.2018.5454), [JMPR 2022 publication](https://www.who.int/publications/i/item/9789240069602), [official assessment comparison](https://doi.org/10.2903/j.efsa.2023.8111).

## Pair findings

No reviewed record establishes a new chemical reaction product from mixing any of the six exact target pairs. No direct human mixture outcome or pre-harvest food-pair outcome is established in this pass.

| Pair | Reviewed biological evidence | Interpretation |
|---|---|---|
| Malathion + dimethoate | Two freshwater-mussel publications report oxidative-stress or enzyme responses. | Aquatic-organism evidence; no fitted synergy null model or direct human/food conclusion. Shared authors and test system do not establish independent replication. [2023 study](https://doi.org/10.26881/oahs-2023.3.07), [2022 study](https://doi.org/10.35229/jaes.1168122). |
| Malathion + PBO | A mouse-cell abstract reports additive apoptosis; a mosquito study reports antagonism under its own protocol. | Endpoints, species, dose and reference model differ. There is no global additive/antagonistic classification for people or food. [Mouse-cell study](https://pubmed.ncbi.nlm.nih.gov/20075186/), [mosquito study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6899815/). |
| Dimethoate + PBO | A mite-study abstract reports no enhancement of dimethoate toxicity by PBO in the tested systems. | A species-specific negative result is not human safety or chemical compatibility. [Primary abstract](https://pubmed.ncbi.nlm.nih.gov/11603736/). |
| PBO + metaldehyde | A snail-embryo abstract reports co-exposure effects, but a primary repository manuscript table lists metaldehyde CAS 9002-91-9, uncorroborated against the retail target 108-62-3. | Retained as named-pair, identity-limited evidence. The manuscript download failed; its repository web excerpt, rather than a locally acquired manuscript, supplies the discrepancy. Excluded from exact-CAS pair counts and quantitative transfer. [Abstract](https://pubmed.ncbi.nlm.nih.gov/26575636/), [primary repository excerpt](https://hdl.handle.net/10026.1/4530). |
| Malathion + metaldehyde | No usable exact-pair evidence identified in the bounded searches. | Unknown; no absence-of-interaction claim. |
| Dimethoate + metaldehyde | No usable exact-pair evidence identified in the bounded searches. | Unknown; no absence-of-interaction claim. |

A three-organophosphate mouse study includes dichlorvos as well as malathion and dimethoate. It remains larger-mixture context and cannot establish the binary pair's effect. [Primary abstract](https://pubmed.ncbi.nlm.nih.gov/22177304/).

The numeric view retains the mouse-cell percentages and the two mussel papers' reported LC50 values. It does not compute a cross-study toxicity ranking. In the 2023 mussel paper, commercial formulations and printed LC50 dose fractions leave concentration-basis issues; one discussion passage also expands “MA” as methamphetamine. That passage is not imported as a malathion finding. The printed source observations remain attributed and qualified.

## Effects on food during growth

The tomato study reports plant growth, pigment and antioxidant responses after individual malathion or dimethoate treatments. Its abstract supplies relative dose levels and application timing, but no absolute treatment dose or measured edible-fruit residue. It is growing-plant stress evidence, not a demonstrated binary reaction, harvest prediction or human-health outcome. [Primary study abstract](https://pubmed.ncbi.nlm.nih.gov/39644460/).

EFSA's dimethoate review describes crop/tissue-specific metabolism and multiple residue components in potato, wheat and olive studies. Its findings are not automatically transferred to Horti-Po or a selected fruit. The metaldehyde opinion distinguishes soil-to-crop transfer, carbon incorporation and parent-residue assessment. EPA's PBO assessment discusses historical plant-metabolism studies and analytical gaps. All remain source-specific; none measures the user's application, crop or harvest. Post-harvest processing sections stay background and supply no active farming factors.

The inherited fertiliser, sulfur/oil and copper/lime condition records provide additional context. Precipitation, nutrient availability, crop injury and human toxicity remain separate outcomes. Nutrient reporting such as N or P2O5 does not identify a complete molecular recipe.

## Source failures and data quality

Nine routes remain failed: two publisher PDF routes, three Europe PMC XML routes, the old WHO bitstream route, a FAO residue PDF, an APVMA PDF and the Plymouth manuscript PDF. Successful PMC HTML alternatives and the current WHO server download are separately archived. No access control was bypassed. The APVMA timeout was retried once; it remains unresolved.

Two initial validation assumptions were corrected using observed source representations: the EPA endpoint serves HTML rather than a plain-text file, and the WHO PDF's identity checks now use its title/CAS rather than an assumed numeric endpoint. Source signatures/identity checks remain enforced. Matching acquired snapshots are never overwritten.

Health Canada's dimethoate Table 1 prints an inconsistent CAS number. It is preserved as a source discrepancy; it does not overwrite the independently corroborated retail identity. The snail manuscript CAS discrepancy is a separate unresolved issue. Missing conditions, source access limits and unsupported extrapolations stay visible in the evidence CSV.

## Reproduce and verify

~~~powershell
python -B downloads/download.py reaction-health --dry-run
python -B downloads/download.py reaction-health --sample
python -B EDA/scripts/notebook_support.py reaction_health --rebuild --sample
python -B EDA/scripts/notebook_support.py reaction_health --rebuild
python -B -m unittest discover -s test_cases -q
~~~

The downloader reuses immutable raw snapshots in `data/raw/reaction_health/`. Its full plan also retries failed routes; use `--assets` to select an affected route. The first representative acquisition exposed a blocked publisher metaldehyde PDF. The current sample uses its verified public PMC HTML alternative and passes all three source checks; the failed original route stays in the full manifest. No original raw asset or older curated table is replaced.

Analysis code, previews, interpretation and charts live together in the notebook. Complete tables, fingerprints and validation are under `data/derived/T1/reaction_health/`, with separate `sample/` outputs. Curated source reviews, claims, observations, reference values, targets and searches are versionable; raw files, generated tables and audits remain ignored. No standalone chart file is created. Sample/full notebook execution passed. The reaction/health regression checks passed; earlier test sources were unchanged. The [test guide](../../../test_cases/README.md) records the maintained suite. The final audit is `EDA/metadata/reaction_health_review_2026-12-06.json` and records source, notebook and record-level reconciliation checks.

All fifteen notebooks pass v4.5 schema, compilation and definition-import checks; only the new reaction/health notebook was reexecuted for this final validation. Five hundred acquired raw assets across separate manifests pass hash/size checks, including the 21 new assets. Sample/full profiles, pair rows, claims, observations and reference values reconcile; original declarations match while sample evidence links retain their selected context. Three existing terminal workflows remain functional. Earlier scientific CSVs retain only the two previously verified metadata differences. The user's `.gitignore` addition was preserved. No staging, commit or push was performed.

Remaining work is specific: resolve the named-pair identity discrepancy; seek usable evidence for the two remaining pairs; obtain comparable human-relevant mixture data and exact-product planting-to-harvest residues; fill formulation/species/dose/condition gaps. A general reaction catalogue, safe-mixture classifier and human-risk model remain unestablished.
