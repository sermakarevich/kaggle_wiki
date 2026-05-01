# The Winton Stock Market Challenge (2015)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $50,000 · **Teams:** 829

This challenge required forecasting financial time series using tabular data, with performance measured by Weighted Mean Absolute Error. Winning approaches combined classical time series models like ARIMA and VARMAX with robust tree-based methods such as XGBoost. The most critical technical insight is the necessity of rigorous leakage prevention and the surprising effectiveness of simple statistical baselines, which must be established early in the modeling process.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_39](solutions/rank_39/solution.md)

This competition appears to be a tabular data challenge where simple statistical aggregations can serve as surprisingly effective baselines. The provided solution demonstrates that a trivial column-wise median approach can achieve a respectable leaderboard rank without any model training, highlighting the value of strong baseline comparisons in early-stage exploration.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_neomatrix369-everything-you-can-do-with-a-time-series-stocks](notebooks/votes_01_neomatrix369-everything-you-can-do-with-a-time-series-stocks/everything-you-can-do-with-a-time-series-stocks.ipynb)
- [votes_02_neomatrix369-everything-you-can-do-with-a-time-series-cryptos](notebooks/votes_02_neomatrix369-everything-you-can-do-with-a-time-series-cryptos/everything-you-can-do-with-a-time-series-cryptos.ipynb)
- [votes_03_zonghao-predicting-stock-returns-by-xgboost](notebooks/votes_03_zonghao-predicting-stock-returns-by-xgboost/predicting-stock-returns-by-xgboost.ipynb)
- [votes_04_neomatrix369-everything-you-can-do-with-a-time-series-metals](notebooks/votes_04_neomatrix369-everything-you-can-do-with-a-time-series-metals/everything-you-can-do-with-a-time-series-metals.ipynb)
- [votes_05_prompath-eda-and-initial-modeling-for-stock-returns](notebooks/votes_05_prompath-eda-and-initial-modeling-for-stock-returns/eda-and-initial-modeling-for-stock-returns.ipynb)
- [votes_07_rlagrois-testing-macropca-predictive-power-winton](notebooks/votes_07_rlagrois-testing-macropca-predictive-power-winton/testing-macropca-predictive-power-winton.ipynb)
- [votes_08_dohuuthieu-everything-you-can-do-with-a-time-series-c-20e972](notebooks/votes_08_dohuuthieu-everything-you-can-do-with-a-time-series-c-20e972/everything-you-can-do-with-a-time-series-c-20e972.ipynb)
- [votes_09_yantaoxi-everything-you-can-do-with-a-time-series-stocks](notebooks/votes_09_yantaoxi-everything-you-can-do-with-a-time-series-stocks/everything-you-can-do-with-a-time-series-stocks.ipynb)

The top-voted notebooks collectively focus on time series analysis for financial and cryptocurrency markets, emphasizing classical statistical forecasting (ARIMA, SARIMAX, VARMAX) alongside tree-based baselines (XGBoost, Random Forest). They prioritize robust data preprocessing, stationarity testing, and leakage prevention, while highlighting practical pitfalls like numerical instability in multivariate models and the limited predictive power of raw PCA transformations.
