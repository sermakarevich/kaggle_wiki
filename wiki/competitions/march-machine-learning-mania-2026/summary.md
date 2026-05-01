# March Machine Learning Mania 2026 (2026)

**Modality:** tabular · **Task:** forecasting · **Metric:** mse · **Domain:** sports_basketball · **Prize:** $50,000 · **Teams:** 3,462

This competition required predicting NCAA tournament game outcomes using tabular basketball data, optimized by Mean Squared Error. Winning solutions leveraged XGBoost and Logistic Regression, focusing on modeling point differentials and utilizing minimalist, team-level features. The most critical technical insight was the necessity of robust temporal cross-validation and probability calibration to prevent data leakage and overfitting.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [mse](../../by_metric/mse.md) · [sports_basketball](../../by_domain/sports_basketball.md) · [2026](../../by_year/2026.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_xx_683033](solutions/rank_xx_683033/solution.md)

The March Machine Learning Mania 2026 competition focused on predicting NCAA tournament game outcomes, with top solutions favoring minimalist feature sets, team-level differentials, and robust cross-validation schemes. Winning approaches predominantly leveraged XGBoost and Logistic Regression, often reframing the task as regression on point differential or blending models with external prediction markets. A consistent theme across submissions was aggressive feature pruning, probability clipping, and post-processing calibration to maximize bracket scoring and Brier score performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_martynaplomecka-march-machine-learning-mania-2026-starter](notebooks/votes_01_martynaplomecka-march-machine-learning-mania-2026-starter/march-machine-learning-mania-2026-starter.ipynb)
- [votes_02_kaito510-goto-conversion-winning-solution](notebooks/votes_02_kaito510-goto-conversion-winning-solution/goto-conversion-winning-solution.ipynb)
- [votes_03_lennarthaupts-calculate-elo-ratings](notebooks/votes_03_lennarthaupts-calculate-elo-ratings/calculate-elo-ratings.ipynb)
- [votes_04_jiaoyouzhang-ncaa-2026-final-lightgbm](notebooks/votes_04_jiaoyouzhang-ncaa-2026-final-lightgbm/ncaa-2026-final-lightgbm.ipynb)
- [votes_05_kacchanwriting-2025-1st-place-solution-modeh7-2026-adaptation](notebooks/votes_05_kacchanwriting-2025-1st-place-solution-modeh7-2026-adaptation/2025-1st-place-solution-modeh7-2026-adaptation.ipynb)
- [votes_06_ravi20076-ncaa2026-public-baseline-v1](notebooks/votes_06_ravi20076-ncaa2026-public-baseline-v1/ncaa2026-public-baseline-v1.ipynb)
- [votes_07_asimandia-not-this-year-s-raddar-notebook](notebooks/votes_07_asimandia-not-this-year-s-raddar-notebook/not-this-year-s-raddar-notebook.ipynb)
- [votes_08_emanuellcs-march-ml-mania-2026-histgb-xgb-catboost](notebooks/votes_08_emanuellcs-march-ml-mania-2026-histgb-xgb-catboost/march-ml-mania-2026-histgb-xgb-catboost.ipynb)
- [votes_09_ibrahimqasimi-ncaa-2026-eda-elo-ratings-and-gradient-esemble](notebooks/votes_09_ibrahimqasimi-ncaa-2026-eda-elo-ratings-and-gradient-esemble/ncaa-2026-eda-elo-ratings-and-gradient-esemble.ipynb)
- [votes_10_veniaminnelin-lb-0-0-time-and-chance-happen-to-them-all](notebooks/votes_10_veniaminnelin-lb-0-0-time-and-chance-happen-to-them-all/lb-0-0-time-and-chance-happen-to-them-all.ipynb)

The community's top-voted notebooks primarily focus on building robust baselines and advanced ensembles for NCAA tournament prediction, heavily leveraging Elo ratings, GLM-derived team quality, and point differential regression. Authors consistently emphasize temporal validation strategies, symmetric feature engineering, and probability calibration to prevent data leakage and overconfidence. While some notebooks demonstrate modular agentic pipelines or specialized stacking architectures, others serve as cautionary tales about public leaderboard evaluation flaws.
