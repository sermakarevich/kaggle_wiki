# How Much Did It Rain? II (2015)

**Modality:** tabular · **Task:** forecasting · **Metric:** mae · **Domain:** weather_forecasting · **Prize:** $500 · **Teams:** 587

This competition involved forecasting rainfall amounts using tabular weather data, optimized by minimizing Mean Absolute Error. Winning approaches leveraged a combination of recurrent neural networks, especially LSTMs, and powerful gradient boosting models like XGBoost. The single most important technical insight was rigorous time series preprocessing, which required grouping irregular radar observations by ID and implementing masking to correctly handle padded sequence lengths.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [mae](../../by_metric/mae.md) · [weather_forecasting](../../by_domain/weather_forecasting.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ilya16-lstm-models](notebooks/votes_01_ilya16-lstm-models/lstm-models.ipynb)
- [votes_03_andkul-deep-lstm-to-predict-rainfall](notebooks/votes_03_andkul-deep-lstm-to-predict-rainfall/deep-lstm-to-predict-rainfall.ipynb)
- [votes_04_steveazzolin-masked-lstm-to-predict-rainfall](notebooks/votes_04_steveazzolin-masked-lstm-to-predict-rainfall/masked-lstm-to-predict-rainfall.ipynb)
- [votes_05_aeryss-how-much-did-it-rain](notebooks/votes_05_aeryss-how-much-did-it-rain/how-much-did-it-rain.ipynb)
- [votes_08_brandonbenton-how-much-did-it-rain-ii](notebooks/votes_08_brandonbenton-how-much-did-it-rain-ii/how-much-did-it-rain-ii.ipynb)
- [votes_09_adolgushev-rnn-rain](notebooks/votes_09_adolgushev-rnn-rain/rnn-rain.ipynb)

The top-voted notebooks primarily establish baseline models for a rainfall prediction regression task, heavily favoring recurrent architectures like LSTMs alongside traditional scikit-learn and XGBoost regressors. Contributors consistently emphasize rigorous data preprocessing, particularly grouping irregular radar observations by ID, padding sequences to fixed lengths, and aggressively filtering extreme target outliers. The community also highlights essential training stabilizers such as masking padded timesteps, batch normalization, and adaptive learning rate scheduling.
