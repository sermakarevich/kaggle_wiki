# CMI - Detect Behavior with Sensor Data (2025)

**Modality:** time_series · **Task:** classification · **Metric:** other · **Domain:** health_wearables · **Prize:** $50,000 · **Teams:** 2,657

The competition required classifying gestures and behaviors from multi-modal wearable sensor data (IMU, thermal, ToF). Winning solutions utilized modality-specific deep learning architectures (CNNs, RNNs, Transformers) combined with rigorous data normalization and large-scale ensembling. The most critical technical insight was the necessity of physics-informed feature engineering, such as quaternion-based gravity removal, to stabilize model performance across diverse subjects and orientations.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [health_wearables](../../by_domain/health_wearables.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_17](solutions/rank_17/solution.md)

This competition focused on classifying gestures and behaviors from wearable sensor data (IMU, thermal, and time-of-flight) across multiple subjects. Winning approaches consistently relied on modality-specific deep learning architectures (CNNs, RNNs, Transformers) combined with rigorous handling of device orientation quirks, handedness normalization, and missing sensor data. Final success was driven by large-scale ensembling, constraint-aware post-processing, and dynamic model selection strategies that mitigated leaderboard variance and prevented data leakage.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sohier-cmi-2025-demo-submission](notebooks/votes_01_sohier-cmi-2025-demo-submission/cmi-2025-demo-submission.ipynb)
- [votes_02_hideyukizushi-cmi25-imu-thm-tof-tf-blendingmodel-lb-82](notebooks/votes_02_hideyukizushi-cmi25-imu-thm-tof-tf-blendingmodel-lb-82/cmi25-imu-thm-tof-tf-blendingmodel-lb-82.ipynb)
- [votes_03_sasaleaf-just-changed-the-ensemble-weights](notebooks/votes_03_sasaleaf-just-changed-the-ensemble-weights/just-changed-the-ensemble-weights.ipynb)
- [votes_04_nina2025-cmi-detect-behavior-with-sensor-data](notebooks/votes_04_nina2025-cmi-detect-behavior-with-sensor-data/cmi-detect-behavior-with-sensor-data.ipynb)
- [votes_05_tarundirector-sensor-pulse-viz-eda-for-bfrb-detection](notebooks/votes_05_tarundirector-sensor-pulse-viz-eda-for-bfrb-detection/sensor-pulse-viz-eda-for-bfrb-detection.ipynb)
- [votes_06_rktqwe-lb-0-77-linear-accel-tf-bilstm-gru-attention](notebooks/votes_06_rktqwe-lb-0-77-linear-accel-tf-bilstm-gru-attention/lb-0-77-linear-accel-tf-bilstm-gru-attention.ipynb)
- [votes_07_myso1987-cmi3-pyroch-baseline-model-add-aug-folds](notebooks/votes_07_myso1987-cmi3-pyroch-baseline-model-add-aug-folds/cmi3-pyroch-baseline-model-add-aug-folds.ipynb)
- [votes_08_wasupandceacar-lb-0-82-5fold-single-bert-model](notebooks/votes_08_wasupandceacar-lb-0-82-5fold-single-bert-model/lb-0-82-5fold-single-bert-model.ipynb)
- [votes_09_yusuketogashi-lb0-853-fork-of-cmi-ensemble-of-3-solutions-v3](notebooks/votes_09_yusuketogashi-lb0-853-fork-of-cmi-ensemble-of-3-solutions-v3/lb0-853-fork-of-cmi-ensemble-of-3-solutions-v3.ipynb)
- [votes_10_nina2025-cmi-ensemble-of-3-solutions](notebooks/votes_10_nina2025-cmi-ensemble-of-3-solutions/cmi-ensemble-of-3-solutions.ipynb)

The top-voted notebooks for this sensor-based gesture recognition competition span exploratory data analysis, baseline implementations, and complex training pipelines, heavily emphasizing physics-informed feature engineering and multi-modal sensor fusion. Contributors consistently leverage quaternion-based gravity removal, TOF region statistics, and hybrid architectures combining CNNs with RNNs or Transformers. The community's final push relies heavily on weighted and average ensembling across multiple cross-validation folds to maximize leaderboard robustness.
