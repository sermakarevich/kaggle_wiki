# TensorFlow - Help Protect the Great Barrier Reef  (2021)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** marine_conservation · **Prize:** $150,000 · **Teams:** 2,025

This competition required object detection of marine organisms, such as crown-of-thorns starfish, in challenging, potentially underwater image environments. Winning solutions utilized ensemble detection models (like YOLO variants) combined with custom tracking and advanced post-processing techniques to stabilize predictions. The most critical technical insight was the necessity of high-resolution inference and robust cross-validation strategies, such as GroupKFold, to prevent temporal data leakage.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [marine_conservation](../../by_domain/marine_conservation.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_69](solutions/rank_69/solution.md)
- [rank_xx_289999](solutions/rank_xx_289999/solution.md)
- [rank_xx_290757](solutions/rank_xx_290757/solution.md)
- [rank_xx_300638](solutions/rank_xx_300638/solution.md)

This competition centered on object detection in challenging, likely underwater or video-based environments, where winning approaches heavily prioritized high-resolution inference, rigorous cross-validation alignment, and advanced post-processing. Top solutions consistently combined ensemble detection models with custom tracking, IoU-based filtering, and confidence thresholding to bridge the gap between local validation and public/private leaderboards.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_awsaf49-great-barrier-reef-yolov5-train](notebooks/votes_01_awsaf49-great-barrier-reef-yolov5-train/great-barrier-reef-yolov5-train.ipynb)
- [votes_02_awsaf49-great-barrier-reef-yolov5-infer](notebooks/votes_02_awsaf49-great-barrier-reef-yolov5-infer/great-barrier-reef-yolov5-infer.ipynb)
- [votes_03_remekkinas-yolox-training-pipeline-cots-dataset-lb-0-507](notebooks/votes_03_remekkinas-yolox-training-pipeline-cots-dataset-lb-0-507/yolox-training-pipeline-cots-dataset-lb-0-507.ipynb)
- [votes_04_parapapapam-yolox-inference-tracking-on-cots-lb-0-539](notebooks/votes_04_parapapapam-yolox-inference-tracking-on-cots-lb-0-539/yolox-inference-tracking-on-cots-lb-0-539.ipynb)
- [votes_05_remekkinas-yolox-inference-on-kaggle-for-cots-lb-0-507](notebooks/votes_05_remekkinas-yolox-inference-on-kaggle-for-cots-lb-0-507/yolox-inference-on-kaggle-for-cots-lb-0-507.ipynb)
- [votes_06_freshair1996-leon-v5-infer-2-0](notebooks/votes_06_freshair1996-leon-v5-infer-2-0/leon-v5-infer-2-0.ipynb)
- [votes_07_steamedsheep-yolov5-is-all-you-need](notebooks/votes_07_steamedsheep-yolov5-is-all-you-need/yolov5-is-all-you-need.ipynb)
- [votes_08_shigengtian-yolov5-is-all-you-need-and-tracking](notebooks/votes_08_shigengtian-yolov5-is-all-you-need-and-tracking/yolov5-is-all-you-need-and-tracking.ipynb)
- [votes_09_calvchen-reef-v4-1-pb-0-650](notebooks/votes_09_calvchen-reef-v4-1-pb-0-650/reef-v4-1-pb-0-650.ipynb)
- [votes_10_soumya9977-learning-to-sea-underwater-img-enhancement-eda](notebooks/votes_10_soumya9977-learning-to-sea-underwater-img-enhancement-eda/learning-to-sea-underwater-img-enhancement-eda.ipynb)

The community's top notebooks primarily focus on object detection pipelines for crown-of-thorns starfish, heavily leveraging YOLOv5 and YOLOX architectures adapted for Kaggle's time-series API and COCO submission format. Key themes include optimizing for the recall-heavy F2 metric through high-resolution inference, test-time augmentation, and temporal tracking, alongside essential data preprocessing steps like underwater image enhancement and GroupKFold validation to prevent temporal leakage.
