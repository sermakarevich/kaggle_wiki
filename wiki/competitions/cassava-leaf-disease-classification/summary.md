# Cassava Leaf Disease Classification (2020)

**Modality:** image · **Task:** classification · **Metric:** accuracy · **Domain:** agriculture · **Prize:** $18,000 · **Teams:** 3,900

This competition required classifying diseases from images of cassava leaves using standard image classification techniques. Top solutions leveraged advanced CNNs like EfficientNet and ResNet, often incorporating Vision Transformers (ViT) for high accuracy. The most critical performance boost came from combining robust data augmentation (e.g., Cutmix) with ensemble averaging across multiple models and stratified folds.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [accuracy](../../by_metric/accuracy.md) · [agriculture](../../by_domain/agriculture.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_abhinand05-vision-transformer-vit-tutorial-baseline](notebooks/votes_01_abhinand05-vision-transformer-vit-tutorial-baseline/vision-transformer-vit-tutorial-baseline.ipynb)
- [votes_02_jessemostipak-getting-started-tpus-cassava-leaf-disease](notebooks/votes_02_jessemostipak-getting-started-tpus-cassava-leaf-disease/getting-started-tpus-cassava-leaf-disease.ipynb)
- [votes_03_khyeh0719-pytorch-efficientnet-baseline-train-amp-aug](notebooks/votes_03_khyeh0719-pytorch-efficientnet-baseline-train-amp-aug/pytorch-efficientnet-baseline-train-amp-aug.ipynb)
- [votes_04_khyeh0719-pytorch-efficientnet-baseline-inference-tta](notebooks/votes_04_khyeh0719-pytorch-efficientnet-baseline-inference-tta/pytorch-efficientnet-baseline-inference-tta.ipynb)
- [votes_05_piantic-no-tta-cassava-resnext50-32x4d-inference-lb0-903](notebooks/votes_05_piantic-no-tta-cassava-resnext50-32x4d-inference-lb0-903/no-tta-cassava-resnext50-32x4d-inference-lb0-903.ipynb)
- [votes_06_japandata509-ensemble-resnext50-32x4d-efficientnet-0-903](notebooks/votes_06_japandata509-ensemble-resnext50-32x4d-efficientnet-0-903/ensemble-resnext50-32x4d-efficientnet-0-903.ipynb)
- [votes_07_ihelon-cassava-leaf-disease-exploratory-data-analysis](notebooks/votes_07_ihelon-cassava-leaf-disease-exploratory-data-analysis/cassava-leaf-disease-exploratory-data-analysis.ipynb)
- [votes_08_yasufuminakama-cassava-resnext50-32x4d-starter-training](notebooks/votes_08_yasufuminakama-cassava-resnext50-32x4d-starter-training/cassava-resnext50-32x4d-starter-training.ipynb)
- [votes_09_piantic-vision-transformer-vit-visualize-attention-map](notebooks/votes_09_piantic-vision-transformer-vit-visualize-attention-map/vision-transformer-vit-visualize-attention-map.ipynb)
- [votes_10_raufmomin-vision-transformer-vit-from-scratch](notebooks/votes_10_raufmomin-vision-transformer-vit-from-scratch/vision-transformer-vit-from-scratch.ipynb)

The community's top-voted notebooks span exploratory data analysis, foundational baselines, and advanced inference pipelines, heavily focusing on Vision Transformers (ViT), EfficientNet, ResNet, and ResNeXt architectures. Contributors emphasize TPU-compatible data pipelines, mixed-precision training, and robust augmentation strategies like FMix/Cutmix and TTA. Ensemble averaging across stratified folds and multi-model blending emerge as reliable post-training techniques to boost leaderboard performance.
