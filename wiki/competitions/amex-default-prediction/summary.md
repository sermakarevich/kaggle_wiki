# American Express - Default Prediction (2022)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** finance · **Prize:** $100,000 · **Teams:** 4,874

This competition required predicting customer default risk using complex, imbalanced tabular financial data. Winning solutions utilized heavy ensembles combining gradient boosting models (LightGBM, CatBoost) with deep learning architectures like Transformers and GRUs. The most critical technical insight was the necessity of advanced, leak-free feature engineering, particularly temporal difference features and customer-level aggregations, to stabilize predictions against data drift and imbalance.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2022](../../by_year/2022.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_14](solutions/rank_14/solution.md)

The American Express Default Prediction competition required robust handling of tabular financial data with significant class imbalance and temporal drift. Winning approaches predominantly relied on heavy ensembles of tree-based models (LightGBM, CatBoost) and neural networks (Transformers, GRUs), heavily augmented by rigorous feature engineering, knowledge distillation, and leak-free cross-validation strategies.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cdeotte-xgboost-starter-0-793](notebooks/votes_01_cdeotte-xgboost-starter-0-793/xgboost-starter-0-793.ipynb)
- [votes_02_ragnar123-amex-lgbm-dart-cv-0-7977](notebooks/votes_02_ragnar123-amex-lgbm-dart-cv-0-7977/amex-lgbm-dart-cv-0-7977.ipynb)
- [votes_03_ambrosm-amex-eda-which-makes-sense](notebooks/votes_03_ambrosm-amex-eda-which-makes-sense/amex-eda-which-makes-sense.ipynb)
- [votes_04_ambrosm-amex-lightgbm-quickstart](notebooks/votes_04_ambrosm-amex-lightgbm-quickstart/amex-lightgbm-quickstart.ipynb)
- [votes_05_kellibelcher-amex-default-prediction-eda-lgbm-baseline](notebooks/votes_05_kellibelcher-amex-default-prediction-eda-lgbm-baseline/amex-default-prediction-eda-lgbm-baseline.ipynb)
- [votes_06_ragnar123-amex-lgbm-dart-cv-0-7963](notebooks/votes_06_ragnar123-amex-lgbm-dart-cv-0-7963/amex-lgbm-dart-cv-0-7963.ipynb)
- [votes_07_cdeotte-tensorflow-gru-starter-0-790](notebooks/votes_07_cdeotte-tensorflow-gru-starter-0-790/tensorflow-gru-starter-0-790.ipynb)
- [votes_08_jiweiliu-rapids-cudf-feature-engineering-xgb](notebooks/votes_08_jiweiliu-rapids-cudf-feature-engineering-xgb/rapids-cudf-feature-engineering-xgb.ipynb)
- [votes_09_cdeotte-tensorflow-transformer-0-790](notebooks/votes_09_cdeotte-tensorflow-transformer-0-790/tensorflow-transformer-0-790.ipynb)
- [votes_10_inversion-amex-competition-metric-python](notebooks/votes_10_inversion-amex-competition-metric-python/amex-competition-metric-python.ipynb)

The top-voted notebooks primarily establish robust tabular baselines using gradient boosting (XGBoost, LightGBM) and deep learning architectures (GRU, Transformer), emphasizing GPU-accelerated preprocessing with RAPIDS. Contributors consistently highlight targeted feature engineering—such as customer-level aggregations, temporal difference features, and payment-balance deltas—alongside careful handling of class imbalance and the competition's custom evaluation metric. EDA-focused submissions further reveal critical data quirks, including heavy downsampling, anonymization noise, and non-overlapping economic cycles, which directly inform validation strategies and pipeline design.
