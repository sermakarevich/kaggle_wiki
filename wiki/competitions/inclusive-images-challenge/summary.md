# Inclusive Images Challenge (2018)

**Modality:** image · **Task:** classification · **Metric:** f1 · **Domain:** computer_vision · **Prize:** $25,000 · **Teams:** 468

This multi-label image classification challenge required models to handle extreme label imbalance and significant domain shifts. Winning solutions bypassed reliance on pretrained models, instead training CNNs from scratch with heavy augmentation and focusing on rigorous threshold tuning or label distribution adjustments. The most critical technical insight was that maximizing the specific metric (e.g., F2Beta) required sophisticated post-processing and ensembling strategies rather than just achieving high raw accuracy.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [computer_vision](../../by_domain/computer_vision.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This multi-label image classification competition was defined by extreme label imbalance, significant train/test distribution shifts, and strict constraints on pretrained models. Winning approaches consistently relied on training CNNs from scratch with heavy augmentations, rigorously tuning thresholds or label distributions on validation sets, and leveraging diverse ensembling or post-processing strategies to maximize metric-specific objectives like F2Beta or f@2.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jpmiller-basic-eda-with-images](notebooks/votes_01_jpmiller-basic-eda-with-images/basic-eda-with-images.ipynb)
- [votes_02_petrov-naive-submission-updated-for-stage-2-0-088](notebooks/votes_02_petrov-naive-submission-updated-for-stage-2-0-088/naive-submission-updated-for-stage-2-0-088.ipynb)
- [votes_03_victorhz-cnn-with-20-classes-trained-validation-set](notebooks/votes_03_victorhz-cnn-with-20-classes-trained-validation-set/cnn-with-20-classes-trained-validation-set.ipynb)
- [votes_04_hanriver0618-test-image-visualization](notebooks/votes_04_hanriver0618-test-image-visualization/test-image-visualization.ipynb)
- [votes_05_phmagic-keras-densenet121-multi-label-baseline](notebooks/votes_05_phmagic-keras-densenet121-multi-label-baseline/keras-densenet121-multi-label-baseline.ipynb)
- [votes_06_hemantime-cnn-with-20-classest-version4](notebooks/votes_06_hemantime-cnn-with-20-classest-version4/cnn-with-20-classest-version4.ipynb)
- [votes_07_alexanderliao-inclusive-images-stage-2](notebooks/votes_07_alexanderliao-inclusive-images-stage-2/inclusive-images-stage-2.ipynb)
- [votes_09_victorhz-just-guess](notebooks/votes_09_victorhz-just-guess/just-guess.ipynb)
- [votes_10_muhammedazamkhan-what-a-irony-6-most-occurrences-give-a-high-score](notebooks/votes_10_muhammedazamkhan-what-a-irony-6-most-occurrences-give-a-high-score/what-a-irony-6-most-occurrences-give-a-high-score.ipynb)

The top-voted notebooks primarily focus on establishing robust baselines through frequency-based heuristics and straightforward CNN architectures, alongside foundational exploratory data analysis to understand label distributions and image characteristics. They demonstrate complete, reproducible pipelines for data loading, preprocessing, and training, while highlighting how simple statistical approaches can sometimes yield surprisingly competitive scores. The community emphasizes practical, accessible workflows over complex feature engineering or advanced ensembling techniques.
