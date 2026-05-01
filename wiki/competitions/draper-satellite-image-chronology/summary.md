# Draper Satellite Image Chronology (2016)

**Modality:** image · **Task:** forecasting · **Metric:** other · **Domain:** remote_sensing · **Prize:** $75,000 · **Teams:** 399

The competition required establishing the correct chronological sequence of satellite imagery. Winning solutions utilized diverse methods, ranging from manual pipelines incorporating geographic and shadow analysis to automated machine learning workflows using keypoint detection and graph-based clustering. The most critical technical insight was that robust geometric registration and careful feature engineering often provided superior performance compared to complex, end-to-end modeling.

---

**Tags:** [image](../../by_modality/image.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [remote_sensing](../../by_domain/remote_sensing.md) · [2016](../../by_year/2016.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_xx_21931](solutions/rank_xx_21931/solution.md)

This competition focused on establishing the chronological order of satellite imagery, with winning approaches diverging sharply in methodology. Top solutions ranged from a purely manual pipeline leveraging geographic splitting, shadow analysis, and visual overlaps to an automated machine learning workflow utilizing keypoint detection, graph-based clustering, and gradient boosting for temporal regression. The results underscored that both rigorous heuristic reasoning and carefully engineered feature extraction could successfully resolve temporal ordering challenges.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_03_yourwanghao-align-images](notebooks/votes_03_yourwanghao-align-images/align-images.ipynb)
- [votes_07_viswatejag-image-stiching-using-deeplearning](notebooks/votes_07_viswatejag-image-stiching-using-deeplearning/image-stiching-using-deeplearning.ipynb)
- [votes_10_wcukierski-plot-images](notebooks/votes_10_wcukierski-plot-images/plot-images.ipynb)

The community's top-voted notebooks primarily focus on classical computer vision pipelines for image alignment and stitching using OpenCV feature detectors (BRISK, ORB, AKAZE) and homography estimation, alongside practical utility scripts for baseline validation and dataset inspection. A few entries highlight the importance of testing trivial, hardcoded submissions to establish realistic performance baselines, while others emphasize visual EDA and parameter tuning for feature extraction speed. Collectively, they demonstrate that robust geometric registration and careful baseline testing often outperform complex modeling in this competition.
