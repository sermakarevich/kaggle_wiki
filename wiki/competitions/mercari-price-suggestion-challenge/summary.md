# Mercari Price Suggestion Challenge (2017)

**Modality:** tabular · **Task:** regression · **Metric:** rmsle · **Domain:** ecommerce_pricing · **Prize:** $100,000 · **Teams:** 2,380

This competition required predicting e-commerce product prices using tabular data and product descriptions, measured by Root Mean Squared Logarithmic Error. Winning strategies emphasized ensemble diversity by combining sequence models (GRUs) with sparse linear models (LightGBM) and robust feature engineering. The most critical insight is the necessity of efficient target transformation (log-scaling) combined with lightweight ensembling to stabilize predictions and maximize performance under compute constraints.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmsle](../../by_metric/rmsle.md) · [ecommerce_pricing](../../by_domain/ecommerce_pricing.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_18](solutions/rank_18/solution.md)

This competition focused on price prediction for e-commerce products, heavily emphasizing text processing and tabular feature engineering under strict compute constraints. Winning approaches consistently prioritized ensemble diversity through varied input representations and preprocessing pipelines over raw model complexity, leveraging dynamic training schedules and efficient blending techniques to maximize performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_thykhuely-mercari-interactive-eda-topic-modelling](notebooks/votes_01_thykhuely-mercari-interactive-eda-topic-modelling/mercari-interactive-eda-topic-modelling.ipynb)
- [votes_02_knowledgegrappler-a-simple-nn-solution-with-keras-0-48611-pl](notebooks/votes_02_knowledgegrappler-a-simple-nn-solution-with-keras-0-48611-pl/a-simple-nn-solution-with-keras-0-48611-pl.ipynb)
- [votes_05_lopuhin-eli5-for-mercari](notebooks/votes_05_lopuhin-eli5-for-mercari/eli5-for-mercari.ipynb)
- [votes_06_valkling-mercari-rnn-2ridge-models-with-notes-0-42755](notebooks/votes_06_valkling-mercari-rnn-2ridge-models-with-notes-0-42755/mercari-rnn-2ridge-models-with-notes-0-42755.ipynb)
- [votes_10_maheshdadhich-i-will-sell-everything-for-free-0-55](notebooks/votes_10_maheshdadhich-i-will-sell-everything-for-free-0-55/i-will-sell-everything-for-free-0-55.ipynb)

The community's top notebooks for this competition focus heavily on establishing robust baselines using hybrid architectures that combine sequence models (GRUs/RNNs) with sparse linear models (Ridge, LightGBM, XGBoost). Contributors emphasize efficient text and categorical feature engineering, particularly through TF-IDF, SVD compression, and hierarchical category splitting, alongside critical target transformations like log-scaling. Interpretability tools, runtime optimization techniques, and lightweight ensembling strategies are consistently highlighted as key drivers for stabilizing predictions and maximizing leaderboard performance.
