# RANZCR CLiP - Catheter and Line Position Challenge (2020)

**Modality:** image · **Task:** classification · **Metric:** auc · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,547

The RANZCR CLiP competition required robust segmentation and multi-class classification of tubes and catheters from chest X-rays. Winning solutions utilized extensive pseudo-labeling on external data and highly diverse ensembles of segmentation and classification models. The most critical technical insight was the combination of high-resolution inputs with advanced training strategies like noisy student cycling and careful probability calibration.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This competition focused on chest X-ray tube and catheter detection and classification, requiring robust segmentation and multi-class prediction pipelines. Winning approaches consistently leveraged extensive pseudo-labeling of external unlabeled datasets, high-resolution inputs, and highly diverse ensembles of segmentation and classification architectures. Success was further driven by advanced training strategies like noisy student cycling, rank-based probability calibration, and careful validation schemes to maximize generalization and leaderboard correlation.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_underwearfitting-resnet200d-public-benchmark-2xtta-lb0-965](notebooks/votes_01_underwearfitting-resnet200d-public-benchmark-2xtta-lb0-965/resnet200d-public-benchmark-2xtta-lb0-965.ipynb)
- [votes_02_yasufuminakama-ranzcr-resnext50-32x4d-starter-training](notebooks/votes_02_yasufuminakama-ranzcr-resnext50-32x4d-starter-training/ranzcr-resnext50-32x4d-starter-training.ipynb)
- [votes_03_underwearfitting-single-fold-training-of-resnet200d-lb0-965](notebooks/votes_03_underwearfitting-single-fold-training-of-resnet200d-lb0-965/single-fold-training-of-resnet200d-lb0-965.ipynb)
- [votes_04_xhlulu-ranzcr-efficientnet-tpu-training](notebooks/votes_04_xhlulu-ranzcr-efficientnet-tpu-training/ranzcr-efficientnet-tpu-training.ipynb)
- [votes_05_ammarali32-resnet200d-inference-single-model-lb-96-5](notebooks/votes_05_ammarali32-resnet200d-inference-single-model-lb-96-5/resnet200d-inference-single-model-lb-96-5.ipynb)
- [votes_06_yasufuminakama-ranzcr-resnext50-32x4d-starter-inference](notebooks/votes_06_yasufuminakama-ranzcr-resnext50-32x4d-starter-inference/ranzcr-resnext50-32x4d-starter-inference.ipynb)
- [votes_07_xhlulu-ranzcr-efficientnet-submission](notebooks/votes_07_xhlulu-ranzcr-efficientnet-submission/ranzcr-efficientnet-submission.ipynb)
- [votes_08_kiranchaudharyy-few-best-public-notebook-and-dataset-ensemble](notebooks/votes_08_kiranchaudharyy-few-best-public-notebook-and-dataset-ensemble/few-best-public-notebook-and-dataset-ensemble.ipynb)
- [votes_09_akhileshdkapse-nih-x-ray-multilabel-classification-tpu-guide](notebooks/votes_09_akhileshdkapse-nih-x-ray-multilabel-classification-tpu-guide/nih-x-ray-multilabel-classification-tpu-guide.ipynb)
- [votes_10_yasufuminakama-ranzcr-resnet200d-3-stage-training-step1](notebooks/votes_10_yasufuminakama-ranzcr-resnet200d-3-stage-training-step1/ranzcr-resnet200d-3-stage-training-step1.ipynb)

The community's top-voted notebooks focus on establishing strong medical image classification baselines using CNN backbones like ResNet200d, ResNeXt-50, and EfficientNet-B7. They cover complete training pipelines with heavy Albumentations augmentations, mixed precision optimization, and hardware-aware workflows for TPUs/GPUs. The collection also emphasizes reproducible inference strategies, including horizontal-flip test-time augmentation and multi-model probability averaging for leaderboard gains.
