# UBC Ovarian Cancer Subtype Classification and Outlier Detection (UBC-OCEAN) (2023)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,326

The UBC-OCEAN competition focused on classifying ovarian cancer subtypes using whole slide images and tissue microarrays. Winning approaches leveraged foundation models and self-supervised transformers for feature extraction, aggregating predictions via Multiple Instance Learning (MIL) architectures, and employing strategic ensembling. The most critical technical insight involves building scalable pipelines to handle the massive scale and multi-scale nature of whole-slide images through techniques like dynamic multi-crop inference.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_13](solutions/rank_13/solution.md)

This competition focused on ovarian cancer subtype classification using whole slide images (WSI) and tissue microarrays (TMA), requiring robust handling of multi-scale pathology data and challenging outlier classes. Winning approaches consistently leveraged foundation models and self-supervised vision transformers for feature extraction, aggregated slide-level predictions via Multiple Instance Learning (MIL) architectures, and employed strategic ensembling with entropy or probability-based outlier detection to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_thangnm1-baseline-public-0-44](notebooks/votes_01_thangnm1-baseline-public-0-44/baseline-public-0-44.ipynb)
- [votes_02_aritrag-kerascv-train-and-infer-on-thumbnails](notebooks/votes_02_aritrag-kerascv-train-and-infer-on-thumbnails/kerascv-train-and-infer-on-thumbnails.ipynb)
- [votes_03_jirkaborovec-cancer-subtype-lightning-torch-inference-tiles](notebooks/votes_03_jirkaborovec-cancer-subtype-lightning-torch-inference-tiles/cancer-subtype-lightning-torch-inference-tiles.ipynb)
- [votes_04_xiaocao123-lb-0-45](notebooks/votes_04_xiaocao123-lb-0-45/lb-0-45.ipynb)
- [votes_05_jirkaborovec-cancer-subtype-tiles-masks-w-lightning-timm](notebooks/votes_05_jirkaborovec-cancer-subtype-tiles-masks-w-lightning-timm/cancer-subtype-tiles-masks-w-lightning-timm.ipynb)
- [votes_06_jefersonpazze-eda-baseline](notebooks/votes_06_jefersonpazze-eda-baseline/eda-baseline.ipynb)
- [votes_07_motono0223-ubc-infer-cnn-crop-resize-thumbnails](notebooks/votes_07_motono0223-ubc-infer-cnn-crop-resize-thumbnails/ubc-infer-cnn-crop-resize-thumbnails.ipynb)
- [votes_08_motono0223-ubc-pytorch-cnn-training-fold1of5](notebooks/votes_08_motono0223-ubc-pytorch-cnn-training-fold1of5/ubc-pytorch-cnn-training-fold1of5.ipynb)
- [votes_09_jocelyndumlao-ovarian-cancer-classification-with-cnns](notebooks/votes_09_jocelyndumlao-ovarian-cancer-classification-with-cnns/ovarian-cancer-classification-with-cnns.ipynb)
- [votes_10_jirkaborovec-cancer-subtype-baseline-with-lightning-timm](notebooks/votes_10_jirkaborovec-cancer-subtype-baseline-with-lightning-timm/cancer-subtype-baseline-with-lightning-timm.ipynb)

The community's top-voted notebooks focus on building efficient, scalable pipelines for medical image classification, particularly addressing the challenges of highly variable aspect ratios and massive whole-slide images in the UBC-OCEAN competition. Contributors predominantly leverage pre-trained CNN architectures like EfficientNet variants and ResNet-152 V2, emphasizing techniques such as dynamic multi-crop inference, tile-based processing, and dataset-specific color normalization. The collection also highlights robust training and inference workflows using PyTorch Lightning and KerasCV, alongside practical strategies for handling class imbalance and memory constraints.
