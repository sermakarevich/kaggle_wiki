# NFL 1st and Future - Impact Detection (2020)

**Modality:** video · **Task:** detection · **Metric:** other · **Domain:** american_football · **Prize:** $75,000 · **Teams:** 459

This competition focused on detecting helmet impacts in NFL video using multimodal video and tracking data. Winning approaches utilized robust object detection architectures like EfficientDet-D5 and Faster R-CNN, complemented by extensive data exploration. The most critical technical insight was leveraging cross-view consistency filtering and advanced post-processing techniques to significantly improve detection robustness and minimize false positives.

---

**Tags:** [video](../../by_modality/video.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [american_football](../../by_domain/american_football.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md)

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_its7171-2class-object-detection-training](notebooks/votes_01_its7171-2class-object-detection-training/2class-object-detection-training.ipynb)
- [votes_02_artkulak-both-zones-2class-object-detection-strict-filter](notebooks/votes_02_artkulak-both-zones-2class-object-detection-strict-filter/both-zones-2class-object-detection-strict-filter.ipynb)
- [votes_03_its7171-2class-object-detection-inference](notebooks/votes_03_its7171-2class-object-detection-inference/2class-object-detection-inference.ipynb)
- [votes_04_daigohirooka-optical-flow-estimation-using-raft](notebooks/votes_04_daigohirooka-optical-flow-estimation-using-raft/optical-flow-estimation-using-raft.ipynb)
- [votes_05_samhuddleston-nfl-1st-and-future-getting-started](notebooks/votes_05_samhuddleston-nfl-1st-and-future-getting-started/nfl-1st-and-future-getting-started.ipynb)
- [votes_06_artkulak-2class-object-detection-inference-with-filtering](notebooks/votes_06_artkulak-2class-object-detection-inference-with-filtering/2class-object-detection-inference-with-filtering.ipynb)
- [votes_07_utkarshxy-object-detection-with-yolo-complete-theory-5mins](notebooks/votes_07_utkarshxy-object-detection-with-yolo-complete-theory-5mins/object-detection-with-yolo-complete-theory-5mins.ipynb)
- [votes_08_nvnnghia-evaluation-metrics](notebooks/votes_08_nvnnghia-evaluation-metrics/evaluation-metrics.ipynb)
- [votes_09_glebkum-helmets-detection-faster-r-cnn](notebooks/votes_09_glebkum-helmets-detection-faster-r-cnn/helmets-detection-faster-r-cnn.ipynb)
- [votes_10_robikscube-nfl-impact-detection-eda](notebooks/votes_10_robikscube-nfl-impact-detection-eda/nfl-impact-detection-eda.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baselines for NFL helmet impact detection using architectures like EfficientDet-D5 and Faster R-CNN, alongside comprehensive EDA of the competition's multimodal video and tracking data. Several contributors emphasize practical inference pipelines that leverage cross-view consistency filtering and post-processing to reduce false positives, while others explore advanced motion analysis with RAFT and custom evaluation metrics using Hungarian matching. Together, these works provide a complete toolkit ranging from foundational data exploration and transfer learning to specialized test-time adjustments and theoretical object detection overviews.
