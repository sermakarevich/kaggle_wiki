# SIIM-FISABIO-RSNA COVID-19 Detection (2021)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** medical_imaging · **Prize:** $100,000 · **Teams:** 1,305

This competition required robust object detection on chest X-rays for COVID-19 detection, necessitating pipelines that handled severe class imbalance and background noise. Winning solutions leveraged extensive external pretraining and diverse architectures like EfficientNets, Swin Transformers, and YOLO variants, combined with strategic preprocessing such as lung masking. The most critical technical insight was the effective combination of model diversity and rigorous study-level data leakage prevention through techniques like GroupKFold.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)

This competition centered on chest X-ray analysis, demanding robust pipelines for classification, segmentation, and detection to handle severe class imbalance and background noise. Winning approaches consistently relied on extensive external pretraining (CheXpert, NIH, RSNA 2018), strategic preprocessing (lung masking, bounding box cropping, histogram equalization), and diverse model architectures spanning EfficientNets, NFNet, Swin Transformers, and YOLO variants. Success was driven by carefully balancing model diversity, weighted loss functions, and simple yet effective ensembling strategies over complex pseudo-labeling or auxiliary training schemes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_allunia-pulmonary-dicom-preprocessing](notebooks/votes_01_allunia-pulmonary-dicom-preprocessing/pulmonary-dicom-preprocessing.ipynb)
- [votes_02_ayuraj-train-covid-19-detection-using-yolov5](notebooks/votes_02_ayuraj-train-covid-19-detection-using-yolov5/train-covid-19-detection-using-yolov5.ipynb)
- [votes_03_h053473666-siim-cov19-efnb7-yolov5-infer](notebooks/votes_03_h053473666-siim-cov19-efnb7-yolov5-infer/siim-cov19-efnb7-yolov5-infer.ipynb)
- [votes_04_sreevishnudamodaran-siim-effnetv2-l-cascadercnn-mmdetection-infer](notebooks/votes_04_sreevishnudamodaran-siim-effnetv2-l-cascadercnn-mmdetection-infer/siim-effnetv2-l-cascadercnn-mmdetection-infer.ipynb)
- [votes_05_h053473666-siim-covid19-efnb7-train-study](notebooks/votes_05_h053473666-siim-covid19-efnb7-train-study/siim-covid19-efnb7-train-study.ipynb)
- [votes_06_pvtien96-siim-cov19-efnb7-yolov5-infer](notebooks/votes_06_pvtien96-siim-cov19-efnb7-yolov5-infer/siim-cov19-efnb7-yolov5-infer.ipynb)
- [votes_07_h053473666-siim-cov19-yolov5-train](notebooks/votes_07_h053473666-siim-cov19-yolov5-train/siim-cov19-yolov5-train.ipynb)
- [votes_08_andradaolteanu-siim-covid-19-box-detect-dcm-metadata](notebooks/votes_08_andradaolteanu-siim-covid-19-box-detect-dcm-metadata/siim-covid-19-box-detect-dcm-metadata.ipynb)
- [votes_09_xhlulu-siim-covid-19-convert-to-jpg-256px](notebooks/votes_09_xhlulu-siim-covid-19-convert-to-jpg-256px/siim-covid-19-convert-to-jpg-256px.ipynb)
- [votes_10_piantic-train-siim-covid-19-detection-fasterrcnn](notebooks/votes_10_piantic-train-siim-covid-19-detection-fasterrcnn/train-siim-covid-19-detection-fasterrcnn.ipynb)

The community's top-voted notebooks focus heavily on medical imaging preprocessing, particularly DICOM header inspection, VOI LUT application, and monochrome correction to standardize pixel intensities. They establish robust baselines using architectures like EfficientNet-B7, YOLOv5, and Faster R-CNN, while emphasizing study-level data leakage prevention through GroupKFold and stratified splits. Advanced workflows frequently combine study-level classification with image-level object detection, leveraging multi-model ensembling and custom submission formatting to meet competition requirements.
