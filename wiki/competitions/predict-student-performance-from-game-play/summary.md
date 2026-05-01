# Predict Student Performance from Game Play (2023)

**Modality:** tabular · **Task:** classification · **Metric:** f1 · **Domain:** education · **Prize:** $55,000 · **Teams:** 2,051

This competition required predicting student educational performance using raw game session logs and interaction data. Winning solutions combined gradient boosting models with custom neural networks, emphasizing the extraction of temporal features like session duration and event time deltas. Success was driven less by model complexity and more by rigorous feature engineering, efficient memory optimization, and robust cross-validation techniques.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [education](../../by_domain/education.md) · [2023](../../by_year/2023.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)

This competition focused on predicting user performance in an educational game environment using raw session logs and interaction data. Winning approaches predominantly combined gradient boosting models (XGBoost, LightGBM, CatBoost) with custom neural networks, heavily leveraging temporal features like session duration and time deltas between events. Success hinged on rigorous cross-validation, strategic data augmentation, and careful inference optimization rather than complex architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gusthema-student-performance-w-tensorflow-decision-forests](notebooks/votes_01_gusthema-student-performance-w-tensorflow-decision-forests/student-performance-w-tensorflow-decision-forests.ipynb)
- [votes_02_cdeotte-xgboost-baseline-0-680](notebooks/votes_02_cdeotte-xgboost-baseline-0-680/xgboost-baseline-0-680.ipynb)
- [votes_03_leehomhuang-2023-psp-catboost-baseline-inference](notebooks/votes_03_leehomhuang-2023-psp-catboost-baseline-inference/2023-psp-catboost-baseline-inference.ipynb)
- [votes_04_vadimkamaev-catboost-new](notebooks/votes_04_vadimkamaev-catboost-new/catboost-new.ipynb)
- [votes_05_pourchot-simple-xgb](notebooks/votes_05_pourchot-simple-xgb/simple-xgb.ipynb)
- [votes_06_thelastsmilodon-catboost-xgb-mlp](notebooks/votes_06_thelastsmilodon-catboost-xgb-mlp/catboost-xgb-mlp.ipynb)
- [votes_07_vadimkamaev-catboost](notebooks/votes_07_vadimkamaev-catboost/catboost.ipynb)
- [votes_08_danielphalen-speed-improve-catboost-baseline-inference](notebooks/votes_08_danielphalen-speed-improve-catboost-baseline-inference/speed-improve-catboost-baseline-inference.ipynb)
- [votes_09_cdeotte-game-room-click-eda](notebooks/votes_09_cdeotte-game-room-click-eda/game-room-click-eda.ipynb)
- [votes_10_takanashihumbert-magic-bingo-inference-part-lb-0-687](notebooks/votes_10_takanashihumbert-magic-bingo-inference-part-lb-0-687/magic-bingo-inference-part-lb-0-687.ipynb)

The top-voted notebooks primarily establish efficient baselines for predicting student performance and game interaction using tree-based models like CatBoost, XGBoost, and Gradient Boosted Trees. They emphasize heavy session-level feature engineering, memory optimization techniques (Polars, chunking, dtype downcasting), and threshold tuning to handle class imbalance. A few notebooks also explore spatial EDA for clickstream coordinates and demonstrate production-ready inference pipelines optimized for competition environments.
