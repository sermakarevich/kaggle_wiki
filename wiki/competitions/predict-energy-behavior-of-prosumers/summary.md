# Enefit - Predict Energy Behavior of Prosumers (2023)

**Modality:** tabular · **Task:** forecasting · **Metric:** mae · **Domain:** energy · **Prize:** $50,000 · **Teams:** 2,731

This competition required forecasting complex energy consumption and production for prosumers, necessitating handling temporal dependencies and weather interactions. Winning solutions combined gradient boosting models (XGBoost, LightGBM) with recurrent networks, heavily augmented by extensive lag features and astronomical data. The most critical technical insight was the necessity of robust time-series cross-validation and strategic target transformations to prevent data leakage and improve generalization.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [mae](../../by_metric/mae.md) · [energy](../../by_domain/energy.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_12](solutions/rank_12/solution.md)

This energy forecasting competition required handling complex temporal dependencies, weather interactions, and target normalization across consumption and production targets. Winning approaches predominantly relied on gradient boosting models (XGBoost, LightGBM) and recurrent networks (GRU), heavily augmented by extensive lag-based feature engineering, astronomical/weather aggregations, and robust time-series cross-validation. Success hinged on strategic target transformations, online retraining, and diverse ensembling techniques calibrated against public leaderboard signals.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_rafiko1-enefit-xgboost-starter](notebooks/votes_01_rafiko1-enefit-xgboost-starter/enefit-xgboost-starter.ipynb)
- [votes_02_siddhvr-enefit-pebop-eda-plotly-and-modelling](notebooks/votes_02_siddhvr-enefit-pebop-eda-plotly-and-modelling/enefit-pebop-eda-plotly-and-modelling.ipynb)
- [votes_03_sohier-enefit-basic-submission-demo](notebooks/votes_03_sohier-enefit-basic-submission-demo/enefit-basic-submission-demo.ipynb)
- [votes_04_kononenko-v3-tuned-enefit-pebop-eda-plotly-and-modelling](notebooks/votes_04_kononenko-v3-tuned-enefit-pebop-eda-plotly-and-modelling/v3-tuned-enefit-pebop-eda-plotly-and-modelling.ipynb)
- [votes_05_batprem-enefit-pebop-catboost-added](notebooks/votes_05_batprem-enefit-pebop-catboost-added/enefit-pebop-catboost-added.ipynb)
- [votes_06_siddhvr-enefit-pebop-lgbm-ensemble](notebooks/votes_06_siddhvr-enefit-pebop-lgbm-ensemble/enefit-pebop-lgbm-ensemble.ipynb)
- [votes_07_vitalykudelya-explain-dataset-and-baseline](notebooks/votes_07_vitalykudelya-explain-dataset-and-baseline/explain-dataset-and-baseline.ipynb)
- [votes_08_vitalykudelya-enefit-target-diff](notebooks/votes_08_vitalykudelya-enefit-target-diff/enefit-target-diff.ipynb)
- [votes_09_greysky-enefit-generic-notebook](notebooks/votes_09_greysky-enefit-generic-notebook/enefit-generic-notebook.ipynb)
- [votes_10_vincentschuler-enefit-baseline-cross-validation](notebooks/votes_10_vincentschuler-enefit-baseline-cross-validation/enefit-baseline-cross-validation.ipynb)

The community's top-voted notebooks for the Enefit energy forecasting competition focus on building robust baselines and advanced ensembling strategies using gradient boosting models (XGBoost, LightGBM, CatBoost). Authors heavily emphasize memory-optimized feature engineering with Polars, precise temporal alignment to prevent leakage, and innovative target differencing techniques. Interactive EDA with Plotly and FFT analysis are commonly used to validate seasonal patterns, while inference pipelines are structured to handle iterative state updates efficiently within the competition API.
