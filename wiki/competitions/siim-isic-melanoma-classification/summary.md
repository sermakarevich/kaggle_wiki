# SIIM-ISIC Melanoma Classification (2020)

**Modality:** image · **Task:** classification · **Metric:** auc · **Domain:** medical_imaging · **Prize:** $30,000 · **Teams:** 3,308

The SIIM-ISIC competition required melanoma classification from medical images, demanding robust handling of data scarcity and high leaderboard variance. Winning solutions utilized large-scale EfficientNet and ResNet variants, integrating advanced augmentations and clinical metadata fusion. Success was ultimately achieved not through single-model performance, but through sophisticated ensembling techniques like rank calibration and public notebook blending.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)

The SIIM-ISIC melanoma classification competition demanded robust handling of extreme public leaderboard variance, small test sets, and limited positive samples. Winning approaches consistently leveraged large-scale EfficientNet and ResNet variants trained on multi-year image data, heavily relying on advanced augmentations, pseudo-labeling, and metadata fusion. Success ultimately hinged on sophisticated ensembling techniques—such as rank calibration, metric-specific optimization, and public notebook blending—rather than single-model performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cdeotte-triple-stratified-kfold-with-tfrecords](notebooks/votes_01_cdeotte-triple-stratified-kfold-with-tfrecords/triple-stratified-kfold-with-tfrecords.ipynb)
- [votes_02_nroman-melanoma-pytorch-starter-efficientnet](notebooks/votes_02_nroman-melanoma-pytorch-starter-efficientnet/melanoma-pytorch-starter-efficientnet.ipynb)
- [votes_03_datafan07-analysis-of-melanoma-metadata-and-effnet-ensemble](notebooks/votes_03_datafan07-analysis-of-melanoma-metadata-and-effnet-ensemble/analysis-of-melanoma-metadata-and-effnet-ensemble.ipynb)
- [votes_04_agentauers-incredible-tpus-finetune-effnetb0-b6-at-once](notebooks/votes_04_agentauers-incredible-tpus-finetune-effnetb0-b6-at-once/incredible-tpus-finetune-effnetb0-b6-at-once.ipynb)
- [votes_05_abhishek-melanoma-detection-with-pytorch](notebooks/votes_05_abhishek-melanoma-detection-with-pytorch/melanoma-detection-with-pytorch.ipynb)
- [votes_06_cdeotte-how-to-create-tfrecords](notebooks/votes_06_cdeotte-how-to-create-tfrecords/how-to-create-tfrecords.ipynb)
- [votes_07_usharengaraju-devfest2020identifyingmelanomainlesionimages](notebooks/votes_07_usharengaraju-devfest2020identifyingmelanomainlesionimages/devfest2020identifyingmelanomainlesionimages.ipynb)
- [votes_08_andradaolteanu-siim-melanoma-competition-eda-augmentations](notebooks/votes_08_andradaolteanu-siim-melanoma-competition-eda-augmentations/siim-melanoma-competition-eda-augmentations.ipynb)
- [votes_09_haqishen-1st-place-soluiton-code-small-ver](notebooks/votes_09_haqishen-1st-place-soluiton-code-small-ver/1st-place-soluiton-code-small-ver.ipynb)
- [votes_10_parulpandey-melanoma-classification-eda-starter](notebooks/votes_10_parulpandey-melanoma-classification-eda-starter/melanoma-classification-eda-starter.ipynb)

The community's top-voted notebooks focus on building robust melanoma classification pipelines, heavily leveraging EfficientNet variants (B0-B6) and SEResNeXt architectures combined with clinical tabular metadata. They emphasize rigorous data preparation, including TFRecord optimization, extensive custom augmentations, and adversarial validation to mitigate severe train-test distribution shifts and class imbalance. Cross-validation strategies typically rely on Stratified K-Fold variants, while ensembling predominantly uses TTA and rank-normalized fold averaging to stabilize predictions and maximize leaderboard scores.
