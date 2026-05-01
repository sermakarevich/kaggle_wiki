# Market Basket Analysis (2017)

**Modality:** tabular · **Task:** classification · **Metric:** f1 · **Domain:** market_basket · **Prize:** $25,000 · **Teams:** 2,621

This competition required predicting user-product reorder probabilities using tabular data from market basket transactions. Top solutions overwhelmingly utilized optimized tree-based ensembles like LightGBM and XGBoost, focusing heavily on meticulous feature engineering across temporal, categorical, and cross-entity interactions. The most critical insight is that exhaustive feature construction and careful metric alignment significantly outweigh the complexity of the underlying model architecture.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [market_basket](../../by_domain/market_basket.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_50](solutions/rank_50/solution.md)

This Instacart Market Basket Analysis competition focused on predicting user-product reorder probabilities, where top performers heavily prioritized exhaustive temporal, categorical, and cross-feature engineering over complex model architectures. Winning approaches predominantly leveraged tree-based ensembles (LightGBM, CatBoost, XGBoost) optimized for F1 score, with strategic threshold tuning and careful handling of class imbalance and probability calibration. A minority of solutions explored end-to-end neural pipelines or RNNs, demonstrating that while deep learning can capture sequential patterns, meticulous feature construction and metric alignment remained the decisive factors for podium finishes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_sudalairajkumar-simple-exploration-notebook-instacart](notebooks/votes_02_sudalairajkumar-simple-exploration-notebook-instacart/simple-exploration-notebook-instacart.ipynb)
- [votes_03_datatheque-association-rules-mining-market-basket-analysis](notebooks/votes_03_datatheque-association-rules-mining-market-basket-analysis/association-rules-mining-market-basket-analysis.ipynb)
- [votes_04_asindico-customer-segments-with-pca](notebooks/votes_04_asindico-customer-segments-with-pca/customer-segments-with-pca.ipynb)
- [votes_07_nickycan-lb-0-3805009-python-edition](notebooks/votes_07_nickycan-lb-0-3805009-python-edition/lb-0-3805009-python-edition.ipynb)
- [votes_08_serigne-instacart-simple-data-exploration](notebooks/votes_08_serigne-instacart-simple-data-exploration/instacart-simple-data-exploration.ipynb)
- [votes_10_omarito-word2vec-for-products-analysis-0-01-lb](notebooks/votes_10_omarito-word2vec-for-products-analysis-0-01-lb/word2vec-for-products-analysis-0-01-lb.ipynb)

The community's top notebooks primarily focus on exploratory data analysis of customer ordering patterns and reorder behavior, alongside memory-efficient data processing techniques for large tabular datasets. Baseline machine learning approaches heavily feature LightGBM and XGBoost classifiers trained on cross-entity interaction features, while advanced feature engineering leverages unsupervised methods like PCA/K-Means clustering, Word2Vec product embeddings, and Apriori association rules. Post-processing and optimization strategies also appear, including dynamic programming for exact F1-score maximization and threshold-based candidate filtering.
