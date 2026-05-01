# Severstal: Steel Defect Detection (2019)

**Modality:** image · **Task:** segmentation · **Metric:** dice · **Domain:** manufacturing · **Prize:** $120,000 · **Teams:** 2,427

This competition required pixel-level segmentation of steel defects, demanding robust handling of severe class imbalance and varying defect scales. Winning solutions employed a two-stage pipeline, utilizing classifier ensembles for data screening followed by multi-model segmentation ensembles, typically based on U-Net or FPN variants. The most critical technical insight was the combination of strategic pseudo-labeling, novel augmentations, and careful mask post-processing to maximize generalization and prevent public leaderboard overfitting.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [dice](../../by_metric/dice.md) · [manufacturing](../../by_domain/manufacturing.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_114410](solutions/rank_xx_114410/solution.md)

This competition focused on steel defect detection, requiring precise pixel-level segmentation and robust classification to handle severe class imbalance and varying defect scales. Winning approaches consistently adopted a two-stage pipeline: using classifier ensembles to screen, filter, or augment training data, followed by multi-model segmentation ensembles (primarily U-Net and FPN variants) with careful threshold tuning and mask post-processing. Key differentiators included novel augmentations like defect blackout, strategic pseudo-labeling, and cautious ensemble averaging to prevent public leaderboard overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_go1dfish-clear-mask-visualization-and-simple-eda](notebooks/votes_01_go1dfish-clear-mask-visualization-and-simple-eda/clear-mask-visualization-and-simple-eda.ipynb)
- [votes_02_rishabhiitbhu-unet-starter-kernel-pytorch-lb-0-88](notebooks/votes_02_rishabhiitbhu-unet-starter-kernel-pytorch-lb-0-88/unet-starter-kernel-pytorch-lb-0-88.ipynb)
- [votes_03_xhlulu-severstal-simple-2-step-pipeline](notebooks/votes_03_xhlulu-severstal-simple-2-step-pipeline/severstal-simple-2-step-pipeline.ipynb)
- [votes_04_lightforever-severstal-mlcomp-catalyst-infer-0-90672](notebooks/votes_04_lightforever-severstal-mlcomp-catalyst-infer-0-90672/severstal-mlcomp-catalyst-infer-0-90672.ipynb)
- [votes_05_bigironsphere-loss-function-library-keras-pytorch](notebooks/votes_05_bigironsphere-loss-function-library-keras-pytorch/loss-function-library-keras-pytorch.ipynb)
- [votes_06_rishabhiitbhu-unet-pytorch-inference-kernel](notebooks/votes_06_rishabhiitbhu-unet-pytorch-inference-kernel/unet-pytorch-inference-kernel.ipynb)
- [votes_07_ekhtiar-resunet-a-baseline-on-tensorflow](notebooks/votes_07_ekhtiar-resunet-a-baseline-on-tensorflow/resunet-a-baseline-on-tensorflow.ipynb)
- [votes_08_cdeotte-keras-unet-with-eda](notebooks/votes_08_cdeotte-keras-unet-with-eda/keras-unet-with-eda.ipynb)
- [votes_09_xhlulu-severstal-simple-keras-u-net-boilerplate](notebooks/votes_09_xhlulu-severstal-simple-keras-u-net-boilerplate/severstal-simple-keras-u-net-boilerplate.ipynb)
- [votes_10_robinteuwens-mask-rcnn-detailed-starter-code](notebooks/votes_10_robinteuwens-mask-rcnn-detailed-starter-code/mask-rcnn-detailed-starter-code.ipynb)

The community's top-voted notebooks primarily focus on establishing segmentation baselines using UNet variants and Mask R-CNN, alongside comprehensive EDA to decode RLE-encoded masks and visualize class distributions. Contributors extensively address severe class imbalance and memory constraints through custom loss functions, gradient accumulation, and efficient data generators. Advanced inference pipelines leverage test-time augmentation, model averaging, and targeted post-processing to suppress false positives and maximize leaderboard scores.
