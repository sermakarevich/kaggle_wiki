# GoDaddy - Microbusiness Density Forecasting (2022)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** business_forecasting · **Prize:** $60,000 · **Teams:** 3,547

The competition required forecasting county-level microbusiness density across the US, a challenging time series task involving non-stationary data and significant data anomalies. Winning solutions generally avoided complex models, instead prioritizing robust cross-validation, target transformation into relative changes, and the engineering of lag and geospatial features. The most critical insight was that careful target engineering and simple, generalized models often outperformed complex architectures.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [business_forecasting](../../by_domain/business_forecasting.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_xx_375802](solutions/rank_xx_375802/solution.md)
- [rank_xx_377829](solutions/rank_xx_377829/solution.md)
- [rank_xx_395011](solutions/rank_xx_395011/solution.md)

The competition focuses on forecasting county-level microbusiness density across the US, a task characterized by highly non-stationary time series data, population drift, and significant edge cases like data breaks and anomalies. Winning approaches diverged in methodology but converged on strict generalization principles: some prioritized raw data preservation, simple linear models, and greedy feature selection to avoid overfitting, while others reformulated the target into ratios or active flags and leveraged specialized architectures like GRUs or SVR. Across all top solutions, robust cross-validation strategies, careful target engineering, and post-processing overrides proved more impactful than complex architectures or aggressive data cleaning.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_titericz-better-xgb-baseline](notebooks/votes_01_titericz-better-xgb-baseline/better-xgb-baseline.ipynb)
- [votes_02_cdeotte-linear-regression-baseline-lb-1-092](notebooks/votes_02_cdeotte-linear-regression-baseline-lb-1-092/linear-regression-baseline-lb-1-092.ipynb)
- [votes_03_vitalykudelya-use-discrete-nature-of-microbusiness-density](notebooks/votes_03_vitalykudelya-use-discrete-nature-of-microbusiness-density/use-discrete-nature-of-microbusiness-density.ipynb)
- [votes_04_batprem-godaddy-tune-stacking](notebooks/votes_04_batprem-godaddy-tune-stacking/godaddy-tune-stacking.ipynb)
- [votes_05_cdeotte-seasonal-model-with-validation-lb-1-091](notebooks/votes_05_cdeotte-seasonal-model-with-validation-lb-1-091/seasonal-model-with-validation-lb-1-091.ipynb)
- [votes_06_vadimkamaev-micro-business-catboost](notebooks/votes_06_vadimkamaev-micro-business-catboost/micro-business-catboost.ipynb)
- [votes_07_batprem-voting-xgb-lgbm-cat](notebooks/votes_07_batprem-voting-xgb-lgbm-cat/voting-xgb-lgbm-cat.ipynb)
- [votes_08_batprem-godaddy-add-external-data](notebooks/votes_08_batprem-godaddy-add-external-data/godaddy-add-external-data.ipynb)
- [votes_09_batprem-godaddy-mixing-technique](notebooks/votes_09_batprem-godaddy-mixing-technique/godaddy-mixing-technique.ipynb)
- [votes_10_tetsutani-catboost-only-tune-score-lb1-3827](notebooks/votes_10_tetsutani-catboost-only-tune-score-lb1-3827/catboost-only-tune-score-lb1-3827.ipynb)

The community's top-voted notebooks focus on time-series forecasting for county-level microbusiness density, heavily emphasizing target transformation to relative changes to align with the SMAPE metric. Contributors consistently engineer lag, rolling, and geospatial features, integrate external census data, and implement fallback strategies for low-activity or zero-density regions. Model architectures range from simple linear and seasonal baselines to complex stacking and voting ensembles of tree-based learners, with CatBoost, XGBoost, and LightGBM being the dominant frameworks.
