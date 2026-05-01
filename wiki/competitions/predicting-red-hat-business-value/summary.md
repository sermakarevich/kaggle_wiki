# Predicting Red Hat Business Value (2016)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** business_analytics · **Prize:** $50,000 · **Teams:** 2,260

This classification competition required predicting binary business value across groups, emphasizing temporal consistency and structural patterns. Winning strategies focused on data-centric feature engineering, utilizing group-based timeline filtering and confidence-based pseudo-scores rather than complex models. The most critical insight was the effectiveness of robust tabular baselines, particularly XGBoost, combined with careful handling of high-cardinality and temporal aggregation.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [business_analytics](../../by_domain/business_analytics.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)

The competition focused on group-level binary prediction tasks where temporal alignment and intra-group consistency heavily influenced outcomes. Winning approaches prioritized data-centric strategies over model complexity, leveraging group-based timeline filtering, confidence-based pseudo-scores, and histogram-based feature engineering to capture structural patterns. Final submissions relied on iterative leaderboard refinement, rule-based leakage corrections, and simple model mixtures rather than intricate architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_anokas-time-travel-eda](notebooks/votes_01_anokas-time-travel-eda/time-travel-eda.ipynb)

The top-voted notebooks collectively emphasize temporal exploratory data analysis, robust tabular baselines, and efficient feature engineering for high-cardinality categoricals. They predominantly leverage XGBoost (both linear and tree-based variants) with strategies like sparse matrix construction, categorical compression, and group-level temporal aggregation. The community also highlights automated hyperparameter tuning and deterministic interpolation techniques as key approaches for rapid prototyping and strong initial scores.
