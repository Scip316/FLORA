# T1 derived datasets

The [product/component/reaction database](../../../docs/research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md) adds `evidence/product_component_reactions.sqlite` and `product_reaction_database/` CSV exports, including source-qualified reaction, fruit and human-health associations. External product registers and model predictions retain their own identities and evidence scopes.

Its CSVs are grouped into `product_reaction_database/products/`, `chemistry/`, `reactions/`, `health/`, `soil/` and `provenance/`. The root `summary.json` records each exact export path. SQL table names and the SQLite path remain stable.

Purpose folders hold product, interaction, health, monitoring and linked-reference exports. `evidence/` contains the consolidated historical retrieval tables; `runs/` contains generated terminal/Excel retrieval results. Sample results remain in each purpose's `sample/` folder and are never appended to full exports.

Use [shared consolidated product tables](../Shared/README.md) when working across purposes. Rebuilds and dependencies are listed in [EDA](../../../EDA/README.md). Source-specific evidence scopes remain separate; these tables do not establish a validated clinical-risk model.
