# VinBigData Chest X-ray Abnormalities Detection (2020)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,275

This competition required detecting diverse abnormalities in chest X-rays, challenging participants with significant train-test distribution shifts due to radiologist annotation bias. Winning solutions utilized diverse object detection architectures (e.g., EfficientDet, YOLOv5) fused via Weighted Box Fusion or custom consensus methods. The critical insight was that success depended on diagnosing annotator-specific labeling styles and simulating the test distribution rather than relying on standard cross-validation.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_208837](solutions/rank_xx_208837/solution.md)
- [rank_xx_229628](solutions/rank_xx_229628/solution.md)

This chest X-ray abnormality detection competition required participants to navigate severe train-test distribution shifts driven by radiologist annotation bias and a metric that heavily rewards high recall and global confidence ranking over strict coordinate precision. Winning approaches universally leveraged architecturally diverse object detection models (primarily EfficientDet, YOLOv5, and VFNet variants) fused via Weighted Box Fusion (WBF) or custom probability-based consensus methods. Success hinged on diagnosing annotator-specific labeling styles, simulating test distributions in validation, and strategically balancing ensemble size with bounding box density rather than relying on standard cross-validation or external dataset pretraining.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_awsaf49-vinbigdata-cxr-ad-yolov5-14-class-train](notebooks/votes_01_awsaf49-vinbigdata-cxr-ad-yolov5-14-class-train/vinbigdata-cxr-ad-yolov5-14-class-train.ipynb)
- [votes_02_corochann-vinbigdata-detectron2-train](notebooks/votes_02_corochann-vinbigdata-detectron2-train/vinbigdata-detectron2-train.ipynb)
- [votes_03_corochann-vinbigdata-2-class-classifier-complete-pipeline](notebooks/votes_03_corochann-vinbigdata-2-class-classifier-complete-pipeline/vinbigdata-2-class-classifier-complete-pipeline.ipynb)
- [votes_04_raddar-convert-dicom-to-np-array-the-correct-way](notebooks/votes_04_raddar-convert-dicom-to-np-array-the-correct-way/convert-dicom-to-np-array-the-correct-way.ipynb)
- [votes_05_dschettler8845-visual-in-depth-eda-vinbigdata-competition-data](notebooks/votes_05_dschettler8845-visual-in-depth-eda-vinbigdata-competition-data/visual-in-depth-eda-vinbigdata-competition-data.ipynb)
- [votes_06_awsaf49-vinbigdata-cxr-ad-yolov5-14-class-infer](notebooks/votes_06_awsaf49-vinbigdata-cxr-ad-yolov5-14-class-infer/vinbigdata-cxr-ad-yolov5-14-class-infer.ipynb)
- [votes_07_corochann-vinbigdata-detectron2-prediction](notebooks/votes_07_corochann-vinbigdata-detectron2-prediction/vinbigdata-detectron2-prediction.ipynb)
- [votes_08_trungthanhnguyen0502-eda-vinbigdata-chest-x-ray-abnormalities](notebooks/votes_08_trungthanhnguyen0502-eda-vinbigdata-chest-x-ray-abnormalities/eda-vinbigdata-chest-x-ray-abnormalities.ipynb)
- [votes_09_nxhong93-yolov5-chest-512](notebooks/votes_09_nxhong93-yolov5-chest-512/yolov5-chest-512.ipynb)
- [votes_10_akhileshdkapse-nih-x-ray-multilabel-classification-tpu-guide](notebooks/votes_10_akhileshdkapse-nih-x-ray-multilabel-classification-tpu-guide/nih-x-ray-multilabel-classification-tpu-guide.ipynb)

The community's top-voted notebooks focus on comprehensive exploratory data analysis of medical imaging data, DICOM preprocessing pipelines, and baseline object detection models like YOLOv5 and Detectron2. They also cover specialized techniques such as multilabel stratification, secondary classifier post-processing, and TPU-accelerated multi-label training, alongside practical utilities for handling radiologist annotation biases and competition-specific evaluation metrics.
