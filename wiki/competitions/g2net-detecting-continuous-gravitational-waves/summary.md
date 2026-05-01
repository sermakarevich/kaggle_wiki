# G2Net Detecting Continuous Gravitational Waves (2022)

**Modality:** time_series · **Task:** classification · **Metric:** auc · **Domain:** astronomy · **Prize:** $25,000 · **Teams:** 936

The G2Net competition required classifying continuous gravitational waves from time series data using an ROC AUC metric. Successful approaches combined physics-informed algorithmic optimization with deep learning ensembles, necessitating robust pipelines for handling complex detector files. The critical technical insight was bridging the distribution gap between simulated training data and real test noise through dynamic online noise generation and precise physical constraint normalization.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [astronomy](../../by_domain/astronomy.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This gravitational wave detection competition showcased a wide spectrum of winning strategies, ranging from physics-driven algorithmic optimization to complex deep learning ensembles. Top solutions consistently prioritized bridging the distribution gap between simulated training data and real test noise through dynamic online noise generation, extensive synthetic data creation, and targeted post-processing denoising. Ultimately, success hinged on precise noise normalization, leveraging domain-specific physical constraints, and carefully tuning ensemble strategies directly on the leaderboard rather than relying solely on traditional cross-validation.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vslaykovsky-g2net-pytorch-generated-realistic-noise](notebooks/votes_01_vslaykovsky-g2net-pytorch-generated-realistic-noise/g2net-pytorch-generated-realistic-noise.ipynb)
- [votes_02_junkoda-basic-spectrogram-image-classification](notebooks/votes_02_junkoda-basic-spectrogram-image-classification/basic-spectrogram-image-classification.ipynb)
- [votes_03_laeyoung-g2net-large-kernel-inference](notebooks/votes_03_laeyoung-g2net-large-kernel-inference/g2net-large-kernel-inference.ipynb)
- [votes_04_edwardcrookenden-g2net-getting-started-eda](notebooks/votes_04_edwardcrookenden-g2net-getting-started-eda/g2net-getting-started-eda.ipynb)
- [votes_05_tanreinama-eliminate-noise-using-signal-similarity](notebooks/votes_05_tanreinama-eliminate-noise-using-signal-similarity/eliminate-noise-using-signal-similarity.ipynb)
- [votes_06_myso1987-g2net-basic-audio-data-augmentation](notebooks/votes_06_myso1987-g2net-basic-audio-data-augmentation/g2net-basic-audio-data-augmentation.ipynb)
- [votes_07_batprem-inception-v4-score-boost](notebooks/votes_07_batprem-inception-v4-score-boost/inception-v4-score-boost.ipynb)
- [votes_08_leolu1998-g2net-basic-audio-data-augmentation-inference](notebooks/votes_08_leolu1998-g2net-basic-audio-data-augmentation-inference/g2net-basic-audio-data-augmentation-inference.ipynb)
- [votes_09_ahmedelfazouan-g2net-lgbm](notebooks/votes_09_ahmedelfazouan-g2net-lgbm/g2net-lgbm.ipynb)
- [votes_10_werus23-g2net-pytorch-with-generated-data](notebooks/votes_10_werus23-g2net-pytorch-with-generated-data/g2net-pytorch-with-generated-data.ipynb)

The top-voted notebooks for the G2NET competition primarily focus on establishing robust baselines, conducting exploratory data analysis, and developing training pipelines that bridge the train-test distribution gap through synthetic data generation and realistic noise simulation. Contributors consistently demonstrate how to parse hierarchical HDF5 detector files into normalized 2-channel spectrogram images and adapt pre-trained CNN architectures like EfficientNet and InceptionV4 for binary classification. The community also emphasizes practical techniques such as 5-fold cross-validation, custom audio/image augmentations, and strategic model blending to stabilize predictions and boost leaderboard scores.
