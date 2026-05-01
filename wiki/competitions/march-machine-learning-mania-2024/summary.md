# March Machine Learning Mania 2024 (2024)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** sports_forecasting · **Prize:** $50,000 · **Teams:** 820

The competition required predicting tournament outcomes using a specialized Brier score that heavily weighted strategic bracket manipulation and champion prediction. Winning strategies combined robust Monte Carlo simulations with external rating systems, often requiring manual probability overrides to exploit the scoring rules for dominant teams. The most critical technical insight was that success hinged less on model complexity and more on adaptive feature engineering and simulating the metagame strategy.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [sports_forecasting](../../by_domain/sports_forecasting.md) · [2024](../../by_year/2024.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_45](solutions/rank_45/solution.md)

The March Madness 2024 competition centered on predicting tournament outcomes under a new Brier scoring metric that heavily rewarded strategic bracket manipulation and champion prediction. Winning approaches diverged between leveraging pre-existing external ratings with Monte Carlo simulations and building custom statistical or machine learning pipelines, with a common thread of exploiting scoring rules through manual probability overrides for dominant teams. Ultimately, success hinged less on pure model complexity and more on metagame strategy, simulation scale, and adaptive feature engineering.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_lennarthaupts-simulate-n-brackets](notebooks/votes_01_lennarthaupts-simulate-n-brackets/simulate-n-brackets.ipynb)
- [votes_02_robikscube-machine-learning-bracket-gpu-powered](notebooks/votes_02_robikscube-machine-learning-bracket-gpu-powered/machine-learning-bracket-gpu-powered.ipynb)
- [votes_03_tcordeu-march-madness-2024](notebooks/votes_03_tcordeu-march-madness-2024/march-madness-2024.ipynb)
- [votes_04_aleixgim-starter-notebook-exact-scores-from-2023](notebooks/votes_04_aleixgim-starter-notebook-exact-scores-from-2023/starter-notebook-exact-scores-from-2023.ipynb)
- [votes_05_beckpro-previous-2022-xgboost-solution-simple-submission](notebooks/votes_05_beckpro-previous-2022-xgboost-solution-simple-submission/previous-2022-xgboost-solution-simple-submission.ipynb)
- [votes_06_roberthatch-mm24-follow-live](notebooks/votes_06_roberthatch-mm24-follow-live/mm24-follow-live.ipynb)
- [votes_07_kaito510-updated-1xgold-2xsilvers-key-ingredient](notebooks/votes_07_kaito510-updated-1xgold-2xsilvers-key-ingredient/updated-1xgold-2xsilvers-key-ingredient.ipynb)
- [votes_08_karnakbaevarthur-ncaa-2024](notebooks/votes_08_karnakbaevarthur-ncaa-2024/ncaa-2024.ipynb)
- [votes_09_duncanlarzelere-march-madness-upset-prediction-2024](notebooks/votes_09_duncanlarzelere-march-madness-upset-prediction-2024/march-madness-upset-prediction-2024.ipynb)
- [votes_10_yowamishi-march-madness-2024](notebooks/votes_10_yowamishi-march-madness-2024/march-madness-2024.ipynb)

The community's top-voted notebooks primarily focus on building robust baseline pipelines for March Madness bracket prediction, emphasizing temporal cross-validation to prevent data leakage and leveraging Monte Carlo simulations for probabilistic tournament forecasting. Contributors extensively engineer historical team metrics (Elo, RPI, seed parsing) and matchup differentials, while exploring GPU-accelerated workflows and specialized probability conversion techniques to correct for favourite-longshot bias. The collection spans educational tutorials, utility scripts for bracket simulation and live tracking, and diverse model implementations ranging from tree-based ensembles to simple linear classifiers.
