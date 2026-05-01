# Global Wheat Detection  (2020)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** agriculture · **Prize:** $15,000 · **Teams:** 2,245

The Global Wheat Detection competition required accurate localization of wheat heads across diverse, noisy agricultural images. Winning solutions combined heavy data augmentation, iterative pseudo-labeling on external data, and robust post-processing using Weighted Boxes Fusion. The most critical technical insight was prioritizing detection loss optimization over standard mAP metrics during model selection to stabilize predictions.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [agriculture](../../by_domain/agriculture.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_42](solutions/rank_42/solution.md)
- [rank_xx_174334](solutions/rank_xx_174334/solution.md)

The Global Wheat Detection competition focused on accurately localizing wheat heads across diverse agricultural datasets with significant domain shifts and noisy annotations. Winning approaches consistently relied on heavy, empirically tuned data augmentations, iterative pseudo-labeling on external/jigsaw data, and robust post-processing via Weighted Boxes Fusion. Success hinged on carefully aligning validation splits with test distributions, cleaning bounding box artifacts, and prioritizing detection loss over standard mAP for model selection.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_pestipeti-pytorch-starter-fasterrcnn-train](notebooks/votes_01_pestipeti-pytorch-starter-fasterrcnn-train/pytorch-starter-fasterrcnn-train.ipynb)
- [votes_02_shonenkov-training-efficientdet](notebooks/votes_02_shonenkov-training-efficientdet/training-efficientdet.ipynb)
- [votes_03_nvnnghia-yolov5-pseudo-labeling](notebooks/votes_03_nvnnghia-yolov5-pseudo-labeling/yolov5-pseudo-labeling.ipynb)
- [votes_04_tanulsingh077-end-to-end-object-detection-with-transformers-detr](notebooks/votes_04_tanulsingh077-end-to-end-object-detection-with-transformers-detr/end-to-end-object-detection-with-transformers-detr.ipynb)
- [votes_05_shonenkov-inference-efficientdet](notebooks/votes_05_shonenkov-inference-efficientdet/inference-efficientdet.ipynb)
- [votes_06_pestipeti-pytorch-starter-fasterrcnn-inference](notebooks/votes_06_pestipeti-pytorch-starter-fasterrcnn-inference/pytorch-starter-fasterrcnn-inference.ipynb)
- [votes_07_orkatz2-yolov5-train](notebooks/votes_07_orkatz2-yolov5-train/yolov5-train.ipynb)
- [votes_08_hawkey-yolov5-pseudo-labeling-oof-evaluation](notebooks/votes_08_hawkey-yolov5-pseudo-labeling-oof-evaluation/yolov5-pseudo-labeling-oof-evaluation.ipynb)
- [votes_09_aleksandradeis-globalwheatdetection-eda](notebooks/votes_09_aleksandradeis-globalwheatdetection-eda/globalwheatdetection-eda.ipynb)
- [votes_10_shonenkov-bayesian-optimization-wbf-efficientdet](notebooks/votes_10_shonenkov-bayesian-optimization-wbf-efficientdet/bayesian-optimization-wbf-efficientdet.ipynb)

The community's top-voted notebooks for the Global Wheat Detection competition focus heavily on establishing robust object detection baselines using architectures like Faster R-CNN, EfficientDet, YOLOv5, and DETR, alongside comprehensive exploratory data analysis to address dataset noise and lighting variability. Contributors emphasize practical training pipelines, advanced data augmentation strategies, and pseudo-labeling workflows to expand limited training data. Post-processing techniques, particularly Weighted Boxes Fusion (WBF) and automated parameter optimization, are widely adopted to stabilize predictions and maximize leaderboard scores.
