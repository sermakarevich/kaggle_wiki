# Liberty Mutual Group: Property Inspection Prediction (2015)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** real_estate · **Prize:** $25,000 · **Teams:** 2,232

This regression task involved predicting property inspection outcomes using tabular real estate data. Top solutions relied heavily on robust tree-based models like XGBoost and Random Forest, achieving performance gains through strategic hyperparameter tuning and weighted prediction aggregation. The most critical technical insight is that disciplined validation, careful feature engineering, and model stacking often yield superior results compared to adopting novel or overly complex architectures.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [real_estate](../../by_domain/real_estate.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_15](solutions/rank_15/solution.md)
- [rank_25](solutions/rank_25/solution.md)
- [rank_81](solutions/rank_81/solution.md)
- [rank_xx_15080](solutions/rank_xx_15080/solution.md)
- [rank_xx_15175](solutions/rank_xx_15175/solution.md)
- [rank_xx_16281](solutions/rank_xx_16281/solution.md)

This competition centered on predictive modeling tasks evaluated via metrics such as RMSE, GINI, and negative log likelihood, with top private leaderboard scores ranging from approximately 0.34 to 0.39. Successful approaches predominantly leveraged tree-based algorithms (XGBoost, Random Forest, GBM) alongside linear and SVM baselines, with participants achieving gains through strategic hyperparameter tuning and weighted prediction aggregation rather than novel architectures. The collective findings underscore that careful feature aggregation, model stacking, and disciplined validation often outweigh complex modeling or naive ensembling.

## Notebooks Summary ([notebooks.json](notebooks.json))

The top-voted notebooks primarily focus on efficient XGBoost baselines for tabular regression, alongside practical utilities for metric computation and feature importance visualization. They emphasize straightforward data preprocessing, early stopping, and prediction-level ensembling to stabilize training and boost performance. Additionally, the collection highlights advanced techniques like stacked generalization and vectorized evaluation to streamline the modeling workflow.
