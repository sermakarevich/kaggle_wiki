# BNP Paribas Cardif Claims Management (2016)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** insurance · **Prize:** $30,000 · **Teams:** 2,920

This classification competition required predicting claims management outcomes using a panel time-series dataset of anonymized insurance variables. Winning strategies focused heavily on aggressive feature engineering, including likelihood encoding, multi-level interactions, and lag/lead targets, rather than complex model architectures. The most critical insight was unmasking structural patterns by treating systematic missingness and distributional shifts as predictive signals within the anonymized data.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [insurance](../../by_domain/insurance.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)

This competition centered on a panel time-series dataset with anonymized variables, requiring careful handling of contract lifespans and categorical interactions. Top solutions prioritized aggressive feature engineering—such as likelihood encoding, multi-level interactions, lag/lead targets, and group-by aggregates—over complex model architectures. While ensembling was utilized, success hinged on unanonymizing variables to uncover structural patterns and distilling large model pools into focused, geometric-mean-weighted stacks.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jpmiller-grouping-items-by-stockout-pattern](notebooks/votes_01_jpmiller-grouping-items-by-stockout-pattern/grouping-items-by-stockout-pattern.ipynb)
- [votes_06_bobcz3-exploring-bnp-data-distributions](notebooks/votes_06_bobcz3-exploring-bnp-data-distributions/exploring-bnp-data-distributions.ipynb)
- [votes_10_confirm-xfeat-cudf-lightgbm-catboost-wip](notebooks/votes_10_confirm-xfeat-cudf-lightgbm-catboost-wip/xfeat-cudf-lightgbm-catboost-wip.ipynb)

The top-voted notebooks primarily establish strong tree-based baselines (XGBoost, ExtraTrees, Random Forest, CatBoost, LightGBM) while exploring creative feature engineering techniques for tabular and forecasting tasks. Several contributions emphasize novel preprocessing strategies, such as reversing implicit feature scaling, GPU-accelerated interaction generation, and clustering items by stockout patterns. Additionally, exploratory analyses highlight how distributional shifts and systematic missingness can serve as predictive signals in anonymized or retail datasets.
