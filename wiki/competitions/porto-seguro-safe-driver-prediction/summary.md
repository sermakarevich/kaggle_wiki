# Porto Seguro’s Safe Driver Prediction (2017)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** insurance · **Prize:** $25,000 · **Teams:** 5,156

This competition required predicting driver insurance risk using high-dimensional tabular data with severe class imbalance. Top solutions combined diverse model ensembling, typically pairing tree-based models with neural networks, and utilized automated feature generation. The most critical technical insight is the necessity of robust local cross-validation alignment and careful regularization to manage high variance and prevent overfitting.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [insurance](../../by_domain/insurance.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_20](solutions/rank_20/solution.md)
- [rank_29](solutions/rank_29/solution.md)

This competition focused on predicting driver insurance risk from high-dimensional, anonymous tabular data with severe class imbalance and high cross-validation variance. Winning approaches consistently prioritized robust local cross-validation alignment, diverse model ensembling, and automated or representation-based feature generation over manual engineering. The top solutions demonstrated that combining tree-based models with neural networks, leveraging test data for unsupervised learning, and carefully managing overfitting through regularization and resampling were key to securing high placements.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_rafjaa-resampling-strategies-for-imbalanced-datasets](notebooks/votes_01_rafjaa-resampling-strategies-for-imbalanced-datasets/resampling-strategies-for-imbalanced-datasets.ipynb)
- [votes_02_arthurtok-interactive-porto-insights-a-plot-ly-tutorial](notebooks/votes_02_arthurtok-interactive-porto-insights-a-plot-ly-tutorial/interactive-porto-insights-a-plot-ly-tutorial.ipynb)
- [votes_04_bertcarremans-data-preparation-exploration](notebooks/votes_04_bertcarremans-data-preparation-exploration/data-preparation-exploration.ipynb)
- [votes_05_aharless-xgboost-cv-lb-284](notebooks/votes_05_aharless-xgboost-cv-lb-284/xgboost-cv-lb-284.ipynb)
- [votes_06_tilii7-hyperparameter-grid-search-with-xgboost](notebooks/votes_06_tilii7-hyperparameter-grid-search-with-xgboost/hyperparameter-grid-search-with-xgboost.ipynb)
- [votes_07_ogrellier-python-target-encoding-for-categorical-features](notebooks/votes_07_ogrellier-python-target-encoding-for-categorical-features/python-target-encoding-for-categorical-features.ipynb)
- [votes_08_batzner-gini-coefficient-an-intuitive-explanation](notebooks/votes_08_batzner-gini-coefficient-an-intuitive-explanation/gini-coefficient-an-intuitive-explanation.ipynb)

The top-voted notebooks collectively provide a comprehensive guide to tackling the Porto Seguro Safe Driver Prediction competition, spanning exploratory data analysis, rigorous handling of class imbalance, and advanced feature engineering techniques like smoothed target encoding. They establish robust baseline pipelines using tree-based models (XGBoost, LightGBM) and neural networks, while emphasizing disciplined cross-validation, hyperparameter tuning, and stacking ensembles to maximize leaderboard performance.
