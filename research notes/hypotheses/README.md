# Historical concentration hypotheses

Repository status reviewed: 2 December 2026.

The [register](hypothesis_register.csv) contains **140 hypotheses**. It covers food residue concentrations, co-detected chemicals, processing, persistence, crop response, cell assays, explicit metabolite links and human-health follow-up. Each question has an ID, target, source, analysis and interpretation boundary.

Read [all questions grouped by topic](HYPOTHESES.md), the [findings report](../../docs/research/reports/HYPOTHESIS_FINDINGS.md), or the [review workbook](../../EDA/workbooks/hypothesis_eda.xlsx).

This completed 30 November pass selected **measured residue concentration in food**, with by-products and their relationship to human health included in the investigation. The first worked concentration cohort is UK 2025 mango samples with fludioxonil; its azoxystrobin co-detections provide a second numeric field for correlation and joint-profile clustering. Broader food/definition-specific analyses remain part of the same pass.

## Target and analysis contract

| Item | Decision |
|---|---|
| Primary measured target | Reported food residue concentration, mg/kg, retaining the original food and residue definition. |
| Primary monitoring source | UK 2025 source export, DB090; FDA FY2024, DB097, supplies separate secondary analyses. The studies are not pooled. |
| Primary worked cohort | Mango / fludioxonil; joint-profile subset requires separately quantified azoxystrobin in the same sample. |
| Eligibility | Exact, positive quantified results only. Missing, trace, qualified, combined and below-limit states retain their meanings. Combined definitions are analysed as their reported sums, never decomposed into invented component concentrations. |
| Main explanatory fields | Same-food/same-definition region, sampling date and organic annotation; paired measured chemical concentrations; separately analysed processing and persistence conditions. |
| Human-health extension | Audit explicitly linked metabolite identities, reported oral reference values and ADME coverage. No disease label is assigned to a monitoring sample. |
| K-means / EM | Standardised log10 joint concentration profiles, K-means k=2–5 and full-covariance Gaussian mixtures k=1–4. K-means uses silhouette, GMM uses BIC; repeated subsampling measures assignment stability. |
| Cluster interpretation | Both concentration axes define the clusters. Cluster differences on those axes are descriptive and are not independent prediction tests, causal interactions or safety categories. Rounding, selected positive samples, small groups and unstable assignments matter. |
| Multiplicity | All executed inferential contrasts receive global Benjamini–Yekutieli adjustment; Benjamini–Hochberg is reported as sensitivity. Grouped processing, persistence, crop and cell summaries remain descriptive where dependence is unresolved. |
| Clinical questions | Explicitly recorded as needing paired application, residue, digestion/internal dose or human outcome data where current tables cannot answer them. |

These are **exploratory hypotheses informed by an earlier EDA and a feasibility/pilot inspection**. They are not a blinded preregistration. Full-pass model settings are documented in the topic notebook; candidate cluster fragility checks were informed by the pilot. Statistical signals require further replication and study-design review.

## Run and navigate

```powershell
python EDA/scripts/notebook_support.py hypothesis_eda --rebuild --sample
python EDA/scripts/notebook_support.py hypothesis_eda --rebuild
```

The representative sample exercises a within-food comparison, a paired chemical concentration, processing, a plot-level crop association, the explicit metabolite-link adapter and both clustering methods. Full results go to `data/derived/T1/hypotheses/`, charts directly in the topic notebook, and the review workbook to `EDA/workbooks/hypothesis_eda.xlsx`. Sample outputs remain under `data/derived/T1/hypotheses/sample/` and do not count as full-pass evidence.

The analysis reuses the existing source adapters, source files and prior tables. All original downloads are checked against the acquisition manifest; no raw measurements are overwritten. Unmatched chemical aliases, combined definitions, unresolved UUIDs and missing health links remain visible.

## Continued all-cohort analysis

The [continued EDA](../../docs/research/reports/RESIDUE_CORRELATIONS.md) extends four programmes and retains the original 140-ID register/results. Tests/clusters remain exploratory, not independent confirmation or risk classes. Current T1 work compares Product A/B ingredients, health evidence, documented interactions and crop/human consequences from planting through harvest; broader/post-harvest EDA is background. Establish source stage before treating measurements as harvest outcomes. See [run instructions](../../EDA/notebooks/monitoring/02_concentrations_clusters.ipynb).

Method references: [scikit-learn K-means and clustering](https://scikit-learn.org/1.6/modules/clustering.html), [Gaussian mixtures and EM](https://scikit-learn.org/1.6/modules/mixture.html), [SciPy rank correlation](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.stats.spearmanr.html) and [multiple-testing adjustment](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.stats.false_discovery_control.html). Residue interpretation follows the distinction between parent/metabolite components and reported definitions described in [OECD residue guidance](https://www.oecd.org/content/dam/oecd/en/publications/reports/2009/07/guidance-document-on-the-definition-of-residue-second-edition_65d84bf0/66ca5caa-en.pdf); mixture health assessments require exposure and endpoint context, as described by [EFSA](https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2019.5634).
