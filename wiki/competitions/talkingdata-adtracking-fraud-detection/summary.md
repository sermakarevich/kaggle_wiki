# TalkingData AdTracking Fraud Detection Challenge (2018)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** fraud_detection · **Prize:** $25,000 · **Teams:** 3,943

This competition involved classifying ad tracking fraud using massive, highly imbalanced clickstream data. Winning solutions required rigorous temporal validation and advanced feature engineering, focusing on time deltas, group-wise aggregations, and embeddings. The most critical technical insight was the necessity of combining multiple gradient boosting and neural network models via advanced ensembling to maximize generalization on such complex, imbalanced tabular data.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [fraud_detection](../../by_domain/fraud_detection.md) · [2018](../../by_year/2018.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_56268](solutions/rank_xx_56268/solution.md)
- [rank_xx_56283](solutions/rank_xx_56283/solution.md)

This competition focused on ad tracking fraud detection using highly imbalanced, large-scale clickstream data. Winning approaches consistently prioritized rigorous temporal validation schemes, extensive feature engineering (particularly time deltas, aggregations, and matrix factorization embeddings), and strategic negative sampling to manage computational constraints. Successful pipelines typically combined multiple LightGBM and neural network models via advanced ensembling techniques like restacking or rank-based averaging to maximize generalization and leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_yuliagm-talkingdata-eda-plus-time-patterns](notebooks/votes_01_yuliagm-talkingdata-eda-plus-time-patterns/talkingdata-eda-plus-time-patterns.ipynb)
- [votes_02_yuliagm-how-to-work-with-big-datasets-on-16g-ram-dask](notebooks/votes_02_yuliagm-how-to-work-with-big-datasets-on-16g-ram-dask/how-to-work-with-big-datasets-on-16g-ram-dask.ipynb)
- [votes_03_nanomathias-feature-engineering-importance-testing](notebooks/votes_03_nanomathias-feature-engineering-importance-testing/feature-engineering-importance-testing.ipynb)
- [votes_10_anokas-talkingdata-adtracking-eda](notebooks/votes_10_anokas-talkingdata-adtracking-eda/talkingdata-adtracking-eda.ipynb)

The top-voted notebooks collectively emphasize memory-efficient data handling and rigorous exploratory analysis of extreme class imbalance and high-cardinality categorical features. Baseline modeling dominates the community's approach, with practitioners favoring gradient boosting frameworks like XGBoost and LightGBM, alongside online learning (FM_FTRL) and custom multi-input Keras embedding networks. Feature engineering strategies consistently revolve around temporal pattern extraction, group-wise aggregations, confidence-weighted attribution rates, and strategic dtype casting to manage massive tabular datasets.
