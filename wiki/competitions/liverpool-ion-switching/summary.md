# University of Liverpool - Ion Switching (2020)

**Modality:** time_series · **Task:** classification · **Metric:** f1 · **Domain:** biology · **Prize:** $25,000 · **Teams:** 2,618

This signal classification competition required modeling time-series biological data from ion switching signals. Winning solutions utilized a mix of lightweight tree models, custom Hidden Markov Models, and WaveNet architectures, emphasizing robust preprocessing and noise removal. The most critical technical insight is that success hinges on innovative signal cleaning, drift correction, and proper temporal cross-validation (GroupKFold), rather than complex model tuning.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [biology](../../by_domain/biology.md) · [2020](../../by_year/2020.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This signal classification competition required rigorous preprocessing to handle frequency drift, AC hum, and signal shifts before modeling. Winning approaches predominantly favored lightweight tree models, custom Hidden Markov Models, and WaveNet-based architectures, with success heavily dependent on innovative noise removal, target encoding, and post-processing calibration rather than complex hyperparameter tuning.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_cdeotte-one-feature-model-0-930](notebooks/votes_02_cdeotte-one-feature-model-0-930/one-feature-model-0-930.ipynb)
- [votes_03_siavrez-wavenet-keras](notebooks/votes_03_siavrez-wavenet-keras/wavenet-keras.ipynb)
- [votes_04_tarunpaparaju-ion-switching-competition-signal-eda](notebooks/votes_04_tarunpaparaju-ion-switching-competition-signal-eda/ion-switching-competition-signal-eda.ipynb)
- [votes_05_cdeotte-rapids-knn-30-seconds-0-938](notebooks/votes_05_cdeotte-rapids-knn-30-seconds-0-938/rapids-knn-30-seconds-0-938.ipynb)
- [votes_06_kmat2019-u-net-1d-cnn-with-keras](notebooks/votes_06_kmat2019-u-net-1d-cnn-with-keras/u-net-1d-cnn-with-keras.ipynb)
- [votes_07_friedchips-clean-removal-of-data-drift](notebooks/votes_07_friedchips-clean-removal-of-data-drift/clean-removal-of-data-drift.ipynb)
- [votes_09_mobassir-understanding-ion-switching-with-modeling](notebooks/votes_09_mobassir-understanding-ion-switching-with-modeling/understanding-ion-switching-with-modeling.ipynb)
- [votes_10_vbmokin-ion-switching-advfe-lgb-wavenet-confmatrix](notebooks/votes_10_vbmokin-ion-switching-advfe-lgb-wavenet-confmatrix/ion-switching-advfe-lgb-wavenet-confmatrix.ipynb)

The top-voted notebooks for the Liverpool Ion Switching competition span a wide spectrum of approaches, ranging from comprehensive exploratory data analysis and manual drift correction techniques to highly optimized baselines and complex deep learning architectures. Contributors heavily emphasize temporal sequence modeling using 1D CNNs (WaveNet/U-Net), RNNs (GRU), and tree-based models (LightGBM/XGBoost), consistently leveraging GroupKFold cross-validation to prevent temporal leakage. Key strategies include engineering lag/lead and rolling window features, integrating external model probabilities, and applying ensemble blending or test-time augmentation to maximize macro F1 scores.
