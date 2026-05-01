# Elo Merchant Category Recommendation (2018)

**Modality:** tabular · **Task:** regression · **Metric:** rmse · **Domain:** banking · **Prize:** $50,000 · **Teams:** 4,110

This competition required predicting financial transaction outcomes using tabular data, focusing on robust feature engineering and handling outliers. Winning solutions combined extensive hand-crafted features, sequence embeddings, and target encoding, typically followed by ensembles of tree-based models and neural networks. The most critical technical insight was the necessity of carefully aligning cross-validation strategies with leaderboard performance and employing cautious post-processing to stabilize scores.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [banking](../../by_domain/banking.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_18](solutions/rank_18/solution.md)

This competition centered on predicting financial transaction outcomes using historical and new transaction data, with a strong emphasis on handling outliers and bridging the gap between cross-validation and leaderboard scores. Winning approaches consistently relied on extensive hand-crafted feature engineering, sequence embeddings, and target encoding, followed by ensembles of tree-based models, neural networks, and linear regressors. A recurring theme across top solutions was the strategic use of outlier detection, careful model blending, and a cautious approach to post-processing to avoid leaderboard shakeup.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_fabiendaniel-elo-world](notebooks/votes_01_fabiendaniel-elo-world/elo-world.ipynb)
- [votes_02_sudalairajkumar-simple-exploration-notebook-elo](notebooks/votes_02_sudalairajkumar-simple-exploration-notebook-elo/simple-exploration-notebook-elo.ipynb)
- [votes_03_chauhuynh-my-first-kernel-3-699](notebooks/votes_03_chauhuynh-my-first-kernel-3-699/my-first-kernel-3-699.ipynb)
- [votes_05_raddar-target-true-meaning-revealed](notebooks/votes_05_raddar-target-true-meaning-revealed/target-true-meaning-revealed.ipynb)
- [votes_06_waitingli-combining-your-model-with-a-model-without-outlier](notebooks/votes_06_waitingli-combining-your-model-with-a-model-without-outlier/combining-your-model-with-a-model-without-outlier.ipynb)
- [votes_07_ashishpatel26-lightgbm-goss-dart-parameter-tuning](notebooks/votes_07_ashishpatel26-lightgbm-goss-dart-parameter-tuning/lightgbm-goss-dart-parameter-tuning.ipynb)
- [votes_08_artgor-elo-eda-and-models](notebooks/votes_08_artgor-elo-eda-and-models/elo-eda-and-models.ipynb)
- [votes_09_raddar-towards-de-anonymizing-the-data-some-insights](notebooks/votes_09_raddar-towards-de-anonymizing-the-data-some-insights/towards-de-anonymizing-the-data-some-insights.ipynb)
- [votes_10_ashishpatel26-lb-3-687-truncated-mean](notebooks/votes_10_ashishpatel26-lb-3-687-truncated-mean/lb-3-687-truncated-mean.ipynb)

The top-voted notebooks for this competition predominantly focus on exploratory data analysis, time-series feature engineering, and establishing robust LightGBM baselines. They collectively demonstrate how to aggregate raw transaction logs into predictive card-level metrics, handle memory constraints, and validate cross-validation strategies that align with leaderboard performance. Advanced contributions also explore target variable reverse-engineering, outlier-aware modeling, and post-processing ensemble techniques to refine submission scores.
