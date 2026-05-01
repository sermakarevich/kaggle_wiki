# Human Protein Atlas - Single Cell Classification (2021)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** bioimaging · **Prize:** $25,000 · **Teams:** 757

The competition required classifying protein localization in single-cell microscopy images under weak supervision, necessitating robust handling of sparse labels and boundary artifacts. Winning solutions combined advanced cell segmentation pipelines with ensembles of CNNs and Vision Transformers, utilizing heavy data augmentation and multi-level supervision. The most critical technical insight was the strategic mitigation of data leakage and refining post-processing to accurately predict protein localization in border cells by blending cell-level and image-level predictions.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [bioimaging](../../by_domain/bioimaging.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_13](solutions/rank_13/solution.md)

The Human Protein Atlas competition challenges participants to classify protein localization in single-cell microscopy images under weak supervision, requiring robust handling of sparse labels and boundary artifacts. Winning approaches consistently combined advanced cell segmentation pipelines with ensembles of CNNs and Vision Transformers, leveraging heavy data augmentation, synthetic label generation, and multi-level supervision strategies. Success heavily depended on mitigating data leakage, refining post-processing for border cells, and strategically blending cell-level and image-level predictions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_thedrcat-hpa-single-cell-classification-eda](notebooks/votes_01_thedrcat-hpa-single-cell-classification-eda/hpa-single-cell-classification-eda.ipynb)
- [votes_02_its7171-mmdetection-for-segmentation-inference](notebooks/votes_02_its7171-mmdetection-for-segmentation-inference/mmdetection-for-segmentation-inference.ipynb)
- [votes_03_its7171-mmdetection-for-segmentation-training](notebooks/votes_03_its7171-mmdetection-for-segmentation-training/mmdetection-for-segmentation-training.ipynb)
- [votes_04_dschettler8845-hpa-cellwise-classification-inference](notebooks/votes_04_dschettler8845-hpa-cellwise-classification-inference/hpa-cellwise-classification-inference.ipynb)
- [votes_05_lnhtrang-hpa-public-data-download-and-hpacellseg](notebooks/votes_05_lnhtrang-hpa-public-data-download-and-hpacellseg/hpa-public-data-download-and-hpacellseg.ipynb)
- [votes_06_akhileshdkapse-nih-x-ray-multilabel-classification-tpu-guide](notebooks/votes_06_akhileshdkapse-nih-x-ray-multilabel-classification-tpu-guide/nih-x-ray-multilabel-classification-tpu-guide.ipynb)
- [votes_07_samusram-hpa-rgb-model-rgby-cell-level-classification](notebooks/votes_07_samusram-hpa-rgb-model-rgby-cell-level-classification/hpa-rgb-model-rgby-cell-level-classification.ipynb)
- [votes_08_aristotelisch-efnb7-classification-model-added-to-cellwise-infer](notebooks/votes_08_aristotelisch-efnb7-classification-model-added-to-cellwise-infer/efnb7-classification-model-added-to-cellwise-infer.ipynb)
- [votes_09_lnhtrang-single-cell-patterns](notebooks/votes_09_lnhtrang-single-cell-patterns/single-cell-patterns.ipynb)
- [votes_10_chienhsianghung-cellwise-infer-efnb7-classification](notebooks/votes_10_chienhsianghung-cellwise-infer-efnb7-classification/cellwise-infer-efnb7-classification.ipynb)

The community's top-voted notebooks primarily focus on establishing robust inference pipelines that combine instance segmentation with cell-wise multi-label classification, alongside foundational EDA to decode the competition's weakly supervised label structure. Baseline training workflows leverage mmdetection for Mask R-CNN segmentation, while classification architectures heavily favor EfficientNet variants and ResNet-50, often adapted for 4-channel microscopy data via weight extension techniques. Practitioners widely employ test-time augmentation, channel normalization, and multi-scale prediction blending to stabilize outputs and bridge pre-trained ImageNet weights to the biological imaging domain.
