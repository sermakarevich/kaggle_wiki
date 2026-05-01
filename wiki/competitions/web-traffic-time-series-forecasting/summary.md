# Web Traffic Time Series Forecasting (2017)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** web_analytics · **Prize:** $25,000 · **Teams:** 1,095

The competition involved forecasting web page view counts using historical time-series data combined with categorical URL features. Winning approaches utilized hybrid modeling, integrating explicit seasonal adjustments and advanced deep learning architectures like seq2seq RNNs and Conv-BiLSTMs. Success was critically dependent on robust cross-validation, careful loss function design approximating SMAPE, and sophisticated ensembling techniques.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [web_analytics](../../by_domain/web_analytics.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_xx_39887](solutions/rank_xx_39887/solution.md)

This web traffic forecasting competition required predicting page view counts from historical time-series and URL-derived categorical data. Winning approaches predominantly combined explicit seasonal adjustments (median subtraction, lagged features) with hybrid modeling strategies, ranging from classical Kalman filters and kNN to deep learning architectures like seq2seq RNNs and Convolutional Bi-LSTMs. Success heavily relied on careful loss function design (SMAPE/MAE approximations), robust cross-validation to prevent public leaderboard overfitting, and sophisticated ensembling techniques that blended multiple models, checkpoints, and fallback baselines.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_muonneutrino-wikipedia-traffic-data-exploration](notebooks/votes_02_muonneutrino-wikipedia-traffic-data-exploration/wikipedia-traffic-data-exploration.ipynb)
- [votes_03_zoupet-predictive-analysis-with-different-approaches](notebooks/votes_03_zoupet-predictive-analysis-with-different-approaches/predictive-analysis-with-different-approaches.ipynb)
- [votes_04_ymlai87416-web-traffic-time-series-forecast-with-4-model](notebooks/votes_04_ymlai87416-web-traffic-time-series-forecast-with-4-model/web-traffic-time-series-forecast-with-4-model.ipynb)
- [votes_05_arjunsurendran-using-lstm-on-training-data](notebooks/votes_05_arjunsurendran-using-lstm-on-training-data/using-lstm-on-training-data.ipynb)
- [votes_06_cpmpml-smape-weirdness](notebooks/votes_06_cpmpml-smape-weirdness/smape-weirdness.ipynb)
- [votes_07_screech-ensemble-of-arima-and-lstm-model-for-wiki-pages](notebooks/votes_07_screech-ensemble-of-arima-and-lstm-model-for-wiki-pages/ensemble-of-arima-and-lstm-model-for-wiki-pages.ipynb)

The community's top-voted notebooks primarily focus on establishing robust statistical baselines and conducting comparative tutorials for time-series forecasting, with a strong emphasis on handling noisy, event-driven web traffic data. Contributors extensively explore simple aggregation techniques alongside classical models and deep learning architectures, while also providing critical mathematical insights into the competition's SMAPE metric and practical strategies for feature engineering and model selection.
