# Google Smartphone Decimeter Challenge (2021)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** geospatial_positioning · **Prize:** $10,000 · **Teams:** 810

The challenge required estimating precise indoor/outdoor trajectories from noisy smartphone GNSS logs. Winning solutions prioritized physics-informed optimization, mathematical smoothing, and joint trajectory optimization using constraints like accumulated delta range (ADR). The most critical insight was that rigorous post-processing, state-based gating for cycle slips, and careful handling of satellite geometry outweighed complex machine learning architectures.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [geospatial_positioning](../../by_domain/geospatial_positioning.md) · [2021](../../by_year/2021.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_xx_244752](solutions/rank_xx_244752/solution.md)

The Google Smartphone Decimeter Challenge focused on estimating precise indoor/outdoor trajectories from noisy smartphone GNSS logs, where winning approaches largely bypassed traditional machine learning in favor of physics-informed optimization, mathematical smoothing, and rigorous post-processing. Top solutions leveraged accumulated delta range (ADR) for velocity constraints, switchable constraints or quadratic programming for joint trajectory optimization, and extensive outlier rejection to mitigate urban multipath and receiver noise. The competition highlighted that careful handling of satellite geometry, state-based gating for cycle slips, and local validation strategies were more critical than complex model architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_nayuts-let-s-visualize-dataset-to-understand](notebooks/votes_01_nayuts-let-s-visualize-dataset-to-understand/let-s-visualize-dataset-to-understand.ipynb)
- [votes_02_t88take-gsdc-phones-mean-prediction](notebooks/votes_02_t88take-gsdc-phones-mean-prediction/gsdc-phones-mean-prediction.ipynb)
- [votes_03_emaerthin-demonstration-of-the-kalman-filter](notebooks/votes_03_emaerthin-demonstration-of-the-kalman-filter/demonstration-of-the-kalman-filter.ipynb)
- [votes_04_jeongyoonlee-google-smartphone-decimeter-eda-keras-tpu](notebooks/votes_04_jeongyoonlee-google-smartphone-decimeter-eda-keras-tpu/google-smartphone-decimeter-eda-keras-tpu.ipynb)
- [votes_05_alvinai9603-predict-next-point-with-the-imu-data](notebooks/votes_05_alvinai9603-predict-next-point-with-the-imu-data/predict-next-point-with-the-imu-data.ipynb)
- [votes_06_somayyehgholami-gsdc-smart-ensembling](notebooks/votes_06_somayyehgholami-gsdc-smart-ensembling/gsdc-smart-ensembling.ipynb)
- [votes_07_dehokanta-baseline-post-processing-by-outlier-correction](notebooks/votes_07_dehokanta-baseline-post-processing-by-outlier-correction/baseline-post-processing-by-outlier-correction.ipynb)
- [votes_08_bpetrb-adaptive-gauss-phone-mean](notebooks/votes_08_bpetrb-adaptive-gauss-phone-mean/adaptive-gauss-phone-mean.ipynb)
- [votes_09_kuto0633-road-detection-and-creating-grid-points](notebooks/votes_09_kuto0633-road-detection-and-creating-grid-points/road-detection-and-creating-grid-points.ipynb)
- [votes_10_rtombs-gsdc-blend](notebooks/votes_10_rtombs-gsdc-blend/gsdc-blend.ipynb)

The community's top-voted notebooks for the Google Smartphone Decimeter Challenge primarily focus on exploratory data analysis, baseline GPS smoothing, and leveraging raw GNSS/IMU sensor logs for feature engineering. Contributors frequently employ classical filtering techniques like Kalman smoothing and outlier rejection alongside machine learning models such as LightGBM and Keras neural networks to predict coordinate residuals. Post-processing and ensembling strategies, including adaptive Gaussian smoothing and ECEF-based coordinate blending, are widely used to refine submissions and boost leaderboard scores without retraining.
