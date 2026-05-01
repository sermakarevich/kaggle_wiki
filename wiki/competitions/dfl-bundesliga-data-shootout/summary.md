# DFL - Bundesliga Data Shootout (2022)

**Modality:** video · **Task:** detection · **Metric:** other · **Domain:** sports_football · **Prize:** $25,000 · **Teams:** 530

This competition required video event classification in football, challenging participants to detect specific actions within video streams. Winning solutions utilized advanced architectures, ranging from explicit multi-stage tracking pipelines to efficient single-stage 2.5D/3D models. The critical technical insight was the necessity of robust temporal feature extraction, such as optical flow and frame stacking, combined with sophisticated post-processing and ensembling to accurately convert frame-level predictions into event-level detections.

---

**Tags:** [video](../../by_modality/video.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [sports_football](../../by_domain/sports_football.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_16](solutions/rank_16/solution.md)
- [rank_xx_359855](solutions/rank_xx_359855/solution.md)

This competition focused on video event classification, where top solutions diverged between explicit multi-stage tracking pipelines and efficient single-stage 2.5D/3D architectures. Winning approaches heavily leveraged temporal feature extraction (e.g., frame stacking, optical flow, and frame differencing) alongside robust post-processing and ensembling strategies to overcome class imbalance and inference bottlenecks.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_laeyoung-dfl-notebook-sponsored-by-aindao](notebooks/votes_01_laeyoung-dfl-notebook-sponsored-by-aindao/dfl-notebook-sponsored-by-aindao.ipynb)
- [votes_02_its7171-dfl-benchmark-inference](notebooks/votes_02_its7171-dfl-benchmark-inference/dfl-benchmark-inference.ipynb)
- [votes_03_ihelon-bundesliga-data-shootout-eda](notebooks/votes_03_ihelon-bundesliga-data-shootout-eda/bundesliga-data-shootout-eda.ipynb)
- [votes_04_its7171-dfl-benchmark-training](notebooks/votes_04_its7171-dfl-benchmark-training/dfl-benchmark-training.ipynb)
- [votes_05_jobayerhossain-yolov7-explanation-and-implementation-from-scratch](notebooks/votes_05_jobayerhossain-yolov7-explanation-and-implementation-from-scratch/yolov7-explanation-and-implementation-from-scratch.ipynb)
- [votes_06_shinmurashinmura-dfl-yolov5-ball-detection](notebooks/votes_06_shinmurashinmura-dfl-yolov5-ball-detection/dfl-yolov5-ball-detection.ipynb)
- [votes_07_assign-dfl-tito-tta](notebooks/votes_07_assign-dfl-tito-tta/dfl-tito-tta.ipynb)
- [votes_08_its7171-yolov7-demo-with-dfl](notebooks/votes_08_its7171-yolov7-demo-with-dfl/yolov7-demo-with-dfl.ipynb)
- [votes_09_ryanholbrook-competition-metric-dfl-event-detection-ap](notebooks/votes_09_ryanholbrook-competition-metric-dfl-event-detection-ap/competition-metric-dfl-event-detection-ap.ipynb)
- [votes_10_kmizunoster-dfl-benchmark-inference-tta-fix-label-error](notebooks/votes_10_kmizunoster-dfl-benchmark-inference-tta-fix-label-error/dfl-benchmark-inference-tta-fix-label-error.ipynb)

The top-voted notebooks collectively explore the DFL Bundesliga Data Shootout through exploratory data analysis, frame-level classification baselines, and robust inference pipelines. They heavily feature pretrained vision architectures like EfficientNet-B5 and YOLOv7 variants, alongside custom implementations of the competition's tolerance-based Average Precision metric. Common techniques include video frame extraction, test-time augmentation, rolling probability smoothing, and ranking-based post-processing to bridge frame-level outputs to event-level detections.
