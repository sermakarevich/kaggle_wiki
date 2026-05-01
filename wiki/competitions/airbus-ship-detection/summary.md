# Airbus Ship Detection Challenge (2018)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** remote_sensing · **Prize:** $60,000 · **Teams:** 878

This competition required segmenting ships from highly imbalanced satellite imagery. Winning solutions utilized two-stage pipelines combining lightweight classifiers with segmentation networks, emphasizing crop-based training and strategic batch sampling. The most critical insight was that success depended less on architectural complexity and more on robust validation, false positive mitigation, and metric-aware post-processing.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [remote_sensing](../../by_domain/remote_sensing.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_226](solutions/rank_226/solution.md)

This Airbus Ship Detection competition centered on highly imbalanced satellite imagery segmentation, where success hinged on robust validation strategies, false positive mitigation, and metric-aware post-processing rather than raw architectural complexity. Winning approaches predominantly adopted two-stage pipelines pairing lightweight classifiers with segmentation networks, heavily leveraging crop-based training, strategic batch sampling, and careful leaderboard exploitation to navigate the gap between local and public/private scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kmader-baseline-u-net-model-part-1](notebooks/votes_01_kmader-baseline-u-net-model-part-1/baseline-u-net-model-part-1.ipynb)
- [votes_02_inversion-run-length-decoding-quick-start](notebooks/votes_02_inversion-run-length-decoding-quick-start/run-length-decoding-quick-start.ipynb)
- [votes_03_hmendonca-u-net-model-with-submission](notebooks/votes_03_hmendonca-u-net-model-with-submission/u-net-model-with-submission.ipynb)
- [votes_04_iafoss-unet34-submission-tta-0-699-new-public-lb](notebooks/votes_04_iafoss-unet34-submission-tta-0-699-new-public-lb/unet34-submission-tta-0-699-new-public-lb.ipynb)
- [votes_05_hmendonca-airbus-mask-rcnn-and-coco-transfer-learning](notebooks/votes_05_hmendonca-airbus-mask-rcnn-and-coco-transfer-learning/airbus-mask-rcnn-and-coco-transfer-learning.ipynb)
- [votes_06_iafoss-unet34-dice-0-87](notebooks/votes_06_iafoss-unet34-dice-0-87/unet34-dice-0-87.ipynb)
- [votes_07_meaninglesslives-airbus-ship-detection-data-visualization](notebooks/votes_07_meaninglesslives-airbus-ship-detection-data-visualization/airbus-ship-detection-data-visualization.ipynb)
- [votes_08_iafoss-fine-tuning-resnet34-on-ship-detection](notebooks/votes_08_iafoss-fine-tuning-resnet34-on-ship-detection/fine-tuning-resnet34-on-ship-detection.ipynb)
- [votes_09_kmader-transfer-learning-for-boat-or-no-boat](notebooks/votes_09_kmader-transfer-learning-for-boat-or-no-boat/transfer-learning-for-boat-or-no-boat.ipynb)
- [votes_10_voglinio-from-masks-to-bounding-boxes](notebooks/votes_10_voglinio-from-masks-to-bounding-boxes/from-masks-to-bounding-boxes.ipynb)

The top-voted notebooks collectively establish robust pipelines for satellite ship detection, heavily emphasizing baseline segmentation models like U-Net and Mask R-CNN alongside binary classification approaches. A major focus is placed on mitigating extreme class imbalance through dataset undersampling, custom loss functions (Focal-Dice, IoU), and synchronized image-mask augmentation. The community also shares practical utilities for RLE mask handling, progressive resolution training, test-time augmentation, and bridging segmentation with object detection via bounding box extraction.
