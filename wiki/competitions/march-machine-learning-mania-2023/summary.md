# March Machine Learning Mania 2023 (2023)

**Modality:** tabular · **Task:** forecasting · **Metric:** mse · **Domain:** sports · **Prize:** $50,000 · **Teams:** 1,033

This competition required forecasting NCAA basketball tournament outcomes using historical team statistics and seed metrics. Winning solutions combine time-aware feature engineering, such as rolling window aggregations and neutral-site adjustments, with gradient boosting models. The single most critical technical insight is rigorous temporal cross-validation and post-processing calibration to prevent data leakage and accurately model win probabilities.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [mse](../../by_metric/mse.md) · [sports](../../by_domain/sports.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_xx_388102](solutions/rank_xx_388102/solution.md)
- [rank_xx_389911](solutions/rank_xx_389911/solution.md)

This competition focuses on predicting NCAA basketball tournament outcomes by leveraging historical team statistics, seed metrics, and conference effects. Winning approaches generally combine time-aware feature engineering—such as rolling window aggregations and neutral-site adjustments—with either robust gradient boosting baselines or automated machine learning pipelines. Success heavily depends on preventing data leakage, managing numerical stability, and calibrating win probabilities against point differentials.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_theoviel-it-s-that-time-of-the-year-again](notebooks/votes_01_theoviel-it-s-that-time-of-the-year-again/it-s-that-time-of-the-year-again.ipynb)
- [votes_02_rustyb-paris-madness-2023](notebooks/votes_02_rustyb-paris-madness-2023/paris-madness-2023.ipynb)
- [votes_03_benjenkins96-deep-learning-techniques-to-predict-march-madness](notebooks/votes_03_benjenkins96-deep-learning-techniques-to-predict-march-madness/deep-learning-techniques-to-predict-march-madness.ipynb)
- [votes_04_takuji-march-mania-2025-tutorial-japanese](notebooks/votes_04_takuji-march-mania-2025-tutorial-japanese/march-mania-2025-tutorial-japanese.ipynb)
- [votes_05_toshimelonhead-ncaa-march-madness-sabermetric-spin-v2](notebooks/votes_05_toshimelonhead-ncaa-march-madness-sabermetric-spin-v2/ncaa-march-madness-sabermetric-spin-v2.ipynb)
- [votes_06_rsa013-marchmadness-bracket-simulator](notebooks/votes_06_rsa013-marchmadness-bracket-simulator/marchmadness-bracket-simulator.ipynb)
- [votes_07_benjenkins96-march-mania-finding-the-signal-before-the-buzzer](notebooks/votes_07_benjenkins96-march-mania-finding-the-signal-before-the-buzzer/march-mania-finding-the-signal-before-the-buzzer.ipynb)
- [votes_08_tihonby-march-madness-3th-place-solution](notebooks/votes_08_tihonby-march-madness-3th-place-solution/march-madness-3th-place-solution.ipynb)
- [votes_09_verracodeguacas-xgboost-men-2023](notebooks/votes_09_verracodeguacas-xgboost-men-2023/xgboost-men-2023.ipynb)

The community's top-voted notebooks primarily focus on building robust baselines and tutorials for NCAA March Madness prediction, emphasizing temporal cross-validation to prevent data leakage and engineering team-level and matchup features from historical box scores and seeds. Contributors widely adopt gradient boosting models (XGBoost, LightGBM), neural networks, and linear classifiers, often paired with custom loss functions like Cauchy or Brier score. Post-processing techniques such as spline calibration, probability clipping, and seed-based deterministic overrides are consistently highlighted as critical for improving tournament bracket accuracy.
