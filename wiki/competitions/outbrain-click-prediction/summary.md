# Outbrain Click Prediction (2016)

**Modality:** tabular · **Task:** classification · **Metric:** map · **Domain:** content_recommendation · **Prize:** $25,000 · **Teams:** 978

This competition required predicting ad click-through rates using massive, high-cardinality tabular and event data. Top solutions relied on extensive feature engineering, leveraging temporal data leakage, and employing stacked ensembles with custom Factorization Machine implementations. The critical technical insight involves managing extreme data sparsity and high dimensionality through techniques like hashing and specialized factorization models.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [content_recommendation](../../by_domain/content_recommendation.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_xx_24844](solutions/rank_xx_24844/solution.md)
- [rank_xx_26160](solutions/rank_xx_26160/solution.md)
- [rank_xx_29001](solutions/rank_xx_29001/solution.md)

The Outbrain Click Prediction competition focused on predicting ad click-through rates from massive, high-cardinality tabular and event data. Winning approaches heavily emphasized extensive feature engineering, temporal data leakage exploitation, and diverse model architectures, with top performers leveraging stacked ensembles, custom FFM implementations, and rigorous validation strategies to separate in-time and out-of-time distributions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_anokas-outbrain-eda](notebooks/votes_01_anokas-outbrain-eda/outbrain-eda.ipynb)
- [votes_02_gspmoreira-unveiling-page-views-csv-with-pyspark](notebooks/votes_02_gspmoreira-unveiling-page-views-csv-with-pyspark/unveiling-page-views-csv-with-pyspark.ipynb)
- [votes_04_andreyg-explore-user-base-by-geo](notebooks/votes_04_andreyg-explore-user-base-by-geo/explore-user-base-by-geo.ipynb)
- [votes_08_joconnor-date-exploration-and-train-test-split](notebooks/votes_08_joconnor-date-exploration-and-train-test-split/date-exploration-and-train-test-split.ipynb)

The top-voted notebooks primarily focus on foundational exploratory data analysis to uncover data sparsity, temporal splits, and geographic skew, alongside simple statistical baselines that leverage frequency smoothing and regularization. Several entries also introduce efficient modeling approaches, including a custom Keras Factorization Machine and a from-scratch FTRL-Proximal implementation, highlighting techniques like hash trick encoding and strategic data leakage to boost performance in sparse CTR tasks.
