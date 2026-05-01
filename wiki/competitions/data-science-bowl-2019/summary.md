# 2019 Data Science Bowl (2019)

**Modality:** tabular · **Task:** classification · **Metric:** kappa · **Domain:** educational_gaming · **Prize:** $160,000 · **Teams:** 3,493

This competition required predicting student accuracy groups using raw event logs and session data. Top solutions utilized either extensive manual feature engineering with gradient boosting models or complex deep learning pipelines incorporating custom embeddings. The most critical technical insight was stabilizing local validation against an unstable leaderboard, often achieved by converting the classification task into a regression problem and optimizing thresholds.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [kappa](../../by_metric/kappa.md) · [educational_gaming](../../by_domain/educational_gaming.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)

This educational data science competition focused on predicting student accuracy groups from raw event logs and session data. Winning approaches diverged between extensive manual feature engineering with tree-based ensembles and end-to-end deep learning pipelines using custom embeddings and count-based loss functions. Across all top solutions, success hinged on stabilizing local validation against an unstable leaderboard, strategically injecting test data into training, and carefully tuning thresholds or ensembling weights.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_artgor-quick-and-dirty-regression](notebooks/votes_01_artgor-quick-and-dirty-regression/quick-and-dirty-regression.ipynb)
- [votes_02_braquino-convert-to-regression](notebooks/votes_02_braquino-convert-to-regression/convert-to-regression.ipynb)
- [votes_03_erikbruin-data-science-bowl-2019-eda-and-baseline](notebooks/votes_03_erikbruin-data-science-bowl-2019-eda-and-baseline/data-science-bowl-2019-eda-and-baseline.ipynb)
- [votes_04_robikscube-2019-data-science-bowl-an-introduction](notebooks/votes_04_robikscube-2019-data-science-bowl-an-introduction/2019-data-science-bowl-an-introduction.ipynb)
- [votes_05_fatsaltyfish-convert-to-regression-feature-test](notebooks/votes_05_fatsaltyfish-convert-to-regression-feature-test/convert-to-regression-feature-test.ipynb)
- [votes_06_mhviraf-a-new-baseline-for-dsb-2019-catboost-model](notebooks/votes_06_mhviraf-a-new-baseline-for-dsb-2019-catboost-model/a-new-baseline-for-dsb-2019-catboost-model.ipynb)
- [votes_07_shahules-xgboost-feature-selection-dsbowl](notebooks/votes_07_shahules-xgboost-feature-selection-dsbowl/xgboost-feature-selection-dsbowl.ipynb)
- [votes_08_gpreda-2019-data-science-bowl-eda](notebooks/votes_08_gpreda-2019-data-science-bowl-eda/2019-data-science-bowl-eda.ipynb)
- [votes_09_hengzheng-bayesian-optimization-seed-blending](notebooks/votes_09_hengzheng-bayesian-optimization-seed-blending/bayesian-optimization-seed-blending.ipynb)
- [votes_10_ragnar123-feature-engineering-v-1-0](notebooks/votes_10_ragnar123-feature-engineering-v-1-0/feature-engineering-v-1-0.ipynb)

The top-voted notebooks for the Data Science Bowl 2019 primarily focus on exploratory data analysis, baseline pipeline construction, and advanced feature engineering tailored to sequential gameplay logs. A dominant theme is converting the ordinal classification task into a regression problem, leveraging optimized or quantile-based thresholds to maximize the Quadratic Weighted Kappa metric. The community heavily relies on gradient boosting frameworks (LightGBM, XGBoost, CatBoost), session-level aggregation, train/test distribution alignment, and group-aware cross-validation to prevent data leakage.
