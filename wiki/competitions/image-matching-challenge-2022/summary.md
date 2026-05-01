# Image Matching Challenge 2022 (2022)

**Modality:** image · **Task:** metric_learning · **Metric:** other · **Domain:** computer_vision · **Prize:** $10,000 · **Teams:** 642

The Image Matching Challenge 2022 required estimating the fundamental matrix for image pairs through robust keypoint matching. Winning solutions universally employed ensembling multiple pre-trained feature matchers and leveraging multi-scale inference rather than model fine-tuning. The critical technical insight is the necessity of sophisticated post-processing pipelines, such as DBSCAN clustering and MAGSAC RANSAC, to geometrically verify and refine correspondences extracted by deep learning features.

---

**Tags:** [image](../../by_modality/image.md) · [metric_learning](../../by_task/metric_learning.md) · [other](../../by_metric/other.md) · [computer_vision](../../by_domain/computer_vision.md) · [2022](../../by_year/2022.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_17](solutions/rank_17/solution.md)

This competition focused on estimating the fundamental matrix for image pairs through robust keypoint matching. Winning approaches universally relied on ensembling multiple pre-trained feature matchers across diverse resolutions or upscaling strategies, rather than fine-tuning models. Success hinged on sophisticated post-processing pipelines—including DBSCAN clustering, ROI cropping, confidence thresholding, and parallelized MAGSAC RANSAC—alongside custom validation strategies to navigate leaderboard discrepancies.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cbeaud-imc-2022-kornia-score-0-725](notebooks/votes_01_cbeaud-imc-2022-kornia-score-0-725/imc-2022-kornia-score-0-725.ipynb)
- [votes_02_mcwema-imc-2022-kornia-loftr-score-plateau-0-726](notebooks/votes_02_mcwema-imc-2022-kornia-loftr-score-plateau-0-726/imc-2022-kornia-loftr-score-plateau-0-726.ipynb)
- [votes_03_ammarali32-imc-2022-kornia-loftr-from-0-533-to-0-721](notebooks/votes_03_ammarali32-imc-2022-kornia-loftr-from-0-533-to-0-721/imc-2022-kornia-loftr-from-0-533-to-0-721.ipynb)
- [votes_04_remekkinas-detector-free-local-feature-matching-w-transformer](notebooks/votes_04_remekkinas-detector-free-local-feature-matching-w-transformer/detector-free-local-feature-matching-w-transformer.ipynb)
- [votes_05_eduardtrulls-imc2022-training-data](notebooks/votes_05_eduardtrulls-imc2022-training-data/imc2022-training-data.ipynb)
- [votes_06_dschettler8845-image-matching-challenge-2022-eda](notebooks/votes_06_dschettler8845-image-matching-challenge-2022-eda/image-matching-challenge-2022-eda.ipynb)
- [votes_07_radac98-public-baseline-dkm-0-667](notebooks/votes_07_radac98-public-baseline-dkm-0-667/public-baseline-dkm-0-667.ipynb)
- [votes_08_losveria-superglue-baseline](notebooks/votes_08_losveria-superglue-baseline/superglue-baseline.ipynb)
- [votes_09_gufanmingmie-imc-2022-final-ensemble](notebooks/votes_09_gufanmingmie-imc-2022-final-ensemble/imc-2022-final-ensemble.ipynb)
- [votes_10_ammarali32-image-matching-challenge-2022-baseline-kornia](notebooks/votes_10_ammarali32-image-matching-challenge-2022-baseline-kornia/image-matching-challenge-2022-baseline-kornia.ipynb)

The top-voted notebooks for the Image Matching Challenge 2022 primarily focus on deploying pretrained transformer-based and classical feature matching architectures (like LoFTR, DKM, and SuperGlue) for zero-shot inference, alongside comprehensive EDA and traditional SIFT baselines. The community heavily emphasizes robust geometric verification using OpenCV's MAGSAC estimator, careful parameter tuning for RANSAC thresholds, and multi-scale inference techniques to maximize correspondence recall. These approaches collectively demonstrate how to bridge deep learning feature extractors with classical computer vision pipelines for competitive submission formats.
