# TalkingData Mobile User Demographics (2016)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** demographics · **Prize:** $25,000 · **Teams:** 1,680

This competition required predicting mobile user demographics using raw device, app, and event interaction logs. Winning solutions utilized diverse ensembles of tree-based models and neural networks, heavily relying on targeted feature engineering and TF-IDF vectorization. The most critical technical insight was the combination of robust cross-validation, multi-model stacking, and the strategic exploitation of data leaks to maximize performance.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [demographics](../../by_domain/demographics.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_30](solutions/rank_30/solution.md)
- [rank_xx_22188](solutions/rank_xx_22188/solution.md)
- [rank_xx_22413](solutions/rank_xx_22413/solution.md)
- [rank_xx_23463](solutions/rank_xx_23463/solution.md)

This Kaggle tabular competition focused on predicting mobile user demographics from raw device, app, and event interaction logs. Winning approaches predominantly leveraged highly diverse ensembles of tree-based models and neural networks, heavily relying on targeted feature engineering, TF-IDF vectorization, and strategic data splitting. A notable trend across top solutions was the responsible exploitation of discovered data leaks, combined with robust cross-validation and multi-model stacking to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_dvasyukova-a-linear-model-on-apps-and-labels](notebooks/votes_01_dvasyukova-a-linear-model-on-apps-and-labels/a-linear-model-on-apps-and-labels.ipynb)
- [votes_02_beyondbeneath-geolocation-visualisations](notebooks/votes_02_beyondbeneath-geolocation-visualisations/geolocation-visualisations.ipynb)
- [votes_03_dvasyukova-brand-and-model-based-benchmarks](notebooks/votes_03_dvasyukova-brand-and-model-based-benchmarks/brand-and-model-based-benchmarks.ipynb)
- [votes_10_dvasyukova-user-portraits](notebooks/votes_10_dvasyukova-user-portraits/user-portraits.ipynb)

The community's top notebooks primarily establish strong, interpretable baselines using linear models, XGBoost, and sparse neural networks, while also exploring geographic and demographic patterns through targeted EDA. Authors heavily emphasize memory-efficient sparse feature construction from high-cardinality categorical data and event logs, often leveraging custom batch generators or scipy sparse matrices to bypass hardware constraints. Key methodological takeaways include optimizing directly for multinomial log-loss, applying prior-weighted smoothing for group probabilities, and using model coefficients to uncover demographic usage trends.
