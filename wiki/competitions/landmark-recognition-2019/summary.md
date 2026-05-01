# Google Landmark Recognition 2019 (2019)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** computer_vision · **Prize:** $25,000 · **Teams:** 281

This competition required participants to perform landmark recognition and retrieval across massive, highly imbalanced image datasets. Winning solutions largely bypassed direct classification, instead implementing metric learning and feature retrieval pipelines to identify landmarks within noisy test sets. The most critical technical insight was the necessity of robust post-processing and careful management of distribution shift to accurately filter non-landmark distractors.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [computer_vision](../../by_domain/computer_vision.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_20](solutions/rank_20/solution.md)
- [rank_31](solutions/rank_31/solution.md)
- [rank_xx_94523](solutions/rank_xx_94523/solution.md)

This landmark recognition and retrieval competition required participants to navigate massive class counts, highly imbalanced data, and significant test-set noise. Winning approaches largely abandoned direct classification in favor of metric learning, feature retrieval pipelines, and rigorous post-processing to filter non-landmark distractors. Success hinged on balancing model capacity, leveraging efficient nearest-neighbor search, and carefully managing the distribution shift between public and private leaderboards.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_03_rsmits-keras-landmark-or-non-landmark-identification](notebooks/votes_03_rsmits-keras-landmark-or-non-landmark-identification/keras-landmark-or-non-landmark-identification.ipynb)
- [votes_04_mayukh18-dataset-exploration-and-simple-on-the-fly-training](notebooks/votes_04_mayukh18-dataset-exploration-and-simple-on-the-fly-training/dataset-exploration-and-simple-on-the-fly-training.ipynb)
- [votes_05_pcjimmmy-download-500-tar-training-dataset](notebooks/votes_05_pcjimmmy-download-500-tar-training-dataset/download-500-tar-training-dataset.ipynb)
- [votes_06_huangxiaoquan-google-landmarks-v2-exploratory-data-analysis-eda](notebooks/votes_06_huangxiaoquan-google-landmarks-v2-exploratory-data-analysis-eda/google-landmarks-v2-exploratory-data-analysis-eda.ipynb)
- [votes_07_paulorzp-train-set-landmark-exploratory-analysis](notebooks/votes_07_paulorzp-train-set-landmark-exploratory-analysis/train-set-landmark-exploratory-analysis.ipynb)
- [votes_08_sermakarevich-download-resize-clean-12-hours-44gb](notebooks/votes_08_sermakarevich-download-resize-clean-12-hours-44gb/download-resize-clean-12-hours-44gb.ipynb)

Top notebooks focus on establishing vision baselines using pre-trained models like ResNet-50 and VGG16, alongside extensive utility scripts for downloading, verifying, and preprocessing large-scale image datasets. The community emphasizes handling severe class imbalance through rare-class filtering and leveraging external metadata or indoor/outdoor classification to improve landmark recognition performance.
