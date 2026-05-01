# Tourism Forecasting Part Two (2010)

**Modality:** time_series · **Task:** forecasting · **Metric:** other · **Domain:** tourism · **Prize:** $500 · **Teams:** 42

This competition required forecasting complex tourism metrics using time series methods. Successful approaches involved comparing advanced machine learning models like XGBoost with specialized statistical frameworks such as Prophet, all validated through rolling cross-validation. The most critical technical insight is the necessity of systematic lag feature engineering to effectively capture temporal dependencies within the time series data.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [tourism](../../by_domain/tourism.md) · [2010](../../by_year/2010.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ekosetiawan93-tourism-forecasting-time-series-study-case](notebooks/votes_01_ekosetiawan93-tourism-forecasting-time-series-study-case/tourism-forecasting-time-series-study-case.ipynb)

The provided analysis highlights a tutorial-focused approach to time series forecasting, emphasizing exploratory data analysis to confirm seasonal patterns and systematic lag feature engineering. It demonstrates adapting both tree-based models (XGBoost) and statistical frameworks (Prophet) for tabular time series tasks, validated through rolling cross-validation and RMSE evaluation.
