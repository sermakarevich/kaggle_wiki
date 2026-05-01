# The Nature Conservancy Fisheries Monitoring (2016)

**Modality:** image · **Task:** classification · **Metric:** logloss · **Domain:** fisheries_monitoring · **Prize:** $150,000 · **Teams:** 2,293

This competition required image classification and object localization to monitor fisheries. Top solutions utilized pretrained CNN architectures like VGG and Inception, enhancing performance through techniques such as mask-based localization and multi-crop voting. The most critical insight was establishing robust baselines and employing simple, effective validation and ensembling strategies to maximize scores with minimal hyperparameter tuning.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [fisheries_monitoring](../../by_domain/fisheries_monitoring.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_05](solutions/rank_05/solution.md)
- [rank_xx_27048](solutions/rank_xx_27048/solution.md)
- [rank_xx_27100](solutions/rank_xx_27100/solution.md)
- [rank_xx_31232](solutions/rank_xx_31232/solution.md)

This competition centered on image classification and fish detection, with top solutions leveraging pretrained convolutional neural networks and test-time augmentation to rapidly achieve high leaderboard scores. Winning approaches predominantly utilized architectures like VGG and Inception, combined with strategies such as mask-based localization, multi-crop voting, and straightforward holdout validation to maximize performance with minimal tuning.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_anokas-finding-boatids](notebooks/votes_01_anokas-finding-boatids/finding-boatids.ipynb)
- [votes_03_narae78-fish-detection](notebooks/votes_03_narae78-fish-detection/fish-detection.ipynb)
- [votes_04_jeffd23-deep-learning-in-the-deep-blue-lb-1-279](notebooks/votes_04_jeffd23-deep-learning-in-the-deep-blue-lb-1-279/deep-learning-in-the-deep-blue-lb-1-279.ipynb)
- [votes_06_sbrugman-tricks-for-the-kaggle-leaderboard](notebooks/votes_06_sbrugman-tricks-for-the-kaggle-leaderboard/tricks-for-the-kaggle-leaderboard.ipynb)
- [votes_07_sudalairajkumar-simple-exploration-notebook-nda-compliant](notebooks/votes_07_sudalairajkumar-simple-exploration-notebook-nda-compliant/simple-exploration-notebook-nda-compliant.ipynb)

The top-voted notebooks primarily focus on establishing robust baselines for image classification and object localization, ranging from shallow CNNs and pre-trained feature extractors to traditional machine learning classifiers. They also cover essential EDA techniques for handling class imbalance and variable image dimensions, alongside practical leaderboard optimization tricks like prediction clipping and pseudo-labeling. Collectively, they emphasize memory-efficient preprocessing, cross-validation strategies to prevent data leakage, and straightforward ensembling methods to stabilize predictions.
