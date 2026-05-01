# JPX Tokyo Stock Exchange Prediction (2022)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $63,000 · **Teams:** 2,033

The competition required forecasting daily returns for approximately 2,000 Japanese stocks, with performance strictly governed by the 3-month Sharpe ratio. Winning strategies prioritized rigorous risk management and metric-aware submission tactics over complex model architectures, sometimes utilizing simple ranking heuristics. The most critical technical insight is that optimizing the prediction variance and managing temporal leakage to maximize the Sharpe ratio is more impactful than achieving high raw predictive accuracy.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_04](solutions/rank_04/solution.md)
- [rank_xx_335393](solutions/rank_xx_335393/solution.md)

This JPX stock market competition focused on forecasting daily returns for approximately 2,000 Japanese stocks, with performance evaluated via a 3-month Sharpe ratio. Winning approaches diverged significantly, ranging from sophisticated machine learning pipelines leveraging Feature Neutralization for ex-post risk control to trivial ranking heuristics that bypassed modeling entirely due to the scoring metric's high variance. Across both strategies, the core theme emphasized rigorous risk management and metric-aware submission tactics over complex model architecture.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_chumajin-easy-to-understand-the-competition](notebooks/votes_01_chumajin-easy-to-understand-the-competition/easy-to-understand-the-competition.ipynb)
- [votes_02_kellibelcher-jpx-stock-market-analysis-prediction-with-lgbm](notebooks/votes_02_kellibelcher-jpx-stock-market-analysis-prediction-with-lgbm/jpx-stock-market-analysis-prediction-with-lgbm.ipynb)
- [votes_03_paulorzp-jpx-simple-overfitting-model-lb-3](notebooks/votes_03_paulorzp-jpx-simple-overfitting-model-lb-3/jpx-simple-overfitting-model-lb-3.ipynb)
- [votes_04_abaojiang-jpx-detailed-eda](notebooks/votes_04_abaojiang-jpx-detailed-eda/jpx-detailed-eda.ipynb)
- [votes_05_swimmy-lgbm-model-fe-portfolio](notebooks/votes_05_swimmy-lgbm-model-fe-portfolio/lgbm-model-fe-portfolio.ipynb)
- [votes_06_paulorzp-jpx-prophet-forecasting-rolling-regression](notebooks/votes_06_paulorzp-jpx-prophet-forecasting-rolling-regression/jpx-prophet-forecasting-rolling-regression.ipynb)
- [votes_07_yuyougnchan-jpx-lgbm-baseline-tutorial-score-5-436](notebooks/votes_07_yuyougnchan-jpx-lgbm-baseline-tutorial-score-5-436/jpx-lgbm-baseline-tutorial-score-5-436.ipynb)
- [votes_08_smeitoma-jpx-competition-metric-definition](notebooks/votes_08_smeitoma-jpx-competition-metric-definition/jpx-competition-metric-definition.ipynb)
- [votes_09_ikeppyo-examples-of-higher-scores-than-perfect-predictions](notebooks/votes_09_ikeppyo-examples-of-higher-scores-than-perfect-predictions/examples-of-higher-scores-than-perfect-predictions.ipynb)
- [votes_10_metathesis-feature-engineering-training-with-ta](notebooks/votes_10_metathesis-feature-engineering-training-with-ta/feature-engineering-training-with-ta.ipynb)

The top-voted notebooks for the JPX Tokyo Stock Exchange Prediction competition primarily focus on educational tutorials and baseline implementations, with a strong emphasis on understanding the Sharpe ratio-based scoring metric and preventing temporal leakage. Contributors extensively explore technical indicator generation, rolling statistical features, and simple tree-based or time-series models like LightGBM and Prophet. A recurring theme is the strategic manipulation of prediction variance and post-processing to optimize the public leaderboard score rather than raw predictive accuracy.
