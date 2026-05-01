# CIBMTR - Equity in post-HCT Survival Predictions (2024)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** healthcare · **Prize:** $50,000 · **Teams:** 3,325

This competition required survival analysis on censored tabular data to predict equity in post-HCT survival. Winning solutions decomposed the complex, non-differentiable objective into separate classification and regression subproblems, primarily utilizing advanced gradient boosting and neural network ensembles. The most critical technical insight was transforming the clinical ranking metric into stable, differentiable regression proxies to facilitate model training.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [healthcare](../../by_domain/healthcare.md) · [2024](../../by_year/2024.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)

This competition centered on a survival analysis task with two targets (efs and efs_time) and censored data, requiring participants to balance classification and regression objectives under a non-differentiable ranking metric. Winning approaches consistently decomposed the complex objective into separate classification and regression subproblems, leveraging factorized modeling, target transformations, and custom mathematical combination formulas. The top solutions heavily relied on gradient boosting frameworks, neural networks, and automated modeling tools, with ensemble optimization and robust validation strategies being critical to aligning cross-validation scores with leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cdeotte-gpu-lightgbm-baseline-cv-681-lb-685](notebooks/votes_01_cdeotte-gpu-lightgbm-baseline-cv-681-lb-685/gpu-lightgbm-baseline-cv-681-lb-685.ipynb)
- [votes_02_albansteff-refactoring-nn-pairwise-ranking-loss](notebooks/votes_02_albansteff-refactoring-nn-pairwise-ranking-loss/refactoring-nn-pairwise-ranking-loss.ipynb)
- [votes_03_andreasbis-cibmtr-eda-ensemble-model](notebooks/votes_03_andreasbis-cibmtr-eda-ensemble-model/cibmtr-eda-ensemble-model.ipynb)
- [votes_04_yongsukprasertsuk-0-693-cibmtr-weights-ranking-ensemble](notebooks/votes_04_yongsukprasertsuk-0-693-cibmtr-weights-ranking-ensemble/0-693-cibmtr-weights-ranking-ensemble.ipynb)
- [votes_05_albansteff-event-masked-prl-nn](notebooks/votes_05_albansteff-event-masked-prl-nn/event-masked-prl-nn.ipynb)
- [votes_06_gogo4974-cibmtr-ensemble](notebooks/votes_06_gogo4974-cibmtr-ensemble/cibmtr-ensemble.ipynb)
- [votes_07_ambrosm-esp-eda-which-makes-sense](notebooks/votes_07_ambrosm-esp-eda-which-makes-sense/esp-eda-which-makes-sense.ipynb)
- [votes_08_albansteff-cibmtr-eda-ensemble-model-recalculate-hla](notebooks/votes_08_albansteff-cibmtr-eda-ensemble-model-recalculate-hla/cibmtr-eda-ensemble-model-recalculate-hla.ipynb)
- [votes_09_bestwater-integrating-open-source-models-try-more-good-luck](notebooks/votes_09_bestwater-integrating-open-source-models-try-more-good-luck/integrating-open-source-models-try-more-good-luck.ipynb)
- [votes_10_cdeotte-xgboost-catboost-baseline-cv-668-lb-668](notebooks/votes_10_cdeotte-xgboost-catboost-baseline-cv-668-lb-668/xgboost-catboost-baseline-cv-668-lb-668.ipynb)

The community's top-voted notebooks primarily focus on adapting survival analysis techniques for tabular ML, emphasizing surrogate target generation, pairwise ranking losses, and rank-based ensembling to handle censored time-to-event data. Contributors extensively experiment with GPU-accelerated gradient boosting baselines, custom PyTorch neural networks with ODST layers, and classical survival estimators, while prioritizing demographic equity through race-stratified cross-validation and fairness penalties. A recurring theme is bridging non-differentiable clinical metrics with tractable regression proxies, leveraging HLA feature engineering, and stabilizing predictions through weighted rank aggregation across heterogeneous model families.
