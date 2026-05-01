# Recruit Restaurant Visitor Forecasting (2017)

**Modality:** tabular · **Task:** forecasting · **Metric:** rmsle · **Domain:** hospitality_forecasting · **Prize:** $25,000 · **Teams:** 2,148

This competition required forecasting restaurant visitor counts using tabular time-series data, with success depending on robust feature engineering and careful handling of temporal dependencies. Winning solutions utilized advanced tree-based models like LightGBM, heavily augmented by lagged features, rolling statistics, and external factors such as holidays and weather. The most critical technical insight is maintaining strict time-based validation to prevent temporal leakage and stabilize performance across the leaderboard.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [rmsle](../../by_metric/rmsle.md) · [hospitality_forecasting](../../by_domain/hospitality_forecasting.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_48](solutions/rank_48/solution.md)
- [rank_xx_49129](solutions/rank_xx_49129/solution.md)

This competition focused on restaurant visitor forecasting, requiring robust time-series modeling and careful handling of temporal leakage. Winning approaches consistently relied on extensive temporal feature engineering (lags, rolling windows, holiday/weather integration), strict time-based validation strategies, and diverse ensembling techniques to navigate the lottery-style leaderboard dynamics.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_05_nitinsurya-surprise-me-2-neural-networks-keras](notebooks/votes_05_nitinsurya-surprise-me-2-neural-networks-keras/surprise-me-2-neural-networks-keras.ipynb)
- [votes_06_yekenot-explore-ts-with-lstm](notebooks/votes_06_yekenot-explore-ts-with-lstm/explore-ts-with-lstm.ipynb)
- [votes_07_asindico-a-japanese-journey](notebooks/votes_07_asindico-a-japanese-journey/a-japanese-journey.ipynb)
- [votes_09_tejasrinivas-surprise-me-4-lb-0-479](notebooks/votes_09_tejasrinivas-surprise-me-4-lb-0-479/surprise-me-4-lb-0-479.ipynb)

The community's top notebooks for this restaurant visitor forecasting competition heavily emphasize systematic temporal and reservation-based feature engineering over complex model architectures. While tree-based regressors like LightGBM and XGBoost dominate the modeling landscape, several approaches integrate neural networks, AutoML pipelines, and statistical baselines. A consistent theme across submissions is the strategic blending of diverse model outputs and domain-informed weighted averages to stabilize leaderboard performance.
