# ASHRAE - Great Energy Predictor III (2019)

**Modality:** tabular · **Task:** forecasting · **Metric:** rmsle · **Domain:** energy_forecasting · **Prize:** $25,000 · **Teams:** 3,614

This competition required forecasting building energy consumption using time-series data and associated metadata. Winning strategies emphasized rigorous data cleaning, site-specific modeling, and stable feature sets over complex engineering. The most critical technical insight is the necessity of careful time-aware cross-validation and robust ensembling to prevent data leakage and stabilize predictions.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [rmsle](../../by_metric/rmsle.md) · [energy_forecasting](../../by_domain/energy_forecasting.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_497](solutions/rank_497/solution.md)
- [rank_xx_112872](solutions/rank_xx_112872/solution.md)
- [rank_xx_116773](solutions/rank_xx_116773/solution.md)

The ASHRAE Energy Prediction competition required forecasting building energy consumption using time-series and metadata features. Winning approaches universally prioritized rigorous data cleaning, anomaly detection, and minimal/stable feature sets over complex engineering. Success was driven by site-specific or granular modeling, careful time-aware cross-validation, and carefully tuned ensembling strategies that balanced diversity with robustness.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_caesarlupum-ashrae-start-here-a-gentle-introduction](notebooks/votes_01_caesarlupum-ashrae-start-here-a-gentle-introduction/ashrae-start-here-a-gentle-introduction.ipynb)
- [votes_02_rohanrao-ashrae-half-and-half](notebooks/votes_02_rohanrao-ashrae-half-and-half/ashrae-half-and-half.ipynb)
- [votes_03_nroman-eda-for-ashrae](notebooks/votes_03_nroman-eda-for-ashrae/eda-for-ashrae.ipynb)
- [votes_04_corochann-ashrae-training-lgbm-by-meter-type](notebooks/votes_04_corochann-ashrae-training-lgbm-by-meter-type/ashrae-training-lgbm-by-meter-type.ipynb)
- [votes_05_corochann-optuna-tutorial-for-hyperparameter-optimization](notebooks/votes_05_corochann-optuna-tutorial-for-hyperparameter-optimization/optuna-tutorial-for-hyperparameter-optimization.ipynb)
- [votes_06_aitude-ashrae-kfold-lightgbm-without-leak-1-08](notebooks/votes_06_aitude-ashrae-kfold-lightgbm-without-leak-1-08/ashrae-kfold-lightgbm-without-leak-1-08.ipynb)
- [votes_07_hmendonca-starter-eda-and-feature-selection-ashrae3](notebooks/votes_07_hmendonca-starter-eda-and-feature-selection-ashrae3/starter-eda-and-feature-selection-ashrae3.ipynb)
- [votes_08_khoongweihao-ashrae-leak-validation-bruteforce-heuristic-search](notebooks/votes_08_khoongweihao-ashrae-leak-validation-bruteforce-heuristic-search/ashrae-leak-validation-bruteforce-heuristic-search.ipynb)
- [votes_09_isaienkov-lightgbm-fe-1-19](notebooks/votes_09_isaienkov-lightgbm-fe-1-19/lightgbm-fe-1-19.ipynb)

The community's top-voted notebooks for the ASHRAE Energy Prediction competition primarily focus on foundational exploratory data analysis, memory-efficient preprocessing, and robust LightGBM baselines tailored for time-series regression. Contributors emphasize critical temporal validation strategies, aggressive memory optimization, and targeted feature engineering to handle weather data gaps and skewed energy consumption distributions. Advanced approaches also explore per-meter-type modeling, Optuna hyperparameter tuning, and leak-based ensemble weight optimization to stabilize leaderboard performance.
