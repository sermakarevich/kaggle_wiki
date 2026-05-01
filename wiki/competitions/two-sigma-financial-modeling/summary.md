# Two Sigma Financial Modeling Challenge (2016)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $100,000 · **Teams:** 2,063

This financial time-series forecasting competition required robust signal extraction from extremely noisy data. Winning solutions blended tree-based models and Ridge regressors, stabilizing predictions through weighted averaging and domain-driven heuristics. The most critical technical insight was the strategic use of slight overfitting to capture weak signals while maintaining strict cross-validation to prevent data leakage.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_xx_26642](solutions/rank_xx_26642/solution.md)
- [rank_xx_29466](solutions/rank_xx_29466/solution.md)

This financial time-series forecasting competition demanded robust handling of extremely low signal-to-noise ratios through heavy normalization and careful temporal feature engineering. Winning approaches consistently blended tree-based models, Ridge regressors, and domain-driven heuristics via weighted averaging to stabilize leaderboard performance. A recurring theme across top solutions was the strategic use of slight overfitting to capture weak signals, alongside strict cross-validation protocols to prevent public/private data leakage.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sudalairajkumar-simple-exploration-notebook-5](notebooks/votes_01_sudalairajkumar-simple-exploration-notebook-5/simple-exploration-notebook-5.ipynb)
- [votes_02_jeffmoser-kagglegym-api-overview](notebooks/votes_02_jeffmoser-kagglegym-api-overview/kagglegym-api-overview.ipynb)
- [votes_03_sudalairajkumar-univariate-analysis-regression-lb-0-006](notebooks/votes_03_sudalairajkumar-univariate-analysis-regression-lb-0-006/univariate-analysis-regression-lb-0-006.ipynb)
- [votes_05_anokas-two-sigma-time-travel-eda](notebooks/votes_05_anokas-two-sigma-time-travel-eda/two-sigma-time-travel-eda.ipynb)
- [votes_06_chenjx1005-physical-meanings-of-technical-20-30](notebooks/votes_06_chenjx1005-physical-meanings-of-technical-20-30/physical-meanings-of-technical-20-30.ipynb)
- [votes_08_sudalairajkumar-am-i-over-fitting](notebooks/votes_08_sudalairajkumar-am-i-over-fitting/am-i-over-fitting.ipynb)
- [votes_09_ysidhu-two-sigma-portfolio-returns-eda](notebooks/votes_09_ysidhu-two-sigma-portfolio-returns-eda/two-sigma-portfolio-returns-eda.ipynb)

The top-voted notebooks primarily focus on foundational exploratory data analysis and lightweight regression baselines for a financial time-series competition. Contributors extensively investigate target distribution quirks, temporal periodicity, and feature leakage, while leveraging the kagglegym API for live evaluation. Common techniques include aggressive target clipping, missing value imputation, temporal smoothing, and dynamic model selection to stabilize predictions in a noisy online environment.
