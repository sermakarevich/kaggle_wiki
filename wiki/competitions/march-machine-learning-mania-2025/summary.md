# March Machine Learning Mania 2025 (2025)

**Modality:** tabular · **Task:** forecasting · **Metric:** mse · **Domain:** sports_basketball · **Prize:** $50,000 · **Teams:** 1,727

This competition required forecasting win probabilities and identifying championship contenders in NCAA basketball using tabular data. Winning solutions utilized XGBoost combined with temporal feature engineering and manual domain adjustments to account for seed advantages and cultural factors. The most critical technical insight was implementing rigorous time-series cross-validation and probability calibration to prevent time-based data leakage.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [mse](../../by_metric/mse.md) · [sports_basketball](../../by_domain/sports_basketball.md) · [2025](../../by_year/2025.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)

This NCAA tournament prediction competition focused on forecasting win probabilities and identifying championship contenders using a blend of gradient boosting, temporal feature engineering, and domain-driven post-processing. Winning approaches predominantly leveraged XGBoost with validation strategies that explicitly guarded against time-based leakage, while also incorporating targeted probability adjustments and manual domain overrides to capture early-round seed advantages and program-level cultural factors.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_paultimothymooney-simple-starter-notebook-for-march-mania-2025](notebooks/votes_01_paultimothymooney-simple-starter-notebook-for-march-mania-2025/simple-starter-notebook-for-march-mania-2025.ipynb)
- [votes_02_jocelyndumlao-march-ml-mania-2025-brier-score-prediction](notebooks/votes_02_jocelyndumlao-march-ml-mania-2025-brier-score-prediction/march-ml-mania-2025-brier-score-prediction.ipynb)
- [votes_03_raddar-vilnius-ncaa](notebooks/votes_03_raddar-vilnius-ncaa/vilnius-ncaa.ipynb)
- [votes_04_kaito510-updated-goto-conversion-winning-solution](notebooks/votes_04_kaito510-updated-goto-conversion-winning-solution/updated-goto-conversion-winning-solution.ipynb)
- [votes_05_modeh7-final-solution-ncaa-2025](notebooks/votes_05_modeh7-final-solution-ncaa-2025/final-solution-ncaa-2025.ipynb)
- [votes_06_sadettinamilverdil-ncaa-basketball-predictions-with-xgboost](notebooks/votes_06_sadettinamilverdil-ncaa-basketball-predictions-with-xgboost/ncaa-basketball-predictions-with-xgboost.ipynb)
- [votes_07_michaelrowen-0-00000-rf-et-ensemble-optuna](notebooks/votes_07_michaelrowen-0-00000-rf-et-ensemble-optuna/0-00000-rf-et-ensemble-optuna.ipynb)
- [votes_08_kerta27-mmlm2025-randomforest-optuna-lb-0-00000](notebooks/votes_08_kerta27-mmlm2025-randomforest-optuna-lb-0-00000/mmlm2025-randomforest-optuna-lb-0-00000.ipynb)
- [votes_09_takuji-march-mania-2025-tutorial-japanese](notebooks/votes_09_takuji-march-mania-2025-tutorial-japanese/march-mania-2025-tutorial-japanese.ipynb)
- [votes_10_alexkalita-optuna-catboost-march-mania-2025-0-15102](notebooks/votes_10_alexkalita-optuna-catboost-march-mania-2025-0-15102/optuna-catboost-march-mania-2025-0-15102.ipynb)

The community's top-voted notebooks primarily focus on establishing strong baselines and structured tutorials for predicting NCAA tournament outcomes, emphasizing seed differences, historical box score aggregates, and statistical team quality metrics. Contributors consistently engineer pairwise matchup features, train tree-based models like XGBoost and Random Forests, and apply rigorous probability calibration techniques to optimize for the Brier score. Several notebooks also highlight critical preprocessing steps such as overtime normalization, temporal cross-validation, and strategic submission manipulation.
