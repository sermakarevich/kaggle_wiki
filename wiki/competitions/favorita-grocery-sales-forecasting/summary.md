# Corporación Favorita Grocery Sales Forecasting (2017)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** retail_forecasting · **Prize:** $30,000 · **Teams:** 1,671

This competition required forecasting grocery sales by modeling complex temporal dependencies, promotional impacts, and item-store interactions. Winning solutions combined extensive time-series feature engineering—such as lagged and rolling aggregations—with robust models like LightGBM or specialized deep learning architectures. The most critical technical insight was the necessity of strict temporal validation and careful feature construction to accurately capture promotional decay and multi-scale historical patterns.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [retail_forecasting](../../by_domain/retail_forecasting.md) · [2017](../../by_year/2017.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_34](solutions/rank_34/solution.md)

This competition focused on grocery sales forecasting, requiring models to capture complex temporal patterns, promotional effects, and item-store dynamics. Winning approaches predominantly combined extensive time-series feature engineering with gradient boosting (LightGBM) and deep learning architectures (CNNs, LSTMs, GRUs). Success hinged on strict temporal validation strategies, careful handling of missing promotion data, and pragmatic ensembling techniques like weighted blending or epoch-level averaging rather than complex stacking.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_03_arthurtok-comprehensive-python-and-d3-js-favorita-analytics](notebooks/votes_03_arthurtok-comprehensive-python-and-d3-js-favorita-analytics/comprehensive-python-and-d3-js-favorita-analytics.ipynb)
- [votes_09_jagangupta-memory-optimization-and-eda-on-entire-dataset](notebooks/votes_09_jagangupta-memory-optimization-and-eda-on-entire-dataset/memory-optimization-and-eda-on-entire-dataset.ipynb)

The top-voted notebooks collectively focus on retail sales forecasting, blending comprehensive exploratory data analysis with robust baseline and training pipelines. They heavily emphasize time-series feature engineering—such as multi-scale lagged/rolling aggregations, decay-weighted promotional signals, and hierarchical store-item groupings—alongside practical data handling techniques like log-transforms and perishability-based sample weighting. Architecturally, the community converges on training separate models per forecast horizon using either LightGBM regressors or custom LSTM networks, validated via fixed temporal holdouts.
