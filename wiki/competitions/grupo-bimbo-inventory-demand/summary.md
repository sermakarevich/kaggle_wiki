# Grupo Bimbo Inventory Demand (2016)

**Modality:** tabular · **Task:** forecasting · **Metric:** rmsle · **Domain:** inventory_demand · **Prize:** $25,000 · **Teams:** 1,963

This competition required time-series forecasting of inventory demand, necessitating models that capture temporal dependencies and product-specific dynamics. Top solutions combined gradient boosting methods like XGBoost with deep learning, emphasizing rigorous lag feature engineering and strict temporal cross-validation. The most critical insight is that success hinges on treating the problem as a sequence prediction task, where maintaining temporal integrity and product-level feature aggregation outweighs raw model complexity.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [rmsle](../../by_metric/rmsle.md) · [inventory_demand](../../by_domain/inventory_demand.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_19](solutions/rank_19/solution.md)
- [rank_xx_23255](solutions/rank_xx_23255/solution.md)

This competition centered on time-series inventory and demand prediction, where temporal consistency and lag engineering proved decisive for high rankings. Winning approaches predominantly leveraged XGBoost alongside linear and deep learning models, with top performers heavily emphasizing iterative lag computation, cross-validation that strictly mimicked the competition's temporal splits, and strategic feature aggregation. Success hinged on balancing computational constraints with rich temporal/categorical feature engineering, often utilizing ensembling or memory-efficient per-product modeling to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vykhand-exploring-products](notebooks/votes_01_vykhand-exploring-products/exploring-products.ipynb)
- [votes_04_anokas-exploratory-data-analysis](notebooks/votes_04_anokas-exploratory-data-analysis/exploratory-data-analysis.ipynb)
- [votes_09_abbysobh-classifying-client-type-using-client-names](notebooks/votes_09_abbysobh-classifying-client-type-using-client-names/classifying-client-type-using-client-names.ipynb)

The community's top notebooks prioritize rigorous exploratory data analysis and heuristic feature engineering, particularly focusing on cleaning noisy text metadata (product names, client names) and aggregating time-series statistics. Key contributions include deriving semantic features via Bag-of-Words and regex classification, identifying critical data quirks like temporal misalignment and skewed distributions, and establishing competitive constant baselines to gauge metric sensitivity.
