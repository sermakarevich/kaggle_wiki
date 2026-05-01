# 1st and Future - Player Contact Detection (2022)

**Modality:** multimodal · **Task:** classification · **Metric:** other · **Domain:** sports_analytics · **Prize:** $100,000 · **Teams:** 939

This competition required classifying NFL player contacts using multimodal data combining video frames and high-frequency tracking data. Winning solutions utilized hybrid two-stage pipelines, combining CNNs or U-Nets for visual feature extraction with gradient boosting models for temporal and tabular data aggregation. The most critical technical insight was the robust fusion of engineered spatial-temporal features derived from specialized tracking data encoding alongside visual embeddings.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_14](solutions/rank_14/solution.md)

This competition focused on detecting NFL player contacts using multi-view video frames and high-frequency tracking data. Winning approaches predominantly employed hybrid two-stage pipelines that combine 2D/3D CNNs or U-Nets for visual feature extraction with gradient boosting models (XGBoost/LightGBM) for tabular tracking and temporal aggregation. Key success factors included innovative tracking data encoding (uint8 channels, simulated bird's-eye-view circles), robust spatial-temporal feature engineering, and strategic ensembling across diverse backbones and validation folds.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_royalacecat-lb-0-671-2-5d-cnn-baseline-more-tta-trick](notebooks/votes_01_royalacecat-lb-0-671-2-5d-cnn-baseline-more-tta-trick/lb-0-671-2-5d-cnn-baseline-more-tta-trick.ipynb)
- [votes_02_zzy990106-nfl-2-5d-cnn-baseline-inference](notebooks/votes_02_zzy990106-nfl-2-5d-cnn-baseline-inference/nfl-2-5d-cnn-baseline-inference.ipynb)
- [votes_03_robikscube-nfl-player-contact-detection-getting-started](notebooks/votes_03_robikscube-nfl-player-contact-detection-getting-started/nfl-player-contact-detection-getting-started.ipynb)
- [votes_04_royalacecat-nfl-2-5d-cnn](notebooks/votes_04_royalacecat-nfl-2-5d-cnn/nfl-2-5d-cnn.ipynb)
- [votes_05_royalacecat-training-nfl-2-5d-cnn-lb-0-671-with-tta](notebooks/votes_05_royalacecat-training-nfl-2-5d-cnn-lb-0-671-with-tta/training-nfl-2-5d-cnn-lb-0-671-with-tta.ipynb)
- [votes_06_ahmedelfazouan-nfl-player-contact-detection-helmet-track-ftrs](notebooks/votes_06_ahmedelfazouan-nfl-player-contact-detection-helmet-track-ftrs/nfl-player-contact-detection-helmet-track-ftrs.ipynb)
- [votes_07_columbia2131-nfl-player-contact-detection-simple-xgb-baseline](notebooks/votes_07_columbia2131-nfl-player-contact-detection-simple-xgb-baseline/nfl-player-contact-detection-simple-xgb-baseline.ipynb)
- [votes_08_samir95-nfl-players-instance-segmentation-yolov7](notebooks/votes_08_samir95-nfl-players-instance-segmentation-yolov7/nfl-players-instance-segmentation-yolov7.ipynb)
- [votes_09_dariussingh-nfl-yolov8-object-detection-and-segmentation](notebooks/votes_09_dariussingh-nfl-yolov8-object-detection-and-segmentation/nfl-yolov8-object-detection-and-segmentation.ipynb)
- [votes_10_stgkrtua-nfl-i-am-learing-polars-w-lgb](notebooks/votes_10_stgkrtua-nfl-i-am-learing-polars-w-lgb/nfl-i-am-learing-polars-w-lgb.ipynb)

The community's top-voted notebooks primarily establish tabular and 2.5D CNN baselines that fuse asynchronous video frames with player tracking metadata. They emphasize spatial feature engineering (inter-player distance, bounding box alignment), robust cross-validation strategies, and threshold optimization using domain-specific metrics like MCC. Several notebooks also explore advanced computer vision pipelines, including YOLO-based instance segmentation and Polars-accelerated data manipulation, to streamline preprocessing and inference workflows.
