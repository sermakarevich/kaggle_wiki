# NFL Health & Safety - Helmet Assignment (2021)

**Modality:** video · **Task:** detection · **Metric:** other · **Domain:** sports_health · **Prize:** $100,000 · **Teams:** 825

The competition required tracking and assigning specific player helmets within video footage, demanding robust detection and temporal consistency. Winning solutions utilized multi-stage pipelines combining YOLOv5 for detection with advanced linear assignment algorithms like ICP for spatial alignment. The most critical technical insight was the implementation of sophisticated post-processing strategies, such as matrix-level ensembling and gravity-feature cost scaling, to stabilize assignments and mitigate overfitting.

---

**Tags:** [video](../../by_modality/video.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [sports_health](../../by_domain/sports_health.md) · [2021](../../by_year/2021.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_21](solutions/rank_21/solution.md)
- [rank_25](solutions/rank_25/solution.md)

This competition focused on tracking and assigning player helmets in football video footage, requiring robust detection, geometric mapping, and temporal consistency across frames. Winning approaches universally adopted multi-stage pipelines that decoupled helmet detection from label assignment, heavily leveraging YOLOv5 variants for detection and advanced linear assignment algorithms (like the Hungarian algorithm and ICP) for spatial alignment. Success hinged on sophisticated post-processing strategies, including matrix-level ensembling, gravity-feature cost scaling, and dual-validation frameworks to mitigate public leaderboard overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jianghanhan-tuning-deepsort-helmet-mapping-high-score](notebooks/votes_01_jianghanhan-tuning-deepsort-helmet-mapping-high-score/tuning-deepsort-helmet-mapping-high-score.ipynb)
- [votes_02_robikscube-nfl-helmet-assignment-getting-started-guide](notebooks/votes_02_robikscube-nfl-helmet-assignment-getting-started-guide/nfl-helmet-assignment-getting-started-guide.ipynb)
- [votes_03_its7171-nfl-baseline-simple-helmet-mapping](notebooks/votes_03_its7171-nfl-baseline-simple-helmet-mapping/nfl-baseline-simple-helmet-mapping.ipynb)
- [votes_04_firefliesqn-tuning-deepsort-helmet-mapping](notebooks/votes_04_firefliesqn-tuning-deepsort-helmet-mapping/tuning-deepsort-helmet-mapping.ipynb)
- [votes_05_robikscube-helper-code-helmet-mapping-deepsort](notebooks/votes_05_robikscube-helper-code-helmet-mapping-deepsort/helper-code-helmet-mapping-deepsort.ipynb)
- [votes_06_kmat2019-nfl-1stplace-inference](notebooks/votes_06_kmat2019-nfl-1stplace-inference/nfl-1stplace-inference.ipynb)
- [votes_07_pvtien96-tuning-deepsort-helmet-mapping-plus](notebooks/votes_07_pvtien96-tuning-deepsort-helmet-mapping-plus/tuning-deepsort-helmet-mapping-plus.ipynb)
- [votes_08_s903124-nfl-helmet-with-yolov5-deepsort-starter](notebooks/votes_08_s903124-nfl-helmet-with-yolov5-deepsort-starter/nfl-helmet-with-yolov5-deepsort-starter.ipynb)
- [votes_09_ayuraj-train-nfl-extra-images-yolov5-with-w-b](notebooks/votes_09_ayuraj-train-nfl-extra-images-yolov5-with-w-b/train-nfl-extra-images-yolov5-with-w-b.ipynb)
- [votes_10_adityasharma01-aditya-s-submission-in-tuning](notebooks/votes_10_adityasharma01-aditya-s-submission-in-tuning/aditya-s-submission-in-tuning.ipynb)

The community's top-voted notebooks primarily focus on establishing robust spatial baselines and refining them through temporal object tracking, with DeepSORT being the dominant architecture for label smoothing. Contributors extensively address data synchronization challenges between sparse tracking timestamps and dense video frames, alongside coordinate rotation and normalization to handle varying camera perspectives. Several notebooks also explore supplementary detection training with YOLOv5, dynamic team feature interpolation, and post-processing techniques like majority voting and ICP registration to stabilize noisy helmet assignments.
