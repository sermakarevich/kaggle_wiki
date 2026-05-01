# Open Images 2019 - Object Detection (2019)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** computer_vision · **Prize:** $25,000 · **Teams:** 558

The competition required object detection across a massive, highly imbalanced dataset featuring over 500 categories. Winning approaches involved extensive ensembling of diverse backbones (e.g., YOLO, Faster R-CNN) combined with frequency-based class splitting to manage data imbalance. Success hinged on implementing robust class-balanced sampling and sophisticated post-processing techniques rather than relying on a single model architecture.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [computer_vision](../../by_domain/computer_vision.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_24](solutions/rank_24/solution.md)
- [rank_xx_94334](solutions/rank_xx_94334/solution.md)

This competition focused on object detection across highly imbalanced, noisy datasets with 500+ categories, where winning approaches heavily relied on frequency-based class splitting, extensive ensembling, and rigorous post-processing. Top solutions leveraged diverse backbones (ResNet, EfficientNet, YOLO variants) and frameworks (TensorFlow, mmdetection, Darknet), optimizing pipelines for TPU/GPU constraints while prioritizing class-balanced sampling and parent-class expansion. Success hinged on mitigating label noise, tuning NMS thresholds, and combining specialized models rather than relying on single architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_xhlulu-intro-to-tf-hub-for-object-detection](notebooks/votes_01_xhlulu-intro-to-tf-hub-for-object-detection/intro-to-tf-hub-for-object-detection.ipynb)
- [votes_02_abhishek-training-fast-rcnn-using-torchvision](notebooks/votes_02_abhishek-training-fast-rcnn-using-torchvision/training-fast-rcnn-using-torchvision.ipynb)
- [votes_03_vikramtiwari-baseline-predictions-using-inception-resnet-v2](notebooks/votes_03_vikramtiwari-baseline-predictions-using-inception-resnet-v2/baseline-predictions-using-inception-resnet-v2.ipynb)
- [votes_04_csmohamedayman-dl-cv-open-images-2019-object-detection](notebooks/votes_04_csmohamedayman-dl-cv-open-images-2019-object-detection/dl-cv-open-images-2019-object-detection.ipynb)
- [votes_05_akashdeepjassal-tensorflow-hub-inception-resnet-v2-submission](notebooks/votes_05_akashdeepjassal-tensorflow-hub-inception-resnet-v2-submission/tensorflow-hub-inception-resnet-v2-submission.ipynb)
- [votes_06_nhlr21-tf-hub-bounding-boxes-coordinates-corrected](notebooks/votes_06_nhlr21-tf-hub-bounding-boxes-coordinates-corrected/tf-hub-bounding-boxes-coordinates-corrected.ipynb)
- [votes_07_priteshshrivastava-imageai-resnet50-2018-kernel](notebooks/votes_07_priteshshrivastava-imageai-resnet50-2018-kernel/imageai-resnet50-2018-kernel.ipynb)
- [votes_08_wafadje-object-detection](notebooks/votes_08_wafadje-object-detection/object-detection.ipynb)
- [votes_09_thanatoz-understanding-open-image-v5-classes-hierarchy](notebooks/votes_09_thanatoz-understanding-open-image-v5-classes-hierarchy/understanding-open-image-v5-classes-hierarchy.ipynb)
- [votes_10_bitumok-kernel-from-newbie-to-newbies](notebooks/votes_10_bitumok-kernel-from-newbie-to-newbies/kernel-from-newbie-to-newbies.ipynb)

The community's top-voted notebooks primarily focus on deploying pre-trained object detection models (e.g., Faster R-CNN, SSD, YOLOv3, RetinaNet) via TensorFlow Hub or ImageAI to establish rapid inference baselines. They heavily emphasize practical pipeline construction, including correct bounding box coordinate formatting, class label mapping, and submission string generation. A smaller subset explores dataset-specific EDA, such as parsing Open Images class hierarchies, or provides utility scripts for merging multiple prediction files.
