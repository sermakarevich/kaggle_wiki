# Sberbank Russian Housing Market (2017)

**Modality:** tabular · **Task:** regression · **Metric:** rmsle · **Domain:** housing_market · **Prize:** $25,000 · **Teams:** 3,264

This competition required predicting noisy Russian housing prices using tabular data, demanding robust cleaning and macroeconomic feature engineering. Winning strategies involved segmenting the data by property type, creating group-relative features, and employing diverse ensembling to stabilize predictions against temporal noise. The most critical technical insight is the necessity of time-aware validation and distribution shift detection to ensure reliable model performance.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmsle](../../by_metric/rmsle.md) · [housing_market](../../by_domain/housing_market.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_21](solutions/rank_21/solution.md)

This competition focused on predicting noisy real estate housing prices, where winning approaches prioritized robust data cleaning, macroeconomic alignment, and target stabilization over raw leaderboard chasing. Top solutions diverged in methodology but converged on splitting data by property type, engineering group-relative or price-per-meter features, and leveraging diverse ensembling strategies to mitigate temporal noise and tax-dodge outliers.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sudalairajkumar-simple-exploration-notebook-sberbank](notebooks/votes_01_sudalairajkumar-simple-exploration-notebook-sberbank/simple-exploration-notebook-sberbank.ipynb)
- [votes_03_bguberfain-naive-xgb-lb-0-317](notebooks/votes_03_bguberfain-naive-xgb-lb-0-317/naive-xgb-lb-0-317.ipynb)
- [votes_05_reynaldo-naive-xgb](notebooks/votes_05_reynaldo-naive-xgb/naive-xgb.ipynb)
- [votes_06_sudalairajkumar-feature-engineering-validation-strategy](notebooks/votes_06_sudalairajkumar-feature-engineering-validation-strategy/feature-engineering-validation-strategy.ipynb)
- [votes_07_konradb-adversarial-validation-and-other-scary-terms](notebooks/votes_07_konradb-adversarial-validation-and-other-scary-terms/adversarial-validation-and-other-scary-terms.ipynb)
- [votes_08_viveksrinivasan-eda-focus-on-missing-values-and-simple-xgb](notebooks/votes_08_viveksrinivasan-eda-focus-on-missing-values-and-simple-xgb/eda-focus-on-missing-values-and-simple-xgb.ipynb)

The top-voted notebooks collectively establish a robust foundation for tabular regression competitions, emphasizing thorough exploratory data analysis, systematic feature engineering, and rigorous validation strategies. They predominantly utilize XGBoost as a baseline and final architecture, supported by standard preprocessing techniques like log transformations, label encoding, and temporal decomposition. A recurring theme is the critical importance of time-aware validation and distribution shift detection to ensure leaderboard reliability.
