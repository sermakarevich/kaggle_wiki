# Rossmann Store Sales (2015)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** retail_forecasting · **Prize:** $35,000 · **Teams:** 3,298

This competition required forecasting store sales using tabular data, with top solutions employing advanced feature engineering, entity embeddings, and gradient boosting models. Winning strategies emphasized systematic feature partitioning and careful handling of temporal and categorical variables while strictly avoiding data leakage. The most critical technical insight is the necessity of rigorous time-aware validation to prevent public leaderboard overfitting and ensure real-world applicability.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [retail_forecasting](../../by_domain/retail_forecasting.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_13](solutions/rank_13/solution.md)

This competition focuses on store sales forecasting, with top solutions ranging from highly engineered feature dictionaries to streamlined pipelines using entity embeddings or gradient boosting. Winning approaches emphasize systematic feature partitioning, careful handling of categorical variables, and deliberate exclusion of external data to balance performance with real-world applicability. A recurring theme across placements is the critical importance of preventing data leakage and avoiding public leaderboard overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_elenapetrova-time-series-analysis-and-forecasts-with-prophet](notebooks/votes_01_elenapetrova-time-series-analysis-and-forecasts-with-prophet/time-series-analysis-and-forecasts-with-prophet.ipynb)
- [votes_03_omarelgabry-a-journey-through-rossmann-stores](notebooks/votes_03_omarelgabry-a-journey-through-rossmann-stores/a-journey-through-rossmann-stores.ipynb)
- [votes_07_sunlightsedu-sunlightsedu-rossmann](notebooks/votes_07_sunlightsedu-sunlightsedu-rossmann/sunlightsedu-rossmann.ipynb)
- [votes_08_hortonhearsafoo-fast-ai-lesson-3](notebooks/votes_08_hortonhearsafoo-fast-ai-lesson-3/fast-ai-lesson-3.ipynb)
- [votes_10_bhatnagardaksh-gradient-descent-from-scratch](notebooks/votes_10_bhatnagardaksh-gradient-descent-from-scratch/gradient-descent-from-scratch.ipynb)

The top-voted notebooks collectively emphasize a rigorous exploratory data analysis phase focused on temporal patterns, categorical inconsistencies, and store-level volatility in retail sales data. They establish strong baselines using linear models, decision trees, and gradient boosting (XGBoost), while advanced approaches leverage time-aware validation, entity embeddings, and custom evaluation metrics like RMSPE. A recurring theme is meticulous feature engineering—particularly date decomposition, competition/promo duration tracking, and log-transforming skewed targets—to prepare structured data for both traditional and neural architectures.
