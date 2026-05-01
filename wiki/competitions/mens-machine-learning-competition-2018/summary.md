# Google Cloud & NCAA® ML Competition 2018-Men's (2018)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** sports_analytics · **Prize:** $50,000 · **Teams:** 933

This competition involved predicting the outcomes of the NCAA Men's Basketball Tournament using tabular sports analytics data. Winning approaches heavily relied on advanced feature engineering, incorporating dynamic rating systems like Elo or TrueSkill alongside pace-adjusted metrics such as PIE. The most critical technical insight was treating the problem as a time-series prediction, requiring careful handling of temporal data splits and deriving matchup-specific features to maximize predictive accuracy.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_juliaelliott-basic-starter-kernel-ncaa-men-s-dataset](notebooks/votes_01_juliaelliott-basic-starter-kernel-ncaa-men-s-dataset/basic-starter-kernel-ncaa-men-s-dataset.ipynb)
- [votes_03_lpkirwin-fivethirtyeight-elo-ratings](notebooks/votes_03_lpkirwin-fivethirtyeight-elo-ratings/fivethirtyeight-elo-ratings.ipynb)
- [votes_04_lnatml-feature-engineering-with-advanced-stats](notebooks/votes_04_lnatml-feature-engineering-with-advanced-stats/feature-engineering-with-advanced-stats.ipynb)
- [votes_05_eaturner-logistics-and-basic-stats-lb-public-0-046](notebooks/votes_05_eaturner-logistics-and-basic-stats-lb-public-0-046/logistics-and-basic-stats-lb-public-0-046.ipynb)
- [votes_07_dicksonchin93-collaborative-filtering](notebooks/votes_07_dicksonchin93-collaborative-filtering/collaborative-filtering.ipynb)
- [votes_09_mbkinaci-tidying-data-xgboost-feature-importance](notebooks/votes_09_mbkinaci-tidying-data-xgboost-feature-importance/tidying-data-xgboost-feature-importance.ipynb)
- [votes_10_virtonos-advanced-basketball-analytics](notebooks/votes_10_virtonos-advanced-basketball-analytics/advanced-basketball-analytics.ipynb)

Top Kaggle notebooks for the NCAA March Madness competition focus on establishing robust baselines using seed differentials and dynamic rating systems like Elo and TrueSkill, while heavily emphasizing feature engineering with pace-adjusted advanced analytics such as PIE and Four Factors. The community employs diverse modeling strategies ranging from logistic regression and XGBoost to collaborative filtering embeddings, consistently prioritizing temporal data splits, handling edge cases like undefeated teams, and deriving matchup features from aggregated team statistics to maximize predictive performance.
