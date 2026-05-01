# VSB Power Line Fault Detection (2018)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** power_grid · **Prize:** $25,000 · **Teams:** 1,445

This competition required classifying power line signal traces to detect faults, utilizing tabular data derived from time-series signals. Winning strategies prioritized robust signal preprocessing, advanced feature engineering (e.g., DWT, peak statistics), and simple gradient-boosted models like LightGBM. The most critical insight is that meticulous domain-specific feature extraction and careful data handling significantly outperform complex deep learning architectures in this domain.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [power_grid](../../by_domain/power_grid.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_44](solutions/rank_44/solution.md)
- [rank_xx_80166](solutions/rank_xx_80166/solution.md)

This competition focused on classifying power line signal traces, where winning approaches heavily emphasized robust signal preprocessing and feature engineering over complex deep learning architectures. Top performers consistently leveraged hand-crafted peak statistics, advanced denoising techniques like DWT and high-pass filtering, and strategic aggregation methods to mitigate severe train/test distribution shifts and label noise. Ultimately, simple tree-based models like LightGBM, when paired with meticulous data exploration and repeated cross-validation, proved highly competitive against ensembles of RNNs and CNNs.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_braquino-5-fold-lstm-attention-fully-commented-0-694](notebooks/votes_01_braquino-5-fold-lstm-attention-fully-commented-0-694/5-fold-lstm-attention-fully-commented-0-694.ipynb)
- [votes_02_afajohn-cnn-lstm-for-signal-classification-lb-0-513](notebooks/votes_02_afajohn-cnn-lstm-for-signal-classification-lb-0-513/cnn-lstm-for-signal-classification-lb-0-513.ipynb)
- [votes_03_tarunpaparaju-vsb-competition-attention-bilstm-with-features](notebooks/votes_03_tarunpaparaju-vsb-competition-attention-bilstm-with-features/vsb-competition-attention-bilstm-with-features.ipynb)
- [votes_04_sohier-reading-the-data-with-python](notebooks/votes_04_sohier-reading-the-data-with-python/reading-the-data-with-python.ipynb)
- [votes_05_mark4h-vsb-1st-place-solution](notebooks/votes_05_mark4h-vsb-1st-place-solution/vsb-1st-place-solution.ipynb)
- [votes_06_jackvial-dwt-signal-denoising](notebooks/votes_06_jackvial-dwt-signal-denoising/dwt-signal-denoising.ipynb)
- [votes_07_theoviel-fast-fourier-transform-denoising](notebooks/votes_07_theoviel-fast-fourier-transform-denoising/fast-fourier-transform-denoising.ipynb)
- [votes_08_miklgr500-flatiron](notebooks/votes_08_miklgr500-flatiron/flatiron.ipynb)
- [votes_09_suicaokhoailang-5-fold-lstm-with-threshold-tuning-0-618-lb](notebooks/votes_09_suicaokhoailang-5-fold-lstm-with-threshold-tuning-0-618-lb/5-fold-lstm-with-threshold-tuning-0-618-lb.ipynb)
- [votes_10_braquino-vsb-power-lstm-attention](notebooks/votes_10_braquino-vsb-power-lstm-attention/vsb-power-lstm-attention.ipynb)

The community's top notebooks focus on building robust baselines for high-frequency power line fault detection, heavily emphasizing memory-efficient data loading and chunking strategies for massive time-series signals. They combine domain-specific signal processing techniques (FFT filtering, wavelet denoising, peak detection) with statistical feature engineering to compress raw data. Architecturally, the solutions range from recurrent models (BiLSTM/BiGRU with custom attention) and CNN-LSTM hybrids to gradient-boosted trees (LightGBM), all relying on careful threshold optimization and cross-validation to maximize the Matthews Correlation Coefficient.
