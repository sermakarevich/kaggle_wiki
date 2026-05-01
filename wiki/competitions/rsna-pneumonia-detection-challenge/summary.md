# RSNA Pneumonia Detection Challenge (2018)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** medical_imaging · **Prize:** $30,000 · **Teams:** 1,499

The RSNA Pneumonia Detection Challenge required localizing pneumonia opacities in chest X-rays using object detection. Winning solutions combined single-stage detection and segmentation pipelines, emphasizing robust ensembling and aggressive test-time augmentation. The most critical technical insight was adjusting post-processing, specifically shrinking or resizing bounding boxes, to accurately match the test set's triple-read annotation intersection process.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_20](solutions/rank_20/solution.md)

The RSNA Pneumonia Detection Challenge required identifying and localizing pneumonia opacities in chest X-rays, where top solutions leveraged a mix of single-stage object detection, semantic segmentation, and classification-detection pipelines to address significant distribution shifts between training and test annotations. Winning approaches universally emphasized robust ensembling, aggressive test-time augmentation, and critical post-processing adjustments—particularly shrinking or resizing bounding boxes—to align predictions with the triple-read annotation intersection process observed in the test set.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_hmendonca-mask-rcnn-and-coco-transfer-learning-lb-0-155](notebooks/votes_01_hmendonca-mask-rcnn-and-coco-transfer-learning-lb-0-155/mask-rcnn-and-coco-transfer-learning-lb-0-155.ipynb)
- [votes_02_peterchang77-exploratory-data-analysis](notebooks/votes_02_peterchang77-exploratory-data-analysis/exploratory-data-analysis.ipynb)
- [votes_03_seohyeondeok-yolov3-rsna-starting-notebook](notebooks/votes_03_seohyeondeok-yolov3-rsna-starting-notebook/yolov3-rsna-starting-notebook.ipynb)
- [votes_04_eduardomineo-u-net-lung-segmentation-montgomery-shenzhen](notebooks/votes_04_eduardomineo-u-net-lung-segmentation-montgomery-shenzhen/u-net-lung-segmentation-montgomery-shenzhen.ipynb)
- [votes_05_jonnedtc-cnn-segmentation-connected-components](notebooks/votes_05_jonnedtc-cnn-segmentation-connected-components/cnn-segmentation-connected-components.ipynb)
- [votes_06_drt2290078-mask-rcnn-sample-starter-code](notebooks/votes_06_drt2290078-mask-rcnn-sample-starter-code/mask-rcnn-sample-starter-code.ipynb)
- [votes_07_kmader-lung-opacity-overview](notebooks/votes_07_kmader-lung-opacity-overview/lung-opacity-overview.ipynb)
- [votes_08_kmader-lung-opacity-classification-transfer-learning](notebooks/votes_08_kmader-lung-opacity-classification-transfer-learning/lung-opacity-classification-transfer-learning.ipynb)
- [votes_09_gpreda-rsna-pneumonia-detection-eda](notebooks/votes_09_gpreda-rsna-pneumonia-detection-eda/rsna-pneumonia-detection-eda.ipynb)
- [votes_10_ashishpatel26-chexnet-radiologist-level-pneumonia-detection](notebooks/votes_10_ashishpatel26-chexnet-radiologist-level-pneumonia-detection/chexnet-radiologist-level-pneumonia-detection.ipynb)

The community's top-voted notebooks for the RSNA Pneumonia Detection Challenge primarily focus on exploratory data analysis, baseline object detection pipelines, and transfer learning tutorials. Contributors extensively experiment with architectures like Mask R-CNN, YOLOv3, U-Net, and various CNN backbones (e.g., DenseNet, ResNet, VGG) to handle DICOM medical imaging data. Key strategies include aggressive data augmentation, DICOM metadata extraction, staged training schedules, and post-processing techniques like connected components to bridge the gap between segmentation masks and bounding box submissions.
