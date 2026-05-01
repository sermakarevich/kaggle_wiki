# G-Research Crypto Forecasting  (2021)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $125,000 · **Teams:** 1,946

This competition required forecasting volatile cryptocurrency prices using tabular data under strict resource constraints. Successful submissions prioritized robust time-series cross-validation and strategic feature engineering over complex models or exhaustive tuning. The most critical technical insight is rigorously mitigating data leakage and handling temporal dependencies to ensure valid out-of-sample predictions.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2021](../../by_year/2021.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_07](solutions/rank_07/solution.md)

This cryptocurrency forecasting competition required navigating dynamic target switching, strict inference/RAM constraints, and noisy market regimes. Winning approaches consistently prioritized robust time-series cross-validation, lightweight but strategic feature engineering, and model diversity over exhaustive hyperparameter tuning or complex architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cstein06-tutorial-to-the-g-research-crypto-competition](notebooks/votes_01_cstein06-tutorial-to-the-g-research-crypto-competition/tutorial-to-the-g-research-crypto-competition.ipynb)
- [votes_02_julian3833-g-research-starter-lgbm-pipeline](notebooks/votes_02_julian3833-g-research-starter-lgbm-pipeline/g-research-starter-lgbm-pipeline.ipynb)
- [votes_03_julian3833-g-research-using-the-overlap-fully-lb-0-99](notebooks/votes_03_julian3833-g-research-using-the-overlap-fully-lb-0-99/g-research-using-the-overlap-fully-lb-0-99.ipynb)
- [votes_04_sohier-detailed-api-introduction](notebooks/votes_04_sohier-detailed-api-introduction/detailed-api-introduction.ipynb)
- [votes_05_iamleonie-time-series-interpreting-acf-and-pacf](notebooks/votes_05_iamleonie-time-series-interpreting-acf-and-pacf/time-series-interpreting-acf-and-pacf.ipynb)
- [votes_06_odins0n-exploring-time-series-plots-beginners-guide](notebooks/votes_06_odins0n-exploring-time-series-plots-beginners-guide/exploring-time-series-plots-beginners-guide.ipynb)
- [votes_07_sugghi-training-3rd-place-solution](notebooks/votes_07_sugghi-training-3rd-place-solution/training-3rd-place-solution.ipynb)
- [votes_08_neomatrix369-everything-you-can-do-with-a-time-series-stocks](notebooks/votes_08_neomatrix369-everything-you-can-do-with-a-time-series-stocks/everything-you-can-do-with-a-time-series-stocks.ipynb)
- [votes_09_metathesis-torch-lstm-baseline-training-updated](notebooks/votes_09_metathesis-torch-lstm-baseline-training-updated/torch-lstm-baseline-training-updated.ipynb)
- [votes_10_odins0n-g-research-plots-eda](notebooks/votes_10_odins0n-g-research-plots-eda/g-research-plots-eda.ipynb)

The community's top-voted notebooks for the G-Research Crypto Forecasting competition heavily emphasize educational tutorials on time-series fundamentals, alongside practical baselines using linear regression, LightGBM, and LSTM architectures. Contributors focus on critical data leakage mitigation, timestamp gap handling, and feature engineering techniques like log returns, candlestick shadows, and cross-asset relative metrics. Several notebooks also demonstrate classical statistical modeling (ARIMA, VAR, SARIMA) and interactive EDA workflows to diagnose stationarity and market dynamics before modeling.
