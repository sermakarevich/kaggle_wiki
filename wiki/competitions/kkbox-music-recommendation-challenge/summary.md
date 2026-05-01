# WSDM - KKBox's Music Recommendation Challenge (2017)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** music_recommendation · **Prize:** $5,000 · **Teams:** 1,081

The WSDM Music Recommendation Challenge required predicting user-song interactions, shifting the focus from traditional collaborative filtering to a conversion rate prediction task. Winning solutions combined gradient boosting models with embeddings, emphasizing the use of chronological data ordering to generate future-aware features. The critical technical insight was the necessity of strict temporal validation and feature engineering to prevent data leakage.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [music_recommendation](../../by_domain/music_recommendation.md) · [2017](../../by_year/2017.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_xx_45999](solutions/rank_xx_45999/solution.md)

The WSDM Cup Music Recommendation competition focused on predicting user-song interactions, with top solutions reframing the task as a conversion rate prediction problem rather than traditional collaborative filtering. Winning approaches heavily leveraged chronological data ordering to generate future-aware features, combined gradient boosting trees (LightGBM, XGBoost, CatBoost) with neural networks and matrix factorization embeddings, and employed strict temporal validation or iterative splitting to prevent data leakage. Final submissions typically relied on weighted or averaged ensembles of these complementary model families.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_asmitavikas-feature-engineered-0-68310](notebooks/votes_01_asmitavikas-feature-engineered-0-68310/feature-engineered-0-68310.ipynb)
- [votes_02_myonin-music-recommendation-random-forest-xgboost](notebooks/votes_02_myonin-music-recommendation-random-forest-xgboost/music-recommendation-random-forest-xgboost.ipynb)
- [votes_04_kamilkk-i-have-to-say-this](notebooks/votes_04_kamilkk-i-have-to-say-this/i-have-to-say-this.ipynb)
- [votes_05_vinnsvinay-introduction-to-boosting-using-lgbm-lb-0-68357](notebooks/votes_05_vinnsvinay-introduction-to-boosting-using-lgbm-lb-0-68357/introduction-to-boosting-using-lgbm-lb-0-68357.ipynb)
- [votes_06_rohandx1996-recommendation-system-with-83-accuracy-lgbm](notebooks/votes_06_rohandx1996-recommendation-system-with-83-accuracy-lgbm/recommendation-system-with-83-accuracy-lgbm.ipynb)
- [votes_07_kunstmord-exploring-the-songs](notebooks/votes_07_kunstmord-exploring-the-songs/exploring-the-songs.ipynb)
- [votes_09_terminate9298-music-recommandation-system](notebooks/votes_09_terminate9298-music-recommandation-system/music-recommandation-system.ipynb)
- [votes_10_infinator-music-recommendation-system](notebooks/votes_10_infinator-music-recommendation-system/music-recommendation-system.ipynb)

The top-voted notebooks predominantly focus on establishing robust tabular baselines for music recommendation and subscription prediction, heavily emphasizing practical feature engineering, memory optimization, and lightweight tree-based models like LightGBM and XGBoost. Alongside these baselines, several entries provide comprehensive exploratory data analysis to uncover temporal structures, data quality quirks, and entity-level aggregation strategies. A few notebooks also explore alternative approaches, such as embedding-based architectures and educational tutorials on boosting mechanics, highlighting a community preference for interpretable, high-performance workflows over complex deep learning.
