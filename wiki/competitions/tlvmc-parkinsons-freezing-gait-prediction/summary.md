# Parkinson's Freezing of Gait Prediction (2023)

**Modality:** time_series · **Task:** classification · **Metric:** other · **Domain:** medical_health · **Prize:** $100,000 · **Teams:** 1,379

This competition required predicting Parkinson's Freezing Gait episodes using noisy, multi-source accelerometer and physiological time-series data. Winning solutions utilized hybrid temporal architectures, such as Transformers and UNets, combined with rigorous windowing techniques. The most critical technical insight is the necessity of implementing subject-aware cross-validation to prevent data leakage inherent in medical time-series datasets.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_health](../../by_domain/medical_health.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_20](solutions/rank_20/solution.md)
- [rank_21](solutions/rank_21/solution.md)

This competition focused on predicting Parkinson's Freezing Gait episodes from noisy, multi-source accelerometer and physiological wave data. Winning approaches predominantly leveraged hybrid temporal architectures—such as Transformers, GRUs, and UNets—combined with rigorous temporal windowing, dataset alignment, and robust cross-validation strategies to handle subject-level leakage and class imbalance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_nickcgray-gait-prediction](notebooks/votes_01_nickcgray-gait-prediction/gait-prediction.ipynb)
- [votes_02_xzj19013742-simple-eda-on-time-for-targets](notebooks/votes_02_xzj19013742-simple-eda-on-time-for-targets/simple-eda-on-time-for-targets.ipynb)
- [votes_03_mayukh18-pytorch-fog-end-to-end-baseline-lb-0-254](notebooks/votes_03_mayukh18-pytorch-fog-end-to-end-baseline-lb-0-254/pytorch-fog-end-to-end-baseline-lb-0-254.ipynb)
- [votes_04_qiteng-dnn-parkinson-s-freezing-of-gait-prediction](notebooks/votes_04_qiteng-dnn-parkinson-s-freezing-of-gait-prediction/dnn-parkinson-s-freezing-of-gait-prediction.ipynb)
- [votes_05_leonidkulyk-eda-pfogp-interactive-visualisations](notebooks/votes_05_leonidkulyk-eda-pfogp-interactive-visualisations/eda-pfogp-interactive-visualisations.ipynb)
- [votes_06_kimtaehun-simple-lgbm-multi-class-classification-baseline](notebooks/votes_06_kimtaehun-simple-lgbm-multi-class-classification-baseline/simple-lgbm-multi-class-classification-baseline.ipynb)
- [votes_07_jeroenvdd-time-series-tsflex](notebooks/votes_07_jeroenvdd-time-series-tsflex/time-series-tsflex.ipynb)
- [votes_08_bernardbr-lgbm-with-hyperparams-and-tsflex-lb-0-28](notebooks/votes_08_bernardbr-lgbm-with-hyperparams-and-tsflex-lb-0-28/lgbm-with-hyperparams-and-tsflex-lb-0-28.ipynb)
- [votes_09_coderrkj-parkinson-fog-pred-conv1d-separate-tf-model](notebooks/votes_09_coderrkj-parkinson-fog-pred-conv1d-separate-tf-model/parkinson-fog-pred-conv1d-separate-tf-model.ipynb)
- [votes_10_andradaolteanu-freezingofgate-xgboost-multiclass-with-rapids](notebooks/votes_10_andradaolteanu-freezingofgate-xgboost-multiclass-with-rapids/freezingofgate-xgboost-multiclass-with-rapids.ipynb)

The community's top-voted notebooks primarily establish reproducible baselines using tabular models like LightGBM and XGBoost, alongside deep learning architectures such as PyTorch MLPs and TensorFlow Conv1D networks. Contributors heavily emphasize subject-aware cross-validation strategies to prevent data leakage in medical time-series data, while leveraging libraries like tsflex and seglearn for efficient windowed feature extraction. Additionally, several notebooks provide foundational EDA and memory optimization techniques to handle highly imbalanced, multi-source accelerometer datasets.
