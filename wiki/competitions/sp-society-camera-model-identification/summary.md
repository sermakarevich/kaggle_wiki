# IEEE's Signal Processing Society - Camera Model Identification (2017)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** computer_vision · **Prize:** $25,000 · **Teams:** 580

The competition required identifying specific camera models and detecting image manipulations using visual data. Winning solutions combined deep CNN architectures with traditional machine learning models, relying heavily on large, filtered external datasets and advanced ensembling. The most critical technical insight was the necessity of rigorous data curation and post-processing techniques to maximize generalization beyond the provided training set.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [computer_vision](../../by_domain/computer_vision.md) · [2017](../../by_year/2017.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_xx_46688](solutions/rank_xx_46688/solution.md)
- [rank_xx_49314](solutions/rank_xx_49314/solution.md)

This competition focused on camera model identification and image manipulation detection, where success heavily depended on rigorous data curation, diverse model architectures, and robust validation practices. Winning approaches consistently leveraged large, filtered external datasets, combined CNNs with traditional machine learning models, and employed sophisticated ensembling and post-processing techniques to maximize generalization and leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kmader-transfer-learning-with-inceptionv3](notebooks/votes_01_kmader-transfer-learning-with-inceptionv3/transfer-learning-with-inceptionv3.ipynb)
- [votes_02_cvxtz-keras-simple-cnn-starter](notebooks/votes_02_cvxtz-keras-simple-cnn-starter/keras-simple-cnn-starter.ipynb)
- [votes_03_zeemeen-i-have-a-clue-what-i-am-doing-noise-patterns](notebooks/votes_03_zeemeen-i-have-a-clue-what-i-am-doing-noise-patterns/i-have-a-clue-what-i-am-doing-noise-patterns.ipynb)
- [votes_04_inversion-i-have-no-clue-what-i-m-doing-benchmark](notebooks/votes_04_inversion-i-have-no-clue-what-i-m-doing-benchmark/i-have-no-clue-what-i-m-doing-benchmark.ipynb)
- [votes_05_merryhunter-very-simple-pca-baseline](notebooks/votes_05_merryhunter-very-simple-pca-baseline/very-simple-pca-baseline.ipynb)
- [votes_06_toshif-ieee-image-manipulation-kernel](notebooks/votes_06_toshif-ieee-image-manipulation-kernel/ieee-image-manipulation-kernel.ipynb)
- [votes_07_rupeshwadibhasme-transfer-learning-with-vgg16](notebooks/votes_07_rupeshwadibhasme-transfer-learning-with-vgg16/transfer-learning-with-vgg16.ipynb)
- [votes_08_kmader-cnn-with-gap-for-camera-detection](notebooks/votes_08_kmader-cnn-with-gap-for-camera-detection/cnn-with-gap-for-camera-detection.ipynb)
- [votes_10_luannoleto-vers-o-final-camera-identify](notebooks/votes_10_luannoleto-vers-o-final-camera-identify/vers-o-final-camera-identify.ipynb)

The community's top-voted notebooks primarily establish rapid baselines for camera model identification using transfer learning (InceptionV3, VGG19, DenseNet201) and custom CNNs, alongside lightweight statistical approaches leveraging RGB color distributions and PCA. Several entries diverge into utility-focused explorations, demonstrating how to isolate intrinsic sensor noise via spectral analysis, simulate real-world image degradation, and apply combinatorial optimization for constrained label assignment. Collectively, they emphasize efficient I/O handling, aggressive augmentation strategies, and straightforward preprocessing pipelines to quickly validate image classification hypotheses.
