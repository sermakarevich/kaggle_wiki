# LANL Earthquake Prediction (2019)

**Modality:** time_series · **Task:** forecasting · **Metric:** mae · **Domain:** earthquake_prediction · **Prize:** $50,000 · **Teams:** 4,516

This competition required forecasting the time-to-failure from raw acoustic earthquake signals, a task complicated by severe distribution shifts and leakage. Winning solutions prioritized robust feature engineering from time-series data and utilized conservative tree-based models combined with targeted signal processing. The most critical technical insight is that rigorous validation and distribution alignment strategies are paramount for bridging the gap between cross-validation scores and true performance.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [forecasting](../../by_task/forecasting.md) · [mae](../../by_metric/mae.md) · [earthquake_prediction](../../by_domain/earthquake_prediction.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_81](solutions/rank_81/solution.md)

This competition focused on predicting time-to-failure for acoustic earthquake signals, characterized by severe train/test distribution shifts, time-trend leakage, and a highly misleading public leaderboard. Winning approaches universally prioritized distribution alignment, drift-robust feature engineering, and rigorous validation strategies over raw model complexity. Successful submissions typically combined conservative tree-based models, targeted signal processing, and post-processing magnitude scaling to bridge the public-private gap.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gpreda-lanl-earthquake-eda-and-prediction](notebooks/votes_01_gpreda-lanl-earthquake-eda-and-prediction/lanl-earthquake-eda-and-prediction.ipynb)
- [votes_02_artgor-earthquakes-fe-more-features-and-samples](notebooks/votes_02_artgor-earthquakes-fe-more-features-and-samples/earthquakes-fe-more-features-and-samples.ipynb)
- [votes_03_allunia-shaking-earth](notebooks/votes_03_allunia-shaking-earth/shaking-earth.ipynb)
- [votes_04_inversion-basic-feature-benchmark](notebooks/votes_04_inversion-basic-feature-benchmark/basic-feature-benchmark.ipynb)
- [votes_05_artgor-seismic-data-eda-and-baseline](notebooks/votes_05_artgor-seismic-data-eda-and-baseline/seismic-data-eda-and-baseline.ipynb)
- [votes_07_scirpus-andrews-script-plus-a-genetic-program-model](notebooks/votes_07_scirpus-andrews-script-plus-a-genetic-program-model/andrews-script-plus-a-genetic-program-model.ipynb)
- [votes_08_artgor-feature-selection-model-interpretation-and-more](notebooks/votes_08_artgor-feature-selection-model-interpretation-and-more/feature-selection-model-interpretation-and-more.ipynb)
- [votes_09_vettejeep-masters-final-project-model-lb-1-392](notebooks/votes_09_vettejeep-masters-final-project-model-lb-1-392/masters-final-project-model-lb-1-392.ipynb)
- [votes_10_artgor-even-more-features](notebooks/votes_10_artgor-even-more-features/even-more-features.ipynb)

The top Kaggle notebooks for the LANL Earthquake Prediction competition primarily focus on extensive feature engineering from raw acoustic time-series data, establishing strong tree-based regression baselines, and exploring validation strategies to mitigate leakage. Contributors emphasize chunking continuous signals into fixed-length segments, extracting hundreds of statistical, spectral, and rolling-window features, and leveraging gradient boosting models like LightGBM and XGBoost. Several notebooks also investigate deep learning pipelines, symbolic regression, and model blending techniques to navigate the disconnect between cross-validation scores and public leaderboard performance.
