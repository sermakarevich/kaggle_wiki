# Santander Value Prediction Challenge (2018)

**Modality:** tabular · **Task:** regression · **Metric:** rmsle · **Domain:** finance · **Prize:** $60,000 · **Teams:** 4,463

This regression challenge required forecasting a continuous target variable using structured, tabular transaction data. Winning solutions utilized gradient boosting models like XGBoost and LightGBM, focusing heavily on client-level aggregations rather than raw time-series modeling. The single most critical technical insight was detecting and exploiting a severe consecutive-row data leak, necessitating robust, leak-aware post-processing and validation.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmsle](../../by_metric/rmsle.md) · [finance](../../by_domain/finance.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_16](solutions/rank_16/solution.md)
- [rank_xx_59299](solutions/rank_xx_59299/solution.md)
- [rank_xx_61396](solutions/rank_xx_61396/solution.md)

The Santander Customer Transaction Prediction competition centered on forecasting a continuous target variable from highly structured, tabular transaction data. Winning approaches universally pivoted on detecting and exploiting a severe consecutive-row data leak, shifting focus from complex deep learning or raw time-series modeling to robust client-level aggregations and stratified validation. Ultimately, top solutions converged on blending gradient boosting models (primarily XGBoost and LightGBM) with strict leak-based post-processing to secure top leaderboard positions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sudalairajkumar-simple-exploration-baseline-santander-value](notebooks/votes_01_sudalairajkumar-simple-exploration-baseline-santander-value/simple-exploration-baseline-santander-value.ipynb)
- [votes_02_samratp-lightgbm-xgboost-catboost](notebooks/votes_02_samratp-lightgbm-xgboost-catboost/lightgbm-xgboost-catboost.ipynb)
- [votes_03_tezdhar-breaking-lb-fresh-start](notebooks/votes_03_tezdhar-breaking-lb-fresh-start/breaking-lb-fresh-start.ipynb)
- [votes_05_alexpengxiao-preprocessing-model-averaging-by-xgb-lgb-1-39](notebooks/votes_05_alexpengxiao-preprocessing-model-averaging-by-xgb-lgb-1-39/preprocessing-model-averaging-by-xgb-lgb-1-39.ipynb)
- [votes_07_nulldata-jiazhen-to-armamut-via-gurchetan1000-0-56](notebooks/votes_07_nulldata-jiazhen-to-armamut-via-gurchetan1000-0-56/jiazhen-to-armamut-via-gurchetan1000-0-56.ipynb)
- [votes_08_nanomathias-distribution-of-test-vs-training-data](notebooks/votes_08_nanomathias-distribution-of-test-vs-training-data/distribution-of-test-vs-training-data.ipynb)
- [votes_09_johnfarrell-giba-s-property-extended-extended-result](notebooks/votes_09_johnfarrell-giba-s-property-extended-extended-result/giba-s-property-extended-extended-result.ipynb)
- [votes_10_ogrellier-feature-scoring-vs-zeros](notebooks/votes_10_ogrellier-feature-scoring-vs-zeros/feature-scoring-vs-zeros.ipynb)

The community's top-voted notebooks primarily establish robust regression baselines using gradient boosting frameworks (LightGBM, XGBoost, CatBoost) alongside systematic exploratory data analysis to detect distributional shifts and target skew. Several contributors emphasize practical tabular tricks such as constant/duplicate column removal, log-transformations, row-wise statistical aggregations, and distribution-aware feature filtering. A minority of notebooks explore unconventional approaches, including exploiting structural data leakage and brute-force pattern matching to bypass traditional modeling pipelines.
