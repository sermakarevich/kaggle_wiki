# G2Net Gravitational Wave Detection (2021)

**Modality:** time_series · **Task:** classification · **Metric:** auc · **Domain:** astronomy · **Prize:** $15,000 · **Teams:** 1,219

The G2Net competition required classifying faint gravitational wave signals embedded within detector noise using time-series data. Winning solutions utilized hybrid pipelines combining custom digital signal processing, such as whitening and PSD analysis, with deep learning models like 1D CNNs and transformers. The most critical technical insight involves transforming the raw 1D time-series data into 2D frequency-domain representations, typically via Constant Q-Transforms, to effectively leverage CNN architectures.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [astronomy](../../by_domain/astronomy.md) · [2021](../../by_year/2021.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_18](solutions/rank_18/solution.md)

The G2Net Gravitational Wave Detection competition challenged participants to classify faint, synthetic gravitational wave signals buried in detector noise. Winning approaches predominantly leveraged hybrid pipelines that combined custom digital signal processing (like PSD analysis, whitening, and CQT/CWT transforms) with deep learning architectures ranging from 1D Conv1Ds to 2D CNNs and transformers. Success hinged on rigorous synthetic data generation, innovative augmentation strategies, and careful cross-validation techniques that aligned public scores with the private leaderboard.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ihelon-g2net-eda-and-modeling](notebooks/votes_01_ihelon-g2net-eda-and-modeling/g2net-eda-and-modeling.ipynb)
- [votes_02_yasufuminakama-g2net-efficientnet-b7-baseline-training](notebooks/votes_02_yasufuminakama-g2net-efficientnet-b7-baseline-training/g2net-efficientnet-b7-baseline-training.ipynb)
- [votes_03_somayyehgholami-1-g2net-smart-ensembling](notebooks/votes_03_somayyehgholami-1-g2net-smart-ensembling/1-g2net-smart-ensembling.ipynb)
- [votes_04_hidehisaarai1213-g2net-tf-on-the-fly-cqt-tpu-training](notebooks/votes_04_hidehisaarai1213-g2net-tf-on-the-fly-cqt-tpu-training/g2net-tf-on-the-fly-cqt-tpu-training.ipynb)
- [votes_05_ragnar123-g2net-effb7-100-seed-21](notebooks/votes_05_ragnar123-g2net-effb7-100-seed-21/g2net-effb7-100-seed-21.ipynb)
- [votes_06_yasufuminakama-g2net-efficientnet-b7-baseline-inference](notebooks/votes_06_yasufuminakama-g2net-efficientnet-b7-baseline-inference/g2net-efficientnet-b7-baseline-inference.ipynb)
- [votes_07_scaomath-g2net-1d-cnn-gem-pool-pytorch-train-inference](notebooks/votes_07_scaomath-g2net-1d-cnn-gem-pool-pytorch-train-inference/g2net-1d-cnn-gem-pool-pytorch-train-inference.ipynb)
- [votes_08_hidehisaarai1213-g2net-tf-on-the-fly-cqt-tpu-inference](notebooks/votes_08_hidehisaarai1213-g2net-tf-on-the-fly-cqt-tpu-inference/g2net-tf-on-the-fly-cqt-tpu-inference.ipynb)
- [votes_10_firefliesqn-g2net-gpu-newbie](notebooks/votes_10_firefliesqn-g2net-gpu-newbie/g2net-gpu-newbie.ipynb)

The top-voted notebooks for the G2Net competition primarily focus on converting raw 1D gravitational wave time-series data into 2D frequency-domain representations (spectrograms) using Constant Q-Transforms, followed by training CNN-based architectures like EfficientNet-B7 or custom 1D CNNs for binary classification. The community heavily leverages both PyTorch and TensorFlow ecosystems, with a strong emphasis on efficient data pipelines (TFRecords, on-the-fly CQT), class imbalance mitigation, and multi-fold prediction averaging. Several notebooks also explore advanced techniques such as GeM pooling, dynamic label shifting, and group-aware ensemble blending to push public leaderboard performance.
