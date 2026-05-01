# Home Credit Default Risk (2018)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** banking · **Prize:** $70,000 · **Teams:** 7,176

This competition focused on predicting credit default risk using complex, multi-source tabular data with significant train-test distribution shifts. Winning approaches universally prioritized extensive, domain-driven feature engineering and massive model diversity over aggressive hyperparameter tuning. Successful pipelines typically combined hundreds of hand-crafted and algorithmically derived features with diverse base learners, ultimately relying on sophisticated multi-level stacking, direct AUC optimization, or weighted blending to maximize generalization.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [banking](../../by_domain/banking.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_xx_57175](solutions/rank_xx_57175/solution.md)

This competition focused on predicting credit default risk using complex, multi-source tabular data with significant train-test distribution shifts. Winning approaches universally prioritized extensive, domain-driven feature engineering and massive model diversity over aggressive hyperparameter tuning. Successful pipelines typically combined hundreds of hand-crafted and algorithmically derived features with diverse base learners, ultimately relying on sophisticated multi-level stacking, direct AUC optimization, or weighted blending to maximize generalization.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_willkoehrsen-start-here-a-gentle-introduction](notebooks/votes_01_willkoehrsen-start-here-a-gentle-introduction/start-here-a-gentle-introduction.ipynb)
- [votes_02_codename007-home-credit-complete-eda-feature-importance](notebooks/votes_02_codename007-home-credit-complete-eda-feature-importance/home-credit-complete-eda-feature-importance.ipynb)
- [votes_04_willkoehrsen-introduction-to-manual-feature-engineering](notebooks/votes_04_willkoehrsen-introduction-to-manual-feature-engineering/introduction-to-manual-feature-engineering.ipynb)
- [votes_05_ogrellier-feature-selection-with-null-importances](notebooks/votes_05_ogrellier-feature-selection-with-null-importances/feature-selection-with-null-importances.ipynb)
- [votes_06_willkoehrsen-intro-to-model-tuning-grid-and-random-search](notebooks/votes_06_willkoehrsen-intro-to-model-tuning-grid-and-random-search/intro-to-model-tuning-grid-and-random-search.ipynb)
- [votes_07_willkoehrsen-automated-feature-engineering-basics](notebooks/votes_07_willkoehrsen-automated-feature-engineering-basics/automated-feature-engineering-basics.ipynb)
- [votes_08_gpreda-home-credit-default-risk-extensive-eda](notebooks/votes_08_gpreda-home-credit-default-risk-extensive-eda/home-credit-default-risk-extensive-eda.ipynb)
- [votes_09_willkoehrsen-introduction-to-feature-selection](notebooks/votes_09_willkoehrsen-introduction-to-feature-selection/introduction-to-feature-selection.ipynb)

The community's top-voted notebooks for this competition collectively emphasize a structured progression from comprehensive tabular EDA and relational data aggregation to robust baseline modeling with LightGBM. Contributors heavily focus on manual and automated feature engineering techniques, statistical feature selection methods like null importances, and systematic hyperparameter tuning workflows. The prevailing consensus highlights that thoughtful feature construction, careful train/test alignment, and iterative dimensionality reduction consistently outperform naive architectural complexity or aggressive correlation-based filtering.
