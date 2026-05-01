# Planet: Understanding the Amazon from Space (2017)

**Modality:** image · **Task:** classification · **Metric:** f1 · **Domain:** forestry · **Prize:** $60,000 · **Teams:** 936

The competition required multi-label classification of satellite imagery to understand Amazonian ecosystems. Winning solutions utilized large, diverse ensembles of CNN architectures combined with extensive data augmentation and advanced post-processing techniques like stacking. The most critical insight was that prioritizing robustness to label noise and leaderboard instability proved more valuable than chasing marginal public score gains.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [forestry](../../by_domain/forestry.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_xx_32475](solutions/rank_xx_32475/solution.md)
- [rank_xx_33559](solutions/rank_xx_33559/solution.md)
- [rank_xx_36732](solutions/rank_xx_36732/solution.md)
- [rank_xx_36809](solutions/rank_xx_36809/solution.md)

The Planet: Understanding the Amazon from Space competition focused on multi-label classification of satellite imagery, where winning approaches heavily prioritized robustness to label noise and leaderboard instability over chasing marginal public score gains. Top solutions consistently leveraged large, diverse ensembles of CNN architectures combined with extensive data augmentation, particularly Test Time Augmentation (TTA). Final predictions were typically refined through sophisticated post-processing techniques like per-label threshold optimization, pseudo-labeling, and stacking via XGBoost or neural network blenders.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_anokas-data-exploration-analysis](notebooks/votes_01_anokas-data-exploration-analysis/data-exploration-analysis.ipynb)
- [votes_02_hortonhearsafoo-fast-ai-v3-lesson-3-planet](notebooks/votes_02_hortonhearsafoo-fast-ai-v3-lesson-3-planet/fast-ai-v3-lesson-3-planet.ipynb)
- [votes_03_robinkraft-getting-started-with-the-data-now-with-docs](notebooks/votes_03_robinkraft-getting-started-with-the-data-now-with-docs/getting-started-with-the-data-now-with-docs.ipynb)
- [votes_04_ekami66-0-92837-on-private-lb-solution-with-keras](notebooks/votes_04_ekami66-0-92837-on-private-lb-solution-with-keras/0-92837-on-private-lb-solution-with-keras.ipynb)
- [votes_05_mratsim-starting-kit-for-pytorch-deep-learning](notebooks/votes_05_mratsim-starting-kit-for-pytorch-deep-learning/starting-kit-for-pytorch-deep-learning.ipynb)
- [votes_06_hortonhearsafoo-fast-ai-lesson-2](notebooks/votes_06_hortonhearsafoo-fast-ai-lesson-2/fast-ai-lesson-2.ipynb)
- [votes_07_philschmidt-multilabel-classification-rainforest-eda](notebooks/votes_07_philschmidt-multilabel-classification-rainforest-eda/multilabel-classification-rainforest-eda.ipynb)
- [votes_10_ivanl1-haze-removal-using-dark-channel-prior](notebooks/votes_10_ivanl1-haze-removal-using-dark-channel-prior/haze-removal-using-dark-channel-prior.ipynb)

The top-voted notebooks collectively establish a comprehensive workflow for multi-label satellite image classification, spanning exploratory data analysis, foundational baselines, and deep learning tutorials. They emphasize handling space-separated multi-label tags, leveraging pre-trained CNNs like ResNet-34/50, and utilizing both high-level frameworks (fastai, Keras, PyTorch) and classical techniques (XGBoost, NDVI, color calibration). The community focuses heavily on practical data preprocessing, appropriate loss functions (binary cross-entropy), and threshold-based evaluation metrics tailored to multi-label tasks.
