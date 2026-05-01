# Restaurant Revenue Prediction (2015)

**Modality:** tabular · **Task:** regression · **Metric:** rmse · **Domain:** restaurant_sales · **Prize:** $30,000 · **Teams:** 2,257

This regression task required predicting restaurant revenue using tabular sales data. Winning approaches utilized classical, interpretable machine learning models, emphasizing rigorous feature engineering and systematic model tuning. The most critical insight is that thorough data preprocessing, such as target normalization and handling high-cardinality features, often outweighs the complexity of the chosen predictive architecture.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [restaurant_sales](../../by_domain/restaurant_sales.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_13011](solutions/rank_xx_13011/solution.md)

This competition centered on predictive modeling tasks where classical machine learning techniques demonstrated strong competitive performance. The top solutions primarily relied on interpretable algorithms implemented in R, highlighting that robust data preparation and careful model tuning can outperform more complex architectures. Overall, success was driven by methodical experimentation and leveraging established statistical libraries.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ani310-restaurant-revenue](notebooks/votes_01_ani310-restaurant-revenue/restaurant-revenue.ipynb)
- [votes_02_ahayek84-restaurant-revenue-predict](notebooks/votes_02_ahayek84-restaurant-revenue-predict/restaurant-revenue-predict.ipynb)
- [votes_04_ayushikaushik-eda-regression-analysis](notebooks/votes_04_ayushikaushik-eda-regression-analysis/eda-regression-analysis.ipynb)
- [votes_05_allenkong-restaurant-revenue-prediction](notebooks/votes_05_allenkong-restaurant-revenue-prediction/restaurant-revenue-prediction.ipynb)
- [votes_06_subbhashit-resturant-revenue-predicition](notebooks/votes_06_subbhashit-resturant-revenue-predicition/resturant-revenue-predicition.ipynb)
- [votes_07_tarunsingh-restaurant-revenue-prediction](notebooks/votes_07_tarunsingh-restaurant-revenue-prediction/restaurant-revenue-prediction.ipynb)
- [votes_09_jquesadar-restaurant-revenue-1st-place-solution](notebooks/votes_09_jquesadar-restaurant-revenue-1st-place-solution/restaurant-revenue-1st-place-solution.ipynb)
- [votes_10_celikagit-revenue-prediction-using-random-forest-regressor](notebooks/votes_10_celikagit-revenue-prediction-using-random-forest-regressor/revenue-prediction-using-random-forest-regressor.ipynb)

The community's top-voted notebooks primarily focus on establishing robust tabular regression baselines, emphasizing rigorous exploratory data analysis and systematic feature engineering. Key techniques include log-transforming skewed targets, handling high-cardinality geographic features via clustering or dropping, and extracting temporal signals from opening dates. Practitioners benchmark a wide array of models—from tree-based ensembles (Random Forest, XGBoost, LightGBM) to linear regressors and neural networks—often concluding that careful preprocessing and target normalization outweigh architectural complexity.
