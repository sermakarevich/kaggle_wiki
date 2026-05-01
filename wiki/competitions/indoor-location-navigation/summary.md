# Indoor Location & Navigation (2021)

**Modality:** multimodal · **Task:** regression · **Metric:** other · **Domain:** indoor_localization · **Prize:** $10,000 · **Teams:** 1,170

This competition required reconstructing precise indoor trajectories from noisy multimodal sensor data (WiFi, etc.) to minimize mean position error. Winning solutions decomposed the problem into absolute positioning and relative movement prediction, heavily utilizing discrete optimization and geometric post-processing like corridor snapping. The most critical insight was the necessity of robust validation and strategic ensembling across multiple candidate grids to achieve high leaderboard scores.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [indoor_localization](../../by_domain/indoor_localization.md) · [2021](../../by_year/2021.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_10](solutions/rank_10/solution.md)

This indoor location navigation competition required participants to reconstruct precise trajectories from noisy WiFi and sensor data. Winning approaches consistently decomposed the task into absolute positioning, relative movement prediction, and geometric post-processing, heavily relying on discrete optimization and corridor snapping to align predictions with floorplans. Success hinged on robust validation strategies that strictly mirrored test conditions, strategic ensembling across multiple candidate grids, and leveraging hardware acceleration to iterate rapidly on complex post-processing pipelines.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_iamleonie-intro-to-indoor-location-navigation](notebooks/votes_01_iamleonie-intro-to-indoor-location-navigation/intro-to-indoor-location-navigation.ipynb)
- [votes_02_andradaolteanu-indoor-navigation-complete-data-understanding](notebooks/votes_02_andradaolteanu-indoor-navigation-complete-data-understanding/indoor-navigation-complete-data-understanding.ipynb)
- [votes_03_kokitanisaka-lstm-by-keras-with-unified-wi-fi-feats](notebooks/votes_03_kokitanisaka-lstm-by-keras-with-unified-wi-fi-feats/lstm-by-keras-with-unified-wi-fi-feats.ipynb)
- [votes_04_devinanzelmo-wifi-features](notebooks/votes_04_devinanzelmo-wifi-features/wifi-features.ipynb)
- [votes_05_saitodevel01-indoor-post-processing-by-cost-minimization](notebooks/votes_05_saitodevel01-indoor-post-processing-by-cost-minimization/indoor-post-processing-by-cost-minimization.ipynb)
- [votes_06_robikscube-indoor-navigation-snap-to-grid-post-processing](notebooks/votes_06_robikscube-indoor-navigation-snap-to-grid-post-processing/indoor-navigation-snap-to-grid-post-processing.ipynb)
- [votes_07_ihelon-indoor-location-exploratory-data-analysis](notebooks/votes_07_ihelon-indoor-location-exploratory-data-analysis/indoor-location-exploratory-data-analysis.ipynb)
- [votes_08_devinanzelmo-wifi-features-lightgbm-starter](notebooks/votes_08_devinanzelmo-wifi-features-lightgbm-starter/wifi-features-lightgbm-starter.ipynb)
- [votes_09_oxzplvifi-indoor-gbm-postprocessing-xy-prediction](notebooks/votes_09_oxzplvifi-indoor-gbm-postprocessing-xy-prediction/indoor-gbm-postprocessing-xy-prediction.ipynb)
- [votes_10_tomooinubushi-postprocessing-based-on-leakage](notebooks/votes_10_tomooinubushi-postprocessing-based-on-leakage/postprocessing-based-on-leakage.ipynb)

The top-voted notebooks primarily focus on parsing custom smartphone sensor logs, visualizing spatial trajectories, and establishing robust baselines using tree-based (LightGBM, XGBoost) and sequential (LSTM) architectures. They emphasize critical feature engineering around WiFi signal strength and magnetic field alignment, alongside innovative post-processing strategies like grid snapping, optimization-based trajectory correction, and temporal leakage exploitation. Together, they provide a comprehensive pipeline from raw data ingestion to leaderboard-optimized submissions.
