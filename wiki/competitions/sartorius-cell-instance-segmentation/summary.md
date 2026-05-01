# Sartorius - Cell Instance Segmentation (2021)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** biology · **Prize:** $75,000 · **Teams:** 1,505

This competition required high-resolution instance segmentation of cells in microscopy images, demanding extreme spatial precision. Winning pipelines combined multi-stage detection/segmentation architectures with rigorous post-processing, often utilizing external pretraining and flow-based refinement to accurately separate touching instances. The most critical technical insight is that instance-aware models and robust bounding box detection, rather than direct mask prediction, are superior for heavily overlapping biological structures.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [biology](../../by_domain/biology.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_285516](solutions/rank_xx_285516/solution.md)

This competition focused on high-resolution cell instance segmentation in microscopy images, where annotation quality and spatial precision heavily influenced performance. Winning approaches predominantly favored robust bounding box detection and high-resolution processing over direct mask prediction, leveraging external pretraining (LiveCell), pseudo-labeling, and flow-based refinement to disentangle touching cells. Successful pipelines consistently combined multi-stage detection/segmentation architectures with rigorous post-processing, iterative diameter estimation, and strategic ensembling to maximize leaderboard scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_julian3833-sartorius-starter-torch-mask-r-cnn-lb-0-273](notebooks/votes_01_julian3833-sartorius-starter-torch-mask-r-cnn-lb-0-273/sartorius-starter-torch-mask-r-cnn-lb-0-273.ipynb)
- [votes_02_slawekbiel-positive-score-with-detectron-3-3-inference](notebooks/votes_02_slawekbiel-positive-score-with-detectron-3-3-inference/positive-score-with-detectron-3-3-inference.ipynb)
- [votes_03_slawekbiel-positive-score-with-detectron-2-3-training](notebooks/votes_03_slawekbiel-positive-score-with-detectron-2-3-training/positive-score-with-detectron-2-3-training.ipynb)
- [votes_04_awsaf49-sartorius-mmdetection-train](notebooks/votes_04_awsaf49-sartorius-mmdetection-train/sartorius-mmdetection-train.ipynb)
- [votes_05_ammarnassanalhajali-sartorius-segmentation-detectron2-training](notebooks/votes_05_ammarnassanalhajali-sartorius-segmentation-detectron2-training/sartorius-segmentation-detectron2-training.ipynb)
- [votes_06_rluethy-sartorius-torch-mask-r-cnn](notebooks/votes_06_rluethy-sartorius-torch-mask-r-cnn/sartorius-torch-mask-r-cnn.ipynb)
- [votes_07_slawekbiel-cellpose-inference-307-lb](notebooks/votes_07_slawekbiel-cellpose-inference-307-lb/cellpose-inference-307-lb.ipynb)
- [votes_08_dschettler8845-train-sartorius-segmentation-eda-effdet-tf](notebooks/votes_08_dschettler8845-train-sartorius-segmentation-eda-effdet-tf/train-sartorius-segmentation-eda-effdet-tf.ipynb)
- [votes_09_slawekbiel-positive-score-with-detectron-1-3-input-data](notebooks/votes_09_slawekbiel-positive-score-with-detectron-1-3-input-data/positive-score-with-detectron-1-3-input-data.ipynb)
- [votes_10_julian3833-sartorius-starter-baseline-torch-u-net-0-0](notebooks/votes_10_julian3833-sartorius-starter-baseline-torch-u-net-0-0/sartorius-starter-baseline-torch-u-net-0-0.ipynb)

The community's top-voted notebooks primarily focus on establishing strong instance segmentation baselines for the Sartorius cell competition, leveraging architectures like Mask R-CNN, U-Net, EfficientDet, and Cellpose across PyTorch, Detectron2, MMDetection, and TensorFlow. They emphasize robust data pipelines for decoding RLE annotations, converting to COCO/TFRecord formats, and applying custom augmentations tailored to microscopy images. Key contributions include class-specific post-processing strategies, custom evaluation metrics aligned with the competition's MaP IoU, and architectural insights highlighting the superiority of instance-aware models over semantic segmentation for heavily overlapping cells.
