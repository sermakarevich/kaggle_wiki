# Google Landmark Recognition Challenge (2018)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** landmark_recognition · **Prize:** $2,500 · **Teams:** 476

The competition involved classifying images to identify specific global landmarks, presenting challenges due to severe class imbalance and external distractors. Winning solutions utilized large-scale CNN ensembles combined with metric learning techniques like ArcFace and sophisticated confidence calibration to filter out-of-distribution samples. The most critical technical insight was the necessity of robust post-processing and progressive training to manage the highly imbalanced, long-tailed nature of the dataset.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [landmark_recognition](../../by_domain/landmark_recognition.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_04](solutions/rank_04/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_19](solutions/rank_19/solution.md)
- [rank_xx_55569](solutions/rank_xx_55569/solution.md)
- [rank_xx_56694](solutions/rank_xx_56694/solution.md)
- [rank_xx_57152](solutions/rank_xx_57152/solution.md)
- [rank_xx_57276](solutions/rank_xx_57276/solution.md)
- [rank_xx_57913](solutions/rank_xx_57913/solution.md)

This landmark recognition competition featured highly imbalanced, long-tailed class distributions with significant challenges from external distractors and non-landmark test images. Winning approaches predominantly leveraged large-scale CNN ensembles, metric learning with specialized losses like ArcFace, and sophisticated confidence calibration or auxiliary classifiers to filter out-of-distribution samples. Successful pipelines consistently combined progressive training strategies, advanced data augmentation, and post-processing techniques such as kNN rescoring or weighted voting to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_codename007-a-very-extensive-landmark-exploratory-analysis](notebooks/votes_01_codename007-a-very-extensive-landmark-exploratory-analysis/a-very-extensive-landmark-exploratory-analysis.ipynb)
- [votes_02_wesamelshamy-image-feature-extraction-and-matching-for-newbies](notebooks/votes_02_wesamelshamy-image-feature-extraction-and-matching-for-newbies/image-feature-extraction-and-matching-for-newbies.ipynb)
- [votes_04_gpreda-google-landmark-recogn-challenge-data-exploration](notebooks/votes_04_gpreda-google-landmark-recogn-challenge-data-exploration/google-landmark-recogn-challenge-data-exploration.ipynb)
- [votes_06_lyakaap-fast-resized-image-download-python-3](notebooks/votes_06_lyakaap-fast-resized-image-download-python-3/fast-resized-image-download-python-3.ipynb)
- [votes_07_davidthaler-gap-metric](notebooks/votes_07_davidthaler-gap-metric/gap-metric.ipynb)
- [votes_09_kmader-baseline-landmark-model](notebooks/votes_09_kmader-baseline-landmark-model/baseline-landmark-model.ipynb)

The community's top-voted notebooks for this landmark recognition competition heavily prioritize data utility and exploratory analysis over complex modeling. Contributors focus on building robust, parallelized pipelines for downloading and resizing images, conducting thorough EDA to understand severe class imbalance and URL source distributions, and establishing frequency-based baselines. A few notebooks also provide foundational tutorials on classic computer vision feature extraction and custom metric implementations, with no deep learning architectures utilized in this top tier.
