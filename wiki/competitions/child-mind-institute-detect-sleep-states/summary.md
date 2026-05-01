# Child Mind Institute - Detect Sleep States (2023)

**Modality:** time_series · **Task:** classification · **Metric:** other · **Domain:** health · **Prize:** $50,000 · **Teams:** 1,877

This competition required classifying sleep onset and wakeup events from long, noisy accelerometer time-series data. Winning solutions combined deep learning architectures (CNNs, Transformers) with gradient boosting models in multi-stage pipelines. Success critically depended on robust temporal feature engineering and sophisticated post-processing techniques, such as Weighted Box Fusion, to accurately align continuous predictions with the tolerance-based event detection metric.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [health](../../by_domain/health.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This sleep state detection competition required participants to process long, noisy accelerometer time-series data to predict sleep onset and wakeup events. Winning approaches predominantly combined deep learning architectures (CNNs, GRUs, Transformers, U-Nets) with gradient boosting models (LightGBM, CatBoost, XGBoost) in multi-stage pipelines. Success hinged on innovative sequence handling techniques (patching, chunking, sliding windows), robust temporal feature engineering, and sophisticated post-processing routines like Weighted Box Fusion and iterative score maximization to align predictions with the competition's tolerance-based metric.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_tubotubo-cmi-submit](notebooks/votes_01_tubotubo-cmi-submit/cmi-submit.ipynb)
- [votes_02_carlmcbrideellis-zzzs-random-forest-model-starter](notebooks/votes_02_carlmcbrideellis-zzzs-random-forest-model-starter/zzzs-random-forest-model-starter.ipynb)
- [votes_03_lccburk-feature-engineering-and-random-forest-prediction](notebooks/votes_03_lccburk-feature-engineering-and-random-forest-prediction/feature-engineering-and-random-forest-prediction.ipynb)
- [votes_04_werus23-sleep-critical-point-infer](notebooks/votes_04_werus23-sleep-critical-point-infer/sleep-critical-point-infer.ipynb)
- [votes_05_itsuki9180-detect-sleep-states-inference](notebooks/votes_05_itsuki9180-detect-sleep-states-inference/detect-sleep-states-inference.ipynb)
- [votes_06_zhukovoleksiy-detect-sleep-states-baseline-solution](notebooks/votes_06_zhukovoleksiy-detect-sleep-states-baseline-solution/detect-sleep-states-baseline-solution.ipynb)
- [votes_07_werus23-sleep-critical-point-train](notebooks/votes_07_werus23-sleep-critical-point-train/sleep-critical-point-train.ipynb)
- [votes_08_carlmcbrideellis-zzzs-make-small-starter-datasets-target](notebooks/votes_08_carlmcbrideellis-zzzs-make-small-starter-datasets-target/zzzs-make-small-starter-datasets-target.ipynb)
- [votes_09_itsuki9180-cmi-dss-debertav3-baseline-inference](notebooks/votes_09_itsuki9180-cmi-dss-debertav3-baseline-inference/cmi-dss-debertav3-baseline-inference.ipynb)
- [votes_10_werus23-sleep-critical-point-prepare-data](notebooks/votes_10_werus23-sleep-critical-point-prepare-data/sleep-critical-point-prepare-data.ipynb)

The community's top-voted notebooks focus on sleep state detection from wearable accelerometer data, spanning lightweight baselines (Random Forest, LightGBM) to deep learning architectures (ResNet-34, MultiResidualBiGRU, DeBERTaV3, Dilated CNN). Key themes include temporal feature engineering (rolling statistics, lags, total variation), memory-efficient chunking and downsampling for long sequences, and robust post-processing techniques (peak detection, smoothing, thresholding) to convert continuous probabilities into discrete sleep events. Practical utility pipelines for data alignment, aggressive dtype downcasting, and configuration management are also heavily emphasized.
