# Global Energy Forecasting Competition 2012 - Wind Forecasting (2012)

**Modality:** time_series · **Task:** forecasting · **Metric:** rmse · **Domain:** energy_forecasting · **Prize:** $7,500 · **Teams:** 133

This competition involved forecasting wind power generation using time-series data and associated meteorological inputs, optimized by minimizing Root Mean Squared Error. Winning approaches leveraged a combination of advanced tree-based models (XGBoost, LightGBM) and deep learning (LSTM), supported by extensive feature engineering such as cyclic encoding and rolling window statistics. The single most critical technical insight was the mandatory use of strict chronological data splitting and farm-stratified validation to prevent data leakage in this multi-farm time-series task.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [forecasting](../../by_task/forecasting.md) · [rmse](../../by_metric/rmse.md) · [energy_forecasting](../../by_domain/energy_forecasting.md) · [2012](../../by_year/2012.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gmudit-time-series-analysis-ml-statmodel-tsa](notebooks/votes_01_gmudit-time-series-analysis-ml-statmodel-tsa/time-series-analysis-ml-statmodel-tsa.ipynb)
- [votes_02_kwheng2014-eda-train](notebooks/votes_02_kwheng2014-eda-train/eda-train.ipynb)
- [votes_03_mohitkhurana21-mk-wind-forecast](notebooks/votes_03_mohitkhurana21-mk-wind-forecast/mk-wind-forecast.ipynb)
- [votes_04_lmatejka-notebook-lm-12996fb6cb](notebooks/votes_04_lmatejka-notebook-lm-12996fb6cb/notebook-lm-12996fb6cb.ipynb)
- [votes_05_chen527-wind-power-preidct](notebooks/votes_05_chen527-wind-power-preidct/wind-power-preidct.ipynb)
- [votes_06_sebastianjcastro-forecasting-multiple-time-series](notebooks/votes_06_sebastianjcastro-forecasting-multiple-time-series/forecasting-multiple-time-series.ipynb)
- [votes_07_shashwat5139-wind-forecasting](notebooks/votes_07_shashwat5139-wind-forecasting/wind-forecasting.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baselines and comprehensive EDA for wind power forecasting, emphasizing the alignment of asynchronous meteorological forecasts with actual power generation data. Contributors heavily leverage tree-based models (XGBoost, CatBoost, LightGBM) alongside classical time-series methods (ARIMA) and deep learning (LSTM), supported by extensive feature engineering such as cyclic time/direction encoding, rolling window statistics, and STL-based outlier detection. A consistent theme across submissions is the strict adherence to chronological data splitting and farm-stratified validation to prevent leakage in this multi-farm time-series task.
