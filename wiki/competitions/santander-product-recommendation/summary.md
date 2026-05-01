# Santander Product Recommendation (2016)

**Modality:** tabular · **Task:** classification · **Metric:** map · **Domain:** banking · **Prize:** $60,000 · **Teams:** 1,779

The competition required predicting future product purchases using historical banking and demographic data. Winning solutions combined advanced gradient boosting models (XGBoost/LightGBM) with neural networks, focusing heavily on joint historical data utilization and careful temporal feature engineering. The most critical insight is the necessity of creating lag-based temporal features and implementing robust imputation strategies to effectively capture product purchase sequences.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [banking](../../by_domain/banking.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_87](solutions/rank_87/solution.md)
- [rank_xx_26785](solutions/rank_xx_26785/solution.md)

The Santander Product Recommendation competition centered on predicting future product purchases using historical transactional and demographic data, with winning approaches heavily leveraging lag-based temporal features and product-specific modeling windows. Top solutions consistently combined XGBoost or LightGBM models with neural networks, emphasizing joint historical data utilization, careful temporal window selection, and post-processing calibration to align with the MAP metric and public leaderboard constraints.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_apryor6-detailed-cleaning-visualization-python](notebooks/votes_01_apryor6-detailed-cleaning-visualization-python/detailed-cleaning-visualization-python.ipynb)
- [votes_05_wojteksy-santander-hybrid-recommendation-system](notebooks/votes_05_wojteksy-santander-hybrid-recommendation-system/santander-hybrid-recommendation-system.ipynb)
- [votes_06_alabsinatheer-comprehensive-exploration-and-visualization-1-1](notebooks/votes_06_alabsinatheer-comprehensive-exploration-and-visualization-1-1/comprehensive-exploration-and-visualization-1-1.ipynb)
- [votes_07_sudalairajkumar-simple-exploration-notebook-v3-0](notebooks/votes_07_sudalairajkumar-simple-exploration-notebook-v3-0/simple-exploration-notebook-v3-0.ipynb)
- [votes_09_hachemsfar-keras](notebooks/votes_09_hachemsfar-keras/keras.ipynb)

The top-voted notebooks primarily establish robust baselines using tree-based, linear, and neural architectures, while dedicating significant effort to rigorous exploratory data analysis and temporal feature engineering. Key techniques include province-level income imputation, lagged product aggregations, and thresholded categorical encoding to handle sparse tabular data. Several approaches also demonstrate hybrid recommendation pipelines and rule-based hash tracking to capture cross-product correlations without complex matrix factorization.
