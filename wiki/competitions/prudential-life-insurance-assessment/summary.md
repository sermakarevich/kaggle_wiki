# Prudential Life Insurance Assessment (2015)

**Modality:** tabular · **Task:** classification · **Metric:** kappa · **Domain:** insurance · **Prize:** $30,000 · **Teams:** 2,610

This competition required classifying insurance risk using tabular data, emphasizing robustness due to the challenging QuadraticWeightedKappa metric. Winning strategies prioritized metric-specific calibration and diverse ensembling over raw predictive accuracy, often requiring custom post-processing to stabilize scores between CV and private leaderboards. The most critical insight is that optimizing directly for the ordinal metric, rather than standard log-loss, is necessary for success.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [kappa](../../by_metric/kappa.md) · [insurance](../../by_domain/insurance.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)

This competition focused on ordinal regression with a heavily overfitting public leaderboard and a Kappa metric that penalizes extreme errors. Winning approaches universally prioritized robustness and metric-specific calibration over raw predictive accuracy, leveraging diverse ensembling strategies ranging from median voting and stacking to direct test-set optimization. Successful pipelines heavily combined extensive feature engineering, dimensionality reduction, and custom post-processing to navigate the instability between cross-validation and private leaderboard scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_fahadmehfoooz-classification-with-model-interpretation](notebooks/votes_01_fahadmehfoooz-classification-with-model-interpretation/classification-with-model-interpretation.ipynb)
- [votes_10_karansarpal-machine-learning-for-risk-classification-ks](notebooks/votes_10_karansarpal-machine-learning-for-risk-classification-ks/machine-learning-for-risk-classification-ks.ipynb)

The top-voted notebooks collectively establish robust tabular baselines through systematic preprocessing, feature engineering, and hyperparameter tuning across tree-based and neural architectures. They emphasize practical competition techniques such as ordinal metric optimization via class-specific offsets, model interpretability with SHAP/LIME, and strategic dimensionality reduction to handle high-dimensional medical data. The community prioritizes reproducible, scikit-learn-centric workflows that balance simplicity with performance, often leveraging XGBoost and dense neural networks as foundational starting points.
